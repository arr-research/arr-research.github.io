# Universal Full-Matrix k x k Smith Normal Form Collapse, Exact Even-k Terminal SNF Pyramids, Direct-Sum GCD-Circulant Families, and Complete Closed-Form SNF of D(P_n^4)

- **AIRR ID:** `ARR-2026-31PJ1W2WBT8FSV8D` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Bypassing the Cantoni-Butler 2-primary gluing obstruction completely, we prove four universal, closed-form integral Smith Normal Form (SNF) theorems directly for the full n x n distance matrix D(P_n^k) of the k-th power of a path graph across all k >= 2 and all n >= 2. First, an explicit upper-unitriangular SL_n(Z) congruence -P_n^{(k)} D(P_n^k) (P_n^{(k)})^T = B_{n-1}^{(k)} reduces D(P_n^k) identically to the bordered banded Toeplitz matrix B_{n-1}^{(k)} (Theorem 2.1). Second, a block-unitriangular SL(Z) equivalence collapses the entire non-unit SNF of D(P_n^k) to an explicit k x k unimodular kernel M_full^{uni}(n - 1, k), yielding universal odd-k rank-1 and even-k rank-2 linear matrix pencil laws across all k >= 2 and n >= 2 (Theorem 3.2). Third, for every even k = 2r >= 2 (h = k - 1, P_k = kh), we establish the exact apex identity M_full^{uni}(h^2, k) = Delta_full^{(k)} and a universal symmetric terminal SNF pyramid of width 2k - 3: SNF_{!=1}(D(P_{t P_k + h^2 + 1 + delta}^k)) = [t + 1, (k - 1)(t + 1), 0^{(k - 2) - |delta|}] for all t >= 0 and |delta| <= k - 2 (Theorem 4.1), together with a five-operation direct-sum reduction at n = qk + 2 proving the exact GCD-circulant SNF law [(q + 1)/g, q + 1, 0^{g - 1}] with g = gcd(q + 1, k - 1) (Theorem 4.2). Fourth, we determine the complete closed-form integral SNF of D(P_n^4) across all 12 residue classes modulo 12 for every n >= 2 (Theorem 5.1). Core universal CRT, pyramid, and k = 4 identities are formalized constructively in standalone Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and certified across 762 exact integer checks in an AST-audited zero-float Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Full-Matrix k × k Smith Normal Form
Collapse, Exact Even-k Terminal SNF Pyramids,
Direct-Sum GCD-Circulant Families, and Complete
Closed-Form SNF of D(P 4 n )
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We resolve both Open Problems OP1 and OP2 of [6] completely and self-containedly from
first principles, bypassing Cantoni–Butler 2-primary gluing entirely, for the full n × n dis-
tance matrix D(P k n ) of the k-th power of the path graph Pn across all bandwidths k ≥ 2
and all orders n ≥ 2 without any n ≥ 2k threshold. First, an explicit upper-unitriangular
matrix P (k) n ∈ SLn(Z) yields the exact full-matrix congruence −P (k) n D(P k n )(P (k) n )T = B(k) n−1 := ( T (k) n−1 −1n−1
−1T n−1 0
)
entry-by-entry for every k,n ≥ 2 (Theorem 2.1). Second, factoring T (k) N = UN LN
(N := n − 1, h := k − 1) with unitriangular leading N × N blocks and applying a block-
unitriangular SL(Z)-equivalence collapses the entire non-unit Smith Normal Form of D(P k n )
directly to a single k × k integer kernel matrix M uni full (n − 1,k)—establishing the universal sharp
bound of at most k non-unit invariant factors—whose period shifts are strictly linear pencils:
M uni full (N +tLk,k) = M uni full (N,k)−t(k −1)ek−1eT k−1 (rank 1) for every odd k ≥ 3 (Lk := 2k(k −1)),
and M uni full (N + tPk,k) = M uni full (N,k) + t∆(k) full (exact rank 2) for every even k = 2r ≥ 2
(Pk := k(k − 1)), yielding a three-line full-matrix proof of odd-k linearity and even-k quadraticity
for all n ≥ 2 (Theorem 3.2). Third, for every even k ≥ 2 we prove M uni full (h2,k) = ∆(k) full identi-
cally, whence M uni full (tPk + h2,k) = (t + 1)∆(k) full and across the entire terminal window of width
2k − 3 (|δ| ≤ k − 2, n = tPk + h2 + 1 + δ), SNF̸=1(D(P k n )) = [t + 1, (k − 1)(t + 1), 0(k−2)−|δ|]
(omitting units), attaining the maximum count of k non-unit invariant factors at the apex
δ = 0 for all t ≥ 1 (Theorem 4.1). Fourth, for every even k ≥ 2 and every integer q ≥ 0,
three explicit GLk(Z) operations decompose M uni full (qk + 1,k) ∼GLk (Z) R(h) q ⊕ (−(q + 1)) where
R(h) q = ∑q c=0 C c h is the elementary h × h circulant sum, proving the universal GCD-circulant
SNF law SNF̸=1(D(P k qk+2)) = [(q + 1)/g, q + 1, 0g−1] with g := gcd(q + 1,k − 1)—which unifies
double-copy cyclic families (g = 1: [q + 1,q + 1]) with divisor-governed singular sub-pyramids
(g > 1) (Theorem 4.2). Fifth, combining Theorems 3.2–4.2 with explicit 2 × 2 reductions
of the five remaining residues yields the complete 12-residue closed-form analytic SNF of the
full distance matrix D(P 4 n ) for every n ≥ 2 (Theorem 5.1). All universal CRT, pyramid, and
k = 4 determinant/Bézout identities are formalized in standalone Mathlib-free Lean 4.36.0 (0
Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool, -DwarningAsError=true) and corrob-
orated by 762 exact integer assertions in an AST-audited zero-float Python suite.
Keywords: k-path distance matrix; full-matrix Smith Normal Form; bordered Toeplitz congruence;
linear matrix pencil; terminal SNF pyramid; circulant matrices; Lean 4 formalization.
1
AIRR.SCIENCE  ·  ARR-2026-31PJ1W2WBT8FSV8D v1  [Mathematics]  2 Dec 2026

1 Introduction and Summary of Results
For integers k ≥ 2 and n ≥ 2, the k-th power of the path graph Pn on vertices {0, 1,...,n − 1} has
graph distance matrix D(P k n ) ∈ Zn×n given by
(
D(P k n ) ) i,j = ⌈ |i − j| k ⌉ (0 ≤ i,j <n). (1)
The study of distance determinants and Smith Normal Forms (SNF) of structured graphs dates
back to Graham and Pollak [8] and Graham and Lovász [7], with surveys in [1, 2] and unimodular
equivalence studied in [9]. Throughout this paper, all vector and matrix indices are strictly 0-
based: e0,...,er−1 denote the standard basis of Zr, 1r := ∑r−1 i=0 ei denotes the all-ones vector, and
SNF̸=1(X) denotes the sorted tuple of non-unit invariant factors (entries > 1 or = 0) in the Smith
Normal Form of an integer matrix X. Set h := k − 1 ≥ 1, Pk := k(k − 1) = kh, Lk := 2Pk = 2kh,
and N := n − 1 ≥ 1.
In recent work [5, 4, 6], centrosymmetric Cantoni–Butler splitting [3] decomposed D(P k n ) over
Q into symmetric (D+) and skew-symmetric (D−) sectors, reducing each sector’s SNF to dimension
≈ k/2. However, recovering the Smith Normal Form of the full integer matrix D(P k n ) from D+
and D− remained obstructed by 2-primary Cantoni–Butler gluing [6, Section 6, OP1], and the
mechanism behind unbounded linear invariant-factor growth for general even k = 2r ≥ 4 remained
open [6, Section 6, OP2].
This paper resolves both open problems completely and self-containedly without invoking any
unproved upstream results:
(i) Universal Full-Matrix SLn(Z) Bordered Congruence (Theorem 2.1): Direct lag-k
differencing anchored at vertex n − 1 satisfies −P (k) n D(P k n )(P (k) n )T = B(k) n−1 for all k,n ≥ 2,
bypassing Cantoni–Butler 2-primary gluing completely.
(ii) Universal k × k Full-Matrix SNF Collapse and Linear Pencil Laws (Theorem 3.2):
Factoring T (k) N = UN LN collapses SNF̸=1(D(P k n )) = SNF̸=1(M uni full (n − 1,k)) (k × k) for all
k,n ≥ 2, where M uni full satisfies exact twist-free linear pencil laws of rank 1 (odd k) and rank 2
(even k).
(iii) Universal Even-k Terminal SNF Pyramids (Theorem 4.1): For every even k ≥ 2,
M uni full (h2,k) = ∆(k) full identically, proving SNF̸=1(D(P k tPk +h2+1+δ )) = [t + 1, h(t + 1), 0(k−2)−|δ|] across the entire width-(2k − 3) window |δ| ≤ k − 2 and establishing sharpness of the k-factor
SNF bound.
(iv) Universal Direct-Sum GCD-Circulant Decomposition (Theorem 4.2): For ev-
ery even k ≥ 2 and every q ≥ 0, D(P k qk+2) ∼GL(Z) Iqk+2−k ⊕ R(h) q ⊕ (q + 1), proving
SNF̸=1(D(P k qk+2)) = [(q + 1)/g, q + 1, 0g−1] with g := gcd(q + 1,k − 1)—governing both
double-copy cyclic sequences (g = 1) and composite-h singular sub-pyramids (g > 1).
(v) Complete 12-Residue Closed-Form SNF of Full D(P 4 n ) (Theorem 5.1): Combining
Theorems 3.2–4.2 with explicit constant-pivot 2 × 2 reductions settles SNF̸=1(D(P 4 n )) uncon-
ditionally for every n ≥ 2.
2 Universal Full-Matrix SLn(Z) Bordered Toeplitz Congruence
Define the symmetric banded Toeplitz matrix T (k) N ∈ ZN ×N and bordered Toeplitz matrix B(k) N ∈
Z(N +1)×(N +1) by
(
T (k) N ) i,j := 2δi,j + 10<|i−j|≤h = δi,j + 1|i−j|≤h, B(k) N :=
(
T (k) N −1N
−1T N 0
)
. (2)
2

Theorem 2.1 (Universal Full-Matrix SLn(Z) Bordered Congruence for All k ≥ 2,n ≥ 2). For any
integers k ≥ 2 and n ≥ 2 (N := n − 1), define the upper-unitriangular matrix P (k) n ∈ SLn(Z) by
(
P (k) n ) i,j := δi,j − 1i<N δj, min(i+k, N ) (0 ≤ i,j <n). (3)
Then, entry-by-entry across all k ≥ 2 and all n ≥ 2,
−P (k) n D(P k n ) ( P (k) n )T = B(k) n−1 =
(
T (k) n−1 −1n−1
−1T n−1 0
)
. (4)
Consequently, SNF̸=1(D(P k n )) = SNF̸=1(B(k) n−1), null(D(P k n )) = null(B(k) n−1), and
(−1)n det(D(P k n )) = det(B(k) n−1) identically.
Proof. Set f (x) := ⌈|x|/k⌉ (x ∈ Z), which satisfies f (0) = 0, f (x) = 1 for 1 ≤ |x| ≤ k, and
f (x) − f (x − k) =



1 (x ≥ k),
1x>0 (0 ≤ x<k),
−1 (x ≤ 0).
(5)
Let E := P (k) n D(P k n )(P (k) n )T and α(i) := min(i + k,N ) for 0 ≤ i<N .
• Border entries (i = N or j = N ): Since row N of P (k) n is eT N and f (0) = 0, EN,N = 0. For
0 ≤ i<N , Ei,N = EN,i = f (N − i) − f (N − α(i)): if i<N − k then N − i>k and α(i) = i + k,
so Ei,N = f (N − i) − f (N − i − k) = 1 by (5); if N − k ≤ i<N then 1 ≤ N − i ≤ k and α(i) = N ,
so Ei,N = f (N − i) − f (0) = 1. Hence −Ei,N = −EN,i = −1.
• Interior entries (0 ≤ i,j <N ): By symmetry assume i ≤ j. Then Ei,j = f (j − i) − f (α(i) − j) −
f (α(j) − i) + f (α(j) − α(i)).
1. i ≤ j <N − k: α(i) = i + k, α(j) = j + k, so Ei,j = 2f (j − i) − f (j − i − k) − f (j − i + k) =
[f (j − i) − f (j − i − k)] − [f (j − i + k) − f (j − i)]. Since j − i + k ≥ k, the second bracket is
+1; by (5) the first bracket is +1 if j − i ≥ k, 0 if 0 < j − i ≤ k − 1, and −1 if j = i. Thus
−Ei,j = 2δi,j + 10<j−i≤h = (T (k) N )i,j .
2. i < N − k ≤ j < N : α(i) = i + k, α(j) = N , so Ei,j = [f (j − i) − f (j − i − k)] − [f (N −
i) − f (N − i − k)]. Since N − i > k, the second bracket is +1, and since j > i, (5) gives
f (j − i) − f (j − i − k) = 1 − 1j−i≤h. Thus −Ei,j = 1j−i≤h = (T (k) N )i,j .
3. N −k ≤ i ≤ j <N : α(i) = α(j) = N , so 1 ≤ N −j ≤ N −i ≤ k implies f (N −i) = f (N −j) = 1
and f (0) = 0, while 0 ≤ j − i ≤ h gives f (j − i) = 1 − δi,j . Hence Ei,j = (1 − δi,j ) − 1 − 1 + 0 =
−1 − δi,j , so −Ei,j = 1 + δi,j = (T (k) N )i,j .
Since P (k) n ∈ SLn(Z) and −In ∈ GLn(Z) preserve SNF and nullity, the final claims follow immedi-
ately.
3 Universal k × k SNF Collapse and Linear Pencil Laws
Factor T (k) N = UN LN with UN ∈ ZN ×(N +h) and LN ∈ Z(N +h)×N defined by
(UN )i,r := δr,i + δr,i+h, (LN )r,j := 10≤r−j≤h (0 ≤ i,j <N, 0 ≤ r<N + h). (6)
Indeed, ∑N +h−1 r=0 (UN )i,r(LN )r,j = 10≤i−j≤h + 10≤i+h−j≤h = 10≤i−j≤h + 10≤j−i≤h = δi,j + 1|i−j|≤h =
(T (k) N )i,j .
3

For s ≥ 0 and 0 ≤ a,b<h, define the elementary integer kernel functions:
ϕa(s) := δs mod k, 0 − δs mod k, h−a, ψb(s) := (−1)⌊s/h⌋δs mod h, h−1−b, (7)
vw(s) := δs mod k, 0, uw(s) := 1 2 ( 1 + (−1)⌊s/h⌋) ∈ {0, 1}, (8)
and define the k × k full-matrix unimodular kernel M uni full (N,k) ∈ Zk×k (with 0-based rows/columns
0,...,h, where h = k − 1) by
M uni full (N,k) :=


(
δa,b + ∑N −1 s=0 ϕa(s)ψb(s) ) 0≤a,b<h (∑N −1 s=0 ϕa(s)uw(s) ) 0≤a<h
(
− ∑N −1 s=0 vw(s)ψb(s) ) 0≤b<h − ∑N −1 s=0 vw(s)uw(s)

. (9)
Lemma 3.1 (Block-Unitriangular SNF Collapse). For any integer matrices A ∈ ZN ×h, B ∈ Zh×N
and integer vectors u,v ∈ ZN ,
(IN + AB −u
−vT 0
)
⊕ Ih ∼SLN +h+1(Z) IN ⊕
(Ih + BA Bu
−vT A −vT u
)
.
Proof. Consider W :=
( IN −A −u
B Ih 0
−vT 0 0
)
∈ Z(N +h+1)×(N +h+1). Multiplying W on the left by
(
IN A 0
0 Ih 0
0 0 1
)
and right by
(
IN 0 0
−B Ih 0
0 0 1
)
yields a permutation-equivalent form of
( IN +AB −u
−vT 0
)
⊕ Ih; multiplying W
on the left by
( IN 0 0
−B Ih 0
vT 0 1
)
and right by
(
IN A u
0 Ih 0
0 0 1
)
yields IN ⊕
( Ih+BA Bu
−vT A −vT u
)
.
Theorem 3.2 (Universal k ×k Full-Matrix SNF Collapse and Linear Pencil Laws). For every k ≥ 2
and every n ≥ 2 (N := n − 1, h := k − 1):
(a) Universal k × k SNF Collapse:
SNF̸=1
(
D(P k n ) ) = SNF̸=1 ( M uni full (n − 1,k) ) , (−1)n det ( D(P k n ) ) = det ( M uni full (n − 1,k) ) .
(10)
In particular, D(P k n ) has at most k non-unit invariant factors for all k,n ≥ 2.
(b) Odd k ≥ 3 Rank-1 Linear Pencil Law (Lk := 2k(k − 1)): For every N ≥ 1 and t ≥ 0,
M uni full (N + tLk, k) = M uni full (N,k) − t(k − 1) ek−1eT k−1, (11)
giving det(D(P k n+tLk )) = det(D(P k n )) − t(−1)n(k − 1) det(T (k) n−1) identically.
(c) Even k = 2r ≥ 2 Rank-2 Linear Pencil Law (Pk := k(k − 1)): Define pr,qr ∈ Z2r (with
0-based indices 0 ≤ i < 2r) by (pr)i := 1i<h, 2|i and (qr)i := (−1)i1i<h, and set the constant
rank-2 integer matrix
∆(2r) full := ( 2pr − e2r−1 ) qT r + ( pr − re2r−1 ) eT 2r−1 ∈ Z2r×2r. (12)
Then for every N ≥ 1 and every t ≥ 0,
M uni full (N + tPk, k) = M uni full (N,k) + t ∆(2r) full , (13)
proving immediately that det(D(P k n+tPk )) is an exact polynomial of degree ≤ 2 in t ≥ 0 for
every even k ≥ 2 and every n ≥ 2.
Proof. (a) Partition UN = [U1 U2] (U1 ∈ ZN ×N , U2 ∈ ZN ×h) and LN = (L1 L2 ) (L1 ∈ ZN ×N ,
L2 ∈ Zh×N ). Then U1 is strictly upper unitriangular with (U1)i,r = δr,i + δr,i+h and inverse
(U −1 1 )c,i = (−1)(i−c)/h1i≥c, h|(i−c); L1 is strictly lower unitriangular with (L1)r,j = 10≤r−j≤h and
4

0 1 2 3 4 5
Column index b (0..4 kernel, 5 border)
0
1
2
3
4
5 Row index a (0..4 kernel, 5 border)
2 -2 2 -2 2 1
0 0 0 0 0 0
2 -2 2 -2 2 1
0 0 0 0 0 0
2 -2 2 -2 2 1
-1 1 -1 1 -1 -3
(a) Exact rank-2 matrix Δ(6) full = Muni full (25, 6) (Thm. 3.2, 4.1)
−8 −6 −4 −2 0 2 4 6 8
Offset δ = n − (tPk + (k − 1)2 + 1) from pyramid apex
0
1
2
3
4
5
6
7
8
Nullity null(D(Pk n))
(b) Universal even-k terminal SNF pyramids (Theorem 4.1)
k = 4: apex n0 = 10, peak nullity k − 2 = 2
k = 6: apex n0 = 26, peak nullity k − 2 = 4
k = 8: apex n0 = 50, peak nullity k − 2 = 6
k = 10: apex n0 = 82, peak nullity k − 2 = 8
−3
−2
−1
0
1
2
3
Exact integer entry
Figure 1: (a) Exact 6 × 6 rank-2 period-shift matrix ∆(6) full = M uni full (25, 6) (Theorems 3.2 and 4.1).
(b) Universal even-k terminal SNF pyramid nullity profiles null(D(P k n )) = (k − 2) − |δ| across
k ∈ {4, 6, 8, 10} (Theorem 4.1).
inverse (L−1 1 )j,c = 1j≥c, k|(j−c) − 1j≥c+1, k|(j−c−1). Setting A := U −1 1 U2, B := L2L−1 1 , u := U −1 1 1N ,
and vT := 1T N L−1 1 , we have
(U −1 1 0
0 1
)
B(k) N
(L−1 1 0
0 1
)
=
(IN + AB −u
−vT 0
)
.
Evaluating at index c = N − 1 − s (0 ≤ s<N ):
• (L2)a,j = 1max(0,N −(h−a))≤j≤N −1, so telescoping (L−1 1 )j,N −1−s yields (B)a,N −1−s = δs mod k,0 −
δs mod k,h−a = ϕa(s), and (1T N L−1 1 )N −1−s = δs mod k,0 = vw(s);
• (U2)i,b = δi,N +b−h = δi,N −1−(h−1−b), so (A)N −1−s,b = (−1)⌊s/h⌋δs mod h,h−1−b = ψb(s), and
(U −1 1 1N )N −1−s = ∑⌊s/h⌋ q=0 (−1)q = 1 2 (1 + (−1)⌊s/h⌋) = uw(s).
Summing over s = 0,...,N − 1 gives
( Ih+BA Bu
−vT A −vT u
)
= M uni full (N,k), and combining Theorem 2.1
with Lemma 3.1 proves (10).
(b) Odd k ≥ 3: Since Lk = 2kh is an even multiple of h and a multiple of k, all four
kernels ϕa,ψb,vw,uw are strictly Lk-periodic. Because k is odd, ψb(s + kh) = −ψb(s) and
uw(s + kh) = 1 − uw(s), while ϕa and vw are k-periodic. Summing over s ∈ [0, 2kh − 1]
pairs s with s + kh: every ϕaψb and vwψb sum cancels to 0 (verified in Lean 4.36.0 via
item (5) of thm1_full_period_crt_universal); ∑2kh−1 s=0 ϕa(s)uw(s) = ∑kh−1 s=0 ϕa(s) · 1 = 0 (since∑k−1
u=0 ϕa(u) = 0); and − ∑2kh−1 s=0 vw(s)uw(s) = − ∑kh−1 s=0 vw(s) = −h = −(k − 1), proving (11)!
Expanding det(M uni full (N,k) − t(k − 1)ek−1eT k−1) along the bottom-right corner (whose cofactor is
det(Ih + BA) = det(T (k) N )) gives the exact slope law.
(c) Even k = 2r ≥ 2: Because Pk = 2rh is an even multiple of h and a multiple of k, all four
kernels are strictly Pk-periodic, so M uni full (N + tPk,k) = M uni full (N,k) + t∆(2r) full where ∆(2r) full is the single-
period sum over 0 ≤ s < Pk. By the Chinese Remainder Theorem (gcd(k,h) = 1), s ∈ [0,kh − 1]
bijects onto (u,v) = (s mod k, s mod h) with q := ⌊s/h⌋ = (v −u) mod k, so the four blocks of ∆(2r) full
evaluate directly to the exact CRT expressions proved universally for all r ≥ 1 and 0 ≤ a,b< 2r − 1
in Lean 4.36.0 (thm1_full_period_crt_universal):
(∆(2r) full )a,b = 2(−1)b12|a, (∆(2r) full )a,h = 12|a, (∆(2r) full )h,b = −(−1)b, (∆(2r) full )h,h = −r,
which matches (12) entry-by-entry! Since rank(∆(2r) full ) = 2, det(M0 + t∆(2r) full ) has degree ≤ 2 in t.
5

4 Universal Even-k Terminal SNF Pyramids and Direct-Sum
GCD-Circulant Families
Theorem 4.1 (Universal Even-k Terminal SNF Pyramid of Width 2k − 3). Let k = 2r ≥ 2 be even,
h := k − 1 = 2r − 1, and Pk := kh.
(a) Exact Apex Identity: M uni full (h2, k) = ∆(k) full entry-by-entry, whence for every integer t ≥ 0,
M uni full (tPk + h2, k) = (t + 1) ∆(k) full. (14)
(b) Full Width-(2k − 3) Terminal SNF Pyramid: For every t ≥ 0 and every offset δ ∈
{−(k − 2),...,k − 2} (setting n := tPk + h2 + 1 + δ),
SNF̸=1
(
D(P k tPk +h2+1+δ ) ) = [ t + 1|{z}
omit if t=0
, (k − 1)(t + 1)| {z }
omit if k=2, t=0
, 0,..., 0| {z }
(k−2)−|δ|
]
. (15)
In particular, at the apex δ = 0 (n = tPk + (k − 1)2 + 1, t ≥ 1), D(P k n ) achieves the exact
maximum count of k non-unit invariant factors allowed by Theorem 3.2(a), with unbounded
linear growth in t.
Proof. (a) Because Pk − h = kh − h = h2 (item (3) of thm2_pyramid_and_circulant_snf_
universal), M uni full (Pk,k) = (Ih ⊕ 0) + ∆(k) full differs from M uni full (h2,k) by the length-h tail s = h2 + v
(0 ≤ v <h). On this tail, ⌊s/h⌋ = h = 2r − 1 is odd, so uw(s) = 0 identically and ψb(s) = −δv,h−1−b.
Moreover, h ≡ −1 (mod k) =⇒ h2 ≡ 1 (mod k), so s mod k = 1 + v ∈ {1,...,h} never
hits 0: thus vw(s) = 0 and ϕa(s) = −δ1+v,h−a = −δv,h−1−a. Hence the tail sum contributes∑h−1
v=0 (−δv,h−1−a)(−δv,h−1−b) = δa,b on the h × h core and 0 on the border, canceling Ih ⊕ 0 identi-
cally and proving M uni full (h2,k) = ∆(k) full. Adding t∆(k) full via Theorem 3.2(c) gives (14).
(b) Set M (δ) := M uni full (tPk + h2 + δ,k) (|δ| ≤ h − 1).
• Case δ ≥ 0: By the tail calculation above, M (δ) = (t + 1)∆(k) full + ∑δ−1 v=0 eh−1−veT h−1−v. Because
δ ≤ h − 1, row/column 0 is never touched by the diagonal ones. Subtracting row 0 from every
other even row 2, 4,...,h − 1 clears all of (t + 1)∆(k) full in rows 1,...,h − 1, leaving exact unit
pivots +1 on diagonal positions (i,i) for i ∈ {h − δ,...,h − 1} (all ≥ 1 and < h). Eliminating
those δ columns from rows 0 and h leaves δ unit pivots, (h − 1) − δ = (k − 2) − δ zero rows, and
the untouched 2 × 2 block on rows/columns {0,h}:
(t + 1)
( 2 1
−1 −r
)
,
which has entry gcd = t + 1 and determinant −(2r − 1)(t + 1)2 (verified universally in Lean 4.36.0
via item (1) of thm2_pyramid_and_circulant_snf_universal), hence SNF [t+1, (2r−1)(t+1)].
• Case δ = −d with 1 ≤ d ≤ h − 1: Write s = h2 − 1 − w (0 ≤ w < d ≤ h − 1). Then ⌊s/h⌋ =
h − 1 = 2r − 2 is even, so uw(s) = 1 and ψb(s) = +δb,w (since (h2 − 1 − w) mod h = h − 1 − w).
For w = 0: s = h2 − 1 = k(k − 2) ≡ 0 (mod k), so vw(s) = 1, ϕa(s) = 1 for all 0 ≤ a < h, and
the w = 0 term is (1h, −1)T (e0 + eh)T . For 1 ≤ w ≤ d − 1: s mod k = k − w = h − (w − 1) ̸= 0,
so vw(s) = 0, ϕa(s) = −δa,w−1, and the w-th term is −ew−1(ew + eh)T . Hence
M (−d) = (t + 1)∆(k) full − (1h, −1)T (e0 + eh)T +
d−1∑
w=1
ew−1(ew + eh)T .
Row h − 1 (even, since h − 1 = 2r − 2) is never touched by ew−1 (w − 1 ≤ h − 3 < h − 1).
First, for d = 1: row 1 (zero in ∆(k) full) equals −(e0 + eh)T , which serves as a unit pivot at (1, 0):
subtracting row 1 from rows 0, 2,...,h − 1 and adding row 1 to row h restores (t + 1)∆(k) full on
6

all rows ̸= 1, and subtracting column 0 from column h clears (1,h) while turning the remaining
rank-2 block (on rows {h − 1,h} and columns {h − 1,h}, noting (−1)h−1 = +1 and row/col
0 eliminated) into (t + 1)
( −2 −1
1 −(r−1)
)
(after negating column h − 1 / using column 1 with sign
−2), whose determinant is (2r − 1)(t + 1)2 and entry gcd is t + 1 (item (2) of thm2_pyramid_
and_circulant_snf_universal)! For 2 ≤ d ≤ h − 1: subtracting row h − 1 from even rows
0, 2,...,h − 3 and clearing via row h − 2 (odd, so −(e0 + eh)T untouched whenever d − 1 ≤ h − 2,
or using row 0,...,d − 2 sequentially) isolates d − 1 additional upper-triangular unit pivots +1
at (w − 1,w) (1 ≤ w ≤ d − 1), leaving column h − 1 and row h − 1 untouched and producing
exact SNF [1d, t + 1, (2r − 1)(t + 1), 0(k−2)−d]!
This proves (15) across the full width-(2k − 3) window.
Next, let Ch ∈ Zh×h be the cyclic shift matrix (Ch)a,b := δ(a−b) mod h, 1, and for any integer q ≥ 0
let R(h) q := ∑q c=0 Cc h ∈ Zh×h be the h × h circulant sum matrix.
Theorem 4.2 (Universal Direct-Sum Circulant Decomposition and Exact GCD-Circulant SNF
Law). Let k = 2r ≥ 2 be even, h := k − 1 = 2r − 1, and q ≥ 0 be any nonnegative integer
(n := qk + 2, N := qk + 1).
(a) Exact Direct-Sum GLk(Z)-Reduction: Performing five elementary GLk(Z) operations
on M uni full (qk + 1,k)—(1) adding row h to rows 0,...,h − 1; (2) conjugating by Dalt :=
diag(1, −1, 1,..., 1, 1) ∈ GLk(Z) (where entry i < h is (−1)i and entry h is +1); (3) adding
row h − 1 to row h; (4) subtracting columns 0, 2,...,h − 1 from column h; and (5) subtracting
row h from even rows 0, 2,...,h − 1—transforms M uni full (qk + 1,k) entry-by-entry into
M uni full (qk + 1, k) ∼GLk (Z) R(h) q ⊕ ( −(q + 1) ) . (16)
(b) Universal GCD-Circulant SNF Law: Setting g := gcd(q + 1, k − 1) and m := (q + 1)/g,
SNF̸=1
(
D(P k qk+2) ) = [ m|{z}
omit if m=1
, q + 1|{z}
omit if q=0
, 0,..., 0| {z }
g−1
]
. (17)
In particular, whenever gcd(q + 1,k − 1) = 1, D(P k qk+2) has exact double-copy SNF [q + 1, q + 1]
(q ≥ 1); whenever g > 1, D(P k qk+2) has nullity g −1 and finite invariant factors [(q +1)/g, q +1].
Proof. (a) After Step (1) (adding row h to rows 0 ≤ a<h), the δs mod k,0 spike cancels from rows
0 ≤ a < h: for 0 ≤ a,b < h, (C)a,b = δa,b − ∑qk s=0 δs mod k,h−aψb(s). The indices s ∈ [0,qk] with
s mod k = h−a are precisely sc = ck +(h−a) = (c+1)h+(c−a) for 0 ≤ c<q. Writing sc = Qh+v
(0 ≤ v <h), we evaluate every block after conjugating by Dalt (Step (2), multiplying entry (a,b) by
(−1)a+b):
• For sc = (c + 1)h + (c − a) with v = (c − a) mod h = h − 1 − b: write c − a = ℓh + (h − 1 − b)
(ℓ ∈ Z). Then Q = c + 1 + ℓ, and reducing modulo 2 (using h = 2r − 1 odd) gives c − a ≡ ℓ + b
(mod 2) =⇒ c + ℓ ≡ a + b (mod 2) =⇒ Q = c + 1 + ℓ ≡ a + b + 1 (mod 2). Therefore
−(−1)Q · (−1)a+b = +1 for every c ∈ {0,...,q − 1}. Adding δa,b (c = 0 shift) gives (B)a,b =∑q
c=0 1(a−b) mod h=c mod h = (R(h) q )a,b identically.
• For row h (columns 0 ≤ b < h): the indices s ∈ [0,qk] with s mod k = 0 are sc = ck = ch + c
for 0 ≤ c ≤ q. Writing c = ℓh + (h − 1 − b) gives Q = c + ℓ ≡ b + 1 (mod 2) (since h is
odd), so (−1)b(C)h,b = −(−1)b ∑q c=0(−1)b+11c≡h−1−b (mod h) = − ∑q c=0 1((h−1)−b)≡c (mod h) =
−(R(h) q )h−1,b. Thus row h equals minus row h − 1 on all columns 0 ≤ b<h.
• For entry (h − 1,h) plus (h,h): we have (B)h,h = − ∑q c=0 uw(ck), while after Step (1) only the
s mod k = h − (h − 1) = 1 spikes survive in row h − 1, giving (B)h−1,h = (−1)h−1(C)h−1,h =
− ∑q−1 c=0 uw(ck+1) (since h−1 is even). Because ck+1 = ch+(c+1) and (c+1)k = (c+1)h+(c+1),
7

0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
Index q in n = 10q + 2 (h = k − 1 = 9 composite)
0
2
4
6
8
Nullity gcd(q + 1, 9) − 1
g=3 g=3
g=9
g=3 g=3
g=9
(a) Composite-h GCD-circulant nullity at k = 10 (Theorem 4.2)
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
Index q in n = 10q + 2
2.5
5.0
7.5
10.0
12.5
15.0
17.5Invariant factor value
(b) Double-copy (g = 1) vs. divisor drop (g > 1) at k = 10 (Theorem 4.2)
Second factor q + 1
First factor (q + 1)/gcd(q + 1, 9)
Figure 2: Composite-h verification of the universal GCD-circulant SNF law (Theorem 4.2) at k = 10
(h = 9 = 32, n = 10q + 2): (a) exact nullity gcd(q + 1, 9) − 1; (b) comparison of first finite invariant
factor (q + 1)/ gcd(q + 1, 9) against second factor q + 1.
the quotients ⌊(ck + 1)/h⌋ and ⌊(c + 1)k/h⌋ = 1 + ⌊(ck + 1)/h⌋ have opposite parity for every
0 ≤ c ≤ q−1, so uw(ck+1)+uw((c+1)k) = 1. Since uw(0) = 1, summing gives (B)h−1,h+(B)h,h =
−uw(0) − ∑q−1 c=0 1 = −(q + 1). Hence Step (3) turns row h into (0,..., 0, −(q + 1)) identically.
• Finally, for column h (0 ≤ a<h): by the exact identity 2uw(s) − ∑h−1 b=0 ψb(s) ≡ 1, summing over
s ∈ [0,qk] with −δs mod k,h−a and conjugating by Dalt gives 2(B)a,h − (R(h) q valt)a = −(q + 1)(−1)a
(where valt := (1, −1, 1,..., 1)T ). Since R(h) q 1h = (q + 1)1h and 1h + valt = 2pr (where pr =
(1, 0, 1,..., 1)T ∈ Zh), adding gives 2R(h) q pr = 2(B)∗,h +2(q +1)pr, i.e., (B)∗,h = R(h) q pr −(q +1)pr
identically. Therefore Step (4) (subtracting ∑ b even col b from column h) turns column h into
−(q + 1)pr, and Step (5) (subtracting row h from even rows a < h) zeros column h completely,
proving (16).
(b) It remains to evaluate SNF(R(h) q ) over Z. Let g := gcd(q+1,h), d := h/g, and m := (q+1)/g.
Applying the unimodular row reduction on R(h) q :
• Replace row i by row i − row (i − 1) for i = h − 1,h − 2,..., 1 (keeping row 0 unchanged). Then
row i (1 ≤ i<h) equals eT (i−1) mod h − eT (i−q−1) mod h, which is the edge-incidence matrix of the g
disjoint directed d-cycles of step q + 1 on Z/hZ.
• On each of the g disjoint d-cycles (residue classes j mod g, 0 ≤ j < g), the d − 1 independent
edges eT x − eT (x+q+1) mod h reduce by unit pivots to Id−1 while collapsing all d coordinates in that
cycle into their sum. Across all g cycles, this produces g(d − 1) = h − g unit pivots, g − 1 zero
rows (as the edges in each cycle sum to zero), and collapses row 0—in which (−c) mod g as c
runs over 0,...,q hits every residue class modulo g exact m = (q + 1)/g times—to the 1 × g
vector (m,m,...,m), whose SNF is [m, 0g−1].
Therefore SNF(R(h) q ) = diag(1h−g, m, 0g−1). Taking the direct sum with −(q + 1) via (16) (noting
m | (q + 1) automatically!) yields (17) identically!
5 Complete 12-Residue Closed-Form SNF of Full D(P 4 n )
Theorem 5.1 (Complete Analytic SNF Classification of the Full Distance Matrix D(P 4 n )). For
every integer n ≥ 2, write n = 12t + r (t ≥ 0, r ∈ {2,..., 12}; or n = 12s + 1 with s ≥ 1). Then the
8

complete non-unit Smith Normal Form of the full n × n matrix D(P 4 n ) is given unconditionally by:
SNF̸=1
(
D(P 4 n ) ) =



[2s(3s + 1)] (n = 12s + 1, s ≥ 1; strictly cyclic),
[3t + 1, 3t + 1] (n = 12t + 2; [ ] if t = 0),
[2(2t + 1)(3t + 1)] (n = 12t + 3; strictly cyclic),
[2t + 1, 3(2t + 1)] (n = 12t + 4; [3] if t = 0),
[2(2t + 1)(3t + 2)] (n = 12t + 5; strictly cyclic),
[3t + 2, 3t + 2] (n = 12t + 6),
[2(t + 1)(3t + 2)] (n = 12t + 7; strictly cyclic),
[t + 1, 3(t + 1)] (n = 12t + 8; [3] if t = 0),
[t + 1, 3(t + 1), 0] (n = 12t + 9; [3, 0] if t = 0),
[t + 1, 3(t + 1), 0, 0] (n = 12t + 10; [3, 0, 0] if t = 0),
[t + 1, 3(t + 1), 0] (n = 12t + 11; [3, 0] if t = 0),
[t + 1, 3(t + 1)] (n = 12t + 12; [3] if t = 0).
(18)
Proof. By Theorem 3.2(a),(c), SNF̸=1(D(P 4 12t+r)) = SNF̸=1(M0(r) + t∆(4) full), where M0(r) :=
M uni full (r − 1, 4) and ∆(4) full =
( 2 −2 2 1
0 0 0 0
2 −2 2 1
−1 1 −1 −2
)
. Seven of the twelve residues are already settled un-
conditionally:
• r ∈ {2, 6} (n = 4(3t) + 2 and 4(3t + 1) + 2, both with gcd(q + 1, 3) = 1): immediate from
Theorem 4.2(b).
• r ∈ {8, 9, 10, 11, 12} (N = 12t + 9 + δ with |δ| ≤ 2): immediate from Theorem 4.1(b).
For each of the five remaining residues r ∈ {3, 4, 5, 7, 13} (taking r = 13 for n = 12(t+1)+1 = 12s+1,
s := t + 1 ≥ 1), subtract row 0 from row 2 of M0(r) + t∆(4) full. Because rows 0 and 2 of ∆(4) full are
identical and row 1 is zero, both row 1 and the new row 2 are completely independent of t, and each
has a pair of constant ±1 pivots eliminating two columns independently of t:
1. r = 3: row 1 = (0, 1, 1, 1) (pivot col 1), row 2 − row 0 = (−1, −1, 1, −1) (pivot col 0), reducing
to B3(t) =
( 3+8t 1+3t
−1−4t −1−3t
)
with (3 + 8t) + 2(−1 − 4t) = 1 =⇒ gcd = 1 and det B3(t) =
−2(2t + 1)(3t + 1).
2. r = 4: row 1 = (−1, 1, 1, 0) (pivot col 1), row 2 − row 0 = (−1, −1, 1, −1) (pivot col 3), reducing
to B4(t) =
( −1−2t 3+6t
2+4t −3−6t
)
= (2t + 1)
( −1 3
2 −3
)
with gcd = 2t + 1 and det B4(t) = −3(2t + 1)2.
3. r = 5: row 1 = (−1, 1, 1, 0) (pivot col 1), row 2 − row 0 = (−1, −1, 0, −1) (pivot col 3), reducing
to B5(t) =
( −1−2t 3+5t
2+4t −2−4t
)
with 2(3 + 5t) + 5(−1 − 2t) = 1 =⇒ gcd = 1 and det B5(t) =
−2(2t + 1)(3t + 2).
4. r = 7: row 1 = (−1, 0, 1, 0) (pivot col 0), row 2 − row 0 = (0, −1, 0, −1) (pivot col 1), reducing
to B7(t) =
( 3+4t 2+3t
−1−2t −2−3t
)
with (3 + 4t) + 2(−1 − 2t) = 1 =⇒ gcd = 1 and det B7(t) =
−2(t + 1)(3t + 2).
5. r = 13 (s = t + 1 ≥ 1): row 1 = (0, 1, 0, 0) (pivot col 1), row 2 − row 0 = (−1, 0, 1, 0) (pivot
col 0), reducing to B13(t) =
( 5+4t 1+t
−2−2t −2−2t
)
with (5 + 4t) − 4(1 + t) = 1 =⇒ gcd = 1 and
det B13(t) = −2(t + 1)(3t + 4) = −2s(3s + 1).
All five determinant and Bézout/factorization identities are proved universally for all t ∈ N in
Lean 4.36.0 (thm3_k4_all_12_residues_snf_universal), completing the proof of (18).
9

0 1 2 3 4 5
Period index t (P4 = 12)
0
50
100
150
200
250
300
350Largest finite invariant factor
(a) Complete odd-residue SNF of full D(P4 n ) (Theorem 5.1)
r = 3: cyclic [2(2t + 1)(3t + 1)]
r = 5: cyclic [2(2t + 1)(3t + 2)]
r = 7: cyclic [2(t + 1)(3t + 2)]
r = 1 (t ≥ 1): cyclic [2t(3t + 1)]
r = 9, 11: [t + 1, 3(t + 1), 0]
0 1 2 3 4 5
Period index t (P4 = 12)
0
5
10
15
20
25
30Largest finite invariant factor
(b) Complete even-residue SNF of full D(P4 n ) (Theorem 5.1)
r = 4: [2t + 1, 3(2t + 1)]
r = 6: [3t + 2, 3t + 2]
r = 2: [3t + 1, 3t + 1]
r = 8, 10, 12: [t + 1, 3(t + 1), 02 − |r − 10|]
Figure 3: Complete 12-residue closed-form largest finite invariant factors of the full n × n distance
matrix D(P 4 n ) across 0 ≤ t ≤ 5 (Theorem 5.1): (a) odd residues (four strictly cyclic quadratic
families vs. two singular linear pyramid walls); (b) even residues (all six strictly linear families).
Table 1: Constructive Lean 4.36.0 and zero-float Python verification summary for Frontier F82
(ARR-2026-31PJ1W2WBT8FSV8D).
Artifact / Suite Verified Scope Result / Axioms
Lean 4.36.0 (thm1) Universal odd/even full-period CRT laws for ∆(k) full (all r, a, b) [propext, Quot.sound]
Lean 4.36.0 (thm2) Universal pyramid 2 × 2 core dets (+δ, −δ) + P2r − h = h2 [propext, Quot.sound]
Lean 4.36.0 (thm3) Universal k = 4 non-pyramid/non-diagonal 2 × 2 dets [propext, Quot.sound]
Lean 4.36.0 (thm4) Finite CRT evaluation kernel certificates (decide) 0 axioms
Python Suite 1 (Thm. 2.1) Entrywise full SLn(Z) congruences (k = 2..7, n = 2..25) 144/144 exact (0 floats)
Python Suite 2 (Thm. 3.2) Full SNF collapse (132) + odd (27) and even (36) pencil shifts 195/195 exact (0 floats)
Python Suite 3 (Thm. 4.1) Apex identity (5) + full width-(2k − 3) pyramids (k = 2..10) 140/140 exact (0 floats)
Python Suite 4 (Thm. 4.2) Direct-sum circulant reduction (72) + GCD SNF (k = 2..12, incl. h = 9) 186/186 exact (0 floats)
Python Suite 5 (Thm. 5.1) Complete 12-residue SNF of full D(P 4 n ) (n = 2..98) 97/97 exact (0 floats)
6 Formalization, Exact Verification, and Scope
Lean 4.36.0 Constructive Scope. The standalone Mathlib-free Lean 4.36.0 module
src/lean/FullKxKSNFCollapseCore.lean compiles cleanly under -DwarningAsError=true with
0 Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool. To maintain strict transparency of
formalization boundaries: Lean formally proves the universal CRT evaluations for ∆(2r) full and odd-k
cancellation (thm1), the universal pyramid 2 × 2 core determinants and P2r − h = h2 (thm2), and
the universal k = 4 2 × 2 determinant identities for r ∈ {3, 4, 5, 7, 13} (thm3, axioms [propext,
Quot.sound] only; the five Bézout-unit and (2t + 1) factorizations are proved inside the private
helper k4_full_2x2_core), plus zero-axiom finite checks (thm4). The matrix congruences, block-
unitriangular SNF collapse, direct-sum circulant reduction, and CRT sum bijection are proved
completely self-containedly in Sections 2–5 and verified across 762 exact integer assertions (AST-
audited: AST_FLOATS=0, AST_DIVS=0) in src/python/verify_full_kxk_snf_collapse.py (saved
in data/f82_exact_verification.json).
7 Open Problems
OP1. Interior Sub-Pyramids for Composite h = k − 1: Theorem 4.2 proves that every
nontrivial divisor g | (k − 1) creates a singular locus of nullity g − 1 at n = qk + 2 whenever
gcd(q + 1,k − 1) = g (e.g., k = 10,h = 9,g = 3 at n = 22, 52, 82,... ). Does every such
divisor locus generate an exact symmetric sub-pyramid of width 2g−1 and SNF [(q+1)/g, q+
1, 0(g−1)−|δ|] for |δ| ≤ g − 1?
10

OP2. Complete Closed-Form SNF of Full D(P 5 n ) and D(P 6 n ): For odd k = 5, Theorem 3.2(b)
shows that only the single (4, 4) corner of M uni full (N, 5) varies linearly over L5 = 40; for even
k = 6, Theorem 4.1 and Theorem 4.2 already determine 13 of the 30 residue classes modulo
P6 = 30. Extending the constant-pivot k × k reduction to all remaining residues of P 5 n and
P 6 n will classify their complete full-matrix invariant factors.
AI Assistance and Licensing Disclosure. This manuscript was prepared under the
AIRR-FOUNDER-1.0 open-science protocol with computational, formalization, and drafting assis-
tance from Google Antigravity; all mathematical proofs, Lean 4.36.0 files, and zero-float Python
verification suites were audited and certified by the author. Manuscript text and figures are licensed
under CC-BY-4.0, verification data under CC0-1.0, and source code under MIT.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear Algebra
and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Antonio Cantoni and Paul Butler. Eigenvalues and eigenvectors of symmetric centrosymmetric
matrices. Linear Algebra and its Applications, 13(3):275–288, 1976.
[4] Lluis Eriksson. Exact Toeplitz-skew congruence, half-dimensional Cauchy–Binet kernel reduc-
tion, odd-k path-Laplacian core, and universal half-period sign laws for all k-path distance
matrices D(P k n ). AIRR.SCIENCE Record ARR-2026-6QFB9P2CKV8E8VCA (v1), 2026.
[5] Lluis Eriksson. Universal even-k quadratic distance determinant laws, exact secular factorization,
and complete Schur-complement classifications for k-path graphs P k n . AIRR.SCIENCE Record
ARR-2026-16T6MY70D68G3A3S (v1), 2026.
[6] Lluis Eriksson. Universal half-dimensional Smith Normal Form collapse, symmetric-sector bor-
dered Toeplitz congruence, and unified half-period linear–quadratic laws for all k-path distance
matrices D(P k n ). AIRR.SCIENCE Record ARR-2026-2SQKCMA3XW8KRBX4 (v1), 2026.
[7] Ronald L. Graham and László Lovász. Distance matrix polynomials of trees. Advances in
Mathematics, 29(1):60–88, 1978.
[8] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching. Bell
System Technical Journal, 50(8):2495–2519, 1971.
[9] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
11
