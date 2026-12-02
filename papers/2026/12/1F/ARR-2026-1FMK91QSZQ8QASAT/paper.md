# Complete Smith Normal Form and Integral Cokernel Classification of All k-Cycle Power Distance Matrices D(C_n^k) via Schur-Complement Kernel Saturation and Dual Bezout Ramps

- **AIRR ID:** `ARR-2026-1FMK91QSZQ8QASAT` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We determine the complete integer Smith normal form and integral cokernel of the distance matrix D(C_n^k) of the k-th power of the n-cycle for all integers k >= 1 and n >= 3 without exception, resolving the non-coprime singularity open problem left by Eriksson (ARR-2026-7F5A6A5WXB82Y85R). Setting D := ceil(floor(n/2)/k), A := Dk, B := (D - 1)k + 1, g_k := gcd(n, k), g_A := gcd(n, A), g_B := gcd(n, B), g_{AB} := gcd(g_A, g_B), q := g_A/g_k | D, L := lcm(g_A, g_B) = g_A g_B/g_{AB} | n, mu := n/L, nu := g_A + g_B - g_k - g_{AB}, and lambda_0(n, k) := D(n - B), we prove unconditionally that gcd(D/q, mu) = 1 and establish the universal integral cokernel isomorphism coker_Z(D(C_n^k)) ~= Z^nu (+) (Z/(D/q)Z)^{g_k - 1} (+) (Z/mu Z)^{max(g_{AB} - 2, 0)} (+) (Z/Lambda Z), where Lambda := mu^{1_{g_{AB} >= 2}} Lambda_0 and Lambda_0 := lambda_0(n, k) g_{AB}/(q g_B). Equivalently, writing r := n - nu, a := g_k - 1, b := max(g_{AB} - 2, 0), and m := max(a, b), the nonzero invariant factors s_0 | ... | s_{r-1} of D(C_n^k) are s_i = 1 (0 <= i < r - 1 - m), s_{r - 1 - j} = (D/q)^{1_{j <= a}} mu^{1_{j <= b}} (1 <= j <= m), and s_{r-1} = Lambda. The paper is completely self-contained: we prove (1) the layer-cake spectrum, exact nullity, and cyclotomic pseudodeterminant det*(D(C_n^k)); (2) unconditional Bezout saturation of K = ker_Z(D(C_n^k)) = V_A + V_B for arbitrary g_{AB} >= 1 together with the Schur-complement Gram law det(G_K) = det(G_{V_A}) det(G_{V_B}) / det(G_{V_{g_{AB}}}), yielding prod s_i = (D/q)^{g_k - 1} mu^{g_{AB} - 1} Lambda_0; and (3) a new dual Bezout ramp construction R(u) = c_1 r_{g_B}(u) + c_2 r_{g_A}(u) (u in V_{g_{AB}}) satisfying (S^L - I) R(u) == u (mod mu) and exact Z-boundary sums which, combined with consecutive-integer coprimality gcd(n - B, n - B + 1) = 1, force every prime-power lower divisibility and close by an exact product squeeze. Scalar coprimality and divisibility cores are formalized constructively in standalone Lean 4.36.0 (0 Classical.choice, 0 sorryAx), and 988 exact integer assertions (367 full exact SNFs, 168 Faddeev-LeVerrier pseudodeterminants, and 95 dual-ramp instances) pass with zero floating-point arithmetic.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Complete Smith Normal Form and Integral Cokernel
Classiﬁcation of All k-Cycle Power Distance Matrices
D(C k n ) via Schur-Complement Kernel Saturation and
Dual Bézout Ramps
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
2 December 2026
Abstract
We determine the complete integer Smith normal form and integral cokernel of the
distance matrix D(C k n) of the k-th power of the n-cycle for all integers k ≥ 1 and n ≥ 3
without exception, resolving the non-coprime singularity open problem left by [5]. Setting
D := ⌈⌊n/2⌋/k⌉, A := Dk, B := (D − 1)k + 1, gk := gcd(n, k), gA := gcd(n, A), gB :=
gcd(n, B), gAB := gcd(gA, gB ), q := gA/gk | D, L := lcm(gA, gB ) = gAgB /gAB | n, µ :=
n/L, ν := gA + gB − gk − gAB , and λ0(n, k) := D(n − B), we prove unconditionally that
gcd(D/q, µ) = 1 and establish the universal integral cokernel isomorphism
cokerZ
(
D(C k n) ) ∼= Zν ⊕ ( Z/ D q Z )gk −1 ⊕ (Z/µZ)max(gAB −2, 0) ⊕ ( Z/ΛZ ) ,
where Λ := µ1gAB ≥2 Λ0 and Λ0 := λ0 (n,k) gAB q gB = D q · n−B gB /gAB . Equivalently, writing r := n − ν,
a := gk − 1, b := max(gAB − 2, 0), and m := max(a, b), the nonzero invariant factors
s0 | s1 | · · · | sr−1 of D(C k n) are given explicitly by si = 1 (0 ≤ i < r − 1 − m),
sr−1−j = (D/q)1j≤a µ1j≤b (1 ≤ j ≤ m), and sr−1 = Λ. The paper is completely self-
contained: we prove (1) the layer-cake spectrum, exact nullity, and cyclotomic pseudo-
determinant det∗(D(C k n)); (2) unconditional Bézout saturation of K = kerZ(D(C k n)) =
VA + VB for arbitrary gAB ≥ 1 together with the Schur-complement Gram law det(GK ) =
det(GVA ) det(GVB )/ det(GVgAB ), yielding ∏r−1 i=0 si = (D/q)gk −1µgAB −1Λ0; and (3) a new
dual Bézout ramp construction R(u) = c1rgB (u) + c2rgA (u) (u ∈ VgAB ) satisfying (SL −
I)R(u) ≡ u (mod µ) and exact Z-boundary sums ΣA = D q B gAB , ΣB = D q gA gAB B gB , which—
combined with the consecutive-integer coprimality gcd(n − B, n − B + 1) = 1—forces every
prime-power lower divisibility and closes by an exact product squeeze. Our theorem si-
multaneously uniﬁes Hou and Woo’s even/odd cycle theorem (k = 1), the nonsingular
theorem of [7], the k = 2 singular formulas of [6], the coprime-singularity theorem of [5],
and all non-coprime gAB ≥ 2 families (including simultaneous multi-chain merging such as
SNF(D(C 10 105)) = diag(190, 23, 14, 756, 010)). All scalar coprimality and divisibility cores are
formalized constructively in standalone Lean 4.36.0 (zero Mathlib, zero Classical.choice),
and 988 exact integer assertions (367 full exact SNFs, 168 Faddeev–LeVerrier pseudodeter-
minants, and 95 dual-ramp instances) pass with zero ﬂoating-point arithmetic.
1 Introduction
For integers k ≥ 1 and n ≥ 3, the k-th power Ck n of the cycle graph Cn is the circulant graph on
Zn = {0, 1, . . . , n − 1} in which vertices i and j are adjacent iﬀ 1 ≤ min(|i − j|, n − |i − j|) ≤ k.
1
AIRR.SCIENCE  ·  ARR-2026-1FMK91QSZQ8QASAT v1  [Mathematics]  2 Dec 2026

Its distance matrix D(Ck n) ∈ Zn×n is the symmetric circulant matrix
D(Ck n)i,j = d(j−i) mod n, dr :=
⌈ min(r, n − r)
k
⌉
(0 ≤ r < n), (1)
with d0 = 0 and diameter D := ⌈⌊n/2⌋/k⌉ ≥ 1. Throughout this paper we use uniform 0-based
indexing for all vectors and matrices (Zn indexed by 0, 1, . . . , n − 1).
Computing the integral Smith normal form SNF(D(G)) = diag(s0, . . . , sr−1, 0ν ) (with s0 |
s1 | · · · | sr−1 positive integers [11]) of graph distance matrices began with Graham and Pollak’s
tree determinant theorem [8], Graovac, Jashari, and Strunje’s cycle spectrum [9], and Hou and
Woo’s landmark classiﬁcation [10], which established SNF(D(C2m+1)) = diag(12m, m(m + 1))
for odd cycles and SNF(D(C2m)) = diag(12, 2m−2, 2m, 0m−1) for even cycles (see also [1, 2, 3]).
For general cycle powers Ck n (k ≥ 2), recent works of the author solved progressively wider
regimes:
• Nonsingular regime (gA = gk, gB = 1) [7]: SNF(D(Ck n)) = diag(1n−gk , Dgk −1, λ0(n, k)).
• Special k = 2 singular families [6]: SNF(D(C2 4t+2)) = diag(12t, t+1, t+1, 02t) and SNF(D(C2 4t)) =
diag(12t+1, 2t + 1, 02t−2).
• Coprime-singularity regime (gAB = gcd(gA, gB ) = 1) [5]: SNF(D(Ck n)) = diag(1n−ν−gk ,
(D/q)gk −1, λ0(n, k)/(qgB ), 0ν ), leaving the non-coprime singularity regime gAB ≥ 2 explicitly
open (noting e.g. the unexplained torsion factor 7 in SNF(D(C4 21)) = diag(117, 7, 84, 0, 0)).
This paper completely resolves that open problem, giving an exact, closed-form, and com-
pletely self-contained determination of SNF(D(Ck n)) and cokerZ(D(Ck n)) across all integers k ≥ 1
and n ≥ 3 (Figure 1). Unexpectedly, two structural surprises overturn the preliminary conjec-
ture in [5]:
1. The integer kernel K = kerZ(D(Ck n)) is still unconditionally saturated as K = VA + VB for
every gAB ≥ 1 (proved via Bézout averaging on the coprime quotients ˜gA = gA/gAB and
˜gB = gB /gAB ). Instead, the extra torsion µ = n/ lcm(gA, gB ) arises because VA ∩ VB = VgAB
is nontrivial, shrinking the kernel Gram determinant by det(GVgAB ) via the exact Schur-
complement law det(GK ) = det(GVA ) det(GVB )/ det(GVgAB ) (Theorem 3.2).
2. The two elementary-divisor moduli D/q (from the k-periodic coset lattice) and µ = n/ lcm(gA, gB )
(from the non-coprime gAB -intersection) are always coprime (gcd(D/q, µ) = 1), and the µ-
torsion is witnessed explicitly by a dual Bézout ramp R(u) = c1rgB (u) + c2rgA (u) (u ∈ VgAB )
whose image under D(Ck n) collapses via an exact two-term boundary sum to the unit s1 =
(D/q)(B/gB ) (mod µ) (Lemma 4.2, Proposition 4.3, Theorem 4.1).
2 Self-Contained Spectral and Pseudodeterminant Foundation
To make this paper 100% self-contained without relying on proofs from external preprints, we
record and prove concisely the distance spectrum, nullity, and cyclotomic pseudodeterminant
of D(Ck n) for all k ≥ 1, n ≥ 3 (originally established in [7, 5]). Set
D :=
⌈ ⌊n/2⌋
k
⌉
, A := Dk, B := (D − 1)k + 1, λ0(n, k) := D(n − B),
gk := gcd(n, k), gA := gcd(n, A), gB := gcd(n, B), gAB := gcd(gA, gB ),
q := gA
gk
, L := lcm(gA, gB ) = gAgB gAB , µ := n L , ν := gA + gB − gk − gAB .
(2)
For any integer M , write SM := {j ∈ Zn : n | jM } (the unique subgroup of Zn of cardinality
gcd(n, M )). Because k | A and gcd(k, B) = gcd(k, (D − 1)k + 1) = 1, we have
Sk ⊆ SA, gcd(gk, gB ) = gcd(gk, gAB ) = 1, Sk ∩ SB = {0}, SA ∩ SB = SgAB . (3)
2

4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38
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
10
11
12Power bandwidth k
Complete SNF Arithmetic Regimes of D(Ck n) Across 1 ≤ k ≤ 12, 3 ≤ n ≤ 38 Nonsingular (ν = 0) Coprime singular (gAB = 1, ν > 0) Non-coprime (gAB ≥ 2, μ = 1) Ramp-torsion (gAB ≥ 2, μ > 1)
Figure 1: Complete arithmetic classiﬁcation of Smith normal form regimes of D(Ck n) across
1 ≤ k ≤ 12 and 3 ≤ n ≤ 38: nonsingular (ν = 0), coprime singular (gAB = 1, ν > 0), non-
coprime unit-modulus (gAB ≥ 2, µ = 1), and non-coprime ramp-torsion (gAB ≥ 2, µ > 1).
Theorem 4.1 uniﬁes all four regimes into a single closed formula.
Moreover, since gcd(n/gk, k/gk) = 1, we have q = gcd(n/gk, D) | D, gAB | q (as gAB | gA = gkq
and gcd(gk, gAB ) = 1), gcd(D/q, n/gA) = gcd(D/q, (n/gk)/q) = 1, L | n (since gA | n and
gB | n), µ | (n/gA), and µ | (n/gB ), yielding the two unconditional unit coprimalities
gcd
( D
q , µ
)
= 1, gcd
( B
gB
, µ
)
= 1. (4)
Theorem 2.1 (Exact Distance Spectrum and Nullity [7]). For all integers k ≥ 1 and n ≥ 3,
on the Fourier basis v(j) r = e2πijr/n (0 ≤ j, r < n), the eigenvalues of D(Ck n) are λ0(n, k) =
D(n − B) > 0, λj (n, k) = −D for j ∈ Sk \ {0} (gk − 1 modes), and
λj (n, k) = − sin(πjA/n) sin(πjB/n) sin(πj/n) sin(πjk/n) ( j ∈ Zn \ Sk ) . (5)
Consequently, the zero-eigenvalue Fourier support is Z = (SA ∪ SB ) \ Sk and dim ker D(Ck n) =
ν = gA + gB − gk − gAB .
Proof. Since D = ⌈⌊n/2⌋/k⌉, (D − 1)k < ⌊n/2⌋ ≤ n/2, so 2tk ≤ 2(D − 1)k < n for every
0 ≤ t ≤ D − 1, and dr > t ⇐⇒ tk + 1 ≤ r ≤ n − 1 − tk. Summing over t = 0, . . . , D − 1 gives
the exact layer-cake identity
dr =
D−1∑
t=0
1{tk+1≤r≤n−1−tk} (0 ≤ r < n). (6)
By circulant diagonalization [4], λj = ∑n−1 r=0 dre2πijr/n. At j = 0, λ0 = ∑D−1 t=0 (n − 1 − 2tk) =
D(n − 1 − k(D − 1)) = D(n − B). For 1 ≤ j < n (θ := 2πj/n), complementation in Zn
gives ∑n−1−tk r=tk+1 eirθ = − ∑tk r=−tk eirθ = − sin((2tk + 1)θ/2)/ sin(θ/2). When j ∈ Sk \ {0}, kθ ∈
2πZ, so each summand is −1 and λj = −D. When j /∈ Sk, multiplying by 2 sin(kθ/2) ⁄= 0
telescopes via 2 sin((2tk + 1)θ/2) sin(kθ/2) = cos(((2t − 1)k + 1)θ/2) − cos(((2t + 1)k + 1)θ/2)
to cos((1−k)θ/2)−cos(((2D−1)k+1)θ/2) 2 sin(kθ/2) = sin(Dkθ/2) sin(((D−1)k+1)θ/2) sin(kθ/2) , giving (5). By (3), |Z| = |SA \
Sk| + |SB \ {0}| − |(SA ∩ SB ) \ {0}| = (gA − gk) + (gB − 1) − (gAB − 1) = ν.
3

Theorem 2.2 (Universal Cyclotomic Pseudodeterminant Law [5]). For all integers k ≥ 1 and
n ≥ 3, the pseudodeterminant det∗(D(Ck n)) := ∏ λj ⁄=0 |λj | (the absolute value of the product of
all nonzero eigenvalues) is given unconditionally by
∗
det
(
D(Ck n) ) = Dgk −1 λ0(n, k) ( n gA )gA−gk ( n gB )gB −1 ( g2 AB gA gB )gAB −1 . (7)
Proof. For any d | n and M ∈ Z≥1, setting h := gcd(d, M ), d′ := d/h, M ′ := M/h (gcd(d′, M ′) =
1), as r runs over {0, . . . , d − 1} \ d′Z, rM ′ mod d′ visits each u ∈ {1, . . . , d′ − 1} exactly h times;
since ∏d′−1 u=1 2 sin(πu/d′) = limx→1(xd′ − 1)/(x − 1) = d′, we obtain
P (d, M ) :=
∏
j∈Sd
n∤jM
2
⏐⏐⏐⏐sin ( πjM n )⏐⏐⏐⏐ = ( d h )h .
Setting Inz := Zn\(SA∪SB ) and Q(M ) := ∏ j∈Inz 2| sin(πjM/n)|, Theorem 2.1 gives det∗(D(Ck n)) =
Dgk −1λ0(n, k) Q(A)Q(B) Q(1)Q(k) . Since SM ⊆ SA ∪ SB for all M ∈ {A, B, 1, k}, inclusion–exclusion
gives Q(M ) = P (n,M )P (gAB ,M ) P (gA,M )P (gB ,M ) . Evaluating via (3) yields Q(A) = (n/gA)gA /(gB /gAB )gAB ,
Q(B) = (n/gB )gB /(gA/gAB )gAB , Q(1) = ngAB /(gAgB ), and Q(k) = (n/gA)gk gAB /gB ; substi-
tuting into Q(A)Q(B) Q(1)Q(k) gives (7).
3 Universal Kernel Saturation and Schur-Complement Gram
Determinant
For any divisor d | n, deﬁne the d-periodic integer lattice Ld := {v ∈ Zn : v(i+d) mod n = vi ∀i}
(rank d) and its zero-sum sublattice Vd := {v ∈ Ld : ∑d−1 c=0 vc = 0} (rank d − 1). Also deﬁne
VA :=
{
v ∈ LgA :
q−1∑
t=0
va+tgk = 0 ∀ 0 ≤ a < gk
}
(rank gA − gk),
and write VB := VgB (rank gB − 1) and Vg := VgAB (rank gAB − 1). Note that Vg ⊆ VA ∩ VB :
any v ∈ Vg has period gAB | gA, and since q = gAB ˜q with gcd(gk, gAB ) = 1, for each 0 ≤ a < gk
the residues (a + tgk) mod gAB (0 ≤ t < q) hit each residue mod gAB exactly ˜q times, so∑q−1
t=0 va+tgk = ˜q ∑gAB −1 c=0 vc = 0. Conversely, any vector with both periods gA and gB has period
gcd(gA, gB ) = gAB , so LgA ∩ LgB = LgAB and VA ∩ VB = Vg.
Lemma 3.1 (Symmetric Kernel-Gram Pseudodeterminant Identity [5]). Let M ∈ Zn×n be any
symmetric integer matrix of rank r = n − ν with nonzero invariant factors s0 | · · · | sr−1,
saturated integer kernel K := kerR(M ) ∩ Zn, and Gram matrix GK := BT B ∈ Zν×ν for any
Z-basis B of K (det GK := 1 if ν = 0). Then ∏r−1 i=0 si = det∗(M )/ det(GK ).
Proof. Extend B to a unimodular matrix W = [C B] ∈ GLn(Z) [11]. Symmetry gives
W T M W = diag(CT M C, 0ν ), so ∏r−1 i=0 si = | det(CT M C)|. Choosing an orthogonal matrix Q =
[Q1 Q2] ∈ O(n) with col(Q2) = KR and col(Q1) = K⊥ R , we have CT M C = (QT 1 C)T (QT 1 M Q1)(QT 1 C)
with | det(QT 1 M Q1)| = det∗(M ). Moreover, QT W = ( QT 1 C 0 QT 2 C QT 2 B ) gives 1 = | det(QT W )| =
| det(QT 1 C)| | det(QT 2 B)| = | det(QT 1 C)| √det GK , whence ∏r−1 i=0 si = det∗(M )/ det(GK ).
Theorem 3.2 (Universal Kernel Saturation and Exact Schur-Complement Gram Law). For
all integers k ≥ 1 and n ≥ 3 (arbitrary gAB ≥ 1):
(a) Saturation: Both K = kerZ(D(Ck n)) = VA + VB (rank ν) and M := LgA + LgB (rank
ν + gk) are saturated (direct summands) in Zn.
4

(b) Schur-Complement Gram Determinant:
det(GK ) = det(GVA ) det(GVB ) det(GVg ) =
[
(n/gA)gA−gk qgk ][ (n/gB )gB −1 gB ]
(n/gAB )gAB −1 gAB . (8)
(c) Exact Nonzero Invariant-Factor Product: Setting Λ0 := λ0(n,k) gAB q gB = D q · n−B gB /gAB ,
r−1∏
i=0
si
(
D(Ck n) ) = ( D q )gk −1 µgAB −1 Λ0. (9)
Proof. Set g := gAB , ˜gA := gA/g, and ˜gB := gB /g, so gcd(˜gA, ˜gB ) = 1, and choose Bézout
integers c1 ˜gA + c2 ˜gB = 1.
(a) By Theorem 2.1, kerR(D(Ck n)) = VA,R + VB,R. Take any u ∈ (VA,R + VB,R) ∩ Zn and write
u = vA +vB (vA ∈ VA,R, vB ∈ VB,R). Deﬁne the g-periodic projections (¯vB )i := 1 ˜gB ∑˜gB −1 t=0 vB (i+
tg) and (¯vA)i := 1 ˜gA ∑˜gA−1 t=0 vA(i + tg). Both lie in Vg,R = VA,R ∩ VB,R (since vA and vB have zero total sum over {0, . . . , gA − 1} and {0, . . . , gB − 1}, respectively). Setting vB,0 := vB − ¯vB ∈ VB,R
and vA,0 := vA + ¯vB ∈ VA,R gives vA,0 + vB,0 = u with ∑˜gB −1 t=0 vB,0(i + tg) = 0 for all i. Averaging
u(i + tgA) = u(i + t˜gAg) over 0 ≤ t < ˜gB eliminates vB,0 (as gcd(˜gA, ˜gB ) = 1) while preserving
vA,0, yielding ˜gB vA,0 ∈ Zn and hence ˜gB vB,0 = ˜gB u − ˜gB vA,0 ∈ Zn. Symmetrically, setting
vA,1 := vA − ¯vA and vB,1 := vB + ¯vA and averaging u(i + tgB ) over 0 ≤ t < ˜gA gives ˜gAvB,1 ∈ Zn
and ˜gAvA,1 ∈ Zn. Therefore
v∗ A := c1(˜gAvA,1) + c2(˜gB vA,0) ∈ VA, v∗ B := c1(˜gAvB,1) + c2(˜gB vB,0) ∈ VB
satisfy v∗ A + v∗ B = (c1 ˜gA + c2 ˜gB )u = u ∈ VA + VB , proving K = VA + VB is saturated in Zn.
Replacing VA, VB , Vg by LgA , LgB , Lg in the identical Bézout averaging proves M = LgA + LgB
is saturated in Zn of rank gA + gB − g = ν + gk.
(b) Because Vg = VA ∩ VB is saturated in both VA and VB , a Z-basis B0 of Vg extends to
Z-bases [B0 BA] of VA and [B0 BB ] of VB , and [B0 BA BB ] is a Z-basis of K = VA + VB . Let
P denote orthogonal projection onto V ⊥ g,R. Because P (VA,R) and P (VB,R) have disjoint Fourier
supports SA \ (Sk ∪ Sg) and SB \ Sg, they are mutually orthogonal: (P BA)T (P BB ) = 0. Hence
the Schur complement of G0 := BT 0 B0 in GK is block-diagonal:
Schur(G0; GK ) =
(
(P BA)T (P BA) 0
0 (P BB )T (P BB )
)
.
Taking determinants yields det(GK ) = det(G0) ·
det(GVA )
det(G0) ·
det(GVB )
det(G0) =
det(GVA ) det(GVB )
det(GVg ) . Evaluat-
ing each standard coset-diﬀerence Gram determinant—det(GVA ) = ((n/gA)q−1q)gk = (n/gA)gA−gk qgk ,
det(GVB ) = (n/gB )gB −1gB , and det(GVg ) = (n/g)g−1g—proves (8).
(c) Dividing (7) by (8) via Lemma 3.1:
r−1∏
i=0
si = Dgk −1λ0 (g2/(gAgB ))g−1 (n/g)g−1 g qgk gB = ( D q )gk −1 ( ng gAgB )g−1 λ0 g q gB ,
which equals (9) since µ = ng/(gAgB ).
4 Dual Bézout Ramps and the Complete Smith Normal Form
Theorem
We now state our main classiﬁcation theorem and establish the dual Bézout ramp machinery
that proves every prime-power lower divisibility bound unconditionally.
5

C3 10 C4 21 C4 24 C5 32 C5 36 C15 36 C10 105 C10 114
0
2
4
6
8
10
12
14
16log10 (value)
(a) Exact Factorization det* = det(GK) r − 1 ∏
i = 0
si
log10 det* (D(Ck n))
log10
r − 1
∏
i = 0
si (SNF)
log10 det(GK) (Schur Gram)
sr − 6 sr − 5 sr − 4 sr − 3 sr − 2 sr − 1
100
101
102
103
Invariant factor value (log scale)
(b) Coprime Chain Merging (D/q)gk − 1 ⊗ μgAB − 2
C10 105: (23, 2⋅7, 756)
C10 114: (2⋅19, 2394)
C5 36: (92, 180)
Figure 2: Theorems 3.2 and 4.1: (a) exact factorization det∗(D(Ck n)) = det(GK ) ∏r−1 i=0 si across
eight non-coprime showcases (gAB ≥ 2); (b) simultaneous coprime elementary-divisor chain
merging (D/q)gk −1 ⊗ µgAB −2 at C10 105 (24 ⊗ 71 → 23, 14), C10 114 (21 ⊗ 191 → 38), and C5 36 (92).
Theorem 4.1 (Complete Smith Normal Form and Cokernel of All D(Ck n)). For all integers
k ≥ 1 and n ≥ 3 (with parameters (2), r := n − ν, Λ0 := λ0(n,k) gAB q gB , and Λ := µ1gAB ≥2 Λ0), the
integral cokernel of D(Ck n) is given universally by
cokerZ
(
D(Ck n) ) ∼= Zν ⊕ ( Z/ D q Z )gk −1 ⊕ (Z/µZ)max(gAB −2, 0) ⊕ ( Z/ΛZ ) . (10)
Equivalently, setting a := gk − 1 ≥ 0, b := max(gAB − 2, 0) ≥ 0, and m := max(a, b), the
complete Smith normal form SNF(D(Ck n)) = diag(s0, . . . , sr−1, 0ν ) has exact nonzero invariant
factors
si = 1 (0 ≤ i < r−1−m), sr−1−j =
( D
q
)1j≤a
µ1j≤b (1 ≤ j ≤ m), sr−1 = Λ. (11)
To verify that r − 1 − m ≥ 0 unconditionally, write ˜gA := gA/gAB and ˜gB := gB /gAB so that
n = µgAB ˜gA ˜gB and
r = gk + gAB
(
(µ − 1)˜gA ˜gB + (˜gA − 1)(˜gB − 1)
)
.
This immediately gives r ≥ gk = a + 1. Moreover, whenever gAB ≥ 2, we must have D ≥ 2 (as
D = 1 =⇒ B = 1 =⇒ gB = 1) and hence n ≥ 2k + 2, which implies B ≤ ⌊n/2⌋ < n and
A = Dk ≤ ⌊n/2⌋ + k − 1 < n; thus gA < n and gB < n. If µ ≥ 2, then (µ − 1)˜gA ˜gB ≥ 1; if
µ = 1, then gA < n = L and gB < n = L force ˜gA ≥ 2 and ˜gB ≥ 2, so (˜gA − 1)(˜gB − 1) ≥ 1.
In both cases r ≥ gk + gAB ≥ b + 3 > b + 1, so r − 1 − m ≥ 0 holds unconditionally, and (11)
deﬁnes a valid divisibility chain s0 | s1 | · · · | sr−1 (using (4) and (D/q) | Λ0 | Λ).
To prove Theorem 4.1 in the non-coprime regime gAB ≥ 2, let S denote the cyclic left shift
(Sv)j := v(j+1) mod n, let w(c) j := 1j≡c (mod gAB ) (0 ≤ c < gAB ), and let {ua := w(a) − w(0) : 1 ≤
a < gAB } be the standard Z-basis of Vg = VgAB . For any u ∈ Vg, deﬁne the two integer coset
ramps
rgA (u)j :=
⌊ j
gA
⌋
uj , rgB (u)j :=
⌊ j
gB
⌋
uj (0 ≤ j < n). (12)
Lemma 4.2 (Exact Dual-Ramp Periodicity and Z-Boundary Collapse). Assume gAB ≥ 2.
Then for every 1 ≤ a < gAB :
6

(a) y(A,a) := D(Ck n) rgA (ua) is gk-periodic modulo n/gA, with exact gk-coset sum
gk −1∑
i=0
y(A,a) i ≡ a D q B gAB (mod n gA ). (13)
(b) y(B,a) := D(Ck n) rgB (ua) is gk-periodic modulo n/gB , with exact gk-coset sum
gk −1∑
i=0
y(B,a) i ≡ a D q gA gAB B gB (mod n gB ). (14)
Proof. Let d ∈ {gA, gB }, so gAB | d | n, and write md := n/d. For any u ∈ Vg, since∑n−1
j=0 ⌊j/d⌋uj = ∑md−1 b=0 b ∑d−1 c=0 uc = 0 and ⌊(x mod n)/d⌋ ≡ ⌊x/d⌋ (mod md) for every x ∈ Z,
the layer-cake representation (6) yields (writing Fd(j) := ⌊j/d⌋uj for all j ∈ Z):
yi :=
(
D(Ck n) rd(u) ) i = − D−1∑
t=0
tk∑
r=−tk
⌊ (i + r) mod n
d
⌋
ui+r ≡ −
D−1∑
t=0
i+tk∑
j=i−tk
Fd(j) (mod md).
(15)
Step 1: gk-periodicity modulo md. Shifting i ↦→ i+k in (15) and telescoping over t = 0, . . . , D −1
(since I(i + k, t) − I(i, t) = ∑i+(t+1)k j=i+tk+1 Fd(j) − ∑i−(t−1)k−1 j=i−tk Fd(j) concatenates into two intervals
of length A = Dk):
yi+k − yi ≡ −
i+A∑
j=i+1
Fd(j) +
i+k−1∑
j=i+1−B
Fd(j) (mod md).
• When d = gA: for any x ∈ Z, write x = q0gA + r0 (0 ≤ r0 < gA). On [x, x + gA − 1],
⌊j/gA⌋ equals q0 for j < (q0 + 1)gA and q0 + 1 for j ≥ (q0 + 1)gA; since ∑x+gA−1 j=x uj = 0,
the constant q0 cancels and ∑x+gA−1 j=x FgA (j) = ∑r0−1 c=0 uc = ∑(x mod gAB )−1 c=0 uc. Summing over
the A/gA blocks of length gA in [x, x + A − 1] gives ∑x+A−1 j=x FgA (j) = A gA ∑(x mod gAB )−1 c=0 uc. Because gAB | B, i + 1 ≡ i + 1 − B (mod gAB ), so the two sums cancel identically in Z,
giving yi+k − yi ≡ 0 (mod n/gA).
• When d = gB : re-indexing the ﬁrst sum via j′ = j − B gives yi+k − yi ≡ ∑i+k−1 j=i+1−B (FgB (j) −
FgB (j+B)) (mod n/gB ). Since gB | B and uj+B = uj , we have FgB (j)−FgB (j+B) = − B gB uj , whose sum over the interval of length A (a multiple of gAB ) vanishes identically in Z, giving
yi+k − yi ≡ 0 (mod n/gB ).
Since yi+n = yi, Bézout’s identity (x0k + y0n = gk) yields yi+gk ≡ yi (mod md) in both cases.
Step 2: Exact gk-coset sum for u1 and extension to ua. For u1 = w(1) − w(0), pair each j ≡ 0
(mod gAB ) with j + 1 ≡ 1 (mod gAB ). Because gAB ≥ 2 and gAB | d, every j ≡ 0 (mod gAB )
satisﬁes (j mod d) ≤ d − gAB ≤ d − 2, whence ⌊(j + 1)/d⌋ = ⌊j/d⌋. Every interior pair (j, j + 1)
inside [i − tk, i + tk] cancels identically, leaving only the boundary endpoints:
−
i+tk∑
j=i−tk
Fd(j) =
⌊ i + tk
d
⌋
1i+tk≡0 (mod gAB ) −
⌊ i − tk
d
⌋
1i−tk≡1 (mod gAB ).
Reversing t ↦→ t′ := D − 1 − t in the second term gives i − tk = (i + t′k + 1) − B (since
(D − 1)k = B − 1). Because gAB | B, i − tk ≡ 1 (mod gAB ) ⇐⇒ i + t′k ≡ 0 (mod gAB ), so
the two sums combine into the single exact integer sum
Σd :=
D−1∑
t=0
gk −1∑
i=0
1i+tk≡0 (mod gAB ) ·
(⌊ i + tk
d
⌋
−
⌊ i + tk + 1 − B
d
⌋)
.
Recall gA = qgk with q = gcd(n/gk, D) and gcd(k/gk, q) = 1. Hence as (i, t) traverses
{0, . . . , gk − 1} × {0, . . . , D − 1}, X(i, t) := i + tk visits every residue modulo gA exactly D/q
times, and in particular visits every multiple of gAB in {0, gAB , . . . , gA −gAB } exactly D/q times.
7

• For d = gA: shifting X ↦→ X + gA leaves ⌊X/gA⌋ − ⌊(X + 1 − B)/gA⌋ invariant, so ΣgA = D
q
∑
0≤r<gA
gAB |r
(
0 − ⌊(r + 1 − B)/gA⌋
)
. Writing B = b1gA + r1 (0 ≤ r1 < gA, gAB | r1),
we have −⌊(r + 1 − B)/gA⌋ = b1 + 1r<r1 for r ∈ {0, gAB , . . . , gA − gAB }, summing to
b1(gA/gAB ) + r1/gAB = B/gAB . Hence ΣgA = D q B gAB exactly in Z. • For d = gB : since gB | B and gAB ≥ 2 gives ⌊(X + 1)/gB ⌋ = ⌊X/gB ⌋ whenever gAB | X,
every single summand equals B gB identically. The count of (i, t) with gAB | (i + tk) is D q · gA gAB ,
giving ΣgB = D q gA gAB B gB exactly in Z. Finally, for any 1 ≤ a < gAB , the same ﬂoor invariance (⌊(j − 1)/d⌋ = ⌊j/d⌋ whenever
j ⁄≡ 0 (mod gAB )) implies rd(w(m)) = S−1rd(w(m−1)) for all 1 ≤ m < gAB , so rd(ua) =∑a−1
m=0 S−mrd(u1). Because D(Ck n)rd(u1) commutes with S and is gk-periodic modulo md, sum-
ming over i = 0, . . . , gk − 1 is shift-invariant modulo md, yielding (13) and (14).
Proposition 4.3 (Master Bézout Ramp and Consecutive-Integer Unit Property). Assume
gAB ≥ 2 and µ = n/L ≥ 2. Let c1 ˜gA + c2 ˜gB = 1 (˜gA = gA/gAB , ˜gB = gB /gAB ), and for
each 1 ≤ a < gAB deﬁne the master Bézout ramp
R(ua) := c1 rgB (ua) + c2 rgA (ua) ∈ Zn. (16)
Then:
(a) Shift-Commutator Independence: (SL − I) R(ua) ≡ ua (mod µ) identically on Zn.
(b) Unit Reduction to Constant Multiple of 1: Setting s1 := D q · B gB (so gcd(s1, µ) = 1
by (4)) and c0 := s1 · n−(D−1)k gk ∈ Z, there exist explicit vectors ζa ∈ LgA (1 ≤ a < gAB ) such that va := R(ua) + ζa satisﬁes
D(Ck n) va ≡ a c0 1 (mod µ). (17)
(c) Consecutive-Integer Unit Property: For every prime p | gcd(µ, Λ0), one has p ∤ c0.
Proof. (a) Since L/gB = ˜gA and L/gA = ˜gB , for 0 ≤ j < n − L we have ⌊(j + L)/gB ⌋ − ⌊j/gB ⌋ =
˜gA and ⌊(j + L)/gA⌋ − ⌊j/gA⌋ = ˜gB , so ((SL − I)R(ua))j = (c1 ˜gA + c2 ˜gB )ua(j) = ua(j).
For n − L ≤ j < n, wrapping modulo n = µL subtracts µ˜gA and µ˜gB respectively, yielding
(1 − µ)ua(j) ≡ ua(j) (mod µ).
(b) Because µ | (n/gA) and µ | (n/gB ), Lemma 4.2 implies that y(a) := D(Ck n)R(ua) is
gk-periodic modulo µ with gk-coset sum ∑gk −1 i=0 y(a) i ≡ (c1 ˜gA + c2 ˜gB ) as1 = as1 (mod µ). Let
u(c) i := 1i≡c (mod gk ) and z(c) i := 1i≡c (mod gA) (0 ≤ c < gk). In each layer 0 ≤ t < D, since
2tk ≤ 2(D − 1)k < n, the complement {−tk, . . . , tk} does not overlap itself and contains
2t(k/gk) + δb,c vertices congruent to c (mod gk) from any i ≡ b (mod gk). Summing over
t = 0, . . . , D − 1 gives
D(Ck n) u(c) = D
( n − (D − 1)k
gk
1 − u(c)
)
=⇒ D(Ck n) z(c) = D q ( n − (D − 1)k gk 1 − u(c) ) ,
(18)
using z(c) − 1 q u(c) ∈ VA,Q ⊆ kerQ(D(Ck n)). In particular, D(Ck n)(z(c) − z(0)) = − D q (u(c) − u(0)).
By (4), choose d0 ∈ Z with d0(D/q) ≡ 1 (mod µ), and set
ζa :=
gk −1∑
c=1
d0 y(a) c ( z(c) − z(0)) + a s1 d0 z(0) ∈ LgA .
Then D(Ck n)(R(ua) + ∑gk −1 c=1 d0y(a) c (z(c) − z(0))) ≡ (∑gk −1 c=0 y(a) c ) u(0) ≡ as1u(0) (mod µ), and
adding D(Ck n)(as1d0z(0)) ≡ as1 n−(D−1)k gk 1−as1u(0) (mod µ) via (18) cancels u(0) and gives (17). (c) Let p be any prime dividing gcd(µ, Λ0). Because gcd(D/q, µ) = 1 by (4) and Λ0 =
D
q · n−B gB /gAB , we must have p | (n−B). Since n−(D−1)k = (n−B)+1 and gcd(n−B, n−B+1) = 1,
it follows that p ∤ (n − (D − 1)k), hence p ∤ n−(D−1)k gk . Combined with gcd(s1, µ) = 1, this gives p ∤ c0.
8

10 20 30 40 50
Cycle order n
5
10
15
20
25Torsion modulus μ = n/lcm(gA, gB)
(a) Non-Coprime Torsion Modulus μ (k ≤ 12, n ≤ 48)
Upper envelope μ = n/2
0.0 2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0
Vertex index i ∈ ℤ21
−4
−3
−2
−1
0
1
2
3
Image entry / residue
(b) Master B\'ezout Ramp Image on C4 21 (μ = 7)
(D(C4 21)R(u1))i ∈ ℤ
Residue mod μ = 7 (const. s1 = 3)
2
3
4
≥ 5
gAB = gcd(gA, gB)
Figure 3: Lemma 4.2 and Proposition 4.3: (a) non-coprime torsion modulus µ = n/ lcm(gA, gB )
across k ≤ 12, n ≤ 48; (b) image of the master Bézout ramp R(u1) on C4 21 (µ = 7), collapsing
to constant residue s1 = 3 (mod 7).
Proof of Theorem 4.1. Let U D(Ck n) V = S = diag(s0, . . . , sr−1, 0ν ) with U, V ∈ GLn(Z) [11].
Since V maps ⨁n−1 i=r Zei onto K = kerZ(D(Ck n)), the quotient Zn/K identiﬁes via V −1 with Zr
(projection onto coordinates 0, . . . , r − 1). We verify every prime-power lower divisibility bound
and ﬁnish by the exact product squeeze (9).
Step 1: (D/q) | sr−gk (all gk top factors when gk ≥ 1). By (18), D(Ck n)(LgA ) ⊆ (D/q)Zn.
For any w ∈ LgB with Sw := ∑gB −1 c=0 wc ∈ Z, w − Sw gB 1 ∈ VB,Q ⊆ kerQ(D(Ck n)) gives D(Ck n)w =
SwD n−B gB 1 ∈ DZn ⊆ (D/q)Zn. Thus D(Ck n)(M ) ⊆ (D/q)Zn on M = LgA + LgB . By Theo- rem 3.2(a), M is a direct summand of Zn of rank ν + gk containing K (rank ν), so its image
Wk ⊂ Zr under V −1 projected to coordinates 0, . . . , r − 1 is a direct summand of Zr of rank
gk satisfying diag(s0, . . . , sr−1)(Wk) ⊆ (D/q)Zr. For any prime power pe | (D/q), if pe ∤ sr−gk ,
then νp(si) < e for all 0 ≤ i ≤ r − gk, forcing p | wi (0 ≤ i ≤ r − gk) for all w ∈ Wk; hence
W k := Wk/pWk ⊆ {x ∈ Fr p : x0 = · · · = xr−gk = 0} has dimFp W k ≤ gk − 1, contradicting
dimFp W k = gk. Thus (D/q) | sr−gk (including gk = 1, where (D/q) | sr−1, and n | k, where
D = q = 1 holds trivially).
Step 2: Primitive Bézout Perron preimage x and Λ0 | sr−1. Recall q = gAB ˜q and gB =
gAB ˜gB with gcd(˜q, ˜gB ) = 1, so choose u0 ˜q + v0 ˜gB = 1. Deﬁne w(0) i := 1i≡0 (mod gB ), y(0) i :=
1(i mod gA)<gk , and x := u0w(0) + v0y(0) ∈ LgA + LgB . Since w(0) − 1 gB 1 ∈ VB,Q and y(0) − 1 q 1 ∈ VA,Q, we obtain
D(Ck n) x =
( u0
gB
+ v0
q
)
λ0(n, k) 1 = u0 ˜q + v0 ˜gB gAB ˜q ˜gB λ0(n, k) 1 = Λ0 1. (19)
We verify that x mod K is primitive in Zn/K. If x = dz + vA + vB (d ≥ 1, z ∈ Zn, vA ∈ VA, vB ∈
VB ), sum over T0 := {0 ≤ i < L : i ≡ 0 (mod gk)} (valid since L | n; size gAB ˜q˜gB ). Over T0:∑ vA = ˜gB ∑q−1 t=0 vA(tgk) = 0; since gcd(gk, gB ) = 1, i mod gB hits every residue mod gB exactly
˜q times, so ∑ vB = ˜q ∑gB −1 c=0 vB (c) = 0, ∑ w(0) = ˜q, and ∑ y(0) = ˜gB . Hence 1 = u0 ˜q + v0 ˜gB =∑
i∈T0 xi = d ∑ i∈T0 zi, forcing d = 1. Thus the ﬁrst r coordinates (w0, . . . , wr−1) of w := V −1x
have gcd(w0, . . . , wr−1) = 1, and Sw = Λ0(U 1) gives Λ0 | siwi | sr−1wi for all 0 ≤ i < r, proving
Λ0 | sr−1.
If gAB = 1 or µ = 1, then Λ = Λ0 and µgAB −1 = 1, so Steps 1–2 already match (9) in Step 4
below.
Step 3: Non-coprime prime-power bounds (gAB ≥ 2 and µ ≥ 2). Let p be any prime dividing
µ, and set eµ := νp(µ) ≥ 1 and e0 := νp(Λ0) ≥ 0. Let va = R(ua) + ζa (1 ≤ a < gAB ) be the
vectors from Proposition 4.3(b), so D(Ck n)va ≡ ac01 (mod peµ ).
9

• Case A (e0 = 0, i.e. p ∤ Λ0): Choose λinv ∈ Z with λinvΛ0 ≡ 1 (mod peµ ), and set ˜va :=
va − ac0λinvx (1 ≤ a < gAB ). By (17) and (19), D(Ck n)˜va ∈ peµ Zn. If ∑gAB −1 a=1 αa ˜va ≡ 0
(mod p) in Zn/K (i.e. ∑ αa ˜va ∈ K + pZn), applying (SL − I) annihilates K + LgA + LgB (all
L-periodic) and maps ˜va ↦→ ua (mod p) by Proposition 4.3(a), yielding ∑gAB −1 a=1 αaua ≡ 0
(mod p). Evaluating at j = 1, . . . , gAB − 1 forces α1 ≡ · · · ≡ αgAB −1 ≡ 0 (mod p). Thus the
projected vectors V −1 ˜va span a (gAB − 1)-dimensional subspace of Fr p whose lift maps into
peµ Zr, so the Fp-dimension contradiction of Step 1 yields peµ | sr−gAB +1 (and hence peµ | si
for all r − gAB + 1 ≤ i ≤ r − 1).
• Case B (e0 ≥ 1, i.e. p | gcd(µ, Λ0)): Set ˆva := va−av1 for 2 ≤ a < gAB (empty when gAB = 2)
and X := Λ0v1 − c0x. By (17) and (19), D(Ck n)ˆva ∈ peµ Zn, while D(Ck n)v1 = c01 + peµ y1
(y1 ∈ Zn) gives
D(Ck n) X = Λ0(c01 + peµ y1) − c0Λ01 = peµ Λ0 y1 ∈ peµ+e0 Zn ⊆ peµ Zn.
Suppose ∑gAB −1 a=2 αa ˆva + βX ∈ K + pZn. Because p | Λ0, we have X ≡ −c0x (mod p)
(which is L-periodic). Applying (SL − I) modulo p annihilates X, K, and all ζa, leaving∑gAB −1
a=2 αa(ua − au1) ≡ 0 (mod p); evaluating at j = 2, . . . , gAB − 1 forces α2 ≡ · · · ≡
αgAB −1 ≡ 0 (mod p). Thus −βc0x ∈ K + pZn. By Proposition 4.3(c), p ∤ c0, and by Step 2,
x mod K is primitive in Zn/K; hence β ≡ 0 (mod p). Therefore: (i) {ˆv2, . . . , ˆvgAB −1, X}
is Fp-linearly independent in Zr/pZr and maps into peµ Zn, giving peµ | sr−gAB +1; and
(ii) X mod K is primitive modulo p and maps into peµ+e0 Zn, giving peµ+e0 | sr−1.
Combining Cases A and B across all primes p | µ and Step 2 across all primes p | Λ0 proves
µ | sr−gAB +1 and Λ = µΛ0 | sr−1.
Step 4: Coprime chain merging and product squeeze. By Steps 1–3 and gcd(D/q, µ) = 1
(from (4)), for every 1 ≤ j ≤ m = max(a, b) we have (D/q)1j≤a µ1j≤b | sr−1−j , while Λ | sr−1 and
1 | si (0 ≤ i < r−1−m). Multiplying these lower bounds and comparing against Theorem 3.2(c)
gives ( D
q
)gk −1
µgAB −1Λ0 =
r−1∏
i=0
si ≥
( D
q
)a
µb Λ =
( D
q
)gk −1
µgAB −1Λ0.
Equality must hold in every single factor, establishing (11) and (10).
Corollary 4.4 (Uniﬁcation of Classical and Multi-Chain Regimes). Theorem 4.1 immediately
recovers:
(a) Hou–Woo cycles (k = 1) [10]: odd n = 2m + 1 (gk = gA = gB = gAB = 1, Λ = m(m + 1))
gives diag(12m, m(m + 1)); even n = 2m (gk = 1, gA = gB = gAB = m, L = m, µ = 2, Λ0 =
m, Λ = 2m) gives diag(12, 2m−2, 2m, 0m−1).
(b) Nonsingular [7], k = 2 singular [6], and coprime-singular [5] families (gAB = 1 =⇒ b =
0, Λ = Λ0).
(c) Non-coprime and simultaneous multi-chain families (gAB ≥ 2): e.g. SNF(D(C4 21)) =
diag(117, 7, 84, 02), SNF(D(C5 36)) = diag(130, 92, 180, 03), SNF(D(C15 36 )) = diag(130, 30, 05),
SNF(D(C10 105)) = diag(190, 23, 14, 756, 010), and SNF(D(C10 114)) = diag(1108, 38, 2394, 04)
(Figure 2).
5 Constructive Lean 4.36.0 Core and Zero-Float Exact Veriﬁ-
cation
5.1 Standalone Constructive Lean 4.36.0 Core
The module src/lean/AllKCycleCompleteSNFCore.lean compiles cleanly under Lean 4.36.0 with
-DwarningAsError=true, zero Mathlib dependencies, zero Classical.choice, zero sorryAx, and
zero Lean.ofReduceBool (exhaustive #print axioms audit):
10

Table 1: Summary of Lean 4.36.0 axiom audit and zero-ﬂoat exact-integer Python veriﬁcation
(data/f88_exact_verification.json).
Component / Suite Scope Certiﬁed Checks Status
Lean 4.36.0 thm1–thm3 Universal coprimality, gcd(D/q, µ) = 1, gcd(B/gB , µ) = 1 3 univ. [propext, Quot.sound]
Lean 4.36.0 thm4 Concrete non-coprime & simultaneous certiﬁcates 1 decide 0 axioms
Python Suite 1 Thm. 4.1: 367 full exact SNFs (235 nonsing., 71 cop., 61 non-cop.) 367 100% passed
Python Suite 2 Thms. 2.2, 3.2: 168 Faddeev–LeVerrier det∗ & Schur Gram 336 100% passed
Python Suite 3 Lem. 4.2, Prop. 4.3: 95 dual-ramp, R(u) & DX ∈ ΛZn 285 100% passed
Total Python AST audit: floats=0, true_divs=0 988 ALL PASSED
• thm1_all_kcycle_coprimality_core ([propext, Quot.sound]): proves constructively for all n >
0, k, D that gcd(k, B) = 1, gk | gA, gcd(gk, gB ) = 1, gcd(gk, gAB ) = 1, q | D, gAB | q,
gcd(D/q, n/gA) = 1, and gcd(n − B, n − B + 1) = 1.
• thm2_lcm_mu_and_unit_coprimality_core ([propext, Quot.sound]): proves constructively L | n,
µ | (n/gA), µ | (n/gB ), gcd(D/q, µ) = 1, and gcd(B/gB , µ) = 1 (Eq. (4)).
• thm3_layer_sum_and_divisibility_core ([propext, Quot.sound]): proves by induction layerSum(n, k, D)+
kD(D − 1) = D(n − 1) and direct divisibility D | layerSum(n, k, D).
• thm4_finite_exact_certificates (zero axioms, decide): veriﬁes concrete non-coprime and si-
multaneous showcase parameters (C4 21, C4 24, C5 36, C15 36 , C10 105, C10 114).
Honest scope statement: The Lean module certiﬁes these universal scalar coprimality, divisibil-
ity, and summation cores; the Fourier diagonalization, cyclotomic product, Schur-complement
Gram law, Bézout lattice saturation, dual-ramp boundary collapse, and Fp-rank squeeze of The-
orems 2.1–4.1 are proved analytically in Sections 2–4 and veriﬁed by 988 exact integer checks
in Python below.
5.2 Zero-Float Exact-Integer Veriﬁcation Suite
The script src/python/verify_f88_all_kcycle_complete_snf.py self-audits its AST (float_literals
= 0, true_divisions = 0) and certiﬁes 988 exact integer assertions written to data/f88_exact_verification.json
(Table 1). Suite 1 computes exact integer Smith normal forms across all 360 matrices with
1 ≤ k ≤ 10 and 3 ≤ n ≤ 38, plus the 7 high-order showcases (15, 36), (14, 36), (14, 40), (6, 44),
(6, 63), (10, 105), and (10, 114) (367 full SNFs total: 235 nonsingular, 71 coprime singular,
and 61 non-coprime singular, zero mismatches). Suite 2 veriﬁes Theorem 2.2 and the Schur-
complement Gram law (8) via exact Faddeev–LeVerrier characteristic polynomials across all 168
matrices (1 ≤ k ≤ 7, 3 ≤ n ≤ 26). Suite 3 directly veriﬁes Lemma 4.2, Proposition 4.3, and
explicit top-vector divisibility D(Ck n)X ∈ ΛZn across all 95 non-coprime (µ ≥ 2) instances with
1 ≤ k ≤ 15 and 4 ≤ n ≤ 48.
6 Conclusion
Theorem 4.1 closes the Smith normal form and integral cokernel classiﬁcation problem for all
k-cycle power distance matrices D(Ck n) (k ≥ 1, n ≥ 3). The proof architecture—combining
the symmetric kernel-Gram identity (Lemma 3.1), Schur-complement Gram factorization for
intersecting periodic kernel lattices (Theorem 3.2), and dual Bézout coset ramps with shift-
commutator independence (Lemma 4.2 and Proposition 4.3)—provides a general inverse-free
blueprint for computing integral invariant factors of singular circulant and Cayley distance
matrices beyond Ck n, such as Harary graphs, Möbius ladders, and multi-step circulants.
11

Acknowledgments and AI Disclosure
This work was produced in collaboration with Google Antigravity, an agentic AI research assis-
tant, which assisted with algebraic discovery, Lean 4.36.0 formalization, exact integer Python
veriﬁcation, ﬁgure generation, and manuscript drafting. All mathematical statements, formal
proofs, and exact computational certiﬁcates were veriﬁed and are owned by the author.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Fouzul Atik and Pratima Panigrahi. Graphs with few distinct distance eigenvalues irre-
spective of the diameters. Electronic Journal of Linear Algebra, 29:194–205, 2015.
[3] Wei Cheng and Huiqiu Lin. Distance spectra of linear 2-trees. The Electronic Journal of
Combinatorics, 25(4):P4.47, 2018.
[4] Philip J. Davis. Circulant Matrices. John Wiley & Sons, New York, 1979.
[5] Lluis Eriksson. Complete graham–pollak phase classiﬁcation, universal cyclotomic
pseudodeterminant law, coprime-singularity smith normal form, and k-path inertia
bridge for cycle-power distance matrices d(ck n). AIRR.SCIENCE Preprint ARR-2026-
7F5A6A5WXB82Y85R, 2026.
[6] Lluis Eriksson. Exact positive-inertia phase diagram, peak-ridge ﬁnite-n law, universal bulk
limit 1/3, and antipodal unimodular reduction of singular cycle-power distance matrices
d(ck n). AIRR.SCIENCE Preprint ARR-2026-5JN6KY5Q7T8VF9AH, 2026.
[7] Lluis Eriksson. Universal layer-cake factorization, cyclotomic determinant law, explicit
circulant inverse, and smith normal form of distance matrices of all cycle powers ck n.
AIRR.SCIENCE Preprint ARR-2026-6W42AS89H394BBK8, 2026.
[8] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[9] Ante Graovac, Gani Jashari, and Mate Strunje. On the distance spectrum of a cycle.
Aplikace Matematiky, 30(4):286–290, 1985.
[10] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[11] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
12
