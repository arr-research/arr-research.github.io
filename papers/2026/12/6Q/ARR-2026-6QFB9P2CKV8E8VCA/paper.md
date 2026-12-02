# Exact Toeplitz-Skew Congruence, Half-Dimensional Cauchy-Binet Kernel Reduction, Odd-k Path-Laplacian Core, and Universal Half-Period Sign Laws for All k-Path Distance Matrices D(P_n^k)

- **AIRR ID:** `ARR-2026-6QFB9P2CKV8E8VCA` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Resolving Open Problem OP3 of ARR-2026-0FK4BW0Z539AMAWY across all bandwidths k >= 2 and all orders n >= 2 without any n >= 2k threshold, we prove four exact structural theorems for the skew-symmetric Cantoni-Butler sector D_-(n, k) of the k-path distance matrix D(P_n^k). First, outer-to-inner lag-k differencing L_k^{out} yields the universal entrywise congruence -L_k^{out} D_-(n, k) (L_k^{out})^T = (T_{n-1}^{(k)})_- (odd n) and (T_{n-1}^{(k)})_- (+) (1) (even n) for all k, n >= 2, establishing exact integer divisibility det_skew(D(P_n^k)) | det(T_{n-1}^{(k)}) (Theorem 2.1). Second, restricting the centrosymmetric factorization T_N^{(k)} = U_N L_N to skew vectors with unitriangular leading blocks collapses both det((T_N^{(k)})_-) and null((T_N^{(k)})_-) via Weinstein-Aronszajn to a d x d kernel matrix M_skew(N, k) with d = floor((k - 1 + (N mod 2))/2) and explicit periodic/antiperiodic kernels (Theorem 3.1). Third, Chinese Remainder Theorem summation proves universal half-period matrix laws: entrywise anti-periodicity M_skew(N + L_k, k) = -M_skew(N, k) for odd k >= 3 (sign (-1)^{(k-1)/2}, halving period 2L_k to L_k) and twisted half-period shift plus rank-1 update over P_k for even k = 2r >= 2 (unified sign (-1)^{r(r+1)/2}, halving period 2P_k to P_k) (Theorem 4.1). Fourth, we prove det(T_{P_k}^{(k)}) = k, the exact inverse corner 2(I_h + 1_h 1_h^T)^{-1}, the alternating-block solution y^{half}, and the Dirichlet path-Laplacian coupling B^T (T_{P_k}^{(k)})^{-1} B = 2 A_h^{-1} for odd k at P_k, alongside 1 x 1 scalar classifications for k = 3 and odd-n k = 4 (Theorem 5.1, Corollary 5.2). Universal CRT and parity theorems are verified in constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and zero-float Python (683 checks).

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Toeplitz-Skew Congruence, Half-Dimensional
Cauchy–Binet Kernel Reduction, Odd-k
Path-Laplacian Core, and Universal Half-Period Sign
Laws for All k-Path Distance Matrices D(P k n )
Lluis Eriksson∗
December 2, 2026
Abstract
Resolving Open Problem OP3 of [5] completely and from first principles across every
k-path P k n (k ≥ 2, n ≥ 2), we prove an exact entrywise congruence identifying the skew-
symmetric Cantoni–Butler sector D−(n,k) of D(P k n ) directly with the skew-symmetric sector
(T (k) n−1)− of the banded Toeplitz core (T (k) N )i,j := 2δi,j + 11≤|i−j|≤h (h := k− 1), collapse
its determinant into a half-dimensional d×d matrix (d = ⌊(h + (N mod 2))/2⌋≈ k/2),
and derive universal half-period matrix, sign, and period-halving laws for all k ≥ 2 and
all n ≥ 2. First, for every k ≥ 2 and every n ≥ 2 (m := ⌊n/2⌋, with outer-to-inner lag-k
differencing Lout k ∈ SLm(Z) reducing to Im when m ≤ k), we prove entry-by-entry that
−Lout k D−(n,k)(Lout k )T equals (T (k) n−1)− for odd n and (T (k) n−1)− ⊕ (1) for even n, yielding
detskew(D(P k n )) = (−1)⌊n/2⌋ det((T (k) n−1)−) and exact integer divisibility detskew(D(P k n )) |
det(T (k) n−1) for all n ≥ 2 (Theorem 2.1). Second, exploiting the centrosymmetry of T (k) N =
UN LN yields the exact sector factorization (T (k) N )− = (UN )−(LN )−, whose leading m×
m blocks are unitriangular; the Weinstein–Aronszajn identity collapses det((T (k) N )−) to
det(Mskew(N,k)), where Mskew(N,k) ∈ Zd×d has entries δa,b + ∑⌊N/2⌋−1 s=0 ϕa(s)ψb(s) driven
by explicit two-spike k-periodic (ϕa) and h-antiperiodic (ψb) kernels (Theorem 3.1). Third,
exact Chinese Remainder Theorem summation on q = (v −u) mod k proves completely
self-contained universal half-period laws for all k ≥ 2 and all n≥ 2 (Theorem 4.1): (a) for
every odd k≥ 3 (Lk := 2k(k− 1), d = (k− 1)/2), Mskew(N + Lk,k) = −Mskew(N,k) entry-
wise, whence detskew(D(P k n+Lk )) = (−1)(k−1)/2 detskew(D(P k n )) and null(D−(n + Lk,k)) =
null(D−(n,k)) (explaining why k ≡ 3 (mod 4) flips sign while k ≡ 1 (mod 4) preserves
sign, halving the period from 2Lk to Lk); (b) for every even k = 2r ≥ 2 (Pk := k(k− 1),
d = r− 1 + p, p = N mod 2), ((−1)r+1Jd)−tMskew(N + tPk,k) = Mskew(N,k) + ptur vT r
for all t≥ 0, whence with εk := (−1)r(r+1)/2, detskew(D(P k n+tPk )) = εt k detskew(D(P k n )) for
all odd n≥ 3 and εt k detskew(D(P k n+tPk )) is aﬀine-linear in t for all even n≥ 2 (halving the
period from 2Pk to Pk). Fourth, for every odd k ≥ 3 at the half-period Pk = Lk/2, we
prove self-contained that det(T (k) Pk ) = k, (T (k) Pk )−1|[0..h−1,0..h−1] = 2(Ih + Jh)−1 = 2Ih − 2 k Jh
(whose corner coupling BT (T (k) Pk )−1B = 2A−1 h is twice the exact inverse of the Dirichlet path
Laplacian Ah), and (T (k) Pk )−11Pk is given by the alternating-block vector yhalf with sum k2 −1 2k ,
while the d = 1 scalar case of Theorem 3.1 yields a computer-free closed-form proof of all
skew determinants of D(P 3 n ) and odd-order D(P 4 n ) (Theorem 5.1 and Corollary 5.2). Both
universal CRT half-period matrix identities (for all k,a,b), all sign-parity and yhalf sum
identities, and exact matrix/scalar certificates are formally proved in strictly constructive
Lean 4.36.0 (0 Classical.choice, 0 sorryAx) alongside an AST-audited zero-float Python
suite.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science. AIRR Record:
ARR-2026-6QFB9P2CKV8E8VCA (v1). Prepared with Google Antigravity autonomous computational and formal-
verification assistance.
1
AIRR.SCIENCE  ·  ARR-2026-6QFB9P2CKV8E8VCA v1  [Mathematics]  2 Dec 2026

1 Introduction
The distance matrix D(P k n ) ∈ Zn×n of the k-path P k n (k ≥ 2, n ≥ 2, entries D(P k n )i,j =
⌈|i−j|/k⌉) [7, 6, 1, 2, 8] is symmetric and centrosymmetric (JnD(P k n )Jn = D(P k n ), where Jn
is the n×n reversal matrix). Under the Cantoni–Butler decomposition [3], det(D(P k n )) =
detsym(n) detskew(n), where D−(n,k) ∈ Zm×m (m := ⌊n/2⌋) has entries
(
D−(n,k)
)
i,j =
⌈ |i−j|
k
⌉
−
⌈ n− 1 −i−j
k
⌉
(0 ≤i,j <m), (1)
and detskew(n) := det(D−(n,k)).
In [5], outer-to-inner lag-k differencing Lout k ∈ SLm(Z) reduced D−(n,k) (n≥ 2k) to a block
matrix Eskew n = Lout k D−(n,k)(Lout k )T exposing the banded Toeplitz core −T (k) m−k coupled to a
k×k center cap, establishing 2Lk-periodicity of detskew for odd k≥ 3 (Lk := 2k(k−1)) and 2Pk-
period aﬀine-linearity (with odd-n constancy) for even k≥ 2 (Pk := k(k− 1)), while observing
half-period sign reversal (+12) in both D(P 3 n ) and D(P 4 n ) and asking in Open Problem OP3
whether half-period anti-periodicity holds universally for all k≥ 3.
In this paper we resolve OP3 completely—and discover a far deeper, completely self-contained
algebraic structure requiring no reliance on prior Toeplitz inverse formulas or n≥ 2k thresholds:
(i) Exact Toeplitz-Skew Identification (Theorem 2.1): For every k ≥ 2 and every
n≥ 2, −Eskew n is entry-by-entry identical to the skew-symmetric sector (T (k) n−1)− of T (k) n−1
(padded by ⊕(1) when n is even), giving detskew(D(P k n )) = (−1)⌊n/2⌋ det((T (k) n−1)−) and
exact divisibility detskew(D(P k n )) | det(T (k) n−1).
(ii) Half-Dimensional Cauchy–Binet Kernel Reduction (Theorem 3.1): Centrosym-
metry of the window factorization T (k) N = UN LN induces (T (k) N )− = (UN )−(LN )− with
unitriangular leading m×m blocks, collapsing det((T (k) N )−) via the Weinstein–Aronszajn
identity to a tiny d×d matrix Mskew(N,k) (d = ⌊(h+(N mod 2))/2⌋≈k/2) whose entries
are partial sums δa,b + ∑⌊N/2⌋−1 s=0 ϕa(s)ψb(s) of two-spike periodic/antiperiodic kernels.
(iii) Universal Half-Period Matrix and Sign Laws (Theorem 4.1): Elementary CRT
summation evaluates the half-period sums in closed form for all k≥ 2, proving Mskew(N +
Lk,k) = −Mskew(N,k) for all odd k ≥ 3 (sign (−1)(k−1)/2: negative for k ≡ 3 (mod 4),
positive for k≡ 1 (mod 4)) and ((−1)r+1Jd)−tMskew(N + tPk,k) = Mskew(N,k) + pturvT r
for all even k = 2r≥ 2 (sign εk = (−1)r(r+1)/2, halving the period from 2Pk to Pk for all
n≥ 2).
(iv) Odd-k Path-Laplacian Half-Period Core & 1 × 1 Scalar Laws (Theorem 5.1,
Corollary 5.2): For every odd k≥ 3, we prove directly from pk(z) that (T (k) Pk )−1|[0..h−1,0..h−1] =
2(Ih + Jh)−1 (coupling via BT (T (k) Pk )−1B = 2A−1 h , twice the inverse of the Dirichlet path
Laplacian Ah) and T (k) Pk yhalf = k1Pk via an alternating-block vector, while d = 1 gives a
computer-free proof of all skew determinants of D(P 3 n ) and odd-order D(P 4 n ).
2 Universal Exact Toeplitz-Skew Identification for All k ≥ 2 and
n ≥ 2
For any integer k ≥ 2, set h := k− 1. For any N ≥ 1, define the symmetric centrosymmetric
banded Toeplitz matrix T (k) N ∈ ZN ×N by (T (k) N )i,j := 2δi,j + 11≤|i−j|≤h, and define its ⌊N/2⌋×
⌊N/2⌋ Cantoni–Butler skew-symmetric sector (T (k) N )− by
(
(T (k) N )− ) i,j := (T (k) N )i,j − (T (k) N )i, N −1−j ( 0 ≤i,j <⌊N/2⌋ ) ,
2

with the standard convention that the empty 0 × 0 matrix (T (k) 1 )− has determinant 1. For any
n ≥ 2 and m := ⌊n/2⌋≥ 1, define the upper-unitriangular outer-to-inner lag-k matrix Lout k ∈
SLm(Z) by (Lout k x)i := xi −xi+k for 0 ≤i<m−k and (Lout k x)i := xi for max(0,m−k) ≤i<m
(note that Lout k = Im whenever m≤k), and set Eskew n := Lout k D−(n,k)(Lout k )T .
Theorem 2.1 (Universal Exact Toeplitz-Skew Congruence and Divisibility). Let k≥ 2, n≥ 2,
and m := ⌊n/2⌋.
(a) Exact Entrywise Congruence: For every k≥ 2 and every n≥ 2,
−Eskew n = −Lout k D−(n,k) (Lout k )T =
{
(T (k) n−1)− if n = 2m + 1 is odd,
(T (k) n−1)− ⊕ (1) if n = 2m is even. (2)
(b) Exact Determinant and Divisibility Law: For every k≥ 2 and every n≥ 2,
det
skew
(
D(P k n ) ) = (−1)⌊n/2⌋ det (( T (k) n−1 ) − ) , (3)
and detskew(D(P k n )) divides det(T (k) n−1) in Z. In particular, for every odd k ≥ 3 and every
t≥ 0, since det(T (k) tLk ) = +1 [4, Theorem 2.2], | detskew(D(P k tLk +1))| = 1 unconditionally.
Proof. (a) Set N := n− 1, mT := ⌊N/2⌋ (so mT = m if n is odd and mT = m− 1 if n is
even), and q := max(0,m−k). Note that (T (k) N )i,N −1−j = 1(N −1−j)−i≤h = 1n−1−i−j≤k for
0 ≤ i,j < mT (since i + j ≤ 2mT − 2 ≤ N − 2, so N − 1 −i−j ≥ 1 never vanishes on the
diagonal).
We check −Eskew n entrywise across the three index regions:
• Bulk region (0 ≤i<q or 0 ≤j <q): By symmetry we may assume 0 ≤i<q = m−k and
0 ≤ j < m. Write g(x) := ⌈|x|/k⌉. If 0 ≤ j < m−k, then as in [5, Theorem 2.1(b)], the
double lag-k difference of D0 yields −(−T (k) m−k)i,j = (T (k) N )i,j , while n− 1 − (i + k) −j ≥ 1
makes the lag-k row difference of D1Jm identically +1, so the column difference annihilates
D1Jm; meanwhile n− 1 −i−j ≥ n− 1 − (m−k− 1) − (m−k− 1) ≥ 2k + 1 > k, so
(T (k) N )i,N −1−j = 0, matching ((T (k) N )−)i,j . If m−k ≤j < m, then (Lout k D0)i,j = 1 − 1j−i≤h
and (Lout k (D1Jm))i,j = 1, so (−Eskew n )i,j = 1j−i≤h = (T (k) N )i,j . If n is even and j = m− 1,
then j−i≥m− 1 − (m−k− 1) = k>h, so (−Eskew n )i,m−1 = 0, matching the zero border of
(T (k) N )− ⊕ (1). Otherwise j <mT and n− 1 −i−j ≥n− 1 − (m−k− 1) − (m− 1) ≥k + 1,
so (T (k) N )i,N −1−j = 0, again matching ((T (k) N )−)i,j .
• Center cap (q ≤ i,j < m): Here Lout k acts as the identity, so (−Eskew n )i,j = −(D−(n,k))i,j .
Because |i−j|<m−q≤k, we have ⌈|i−j|/k⌉ = 1 −δi,j and (T (k) N )i,j = 1 + δi,j . Moreover,
n− 1 −i−j ≤ n− 1 − 2q: when q = 0 (m ≤ k), n− 1 ≤ 2m ≤ 2k; when q = m−k,
n− 1 − 2(m−k) = 2k− 1n even ≤ 2k. Since also n− 1 −i−j ≥n− 1 − 2(m− 1) ≥ 1, every
center-cap pair satisfies 1 ≤n− 1 −i−j ≤ 2k, whence ⌈(n− 1 −i−j)/k⌉ = 1 + 1n−1−i−j>k =
2 − 1n−1−i−j≤k. Therefore
(−Eskew n )i,j = ( 2 − 1n−1−i−j≤k ) − (1 −δi,j ) = (1 + δi,j ) − 1n−1−i−j≤k.
For 0 ≤ i,j < mT , this equals (T (k) N )i,j − (T (k) N )i,N −1−j = ((T (k) N )−)i,j identically! Finally,
when n = 2m is even and i = m− 1 (with q ≤j ≤m− 1), we have n− 1 − (m− 1) −j =
m−j ≤m−q≤k, so 1n−1−i−j≤k = 1 and (−Eskew 2m )m−1,j = δm−1,j , proving (2)!
3

(b) Since det(Lout k ) = 1, taking determinants of (2) gives (−1)m det(D−(n,k)) = det((T (k) n−1)−),
proving (3). For divisibility, apply the Cantoni–Butler integer transformation U to T (k) N : when
N = 2mT is even, det(T (k) N ) = det((T (k) N )+) det((T (k) N )−); when N = 2mT + 1 is odd (center
diagonal entry 2), UT (k) N U T =
( 2T+ 2c 0
2cT 2 0
0 0 2T−
)
where factoring 2 from the first mT rows gives
22mT det(T (k) N ) = 2mT det ( T+ c 2cT 2 ) · 2mT det((T (k) N )−), so det(T (k) N ) = det ( T+ c 2cT 2 ) det((T (k) N )−)
with an exact integer quotient in both parities.
3 Half-Dimensional Centrosymmetric Cauchy–Binet Kernel Re-
duction
Fix k≥ 2, h := k− 1, and N ≥ 1. Define the rectangular window matrices LN ∈{0, 1}(N +h)×N
and UN ∈{0, 1}N ×(N +h) by
(LN )r,c := 10≤r−c≤h, (UN )i,r := δr,i + δr,i+h (0 ≤i,c<N, 0 ≤r<N + h).
Direct summation gives (UN LN )i,c = 10≤i−c≤h + 10≤i+h−c≤h = 2δi,c + 11≤|i−c|≤h = (T (k) N )i,c, so
T (k) N = UN LN identically! Moreover, both factors are centrosymmetric:
(LN )N +h−1−r, N −1−c = 10≤(N +h−1−r)−(N −1−c)≤h = 10≤r−c≤h = (LN )r,c,
and (UN )N −1−i, N +h−1−r = δr,i+h +δr,i = (UN )i,r, i.e., JN +hLN JN = LN and JN UN JN +h = UN .
Set m := ⌊N/2⌋, p := N mod 2 ∈ {0, 1}, mbig := ⌊(N + h)/2⌋, and d := mbig −m =
⌊(h + p)/2⌋. Define the k-periodic kernel ϕa : N →{−1, 0, 1} and h-antiperiodic kernel ψb :
N →{−1, 0, 1} (0 ≤a,b<d) by
ϕa(s) := δ(s mod k), a+1−p −δ(s mod k), k−1−a, (4)
ψb(s) := (−1)⌊s/h⌋
(
δ(s mod h), h−1−b − 1b≥p δ(s mod h), b−p
)
. (5)
Theorem 3.1 (Half-Dimensional Centrosymmetric Cauchy–Binet Reduction). For every k≥ 2
and every N ≥ 1 (m = ⌊N/2⌋, p = N mod 2, d = ⌊(h + p)/2⌋):
(a) Exact Skew Sector Factorization: Defining (UN )− ∈ Zm×mbig and (LN )− ∈ Zmbig ×m
by ((UN )−)i,r := (UN )i,r − (UN )i,N +h−1−r and ((LN )−)r,j := (LN )r,j − (LN )r,N −1−j , we
have (T (k) N )− = (UN )−(LN )− identically.
(b) Exact d×d Kernel Matrix Reduction: Define Mskew(N,k) ∈ Zd×d by
(
Mskew(N,k)
)
a,b := δa,b +
m−1∑
s=0
ϕa(s) ψb(s) (0 ≤a,b<d), (6)
with det(Mskew(N,k)) := 1 when d = 0 (k = 2, even N ). Then
det
((
T (k) N ) − ) = det ( Mskew(N,k) ) , null (( T (k) N ) − ) = null ( Mskew(N,k) ) . (7)
Proof. (a) Because JN UN JN +h = UN and JN +hLN JN = LN , any skew-symmetric vector v ∈
RN (JN v = −v) is mapped by LN into the skew-symmetric subspace of RN +h (JN +h(LN v) =
LN JN v = −LN v, which is zero at the middle coordinate when N + h is odd), and UN maps
that subspace back to the skew-symmetric subspace of RN . Expressing the restriction of T (k) N =
UN LN to the basis {ej −eN −1−j }0≤j<m via the basis {er −eN +h−1−r}0≤r<mbig gives (T (k) N )− =
(UN )−(LN )− identically.
(b) Partition (UN )− = [U1 U2] and (LN )− =
(L1
L2
)
into their leading m×m blocks (U1,L1)
and trailing d-column / d-row blocks (U2 ∈ Zm×d, L2 ∈ Zd×m).
4

• For 0 ≤ r,j < m: N − 1 − j ≥ N − m ≥ m > r, so (LN )r,N −1−j = 0 identically!
Hence (L1)r,j = 10≤r−j≤h is lower unitriangular (det L1 = +1), with exact Toeplitz inverse
(L−1 1 )j,c = 1j≥c, k|(j−c) − 1j≥c+1, k|(j−c−1) (since 1−z 1−zk = ∑ q≥0(zqk −zqk+1)).
• For 0 ≤ i,r < m: N + h− 1 −r ≥ N + h−m ≥ m + h > i + h, so (UN )i,N +h−1−r = 0
identically! Hence (U1)i,r = δr,i + δr,i+h is upper unitriangular (det U1 = +1), with exact
Toeplitz inverse (U −1 1 )c,i = (−1)(i−c)/h1i≥c, h|(i−c) (since 1 1+zh = ∑ q≥0(−1)qzqh).
Because U1,L1 ∈ SLm(Z), the Weinstein–Aronszajn identity yields
(T (k) N )− = U1(Im + U −1 1 U2L2L−1 1 )L1 =⇒ det ( (T (k) N )− ) = det ( Id + L2L−1 1 U −1 1 U2 ) ,
and likewise null((T (k) N )−) = null(Im + U −1 1 U2L2L−1 1 ) = null(Id + L2L−1 1 U −1 1 U2) (since Im + AB
and Id + BA have isomorphic kernels via x↦→Bx and y↦→−Ay).
It remains to compute (L2L−1 1 )a, m−1−s and (U −1 1 U2)m−1−s, b for 0 ≤s<m and 0 ≤a,b<d:
• For L2 (row r = m + a): (L2)a,j = 10≤m+a−j≤h − 10≤m+a−(N −1−j)≤h = 1m−(h−a)≤j≤m−1 −
1m−(a+1−p)≤j≤m−1 (noting N− 1 = 2m− 1 + p, so m + a− (N− 1 −j) = j− (m− 1 −a + p)
is ≥ 0 iff j ≥m− (a + 1 −p) and ≤h always since a<d =⇒ a + 1 −p≤h). Because L1
is the prefix window-sum operator, multiplying the suﬀix indicator 1m−t≤j≤m−1 (0 ≤t≤h)
on the right by L−1 1 telescopes cleanly: for c = m− 1 −s,
m−1∑
j=m−t
(L−1 1 )j,m−1−s =
s∑
u=0
1u≥s−t+1
(
δu mod k,0−δu mod k,1
)
= δs mod k, 0−δs mod k, t (1 ≤t≤h),
and 0 when t = 0 (which occurs only for a = 0,p = 1, where a + 1 −p = 0 so δs mod k,0 − 0 =
δs mod k,a+1−p still holds!). Subtracting t = a + 1 −p from t = h−a = k− 1 −a cancels
δs mod k,0 identically and yields (L2L−1 1 )a, m−1−s = δs mod k, a+1−p −δs mod k, k−1−a = ϕa(s)!
• For U2 (column r = m + b): (U2)i,b = δm+b, i+h −δN +h−1−m−b, i+h = δi, m−(h−b) −δi, m−(b+1−p)
(since m + b≥m>i, the δr,i terms vanish, and N + h− 1 −m−b−h = m− 1 + p−b lies in
[0,m− 1] iff b≥p). Multiplying on the left by (U −1 1 )m−1−s, i picks out i = m− 1 −s + qh with
sign (−1)q, i.e., m− 1 −s + qh = m− (h−b) ⇐⇒ s = (q + 1)h− 1 −b (sign (−1)q) minus
1b≥p times m− 1 −s + qh = m− (b + 1 −p) ⇐⇒ s = qh + (b−p) (sign (−1)q). Re-indexing
q = ⌊s/h⌋ gives (U −1 1 U2)m−1−s, b = (−1)⌊s/h⌋(δs mod h, h−1−b − 1b≥pδs mod h, b−p) = ψb(s)!
Summing over s = m− 1 −c ∈ {0,...,m− 1} establishes (Id + L2L−1 1 U −1 1 U2)a,b = δa,b +∑m−1
s=0 ϕa(s)ψb(s) = (Mskew(N,k))a,b, proving (7).
4 Universal Half-Period Matrix, Sign, and Period-Halving Laws
Because gcd(k,h) = gcd(k,k−1) = 1, the Chinese Remainder Theorem bijects s∈{0, 1,...,kh−
1} onto pairs (u,v) := (s mod k, s mod h) ∈{0,...,k− 1}×{0,...,h− 1}. Writing s = qh + v
(0 ≤q <k, 0 ≤v <h) and reducing modulo k (using h = k− 1 ≡−1 (mod k)) gives u≡v−q
(mod k), whence
q = ⌊s/h⌋ = (v−u) mod k =
{
v−u if u≤v,
k + v−u if u>v. (8)
This single formula yields universal half-period matrix laws for every k ≥ 2 and every n ≥ 2,
completely resolving Open Problem OP3 of [5].
Theorem 4.1 (Universal Half-Period Matrix, Sign, and Period-Halving Laws for All k ≥ 2).
Let k≥ 2, h := k− 1, Pk := k(k− 1), and Lk := 2k(k− 1).
5

0 2 4 6 8 10
Column index j ∈ {0, … , 11}
0
2
4
6
8
10 Row index i ∈ {0, … , 11}
(a) Exact Identification −Eskew 25 = (T(5) 24 ) −  (Thm. 2.1)
0 5 10 15 20 25
Half-order m = ⌊N/2⌋
−2
−1
0
1
2
Scalar determinant Mskew(N, k)
(b) Exact 1 × 1 Kernel Sums Mskew(N, k) (Thm. 3.1 & Cor. 5.2)
k = 3, p = 0 (d = 1, period 12, anti-per 6)
k = 3, p = 1 (d = 1, anti-per 6)
k = 4, p = 0 (odd n, d = 1, |M| ∈ {0, 1})
−2.0
−1.5
−1.0
−0.5
0.0
0.5
1.0
1.5
2.0
Figure 1: (a) Exact entrywise identification −Eskew 25 = (T (5) 24 )− (Theorem 2.1). (b) Exact 1 × 1
kernel sums Mskew(N,k) = 1 + ∑m−1 s=0 ϕ0(s)ψ0(s) for k = 3 (all n) and k = 4 (p = 0, odd
n), proving all skew determinants of D(P 3 n ) and odd-order D(P 4 n ) without matrix determinants
(Corollary 5.2).
(a) Odd k ≥ 3 Entrywise Half-Period Anti-Periodicity: Set d := (k− 1)/2. For every
N ≥ 1,
Mskew(N + Lk, k) = −Mskew(N,k) (9)
entry-by-entry. Consequently, for every odd k≥ 3 and every n≥ 2,
det
skew
(
D(P k n+Lk ) ) = (−1)(k−1)/2 det skew ( D(P k n ) ) , null ( D−(n + Lk,k) ) = null ( D−(n,k) ) .
(10)
In particular, the half-period sign (−1)(k−1)/2 is −1 for k ≡ 3 (mod 4) and +1 for k ≡ 1
(mod 4).
(b) Even k = 2r ≥ 2 Exact Half-Period Matrix Law and Period-Halving: Set p :=
N mod 2 ∈{0, 1}, d := r− 1 + p, εk := (−1)r(r+1)/2, and define ur ∈{−1, +1}r and
vr ∈ Zr by (ur)a := (−1)a (0 ≤a<r), (vr)0 := 1, and (vr)b := 2(−1)b (1 ≤b<r). Then
for every N ≥ 1 and every integer t≥ 0,
(
(−1)r+1Jd )−t Mskew(N + tPk, k) = Mskew(N,k) + pt·urvT r . (11)
Consequently, for every even k = 2r≥ 2, every n≥ 2, and every t≥ 0:
• Odd n≥ 3 (p = 0): detskew(D(P k n+tPk )) = εt k detskew(D(P k n )) and null(D−(n+tPk,k)) =
null(D−(n,k));
• Even n ≥ 2 (p = 1): εt k detskew(D(P k n+tPk )) = detskew(D(P k n )) + tγn is strictly aﬀine-
linear in t over the half-period Pk, where γn := (−1)n/2 det ( 0 −vT r ur Mskew (n−1,k) ) (by the
matrix determinant lemma for rank-1 updates).
Proof. Set m := ⌊N/2⌋, p := N mod 2, and Fa,b(m) := ∑m−1 s=0 ϕa(s)ψb(s) so Mskew(N,k) =
Id + F (m).
(a) Odd k = 2d + 1: Advancing N ↦→N + Lk preserves p and shifts m↦→m + Pk (Pk = kh
even). Since ϕa(s + kh) = ϕa(s) and ψb(s + kh) = (−1)kψb(s) = −ψb(s) (k odd), the product
ga,b(s) := ϕa(s)ψb(s) is strictly Pk-antiperiodic (ga,b(s + Pk) = −ga,b(s)), whence
Fa,b(m + Pk) =
Pk −1∑
s=0
ga,b(s) +
m−1∑
s=0
ga,b(s + Pk) = Fa,b(Pk) −Fa,b(m).
6

2 3 4 5 6 7 8 9 10 11 12
Path power k (blue: odd (−1)(k − 1)/2; red: even (−1)r(r + 1)/2)
−1
0
1
Half-period sign εk
(a) Universal Half-Period Sign εk (k = 2. . 12, Thm. 4.1)
0 1 2 3 4 5
Half-period shift t (step Pk = k(k − 1))
−5
0
5
10
15
20
25
Skew determinant
(b) Exact Period-Halving Linearity over Pk (Thm. 4.1(b))
k = 4 (ε4 = −1): detskew (8 + 12t) = (−1)t(t + 1)
k = 4 rectified: εt 4detskew (8 + 12t) = t + 1
k = 6 (ε6 = +1): detskew (14 + 30t) = 3 + 5t
Figure 2: (a) Universal half-period sign εk across k = 2..12 (Theorem 4.1): (−1)(k−1)/2 for
odd k (blue) and (−1)r(r+1)/2 for even k = 2r (red). (b) Exact period-halving linearity of
εt k detskew(D(P k n+tPk )) over Pk for k = 4 (ε4 = −1) and k = 6 (ε6 = +1).
By (8) and (4)–(5), Fa,b(Pk) evaluates to the exact four-term CRT sum over u∈{a+1−p, h−a}
and v ∈{h− 1 −b, b−p} (with the v = b−p terms omitted when p = 1,b = 0). By thm1_
odd_k_crt_half_period_universal (proved universally for all d≥ 1, p∈{0, 1}, 0 ≤a,b<d
in Lean 4.36.0), Fa,b(Pk) = −2δa,b identically! Hence
Mskew(N + Lk,k) = Id + (−2Id −F (m)) = −(Id + F (m)) = −Mskew(N,k),
proving (9). Taking determinants and nullities via Theorems 2.1 and 3.1 (using det(−Id) =
(−1)d = (−1)(k−1)/2 and noting Pk = k(k− 1) is even so (−1)m+Pk = (−1)m, verified in Lean
via thm3_sign_parities_and_yhalf_sum_universal) yields (10).
(b) Even k = 2r: Advancing N ↦→ N + Pk preserves p and shifts m ↦→ m + H where
H := Pk/2 = rh = r(2r− 1). Observe that H ≡r (mod 2r) (since 2r− 1 is odd), so for every
0 ≤a<d = r− 1 + p:
(a + 1 −p + r) mod 2r = 2r− 1 − (d− 1 −a), (2r− 1 −a + r) mod 2r = (d− 1 −a) + 1 −p,
implying ϕa(s + H) = −ϕd−1−a(s) identically! Simultaneously, ψb(s + H) = (−1)rψb(s) (as
H = rh), so ga,b(s + H) = (−1)r+1gd−1−a, b(s), i.e., F (m + H) = F (H) + (−1)r+1JdF (m). By
(8), s = qh + v lies in {0,...,rh− 1} if and only if 0 ≤ (v−u) mod 2r<r, reducing Id + F (H)
to the exact four-term CRT sum proved universally for all r ≥ 1, p ∈{0, 1}, 0 ≤ a,b < d in
Lean 4.36.0 via thm2_even_k_crt_half_period_universal:
Id + F (H) = (−1)r+1Jd + p·urvT r .
Adding (−1)r+1JdF (m) gives the t = 1 step Mskew(N + Pk,k) = (−1)r+1JdMskew(N,k) +
purvT r . When p = 1 (d = r), note that (Jrur)a = (ur)r−1−a = (−1)r−1−a = (−1)r−1(ur)a, so
(−1)r+1Jrur = (−1)2rur = +ur! Inducting on t and left-multiplying by ((−1)r+1Jd)−t (which
fixes ur) immediately yields (11).
Finally, take determinants of (11) and combine with Theorem 2.1(b): each shift n ↦→ n +
Pk multiplies (−1)⌊n/2⌋ by (−1)H = (−1)r and multiplies det(Mskew) by det((−1)r+1Jd) =
(−1)(r+1)d+⌊d/2⌋. By thm3_sign_parities_and_yhalf_sum_universal (proved in Lean 4.36.0
for all r≥ 1), both r + (r + 1)(r− 1) + ⌊(r− 1)/2⌋ (p = 0,d = r− 1) and r + (r + 1)r + ⌊r/2⌋
(p = 1,d = r) have the exact same parity as r(r + 1)/2, giving the unified sign εk = (−1)r(r+1)/2
and establishing both bullet claims.
7

Table 1: Exact half-period parameters and universal signs εk (Theorem 4.1, certified in Suite 3
of data/f80_exact_verification.json).
(a) Odd k ≥ 3: detskew (n + Lk ) = εk detskew (n) (b) Even k = 2r ≥ 2: εt k detskew (n + tPk )
k Lk d εk = (−1)d k r Pk d (p = 0/1) εk = (−1)r(r+1)/2
3 12 1 −1 2 1 2 0/1 −1
5 40 2 +1 4 2 12 1/2 −1
7 84 3 −1 6 3 30 2/3 +1
9 144 4 +1 8 4 56 3/4 +1
10 5 90 4/5 −1
12 6 132 5/6 −1
5 Odd-k Path-Laplacian Half-Period Core and 1 × 1 Scalar Laws
We conclude with two striking algebraic applications: the exact inverse structure of the odd-k
half-period Toeplitz core T (k) Pk (Pk = k(k− 1) = Lk/2), and the computer-free d = 1 scalar
classification of detskew(D(P 3 n )) and odd-order detskew(D(P 4 n )).
Theorem 5.1 (Odd-k Half-Period Path-Laplacian Core Theorem). Let k≥ 3 be odd, h := k−1
(even), and Pk := kh = Lk/2.
(a) Alternating-Block Solution: Define yhalf ∈{0, 1}Pk by (yhalf )bh+r := 1b even (0 ≤b<k,
0 ≤ r < h). Then T (k) Pk yhalf = k 1Pk , so assuming T (k) Pk is nonsingular (proved in (b)),
((T (k) Pk )−11Pk )[0..h−1] = 1 k 1h and 1T Pk (T (k) Pk )−11Pk = k2−1 2k .
(b) Determinant and Exact Inverse Corner: det(T (k) Pk ) = k, and both the top-left and
bottom-right h×h principal submatrices of (T (k) Pk )−1 equal
(
T (k) Pk )−1⏐⏐ [0..h−1, 0..h−1] = 2 ( Ih + Jh )−1 = 2Ih − 2 kJh. (12)
(c) Path-Laplacian Coupling Identity: Letting BPk −h+r, c := −1c≤r (0 ≤r,c < h) be the
banded corner coupling of [5], the Schur update BT (T (k) Pk )−1B on the leading h×h block
equals 2A−1 h , where Ah := tridiag(−1, 2,−1) ∈ Zh×h is the Dirichlet path Laplacian on h
vertices (det Ah = k).
Proof. (a) Write i = bh + r (0 ≤ b < k, 0 ≤ r < h). If b is even, block b contributes
h + 1 = k (counting (yhalf )i = 1 twice) while adjacent odd blocks b± 1 are identically 0, giving
(T (k) Pk yhalf )i = k. If b is odd (necessarily 1 ≤ b ≤ k− 2 since k is odd), block b is 0, block b− 1 contributes h−r ones ([bh− (h−r),bh− 1]), and block b + 1 contributes r + 1 ones
([(b + 1)h, (b + 1)h + r]), summing to (h−r) + (r + 1) = h + 1 = k. There are (k + 1)/2 even
blocks of length h = k− 1, giving 1T Pk yhalf = k2−1 2 (verified in Lean via thm3_sign_parities_
and_yhalf_sum_universal).
(b) Any vector u∈ CPk satisfying (T (k) Pk u)i = 0 on h≤ i < Pk extends uniquely backward
from uj = 0 (Pk ≤j <Pk + h) via the homogeneous recurrence ∑h ℓ=−h(1 + δℓ,0)ui+ℓ = 0, whose
characteristic polynomial pk(z) = zk −1 z−1 (zh + 1) has 2h simple roots of unity (since k is odd,
gcd(k, 2h) = 1, so no k-th root of unity is an h-th root of −1). Hence uj = u(+) j + u(−) j uniquely,
where u(+) j+k = u(+) j with ∑k−1 j=0 u(+) j = 0, and u(−) j+h = −u(−) j . Because Pk = kh with k odd,
uPk +r = u(+) r −u(−) r = 0 for 0 ≤ r < h, forcing u(+) r = u(−) r = 1 2 ur on 0 ≤ r < h. Evaluating
row r∈{0,...,h− 1} directly gives:
8

• ∑r+h j=0 (1 + δj,r)u(+) j = u(+) r + ∑r−1 j=0 u(+) j (since ∑r+k−1 j=r u(+) j = 0);
• ∑r+h j=0 (1 + δj,r)u(−) j = u(−) r + ∑h−1 j=r+1 u(−) j (since ∑r j=0 u(−) j + ∑r+h j=h u(−) j = 0).
Adding both equations using u(+) j = u(−) j = 1 2 uj (0 ≤j <h) yields
(T (k) Pk u)r = 1 2 ur + 1 2 h−1∑ j=0 uj = 1 2 ( (Ih + Jh) u[0..h−1] ) r (0 ≤r<h)!
In particular, T (k) Pk u = 0 =⇒ u[0..h−1] = 0 =⇒ u = 0, proving T (k) Pk is nonsingular, and setting
(T (k) Pk u)r = δr,c immediately gives (12) (and centrosymmetry gives the bottom-right corner).
To prove det(T (k) Pk ) = k completely from first principles, apply the Weinstein–Aronszajn
factorization T (k) Pk = UPk LPk = U1(IP + U −1 1 U2L2L−1 1 )L1 (analogous to Theorem 3.1(b) with-
out skew-symmetrization), giving det(T (k) Pk ) = det(Mfull(Pk,k)) where Mfull(Pk,k) ∈ Zh×h has
entries δa,b + ∑Pk −1 s=0 (δs mod k,0 −δs mod k,h−a)(−1)⌊s/h⌋δs mod h,h−1−b. Evaluating this two-term
sum by (8) (using h even and sgn(b<a) := +1 if b<a, −1 if b≥a) yields
(
Mfull(Pk,k)
)
a,b = δa,b − (−1)b + (−1)a+b sgn(b<a) (0 ≤a,b<h).
Applying the unimodular column operations Cb ← Cb + Cb+1 for b = 0, 1,...,h− 2 cancels
(−1)b + (−1)b+1 = 0 and leaves δa,b + δa,b+1 − 2δa,b+1 = δa,b −δa,b+1 in columns 0 ≤b≤h− 2,
while the last column b = h− 1 equals δa,h−1 + 2 · 1a even. Finally, replacing row h− 1 by
the sum of all h rows zeroes out columns 0 ≤ b ≤ h− 2 and sets the (h− 1,h− 1) entry to
1 + 2(h/2) = 1 + h = k, yielding a lower-triangular matrix with diagonal (1,..., 1,k) and hence
det(T (k) Pk ) = k.
(c) Since (BT )a,r = −1a≤r (0 ≤a,r<h), we have (BT B)a,b = h−max(a,b) and (BT 1h)a =
−(h−a), so ∆a,b := (BT (2Ih − 2 k Jh)B)a,b = 2(h− max(a,b)) − 2 k (h−a)(h−b). For the
Dirichlet path Laplacian Ah = tridiag(−1, 2,−1), the linear vector xa := h−a satisfies (Ahx)0 =
2h−(h−1) = k and (Ahx)a = 0 for 1 ≤a≤h−1 (so Ahx = ke0), while for fixed b∈{0,...,h−1}
the vector fa := h−max(a,b) satisfies (Ahf )a = δa,b +(h−b)δa,0 (taking fh := 0). Consequently,
(Ah∆)a,b = 2
(
δa,b + (h−b)δa,0
)
− 2 k (kδa,0)(h−b) = 2δa,b,
proving Ah∆ = 2Ih and hence BT (T (k) Pk )−1B = 2A−1 h .
Corollary 5.2 (Computer-Free 1 × 1 Scalar Classification of D−(P 3 n ) and Odd-Order D−(P 4 n )). (a)
For k = 3 and every n ≥ 2, d = 1 for both parities of N = n− 1, so detskew(D(P 3 n )) =
(−1)⌊n/2⌋( 1 + ∑⌊(n−1)/2⌋−1 s=0 ϕ0(s)ψ0(s) ) is a 1 × 1 anti-periodic sum of half-period 6 in m
(L3 = 12 in n), reproducing all skew determinants of [5, Theorem 5.1(a)] purely by hand.
(b) For k = 4 and every odd n = 2m + 1 ≥ 3 (N = 2m even, p = 0), d = 1 with ϕ0(s) =
δs mod 4,1 −δs mod 4,3 and ψ0(s) = (−1)⌊s/3⌋(δs mod 3,2 −δs mod 3,0), so the partial sum 1 +∑m−1
s=0 ϕ0(s)ψ0(s) cycles through (1, 1, 1, 0, 0,−1) on m = 1, 2, 3, 4, 5, 6 and negates every 6
steps, proving completely by hand that | detskew(D(P 4 2m+1))| = 0 if n≡ 9, 11 (mod 12) and
1 otherwise!
9

0 1 2 3 4 5
Index b ∈ {0, … , 5}
0
1
2
3
4
5 Index a ∈ {0, … , 5}
12/7 10/7 8/7 6/7 4/7 2/7
10/7 20/7 16/7 12/7 8/7 4/7
8/7 16/7 24/7 18/7 12/7 6/7
6/7 12/7 18/7 24/7 16/7 8/7
4/7 8/7 12/7 16/7 20/7 10/7
2/7 4/7 6/7 8/7 10/7 12/7
(a) BT(T(7) 42 )−1B = 2A−1 6  (Thm. 5.1)
0.0 2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0
Coordinate index j ∈ {0, … , 19} (5 blocks of length h = 4)
0.0
0.2
0.4
0.6
0.8
1.0
1.2(yhalf)j
∑yhalf = 12 = (52 − 1)/2
(b) Alternating-Block Vector yhalf (k = 5, T(5) 20 yhalf = 51, Thm. 5.1)
0.5
1.0
1.5
2.0
2.5
3.0
Figure 3: (a) Exact Path-Laplacian Green’s function BT (T (7) 42 )−1B = 2A−1 6 (Theorem 5.1(c)).
(b) Alternating-block integer solution yhalf of T (5) 20 yhalf = 5120 with sum 12 = (52 − 1)/2 (The-
orem 5.1(a)).
6 Formal Lean 4.36.0 Verification and Zero-Float Computational
Audit
(1) Strictly Constructive Lean 4.36.0 Core (src/lean/Toeplitz
SkewHalfPeriodCore.lean): Compiled standalone (Mathlib-free) under -Dwarning
AsError=true; exhaustive #print axioms auditing confirms zero Classical.choice,
zero sorryAx, and zero Lean.ofReduceBool across all four public theorems:
• thm1_odd_k_crt_half_period_universal: universal proof for all odd k = 2d + 1 (d≥
1), p∈{0, 1}, and 0 ≤a,b<d that the exact CRT evaluation of ∑k(k−1)−1 s=0 ϕa(s)ψb(s)
equals −2δa,b (axioms: [propext, Quot.sound]);
• thm2_even_k_crt_half_period_universal: universal proof for all even k = 2r (r≥ 1),
p∈{0, 1}, and 0 ≤a,b<r− 1 + p that Id + ∑r(2r−1)−1 s=0 ϕa(s)ψb(s) = (−1)r+1Jd + purvT r
(axioms: [propext, Quot.sound]);
• thm3_sign_parities_and_yhalf_sum_universal: universal proof that both even-k
half-period determinant sign exponents match r(r + 1)/2 (mod 2), k(k − 1) is even,
and 2 · ((d + 1) · 2d) = (2d + 1)2 − 1 (axioms: [propext, Quot.sound]);
• thm4_exact_toeplitz_skew_and_scalar_certificates: kernel-decided (0 axioms!)
entrywise certificates of (2) across k ∈ {2, 3, 4, 5} (both n < 2k and n ≥ 2k) and
1 × 1 scalar kernel evaluations for P 3 n and odd-order P 4 n .
Scope note: The entrywise matrix congruences (Theorem 2.1), Weinstein–Aronszajn re-
duction (Theorem 3.1), and half-period recurrence/corner proof (Theorem 5.1) are proved
analytically in Sections 2–5; Lean formally certifies the two universal CRT matrix evalua-
tions, sign-parity/sum identities, and finite matrix/scalar certificates.
(2) Zero-Float Exact-Rational Python Suite (src/python/verify_toeplitz_skew_
half_period.py): Self-audited via ast (AST_FLOATS=0, AST_DIVS=0), writing data/f80_
exact_verification.json:
• Suite 1 (144+102 checks): Entrywise verification of (2) across k∈{2,..., 7}, 2 ≤n≤ 25,
and exact divisibility det(T (k) n−1) = det(T int + ) det((T (k) n−1)−) across 2 ≤n≤ 18;
10

• Suite 2 (96 + 144 checks): Exact verification of (T (k) N )− = (UN )−(LN )− and
det(Mskew(N,k)) = det((T (k) N )−) across k∈{2,..., 7}, 1 ≤N ≤ 24;
• Suite 3 (48 + 72 checks): Exact verification of (9)–(10) for odd k∈{3, 5, 7, 9} and (11)
for even k∈{2, 4, 6, 8, 10, 12};
• Suite 4 (3 + 74 checks): Exact verification of Theorem 5.1 for k ∈{3, 5, 7} (including
Ah(BT (T (k) Pk )−1B) = 2Ih) and Corollary 5.2 across 2 ≤n≤ 50 (k = 3) and odd 3 ≤n≤ 51 (k = 4).
7 Open Problems
OP1. Half-Dimensional Reduction for the Symmetric Sector D+(n,k): Theorem 2.1
identifies −Eskew n with (T (k) n−1)− (zero all-ones border). Derive an analogous half-dimensional
Cauchy–Binet kernel matrix Msym(N,k) for the rank-1-bordered symmetric sector Esym n
to obtain complete half-period laws for detsym(D(P k n )) across all k≥ 2.
OP2. Smith Normal Form Equivalence Between D−(n,k) and Mskew(n− 1,k): Since
U1,L1 ∈ SLm(Z) in Theorem 3.1(b), (T (k) N )− = U1(Im + U −1 1 U2L2L−1 1 )L1 has the exact
same non-unit Smith normal form as the tiny d×d matrix Mskew(N,k)! Use this d×d
SNF collapse to classify SNF(D−(n,k)) for k = 5, 6, 7 and lift it to SNF(D(P 4 n )).
Data Availability and Reproducibility Statement
All formal proofs (src/lean/ToeplitzSkewHalfPeriodCore.lean), zero-float verification code
(src/python/verify_toeplitz_skew_half_period.py), exact certificate data (data/f80_
exact_verification.json), and figure-generation code (src/python/generate_figures.py)
are archived verbatim inside AIRR Record ARR-2026-6QFB9P2CKV8E8VCA under open licenses
(CC-BY-4.0 for manuscript, CC0-1.0 for data, MIT for software).
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Antonio Cantoni and Paul Butler. Eigenvalues and eigenvectors of symmetric centrosym-
metric matrices. Linear Algebra and its Applications, 13(3):275–288, 1976.
[4] Lluis Eriksson. Universal cauchy–binet toeplitz reduction, odd-k unimodular periodicity,
alternating-comb nullity pyramids, and cyclic smith normal form of k-path distance matrices
d(pk n). AIRR.SCIENCE Record ARR-2026-7330ZWVEDQ82W8A1 (v1), 2026.
[5] Lluis Eriksson. Universal centrosymmetric splitting of k-path distance matrices d(pk n):
Odd-k skew periodicity, even-k rank-1 linear factorization, universal odd-n skew con-
stancy, and complete sector classifications for p3 n and p4 n. AIRR.SCIENCE Record
ARR-2026-0FK4BW0Z539AMAWY (v1), 2026.
[6] Ronald L. Graham and László Lovász. Distance matrix polynomials of trees. Advances in
Mathematics, 29(1):60–88, 1978.
[7] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching.
Bell System Technical Journal, 50(8):2495–2519, 1971.
11

[8] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
12
