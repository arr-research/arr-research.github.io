# Complete Graham-Pollak Phase Classification, Universal Cyclotomic Pseudodeterminant Law, Coprime-Singularity Smith Normal Form, and k-Path Inertia Bridge for Cycle-Power Distance Matrices D(C_n^k)

- **AIRR ID:** `ARR-2026-7F5A6A5WXB82Y85R` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Building on the closed-form circulant distance spectrum, nonsingular Smith normal form, and asymptotic inertia phase diagram of k-cycle power distance matrices D(C_n^k) established in Eriksson (ARR-2026-6W42AS89H394BBK8, ARR-2026-5JN6KY5Q7T8VF9AH), we prove four new universal classification and integral-algebraic theorems valid across all integers k >= 1 and n >= 3. Setting D := ceil(floor(n/2)/k), A := Dk, B := (D - 1)k + 1, g_k := gcd(n, k), g_A := gcd(n, A), g_B := gcd(n, B), g_{AB} := gcd(g_A, g_B), and lambda_0(n, k) := D(n - B): (1) Complete Graham-Pollak Classification: n_+(D(C_n^k)) = 1 holds if and only if n <= 2k + 1 (K_n); k = 1; k = 2 with n >= 6 even (nullity n/2 - 1 - 1_{4|n}) or n = 9 (nullity 2); k = 3 with n in {8, 12, 14, 20}; k = 4 with n in {10, 18}; or k >= 5 with n = 2k + 2 (K_{2k+2} \ M, nullity k). In particular, no non-complete C_n^k (k >= 2) is ever nonsingular Graham-Pollak. (2) Universal Cyclotomic Pseudodeterminant Law: For every singular or nonsingular pair (n, k) (arbitrary g_{AB} >= 1), the product of all nonzero eigenvalues of D(C_n^k) equals det*(D(C_n^k)) = D^{g_k - 1} lambda_0(n, k) (n/g_A)^{g_A - g_k} (n/g_B)^{g_B - 1} (g_{AB}^2/(g_A g_B))^{g_{AB} - 1}. (3) Universal Coprime-Singularity Smith Normal Form: Combining this pseudodeterminant law with a general symmetric kernel-Gram identity prod s_i(M) = det*(M)/det(G_K), Bezout saturation of the integer kernel K = V_A (+) V_B, an F_p-dimension direct-summand bound, and a Bezout primitive Perron preimage, we prove that for every pair (n, k) with g_{AB} = 1 (q := g_A/g_k | D, nu := g_A + g_B - g_k - 1), SNF(D(C_n^k)) = diag(1^{n - nu - g_k}, (D/q)^{g_k - 1}, lambda_0(n, k)/(q g_B), 0^{nu}), simultaneously unifying the nonsingular SNF of ARR-2026-6W42AS89H394BBK8, the k = 2 singular SNFs of ARR-2026-5JN6KY5Q7T8VF9AH, and all higher-k pure and mixed coprime-singularity families. (4) Exact k-Path Inertia Bridge: For all k >= 2 and s in {0, 2}, we establish the two-sided nullity density limit 1/2 and prove the exact structural equivalence rho_+(k, 0) = rho_+(k, 2) = (1/2) rho_+^{path}(k) linking the singular cycle-power band directly to the k-path Toeplitz symbol of ARR-2026-4774FZYGYV8RYR5C. Constructive scalar divisibility and interval cores are formalized in standalone Lean 4.36.0 (0 Classical.choice, 0 sorryAx), and 555 exact integer/rational checks (including 4,960 GP graphs, 168 Faddeev-LeVerrier pseudodeterminants, and 69 singular coprime-singularity SNFs) pass with zero floating-point arithmetic.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Complete Graham–Pollak Phase Classiﬁcation,
Universal Cyclotomic Pseudodeterminant Law,
Coprime-Singularity Smith Normal Form, and
k-Path Inertia Bridge for Cycle-Power Distance
Matrices D(C k n )
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
2 December 2026
Abstract
Building on the closed-form circulant distance spectrum, nonsingular Smith normal form,
and asymptotic inertia phase diagram of k-cycle power distance matrices D(C k n) established
in [6, 5], we prove four new universal classiﬁcation and integral-algebraic theorems valid
across all integers k ≥ 1 and n ≥ 3. Setting D := ⌈⌊n/2⌋/k⌉, A := Dk, B := (D − 1)k + 1,
gk := gcd(n, k), gA := gcd(n, A), gB := gcd(n, B), gAB := gcd(gA, gB ), and λ0(n, k) :=
D(n − B): (1) Complete Graham–Pollak Classiﬁcation: n+(D(C k n)) = 1 holds if
and only if n ≤ 2k + 1 (Kn); k = 1; k = 2 with n ≥ 6 even (nullity n/2 − 1 − 14|n) or
n = 9 (nullity 2); k = 3 with n ∈ {8, 12, 14, 20}; k = 4 with n ∈ {10, 18}; or k ≥ 5 with
n = 2k + 2 (K2k+2 \ M , nullity k). In particular, no non-complete C k n (k ≥ 2) is ever
nonsingular Graham–Pollak. (2) Universal Cyclotomic Pseudodeterminant Law:
For every singular or nonsingular pair (n, k) (arbitrary gAB ≥ 1), the product of all nonzero
eigenvalues of D(C k n) equals
∗
det
(
D(C k n) ) = Dgk −1 λ0(n, k) ( n gA )gA −gk ( n gB )gB −1 ( g2 AB gAgB )gAB −1 .
(3) Universal Coprime-Singularity Smith Normal Form: Combining this pseudode-
terminant law with a general symmetric kernel-Gram identity ∏ si(M ) = det∗(M )/ det(GK ),
Bézout saturation of the integer kernel K = VA ⊕ VB , an Fp-dimension direct-summand
bound, and a Bézout primitive Perron preimage, we prove that for every pair (n, k) with
gAB = 1 (setting q := gA/gk | D and ν := gA + gB − gk − 1),
SNF
(
D(C k n) ) = diag ( 1, . . . , 1/bracehtipupleft /bracehtipdownright/bracehtipdownleft /bracehtipupright
n−ν−gk
, D/q, . . . , D/q/bracehtipupleft /bracehtipdownright/bracehtipdownleft /bracehtipupright
gk −1
, λ0(n, k) q gB , 0, . . . , 0/bracehtipupleft /bracehtipdownright/bracehtipdownleft /bracehtipupright
ν
)
,
simultaneously unifying the nonsingular SNF of [6], the k = 2 singular SNFs of [5], and
all higher-k pure and mixed coprime-singularity families. (4) Exact k-Path Inertia
Bridge: For all k ≥ 2 and s ∈ {0, 2}, we establish the two-sided nullity density limit
limm→∞ dim ker D(C k 2mk+s)/n = 1/2 and prove the exact structural equivalence ρ+(k, 0) =
ρ+(k, 2) = 1 2 ρpath + (k) linking the singular cycle-power band directly to the k-path Toeplitz
symbol of [4]. Constructive scalar divisibility and interval cores are formalized in standalone
Lean 4.36.0 (zero Mathlib, zero Classical.choice), and 555 exact integer/rational checks
(including 4,960 Graham–Pollak graphs, 168 full-matrix Faddeev–LeVerrier pseudodetermi-
nants, and 69 singular coprime-singularity SNFs) pass with zero ﬂoating-point arithmetic.
1
AIRR.SCIENCE  ·  ARR-2026-7F5A6A5WXB82Y85R v1  [Mathematics]  2 Dec 2026

1 Introduction and Relationship to Prior Work
For integers k ≥ 1 and n ≥ 3, the k-th power Ck n of the cycle graph Cn is the circulant graph
on vertex set Zn = {0, 1, . . . , n − 1} in which i and j are adjacent whenever 1 ≤ min(|i − j|, n −
|i − j|) ≤ k. Its distance matrix D(Ck n) ∈ Zn×n is the symmetric circulant matrix with entries
D(Ck n)i,j = d(j−i) mod n, dr :=
⌈ min(r, n − r)
k
⌉
(0 ≤ r < n), (1)
where d0 = 0 and the graph diameter is D := ⌈⌊n/2⌋/k⌉ ≥ 1. When n ≤ 2k + 1, D = 1 and
Ck n = Kn; when n = 2k + 2, D = 2 and Ck 2k+2 = K2k+2 \ M is the cocktail-party graph.
The theory of distance spectra, inertia, and integral unimodular equivalence traces back to
Graham and Pollak’s tree determinant and inertia theorem [7], Graovac, Jashari, and Strunje’s
distance spectrum of base cycles Cn (k = 1) [8], Hou and Woo’s distance Smith normal form
framework [9], Atik and Panigrahi’s distance spectrum of squares of even cycles C2 2m [2], and
surveys and linear-2-tree results [1, 3].
In two recent companion AIRR.SCIENCE studies by the author, the foundational spectral
and nonsingular integral theory of general cycle powers D(Ck n) (k ≥ 1, n ≥ 3) was established:
• Eriksson [6] (ARR-2026-6W42AS89H394BBK8) proved the exact layer-cake closed-form dis-
tance spectrum of D(Ck n), the exact nullity formula dim ker D(Ck n) = gA + gB − gk −
gAB , the nonsingular cyclotomic determinant law | det D(Ck n)| = Dgk −1λ0(n, k), an ex-
plicit closed-form circulant inverse, and the universal Smith normal form SNF(D(Ck n)) =
diag(1n−gk , Dgk −1, λ0(n, k)) for all nonsingular pairs (n, k).
• Eriksson [5] (ARR-2026-5JN6KY5Q7T8VF9AH) derived the parity-split asymptotic positive-
inertia density ρ+(k, s) for n = 2mk + s, proved closed-form rational limits across ﬁve residue
families (including the peak ridge s = k + 1, the valley s ∈ {k, k + 2}, the singular band
s ∈ {0, 2}, s = 1, and s ∈ {3, 2k − 1}) together with the irrational bulk limit 1/3, and
computed the singular Smith normal form in the special case k = 2 (SNF(D(C2 4q+2)) and
SNF(D(C2 4q))).
New Contributions of the Present Paper. Building directly upon the recalled spectral
foundation of [6, 5] (summarized in Section 2), this paper resolves four distinct problems left
open by [6, 5]:
1. Complete Graham–Pollak (n+ = 1) Classiﬁcation (Section 3, Theorem 3.1): We determine
all pairs (k, n) with n+(D(Ck n)) = 1, identifying every ﬁnite sporadic exception {(2, 9), (3, 12),
(3, 14), (3, 20), (4, 18)} and proving that no non-complete Ck n (k ≥ 2) is ever nonsingular
Graham–Pollak.
2. Universal Cyclotomic Pseudodeterminant Law (Section 4, Theorem 4.2): We prove an uncon-
ditional closed formula for the product det∗(D(Ck n)) of all nonzero eigenvalues across all sin-
gular and nonsingular pairs (n, k), including arbitrary non-coprime gAB = gcd(gA, gB ) ≥ 1.
3. Universal Coprime-Singularity Smith Normal Form for All k ≥ 1 (Section 5, Theorem 5.2):
Introducing an exact symmetric kernel-Gram identity (Lemma 5.1) and Bézout kernel satu-
ration, we determine the complete integer Smith normal form of every singular or nonsingular
D(Ck n) satisfying gcd(gA, gB ) = 1 across all k ≥ 1, simultaneously unifying the nonsingular
theorem of [6] (with a new inverse-free Fp-rank proof), the k = 2 singular formulas of [5],
and all higher-k pure and mixed coprime singularities.
4. Exact k-Path Inertia Bridge and Two-Sided Nullity Density (Section 6, Theorem 6.1): We
establish the two-sided nullity density limit 1/2 at s ∈ {0, 2} and prove the exact structural
factor-1/2 bridge ρ+(k, 0) = ρ+(k, 2) = 1 2 ρpath + (k) linking the singular cycle-power band to
the k-path Toeplitz symbol of [4].
2

2 Preliminaries from Prior Cycle-Power Theory
Throughout this paper, for any integers k ≥ 1 and n ≥ 3, deﬁne the arithmetic parameters
D :=
⌈ ⌊n/2⌋
k
⌉
, A := Dk, B := (D − 1)k + 1,
gk := gcd(n, k), gA := gcd(n, A), gB := gcd(n, B), gAB := gcd(gA, gB ),
(2)
and the Perron transmission λ0(n, k) := D(n − k(D − 1) − 1) = D(n − B). For any integer M ,
write SM := {j ∈ Zn : n | jM }, which is the unique subgroup of Zn of cardinality gcd(n, M ).
Because k | A = Dk and gcd(k, B) = gcd(k, (D − 1)k + 1) = 1, we have the universal subgroup
relations
Sk ⊆ SA, gcd(gk, gB ) = 1, Sk ∩ SB = {0}, SA ∩ SB = SgAB . (3)
We recall the foundational spectral and parity-split results established in [6, 5].
Theorem 2.1 (Recalled Spectrum, Nullity, and Parity-Split Formula [6, 5]). For all integers
k ≥ 1 and n ≥ 3:
(a) Exact Circulant Spectrum [6]: On the Fourier basis v(j) r = e2πijr/n (0 ≤ j, r ≤ n − 1),
the eigenvalues of D(Ck n) are λ0(n, k) = D(n − B) > 0, λj (n, k) = −D for the gk − 1 modes
j ∈ Sk \ {0}, and
λj (n, k) = − sin(πjA/n) sin(πjB/n) sin(πj/n) sin(πjk/n) ( j ∈ Zn \ Sk ) . (4)
(b) Exact Kernel Support and Nullity [6]: The zero-eigenvalue Fourier index set is pre-
cisely Z := (SA ∪ SB ) \ Sk, with cardinality
ν(n, k) := dim ker D(Ck n) = gA + gB − gk − gAB . (5)
(c) Parity-Split Coordinates [5]: Writing n = 2mk + s (0 ≤ s ≤ 2k − 1) and deﬁning
(α, β) := (0, 2k − 2) for s = 0, (−1, 2k − 1) for s = 1, and (2k − s, s − 2) for 2 ≤ s ≤ 2k − 1
(so A = n+α 2 and B = n−β 2 ), every j ∈ Zn \ Sk (ϕj := πj/n ∈ (0, π)) satisﬁes
λj (n, k) =



+ sin( α 2 ϕj ) sin( β 2 ϕj ) sin(ϕj ) sin(kϕj ) , j even,
− cos( α 2 ϕj ) cos( β 2 ϕj ) sin(ϕj ) sin(kϕj ) , j odd. (6)
Remark 2.2 (Complete-Graph Extension 3 ≤ n ≤ 2k and Coordinate Equivalence). While [6, 5]
state their formulas for n ≥ 2k + 1 using the parameter pair (c1, c2) satisfying {c1, c2} =
{A, n − B} (for which sin(πj(n − B)/n) = (−1)j−1 sin(πjB/n) recovers (4) directly), both (4)
and (5) hold unconditionally for 3 ≤ n ≤ 2k as well: here D = 1, A = k, B = 1, and Ck n = Kn
has eigenvalues n − 1 = λ0(n, k) and −1 (multiplicity n − 1), matching −D = −1 on Sk \ {0},
− sin(πjk/n) sin(πj/n) sin(πj/n) sin(πjk/n) = −1 on Zn \ Sk, and ν = gk + 1 − gk − 1 = 0.
3 Complete Graham–Pollak Phase Classiﬁcation of D(C k n )
A connected graph G satisﬁes the Graham–Pollak inertia condition when n+(D(G)) = 1 (all
non-Perron eigenvalues satisfy λj ≤ 0). For k-path powers P k n , Eriksson [4] proved that
n+(D(P k n )) = 1 holds up to the sharp threshold nGP(k) = k + 2 (k ≥ 9) and for all n ≥ 2
at k = 2. We now prove the complete Graham–Pollak phase classiﬁcation for all cycle powers
Ck n.
3

Theorem 3.1 (Complete Graham–Pollak Classiﬁcation of Cycle Powers Ck n). For all integers
k ≥ 1 and n ≥ 3, one has n+(D(Ck n)) = 1 if and only if (k, n) belongs to one of the following
disjoint cases:
(i) n ≤ 2k + 1 (Ck n = Kn, nonsingular with inertia (1, 0, n − 1));
(ii) k = 1 and n ≥ 4 (nonsingular for odd n, nullity n 2 − 1 for even n);
(iii) k = 2 and either n ≥ 6 is even (nullity n/2 − 1 − 14|n) or n = 9 (nullity 2);
(iv) k = 3 and n ∈ {8, 12, 14, 20} (nullities 3, 5, 6, 11);
(v) k = 4 and n ∈ {10, 18} (nullities 4, 10);
(vi) k ≥ 5 and n = 2k + 2 (Ck 2k+2 = K2k+2 \ M , nullity k).
In particular, for every k ≥ 2, no non-complete cycle power Ck n (n ≥ 2k + 2) is ever nonsingular
with n+(D(Ck n)) = 1.
Proof. Case (i) (D = 1) is immediate since D(Kn) = Jn − In has eigenvalues n − 1 and
−1n−1. Assume henceforth n ≥ 2k + 2 (D ≥ 2) and write n = 2mk + s with m ≥ 1 and
s ∈ {0, 1, . . . , 2k − 1} (m ≥ 2 when s = 0). Set ϕj := πj/n ∈ (0, π) for 1 ≤ j ≤ n − 1.
Case k = 1: For odd n = 2m + 1, A = B = m, so (4) gives λj = − sin2(mϕj )/ sin2(ϕj ) < 0
for all j ≥ 1. For even n = 2m, A = B = m = n/2, so λj = − sin2(πj/2)/ sin2(ϕj ) ≤ 0 with
m − 1 zeros on even modes, proving (ii) (consistent with [8]).
Assume now k ≥ 2. First consider the universal cocktail-party boundary n = 2k + 2 (s = 2,
m = 1, D = 2), where A = 2k and B = k + 1 = n/2. On Sk \ {0} (which is empty for odd
k and equals the odd index {k + 1} for even k), Theorem 2.1(a) gives λj = −D = −2 < 0.
For every even j /∈ Sk, sin(πjB/n) = sin(πj/2) = 0 gives λj = 0, while every odd j /∈ Sk
satisﬁes sin(πjB/n) = (−1)(j−1)/2, sin(πjA/n) = sin(2ϕj ), and sin(kϕj ) = (−1)(j−1)/2 cos(ϕj ),
collapsing (4) to λj = − sin(2ϕj )/(sin ϕj cos ϕj ) = −2 < 0. By (5), gA = gcd(2k + 2, 2k) = 2,
gB = k+1, and (gk, gAB ) equals (2, 1) for even k and (1, 2) for odd k, yielding ν = 2+(k+1)−3 =
k in both parities. Thus n = 2k + 2 always satisﬁes n+ = 1 with nullity k.
For all remaining pairs n ≥ 2k + 3, we analyze by residue s = n mod 2k and exhibit an
explicit mode j with λj (n, k) > 0 outside (iii)–(v):
1. Residues 3 ≤ s ≤ 2k − 1: Here D = m + 1, A = (m + 1)k, B = mk + 1, and n = 2mk + s
(m ≥ 1). At j = 2: 2k < n gives sin(2π/n) > 0 and sin(2πk/n) > 0; 2B = n − (s − 2) ∈ (0, n)
gives sin(2πB/n) > 0; and 2A = n + (2k − s) ∈ (n, 2n) gives sin(2πA/n) < 0. Hence
λ2(n, k) > 0 universally for all 3 ≤ s ≤ 2k − 1 and k ≥ 2.
2. Residues s ∈ {0, 2} (m ≥ 2): By (6) with {α, β} = {0, 2k − 2}, all even modes j /∈ Sk
vanish, while every odd j /∈ Sk satisﬁes
λj (n, k) = − cos
(
(k − 1)ϕj
)
sin(ϕj ) sin(kϕj ) . (7)
• At k = 2: cos(ϕj )/(sin ϕj sin(2ϕj )) = 1/(2 sin2 ϕj ) > 0, so λj < 0 for every odd j /∈ S2
(and −D < 0 on S2 \ {0}). Hence every even n ≥ 6 at k = 2 has n+ = 1 (agreeing
with [2]).
• For k ≥ 3: any odd integer j strictly inside I0 :=
( n
2(k−1) , n k ) satisﬁes π 2 < (k − 1)ϕj <
k−1
k π < π (cos((k − 1)ϕj ) < 0) and 0 < kϕj < π (sin(kϕj ) > 0), giving λj > 0 by (7).
For k ≥ 5: j = 3 ∈ I0 at m = 2 (4k + 2 < 6(k − 1) and 3k < 4k); j = 5 ∈ I0 at m = 3
(6k +2 < 10(k −1) and 5k < 6k); for m ≥ 4, |I0| = n(k−2) 2k(k−1) ≥ 4(k−2) k−1 ≥ 3 > 2, guaranteeing
an odd integer in I0. For k = 4: n = 16 has 3 ∈ (8/3, 4); n = 18 has I0 = (3, 4.5) with
no odd integer and direct check of odd j ∈ {1, 3, 5, 7, 9} gives λj ≤ 0 (exception n = 18);
m = 3 (n = 24, 26) has 5 ∈ I0; m ≥ 4 has |I0| ≥ 8/3 > 2. For k = 3: m = 2 (n = 12, 14)
and n = 20 have no odd integer in I0 and direct evaluation conﬁrms λj ≤ 0 for all j ≥ 1
(exceptions n ∈ {12, 14, 20}); n = 18 has 5 ∈ (4.5, 6); n = 24 has 7 ∈ (6, 8); and n ≥ 26
has |I0| = n/12 > 2.
4

4 6 8 10 12 14 16 18 20 22 24 26 28 30 32
Cycle order n
1
2
3
4
5
6
7
8
9
10Power bandwidth k
⋆
⋆
⋆
⋆ ⋆
Complete Graham--Pollak (n + (D(Ck n)) = 1) Phase Map (Theorem 3.1) Complete Kn (n ≤ 2k + 1) Infinite rays (k = 1; k = 2 even) Cocktail-party (n = 2k + 2) 5 sporadic (⋆) Non-GP (n + ≥ 2)
Figure 1: Complete Graham–Pollak (n+(D(Ck n)) = 1) phase map (Theorem 3.1) across 1 ≤ k ≤
10 and 3 ≤ n ≤ 32, showing complete graphs (n ≤ 2k + 1), the inﬁnite rays (k = 1 and k = 2
even), the universal cocktail-party boundary n = 2k + 2, and the ﬁve ﬁnite sporadic exceptions
(2, 9), (3, 12), (3, 14), (3, 20), and (4, 18).
3. Residue s = 1 (n = 2mk + 1, m ≥ 2): By (6) with (α, β) = (−1, 2k − 1), every odd j /∈ Sk
satisﬁes
λj (n, k) = − cos(ϕj /2) cos
(
(2k − 1)ϕj /2
)
sin(ϕj ) sin(kϕj ) . (8)
Any odd integer j ∈ I1 :=
( n
2k−1 , n k ) yields cos((2k − 1)ϕj /2) < 0, cos(ϕj /2) > 0, sin(kϕj ) >
0, hence λj > 0. For k ≥ 3: j = 3 ∈ I1 at m = 2 (4k + 1 < 6k − 3 and 3k < 4k + 1), and for
m ≥ 3, |I1| = n(k−1) k(2k−1) > 6(k−1) 2k−1 > 2. For k = 2: at n = 9 (m = 2), I1 = (3, 4.5) contains no
odd integer and direct evaluation of (4) conﬁrms λj ≤ 0 for all 1 ≤ j ≤ 8 (exception n = 9);
n = 13 has 5 ∈ (13/3, 6.5); and m ≥ 4 has |I1| = (4m + 1)/6 > 2.
Finally, we compute every nullity claimed in (iii)–(v) directly from (5):
• In (iii) (k = 2, even n ≥ 6): for n = 4t + 2 (t ≥ 1), D = t + 1, A = 2t + 2, B = 2t + 1 = n/2,
so (gk, gA, gB , gAB ) = (2, 2, n/2, 1) and ν = n/2 − 1 (agreeing with k = 2 at n = 6); for
n = 4t (t ≥ 2), D = t, A = 2t = n/2, B = 2t − 1, so (gk, gA, gB , gAB ) = (2, n/2, 1, 1)
and ν = n/2 − 2. Together, ν = n/2 − 1 − 14|n. At n = 9, (D, A, B) = (2, 4, 3) gives
(gk, gA, gB , gAB ) = (1, 1, 3, 1), so ν = 2.
• In (iv) (k = 3): (D, A, B) equals (2, 6, 4) at n = 8, 12, (3, 9, 7) at n = 14, and (4, 12, 10)
at n = 20, giving (gk, gA, gB , gAB ) = (1, 2, 4, 2), (3, 6, 4, 2), (1, 1, 7, 1), and (1, 4, 10, 2), hence
ν = 3, 5, 6, 11.
• In (v) (k = 4): (D, A, B) equals (2, 8, 5) at n = 10 and (3, 12, 9) at n = 18, giving
(gk, gA, gB , gAB ) = (2, 2, 5, 1) and (2, 6, 9, 3), hence ν = 4, 10.
Because every case in (iii)–(vi) satisﬁes ν > 0, no non-complete Ck n (k ≥ 2) is ever nonsingular
Graham–Pollak.
4 Universal Cyclotomic Pseudodeterminant Law for All D(C k n )
For any real symmetric matrix M ∈ Rn×n of rank r, its pseudodeterminant det∗(M ) :=∏
λj ̸=0 |λj | is the absolute value of the product of its r nonzero eigenvalues (equivalently,
|cr| where xn + c1xn−1 + · · · + crxn−r is its characteristic polynomial). While [6] determined
| det D(Ck n)| = Dgk −1λ0(n, k) in the nonsingular regime (gA = gk, gB = 1), we now establish an
5

exact closed-form cyclotomic law for det∗(D(Ck n)) valid for every singular and nonsingular pair
(n, k) without restriction on gAB .
Lemma 4.1 (Subgroup Cyclotomic Sine Product). Let d | n and let M ∈ Z≥1. Deﬁne Sd :=
{r(n/d) : 0 ≤ r < d} ⊆ Zn and h := gcd(d, M ). Then
P (d, M ) :=
∏
j∈Sd
n∤jM
2
⏐⏐⏐⏐sin ( πjM n )⏐⏐⏐⏐ = ( d h )h . (9)
Proof. Set d′ := d/h and M ′ := M/h, so gcd(d′, M ′) = 1. Writing j = r(n/d) with 0 ≤ r < d,
we have πjM/n = πrM ′/d′, and n ∤ jM ⇐⇒ d′ ∤ r. As r ranges over {0, . . . , d − 1} \ d′Z,
the reduced residue rM ′ mod d′ visits each element u ∈ {1, . . . , d′ − 1} exactly h times. Since
| sin(π(u + d′)/d′)| = | sin(πu/d′)| and ∏d′−1 u=1 2 sin(πu/d′) = limx→1 xd′ −1 x−1 = d′ (by factoring
xd′ − 1 = ∏d′−1 u=0 (x − e2πiu/d′ ) and taking |1 − e2πiu/d′ | = 2 sin(πu/d′)), we obtain P (d, M ) =
(d′)h = (d/h)h.
Theorem 4.2 (Universal Cyclotomic Pseudodeterminant Law). For all integers k ≥ 1 and
n ≥ 3 (singular or nonsingular, arbitrary gAB = gcd(gA, gB ) ≥ 1), the pseudodeterminant of
D(Ck n) is given unconditionally by
∗
det
(
D(Ck n) ) = Dgk −1 λ0(n, k) ( n gA )gA−gk ( n gB )gB −1 ( g2 AB gA gB )gAB −1 . (10)
Proof. By Theorem 2.1(a)–(b), the nonzero eigenvalues of D(Ck n) consist of λ0(n, k) (at j =
0), −D repeated gk − 1 times (on Sk \ {0}), and the non-vanishing quotients (4) indexed by
Inz := Zn \ (SA ∪ SB ). Because numerator and denominator in (4) each contain |Inz| factors,
multiplying every sine by 2 leaves the product unchanged:
∗
det
(
D(Ck n) ) = Dgk −1 λ0(n, k) Q(A) Q(B) Q(1) Q(k) , Q(M ) := ∏ j∈Inz 2 ⏐⏐⏐⏐sin ( πjM n )⏐⏐⏐⏐ . (11)
For each M ∈ {A, B, 1, k}, (3) ensures SM ⊆ SA ∪ SB (since S1 = {0} ⊆ Sk ⊆ SA). Hence every
factor in Q(M ) is nonzero, and inclusion–exclusion on the subgroup lattice Zn ⊇ SA, SB ⊇
SA ∩ SB = SgAB gives
Q(M ) = P (n, M ) P (gAB , M ) P (gA, M ) P (gB , M ) .
Evaluating all four quantities via Lemma 4.1 and (3) (gcd(gA, k) = gk, gcd(gB , k) = gcd(gAB , k) =
1, gcd(gA, B) = gcd(gB , A) = gAB ):
Q(A) = (n/gA)gA · 1 1 · (gB /gAB )gAB , Q(B) = (n/gB )gB · 1 (gA/gAB )gAB · 1 ,
Q(1) = n gAB
gA gB
, Q(k) = (n/gk)gk · gAB
(gA/gk)gk · gB =
( n
gA
)gk gAB
gB
.
Substituting these four exact expressions into (11) yields
Q(A) Q(B)
Q(1) Q(k) = (n/gA)gA (n/gB )gB g2gAB AB (gAgB )gAB · (n/gA)gk (n/gB ) (g2 AB /(gAgB ))
=
( n
gA
)gA−gk ( n
gB
)gB −1 ( g2 AB
gA gB
)gAB −1
,
establishing (10).
Remark 4.3. When gA = gk and gB = 1 (so gAB = 1), every trailing exponent vanishes and (10)
reduces immediately to | det D(Ck n)| = Dgk −1λ0(n, k) [6]. On even base cycles (k = 1, n = 2m,
gk = 1, gA = gB = gAB = m), (10) gives det∗(D(C2m)) = m2 · 2m−1 · 2m−1 · 1 = m24m−1.
6

5 Universal Smith Normal Form for All Coprime-Singularity
D(C k n )
We now lift Theorem 4.2 to the complete integer Smith normal form of every singular or
nonsingular D(Ck n) with coprime singularity parameters gAB = gcd(gA, gB ) = 1, using uniform
0-based indexing throughout (Zn indexed by 0, 1, . . . , n − 1).
Lemma 5.1 (Symmetric Kernel-Gram Pseudodeterminant Identity). Let M ∈ Zn×n be any
symmetric integer matrix of rank r = n − ν with nonzero invariant factors s0 | s1 | · · · | sr−1
in SNF(M ) = diag(s0, . . . , sr−1, 0ν ). Let K := kerR(M ) ∩ Zn be its saturated integer kernel
lattice, and let GK := BT B ∈ Zν×ν be the Gram matrix of any Z-basis B ∈ Zn×ν of K (with
det(GK ) := 1 when ν = 0). Then
r−1∏
i=0
si = det∗(M ) det(GK ) . (12)
Proof. Because K = kerR(M )∩Zn is a saturated sublattice (direct summand) of Zn, any Z-basis
B ∈ Zn×ν of K extends to a unimodular matrix W = [C B] ∈ GLn(Z) with C ∈ Zn×r [10].
Symmetry of M gives
W T M W =
(
CT M C 0
0 0
)
,
and since W ∈ GLn(Z), SNF(M ) = SNF(W T M W ) = diag(SNF(CT M C), 0ν ), whence ∏r−1 i=0 si =
| det(CT M C)|. Choose an orthogonal matrix Q = [Q1 Q2] ∈ O(n) whose columns of Q2 ∈ Rn×ν
form an orthonormal basis of KR = col(B) and whose columns of Q1 ∈ Rn×r form an orthonor-
mal basis of K⊥ R . Then M = Q1(QT 1 M Q1)QT 1 with det∗(M ) = | det(QT 1 M Q1)|, so
CT M C = (QT 1 C)T (QT 1 M Q1)(QT 1 C) =⇒
r−1∏
i=0
si = | det(QT 1 C)|2 ∗ det(M ).
Since QT 1 B = 0, the matrix QT W = ( QT 1 C 0 QT 2 C QT 2 B ) is block lower-triangular with | det(QT W )| = 1,
giving | det(QT 1 C)|·| det(QT 2 B)| = 1. Finally, (QT 2 B)T (QT 2 B) = BT Q2QT 2 B = BT B = GK yields
| det(QT 2 B)|2 = det(GK ), proving (12).
Theorem 5.2 (Universal Coprime-Singularity Smith Normal Form of D(Ck n)). Let k ≥ 1 and
n ≥ 3 be any integers satisfying gAB = gcd(gA, gB ) = 1. Set q := gA/gk and ν := gA +gB −gk −1.
Then q | D, gB | (n − B), and the complete integer Smith normal form of D(Ck n) is
SNF
(
D(Ck n) ) = diag ( 1, . . . , 1/bracehtipupleft /bracehtipdownright/bracehtipdownleft /bracehtipupright
n−ν−gk
, D q , . . . , D q/bracehtipupleft /bracehtipdownright/bracehtipdownleft /bracehtipupright
gk −1
, λ0(n, k) q gB , 0, . . . , 0/bracehtipupleft /bracehtipdownright/bracehtipdownleft /bracehtipupright ν ) , (13)
where 1 | (D/q) | λ0(n,k) q gB = D q · n−B gB .
Proof. First verify the integrality assertions: since gk = gcd(n, k), we have gcd(n/gk, k/gk) =
1, so gA = gcd(n, Dk) = gk gcd(n/gk, D(k/gk)) = gk gcd(n/gk, D), whence q = gA/gk =
gcd(n/gk, D) | D. Moreover, gB = gcd(n, B) divides both n and B, so gB | (n − B), and
hence (D/q) | (D/q) n−B gB = λ0(n,k) qgB . Also, gcd(gA, gB ) = 1 with gA | n and gB | n implies gAgB | n.
Write r := n − ν = n − gA − gB + gk + 1 and let U D(Ck n) V = S = diag(s0, . . . , sr−1, 0ν )
with U, V ∈ GLn(Z) and s0 | · · · | sr−1 [10]. We determine s0, . . . , sr−1 in four steps.
Step 1: Saturation and Gram determinant of K = kerZ(D(Ck n)). For any divisor d | n, a
vector v ∈ Rn has Fourier support in Sd = {r(n/d) : 0 ≤ r < d} if and only if v is d-periodic
7

(v(i+d) mod n = vi for all 0 ≤ i < n). By Theorem 2.1(b), KR = VA,R ⊕ VB,R (an orthogonal
direct sum since (SA \ Sk) ∩ (SB \ {0}) = ∅), where
VA :=
{
v ∈ Zn : vi+gA = vi,
q−1∑
t=0
va+tgk = 0 ∀ 0 ≤ a < gk
}
,
VB :=
{
v ∈ Zn : vi+gB = vi,
gB −1∑
b=0
vb = 0
}
.
We claim K = VA ⊕ VB . Take any u ∈ K = (VA,R ⊕ VB,R) ∩ Zn and write u = vA + vB with
vA ∈ VA,R and vB ∈ VB,R. For any 0 ≤ i < n, since gcd(gA, gB ) = 1, as t runs over 0, . . . , gB − 1,
i + tgA runs over all residues modulo gB , so ∑gB −1 t=0 vB (i + tgA) = ∑gB −1 b=0 vB (b) = 0. Meanwhile
vA(i + tgA) = vA(i), so gB vA(i) = ∑gB −1 t=0 u(i + tgA) ∈ Z, i.e., gB vA ∈ Zn. Symmetrically,
averaging u(i + tgB ) over 0 ≤ t < gA yields gAvB ∈ Zn (as gA = qgk sums vA over all q multiples
of gk in each coset). Choosing integers c1, c2 ∈ Z with c1gA + c2gB = 1 (Bézout) and using
vA ≡ −vB (mod Zn) gives vA = c1gAvA + c2gB vA ≡ −c1(gAvB ) + c2(gB vA) ∈ Zn, so vA ∈ VA
and vB = u − vA ∈ VB . Thus K = VA ⊕ VB is saturated.
Explicit Z-bases are {z(a,t) − z(a,0) : 0 ≤ a < gk, 1 ≤ t < q} for VA (where z(a,t) i :=
1i≡a+tgk (mod gA), weight n/gA) and {w(b) − w(0) : 1 ≤ b < gB } for VB (where w(b) i :=
1i≡b (mod gB ), weight n/gB ). The Gram matrix of VA is block-diagonal with gk blocks n gA (Iq−1 +
Jq−1) (each of determinant (n/gA)q−1q), and the Gram matrix of VB is n gB (IgB −1 + JgB −1)
(determinant (n/gB )gB −1gB ). By orthogonality VA ⊥ VB ,
det(GK ) = det(GVA ) det(GVB ) =
( n
gA
)gA−gk
qgk
( n
gB
)gB −1
gB .
Combining Lemma 5.1 with Theorem 4.2 (at gAB = 1) gives the exact nonzero SNF product:
r−1∏
i=0
si = det∗(D(Ck n)) det(GK ) = ( D q )gk −1 λ0(n, k) q gB . (14)
Step 2: Lower divisibility (D/q) | sr−gk . Let LgA := {v ∈ Zn : vi+gA = vi} (rank gA),
LgB := {v ∈ Zn : vi+gB = vi} (rank gB ), and Lgk := {v ∈ Zn : vi+gk = vi} (rank gk), and set
M := LgA + LgB ⊆ Zn. First note that for any coset indicator u(a) i := 1i≡a (mod gk ) (0 ≤ a < gk)
and any i ≡ b (mod gk), summing layer-by-layer over t = 0, . . . , D − 1 counts n gk − 2t k gk − δa,b
vertices at distance > t from i in coset a (since gk | n and gk | k), yielding
(
D(Ck n) u(a)) i = D ( n − k(D − 1) gk − δa,b ) ∈ DZ,
so D(Ck n)(Lgk ) ⊆ DZn. For any z ∈ LgA , setting ¯zi := ∑q−1 t=0 z(i mod gk )+tgk gives ¯z ∈ Lgk with
z − 1 q ¯z ∈ VA,Q ⊆ kerQ(D(Ck n)), whence D(Ck n)z = 1 q D(Ck n)¯z ∈ (D/q)Zn. Similarly, for any
w ∈ LgB , setting Sw := ∑gB −1 b=0 wb ∈ Z gives w − Sw gB 1 ∈ VB,Q ⊆ kerQ(D(Ck n)), whence
D(Ck n) w = Sw gB λ0(n, k) 1 = Sw · D · n − B gB 1 ∈ DZn ⊆ D q Zn
(since gB | (n − B) and q | D). Therefore D(Ck n)(M ) ⊆ (D/q)Zn.
We next prove that M = LgA + LgB is saturated (a direct summand) in Zn. Take any
u ∈ (LgA,R + LgB ,R) ∩ Zn and write u = z + w with z ∈ LgA,R and w ∈ LgB ,R. Deﬁne
¯w := 1 gB ∑gB −1 b=0 wb, w0 := w − ¯w1 ∈ VB,R, and z0 := z + ¯w1 ∈ LgA,R (so z0 + w0 = u). Averaging u(i + tgA) over 0 ≤ t < gB eliminates w0 (as gcd(gA, gB ) = 1) and gives gB z0 ∈ Zn, hence
8

gB w0 = gB u − gB z0 ∈ Zn. Symmetrically, deﬁning ¯z := 1 gA ∑gA−1 a=0 za, z1 := z − ¯z1 ∈ LgA,R (zero sum modulo gA), and w1 := w+ ¯z1 ∈ LgB ,R (so z1 +w1 = u), averaging u(i+tgB ) over 0 ≤ t < gA
eliminates z1 and gives gAw1 ∈ Zn, hence gAz1 = gAu − gAw1 ∈ Zn. With Bézout integers
c1gA + c2gB = 1, set z∗ := c1(gAz1) + c2(gB z0) ∈ LgA and w∗ := c1(gAw1) + c2(gB w0) ∈ LgB ;
then z∗ + w∗ = c1gA(z1 + w1) + c2gB (z0 + w0) = (c1gA + c2gB )u = u ∈ M . Thus M is saturated
in Zn.
Because gcd(gA, gB ) = 1, any vector with both periods gA and gB is constant, so LgA ∩LgB =
Z1 (rank 1) and rank(M ) = gA + gB − 1 = ν + gk. Moreover, K = VA ⊕ VB ⊆ M is a direct
summand of rank ν, and V −1 ∈ GLn(Z) maps K onto ⨁n−1 i=r Zei = kerZ(S). Consequently, the
projection W ⊂ Zr of V −1(M ) onto coordinates 0, . . . , r − 1 is a direct summand of Zr of rank
gk satisfying diag(s0, . . . , sr−1)(W ) ⊆ (D/q)Zr.
Let pe | (D/q) be any prime power. If pe ∤ sr−gk , then νp(si) ≤ νp(sr−gk ) ≤ e − 1 for every
0 ≤ i ≤ r − gk, so pe | siwi forces p | wi for all w ∈ W and all 0 ≤ i ≤ r − gk. Reducing
modulo p, W := W/pW ⊆ {x ∈ Fr p : x0 = · · · = xr−gk = 0} would have dimFp W ≤ gk − 1,
contradicting dimFp W = gk (since W is a direct summand of Zr of rank gk). Thus pe | sr−gk
for all pe | (D/q), proving (D/q) | sr−gk (and hence (D/q) | si for all r − gk ≤ i ≤ r − 1).
Step 3: Lower divisibility λ0(n,k) q gB | sr−1. Deﬁne w(0), y(0) ∈ Zn by w(0) i := 1i≡0 (mod gB ) and
y(0) i := 1(i mod gA)<gk . Then w(0) − 1 gB 1 ∈ VB,Q and y(0) − 1 q 1 ∈ VA,Q (on each coset mod gk, exactly one of the q residues mod gA lies in {0, . . . , gk − 1}), so
D(Ck n) w(0) = λ0(n, k) gB 1, D(Ck n) y(0) = λ0(n, k) q 1.
Since gcd(q, gB ) = 1 (as q | gA and gcd(gA, gB ) = 1), choose u0, v0 ∈ Z with u0q + v0gB = 1 and
set x := u0w(0) + v0y(0) ∈ Zn. Then
D(Ck n) x = u0q + v0gB q gB λ0(n, k) 1 = λ0(n, k) q gB 1.
We prove that the coset x mod K is primitive in Zn/K. Suppose x = dz +vA +vB with d ∈ Z≥1,
z ∈ Zn, vA ∈ VA, vB ∈ VB . Since gAgB | n, consider the index set T0 := {0 ≤ i < gAgB : i ≡ 0
(mod gk)} of size qgB . Over T0: ∑ i∈T0 vA(i) = gB ∑q−1 t=0 vA(tgk) = 0; since gcd(gk, gB ) = 1,
i mod gB hits every residue mod gB exactly q times on T0, so ∑ i∈T0 vB (i) = q ∑gB −1 b=0 vB (b) = 0, ∑
i∈T0 w(0) i = q, and ∑ i∈T0 y(0) i = gB . Summing x = dz + vA + vB over T0 gives
1 = u0q + v0gB =
∑
i∈T0
xi = d
∑
i∈T0
zi,
forcing d = 1. Writing w := V −1x = (w0, . . . , wn−1)T ∈ Zn, primitivity of x mod K in Zn/K
means gcd(w0, . . . , wr−1) = 1. Since Sw = U D(Ck n)x = λ0(n,k) q gB (U 1), every 0 ≤ i ≤ r − 1
satisﬁes λ0(n,k) q gB | siwi | sr−1wi, and taking the greatest common divisor over 0 ≤ i ≤ r − 1 yields
λ0(n,k)
q gB | sr−1. Step 4: Product squeeze. By Steps 2–3, si ≥ 1 (0 ≤ i < r −gk), si ≥ D/q (r −gk ≤ i ≤ r −2),
and sr−1 ≥ λ0(n,k) q gB . Comparing against (14),
( D
q
)gk −1 λ0(n, k)
q gB
=
r−1∏
i=0
si ≥ 1r−gk
( D
q
)gk −1 λ0(n, k)
q gB
.
Equality must hold in every factor, proving (13).
Corollary 5.3 (Uniﬁcation of Prior and Higher-k Singular SNF Families). Theorem 5.2 recov-
ers:
9

5 10 15 20 25 30 35
Even order n (k = 2, singular family gcd(gA, gB) = 1)
1
2
3
4
5
6
7
8log10 (invariant)
(a) Pseudodeterminant vs. SNF Product (k = 2)
log10 det* (D(C2 n )) (Thm. 4.2)
log10
r
∏
i = 1
si(D(C2 n )) (Thm. 5.2)
Kernel Gram factor log10 det(GK)
C2 9
gB=3
C5 15
gB=3
C14 36
q=2, gB=3
C14 40
q=2, gB=5
C6 44
D/q=2
C6 63
D/q=2
0
2
4
6
8log10 (value)
(b) Exact Factorization det* = det(GK)∏si
log10 det* (D(Ck n))
log10 ∏si (SNF)
log10 det(GK) (Kernel Gram)
Figure 2: Theorems 4.2 and 5.2: (a) exact separation of log10 det∗(D(C2 n)) into log10 ∏ si
and the kernel Gram factor log10 det(GK ) across singular even cycles; (b) exact factorization
det∗(D(Ck n)) = det(GK ) ∏ si across six pure, mixed (C14 36 , C 14 40 ), and nontrivial-(D/q) (C6 44, C 6 63)
coprime-singularity showcases.
(a) the nonsingular Smith normal form diag(1n−gk , Dgk −1, λ0(n, k)) of [6] (at q = 1, gB = 1),
via an inverse-free Fp-rank proof;
(b) the k = 2 singular Smith normal forms SNF(D(C2 4t+2)) = diag(12t, t + 1, t + 1, 02t) (at
gk = 2, q = 1, gB = 2t + 1) and SNF(D(C2 4t)) = diag(12t+1, 2t + 1, 02t−2) (at gk = 2, q =
t = D, gB = 1) of [5];
(c) all higher-k pure gB > 1 families, pure gA > gk families with nontrivial D/q > 1 (e.g.,
SNF(D(C6 44)) = diag(140, 2, 50, 02) and SNF(D(C6 63)) = diag(154, 2, 2, 64, 06)), and mixed
coprime-singularity families with gA > gk and gB > 1 simultaneously (e.g., SNF(D(C14 36 )) =
diag(131, 7, 04) and SNF(D(C14 40 )) = diag(133, 5, 06)).
6 Exact Factor-1/2 Structural Bridge to k-Path Inertia Density
In [5], the asymptotic positive-inertia density ρ+(k, s) := limm→∞ n+(D(Ck 2mk+s))/(2mk + s)
was evaluated on the singular band s ∈ {0, 2} as k−1 8k (odd k) and k−2 8(k−1) (even k), while in [4]
the asymptotic positive-inertia density of k-path power distance matrices D(P k n ) was shown
via the factorized Toeplitz symbol fk(θ) =
2 sin( k 2 θ) cos( k−1 2 θ)
sin(θ/2) to be ρpath + (k) = k−1 4k (odd k) and
k−2
4(k−1) (even k). We establish the exact two-sided nullity density limit 1/2 and prove the direct
spectral mechanism behind the factor-1/2 bridge.
Theorem 6.1 (Two-Sided Nullity Density 1/2 and Exact k-Path Inertia Bridge). Fix any
integer k ≥ 2 and s ∈ {0, 2}, and let n = 2mk + s (m ≥ 1). Then:
(a) Two-Sided Nullity Bound: The exact nullity satisﬁes
n
2 − k ≤ dim ker D(Ck n) ≤ n 2 + k − 1, whence limm→∞ dim ker D(Ck 2mk+s) 2mk + s = 1 2 . (15)
(b) Exact Spectral Equivalence to k-Path Toeplitz Symbol: Under the doubling map
θ = 2ϕ ∈ (0, 2π) (h := k − 1), the non-vanishing odd-mode sign indicator of (6) coincides
pointwise on (0, 2π) with the negative-symbol set {fk(θ) < 0} of the k-path Toeplitz symbol
10

fk(θ) =
2 sin( k 2 θ) cos( h 2 θ)
sin(θ/2) from [4, Thm. 4.1], giving
ρ+(k, 0) = ρ+(k, 2) = 1 4π meas{θ ∈ (0, 2π) : fk(θ) < 0} = 1 2 ρpath + (k) =



k − 1
8k , k odd,
k − 2
8(k − 1) , k even.
(16)
Proof. (a) At s = 0 (n = 2mk), D = m, A = mk = n/2, and B = mk − (k − 1) = n/2 − (k − 1),
so gA = n/2, gk = k, gAB = gcd(n/2, B) = gcd(n/2, k − 1) ≤ k − 1, and gB = gcd(n, B) ∈
{gAB , 2gAB }, whence 0 ≤ gB − gAB ≤ gAB ≤ k − 1. Plugging into (5) gives
n
2 − k ≤ n 2 − k + (gB − gAB ) = dim ker D(Ck 2mk) ≤ n 2 − k + (k − 1) < n 2 .
At s = 2 (n = 2mk + 2), D = m + 1, B = mk + 1 = n/2, and A = mk + k = n/2 + (k − 1),
so gB = n/2, gk = gcd(2mk + 2, k) = gcd(2, k) ≤ 2, gAB = gcd(n/2, A) = gcd(n/2, k − 1), and
gA = gcd(n, A) ∈ {gAB , 2gAB }, whence 0 ≤ gA − gAB ≤ gAB ≤ k − 1. Plugging into (5) gives
n
2 − 2 ≤ n 2 − gk + (gA − gAB ) = dim ker D(Ck 2mk+2) ≤ n 2 + (k − 1) − 1 < n 2 + k − 1.
Both parities satisfy (15), establishing the two-sided limit 1/2.
(b) At s ∈ {0, 2}, {α, β} = {0, 2k − 2}, so all even modes j /∈ Sk vanish in (6), while every
odd j /∈ Sk satisﬁes λj (n, k) = − cos((k−1)ϕj ) sin(ϕj ) sin(kϕj ) with sin(ϕj ) > 0. Setting θ := 2ϕ ∈ (0, 2π) and
h := k − 1, we have sin(θ/2) > 0 on (0, 2π) and
cos(hϕ)
sin(kϕ) < 0 ⇐⇒ sin
( k
2 θ
)
cos
( h
2 θ
)
< 0 ⇐⇒ fk(θ) := 2 sin( k 2 θ) cos( h 2 θ) sin(θ/2) < 0.
Because the odd grid {ϕ2ℓ+1} has uniform spacing 2π/n on (0, π) (so {θ2ℓ+1 = 2ϕ2ℓ+1} has
uniform spacing 4π/n on (0, 2π)) and fk has O(k) sign changes, Riemann summation gives
ρ+(k, 0) = ρ+(k, 2) = 1 4π meas{θ ∈ (0, 2π) : fk(θ) < 0} (with O(k/n) error). Counting the
intervals ((2ℓ − 1)π/h, 2ℓπ/k) (1 ≤ ℓ ≤ ⌊h/2⌋) and their reﬂections across π gives total measure
π(k−1)
2k (odd k) and π(k−2) 2(k−1) (even k), which is identically 2π ρpath + (k) [4, Cor. 4.2]. Dividing by
4π yields (16).
7 Constructive Lean 4.36.0 Core and Zero-Float Exact-Q Veri-
ﬁcation
7.1 Standalone Constructive Lean 4.36.0 Core
The module src/lean/KCycleSpectrumSNFCore.lean compiles cleanly under Lean 4.36.0 with
-DwarningAsError=true, zero Mathlib dependencies, zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool (exhaustive #print axioms audit):
• thm1_pseudodet_exponent_balance_core ([propext, Quot.sound]): proves by induction layerSum(n, k, D)+
kD(D − 1) = D(n − 1), directly deduces D | layerSum(n, k, D), and proves the coset identity
and pseudodeterminant exponent balance underlying Theorem 4.2.
• thm2_coprime_singularity_divisibility_core ([propext, Quot.sound]): proves constructively gcd(k, B) =
1, gk | gA, gcd(gk, gB ) = 1, (gA/gk) | D, gB | (n − B), and gcd(gA, gB ) = 1 =⇒ gAgB | n
underlying Theorem 5.2.
• thm3_graham_pollak_witness_interval_core ([propext, Quot.sound]): proves the universal cleared-
denominator witness-interval inequalities guaranteeing odd witnesses in I0 (k ≥ 5) and I1
(k ≥ 3) underlying Theorem 3.1.
11

2 4 6 8 10 12 14 16 18
Bandwidth k
0.00
0.05
0.10
0.15
0.20
0.25Asymptotic positive-inertia density
(a) Exact Factor-1/2 k-Path Bridge (Thm. 6.1)
k-path ρpath + (k) → 1/4 [F85]
Exact ρ + (k, 0) = ρ + (k, 2) = 1 2ρpath + (k)
Finite exact n + /n at n = 80k (s = 0)
Finite exact n + /n at n = 80k + 2 (s = 2)
5 10 15 20 25 30 35 40
Period index m (n = 2mk)
10−2
10−1
|dim ker D(Ck 2mk)/n − 1/2|
(b) Two-Sided O(1/m) Nullity-Density Convergence
k = 3 (s = 0)
k = 5 (s = 0)
k = 6 (s = 0)
k = 8 (s = 0)
Figure 3: Theorem 6.1: (a) exact factor-1/2 bridge ρ+(k, 0) = ρ+(k, 2) = 1 2 ρpath + (k) → 1/8
compared against ﬁnite exact counts at n = 80k and n = 80k + 2; (b) two-sided O(1/m)
convergence of | dim ker D(Ck 2mk)/n − 1/2|.
Table 1: Summary of Lean 4.36.0 axiom audit and zero-ﬂoat exact-Q Python veriﬁcation
(data/f87_exact_verification.json).
Component / Suite Scope Certiﬁed Checks Status
Lean 4.36.0 thm1–thm3 Transmission, coprime divisibility & GP interval cores 3 univ. [propext, Quot.sound]
Lean 4.36.0 thm4 Concrete GP nullity & coprime-SNF parameter certiﬁcates 1 decide 0 axioms
Python Suite 1 Thm. 3.1: GP & nullity (4,960 graphs) + 17 matrix checks 37 100% passed
Python Suite 2 Thm. 4.2: Faddeev–LeVerrier det∗ (168 mats., 63 sing., 32 gAB > 1) 336 100% passed
Python Suite 3 Thm. 5.2: exact singular SNF + Gram law (69 coprime mats.) 138 100% passed
Python Suite 4 Thm. 6.1: two-sided nullity & k-path bridge (k ≤ 12, m = 40) 44 100% passed
Total Python AST audit: floats=0, true_divs=0 555 ALL PASSED
• thm4_finite_exact_certificates (zero axioms, decide): veriﬁes concrete Graham–Pollak nulli-
ties and coprime-singularity SNF parameters for mixed (14, 36), (14, 40) and nontrivial-(D/q)
(6, 44), (6, 63) instances.
Honest scope statement: The Lean module formally certiﬁes these scalar summation, divisibil-
ity, coprimality, and interval-inequality cores; the trigonometric witness evaluation, subgroup
cyclotomic product, unimodular kernel-Gram identity, Fp-rank squeeze, and Riemann-measure
limit of Theorems 3.1–6.1 are proved analytically in Sections 3–6 and certiﬁed across 555 exact
integer/rational checks in Python below.
7.2 Zero-Float Exact-Q Veriﬁcation Suite
The script src/python/verify_f87_kcycle_spectrum_snf.py self-audits its AST (float_literals
= 0, true_divisions = 0) and certiﬁes 555 exact integer and fractions.Fraction assertions
written to data/f87_exact_verification.json (Table 1): Suite 1 evaluates the exact integer
sine-sign formula of Theorem 2.1(a) across all 4,960 graphs (1 ≤ k ≤ 20, 3 ≤ n ≤ 250)
to audit Graham–Pollak inertia and exact nullities, cross-checked by 17 direct exact-Q ma-
trix congruence computations; Suite 2 computes exact integer characteristic polynomials via
Faddeev–LeVerrier on all 168 full matrices (1 ≤ k ≤ 7, 3 ≤ n ≤ 26, including 63 singular and
32 non-coprime gAB > 1 instances), certifying Theorem 4.2 with zero mismatches; Suite 3 com-
putes exact integer Smith normal forms and veriﬁes det∗(D) = det(GK ) ∏ si on all 63 singular
coprime-singularity full matrices with 1 ≤ k ≤ 10, 3 ≤ n ≤ 36 plus the 6 mixed and nontrivial-
(D/q) showcases (14, 36), (14, 40), (14, 48), (6, 44), (6, 63), (6, 64) (69 full matrices total, zero
mismatches); and Suite 4 evaluates the exact integer sine-sign counts to certify the two-sided
12

nullity bound |2n0 − n| ≤ 2k and k-path bridge across 2 ≤ k ≤ 12 at m = 40.
8 Conclusion and Remaining Open Problem
Theorems 3.1, 4.2, 5.2, and 6.1 complete the Graham–Pollak phase diagram, universal cy-
clotomic pseudodeterminant law, coprime-singularity Smith normal form, and k-path inertia
bridge for all k-cycle power distance matrices D(Ck n). The primary remaining open problem
is to determine the exact integer Smith normal form in the non-coprime singularity regime
gAB = gcd(gA, gB ) > 1: while Theorem 4.2 already determines det∗(D(Ck n)) unconditionally for
every gAB ≥ 1, the sublattice VA + VB is no longer saturated in Zn when gAB > 1, producing
additional ﬁnite torsion factors governed by [K : VA + VB ] (for instance, at k = 4, n = 21
where gA = gB = gAB = 3, SNF(D(C4 21)) = diag(117, 7, 84, 0, 0)). Computing det(GK ) and the
saturation index [K : VA + VB ] in closed form for arbitrary gAB > 1 would yield the complete
Smith normal form of every D(Ck n) without exception.
Acknowledgments and AI Disclosure
This work was produced in collaboration with Google Antigravity, an agentic AI research as-
sistant, which assisted with algebraic discovery, Lean 4.36.0 formalization, exact-Q Python
veriﬁcation, ﬁgure generation, and manuscript drafting. All mathematical statements, formal
proofs, and exact computational certiﬁcates were veriﬁed and are owned by the author.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Fouzul Atik and Pratima Panigrahi. Graphs with few distinct distance eigenvalues irre-
spective of the diameters. Electronic Journal of Linear Algebra, 29:194–205, 2015.
[3] Wei Cheng and Huiqiu Lin. Distance spectra of linear 2-trees. The Electronic Journal of
Combinatorics, 25(4):P4.47, 2018.
[4] Lluis Eriksson. Exact eigenvalue inertia, universal graham–pollak thresholds, and
periodic sylvester block-congruence decomposition of k-path distance matrices d(pk n).
AIRR.SCIENCE Preprint ARR-2026-4774FZYGYV8RYR5C, 2026.
[5] Lluis Eriksson. Exact positive-inertia phase diagram, peak-ridge ﬁnite-n law, universal bulk
limit 1/3, and antipodal unimodular reduction of singular cycle-power distance matrices
d(ck n). AIRR.SCIENCE Preprint ARR-2026-5JN6KY5Q7T8VF9AH, 2026.
[6] Lluis Eriksson. Universal layer-cake factorization, cyclotomic determinant law, explicit
circulant inverse, and smith normal form of distance matrices of all cycle powers ck n.
AIRR.SCIENCE Preprint ARR-2026-6W42AS89H394BBK8, 2026.
[7] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[8] Ante Graovac, Gani Jashari, and Mate Strunje. On the distance spectrum of a cycle.
Aplikace Matematiky, 30(4):286–290, 1985.
[9] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
13

[10] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
14
