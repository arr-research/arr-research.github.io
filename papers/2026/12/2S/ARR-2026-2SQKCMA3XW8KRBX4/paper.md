# Universal Half-Dimensional Smith Normal Form Collapse, Symmetric-Sector Bordered Toeplitz Congruence, and Unified Half-Period Linear-Quadratic Laws for All k-Path Distance Matrices D(P_n^k)

- **AIRR ID:** `ARR-2026-2SQKCMA3XW8KRBX4` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Resolving both Open Problems OP1 and OP2 of ARR-2026-6QFB9P2CKV8E8VCA across all bandwidths k >= 2 and all orders n >= 2 without any n >= 2k threshold, we establish three interlocking structural theorems for the distance matrix D(P_n^k) of the k-th power of the path graph. First, explicit unitriangular SL(Z) equivalences/congruences identify the Cantoni-Butler symmetric sector D_+(n, k) directly with the symmetric restriction (B_{n-1}^{(k)})_+ of the bordered banded Toeplitz matrix B_N^{(k)} in both parities, yielding the parity-free determinant laws det_sym(D(P_n^k)) = (-1)^{ceil(n/2)} det((B_{n-1}^{(k)})_+) and (-1)^n det(D(P_n^k)) = det(B_{n-1}^{(k)}) (Theorem 2.1). Second, a block-unitriangular SL(Z) equivalence (Lemma 3.1) collapses the entire non-unit Smith Normal Form of both sectors to half-dimensional kernels: SNF_{!=1}(D_-(n, k)) = SNF_{!=1}(M_skew(n - 1, k)) of size d_- x d_- and SNF_{!=1}(D_+(n, k)) = SNF_{!=1}(M_sym^{uni}(n - 1, k)) of size (d_+ + 1) x (d_+ + 1) (Theorem 3.2), yielding universal invariant-factor bounds, universal half-period SNF invariance of D_-, and a complete closed-form SNF classification of D_-(n, 4) for every n >= 2 exposing the infinite non-cyclic singular family SNF_{!=1}(D_-(12t + 10, 4)) = [t + 1, 0] (Corollary 3.3). Third, eliminating the non-antiperiodic border kernel produces the pure-CRT matrix M_tilde_sym(N, k) and row-ordered matrix C_ord(N, k), proving universal odd-k affine-linearity with exact slope and even-k rank-1 (even n) / rank-2 (odd n) linear matrix pencils that yield a unified half-dimensional proof of full-matrix even-k quadraticity for all n >= 2 (Theorem 4.1, Corollary 4.2). All universal CRT, sign-parity, and k = 4 2 x 2 identities are verified in constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and cross-checked across 916 exact integer assertions in an AST-audited zero-float Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Half-Dimensional Smith Normal Form
Collapse, Symmetric-Sector Bordered Toeplitz
Congruence, and Unified Half-Period Linear–Quadratic
Laws for All k-Path Distance Matrices D(P k n )
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We completely resolve both Open Problems OP1 and OP2 of [4] for the distance matrix
D(P k n ) of the k-th power of the path graph Pn across all bandwidths k ≥ 2 and all or-
ders n ≥ 2 without any n ≥ 2k threshold. First, we establish an exact universal SL(Z)-
congruence linking the Cantoni–Butler symmetric sector D+(n,k) directly to the symmetric
restriction (B(k) n−1)+ of the n × n bordered Toeplitz matrix B(k) n−1 := ( T (k) n−1 −1n−1 −1T n−1 0 ) in both
parities: −PoddD+(2m + 1,k)Qodd = (B(k) 2m)+ for odd n = 2m + 1, and S2S1Beven(2m −
1,k)ST 1 ST 2 = (−Lout k D+(2m,k)(Lout k )T ) ⊕ (1) for even n = 2m, yielding the parity-free iden-
tities detsym(D(P k n )) = (−1)⌈n/2⌉ det((B(k) n−1)+) and (−1)n det(D(P k n )) = det(B(k) n−1) (Theo-
rem 2.1). Second, via an exact block-unitriangular SL(Z)-equivalence, we prove that the non-
unit Smith Normal Form of both sectors collapses from dimension ⌊n/2⌋ or ⌈n/2⌉ to explicit
half-dimensional kernel matrices: SNF̸=1(D−(n,k)) = SNF̸=1(Mskew(n − 1,k)) of size d− × d−
(d− = ⌊(k − 1 + p)/2⌋, p := (n − 1) mod 2) and SNF̸=1(D+(n,k)) = SNF̸=1(M uni sym(n − 1,k)) of
size (d+ +1)×(d+ +1) (d+ = ⌊(k −p)/2⌋) (Theorem 3.2). This immediately yields universal rank
bounds, universal half-period SNF periodicity of D−(n,k), and a complete computer-free closed-
form SNF classification of D−(n, 4) for every n ≥ 2—exposing an infinite non-cyclic singular fam-
ily SNF̸=1(D−(12t+10, 4)) = [t+1, 0] with unbounded invariant-factor growth inside a 2×2 kernel
(Corollary 3.3). Third, eliminating the non-periodic part of the border kernel reduces M uni sym(N,k)
to the pure-CRT matrix ~Msym(N,k) satisfying detsym(D(P k n )) = (−1)⌈n/2⌉ det( ~Msym(n − 1,k))
for all k,n ≥ 2, and proves universal half-period matrix laws for every odd k ≥ 3 (rank-1
corner update yielding exact degree ≤ 1 aﬀine-linearity and the explicit full-matrix slope law
det(D(P k n+tLk )) = det(D(P k n )) − t(−1)n(k − 1) det(T (k) n−1)) and every even k = 2r ≥ 2 (exact
rank-1 update for even n, exact rank-2 update for odd n, yielding a unified half-dimensional
proof of full-matrix even-k quadraticity for all n ≥ 2; Theorem 4.1, Corollary 4.2). All univer-
sal CRT, sign-parity, and k = 4 Bezout/determinant identities are constructively formalized in
standalone Mathlib-free Lean 4.36.0 (0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
-DwarningAsError=true) and cross-checked across 916 exact integer assertions in an AST-
audited zero-float Python suite.
Keywords: k-path distance matrix; centrosymmetric splitting; Smith Normal Form; bordered
Toeplitz congruence; Cauchy–Binet kernel; Chinese Remainder Theorem; Lean 4 formalization.
1 Introduction and Summary of Results
For integers k ≥ 2 and n ≥ 2, the k-th power of the path graph Pn on vertex set {0, 1,...,n − 1}
has graph distance matrix D(P k n ) ∈ Zn×n with exact entries
(
D(P k n ) ) i,j = ⌈ |i − j| k ⌉ (0 ≤ i,j <n). (1)
1
AIRR.SCIENCE  ·  ARR-2026-2SQKCMA3XW8KRBX4 v1  [Mathematics]  2 Dec 2026

Distance determinants and Smith Normal Forms (SNF) of structured graphs have a rich algebraic
theory originating in the Graham–Pollak tree theorem [8] and Graham–Lovász polynomials [7],
surveyed in [1, 2], with unimodular equivalence studied in [9]. Because D(P k n ) is symmetric and
centrosymmetric (JnD(P k n )Jn = D(P k n ), where throughout this paper Jr ∈ Zr×r denotes strictly the
reversal matrix (Jr)i,j := δi+j,r−1, never the all-ones matrix), the Cantoni–Butler decomposition [3]
splits D(P k n ) over Q into its symmetric sector D+(n,k) ∈ Z⌈n/2⌉×⌈n/2⌉ and skew-symmetric sector
D−(n,k) ∈ Z⌊n/2⌋×⌊n/2⌋, defined explicitly with m := ⌊n/2⌋ by
(
D−(n,k)
)
i,j :=
⌈ |i − j|
k
⌉
−
⌈n − 1 − i − j
k
⌉
(0 ≤ i,j <m), (2)
and for the symmetric sector by
(
D+(2m,k)
)
i,j :=
⌈ |i − j|
k
⌉
+
⌈ 2m − 1 − i − j
k
⌉
(0 ≤ i,j <m), (3)
while for odd n = 2m + 1, D+(2m + 1,k) ∈ Z(m+1)×(m+1) is the representation of D(P k 2m+1) in the
integer basis {e0 + e2m,...,em−1 + em+1,em} of Sym(R2m+1):
(
D+(2m + 1,k)
)
i,j :=



⌈|i − j|/k⌉ + ⌈(2m − i − j)/k⌉ (0 ≤ i,j <m),
⌈(m − i)/k⌉ (0 ≤ i<m, j = m),
2⌈(m − j)/k⌉ (i = m, 0 ≤ j <m),
0 (i = j = m).
(4)
Write detsym(D(P k n )) := det(D+(n,k)) and detskew(D(P k n )) := det(D−(n,k)), so det(D(P k n )) =
detsym(D(P k n )) detskew(D(P k n )) identically. Throughout, we set h := k − 1, Pk := k(k − 1), Lk :=
2k(k − 1), N := n − 1 ≥ 1, and p := N mod 2 ∈ {0, 1}.
In [6, 5, 4], the skew sector D−(n,k) was linked via lag-k differencing to the symmetric banded
Toeplitz matrix T (k) N ∈ ZN ×N with entries
(
T (k) N ) i,j := 2δi,j + 10<|i−j|≤h = δi,j + 1|i−j|≤h (0 ≤ i,j <N ), (5)
and reduced via a centrosymmetric factorization T (k) N = UN LN to a d− × d− kernel matrix
Mskew(N,k) (d− := ⌊(h + p)/2⌋), resolving half-period sign laws for D−(n,k). That work left
open two major structural problems [4, Section 7]:
• OP1 (Symmetric-Sector Kernel Reduction): Does the symmetric sector D+(n,k) admit
an analogous half-dimensional Toeplitz-kernel reduction explaining its half-period linear and
quadratic laws for all k ≥ 2 and n ≥ 2?
• OP2 (Half-Dimensional SNF Collapse): Does the SLm(Z) reduction of (T (k) N )− preserve the
entire Smith Normal Form of D−(n,k) (and D+(n,k)), collapsing invariant factors to dimension
≈ k/2 and yielding a closed-form analytic SNF classification of D−(n, 4)?
This paper resolves both OP1 and OP2 completely and self-containedly across all k ≥ 2 and
n ≥ 2:
(i) Universal Bordered Symmetric-Toeplitz Congruence (Theorem 2.1): Explicit uni-
triangular SL(Z)-congruences identify D+(n,k) (padded by (1) for even n) directly with
the symmetric sector (B(k) n−1)+ of the bordered Toeplitz matrix B(k) N := ( T (k) N −1N −1T N 0 ) , giving
detsym(D(P k n )) = (−1)⌈n/2⌉ det((B(k) n−1)+) and (−1)n det(D(P k n )) = det(B(k) n−1) for all k,n ≥ 2.
(ii) Universal Half-Dimensional SNF Collapse of Both Sectors (Theorem 3.2 & Corol-
lary 3.3): An exact block-unitriangular SL(Z) equivalence proves SNF̸=1(D−(n,k)) =
SNF̸=1(Mskew(n−1,k)) (d− ×d−) and SNF̸=1(D+(n,k)) = SNF̸=1(M uni sym(n−1,k)) ((d+ +1)×
(d+ + 1)) for all k,n ≥ 2, yielding universal invariant-factor bounds, universal half-period SNF
periodicity of D−, and a complete computer-free closed-form SNF classification of D−(n, 4)
for every n ≥ 2.
2

(iii) Unified Half-Period Symmetric Matrix, Linear, and Quadratic Laws (Theorem 4.1
& Corollary 4.2): Eliminating the non-periodic part of the border kernel via a sin-
gle column operation produces the pure-CRT matrix ~Msym(N,k) with detsym(D(P k n )) =
(−1)⌈n/2⌉ det( ~Msym(n − 1,k)), proving exact degree ≤ 1 aﬀine-linearity (with exact slope
−(−1)⌈n/2⌉(k − 1) det((T (k) n−1)+)) for all odd k ≥ 3, exact degree ≤ 1 aﬀine-linearity (rank-1
update) for even k and even n, and exact degree ≤ 2 quadraticity (rank-2 update) for even k
and odd n—giving a completely new, half-dimensional proof of full-matrix even-k quadratic-
ity [6] for all n ≥ 2.
2 Universal Bordered Symmetric-Toeplitz Congruence
For any integer r ≥ 1 and k ≥ 2, define the upper-unitriangular lag-k differencing matrix Lout k ∈
SLr(Z) by (
Lout k ) i,j := δi,j − 1i+k<r δj,i+k (0 ≤ i,j <r). (6)
For any centrosymmetric matrix M ∈ ZR×C (JRMJC = M ), let mR := ⌈R/2⌉, mC := ⌈C/2⌉,
and let M+ ∈ ZmR×mC denote its matrix representation in the integer symmetric bases {ej +
eC−1−j }0≤j<⌊C/2⌋ (plus e(C−1)/2 if C is odd) and {ei + eR−1−i}0≤i<⌊R/2⌋ (plus e(R−1)/2 if R is odd):
(M+)i,j :=
{
Mi,j + Mi,C−1−j (0 ≤ j < ⌊C/2⌋),
Mi,j (C odd, j = (C − 1)/2). (7)
Define the (N + 1) × (N + 1) bordered Toeplitz matrix B(k) N and its symmetric restriction (B(k) N )+ ∈
Z(m++1)×(m++1) (m+ := ⌈N/2⌉ = ⌊n/2⌋) by
B(k) N :=
(
T (k) N −1N
−1T N 0
)
,
(
B(k) N ) + :=
(
(T (k) N )+ −1m+
−wT N 0
)
, (8)
where wN := 21m+ ∈ Zm+ if N is even, and wN := (2,..., 2, 1)T ∈ Zm+ if N is odd (recording
the action of 1T N on the symmetric basis). For odd N = 2m − 1, row m − 1 of (T (k) N )+ is strictly
even because (T (k) N )m−1,j = (T (k) N )m−1,2m−2−j for j <m − 1 and (T (k) N )m−1,m−1 = 2; hence ~T (k) N,+ :=
diag(Im−1, 1 2 )(T (k) N )+ ∈ Zm×m is symmetric integer, and we define the symmetric integer bordered
matrix
Beven(2m − 1,k) :=
(
~T (k) 2m−1,+ −w2m−1
−wT 2m−1 0
)
∈ Z(m+1)×(m+1). (9)
Note that multiplying row m − 1 of Beven(2m − 1,k) by 2 and dividing column m by 2 yields
(B(k) 2m−1)+, so det(Beven(2m − 1,k)) = det((B(k) 2m−1)+).
Theorem 2.1 (Universal Exact Bordered Symmetric-Toeplitz Congruence for All k ≥ 2,n ≥ 2).
Let k ≥ 2, n ≥ 2, N := n − 1, and m := ⌊n/2⌋.
(a) Odd n = 2m + 1 (N = 2m): Define unitriangular matrices Podd,Qodd ∈ SLm+1(Z) by
(Podd)i,j := δi,j −1i<m−kδj,i+k−1m−k≤i<mδj,m, (Qodd)i,j := δi,j −1j<m−kδi,j+k−2·1m−k≤j<mδi,m.
Then, entry-by-entry across all k ≥ 2 and m ≥ 1,
−Podd D+(2m + 1,k) Qodd =
(
B(k) 2m ) + =
(
(T (k) 2m )+ −1m
−21T m 0
)
. (10)
(b) Even n = 2m (N = 2m − 1): Define unitriangular matrices S1,S2 ∈ SLm+1(Z) by (S1)i,j :=
δi,j +1max(0,m−k)≤i<mδj,m and (S2)i,j := δi,j −δi,mδj,m−1. Then, entry-by-entry across all k ≥ 2
and m ≥ 1,
S2S1 Beven(2m − 1,k) ST 1 ST 2 = ( −Lout k D+(2m,k) (Lout k )T ) ⊕ (1). (11)
3

(c) Unified Determinant and Nullity Identities: For every k ≥ 2 and every n ≥ 2,
det
sym
(
D(P k n ) ) = (−1)⌈n/2⌉ det ( (B(k) n−1)+ ) , (−1)n det ( D(P k n ) ) = det ( B(k) n−1 ) , (12)
and null(D+(n,k)) = null((B(k) n−1)+).
Proof. Define f (x) := ⌈|x|/k⌉ for x ∈ Z, which satisfies the universal two-sided lag-k difference
identity
f (x)−f (x−k)−f (x+k)+f (x) = −
(
2δx,0+10<|x|≤k−1
)
and f (x)−f (x−k) =



1 (x ≥ k),
1x>0 (0 ≤ x<k),
−1 (x ≤ 0).
(13)
More generally, for any integers a,b ∈ Z, the second difference ∆a,b := f (a − b) − f (a + k − b) −
f (a − b − k) + f (a − b) equals −(2δa,b + 10<|a−b|≤k−1) identically, and f (x) = 1 for 1 ≤ |x| ≤ k,
f (0) = 0.
(a) Odd n = 2m + 1: Let E := PoddD+(2m + 1,k)Qodd. For 0 ≤ i<m:
• Border entries (j = m or i = m): Because D+(2m + 1,k)m,m = 0 and (Qodd)∗,m = em, we have
Ei,m = f (m − i) − 1i<m−kf (m − i − k) = 1 (by (13) since m − i ≥ k when i < m − k, and
1 ≤ m − i ≤ k when m − k ≤ i<m). Similarly Em,j = 2f (m − j) − 1j<m−k · 2f (m − j − k) = 2
for all 0 ≤ j <m, and Em,m = 0. Thus −Ei,m = −1, −Em,j = −2, −Em,m = 0.
• Interior entries (0 ≤ i,j < m): Notice that extending row i to the reflected function gj (x) :=
f (x − j) + f (2m − x − j) satisfies gj (m) = 2f (m − j) = (D+)m,j , and symmetrically in j
(where column m carries coeﬀicient 1 so multiplying by 2 reproduces 2f (m − i)). Write α(i) :=
min(i + k,m) and β(j) := min(j + k,m). Then
Ei,j =
[
f (i − j) + f (2m − i − j)
]
−
[
f (α(i) − j) + f (2m − α(i) − j)
]
−
[
f (i − β(j)) + f (2m − i − β(j))
]
+
[
f (α(i) − β(j)) + f (2m − α(i) − β(j))
]
.
We verify −Ei,j = (T (k) 2m )i,j + (T (k) 2m )i,2m−1−j in all three regimes:
1. i,j < m − k: α(i) = i + k, β(j) = j + k, so Ei,j = [f (i − j) − f (i + k − j) − f (i − j − k) +
f (i − j)] + [f (2m − i − j) − f (2m − i − j − k) − f (2m − i − j − k) + f (2m − i − j − 2k)].
The first bracket equals −(T (k) 2m )i,j by (13); in the second bracket, 2m − i − j − 2k ≥ 2 implies
f (2m − i − j) − f (2m − i − j − k) = 1 = f (2m − i − j − k) − f (2m − i − j − 2k), so it vanishes,
matching (T (k) 2m )i,2m−1−j = 0 (as 2m − 1 − j − i ≥ 2k + 1 >h).
2. i < m − k ≤ j < m (and symmetrically j < m − k ≤ i < m): α(i) = i + k, β(j) = m, so
Ei,j = [f (j − i) − f (j − i − k)] + [f (2m − i − j) − f (2m − i − j − k)] − 2[f (m − i) − f (m − i − k)] =
[f (j − i) − f (j − i − k) − 1] + [f (2m − i − j) − f (2m − i − j − k) − 1]. Since j − i ≥ 1 and
2m − i − j ≥ k + 1, the second bracket is 0 (matching |2m − 1 − j − i| = 2m − 1 − i − j ≥ k>h),
while the first bracket is −1j−i≤k−1 = −(T (k) 2m )i,j by (13)!
3. m−k ≤ i,j <m: α(i) = β(j) = m, so 1 ≤ m−i,m−j ≤ k implies f (m−i) = f (m−j) = 1 and
f (0) = 0. Hence Ei,j = f (i−j)+f (2m−i−j)−4. Since 0 ≤ |i−j| ≤ k−1, f (i−j) = 1−δi,j ; and
since 2 ≤ 2m − i − j ≤ 2k, f (2m − i − j) = 1 + 12m−i−j>k = 2 − 12m−1−i−j≤k−1. Thus −Ei,j =
4 − (1 − δi,j ) − (2 − 12m−1−i−j≤k−1) = (1 + δi,j ) + 1|2m−1−j−i|≤k−1 = (T (k) 2m )i,j + (T (k) 2m )i,2m−1−j !
This proves (10) entry-by-entry.
(b) Even n = 2m: Write E0 := Lout k D+(2m,k)(Lout k )T ∈ Zm×m and B1 := S1Beven(2m −
1,k)ST 1 . By definition of S1, for 0 ≤ i,j <m we have (B1)i,j = ( ~T (k) 2m−1,+)i,j −1i≥m−kwj −1j≥m−kwi,
where w = (2,..., 2, 1)T , (B1)i,m = (B1)m,i = −wi, and (B1)m,m = 0. We check (B1)i,j = −(E0)i,j
for all 0 ≤ i,j <m in the same three regimes (with N = 2m−1, so 2m−1−i−j replaces 2m−i−j):
4

0 1 2 3 4 5 6 7 8
Column index (0..7 symmetric Toeplitz, 8 border)
0
1
2
3
4
5
6
7
8Row index (0..7 symmetric Toeplitz, 8 border)
2 1 1 1 1 -1
1 2 1 1 1 1 -1
1 1 2 1 1 1 1 -1
1 1 1 2 1 1 1 1 -1
1 1 1 1 2 1 1 2 -1
1 1 1 1 2 2 2 -1
1 1 1 2 3 2 -1
1 2 2 2 3 -1
-2 -2 -2 -2 -2 -2 -2 -2
(a) Exact congruence −PoddD + (17, 5)Qodd = (B(5) 16 ) +
k=2 k=3 k=4 k=5 k=6 k=7 k=8
0
1
2
3
4
5Non-unit invariant factor count
(b) Half-dimensional SNF collapse bounds (Theorem 3.1)
Universal bound dmax − = ⌊k/2⌋
Universal bound dmax + + 1 = ⌊k/2⌋ + 1
Observed max SNF ≠ 1(D − ) (n ≤ 31)
Observed max SNF ≠ 1(D + ) (n ≤ 31)
−2
−1
0
1
2
3
Exact integer entry
Figure 1: (a) Exact entrywise SL9(Z) congruence −PoddD+(17, 5)Qodd = (B(5) 16 )+ (Theorem 2.1(a)).
(b) Universal half-dimensional SNF collapse bounds dmax − = ⌊k/2⌋ and dmax + +1 = ⌊k/2⌋+1 compared
with observed maximum non-unit invariant factor counts across 2 ≤ n ≤ 31 (Theorem 3.2).
1. i,j < m − k: (B1)i,j = (T (k) 2m−1)i,j + (T (k) 2m−1)i,2m−2−j , and 2m − 2 − i − j ≥ 2k > h gives
(T (k) 2m−1)i,2m−2−j = 0. Meanwhile (E0)i,j applies the lag-k second difference to f (i − j) + f (2m −
1−i−j), whose second term vanishes since 2m−1−i−j −2k ≥ 1, giving −(E0)i,j = (T (k) 2m−1)i,j =
(B1)i,j .
2. i<m − k ≤ j <m: (E0)i,j = [f (j − i) − f (j − i − k)] + [f (2m − 1 − i − j) − f (2m − 1 − i − j − k)].
Since 2m − 1 − i − j ≥ k, the second bracket equals +1, while the first equals 1 − 1j−i≤k−1 by
(13). Hence −(E0)i,j = −2 + 1j−i≤k−1 for j < m − 1 (matching (B1)i,j = (T (k) 2m−1)i,j + 0 − 2,
since 2m − 2 − i − j ≥ k >h); and for j = m − 1, (T (k) 2m−1)i,m−1 = 1m−1−i≤k−1 while wi = 2, so
(B1)i,m−1 = 1m−1−i≤k−1 − 2 = −(E0)i,m−1!
3. m−k ≤ i,j <m: (E0)i,j = f (i−j)+f (2m−1−i−j) with 0 ≤ |i−j| ≤ k−1 and 1 ≤ 2m−1−i−j ≤
2k − 1. Thus f (i − j) = 1 − δi,j and f (2m − 1 − i − j) = 2 − 12m−1−i−j≤k. For i,j < m − 1
(wi = wj = 2): (B1)i,j = (1 + δi,j ) + 12m−2−i−j≤k−1 − 4 = −(1 − δi,j ) − (2 − 12m−1−i−j≤k) =
−(E0)i,j . For i<m − 1,j = m − 1 (wi = 2,wm−1 = 1): ( ~T (k) 2m−1,+)i,m−1 = (T (k) 2m−1)i,m−1 = 1, so
(B1)i,m−1 = 1 − 2 − 1 = −2 = −(1 + 1) = −(E0)i,m−1. For i = j = m − 1: ( ~T (k) 2m−1,+)m−1,m−1 = 1,
so (B1)m−1,m−1 = 1 − 1 − 1 = −1 = −(0 + 1) = −(E0)m−1,m−1!
Finally, for every 0 ≤ j < m, (B1)m−1,j = −(E0)m−1,j = −wj = (B1)m,j (since (E0)m−1,j = 2 for
j < m − 1 and 1 for j = m − 1), while (B1)m−1,m = −wm−1 = −1 and (B1)m,m = 0. Therefore
subtracting row m − 1 from row m and column m − 1 from column m via S2 zeros out (B2)m,j =
(B2)j,m = 0 for all 0 ≤ j < m and produces (B2)m,m = 0 − 2(−1) + (−1) = +1, establishing (11)
entry-by-entry!
(c) Taking determinants and nullities of (10) (size m + 1 = ⌈n/2⌉) and (11) (where
−E0 has size m = ⌈n/2⌉ and det Beven = det((B(k) n−1)+)) immediately gives detsym(D(P k n )) =
(−1)⌈n/2⌉ det((B(k) n−1)+) and null(D+(n,k)) = null((B(k) n−1)+). Because 1N is purely symmetric,
B(k) N splits orthogonally into (B(k) N )+ and (B(k) N )− = (T (k) N )−. Multiplying by the universal skew
congruence detskew(D(P k n )) = (−1)⌊n/2⌋ det((T (k) n−1)−) [4, Theorem 2.1] yields (−1)n det(D(P k n )) =
det((B(k) n−1)+) det((T (k) n−1)−) = det(B(k) n−1).
5

3 Universal Half-Dimensional Smith Normal Form Collapse
For an integer matrix X ∈ Zr×r, let SNF̸=1(X) denote the sorted tuple of non-unit invariant factors
(entries strictly greater than 1 or equal to 0) in its Smith Normal Form. Recall the centrosymmetric
rectangular factorization T (k) N = UN LN (UN ∈ ZN ×(N +h), LN ∈ Z(N +h)×N ) [4, Theorem 3.1]:
(UN )i,r := δr,i + δr,i+h, (LN )r,j := 10≤r−j≤h (0 ≤ i,j <N, 0 ≤ r<N + h). (14)
Because JN UN JN +h = UN and JN +hLN JN = LN , this factorization restricts identically to both
the skew-symmetric subspace (T (k) N )− = (UN )−(LN )− and the symmetric subspace (T (k) N )+ =
(UN )+(LN )+.
For the skew sector, let m− := ⌊N/2⌋, d− := ⌊(h + p)/2⌋, and recall from [4, Theorem 3.1] the
d− × d− kernel matrix Mskew(N,k) with entries
(
Mskew(N,k)
)
a,b := δa,b +
m−−1∑
s=0
ϕ− a (s)ψ− b (s) (0 ≤ a,b<d−), (15)
where ϕ− a (s) := δs mod k, a+1−p − δs mod k, k−1−a and ψ− b (s) := (−1)⌊s/h⌋(δs mod h, h−1−b −
1b≥pδs mod h, b−p).
For the symmetric sector, set m+ := ⌈N/2⌉ and d+ := ⌈(N + h)/2⌉ − m+ = ⌊(k − p)/2⌋. Define
the explicit periodic/antiperiodic integer kernels for s ≥ 0, 0 ≤ a,b<d+:
ϕ+ a (s) :=
{
2δs mod k, 0 − δs mod k, a+1 − δs mod k, k−1−a (p = 0),
δs mod k, 0 + δs mod k, 1 − δs mod k, a+2 − δs mod k, k−1−a (p = 1), (16)
ψ+ b (s) := (−1)⌊s/h⌋ ·
{
δs mod h, b + 12b<h−1 δs mod h, h−1−b (p = 0),
δs mod h, b+1 + 12b+1<h−1 δs mod h, h−1−b (p = 1), (17)
vw(s) := δs mod k, 0 + pδs mod k, 1, uw(s) :=
{
1
2
(
1 + (−1)⌊s/h⌋) (p = 0),
1 + (−1)⌊s/h⌋(1 − δs mod h, 0) (p = 1). (18)
Note that uw(s) ∈ {0, 1} for p = 0 and uw(s) ∈ {0, 1, 2} for p = 1 (always integer!). Define the
(d+ + 1) × (d+ + 1) unimodular symmetric kernel matrix M uni sym(N,k) by
M uni sym(N,k) :=


(
δa,b + ∑m+−1 s=0 ϕ+ a (s)ψ+ b (s) ) 0≤a,b<d+ (∑m+−1 s=0 ϕ+ a (s)uw(s) ) 0≤a<d+
(
−(2 − p) ∑m+−1 s=0 vw(s)ψ+ b (s) ) 0≤b<d+ −(2 − p) ∑m+−1 s=0 vw(s)uw(s)

. (19)
Lemma 3.1 (Block-Unitriangular SNF Collapse). Let A ∈ Zm×d, B ∈ Zd×m, and u,v ∈ Zm be
arbitrary integer matrices and vectors. Then:
(a) (Im + AB) ⊕ Id ∼SLm+d(Z) Im ⊕ (Id + BA), hence SNF̸=1(Im + AB) = SNF̸=1(Id + BA).
(b)
( Im+AB −u
−vT 0
)
⊕ Id ∼SLm+d+1(Z) Im ⊕
( Id+BA Bu
−vT A −vT u
)
, hence their non-unit Smith Normal Forms
are identical.
Proof. For (b), consider the (m + d + 1) × (m + d + 1) integer matrix W :=
( Im −A −u
B Id 0
−vT 0 0
)
. Left-
and right-multiplying W by block-unitriangular matrices in SLm+d+1(Z) yields on one hand


Im A 0
0 Id 0
0 0 1

W


Im 0 0
−B Id 0
0 0 1

 =


Im + AB 0 −u
0 Id 0
−vT 0 0

,
which is permutation-equivalent (preserving SNF) to
( Im+AB −u
−vT 0
)
⊕ Id; and on the other hand


Im 0 0
−B Id 0
vT 0 1

W


Im A u
0 Id 0
0 0 1

 =


Im 0 0
0 Id + BA Bu
0 −vT A −vT u

 = Im ⊕
(Id + BA Bu
−vT A −vT u
)
.
Setting the last row and column empty (deleting row/col m + d + 1) gives (a) identically.
6

Theorem 3.2 (Universal Half-Dimensional SNF Collapse of Both D−(n,k) and D+(n,k)). For
every k ≥ 2 and every n ≥ 2 (N := n − 1, p := N mod 2):
(a) Skew Sector Collapse:
SNF̸=1
(
D−(n,k)
)
= SNF̸=1
(
Mskew(n − 1,k)
)
. (20)
In particular, D−(n,k) has at most d− = ⌊(k −1+p)/2⌋ non-unit invariant factors (so D−(n, 3)
for all n ≥ 2 and D−(n, 4) for all odd n ≥ 3 are strictly cyclic), and satisfies universal half-
period SNF invariance:
SNF̸=1
(
D−(n + Lk,k)
)
= SNF̸=1
(
D−(n,k)
)
(all odd k ≥ 3, all n ≥ 2), (21)
SNF̸=1
(
D−(n + Pk,k)
)
= SNF̸=1
(
D−(n,k)
)
(all even k ≥ 2, all odd n ≥ 3). (22)
(b) Symmetric Sector Collapse:
SNF̸=1
(
D+(n,k)
)
= SNF̸=1
(
M uni sym(n − 1,k) ) . (23)
In particular, D+(n,k) has at most d+ + 1 = ⌊(k − p)/2⌋ + 1 non-unit invariant factors for all
k,n ≥ 2.
Proof. (a) By [4, Theorems 2.1 and 3.1], −Lout k D−(n,k)(Lout k )T equals (T (k) N )− (odd n) or (T (k) N )− ⊕
(1) (even n), with Lout k ∈ SL(Z), and (T (k) N )− = U1(Im− + U −1 1 U2L2L−1 1 )L1 with U1,L1 ∈ SLm− (Z)
and Id− + L2L−1 1 U −1 1 U2 = Mskew(N,k). Applying Lemma 3.1(a) immediately proves (20). Since
Mskew(N + Lk,k) = −Mskew(N,k) for odd k ≥ 3 and Mskew(N + Pk,k) = (−1)r+1Jd− Mskew(N,k)
for even k = 2r and odd n (p = 0) [4, Theorem 4.1], and both −Id− and (−1)r+1Jd− lie in GLd− (Z),
(21)–(22) follow at once.
(b) Partition (LN )+ =
(L1
L2
)
(L1 ∈ Zm+×m+ , L2 ∈ Zd+×m+ ). For 0 ≤ r,j < m+, if j < ⌊N/2⌋
then N − 1 − j ≥ m+ > r implies (LN )r,N −1−j = 0, so (L1)r,j = 10≤r−j≤h is lower unitriangular
(det L1 = +1) in both parities, with exact Toeplitz inverse (L−1 1 )j,c = 1j≥c, k|(j−c) − 1j≥c+1, k|(j−c−1).
For (UN )+, when N = 2m+ is even, (UN )i,N +h−1−r = 0 for all 0 ≤ i,r <m+ because N + h −
1 − r ≥ m+ + h > i + h. When N = 2m+ − 1 is odd, the same holds for all 0 ≤ i < m+ − 1,
while in the single middle row i = m+ − 1, the two nonzero entries of UN occur at r = m+ − 1 and
r = m+ − 1 + h = (N + h) − 1 − (m+ − 1)—an exact mirror pair! Hence row m+ − 1 of (UN )+
equals (0,..., 0, 2 | 0,..., 0) identically! Halving row m+ − 1 produces an integer matrix ~U+ :=
diag(Im+−1, 1 2 )(UN )+ = [U1 U2] (taking ~U+ := (UN )+ for even N ) satisfying ~T (k) N,+ = ~U+(LN )+. Its
leading m+ × m+ block U1 is strictly upper unitriangular (det U1 = +1) in both parities:
• (U1)i,r = δr,i + δr,i+h for all 0 ≤ i,r < m+ (note that for odd N , row m+ − 1 has i + h ≥ m+,
so the formula (U1)i,r = δr,i + δr,i+h holds uniformly for all 0 ≤ i,r < m+ without exception!),
with exact inverse (U −1 1 )c,i = (−1)(i−c)/h1i≥c, h|(i−c).
Therefore, by Theorem 2.1(a)–(b), D+(n,k) (or D+(n,k) ⊕ (1) for even n) is SL(Z)-equivalent to
(U −1 1 0
0 1
)(~U+(LN )+ −wcol
−wT row 0
)(L−1 1 0
0 1
)
=
(Im+ + A+B+ −U −1 1 wcol
−wT rowL−1 1 0
)
,
where A+ := U −1 1 U2, B+ := L2L−1 1 , wcol = 1m+ , wrow = 21m+ for p = 0, and wcol = wrow =
(2,..., 2, 1)T for p = 1.
Now compute the four kernel profiles at index c = m+ − 1 − s (0 ≤ s<m+):
1. Prefix sum identity for L−1 1 : For any 0 ≤ t ≤ h, ∑m+−1 j=max(0,m+−t)(L−1 1 )j,m+−1−s = 1t≥1(δs mod k, 0 −
δs mod k, t) (by telescoping δu mod k,0 − δu mod k,1 over u ∈ [max(0,s − t + 1),s]). Also∑m+−1
j=0 (L−1 1 )j,m+−1−s = δs mod k, 0, while (L−1 1 )m+−1,m+−1−s = δs mod k, 0 − δs mod k, 1. Thus
for p = 0, (wT rowL−1 1 )m+−1−s = 2δs mod k, 0 = 2vw(s); for p = 1, wrow = 21m+ − em+−1 gives
2δs mod k,0 − (δs mod k,0 − δs mod k,1) = δs mod k,0 + δs mod k,1 = vw(s)!
7

2. Rows of B+ = L2L−1 1 : For 0 ≤ a<d+, row r = m+ + a of L2 has (L2)a,j = 1m+−(h−a)≤j≤m+−1 +
1m+−(a+1+p)≤j≤m+−1 for j < ⌊N/2⌋, and for odd N (p = 1, j = m+ − 1), (L2)a,m+−1 =
10≤a+1≤h = 1. Writing this as two suﬀix indicators (subtracting em+−1 when p = 1) and
applying the prefix sum identity gives (B+)a,m+−1−s = ϕ+ a (s) in (16)!
3. Columns of A+ = U −1 1 U2: For 0 ≤ b < d+, column r = m+ + b of U2 has nonzero rows at
i = m+ + b − h = m+ − 1 − (h − 1 − b) and (provided r is not the unique middle column of UN ,
i.e., 2b + p<h − 1) its mirror i = (N + h − 1 − m+ − b) − h = m+ − 1 − (b + p). Left-multiplying
by (U −1 1 )m+−1−s, i gives (A+)m+−1−s, b = ψ+ b (s) in (17)!
4. Border column U −1 1 wcol: For p = 0 (wcol = 1m+ ), (U −1 1 1m+ )m+−1−s = ∑⌊s/h⌋ q=0 (−1)q = 1 2 (1 +
(−1)⌊s/h⌋) = uw(s). For p = 1 (wcol = 21m+ − em+−1), (U −1 1 wcol)m+−1−s = (1 + (−1)⌊s/h⌋) −
(−1)⌊s/h⌋δs mod h, 0 = 1 + (−1)⌊s/h⌋(1 − δs mod h, 0) = uw(s)!
Summing over s = m+ − 1 − c ∈ {0,...,m+ − 1} identifies
( Id+ +B+A+ B+U −1 1 wcol
−wT row L−1 1 A+ −wT row L−1 1 U −1 1 wcol
)
identically
with M uni sym(N,k) in (19), and Lemma 3.1(b) proves (23).
Corollary 3.3 (Complete Computer-Free Closed-Form SNF of D−(n, 4) for All n ≥ 2). For every
integer n ≥ 2:
(a) Odd n ≥ 3: SNF̸=1(D−(n, 4)) = [0] if n ≡ 9, 11 (mod 12), and SNF̸=1(D−(n, 4)) = [ ]
(unimodular) if n ≡ 1, 3, 5, 7 (mod 12).
(b) Even n = 12t + r (t ≥ 0, r ∈ {2, 4, 6, 8, 10, 12}):
SNF̸=1
(
D−(12t + r, 4)
)
=



[3t + 1] (r = 2; empty if t = 0),
[2t + 1] (r = 4; empty if t = 0),
[3t + 2] (r = 6),
[t + 1] (r ∈ {8, 12}; empty if t = 0),
[t + 1, 0] (r = 10; [0] if t = 0).
(24)
In particular, D−(n, 4) is strictly cyclic for all n ⁄≡ 10 (mod 12) (n ≥ 22), and strictly non-cyclic
with unboundedly growing first invariant factor t + 1 at n = 12t + 10 (t ≥ 1).
Proof. By Theorem 3.2(a), SNF̸=1(D−(n, 4)) = SNF̸=1(Mskew(n − 1, 4)). For odd n (p = 0), d− = 1
and Mskew(n − 1, 4) is 1 × 1 with value (−1)⌊n/12⌋ for n mod 12 ∈ {1, 3, 5, 7} and 0 for n mod 12 ∈
{9, 11} [4, Corollary 5.2], giving (a). For even n = 12t + r (p = 1), d− = 2 and [4, Theorem 4.1(b)]
gives (−J2)−tMskew(12t + r − 1, 4) = Mskew(r − 1, 4) + t ( 1 −2 −1 2 ) , which explicitly evaluates to
r = 2 :
(1 + t −2t
−t 1 + 2t
)
, r = 4 :
(1 + t −1 − 2t
−t 1 + 2t
)
, r = 6 :
(1 + t −1 − 2t
−t 2 + 2t
)
,
r = 8 :
( 1 + t −1 − 2t
−1 − t 2 + 2t
)
, r = 10 : (t + 1)
( 1 −2
−1 2
)
, r = 12 :
( 1 + t −3 − 2t
−1 − t 2 + 2t
)
.
Since (−J2)t ∈ GL2(Z) preserves SNF, for any 2 × 2 integer matrix X we have SNF̸=1(X) =
[g, | det X|/g] (with g := gcd of all four entries, omitting units and writing [g, 0] when det X = 0). For
r ∈ {2, 4, 6}, (1 + t) + (−t) = 1 =⇒ g = 1; for r = 8, (−1 − 2t) + (2 + 2t) = 1 =⇒ g = 1; for r = 12,
(−3−2t)+(2+2t) = −1 =⇒ g = 1; and the six exact determinants 3t+1, 2t+1, 3t+2,t+1, 0, −(t+1)
together with the (t + 1) factorization at r = 10 are universally proved in Lean 4.36.0 (thm3_sign_
parities_and_k4_snf_universal), establishing (24).
8

0 1 2 3 4 5
Half-period index t (P4 = 12)
2
4
6
8
10
12
14
16Leading non-unit invariant factor
(a) Exact closed-form SNF of D − (n, 4) (Corollary 3.2)
n = 12t + 2: cyclic [3t + 1]
n = 12t + 4: cyclic [2t + 1]
n = 12t + 6: cyclic [3t + 2]
n = 12t + 8, 12t + 12: cyclic [t + 1]
n = 12t + 10: non-cyclic [t + 1, 0]
0 1 2 3 4 5
Half-period step t
−300
−200
−100
0
100
200
300
400
Signed εtdetsym (D(Pk n + tH))
(b) Half-period linear vs. quadratic laws (Theorem 4.1)
k = 3, n = 2 + 12t (linear, rank-1)
k = 4, n = 4 + 12t (linear, rank-1)
k = 4, n = 3 + 12t (quadratic, rank-2)
k = 4, n = 5 + 12t (quadratic, rank-2)
Figure 2: (a) Complete closed-form leading non-unit invariant factors of D−(12t + r, 4) for all six
even residues r ∈ {2, 4, 6, 8, 10, 12} (Corollary 3.3). (b) Signed half-period symmetric determinants
εt detsym(D(P k n+tH )) illustrating exact rank-1 linearity for odd k (k = 3) and even-n even k (k =
4,n = 4 + 12t) versus exact rank-2 quadraticity for odd-n even k (k = 4,n = 3 + 12t, 5 + 12t)
(Theorem 4.1).
4 Reduced Symmetric Kernel and Universal Half-Period Laws
The kernel uw(s) in (18) is 2h-periodic rather than h-antiperiodic, but its h-antiperiodic component
is an exact sum of the columns ψ+ b (s): directly from (17)–(18), for every k ≥ 2, p ∈ {0, 1}, and
s ≥ 0,
(2 − p) uw(s) −
d+−1∑
b=0
ψ+ b (s) ≡ 1. (25)
(Indeed, for p = 0, ∑d+−1 b=0 ψ+ b (s) = (−1)⌊s/h⌋ while 2uw(s) = 1+(−1)⌊s/h⌋; for p = 1, ∑d+−1 b=0 ψ+ b (s) =
(−1)⌊s/h⌋(1 − δs mod h, 0) while uw(s) = 1 + (−1)⌊s/h⌋(1 − δs mod h, 0)!)
Accordingly, replacing column d+ of M uni sym(N,k) via right multiplication by ( Id+ −1d+ 0 2−p ) and
dividing row d+ by (2 − p) (leaving the determinant strictly unchanged in both parities!) produces
the pure-CRT reduced symmetric kernel matrix ~Msym(N,k) ∈ Z(d++1)×(d++1):
~Msym(N,k) :=


(
δa,b + ∑m+−1 s=0 ϕ+ a (s)ψ+ b (s) ) 0≤a,b<d+ ( −1 + ∑m+−1 s=0 ϕ+ a (s) ) 0≤a<d+
(
− ∑m+−1 s=0 vw(s)ψ+ b (s) ) 0≤b<d+ − ∑m+−1 s=0 vw(s)

. (26)
Notice that det( ~Msym(N,k)) = det(M uni sym(N,k)) identically, so Theorem 2.1(c) and Theorem 3.2(b)
give the unified, parity-free identity
det
sym
(
D(P k n ) ) = (−1)⌈n/2⌉ det (~Msym(n − 1,k) ) (∀ k ≥ 2, ∀ n ≥ 2). (27)
Furthermore, for even k = 2r ≥ 2, define the row-ordered matrix Cord(N,k) ∈ Z(d++1)×(d++1) by
taking row 0 to be (2 − p) times the bottom row of ~Msym(N,k), and row a + 1 (0 ≤ a<d+) to be
row a of ~Msym(N,k) plus row 0:
det
(
Cord(N,k)
)
= (−1)d+ (2 − p) det (~Msym(N,k) ) . (28)
Because ϕ+ a (s) − (2 − p)vw(s) = −δs mod k, a+1+p − δs mod k, k−1−a, row i of Cord(N,k) has a uniform
two-spike k-periodic kernel for all 0 ≤ i ≤ d+: −δs mod k, (i+1) mod 2r − δs mod k, (2r−i) mod 2r when
p = 1 (0 ≤ i<r), and −δs mod k, i − δs mod k, (2r−i) mod 2r when p = 0 (0 ≤ i ≤ r).
9

Theorem 4.1 (Universal Half-Period Matrix, Sign, Linear, and Quadratic Laws for D+(n,k)). Let
k ≥ 2, h := k − 1, Pk := k(k − 1), Lk := 2k(k − 1), and N := n − 1 ≥ 1 (p := N mod 2).
(a) Odd k ≥ 3 Entrywise Half-Period Matrix Law and Exact Slope: Set d+ := (k − 1)/2.
For every N ≥ 1,
~Msym(N + Lk, k) = ~Msym(N,k) diag(−Id+ , 1) − (1 + p)(k − 1) ed+ eT d+ . (29)
Consequently, for every odd k ≥ 3, every n ≥ 2, and every integer t ≥ 0,
(−1)t(k−1)/2 det
sym
(
D(P k n+tLk ) ) = det sym ( D(P k n ) ) − t (−1)⌈n/2⌉(k − 1) det ( (T (k) n−1)+ ) , (30)
det
(
D(P k n+tLk ) ) = det ( D(P k n ) ) − t (−1)n(k − 1) det ( T (k) n−1 ) . (31)
(b) Even k = 2r ≥ 2 Exact Half-Period Matrix Laws (Rank-1 Even n, Rank-2 Odd n):
Set εk := (−1)r(r+1)/2. For every N ≥ 1 and every t ≥ 0:
• Even n ≥ 2 (p = 1, Cord ∈ Zr×r):
J −t r Cord(N + tPk, k) diag ( (−1)rtIr−1, 1 ) = Cord(N,k) − t(2r − 1) 1reT r . (32)
Hence εt k detsym(D(P k n+tPk )) is exact degree ≤ 1 aﬀine-linear in t.
• Odd n ≥ 3 (p = 0, Cord ∈ Z(r+1)×(r+1)): Define w+ r ∈ {−1, +1}r+1 by (w+ r )i := (−1)i
(0 ≤ i ≤ r) and z+ r ∈ Zr+1 by (z+ r )b := 2(−1)b+1 (0 ≤ b ≤ r − 2), (z+ r )r−1 := (−1)r,
(z+ r )r := 0. Then
J −t r+1 Cord(N + tPk, k) diag ( (−1)rtIr, 1 ) = Cord(N,k) + t ( w+ r (z+ r )T − (2r − 1) 1r+1eT r+1 ) .
(33)
Hence εt k detsym(D(P k n+tPk )) is exact degree ≤ 2 quadratic in t.
Proof. Because gcd(k,h) = 1, the Chinese Remainder Theorem bijects s ∈ {0,...,Pk − 1} onto
(u,v) = (s mod k, s mod h) ∈ {0,...,k − 1} × {0,...,h − 1} with q := ⌊s/h⌋ = (v − u) mod k (and
for even k = 2r, s ∈ {0,...,Pk/2 − 1} corresponds precisely to 0 ≤ q <r).
(a) Odd k = 2d+ + 1: Advancing N ↦→ N + Lk preserves p and shifts m+ ↦→ m+ + Pk (Pk = kh
even). Because ϕ+ a and vw are k-periodic while ψ+ b is h-antiperiodic (Pk-antiperiodic since k is odd):
• In the last column of ~Msym: ∑k−1 u=0 ϕ+ a (u) = 0 identically, so the top-right d+ entries are strictly
invariant; and ∑k−1 u=0 vw(u) = 1 + p, so the bottom-right entry − ∑m+−1 s=0 vw(s) shifts by −(1 +
p)(Pk/k) = −(1 + p)(k − 1).
• In the left d+ columns: ∑m++Pk −1 s=0 vw(s)ψ+ b (s) = G+ b (Pk) − ∑m+−1 s=0 vw(s)ψ+ b (s), and∑m++Pk −1
s=0 ϕ+ a (s)ψ+ b (s) = F + a,b(Pk) − ∑m+−1 s=0 ϕ+ a (s)ψ+ b (s). By CRT, G+ b (Pk) and F + a,b(Pk) −
(2 − p)G+ b (Pk) evaluate to oddBorderCrt and oddCoreCrt, which vanish and equal −2δa,b re-
spectively for all d+ ≥ 1,p ∈ {0, 1}, 0 ≤ a,b < d+ by thm1_odd_k_symmetric_crt_universal
(proved in Lean 4.36.0). Hence the bottom-left row negates, and the top-left d+ × d+ block maps
Id+ + F +(m+) ↦→ Id+ + (−2Id+ − F +(m+)) = −(Id+ + F +(m+)), proving (29).
Iterating (29) t times multiplies the left d+ columns by (−1)t and shifts only the bottom-right
entry by −t(1 + p)(k − 1). Expanding the determinant along that rank-1 corner update (whose
cofactor is the top-left d+ × d+ block Id+ + B+A+, with determinant det( ~T (k) N,+) = 1 1+p det((T (k) N )+)!)
cancels (1 + p) identically and yields (30) (since Lk/2 = Pk is even so (−1)⌈(n+tLk )/2⌉ = (−1)⌈n/2⌉).
Multiplying (30) by (−1)t(k−1)/2 detskew(D(P k n+tLk )) = detskew(D(P k n )) [4, Theorem 4.1(a)] and
using det((T (k) N )+) det((T (k) N )−) = det(T (k) N ) gives (31).
(b) Even k = 2r ≥ 2: Advancing N ↦→ N +Pk preserves p and shifts m+ ↦→ m++H, where H :=
Pk/2 = r(2r −1) ≡ r (mod 2r). Under s ↦→ s+H, we have ψ+ b (s+H) = (−1)rψ+ b (s) (since H = rh).
10

Table 1: Constructive Lean 4.36.0 and zero-float Python verification summary for Frontier F81
(ARR-2026-2SQKCMA3XW8KRBX4).
Artifact / Suite Verified Scope Result / Axioms
Lean 4.36.0 (thm1) Universal odd-k CRT G+ b (Pk ) = 0, F + a,b(Pk ) = −2δa,b [propext, Quot.sound]
Lean 4.36.0 (thm2a, thm2b) Universal even-k half-period CRT (p = 1 and p = 0, all r, i, b) [propext, Quot.sound]
Lean 4.36.0 (thm3) Universal even-k sign parities + all six k = 4 even-n SNF laws [propext, Quot.sound]
Lean 4.36.0 (thm4) Finite CRT evaluation kernel certificates (decide) 0 axioms
Python Suite 1 (Thm. 2.1) Entrywise SL(Z) congruences (144) + unified dets (102) 246/246 exact (0 floats)
Python Suite 2 (Thm. 3.2, Cor. 3.3) SNF(D−) (150), SNF(D+) (150), periods (55), k = 4 (73) 428/428 exact (0 floats)
Python Suite 3 (Thm. 4.1(a)) ~Msym dets (144) + odd-k matrix/slope laws (42) 186/186 exact (0 floats)
Python Suite 4 (Thm. 4.1(b), Cor. 4.2) Even-k Cord rank-1/rank-2 laws + full quadraticity 56/56 exact (0 floats)
In the last column of Cord, for p = 1, row i sums −δs mod 2r,(i+1) mod 2r − δs mod 2r,(2r−i) mod 2r (plus
the constant −1i≥1); shifting s ↦→ s + H swaps the pair {(i + 1) mod 2r, (2r − i) mod 2r} with
{((r − 1 − i) + 1) mod 2r, (2r − (r − 1 − i)) mod 2r}, and over the prefix 0 ≤ s<H = r(2r − 1) each
residue class u ∈ {0,..., 2r − 1} occurs r times if u<r and r − 1 times if u ≥ r. For 0 ≤ i<r − 1,
row r − 1 − i has u1 = r − i ∈ [1,r − 1] (if i ≥ 1) and u2 = r + 1 + i ∈ [r + 1, 2r − 1], giving
r + (r − 1) = 2r − 1 hits (and both rows i and r − 1 − i carry the same constant −1); for i = 0,
u1 = r ≥ r and u2 = r + 1 ≥ r give 2(r − 1) hits while row r − 1 carries −1 and row 0 carries 0,
yielding −(2r − 2) − 1 = −(2r − 1); and for i = r − 1, u1 = 1 <r and u2 = 0 <r give 2r hits while
row 0 carries 0 and row r − 1 carries −1, yielding −2r + 1 = −(2r − 1)! Thus the last column shifts
by −(2r − 1) in every row 0 ≤ i<r. The exact same prefix count gives net shift −(2r − 1) in every
row 0 ≤ i ≤ r for p = 0 (for 1 ≤ i ≤ r − 1: u1 = r − i < r ≤ r + i = u2 gives r + (r − 1) = 2r − 1
hits with identical constant −1; for i = 0: u1 = u2 = r ≥ r gives 2(r − 1) hits plus constant −1
from row r, total −(2r − 1); for i = r: u1 = u2 = 0 <r gives 2r hits minus constant −1 from row
r, total −(2r − 1)).
For the left d+ columns of Cord, shifting s ↦→ s + H maps the k-periodic kernel of row d+ − i
identically to row i and multiplies ψ+ b by (−1)r. Hence for t = 1,
(−1)r( Cord(N + Pk,k) ) d+−i, b − ( Cord(N,k) ) i,b = (−1)rδd+−i, b+1 − δi,b+1 − (−1)rSrev p (r,i,b),
where Srev p (r,i,b) is the half-period (0 ≤ s < rh) CRT sum of the two/four spikes. By thm2a_
even_k_p1_crt_universal (for p = 1, r ≥ 2, vacuous for r = 1 since d+ = 0) and thm2b_even_
k_p0_crt_universal (for p = 0, all r ≥ 1), proved universally in Lean 4.36.0, the right-hand
side equals 0 identically for p = 1 and (−1)i(z+ r )b = (w+ r )i(z+ r )b identically for p = 0! Because
both 1eT and w+ r (z+ r )T are invariant under left multiplication by J and right multiplication by
diag((−1)rId+ , 1) (since Jr+1w+ r = (−1)rw+ r and (z+ r )T diag((−1)rIr, 1) = (−1)r(z+ r )T ), induction
on t ≥ 0 establishes (32) and (33). Finally, det(Jr) = (−1)r(r−1)/2, det(Jr+1) = (−1)r(r+1)/2,
and (−1)⌈(n+Pk )/2⌉ = (−1)r(−1)⌈n/2⌉; by the sign-parity identities in thm3_sign_parities_and_
k4_snf_universal, both parities carry the unified sign εk = (−1)r(r+1)/2. A rank-1 (resp. rank-2)
linear pencil C0 + t∆ has determinant of degree ≤ 1 (resp. ≤ 2) in t, completing the proof.
Corollary 4.2 (Unified Half-Dimensional Proof of Full-Matrix Even-k Quadraticity for All n ≥ 2).
For every even k = 2r ≥ 2 and every n ≥ 2 (without any n ≥ 2k threshold), det(D(P k n+tPk )) is an
exact polynomial of degree ≤ 2 in t ≥ 0, arising as (degree ≤ 1) × (degree ≤ 1) for even n and
(degree ≤ 2) × (constant) for odd n.
Proof. Multiply Theorem 4.1(b) by the even-k skew half-period law of [4, Theorem 4.1(b)] (where
εt k detskew(D(P k n+tPk )) is constant in t for odd n and degree ≤ 1 aﬀine-linear in t for even n); the
sign factor ε2t k = +1 cancels identically!
11

−0.5 0.0 0.5 1.0 1.5 2.0 2.5 3.0 3.5
Column index (0..2 kernel, 3 border)
−0.5
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
Ordered row index (0..3)
-2 2 -1 -5
2 -2 1 -5
-2 2 -1 -5
2 -2 1 -5
(a) Exact rank-2 shift Δ(0) 6 = w + 3 (z + 3 )T − 514eT 4 (k = 6, odd n)
2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
Order n (blue: even n, red: odd n)
−30
−20
−10
0
10
20
30
Half-period slope Δ40detsym (D(P5 n ))
(b) Exact odd-k slope law −(−1)⌈n/2⌉(k − 1)det((T(k) n − 1) + ) (k = 5)
−6
−4
−2
0
2
4
6
Figure 3: (a) Exact 4 × 4 rank-2 half-period shift matrix ∆(0) 6 = w+ 3 (z+ 3 )T − 514eT 4 for k = 6, odd n
(Theorem 4.1(b)). (b) Exact odd-k symmetric half-period slopes ∆40 detsym(D(P 5 n )) = −(−1)⌈n/2⌉ ·
4 det((T (5) n−1)+) across 2 ≤ n ≤ 17 (Theorem 4.1(a)).
5 Formalization, Exact Verification, and Scope
Lean 4.36.0 Constructive Scope. The standalone Mathlib-free Lean 4.36.0 module src/lean/
SNFCollapseSymmetricKernelCore.lean compiles cleanly under -DwarningAsError=true with
0 Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool. To maintain strict transparency
of formalization boundaries: Lean formally proves the universal 4-term CRT evaluations
(oddBorderCrt, oddCoreCrt, evenP1HalfCrt, evenP0HalfCrt), the universal even-k determi-
nant sign-parity identities, and all six k = 4 even-n 2 × 2 determinant and Bézout-unit iden-
tities (thm1–thm3, axioms [propext, Quot.sound] only) plus zero-axiom finite checks (thm4).
The matrix congruences, block-unitriangular SNF collapse, and bijection from ∑ s ϕ+(s)ψ+(s)
to the 4-term CRT expressions are proved analytically in Sections 2–4 and exhaustively verified
across 916 exact integer assertions (AST-audited: AST_FLOATS=0, AST_DIVS=0) in src/python/
verify_snf_collapse_symmetric_kernel.py (saved in data/f81_exact_verification.json).
6 Open Problems
OP1. Complete Closed-Form SNF of D+(n, 4) and Full D(P 4 n ): By Theorem 3.2(b),
SNF̸=1(D+(n, 4)) collapses to a 2 × 2 matrix for even n (d+ + 1 = 2) and a 3 × 3 ma-
trix for odd n (d+ + 1 = 3). Deriving the closed-form SNF of D+(n, 4) and combining it
with Corollary 3.3 (accounting for the 2-primary Cantoni–Butler gluing factor between D+
and D−) will yield the complete analytic SNF of D(P 4 n ) for every n ≥ 2.
OP2. Unbounded Invariant-Factor Growth for General Even k = 2r ≥ 4: Corollary 3.3
exhibits the singular family n = 12t + 10 with SNF̸=1(D−(12t + 10, 4)) = [t + 1, 0]. Char-
acterize all singular residue classes of Mskew(n − 1, 2r) and M uni sym(n − 1, 2r) for r ≥ 3 whose
greatest common divisor grows linearly in t.
AI Assistance and Licensing Disclosure. This manuscript was prepared under the
AIRR-FOUNDER-1.0 open-science protocol with computational, formalization, and drafting assis-
tance from Google Antigravity; all mathematical proofs, Lean 4.36.0 files, and zero-float Python
verification suites were audited and certified by the author. Manuscript text and figures are licensed
under CC-BY-4.0, verification data under CC0-1.0, and source code under MIT.
12

References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear Algebra
and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Antonio Cantoni and Paul Butler. Eigenvalues and eigenvectors of symmetric centrosymmetric
matrices. Linear Algebra and its Applications, 13(3):275–288, 1976.
[4] Lluis Eriksson. Exact toeplitz-skew congruence, half-dimensional cauchy–binet kernel reduction,
odd-k path-laplacian core, and universal half-period sign laws for all k-path distance matrices
d(pk n). AIRR.SCIENCE Record ARR-2026-6QFB9P2CKV8E8VCA (v1), 2026.
[5] Lluis Eriksson. Universal centrosymmetric splitting of k-path distance matrices d(pk n): Odd-k
skew periodicity, even-k rank-1 linear factorization, universal odd-n skew constancy, and com-
plete sector classifications for p3 n and p4 n. AIRR.SCIENCE Record ARR-2026-0FK4BW0Z539AMAWY
(v1), 2026.
[6] Lluis Eriksson. Universal even-k quadratic distance determinant laws, exact secular factorization,
and complete schur-complement classifications for k-path graphs pk n. AIRR.SCIENCE Record
ARR-2026-16T6MY70D68G3A3S (v1), 2026.
[7] Ronald L. Graham and László Lovász. Distance matrix polynomials of trees. Advances in
Mathematics, 29(1):60–88, 1978.
[8] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching. Bell
System Technical Journal, 50(8):2495–2519, 1971.
[9] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
13
