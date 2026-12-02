# Exact Positive-Inertia Phase Diagram, Peak-Ridge Finite-n Law, Universal Bulk Limit 1/3, and Antipodal Unimodular Reduction of Singular Cycle-Power Distance Matrices D(C_n^k)

- **AIRR ID:** `ARR-2026-5JN6KY5Q7T8VF9AH` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Resolving the asymptotic positive-inertia and singular Smith Normal Form problems for distance matrices D(C_n^k) of all cycle powers C_n^k (k >= 1, n = 2kq + s >= 2k + 1, 0 <= s <= 2k - 1), we establish four exact spectral and arithmetic classification theorems. First, rewriting the layer-cake circulant spectrum in half-cycle phase coordinates (alpha, beta) with alpha + beta = k - 1 yields an exact finite-n parity-split trigonometric formula, palindromic reflection dualities, and an exact finite-n inertia triple on the peak ridge s = k + 1 (k >= 2, q >= 1, d = gcd(q+1, k-1)): (n_+, n_0, n_-)(D(C_{2kq+k+1}^k)) = (kq + 2 - d, d - 1, k(q + 1)), proved via strictly even zero-mode parity 2kvt. Second, we prove unconditional closed-form rational formulas for alpha_+(k, s) across five infinite families: peak ridge s = k + 1 (1/2), central valley s in {k, k + 2} (1/4 for even k >= 4 and (k-1)^2/(4k(k-2)) for odd k >= 3), singular bands s in {0, 2} (floor((k-1)/2)/(4(2*floor((k-1)/2)+1)) -> 1/8), parity-invariant s = 1 ((k-1)/(2(2k-1)) -> 1/4), and runner-up ridge s in {3, 2k - 1} (strictly < 5/12, -> 5/12). Third, via an exact Dirichlet-character chi_4 Fourier expansion, Weyl equidistribution on T^2, and Parseval's identity, we prove alpha_+(k_m, s_m) -> 1/3 whenever s_m/(2k_m) approaches any irrational u in (0, 1). Fourth, we prove universal antipodal SL(Z) congruences reducing D(C_{2kq+2}^k) and D(C_{2kq}^k) directly to D(P_m^k) for all k >= 1, yielding complete SNFs SNF(D(C_{4q+2}^2)) = diag(1^{2q}, q+1, q+1, 0^{2q}) and SNF(D(C_{4q}^2)) = diag(1^{2q+1}, 2q+1, 0^{2q-2}). Core universal theorems are verified in constructive Lean 4.36.0 and zero-float Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Positive-Inertia Phase Diagram, Peak-Ridge
Finite-n Law, Universal Bulk Limit 1 3 , and Antipodal
Unimodular Reduction of Singular Cycle-Power
Distance Matrices D(C k n )
Lluis Eriksson∗
December 2, 2026
Abstract
Resolving the asymptotic positive-inertia and singular Smith Normal Form problems
posed in [6] for distance matrices D(C k n) ∈ Zn×n of all cycle powers C k n (k ≥ 1, n = 2kq +s ≥
2k+1, 0 ≤ s ≤ 2k−1), we establish four exact spectral and arithmetic classification theorems.
First, rewriting the layer-cake circulant spectrum of [6] in half-cycle phase coordinates (α,β)
with α + β = k − 1 yields an exact finite-n parity-split trigonometric formula for every non-
resonant eigenvalue, establishing palindromic duality α+(k, 2k + 2 − s) = α+(k,s) (3 ≤ s ≤
2k − 1), α+(k, 0) = α+(k, 2), and an explicit finite-n exact inertia triple on the peak ridge
s = k + 1 (k ≥ 2, q ≥ 1, d := gcd(q + 1,k − 1)):
(
n+, n0, n−
)(
D(C k 2kq+k+1) ) = ( kq + 2 − d, d − 1, k(q + 1) )
(Theorem 2.1), proved by showing that every zero mode j = tn/d (1 ≤ t < d) has
strictly even parity 2kvt. Second, we derive unconditional closed-form rational formu-
las for α+(k,s) := limq→∞ n+(D(C k 2kq+s))/(2kq + s) across five infinite residue families
(Theorem 3.1): the peak ridge α+(k,k + 1) = 1 2 (k ≥ 2); the adjacent central valley
α+(k,k) = α+(k,k + 2) = 1 4 (even k ≥ 4) and (k−1)2 4k(k−2) (odd k ≥ 3); the singular bands
α+(k, 0) = α+(k, 2) = ⌊(k−1)/2⌋ 4(2⌊(k−1)/2⌋+1) → 1 8 ; the parity-invariant law α+(k, 1) = k−1 2(2k−1) → 1 4 ;
and the runner-up ridge α+(k, 3) = α+(k, 2k − 1) = 5k−9 6(2k−3) (3 | k) or (k−1)(5k−4) 6k(2k−3) (3 ∤ k),
strictly below 5 12 for all k ≥ 3 and converging to 5 12 . Third, via an exact Dirichlet-
character Fourier expansion of C(αx)C(βx) − S(αx)S(βx) and Weyl equidistribution on
T2, we prove that along any sequence (km,sm) with km → ∞ and irrational normal-
ized residue sm/(2km) → u ∈ (0, 1) \ Q, the positive-inertia density converges to the
universal bulk constant 1 2 − ∫ 1/2 0 2x(1 − x) dx = 1 3 (Theorem 4.1). Fourth, we establish
universal antipodal SL(Z) congruences reducing the singular half-period bands D(C k 2kq+2)
and D(C k 2kq ) directly to k-path distance matrices D(P k m) for all k ≥ 1, and apply them
with the closed-form inverse of [5] to prove the complete Smith Normal Form of all even-
order singular cycle squares: SNF(D(C 2 4q+2)) = diag(12q ,q + 1,q + 1, 02q ) (q ≥ 1) and
SNF(D(C 2 4q )) = diag(12q+1, 2q + 1, 02q−2) (q ≥ 2) (Theorem 5.1). Core universal parity, an-
tipodal distance-sum, and gap-inequality theorems are formally verified in strictly construc-
tive Lean 4.36.0 (0 Classical.choice, 0 sorryAx) alongside an AST-audited zero-float
Python suite.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science. AIRR Record:
ARR-2026-5JN6KY5Q7T8VF9AH (v1). Prepared with Google Antigravity autonomous computational and formal-
verification assistance.
1
AIRR.SCIENCE  ·  ARR-2026-5JN6KY5Q7T8VF9AH v1  [Mathematics]  2 Dec 2026

1 Introduction
The distance matrix D(G) ∈ Zn×n of a connected graph G [2, 4] has classical Graham–Pollak
inertia (n+,n0,n−) = (1, 0,n − 1) on all trees [7], with Smith Normal Form SNF(D(T )) =
diag(1, 1, 2n−3, 2(n − 1)) (n ≥ 3, where 2n−3 denotes n − 3 copies of 2) [8]. On cycle powers Ck n
(k ≥ 1, n ≥ 2k + 1, vertices Z/nZ with D(Ck n)ij = ⌈min(|i − j|,n − |i − j|)/k⌉), the circulant
distance spectrum has been investigated for k = 2 and special classes in [3, 1, 5], and completely
factored for all (n,k) in [6].
Specifically, writing n = 2kq +s (0 ≤ s ≤ 2k −1), g := gcd(n,k), m := n/g, ∆ := ⌈⌊n/2⌋/k⌉,
and
(c1,c2) :=
{
(kq + k − 1, kq) if s = 0,
(k(q + 1), kq + s − 1) if 1 ≤ s ≤ 2k − 1,
Theorem 2.1 of [6] establishes that the eigenvalues λ0,...,λn−1 of D(Ck n) are the Perron row
sum λ0 = R(n,k) > 0, the g − 1 constant resonant eigenvalues λtm = −∆ < 0 (1 ≤ t ≤ g − 1),
and for every non-resonant mode 1 ≤ j ≤ n − 1 with n ∤ kj (ζ = e2πij/n),
λj
(
D(Ck n) ) = ζ (1 − ζc1 )(1 − ζc2 ) (1 − ζ)(1 − ζk) . (1)
While [6] completely determined the determinant, nullity, closed-form inverse, and Smith Nor-
mal Form on all nonsingular cycle powers Ck n, two fundamental questions were left open: (1)
characterizing the exact positive-inertia phase diagram α+(k,s) across all (k,s)—including
whether α+(k,s) ≤ 1 2 universally—and (2) determining the Smith Normal Form of singular
cycle powers D(Ck n), especially along the universal half-period singular bands s ∈ {0, 2}.
This paper resolves both questions structurally and proves exact classification theorems
across all k ≥ 1:
(i) Parity-Split Symbol and Exact Finite-n Peak-Ridge Law (Theorem 2.1): Rewrit-
ing (1) in half-cycle coordinates exposes an exact separation between even and odd Fourier
modes, yields exact palindromic symmetry around s = k + 1, and determines the exact
finite-n inertia triple (kq + 2 − d, d − 1, k(q + 1)) on the peak ridge s = k + 1 for every
k ≥ 2 and q ≥ 1 (d = gcd(q + 1,k − 1)).
(ii) Five Exact Closed-Form Families (Theorem 3.1): Unconditional rational formulas
for s = k + 1 ( 1 2 ), s ∈ {k,k + 2} (→ 1 4 ), s ∈ {0, 2} (→ 1 8 ), s = 1 ( k−1 2(2k−1) → 1 4 ), and
s ∈ {3, 2k − 1} (< 5 12 , → 5 12 ), revealing an abrupt 1 4 → 1 2 jump at s = k → k + 1 and an
observed universal spectral gap ( 5 12 , 1 2 ) across all 2 ≤ k ≤ 30.
(iii) Universal Bulk Limit 1 3 (Theorem 4.1): Exact Fourier–Parseval expansion in terms
of the Dirichlet character χ4 and Weyl equidistribution prove α+(km,sm) → 1 3 whenever
sm/(2km) approaches any irrational u ∈ (0, 1) \ Q.
(iv) Universal Antipodal SL(Z) Reduction and Complete Singular C2 n SNF (Theo-
rem 5.1): Exact antipodal unimodular congruences link D(Ck 2kq+2) and D(Ck 2kq) directly
to D(Pk kq+1) and D(Pk kq) for all k ≥ 1, yielding six-line proofs of SNF(D(C2 4q+2)) and
SNF(D(C2 4q)) for all q.
2 Parity-Split Trigonometric Symbol and Exact Peak-Ridge In-
ertia
For k ≥ 1 and 0 ≤ s ≤ 2k − 1, define the half-cycle phase parameters
(α,β) :=
{
(k − 1, 0) if s = 0,
( 2k−s
2 , s−2 2 ) if 1 ≤ s ≤ 2k − 1, (2)
2

noting that 2α, 2β ∈ Z, α + β = k − 1, c1 = n 2 + α, and c2 = n 2 + β identically for every
n = 2kq + s ≥ 2k + 1. Let S(u) := (−1)⌊u⌋ and C(u) := (−1)⌊u+1/2⌋ denote the 2-periodic
square waves agreeing a.e. with sgn(sin(πu)) and sgn(cos(πu)).
Theorem 2.1 (Parity-Split Spectrum, Reflection Duality, and Exact Peak-Ridge Inertia). Fix
k ≥ 1, 0 ≤ s ≤ 2k − 1, and n = 2kq + s ≥ 2k + 1.
(a) Exact Parity-Split Formula: For every non-resonant index 1 ≤ j ≤ n − 1 (n ∤ kj),
setting xj := j/n ∈ (0, 1),
λj
(
D(Ck n) ) = (−1)j sin(πc1xj) sin(πc2xj) sin(πxj) sin(πkxj) =



+ sin(παxj) sin(πβxj) sin(πxj) sin(πkxj) (j even),
− cos(παxj) cos(πβxj) sin(πxj) sin(πkxj) (j odd). (3)
Consequently, the asymptotic positive-inertia density α+(k,s) := limq→∞ n+(D(Ck 2kq+s))/(2kq+
s) exists, is rational, obeys |n+(D(Ck n)) − α+(k,s) n| ≤ 10k + 6, and equals
α+(k,s) =
∫ 1/2
0
(
1{β̸=0} 1{S(αx)S(βx)S(kx)>0} + 1{−C(αx)C(βx)S(kx)>0}
)
dx. (4)
Moreover, α+(k,s) obeys the exact reflection dualities
α+(k, 2k + 2 − s) = α+(k,s) (3 ≤ s ≤ 2k − 1), α+(k, 0) = α+(k, 2). (5)
(b) Exact Finite-n Peak-Ridge Law (s = k + 1): For every k ≥ 2 and every q ≥ 1, let
n = 2kq + k + 1 and d := gcd(q + 1,k − 1). Then
n+
(
D(Ck n) ) = kq + 2 − d, n0 ( D(Ck n) ) = d − 1, n− ( D(Ck n) ) = k(q + 1). (6)
Proof. (a) Writing 1 − e2πiθ = −2ieπiθ sin(πθ) in (1), the prefactor phase is exp ( πixj(2 + c1 +
c2 − 1 − k)
)
. Because c1 + c2 = n + k − 1 for every 0 ≤ s ≤ 2k − 1, this phase equals
eπinxj = eπij = (−1)j, yielding the middle expression in (3). Substituting c1xj = j 2 + αxj and
c2xj = j 2 +βxj: when j = 2r is even, sin(πr+παxj) sin(πr+πβxj) = (−1)2r sin(παxj) sin(πβxj);
when j = 2r + 1 is odd, sin(πr + π 2 + παxj) sin(πr + π 2 + πβxj) = (−1)2r cos(παxj) cos(πβxj),
and (−1)j = −1 gives (3).
Because λn−j = λj, counting positive modes in {1,...,n − 1} equals twice the count in
{1,..., ⌊(n − 1)/2⌋} (plus at most one midpoint j = n/2). For x ∈ (0, 1/2), sin(πx) > 0, so the
signs of λ2r and λ2r+1 depend purely on S(αx)S(βx)S(kx) and −C(αx)C(βx)S(kx) away from
the breakpoints where kx ∈ Z, 2αx ∈ Z, or 2|β|x ∈ Z. There are at most ⌊k/2⌋+⌊α⌋+⌊|β|⌋ ≤ 3 2 k
interior breakpoints in (0, 1/2), partitioning (0, 1/2) into B ≤ 3 2 k + 1 open subintervals on each
of which the parity signs are constant. On any open interval (a,b) ⊂ (0, 1/2), the number of
even integers j ∈ (na,nb) differs from 1 2 n(b − a) by at most 1 (and likewise for odd j). Summing
over both parities, doubling for j ↔ n − j, and accounting for λ0 > 0, at most g − 1 < k
resonant modes, at most B − 1 endpoint hits, and j = n/2 yields |n+(D(Ck n)) − α+(k,s) n| ≤
4B + 2(B − 1) + k + 2 ≤ 10k + 6 (establishing convergence to (4) at rate O(k/n)). Under
s ↦→ 2k + 2 − s (3 ≤ s ≤ 2k − 1), (α,β) ↦→ (β,α) leaves (4) invariant; for s ∈ {0, 2}, both have
(α,β) = (k − 1, 0), proving (5).
(b) At s = k + 1, n = 2kq + k + 1 = (2q + 1)k + 1, so gcd(n,k) = 1 (zero resonant modes)
and c1 = c2 = k(q + 1). Hence (3) gives
λj = (−1)j sin2(πk(q + 1)j/n) sin(πj/n) sin(πkj/n) (1 ≤ j ≤ n − 1).
3

0.0 0.2 0.4 0.6 0.8 1.0
Normalized residue u = s/(2k) ∈ [0, 1)
0.1
0.2
0.3
0.4
0.5Positive-inertia density α + (k, s)
Exact Positive-Inertia Phase Diagram of Cycle Powers Ck n Across u = s/(2k)
k = 10
k = 24
k = 40
Observed spectral gap (5/12, 1/2)
Peak ridge s = k + 1: α + = 1/2
Runner-up limit s = 3, 2k − 1: 5/12
Universal bulk limit 1/3 (Theorem 3.1)
Central valley s = k, k + 2 & s = 1: 1/4
Figure 1: Exact positive-inertia phase diagram α+(k,s) versus normalized residue u = s/(2k) ∈
[0, 1) for k = 10, 24, 40. The diagram highlights the universal bulk plateau at 1 3 (Theorem 4.1),
the abrupt central cliff 1 4 → 1 2 from s = k to s = k + 1, the runner-up ridge s ∈ {3, 2k − 1} → 5 12
(Theorem 3.1), and the observed universal spectral gap ( 5 12 , 1 2 ).
Thus λj = 0 ⇐⇒ n | k(q + 1)j ⇐⇒ n | (q + 1)j (since gcd(n,k) = 1). Because gcd(q + 1,n) =
gcd(q + 1, 2k(q + 1) − (k − 1)) = gcd(q + 1,k − 1) = d, there are exactly d − 1 zero modes
jt := tn/d (1 ≤ t ≤ d − 1), proving n0 = d − 1.
For every nonzero 1 ≤ j ≤ n − 1, sgn(λj) = (−1)j+⌊kj/n⌋ (since sin(πxj) > 0 and
sgn(sin(πkxj)) = (−1)⌊kj/n⌋). Partition {1,...,n − 1} into the k blocks Ir := {j : ⌊kj/n⌋ = r}
(0 ≤ r ≤ k − 1). Since rn/k = r(2q + 1) + r/k with 0 ≤ r/k < 1 and n − 1 = k(2q + 1), we have
⌊rn/k⌋ = r(2q + 1) for every 0 ≤ r ≤ k − 1, so every block
Ir =
{
r(2q + 1) + 1, ..., (r + 1)(2q + 1)
}
(0 ≤ r ≤ k − 1)
consists of exactly 2q +1 consecutive integers whose first and last elements both have parity r+1
(mod 2). Hence every block Ir contains exactly q integers with j ≡ r (mod 2) (positive sign)
and q + 1 integers with j ⁄≡ r (mod 2) (negative sign), totaling kq positive-sign and k(q + 1)
negative-sign indices across {1,...,n − 1}.
Finally, write k − 1 = du (u ≥ 1) and q + 1 = dv (v ≥ 1) when d ≥ 2, so n = d(2kv − u) and
each zero mode jt = t(2kv − u) (1 ≤ t<d) satisfies
jt +
⌊kjt
n
⌋
= t(2kv − u) +
⌊ (du + 1)t
d
⌋
= t(2kv − u) + tu +
⌊t
d
⌋
= 2kvt,
which is strictly even for every 1 ≤ t < d (formally verified in Lean 4.36.0 via thm1_peak_
ridge_zero_mode_even_parity). Hence all d − 1 zero modes lie exclusively among the kq
positive-sign indices, leaving n− = k(q + 1) untouched and n+ = 1 + kq − (d − 1) = kq + 2 − d
(adding λ0 = R> 0).
3 Exact Closed-Form Laws for Five Infinite Residue Families
Theorem 3.1 (Five Closed-Form Positive-Inertia Families of D(Ck n)). For every integer k ≥ 2,
the exact rational positive-inertia density α+(k,s) satisfies:
4

(a) Peak Ridge (s = k + 1, k ≥ 2): α+(k,k + 1) = 1 2 .
(b) Adjacent Central Valley (s = k and s = k + 2, k ≥ 3):
α+(k,k) = α+(k,k + 2) =



1
4 (k ≥ 4 even),
(k − 1)2
4k(k − 2) (k ≥ 3 odd)
−→ 1 4 .
(c) Singular Half-Period Bands (s = 0 and s = 2, k ≥ 2): With M := ⌊(k − 1)/2⌋,
α+(k, 0) = α+(k, 2) = M 4(2M + 1) =



k − 2
8(k − 1) (k ≥ 2 even),
k − 1
8k (k ≥ 3 odd)
−→ 1 8 .
(d) Parity-Invariant Band (s = 1, k ≥ 1):
α+(k, 1) = k − 1 2(2k − 1) −→ 1 4 .
(e) Runner-Up Ridge (s = 3 and s = 2k − 1, k ≥ 3):
α+(k, 3) = α+(k, 2k − 1) =



5k − 9
6(2k − 3) (3 | k),
(k − 1)(5k − 4)
6k(2k − 3) (3 ∤ k),
which satisfies α+(k, 3) < 5 12 strictly for all k ≥ 3 and converges to 5 12 as k → ∞.
Proof. By Theorem 2.1(a), it suﬀices to evaluate (4) for s ∈ {k + 1,k, 0, 1, 3} (with s = k + 2,
s = 2, and s = 2k − 1 following from (5)).
(a) At s = k + 1, Theorem 2.1(b) gives n+(D(Ck 2kq+k+1))/(2kq + k + 1) = (kq + 2 − d)/(2kq +
k + 1) → 1 2 (equivalently, α = β = k−1 2 makes S(αx)S(βx) = C(αx)C(βx) = 1 a.e., so the
integrand of (4) is identically 1 on (0, 1/2)).
(b) For any s ≥ 3, write (4) as
1 − 2α+(k,s) =
∫ 1/2
0
(
C(αx)C(βx) − S(αx)S(βx)
)
S(kx) dx. (7)
Notice that C(u)C(v)−S(u)S(v) is nonzero iff S(u)S(v) = −C(u)C(v), which holds iff 4 sin(πu) sin(πv) cos(πu) cos(πv)
= sin(2πu) sin(2πv) < 0, or equivalently | cos(π(u−v))| < | cos(π(u+v))|. Whenever this occurs,
cos(π(u + v)) = cos(πu) cos(πv) − sin(πu) sin(πv) shares the sign of cos(πu) cos(πv), so
C(u)C(v) − S(u)S(v) = 2 sgn
(
cos(π(u + v))
)
· 1{| cos(π(u−v))|<| cos(π(u+v))|}.
Setting u = αx, v = βx gives u + v = (k − 1)x and |u − v| = |k + 1 − s| x.
At s = k, |k + 1 − s| = 1, so | cos(πx)| < | cos(π(k − 1)x)| ⇐⇒ dist((k − 1)x, Z) < x
on x ∈ (0, 1/2). On each cosine lobe centered at xr = r k−1 (1 ≤ r ≤ ⌊(k − 1)/2⌋), solving
|(k − 1)x − r| < x gives the open interval Sr := ( r k, r k−2 ) ∩ (0, 1 2 ). Crucially, on every Sr,
cos(π(k − 1)x) has sign (−1)r and kx ∈ (r,r + 2r k−2 ) ⊂ (r,r + 1) (since 2r ≤ k − 2 when
r< (k − 1)/2, and at r = (k − 1)/2 for odd k, x< 1 2 =⇒ kx< k 2 = r + 1 2 <r + 1), so sin(πkx)
also has sign (−1)r everywhere on Sr! Thus sgn(cos(π(k − 1)x) sin(πkx)) = +1 on every Sr,
giving 1 − 2α+(k,k) = 2 ∑⌊(k−1)/2⌋ r=1 |Sr|:
5

• For even k = 2m ≥ 4: m−1 2m−2 = 1 2 , so all m − 1 intervals lie inside (0, 1/2) and 2 ∑m−1 r=1 ( r 2m−2 −
r
2m ) = 2 · 2 2m(2m−2) · (m−1)m 2 = 1 2 , whence α+(k,k) = 1 4 .
• For odd k = 2m + 1 ≥ 3: the first m − 1 intervals are unclipped and Sm = ( m 2m+1 , 1 2 ), so
1 − 2α+(k,k) = 2
(∑m−1
r=1
2r
k(k−2) + 1 2k ) = 2m(m−1)+(2m−1) k(k−2) = 2m2−1 4m2−1 (as k(k − 2) = 4m2 − 1),
whence α+(k,k) = m2 4m2−1 = (k−1)2 4k(k−2) .
(c) At s = 0, β = 0 and α = k − 1, so the even indicator in (4) vanishes and α+(k, 0) is
the measure of {x ∈ (0, 1/2) : cos(π(k − 1)x) sin(πkx) < 0}. The zeros of cos(π(k − 1)x) are
zr := 2r−1 2(k−1) and the zeros of sin(πkx) are wr := r k . Since zr <wr <zr+1 for all 1 ≤ r ≤ M :=
⌊(k − 1)/2⌋ (as 2r < k ⇐⇒ 2rk − k < 2rk − 2r ⇐⇒ zr < wr, while wr < 1 2 ≤ zM +1), the
sign of cos(π(k − 1)x) sin(πkx) is strictly negative precisely on the M disjoint intervals (zr,wr)
(1 ≤ r ≤ M ). Summing their lengths gives
α+(k, 0) =
M∑
r=1
(r
k − 2r − 1 2(k − 1) ) = M∑ r=1 k − 2r 2k(k − 1) = M (k − 1 − M ) 2k(k − 1) = M 4(2M + 1) ,
since k − 1 − M = M and k = 2M + 1 for odd k, while k − 1 − M = M + 1 and k − 1 = 2M + 1
for even k.
(d) At s = 1, α = 2k−1 2 and β = − 1 2 . On (0, 1/2), sin(πβx) = − sin(πx/2) < 0 and
cos(πβx) = cos(πx/2) > 0 everywhere. Thus:
• Even modes are positive iff sin(π 2k−1 2 x) sin(πkx) < 0. The zeros r k and 2r 2k−1 strictly interlace
with r k < 2r 2k−1 < r+1 k on (0, 1/2) for 1 ≤ r ≤ M := ⌊(k − 1)/2⌋ (and 2M 2k−1 < 1 2 ), yielding even
contribution ∑M r=1( 2r 2k−1 − r k ) = M (M +1) 2k(2k−1) .
• Odd modes are positive iff cos(π 2k−1 2 x) sin(πkx) < 0. The zeros 2r−1 2k−1 and r k strictly interlace
with 2r−1 2k−1 < r k ≤ 1 2 for 1 ≤ r ≤ N := ⌊k/2⌋, yielding odd contribution ∑N r=1( r k − 2r−1 2k−1 ) =
N (2k−N −1)
2k(2k−1) .
Adding both contributions and applying the universal identity M (M + 1) + N (2k − N − 1) =
k(k − 1) (formally verified in Lean 4.36.0 via thm3_closed_form_identities_and_gaps) yields
α+(k, 1) = k(k−1) 2k(2k−1) = k−1 2(2k−1) .
(e) At s = 3, α = 2k−3 2 and β = 1 2 , so both sin(πβx) > 0 and cos(πβx) > 0 on (0, 1/2). For
even modes, kx − 2k−3 2 x = 3 2 x < 3 4 < 1, so the zeros r k and 2r 2k−3 strictly interlace on (0, 1/2),
making sin(π 2k−3 2 x) sin(πkx) < 0 on ( r k, min( 1 2 , 2r 2k−3 )) for 1 ≤ r ≤ M := ⌊(k − 1)/2⌋. For even
k = 2m (M = m − 1), 4M = 4m − 4 < 4m − 3 = 2k − 3 is unclipped, giving
αeven + (2m, 3) = 1 2 − m−1∑ r=1 3r k(2k − 3) = 1 2 − 3(m − 1)m 2k(2k − 3) = 5k − 6 8(2k − 3) .
For odd k = 2m + 1 (M = m), only r = m clips at 1 2 (adding 1 2 − m 2m+1 = 1 2k ), giving
αeven + (2m + 1, 3) = 1 2 − 3(m − 1)m 2k(2k − 3) − 1 2k = 5k2 − 12k + 9 8k(2k − 3) .
For odd modes, cos(π 2k−3 2 x) sin(πkx) < 0 switches relative zero order at x = 1 3 ( 2r−1 2k−3 = r k ⇐⇒
3r = k), while 2r−1 2k−3 < 1 2 holds for every 1 ≤ r ≤ M (since 4M − 2 ≤ 2k − 4 < 2k − 3).
6

5 10 15 20 25 30
Power parameter k
0.1
0.2
0.3
0.4
0.5Exact rational density α + (k, s)
5/12
1/3 (bulk)
1/4
1/8
Five Proved Closed-Form Positive-Inertia Families of D(Ck n) (Theorem 2.1)
s = k + 1 ( = 1/2)
s = 3, 2k − 1 → 5/12
s = k, k + 2 → 1/4
s = 1: (k − 1)/(2(2k − 1)) → 1/4
s = 0, 2 → 1/8
Figure 2: Exact rational values of the five proved closed-form families across 3 ≤ k ≤ 30
(Theorem 3.1): the peak ridge s = k + 1 ( 1 2 ), runner-up ridge s ∈ {3, 2k − 1} (→ 5 12 ), central
valley s ∈ {k,k + 2} (→ 1 4 ), parity-invariant band s = 1 ( k−1 2(2k−1) → 1 4 ), and singular half-period
bands s ∈ {0, 2} (→ 1 8 ).
Setting L1 := ⌊k/3⌋, the negative intervals are ( 2r−1 2k−3 , r k ) for 1 ≤ r ≤ L1 and ( r k, 2r−1 2k−3 ) for
L1 + 1 ≤ r ≤ M (with the r = k/3 term vanishing when 3 | k), yielding
αodd + (k, 3) =
L1∑
r=1
k − 3r
k(2k − 3) +
M∑
r=L1+1
3r − k
k(2k − 3)
= L1(2k − 3L1 − 3) + (M − L1)(3M + 3L1 + 3 − 2k) 2k(2k − 3) .
Adding αeven + + αodd + across the six residue classes k = 6t + c (0 ≤ c ≤ 5) cancels all parity
terms identically to produce 5k−9 6(2k−3) for 3 | k and (k−1)(5k−4) 6k(2k−3) for 3 ∤ k. Finally, the strict gap
α+(k, 3) < 5 12 for all k ≥ 3 follows from 2(5k − 9) < 5(2k − 3) and 2(5k2 − 9k + 4) < 5k(2k − 3)
(formally verified in Lean 4.36.0 via thm3_closed_form_identities_and_gaps).
4 Universal Bulk Limit 1 3 via Dirichlet–Fourier Expansion
Theorem 4.1 (Universal Irrational-Slope Bulk Limit 1 3 ). Let (km,sm)m≥1 be any sequence of
integers with km → ∞, 3 ≤ sm ≤ 2km − 1, and normalized residue um := sm/(2km) → u ∈
(0, 1) \ Q (irrational). Then
lim
m→∞
α+(km,sm) = 1 3 . (8)
Proof. Let χ4 be the non-principal Dirichlet character modulo 4 (χ4(1) = 1, χ4(3) = −1,
χ4(even) = 0). Recall the classical L2-convergent Fourier series of the 2-periodic square waves:
S(t) = 2 πi ∑ p∈2Z+1 eπipt p , C(t) = 2 π ∑ p∈2Z+1 χ4(p) p eπipt.
7

Because χ4(p)χ4(q) + 1 equals 2 if p ≡ q (mod 4) and 0 otherwise, multiplying these series in
L2(T2) yields the exact two-variable Fourier expansion
F (t1,t2) := C(t1)C(t2) − S(t1)S(t2) = 8 π2 ∑ p,q∈2Z+1
p≡q (mod 4)
eπi(pt1+qt2)
pq . (9)
For fixed (k,s) with α = 2k−s 2 and β = s−2 2 , observe that αx + βx = (k − 1)x = kx − x, so
setting θm(x) := kmx and ψm(x) := βmx gives αmx = θm(x) − x − ψm(x) and
1 − 2α+(km,sm) =
∫ 1/2
0
F
(
θm(x) − x − ψm(x), ψm(x)
)
S
(
θm(x)
)
dx.
Let µm be the pushforward of normalized Lebesgue measure 2 dx on [0, 1/2] under the map
x ↦→ (θm(x) mod 2, ψm(x) mod 2, x) ∈ T2 × [0, 1/2] (where T = R/2Z). For any integer
pair (a,b) ∈ Z2 \ {(0, 0)} and any continuous h ∈ C([0, 1/2]), the frequency akm + bβm =
km(a + bum) − b satisfies |akm + bβm| → ∞ because um → u /∈ Q implies a + bu ⁄= 0. By the
Riemann–Lebesgue lemma,
∫ 1/2
0
eπi(akm+bβm)xh(x) dx −→ 0 (m → ∞),
so by Weyl’s equidistribution criterion, µm converges weakly to the product Lebesgue measure
1
4 dθdψ⊗2 dx on T2×[0, 1/2]. Because the bounded integrand G(θ,ψ,x) := F (θ−x−ψ,ψ)S(θ) is
piecewise constant on T2 ×[0, 1/2] with discontinuity set contained in finitely many codimension-
1 hyperplanes (θ,ψ,θ − x − ψ ∈ 1 2 Z) of Lebesgue measure 0, the Portmanteau theorem yields
lim
m→∞
(
1 − 2α+(km,sm)
)
=
∫ 1/2
0
(
1
4
∫∫
[0,2]2
F (θ − x − ψ, ψ) S(θ) dψdθ
)
dx.
Finally, evaluate the inner double integral via Parseval’s identity on [0, 2]2 using (9) and S(θ) =
2
πi
∑
r∈2Z+1
eπirθ
r : integrating eπi(p(θ−x−ψ)+qψ+rθ) over (θ,ψ) ∈ [0, 2]2 retains exclusively the
diagonal modes q = p and r = −p, leaving
1
4
∫∫
[0,2]2
F (θ −x−ψ, ψ) S(θ) dψdθ = 8 π2 · 2 πi ∑ p∈2Z+1 e−πipx −p3 = 32 π3 ∑ p≥1
p odd
sin(πpx)
p3 = 4x(1 −x)
for all x ∈ [0, 1] (since
∫ 1
0 4x(1 − x) sin(πpx) dx = 16 π3p3 for odd p and 0 for even p). Integrating
over x ∈ [0, 1/2] gives limm→∞(1 − 2α+(km,sm)) =
∫ 1/2
0 4x(1 − x) dx = 1 3 , proving (8).
Remark 4.2 (Rational Resonances and Observed Spectral Gap ( 5 12 , 1 2 )). When sm/(2km) →
u = a/b ∈ Q, off-diagonal triples satisfying (p + r)b + (q − p)a = 0 resonate and produce exact
rational deviations from 1 3 (for example, u = 1 2 produces the valley 1 4 at s = k and the peak 1 2 at
s = k + 1, while u → 0 produces 1 8 , 1 4 , 5 12 ). Exhaustive zero-float evaluation across all 928 pairs
(k,s) with 2 ≤ k ≤ 30 and 0 ≤ s ≤ 2k − 1 in Suite 2 of data/f77_exact_verification.json
reveals a striking universal spectral gap: α+(k,s) < 5 12 for every s ⁄= k + 1 (with maximum 658
1595 ≈ 0.4125 at (k,s) = (29, 3) and (30, 3) giving 47 114 ≈ 0.4123). Proving α+(k,s) < 5 12 for all
k ≥ 2 and s ⁄= k + 1 is posed as Open Problem OP1.
8

5 Universal Antipodal SL(Z) Reduction and Complete Singular
C 2 n SNF
We now resolve Open Problem OP2 of [6] along the universal half-period singular bands
s ∈ {0, 2} by constructing an exact unimodular congruence linking singular cycle powers Ck 2m
directly to k-paths Pk m.
Theorem 5.1 (Universal Antipodal SL(Z) Reduction and Complete Singular C2 n SNF). Let
k ≥ 1 and q ≥ 1.
(a) Universal Antipodal Congruence at s = 2 (n = 2kq + 2): Set m := kq + 1. Then
D(Ck 2kq+2) ∼=SL2m(Z) 0kq×kq ⊕
( 2(q + 1) (q + 1)1T m
(q + 1)1m D(Pk m)
)
. (10)
(b) Universal Antipodal Congruence at s = 0 (n = 2kq, q ≥ 2): Set m := kq. Define
Ak,q := 2
(
(q + 1)Jk − Ik
)
∈ Zk×k and Bk,q ∈ Zk×m by (Bk,q)i,j := q if k | (i − j) and q + 1
otherwise. Then
D(Ck 2kq) ∼=SL2m(Z) 0(kq−k)×(kq−k) ⊕
(Ak,q Bk,q
BT k,q D(Pk m)
)
. (11)
(c) Complete Smith Normal Form of Even-Order Singular Cycle Squares (k = 2):
SNF
(
D(C2 4q+2) ) = diag ( 12q, q + 1, q + 1, 02q) (∀ q ≥ 1), (12)
SNF
(
D(C2 4q) ) = diag ( 12q+1, 2q + 1, 02q−2) (∀ q ≥ 2). (13)
Proof. Write D(Ck 2m) = ( D0 D1 D1 D0 ) in antipodal m × m blocks, where (D0)ij = dCk 2m (i,j) =
⌈|i − j|/k⌉ = D(Pk m)ij (since |i − j| <m = n/2) and (D1)ij = dCk 2m (i,j + m) = ⌈(m − |i − j|)/k⌉.
Applying the unimodular congruence U :=
(Im Im
0 Im
)
∈ SL2m(Z) gives
UD(Ck 2m) UT =
(2(D0 + D1) D0 + D1
D0 + D1 D(Pk m)
)
.
(a) When m = kq + 1, Theorem thm2a_antipodal_sum_s2_universal (proved for all
k ≥ 1,q ≥ 1, 0 ≤ r ≤ m in Lean 4.36.0) shows ⌈r/k⌉ + ⌈(m − r)/k⌉ = q + 1 identically, so
D0 + D1 = (q + 1)Jm. Subtracting row 0 from rows 1,...,m − 1 (and symmetrically columns)
annihilates rows and columns 1,...,m − 1 completely, yielding (10).
(b) When m = kq, Theorem thm2b_antipodal_sum_s0_universal (Lean 4.36.0) shows
⌈r/k⌉ + ⌈(m − r)/k⌉ equals q if k | r and q + 1 otherwise. Hence rows i and i + tk (0 ≤ i<k,
1 ≤ t < q) of D0 + D1 are identical; subtracting row i from row i + tk (and symmetrically
columns) annihilates m − k = kq − k rows and columns, leaving (11).
(c) Set k = 2. Case n = 4q + 2 (m = 2q + 1): Denote the (m + 1) × (m + 1) core in (10)
by Nq. By [5, Theorem 2.1], for odd m = 2q + 1, D(P 2 m)−1 = −L(Pm) + 1 m (e1 + em)(e1 +
em)T + 4m m2−1 (s − m+1 2m (e1 + em))(s − m+1 2m (e1 + em))T (where sj = (−1)j−1). Since L(Pm)1 = 0,
(e1 + em)T 1 = 2, and sT 1 = 1, we get 1TD(P 2 m)−11 = 4 m + 4m m2−1 · 1 m2 = 4m m2−1 = 2q+1 q(q+1) . Because
det(D(P 2 2q+1)) = q(q + 1) [5], the Schur complement yields
det(Nq) = q(q + 1)
(
2(q + 1) − (q + 1)2 · 2q + 1 q(q + 1) ) = −(q + 1)2.
Moreover, by [5, Theorem 2.2], SNF(D(P 2 2q+1)) = diag(12q,q(q + 1)). Choosing W1,W2 ∈
GL2q+1(Z) with W1D(P 2 2q+1)W2 = diag(12q,q(q + 1)), the matrix diag(1,W1)Nq diag(1,W2) has
9

1 2 3 4 5 6 7 8 9 10 11 12
Period index q (n = 2kq + k + 1)
0
1
2
3
4
5Exact nullity n0 = d − 1 (subtracted from n + )
(a) Peak-Ridge Zero-Mode Notches (Theorem 1.1(b))
k = 3 (d − 1 = gcd(q + 1, 2) − 1)
k = 5 (d − 1 = gcd(q + 1, 4) − 1)
k = 7 (d − 1 = gcd(q + 1, 6) − 1)
2 3 4 5 6 7 8 9
Half-period index q
4
6
8
10
12
14
16
18Non-unit nonzero SNF invariant factor
(b) Complete Singular C2 n  SNF Invariants (Theorem 4.1)
C2 4q: cyclic factor 2q + 1 (n0 = 2q − 2)
C2 4q + 2: double factor [q + 1, q + 1] (n0 = 2q)
Figure 3: (a) Exact finite-n peak-ridge zero-mode notches n0 = d − 1 = gcd(q + 1,k − 1) − 1
subtracted exclusively from n+ while n− = k(q + 1) remains invariant (Theorem 2.1(b)). (b)
Complete singular Smith Normal Form invariants of D(C2 4q) and D(C2 4q+2) proved via antipodal
SL(Z) reduction to D(P 2 m) (Theorem 5.1).
row 0 and column 0 divisible by q + 1; eliminating the 2q unit pivots produces I2q ⊕ B2, where
every entry of the remaining 2 × 2 integer block B2 is divisible by q + 1 and | det(B2)| = (q + 1)2.
Hence SNF(B2) = diag(q + 1,q + 1), proving (12).
Case n = 4q (m = 2q, q ≥ 2): Denote the (2q + 2) × (2q + 2) core in (11) by Mq. Subtracting
row 0 from row 1 and column 0 from column 1 yields
Mq ∼=SL2q+2(Z) ~Mq :=


2q 2 rT 0
2 −4 sT
r0 s D(P 2 2q)

,
where r0 = (q + 1 2 )1 − 1 2 s and s = (1, −1,..., 1, −1)T . By [5, Theorem 2.1], for even m = 2q,
D(P 2 m)−1 = −L(Pm) + 1 m (e1 +em)(e1 +em)T + 1 m (2s−e1 +em)(2s−e1 +em)T . Direct evaluation
gives 1TD−11 = 4 m = 2 q , sTD−11 = 0, and sTD−1s = −4(m − 1) + 4(m−1)2 m = − 2(2q−1) q . Hence
the 2 × 2 Schur complement of D(P 2 2q) in ~Mq is
SSchur =
(2q 2
2 −4
)
−
(
(q + 1 2 )2 2 q − 2q−1 2q 2q−1 q
2q−1
q − 2(2q−1) q
)
=
(
− q+1 q 1 q
1
q − 2 q
)
.
Because det(D(P 2 2q)) = −q2 [5], we immediately obtain two exact determinants:
(1) det(Mq) = det( ~Mq) = (−q2) det(SSchur) = (−q2) · 2q+1 q2 = −(2q + 1);
(2) deleting row 0 and column 0 of ~Mq leaves a (2q +1)×(2q +1) principal minor of determinant
(−q2) · (SSchur)1,1 = (−q2) ( − 2 q ) = 2q.
Thus the (2q + 1)-st determinantal divisor d2q+1(Mq) divides both | det(Mq)| = 2q + 1 and
the principal minor 2q. Since gcd(2q, 2q + 1) = 1, d2q+1(Mq) = 1, forcing SNF(Mq) =
diag(12q+1, 2q + 1) and proving (13).
10

6 Formal Lean 4.36.0 Verification and Zero-Float Computational
Audit
(1) Strictly Constructive Lean 4.36.0 Core (src/lean/CyclePower
InertiaPhaseCore.lean): Compiled standalone (Mathlib-free) under -Dwarning
AsError=true; exhaustive #print axioms auditing confirms zero Classical.choice,
zero sorryAx, and zero Lean.ofReduceBool across all five public theorems:
• thm1_peak_ridge_zero_mode_even_parity: universal proof for all d ≥ 2,u ≥ 1,v ≥
1,t<d that jt + ⌊kjt/n⌋ = 2kvt;
• thm2a_antipodal_sum_s2_universal and thm2b_antipodal_sum_s0_universal: uni-
versal proofs for all k ≥ 1,q ≥ 1 of the antipodal distance-sum laws underlying (10) and
(11);
• thm3_closed_form_identities_and_gaps: universal proof for all k ≥ 3 of the s = 1
parity collapse M (M + 1) + N (2k − N − 1) = k(k − 1) and strict < 5 12 / < 1 8 gap
inequalities;
• thm4_exact_finite_peak_ridge_certificates: kernel-decided (0 axioms) verifica-
tion of the exact peak-ridge inertia formula (6) across seven representative (k,q) pairs.
Scope note: The trigonometric reduction, Weyl equidistribution proof of Theorem 4.1,
interval summations in Theorem 3.1, and Schur-complement SNF proofs in Theorem 5.1(c)
are proved analytically in Sections 2–5; the Lean module formally certifies the universal
integer/arithmetic engines and finite peak-ridge checks.
(2) Zero-Float Exact-Rational Python Suite (src/python/verify_cycle_powers_
inertia_phase_diagram.py): Self-audited via ast (AST_FLOATS=0, AST_DIVS=0), writing
data/f77_exact_verification.json:
• Suite 1 (19 checks): Exact Q-rational Sylvester inertia of D(Ck 2kq+k+1) confirming (6)
across 2 ≤ k ≤ 6;
• Suite 2 (228 family checks + 928 full-grid checks): Exact rational verification of all
five closed-form families (Theorem 3.1), reflection dualities (5), and strict spectral gap
α+(k,s) < 5 12 for every 2 ≤ k ≤ 30, s ⁄= k + 1;
• Suite 3 (6 Fibonacci scales): Exact rational verification of convergence
α+(Fm, 2Fm−1) → 1 3 (reaching error < 1 200 at k = 89);
• Suite 4 (20 + 13 checks): Exact integer SNF verification of the antipodal congruences
(10)–(11) across 1 ≤ k ≤ 4 and complete singular C2 n SNFs (12)–(13) up to n = 30.
7 Open Problems
OP1. Universal Spectral Gap ( 5 12 , 1 2 ): Prove unconditionally that α+(k,s) < 5 12 for every
k ≥ 2 and every s ⁄= k + 1, establishing 1 2 (at s = k + 1) as an isolated global maximum
separated by a universal gap of width 1 12 from all other cycle-power residue classes.
OP2. Higher-k Singular SNF via Antipodal Reduction: Combine Theorem 5.1(a)–(b)
with the k-path SNF classification for k ≥ 3 (and the odd-order singular class n = 12t+9
for k = 2, where empirical SNF equals diag(112t+6, 2(t+ 1)(3t+ 2), 0, 0)) to obtain closed-
form SNFs for all singular cycle powers D(Ck n).
11

Data Availability and Reproducibility Statement
All formal proofs (src/lean/CyclePowerInertiaPhaseCore.lean), zero-float verification
code (src/python/verify_cycle_powers_inertia_phase_diagram.py), exact certificate data
(data/f77_exact_verification.json), and figure-generation code (src/python/generate_
figures.py) are archived verbatim inside AIRR Record ARR-2026-5JN6KY5Q7T8VF9AH under
open licenses (CC-BY-4.0 for manuscript, CC0-1.0 for data, MIT for software).
References
[1] Abdollah Alhevaz, Maryam Baghipur, Hilal A. Ganie, and Kinkar Chandra Das. On the
distance spectrum of power of cycles. Matematički Vesnik, 76(1–2):29–42, 2024.
[2] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[3] Fouzul Atik and Pratima Panigrahi. On the distance spectrum of distance regular graphs.
Linear Algebra and its Applications, 478:256–273, 2015.
[4] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[5] Lluis Eriksson. Exact Graham–Lovász inverse, Smith normal form collapse, and mod-4/mod-
12 circulant inertia dichotomy for distance matrices of 2-paths P 2 n and cycle squares C2 n.
AIRR.SCIENCE Record ARR-2026-5Q81NFMHXH8CY991 (v1), 2026.
[6] Lluis Eriksson. Universal layer-cake factorization, cyclotomic determinant law, explicit
circulant inverse, and Smith normal form of distance matrices of all cycle powers Ck n.
AIRR.SCIENCE Record ARR-2026-6W42AS89H394BBK8 (v1), 2026.
[7] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[8] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
12
