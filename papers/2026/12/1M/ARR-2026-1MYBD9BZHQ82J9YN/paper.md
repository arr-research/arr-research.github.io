# Exact Even-k Bordered Sylvester Congruence, Rank-1 h x h Kernel Shifts, and Arithmetic Classification of Sporadic Nullities of k-Path Distance Matrices D(P_n^k)

- **AIRR ID:** `ARR-2026-1MYBD9BZHQ82J9YN` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We advance the spectral inertia and singularity theory of k-path distance matrices D(P_n^k) (k >= 2, n >= 2, h := k - 1) by resolving major components of the two open problems left by Eriksson (ARR-2026-4774FZYGYV8RYR5C): uniform even-k remainder inertia stability and the classification of sporadic nullities (det T_{n-1}^{(k)} != 0 with 1^T (T_{n-1}^{(k)})^{-1} 1 = 0). First, via the k x k unimodular kernel M_full^{uni}(N, k), we prove that for every even k >= 2 (P_k := kh), the leading h x h block undergoes the exact rank-1 period shift M_h(t P_k + r, k) = M_h(r, k) + 2t w_L beta^T, yielding det T_{t P_k}^{(k)} = tk + 1 and q(r) := w_r^T (T_r^{(k)})^{-1} w_r = k/2 - beta^T M_h(r, k)^{-1} w_L. Using the explicit integer ramp (y^{(q)})_i = (-1)^i (q - floor(i/h)) and left eigenvector beta^T M_h(qh, k) = (q + 1) beta^T, we prove analytically for all even k >= 2 and all q >= 1 (including singular T_{qh}^{(k)}) that w_{qh} perp ker T_{qh}^{(k)}, w_{qh}^T (T_{qh}^{(k)})^+ w_{qh} = kq/(2(q+1)) < k/2, and In(T_{qh}^{(k)} - lambda w_{qh} w_{qh}^T) = In(T_{qh}^{(k)}) on [0, 2/k]; centrosymmetry fixes the parity component at k/4 for all r >= 2h, and exact-Q verification certifies 1/2 <= q(r) <= (k-1)/2 < k/2 across all nonsingular r in {1, ..., P_k - 1} for all even k <= 22. Second, we prove the exact rank-2 full-kernel shift M_full^{uni}(t P_k + r, k) = M_full^{uni}(r, k) + t Delta_k, exhibit an explicit integer solution T_{P_k}^{(k)} u_1 = (k + 1) 1_{P_k}, and derive by Sherman-Morrison induction the exact even-k bordered Sylvester congruence for -D(P_{t P_k + r + 1}^k) together with exact linear (odd k) and quadratic (even k) period determinant laws. Third, we prove the Zero-Padding Twin Law and construct via exact Toeplitz-inverse factorizations L_h(d)^{-1} M_h(r, k) and closed-form period-2d kernel vectors three universal divisor-indexed infinite families of sporadic nullities: odd-k twins r = (d - 1)h (det T_r = +1) and r = (d - 1)h - 2 (det T_r = -1) for every odd divisor d >= 3 of h, and even-k roots r = (d - 1)k (det T_r = +1) for every odd divisor d >= 3 of k. Finally, an exact-Q Bareiss audit across 12,404 full-period residues (k = 3..24 and even k = 26..36) certifies gamma(k, r) >= 0 everywhere and matches all 43 sporadic nullities bijectively with these three proved branches plus the negative-determinant (k + 4)-divisor family r = (d - 1)(k - 4) + 2. Scalar cores are formalized constructively in standalone Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and 677 exact checks pass with zero floating-point arithmetic.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Even-k Bordered Sylvester Congruence,
Rank-1 h × h Kernel Shifts, and Arithmetic
Classiﬁcation of Sporadic Nullities of k-Path
Distance Matrices D(P k n )
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
2 December 2026
Abstract
We advance the spectral inertia and singularity theory of k-path distance matrices D(P k n )
(k ≥ 2, n ≥ 2, h := k − 1) by resolving major components of the two open problems left
by Eriksson [3]: uniform even-k remainder inertia stability and the classiﬁcation of spo-
radic nullities (det T (k) n−1 ̸= 0 with 1T n−1(T (k) n−1)−11n−1 = 0). First, via the k × k unimodular
kernel M uni full (N, k) of [4, 3], we prove that for every even k ≥ 2 (Pk := kh), the leading
h × h block undergoes the exact rank-1 period shift Mh(tPk + r, k) = Mh(r, k) + 2t wLβT
(wL = ∑ 2|j ej , β = ∑h−1 j=0 (−1)j ej ), immediately yielding det T (k) tPk = tk + 1 and the ex-
act h × h identity q(r) := wT r (T (k) r )−1wr = k 2 − βT Mh(r, k)−1wL. Using the explicit
integer ramp (y(q))i = (−1)i(q − ⌊i/h⌋) and left eigenvector βT Mh(qh, k) = (q + 1)βT ,
we prove analytically for all even k ≥ 2 and all q ≥ 1 (including singular T (k) qh ) that
wqh ⊥ ker T (k) qh , wT qh(T (k) qh )+wqh = kq 2(q+1) < k 2 , and In(T (k) qh − λwqhwT qh) = In(T (k) qh ) on
[0, 2/k]; centrosymmetry T (k) r z = wr + (−1)r−1Jr wr further ﬁxes the parity component at
k/4 for all r ≥ 2h, and exact-Q veriﬁcation certiﬁes 1 2 ≤ q(r) ≤ k−1 2 < k 2 across all nonsingu-
lar r ∈ {1, . . . , Pk −1} for all even k ≤ 22. Second, we prove the exact rank-2 full-kernel shift
M uni full (tPk + r, k) = M uni full (r, k) + t∆k, exhibit an explicit integer solution T (k) Pk u1 = (k + 1)1Pk ,
and derive by Sherman–Morrison induction the exact even-k bordered Sylvester congruence
−D(P k tPk +r+1) ∼ T (k) tPk ⊕ [ B(k) r − 2t tk+1 ( wr −1/2 )( wr −1/2 )T − ht 2 er+1eT r+1 ] ,
together with exact linear (odd k) and quadratic (even k) period determinant laws for
− det B(k) tP +r / det T (k) r . Third, we prove the Zero-Padding Twin Law and construct via exact
Toeplitz-inverse factorizations L−1 h Mh(r, k) and closed-form period-2d kernel vectors three
universal divisor-indexed inﬁnite families of sporadic nullities: for odd k ≥ 7 and every odd
divisor d ≥ 3 of h = k − 1, both r = (d − 1)h (det Tr = +1) and its twin r = (d − 1)h − 2
(det Tr = −1 via the universal constant matrix I2 − C =
( 0 −1
−1 −1
)
); and for even k ≥ 6 and
every odd divisor d ≥ 3 of k, r = (d − 1)k (det Tr = +1). Finally, an exact-Q Bareiss audit
across 12,404 full-period residues (k = 3, . . . , 24 and even k = 26, . . . , 36) certiﬁes γ(k, r) =
1T r (T (k) r )−11r ≥ 0 everywhere with zero exceptions and matches all 43 sporadic nullities
bijectively with these three proved branches plus the negative-determinant (k + 4)-divisor
family r = (d − 1)(k − 4) + 2 (d | (k + 4) odd, (k + 4)/d ≥ 4). All scalar algebraic cores are
formalized constructively in standalone Lean 4.36.0 (zero Mathlib, zero Classical.choice),
and all 677 exact matrix/kernel checks pass with zero ﬂoating-point arithmetic.
1
AIRR.SCIENCE  ·  ARR-2026-1MYBD9BZHQ82J9YN v1  [Mathematics]  2 Dec 2026

1 Introduction
For integers k ≥ 2 and n ≥ 2, the k-th power P k n of the path graph Pn has distance matrix
D(P k n ) ∈ Zn×n with entries D(P k n )i,j = ⌈|i − j|/k⌉ (0 ≤ i, j < n). Classical distance-matrix
inertia theory originates in the Graham–Pollak theorem [6] for trees (n+(D(T )) = 1, n0(D(T )) =
0, n−(D(T )) = n − 1; see the survey [1]), while k = 2 linear 2-trees were analyzed in [2]. Letting
N := n − 1 and h := k − 1, Eriksson [4, 5, 3] established the exact SLn(Z) symmetric congruence
−P (k) n D(P k n ) ( P (k) n )T = B(k) N :=
(
T (k) N −1N
−1T N 0
)
, (1)
where T (k) N ∈ ZN ×N is the symmetric banded Toeplitz matrix (T (k) N )i,j = 2δi,j + 11≤|i−j|≤h,
together with the exact k × k unimodular kernel reduction
det(B(k) N ) = det ( M uni full (N, k) ) , det(T (k) N ) = det ( Mh(N, k) ) , (2)
preserving kernel dimensions as well. Here M uni full (N, k) := diag(Ih, 0) + ∑N −1 s=0 usvT s ∈ Zk×k with
us, vs ∈ Zk deﬁned by
us :=
{∑h−1
i=0 ei − eh, k | s,
−eh−(s mod k), k ∤ s, vs := (−1)⌊s/h⌋eh−1−(s mod h) + 12|⌊s/h⌋ eh, (3)
and Mh(N, k) ∈ Zh×h is the leading h × h principal submatrix of M uni full (N, k) [3, Prop. A.1].
In [3], this congruence yielded the universal Graham–Pollak boundary nGP(k) = k + 2 for
k ≥ 9, periodic Sylvester congruences over Lk := 2kh (odd k) and Pk := kh (even k), exact
periodic negative inertias n−(T (k) Lk ) = (k−1)2/2 and n−(T (k) Pk ) = k(k−2)/4, the rational positive-
inertia density ρ+(k) → 1/4, and the Border-Schur Jump Law n+(D(P k n )) − n−(T (k) N ) ∈ {0, 1}.
Two fundamental open problems remained:
1. Even-k Remainder Inertia Stability: For even k ≥ 4, T (k) tPk +r ∼ T (k) tPk ⊕(T (k) r − 2t tk+1 wrwT r ),
where (wr)i := 1i<h, 2|i. Why does n−(T (k) r − λwrwT r ) = n−(T (k) r ) persist on λ ∈ [0, 2/k),
and what is the analogous bordered congruence for −D(P k tPk +r+1)?
2. Classiﬁcation of Sporadic Nullities: Which pairs (k, n) have nonsingular T (k) n−1 yet sin-
gular D(P k n ) (equivalently γ(k, r) := 1T r (T (k) r )−11r = 0, r = n − 1)?
The present paper makes decisive analytic and computational progress on both problems:
• Even-k Rank-1 h × h Kernel Shift & All-q Stability (Theorem 2.1): We prove
Mh(tPk + r, k) = Mh(r, k) + 2t wLβT for all even k ≥ 2, reducing the remainder quadratic
form to q(r) = k 2 − βT Mh(r, k)−1wL. We prove analytically for all even k ≥ 2 and all
q ≥ 1 (including singular T (k) qh ) that wqh ⊥ ker T (k) qh and In(T (k) qh − λwqhwT qh) = In(T (k) qh )
on [0, 2/k], isolate the universal centrosymmetric parity ﬂoor k/4 for all r ≥ 2h, and certify
1
2 ≤ q(r) ≤ k−1 2 < k 2 across all even k ≤ 22 via exact-Q arithmetic (tight at r = 1, Pk −2h+1,
and Pk − 1).
• Exact Even-k Bordered Sylvester Congruence & Polynomial Period Laws (The-
orem 2.3): We prove the rank-2 shift M uni full (tPk + r, k) = M uni full (r, k) + t∆k, construct the ex-
plicit integer preimage T (k) Pk u1 = (k + 1)1Pk , prove ET R T −1 tPk 1tPk = t tk+1 wL and 1T tPk T −1 tPk 1tPk =
kt(ht+1)
2(tk+1) for all t ≥ 1, and obtain the exact bordered congruence for −D(P k tPk +r+1) together
with exact linear (odd k) and quadratic (even k) period laws for − det B(k) tP +r/ det T (k) r .
2

• Zero-Padding Twin Law & Divisor-Indexed Sporadic Nullity Families (Theo-
rems 3.1–3.2): We prove analytically that odd divisors d ≥ 3 generate three inﬁnite fam-
ilies of sporadic nullities—odd-k twins r = (d − 1)h (det Tr = +1) and r = (d − 1)h − 2
(det Tr = −1) whenever d | h, and even-k positive roots r = (d − 1)k (det Tr = +1) whenever
d | k—via explicit lower-triangular Toeplitz inverses L−1 h and period-2d kernel vectors.
• Full-Period Exact-Q Atlas & Non-Negativity Discovery (Proposition 3.3): Across
12,404 full-period residues (k = 3, . . . , 24 and even k = 26, . . . , 36), γ(k, r) ≥ 0 holds with
zero exceptions, and all 43 sporadic nullities match bijectively with the three proved branches
plus the negative-determinant (k + 4)-divisor family r = (d − 1)(k − 4) + 2 (d | (k + 4) odd,
(k + 4)/d ≥ 4).
2 Even-k Kernel Shifts, All-q Ramp Stability, and Bordered
Sylvester Congruence
Throughout this section, let k ≥ 2 be even, so h := k − 1 is odd and Pk := kh is even. Deﬁne
wL, β ∈ Zh by
(wL)j := 12|j (0 ≤ j < h), βj := (−1)j (0 ≤ j < h),
so βT wL = (h + 1)/2 = k/2. For any r ≥ 1, let wr ∈ Zr be (wr)i := 1i<h, 2|i, and let Jr ∈ Zr×r
denote the reversal matrix (Jr)i,j = δi+j,r−1.
Theorem 2.1 (Even-k Rank-1 h × h Kernel Shift, All-q Ramp Stability, and Parity Floor). Let
k ≥ 2 be even (h := k − 1, Pk := kh).
(a) Exact Rank-1 Period Shift: For all integers t ≥ 0 and r ≥ 0,
Mh(tPk + r, k) = Mh(r, k) + 2t wLβT . (4)
(b) Exact h × h Formula for q(r): One has det T (k) tPk = tk + 1 for all t ≥ 1 (and at t = 0
under the empty-matrix convention det T (k) 0 = 1). Moreover, whenever T (k) r (r ≥ 1) is
nonsingular, q(r) := wT r (T (k) r )−1wr satisﬁes
q(r) = k 2 − βT Mh(r, k)−1wL, det T (k) tPk +r = det T (k) r · ( 1 + 2t βT Mh(r, k)−1wL ) . (5)
(c) Universal All-q Multiples-of-h Stability: For every integer q ≥ 1, the integer vector
(y(q))i := (−1)i(q − ⌊i/h⌋) (0 ≤ i < qh) satisﬁes T (k) qh y(q) = (q + 1)wqh, and βT Mh(qh, k) =
(q + 1)βT . Consequently, for every q ≥ 1 (whether T (k) qh is nonsingular or singular),
wqh ⊥ ker T (k) qh , wT qh ( T (k) qh )+wqh = kq 2(q + 1) < k 2 , In ( T (k) qh −λwqhwT qh ) = In ( T (k) qh )
(6)
for all λ ∈ [0, 2/k], where (·)+ denotes the Moore–Penrose pseudoinverse.
(d) Centrosymmetric Parity Floor: For every r ≥ 2h, the alternating vector z ∈ Zr (zi :=
(−1)i) satisﬁes T (k) r z = wr + (−1)r−1Jrwr. Decomposing wr = wpar r + wopp r with wpar r :=
1
2 (wr + (−1)r−1Jrwr) yields wpar r ∈ im T (k) r , wr ⊥ ker(−1)r−1 (T (k) r ) (the Jr-eigenspace of
eigenvalue (−1)r−1 in ker T (k) r ), and (wpar r )T (T (k) r )+wpar r = k/4 identically.
3

Proof. (a) Write ˜us, ˜vs ∈ Zh for the ﬁrst h coordinates of us, vs in (3). Since ˜us has period k
and ˜vs = (−1)⌊s/h⌋eh−1−(s mod h) has period 2h (and 2h | kh = Pk as k is even), each block
of Pk consecutive indices contributes the same sum Sk := ∑Pk −1 s=0 ˜us ˜vT s . Because h is odd,
s = h⌊s/h⌋ + (s mod h) ≡ ⌊s/h⌋ + (s mod h) (mod 2), whence (−1)⌊s/h⌋ = (−1)s(−1)s mod h.
Because k is even, (−1)s = (−1)s mod k. Since gcd(k, h) = 1, (s mod k, s mod h) runs bijectively
over Zk × Zh as s runs over {0, . . . , kh − 1}, so Sk factors completely:
Sk =
(k−1∑
a=0
(−1)a ˜ua
)(h−1∑
b=0
(−1)beh−1−b
)T
.
For each 0 ≤ j < h, the j-th entry of the left factor is 1 − (−1)h−j = 1 + (−1)j = 2(wL)j (as h is
odd), while setting j = h−1−b (with h−1 even) identiﬁes the right factor as ∑h−1 j=0 (−1)j ej = β.
Thus Sk = 2wLβT , and summing t periods yields (4).
(b) Setting r = 0 in (4) gives Mh(tPk, k) = Ih + 2t wLβT , whose determinant by the Matrix
Determinant Lemma [8] is 1 + 2t βT wL = 1 + 2t(k/2) = tk + 1, giving det T (k) tPk = tk + 1 by (2).
For nonsingular T (k) r , Mh(r, k) is invertible by (2), so (4) gives det T (k) tPk +r = det Mh(r, k) ·
(1 + 2t βT Mh(r, k)−1wL). On the other hand, [3, Thm. 3.1(b)] gives T (k) tPk +r ∼ T (k) tPk ⊕ (T (k) r − 2t
tk+1 wrwT r ) (via unit-determinant block elimination), whence
det T (k) tPk +r = (tk + 1) det T (k) r
(
1 − 2t tk + 1 q(r) ) = det T (k) r · ( 1 + t(k − 2q(r)) ) .
Equating the coeﬃcients of t yields k − 2q(r) = 2βT Mh(r, k)−1wL, which is (5).
(c) For any s ≥ 0, βT ˜us = ∑h−1 j=0 (−1)j = 1 = (−1)0 when k | s, and βT ˜us = −(−1)h−(s mod k) =
(−1)s mod k = (−1)s when k ∤ s. Thus βT ˜us = (−1)s for all s ≥ 0, so
βT Mh(r, k) = βT +
r−1∑
s=0
(−1)s(−1)⌊s/h⌋eT h−1−(s mod h) = βT +
r−1∑
s=0
(−1)h−1−(s mod h)eT h−1−(s mod h).
When r = qh, each residue b = s mod h ∈ {0, . . . , h − 1} occurs exactly q times, giving
βT Mh(qh, k) = (q + 1)βT . Independently, for 0 ≤ i < qh, write i = mh + c (0 ≤ m < q,
0 ≤ c < h) and evaluate (T (k) qh y(q))i = y(q) i + ∑min(qh−1,i+h) j=max(0,i−h) y(q) j . In each contiguous block
ph ≤ j < (p + 1)h, the coeﬃcient (q − p) is constant and h is odd, so pairing adjacent terms of
opposite sign evaluates the partial alternating sums explicitly:
• If q = 1 (r = h, 0 ≤ i < h): the window [0, h − 1] covers block 0 alone (weight 1, full sum∑h−1
j=0 (−1)j = 1 since h is odd), so (T (k) h y(1))i = (−1)i + 1 = 2(wh)i = (q + 1)(wh)i.
• If q ≥ 2 and m = 0 (0 ≤ i < h): the window [0, i + h] covers block 0 (weight q, sum 1) and
indices h, . . . , h + i of block 1 (weight q − 1, sum ∑h+i j=h(−1)j = −1 if 2 | i and 0 if 2 ∤ i).
Adding y(q) i = (−1)iq yields q + q − (q − 1) = q + 1 for even i and −q + q + 0 = 0 for odd i,
i.e., (q + 1)(wqh)i.
• If q ≥ 3 and 1 ≤ m ≤ q − 2: the window [i − h, i + h] splits into [i − h, mh − 1] (block m − 1,
weight q − m + 1, length h − c), block m (weight q − m, full sum (−1)mh = (−1)m), and
[mh + h, i + h] (block m + 1, weight q − m − 1, length c + 1). Since h is odd, both h − c
and c + 1 are even when c is odd (making both partial alternating sums 0), whereas when c
is even both lengths are odd and their starting indices i − h and mh + h have parity i + 1
(since i − h ≡ i + 1 (mod 2) and mh + h ≡ i − c + h ≡ i + 1 (mod 2)), making both partial
alternating sums equal to −(−1)i12|c. Combining all four terms gives
(−1)i(q − m) + (−1)i−c(q − m) − (−1)i12|c ( (q − m + 1) + (q − m − 1) ) = 0
identically for both parities of c (when c is odd, (−1)i−c = −(−1)i cancels the ﬁrst term;
when c is even, (−1)i−c = (−1)i yields 2(−1)i(q − m) − 2(−1)i(q − m) = 0).
4

0.0 0.2 0.4 0.6 0.8 1.0
Normalized residue r/Pk
0.0
0.2
0.4
0.6
0.8
1.0
Normalized quadratic form q(r)/(k/2)
(a) Remainder form q(r) strictly below k/2
k = 4 (Pk = 12)
k = 6 (Pk = 30)
k = 8 (Pk = 56)
k = 10 (Pk = 90)
Critical barrier q(r) = k/2
2 4 6 8 10 12 14 16 18 20 22
Even bandwidth k
0
2
4
6
8
10
Stability margin k/2 − q(r) = βTMh(r, k)−1wL
(b) Exact stability margin across even k = 2, … , 22
maxr (k/2 − q(r)) = (k − 1)/2 (r = 1)
minr (k/2 − q(r)) = 1/2 (r = Pk − 2h + 1, Pk − 1)
Centrosymmetric parity floor k/4 (q = 1)
Figure 1: Theorem 2.1 and Remark 2.2: (a) normalized remainder quadratic form q(r)/(k/2)
across full periods for k = 4, 6, 8, 10, remaining strictly below the critical barrier 1; (b) exact
stability margin k/2 − q(r) = βT Mh(r, k)−1wL ∈ [1/2, (k − 1)/2] across all even k = 2, . . . , 22.
• If q ≥ 2 and m = q −1 ((q −1)h ≤ i < qh): the window [i−h, qh−1] covers [i−h, (q −1)h−1]
(block q−2, weight 2, sum −(−1)i12|c) and block q−1 (weight 1, full sum (−1)q−1 = (−1)i−c).
Adding y(q) i = (−1)i gives (−1)i + (−1)i−c − 2(−1)i12|c = 0 for both parities of c.
Hence T (k) qh y(q) = (q + 1)wqh, proving wqh ∈ im T (k) qh = (ker T (k) qh )⊥. Because T (k) qh is symmet-
ric, the pseudoinverse quadratic form equals wT qh(T (k) qh )+wqh = 1 q+1 wT qhy(q) = 1 q+1 ∑k/2−1 j=0 q =
kq
2(q+1) < k 2 . On the orthogonal splitting Rqh = ker T (k) qh ⊕ im T (k) qh , the matrix T (k) qh − λwqhwT qh
acts as 0 on ker T (k) qh and as A(λ) := T (k) qh |im − λwqhwT qh on im T (k) qh . For all λ ∈ [0, 2/k],
det A(λ) = det(T (k) qh |im) · (1 − λ kq 2(q+1) ) ̸= 0 (as 1 − λ kq 2(q+1) ≥ 1 q+1 > 0). By continuity of
eigenvalues on [0, 2/k], no eigenvalue of A(λ) crosses 0, proving (6).
(d) For r ≥ 2h and zj = (−1)j : on interior indices h ≤ i ≤ r − 1 − h, ∑i+h j=i−h(−1)j =
(−1)i−h = −(−1)i, cancelling zi = (−1)i. On left boundary indices 0 ≤ i < h, ∑i+h j=0(−1)j = 12∤i,
so (T (k) r z)i = (−1)i + 12∤i = 12|i = (wr)i. By reversal JrT (k) r Jr = T (k) r and Jrz = (−1)r−1z, the
right boundary gives (−1)r−1Jrwr, proving T (k) r z = 2wpar r . Therefore wpar r ∈ im T (k) r , so for any
v ∈ ker T (k) r with Jrv = (−1)r−1v we have 0 = (wpar r )T v = wT r v. Finally, (wpar r )T (T (k) r )+wpar r =
1
4 (2wpar r )T z = 1 4 (wT r z + (−1)r−1wT r Jrz) = 1 4 ( k 2 + k 2 ) = k 4 .
Remark 2.2 (Exact-Q Remainder Stability Margin for Even k = 2, . . . , 22). Theorem 2.1(b) en-
ables O(k3) exact-Q evaluation of q(r) = k 2 − βT Mh(r, k)−1wL without forming N × N matrices.
Suite 1 of our zero-ﬂoat veriﬁcation script certiﬁes that across all even k ∈ {2, 4, . . . , 22} and
all nonsingular r ∈ {1, . . . , Pk − 1},
1
2 ≤ q(r) ≤ k − 1 2 < k 2 , equivalently 1 2 ≤ βT Mh(r, k)−1wL ≤ k − 1 2 ,
with the upper bound q(r) = (k − 1)/2 achieved tightly at r = Pk − 2h + 1 = (k − 2)h + 1 and
r = Pk − 1, and the lower bound q(1) = 1/2 at r = 1 (Figure 1). Furthermore, for all singular
r ∈ {1, . . . , Pk − 1} with k ∈ {4, 6, 8, 10, 12}, both β ⊥ ker Mh(r, k) and wL ⊥ ker Mh(r, k)T
hold with zero exceptions. Proving q(r) ≤ (k − 1)/2 analytically for non-multiples of h across
all even k > 22 remains Open Problem 1.
We now derive the full bordered Sylvester congruence for even k and the exact polynomial
period laws for det B(k) tP +r across both parities. Let ER ∈ ZtPk ×h denote the right-boundary
coupling block whose bottom h rows are lower-triangular ones: (ER)tPk −h+a,b = 1a≥b (0 ≤
5

a, b < h), so that T (k) tPk +r has oﬀ-diagonal block EtPk ,r = [ER 0] (or the ﬁrst r columns of ER
when r < h).
Theorem 2.3 (Exact Even-k Bordered Sylvester Congruence, Rank-2 Kernel Shift, and Poly-
nomial Period Laws). Let k ≥ 2 be even (h := k − 1, Pk := kh).
(a) Exact Rank-2 Full-Kernel Shift: For all integers t ≥ 0 and r ≥ 0,
M uni full (tPk+r, k) = M uni full (r, k)+t ∆k, ∆k :=
(
2wLβT wL
−βT −k/2
)
=
(
2wL
−1
)(
βT 1 2
)
− h 2 eheT h .
(7)
(b) Explicit Integer Preimage & All-t Bordered Schur Identities: Deﬁne u1 ∈ ZPk by
(u1)i :=
{
(−1)i( 1 + ⌊i/k⌋ ) , ⌊i/h⌋ = ⌊i/k⌋,
(−1)i+1( k − ⌊i/h⌋ ) , ⌊i/h⌋ > ⌊i/k⌋ (0 ≤ i < Pk). (8)
Then T (k) Pk u1 = (k + 1)1Pk . Consequently, for every integer t ≥ 1,
ET R ( T (k) tPk )−11tPk = t tk + 1 wL, 1T tPk ( T (k) tPk )−11tPk = kt(ht + 1) 2(tk + 1) . (9)
(c) Exact Even-k Bordered Sylvester Congruence: For all integers t ≥ 1 and r ≥ 1,
−D
(
P k tPk +r+1 ) ∼ T (k) tPk ⊕
[
B(k) r − 2t tk + 1
(
wr
−1/2
)(
wT r −1/2 ) − ht 2 er+1eT r+1 ] . (10)
(d) Exact Linear and Quadratic Determinant Period Laws: Whenever r ≥ 1 and T (k) r
is nonsingular, set γ(r) := 1T r (T (k) r )−11r, α(r) := wT r (T (k) r )−11r, and q(r) := wT r (T (k) r )−1wr.
Then for all t ≥ 0:
−
det B(k) tLk +r
det T (k) r = ht + γ(r) (odd k ≥ 3, Lk := 2kh),
(11)
−
det B(k) tPk +r
det T (k) r = h 2 ( k − 2q(r) ) t2 + ( kγ(r) + k 2 − 2γ(r)q(r) − 2α(r) + 2α(r)2 ) t + γ(r)
(even k ≥ 2). (12)
Proof. (a) Since us has period k and vs has period 2h | Pk, each block of Pk indices adds
∆k = ∑Pk −1 s=0 usvT s . The leading h × h block is 2wLβT by Theorem 2.1(a). For column h
and row i < h, write 12|⌊s/h⌋ = 1 2 (1 + (−1)⌊s/h⌋). In each k-cycle, ∑k−1 a=0 ˜ua,i = 1 − 1 = 0,
while ∑Pk −1 s=0 ˜us,i(−1)⌊s/h⌋ = (∑k−1 a=0(−1)a ˜ua,i)(∑h−1 b=0 (−1)b) = (2wL)i · 1 = 2(wL)i (as h is odd);
dividing by 2 gives (wL)i. For row h, (us)h = −1k|s, so s = mk = mh + m (0 ≤ m < h) has
⌊s/h⌋ = m and s mod h = m. Thus columns j < h of row h sum to − ∑h−1 m=0(−1)meT h−1−m =
−βT (as h − 1 is even), and entry (h, h) equals − ∑h−1 m=0 12|m = −(h + 1)/2 = −k/2. The rank-2
factorization ∆k =
(2wL
−1
)
(βT 1/2) − h 2 eheT h is immediate from 1/2 − k/2 = −h/2.
(b) Setting r = 0 in (7) gives M uni full (tPk, k) = diag(Ih, 0)+t∆k. Taking the Schur complement
of Ih + 2twLβT (whose inverse is Ih − 2t tk+1 wLβT by Sherman–Morrison [9] and determinant is
tk + 1) yields
det B(k) tPk = (tk + 1)
(
− k 2 t + t2βT
(
Ih − 2t tk + 1 wLβT
)
wL
)
= (tk + 1)
(
− k 2 t + t2(k/2) tk + 1 ) = − kt(ht + 1) 2 .
6

Dividing − det B(k) tPk by det T (k) tPk = tk + 1 immediately proves the second identity of (9) for all
t ≥ 1.
To verify T (k) Pk u1 = (k + 1)1Pk , note that for 0 ≤ i < kh, qh := ⌊i/h⌋ and qk := ⌊i/k⌋
always satisfy qh − qk ∈ {0, 1}, because i = qkh + qk + (i mod k) with 0 ≤ qk ≤ h − 1 and
0 ≤ i mod k ≤ h, so qk + (i mod k) < 2h. Speciﬁcally, in each h-block mh ≤ i < (m + 1)h
(0 ≤ m < k), (u1)i = (−1)i+1(k − m) on mh ≤ i < mk (qh = m > qk = m − 1) and
(u1)i = (−1)i(m + 1) on mk ≤ i < (m + 1)h (qh = qk = m). We verify (T (k) Pk u1)0 = k + 1 and
the ﬁrst-diﬀerence identity
(
T (k) Pk u1 ) i+1 − ( T (k) Pk u1 ) i = ( (u1)i+1 − (u1)i ) + (u1)i+k1i+k<Pk − (u1)i−h1i≥h = 0
for every 0 ≤ i ≤ Pk − 2 (using h + 1 = k):
• At i = 0: (T (k) Pk u1)0 = 2(u1)0 + ∑h−1 j=1 (u1)j + (u1)h = 2 + ∑h−1 j=1 (−1)j + (−1)h+1(k − 1) =
2 + 0 + (k − 1) = k + 1 (since h − 1 is even and h + 1 is even).
• Away from segment transitions (i + 1 /∈ {mh, mk : 1 ≤ m < k}): (u1)i+1 = −(u1)i, so
(u1)i+1 − (u1)i = −2(u1)i. Writing i = mh + c (0 ≤ c < h): if c ≥ m (qh = qk = m, so
m ≤ k − 2 as c < h = k − 1), then (u1)i = (−1)i(m + 1), (u1)i+k = (−1)i(m + 2) (note
i+k = (m+1)h+c+1 < Pk has qh = qk = m+1, except when c = h−1 where i+1 = (m+1)h is
a transition), and (u1)i−h1i≥h = (−1)i−1m = −(−1)im (including m = 0 where both vanish),
giving (u1)i+k − (u1)i−h1i≥h = 2(−1)i(m + 1) = 2(u1)i; if c < m (qh = m > qk = m − 1,
1 ≤ m < k), then (u1)i = −(−1)i(k − m), (u1)i+k1i+k<Pk = −(−1)i(k − m − 1) (including
m = k − 1 where both vanish), and (u1)i−h = −(−1)i−1(k − m + 1) = (−1)i(k − m + 1) (since
i − h = (m − 1)h + c has c < m − 1 unless c = m − 1, in which case i + 1 = mk is a transition),
giving (u1)i+k1i+k<Pk − (u1)i−h = −2(−1)i(k − m) = 2(u1)i. Both cancel −2(u1)i identically
to 0.
• At i = mk − 1 (1 ≤ m ≤ k − 2, odd since k is even; note (k − 1)k = Pk): (u1)mk = m + 1,
(u1)mk−1 = k − m, (u1)(m+1)k−1 = k − m − 1, and (u1)mk−1−h = (u1)(m−1)k = m (since
(m − 1)k is even), giving (m + 1 − (k − m)) + (k − m − 1) − m = 0.
• At i = mh − 1 (1 ≤ m ≤ k − 1, parity m − 1): (u1)mh = (−1)m+1(k − m), (u1)mh−1 =
(−1)m−1m = (−1)m+1m, (u1)mh−1+k = (u1)(m+1)h = (−1)m+2(k−m−1) (for m ≤ k−2, and
0 at m = k − 1 where i + k = Pk), and (u1)(m−1)h−11m≥2 = (−1)m−2(m − 1) = (−1)m(m − 1)
(also vanishing at m = 1), giving (−1)m+1( (k − 2m) − (k − m − 1) + (m − 1) ) = 0.
Hence (T (k) Pk u1)i = k + 1 for all 0 ≤ i < Pk. In particular, on the last h coordinates (k −
1)h ≤ i < kh, every index has qh = k − 1 > qk = k − 2 (as i − (k − 1)h < h = k − 1), so
(u1)Pk −h+a = (−1)Pk −h+a+1(k − (k − 1)) = (−1)a (0 ≤ a < h, using Pk even and h odd). Thus
(ET R u1)b = ∑h−1 a=b (−1)a = 12|b = (wL)b, proving the base case t = 1: ET R T −1 Pk 1Pk = 1 k+1 wL.
For the induction step t → t + 1, partition T (k) (t+1)Pk = ( TtPk E ET TPk ) and solve T (k) (t+1)Pk (x1 x2 ) = (1tPk
1Pk
)
. By [3, Thm. 3.1(b)], S := TPk − ET T −1 tPk E = TPk − λtvLvT L with λt := 2t tk+1 and
vL = (wL; 0) ∈ ZPk , and Sx2 = 1Pk − ET T −1 tPk 1tPk = 1Pk − t tk+1 vL by the induction hypothesis.
From Theorem 2.1(c) at q = k (TPk yL = (k + 1)vL), vT L T −1 Pk vL = k2 2(k+1) and vT L T −1 Pk 1Pk =
1
k+1 yT L 1Pk = 1 k+1 ∑k−1 q=0 (−1)q(k−q) = k 2(k+1) . Hence 1−λtvT L T −1 Pk vL = (t+1)k+1 (tk+1)(k+1) , and Sherman–
Morrison gives
S−1 = T −1 Pk + 2t(k + 1) (t + 1)k + 1 (T −1 Pk vL)(T −1 Pk vL)T , vT L T −1 Pk
(
1Pk − t tk + 1 vL
)
= k 2(k + 1)(tk + 1) .
Substituting yields
x2 = T −1 Pk 1Pk +
(
− t tk + 1 + tk ((t + 1)k + 1)(tk + 1) ) T −1 Pk vL = T −1 Pk 1Pk − t (t + 1)k + 1 T −1 Pk vL.
7

Multiplying on the left by ET R and using ET R T −1 Pk 1Pk = 1 k+1 wL together with ET R T −1 Pk vL =
− 1 k+1 wL [3, Thm. 3.1(b)] yields
ET R x2 = (t + 1)k + 1 + t (k + 1)((t + 1)k + 1) wL = t + 1 (t + 1)k + 1 wL,
completing the induction for (9).
(c) Partition B(k) tPk +r with top-left block T (k) tPk (invertible by Theorem 2.1(b)) and right-bottom
block B(k) r . By Haynsworth’s inertia additivity [7], B(k) tPk +r ∼ T (k) tPk ⊕ S(k) t,r , where using (9) and
ET T −1 tPk E = 2t tk+1 wrwT r ,
S(k) t,r = B(k) r −
( 2t
tk+1 wrwT r − t tk+1 wr
− t tk+1 wT r kt(ht+1) 2(tk+1)
)
= B(k) r − 2t tk + 1
(
wr
−1/2
)(
wT r −1/2 ) − kt(ht + 1) − t 2(tk + 1) er+1eT r+1.
The scalar identity kt(ht + 1) − t = t(kht + k − 1) = ht(kt + 1) cancels (tk + 1) identically,
giving (10) via (1).
(d) For odd k ≥ 3, the block Schur elimination of [3, Thm. 3.1(a)] uses a unit-determinant
block-triangular congruence matrix (hence preserving determinants as well as inertia) to reduce
B(k) tLk +r to (T (k) Lk )⊕t ⊕ (B(k) r − th er+1eT r+1) with det T (k) Lk = 1. Taking the Schur complement of
T (k) r gives −th − γ(r), immediately proving (11). For even k ≥ 2, the block Schur elimination
in (c) is likewise unit-determinant, so det B(k) tPk +r = det T (k) tPk det S(k) t,r = (tk + 1) det S(k) t,r . Taking
the Schur complement of Mt := T (k) r − λtwrwT r (λt = 2t tk+1 ) inside S(k) t,r (valid as a rational
identity in t since T (k) r is nonsingular) with border vector bt := −1r + λt 2 wr gives
bT t M −1 t bt = bT t T −1 r bt + λt 1 − λtq ( bT t T −1 r wr )2 = γ − λt(γq + α − α2) + 1 4 λ2 t q 1 − λtq .
Hence the bottom-right Schur scalar s(t, r) = − λt 4 − ht 2 − bT t M −1 t bt satisﬁes
−(1 − λtq) s(t, r) = γ + ht 2 + λt ( 1 4 − ht 2 q − γq − α + α2 ) ,
where the 1 4 λ2 t q terms cancel identically. Multiplying by tk + 1 and substituting (tk + 1)λt = 2t
(together with det B(k) tPk +r = (tk + 1) det T (k) r (1 − λtq) s(t, r) and h + 1 = k) yields (12).
3 Zero-Padding Twin Law and Arithmetic Classiﬁcation of Spo-
radic Nullities
Recall from [3, Prop. 4.3] that a sporadic nullity of D(P k n ) (r := n − 1) occurs when det T (k) r ̸= 0
and det B(k) r = 0, equivalently γ(k, r) := 1T r (T (k) r )−11r = 0, in which case dim ker D(P k n ) = 1
and n+(D(P k n )) = n−(T (k) r ).
Theorem 3.1 (Zero-Padding Twin Law). Let k ≥ 3 (h := k − 1) and r ≥ h. Suppose x ∈ Qr
satisﬁes T (k) r x = 1r and ∑r−1 i=0 xi = 0. Then the zero-padded vector ˜x := (0, x0, . . . , xr−1, 0)T ∈
Qr+2 satisﬁes T (k) r+2 ˜x = 1r+2 and ∑r+1 i=0 ˜xi = 0 if and only if the boundary window sums equal 1:
h−1∑
j=0
xj = 1 and
r−1∑
j=r−h
xj = 1.
8

Conversely, whenever ˜x ∈ Qr+2 satisﬁes T (k) r+2 ˜x = 1r+2, ∑ ˜xi = 0, and ˜x0 = ˜xr+1 = 0, stripping
the outer zeros yields x ∈ Qr solving T (k) r x = 1r with ∑ xi = 0.
Proof. For any interior index 1 ≤ i ≤ r, since ˜x0 = ˜xr+1 = 0, the bandwidth-h sum (T (k) r+2 ˜x)i
coincides term-by-term with (T (k) r x)i−1 = 1. At the two outer indices, (T (k) r+2 ˜x)0 = 2˜x0 + ∑h
j=1 ˜xj = ∑h−1 j=0 xj and (T (k) r+2 ˜x)r+1 = 2˜xr+1 + ∑r j=r+1−h ˜xj = ∑r−1 j=r−h xj , both equalling 1 if
and only if the stated boundary condition holds. The sum ∑r+1 i=0 ˜xi = ∑r−1 i=0 xi = 0 is preserved,
and the converse follows by reading the same identities in reverse.
We now prove analytically that odd divisors d ≥ 3 generate three universal inﬁnite families
of sporadic nullities across all k, using a single lower-triangular Toeplitz inverse L−1 h . For any
odd integer d ≥ 3 and any integer h ≥ d, let Lh = Lh(d) ∈ SLh(Z) be the lower-triangular
Toeplitz matrix with ﬁrst column (1, −1, 1, −1, . . . , (−1)d−1, 0, . . . , 0)T (polynomial 1 − x + x2 −
· · · + xd−1 = 1+xd 1+x ). Its exact integer inverse L−1 h ∈ SLh(Z) is the lower-triangular Toeplitz
matrix of (1 + x) ∑ m≥0(−1)mxmd mod xh, i.e., for any vector a ∈ Zh,
(
L−1 h a ) i = ∑
m≥0
i−md≥0
(−1)m( ai−md + ai−md−1 ) (a−1 := 0). (13)
Theorem 3.2 (Three Universal Divisor-Indexed Inﬁnite Families of Sporadic Nullities). Let
d ≥ 3 be an odd integer.
(a) Branch 1a (Odd k, d | h, det Tr = +1): Let k ≥ 7 be odd (h := k − 1 even) with d | h,
and set r := (d−1)h. Then Lh(d)−1Mh(r, k) is upper unitriangular, whence det T (k) r = +1.
Moreover, the period-2d triangle vector y(1a) ∈ Zh deﬁned by
y(1a) i := min ( i mod 2d, 2d − 1 − (i mod 2d) ) (0 ≤ i < h)
satisﬁes M uni full (r, k) (y(1a) 1 ) = 0, proving 1T r (T (k) r )−11r = 0 and dim ker D(P k r+1) = 1.
(b) Branch 1b (Odd-k Twin, d | h, det Tr = −1): Under the hypotheses of (a), set r′ :=
(d − 1)h − 2. Then Mh(r′, k) = Mh(r, k) − ed−1eT 0 − edeT 1 , and the unique solutions v1, v2 ∈
Zh to Mh(r, k)v1 = ed−1 and Mh(r, k)v2 = ed satisfy [e0 e1]T [v1 v2] = ( 1 1 1 2 ) , yielding
the universal 2 × 2 determinant det(I2 − [e0 e1]T [v1 v2]) = det ( 0 −1 −1 −1 ) = −1 and hence
det T (k) r′ = −1. Moreover, the shifted vector y(1b) := (−1, y(1a) 0 , . . . , y(1a) h−2)T ∈ Zh satisﬁes
M uni full (r′, k) (y(1b) 1 ) = 0, proving 1T r′ (T (k) r′ )−11r′ = 0 and dim ker D(P k r′+1) = 1.
(c) Branch 2 (Even k, d | k, det Tr = +1): Let k ≥ 6 be even (h := k−1 odd) with d | k, and
set r := (d − 1)k. Then Lh(d)−1Mh(r, k) has Ih−d in its ﬁrst h − d columns and a bottom-
right d × d block whose ﬁrst column is e0 and remaining (d − 1) × (d − 1) submatrix is lower
unitriangular (bidiagonal with 1’s on the diagonal and subdiagonal), whence det T (k) r = +1.
Moreover, the period-2d alternating-plateau vector y(2) ∈ Zh deﬁned by
y(2) i :=
{
d − 1 + (i mod 2), 0 ≤ (i mod 2d) < d,
−
(
(i − d) mod 2
)
= (i mod 2) − 1, d ≤ (i mod 2d) < 2d (0 ≤ i < h)
satisﬁes M uni full (r, k) (y(2) 1 ) = 0, proving 1T r (T (k) r )−11r = 0 and dim ker D(P k r+1) = 1.
Proof. (a) Since h is even and d | h is odd, Q := h/d is an even integer (2d | h), so d ≤ h/2 and
(d−2)k < (d−1)h. Factor the Toeplitz inverse (13) as Lh(d)−1 = S2S1, where (S1a)i := ai +ai−1
(a−1 := 0) and (S2b)i := ∑ m′≥0, i−m′d≥0(−1)m′ bi−m′d. In M uni full ((d − 1)h, k) = diag(Ih, 0) +
9

∑(d−1)h−1
s=0 usvT s , write s = qh + m with 0 ≤ q ≤ d − 2 and 0 ≤ m < h, hitting column
c := h − 1 − m with sign (−1)q (and column h when 2 | q). Since s = qk + (m − q), we have
k | s ⇐⇒ m = q (landing strictly in the last d − 1 columns c = h − 1 − q, 0 ≤ q ≤ d − 2),
whereas for m > q, s mod k = m − q hits row h − (m − q) = c + 1 + q with entry (−1)q+1;
for m < q, s mod k = h + 1 + m − q hits row q − m − 1 (again only in the last d − 2 columns
c > h − d). Thus:
• Every column 0 ≤ c ≤ h − d has Mh(·, c) = Lh(·, c) (literally (Lh)i,c = (−1)i−c10≤i−c≤d−1),
so L−1 h Mh has Ih−d+1 in its ﬁrst h − d + 1 columns.
• For each of the remaining d − 1 columns c = h − 1 − m (0 ≤ m ≤ d − 2), decompose
Mh(·, c) = a(1) + a(2) + a(3) where a(1) := (−1)m1h, a(2) := ∑d−2 q=m+1(−1)q+1eq−m−1 (empty
when m = d − 2), and a(3) := ec + ∑m−1 q=0 (−1)q+1ec+1+q. Applying S1 yields S1a(1) =
2(−1)m1h − (−1)me0, S1a(2) = (−1)me0 + ed−2−m for m ≤ d − 3 (since d − 1 is even; at
m = d − 2, a(2) = 0 and −(−1)d−2e0 = +e0 = ed−2−m), and S1a(3) = ec (all interior
alternating entries c + 1, . . . , h − 1 cancel pairwise). Hence for all 0 ≤ m ≤ d − 2,
S1
(
Mh(·, c)
)
= 2(−1)m1h + ed−2−m + ec. (14)
Now apply S2 to (14) at every row i ∈ {h − d, . . . , h − 1} (which covers i ≥ c − 1 since
c − 1 = h − 2 − m ≥ h − d). Every such i satisﬁes ⌊i/d⌋ = Q − 1:
(i) Since Q = h/d is even, S2(1h)i = ∑Q−1 m′=0(−1)m′ = 0 for all i ∈ {h − d, . . . , h − 1}.
(ii) Because c−1 = (Q−1)d+(d−2−m) and 0 ≤ d−2−m < d, the shift i−m′d = d−2−m
occurs in {h − d, . . . , h − 1} uniquely at i = c − 1 with m′ = Q − 1 (odd), giving
S2(ed−2−m)i = (−1)Q−1δi,c−1 = −δi,c−1.
(iii) Since c ≥ h − d + 1, S2(ec)i = δi,c on {h − d, . . . , h − 1}.
Summing (i)–(iii) gives (L−1 h Mh)c−1,c = −1, (L−1 h Mh)c,c = 1, and (L−1 h Mh)i,c = 0 for all
i > c.
Hence L−1 h Mh(r, k) is upper unitriangular, proving det Mh(r, k) = det Lh = +1 and thus
det T (k) r = +1 by (2).
To verify M uni full (r, k) (y(1a) 1 ) = 0, note ﬁrst that for each even q ∈ {0, 2, . . . , d − 3}, the
h = k − 1 consecutive integers s = qh + m (0 ≤ m < h) cover all residues modulo k except
s ≡ −q − 1 ≡ h − q (mod k). Since a full k-cycle of ˜us sums to 0, omitting −eh−(h−q) = −eq
leaves +eq in column h, giving
(
M uni full (r, k) ) ·,h = (d−3)/2∑
j=0
e2j − d − 1 2 eh.
Row h receives hits only at m = q (0 ≤ q ≤ d−2), giving − ∑d−2 q=0(−1)qeT h−1−q in columns 0..h−1
and − d−1 2 in column h. Since 2d | h, y(1a) h−1−q = q for 0 ≤ q ≤ d − 1, so row h dot (y(1a) 1 ) equals
− ∑d−2 q=0(−1)qq − d−1 2 = d−1 2 − d−1 2 = 0 (using d − 2 odd). For rows 0 ≤ i < h, write Mh(r, k) =
Lh(d) + B where B is supported on the last d − 1 columns c = h − 1 − q (0 ≤ q ≤ d − 2): each
such column adds (−1)q1h plus wrapped hits ∑d−2 q′=q+1(−1)q′+1eq′−q−1 in rows 0 ≤ i ≤ d − 3. On
the period-2d triangle y(1a), the d-term alternating sum (Lhy(1a))i = ∑d−1 t=0 (−1)ty(1a) i−t equals d−1 2
identically for every i ≥ d − 1, cancelling the constant border contribution ∑d−2 q=0(−1)qy(1a) h−1−q =
− d−1 2 to 0. For 0 ≤ i ≤ d − 2, the truncated sum ∑i t=0(−1)ty(1a) i−t = ⌊(i + 1)/2⌋, the constant
border − d−1 2 , the wrapped sum ∑d−3−i q=0 (−1)q+i+2q (which equals d−3−i 2 for even i and d−2−i 2
for odd i), and the column-h entry 12|i, i≤d−3 sum identically to 0 for both parities of i. Since
det Mh(r, k) = 1, dim ker M uni full (r, k) = 1, proving dim ker D(P k r+1) = 1 by (2).
(b) At r′ = (d − 1)h − 2, exactly two steps s = (d − 1)h − 2 (q = d − 2, m = h − 2, column
c = 1, row i = d) and s = (d − 1)h − 1 (q = d − 2, m = h − 1, column c = 0, row i = d − 1)
are omitted from M uni full (r, k). Because q = d − 2 is odd, neither step touches column h or row h,
10

and each contributes −(−1)d−2 = +1 to Mh(r, k); thus Mh(r′, k) = Mh(r, k) − ed−1eT 0 − edeT 1 .
Deﬁne the explicit period-2d integer vectors v1, v2 ∈ Zh by
(v1)i := δi,0 +



0, i mod 2d ∈ {0, d},
+1, 1 ≤ i mod 2d ≤ d − 1,
−1, d + 1 ≤ i mod 2d ≤ 2d − 1,
(v2)i := δi,0 + δi,1 +



0, i mod 2d ∈ {0} ∪ [d + 2, 2d − 1],
1, i mod 2d ∈ {1, d + 1},
2, 2 ≤ i mod 2d ≤ d.
Direct substitution into Mh(r, k) = Lh(d) + B veriﬁes Mh(r, k)v1 = ed−1 and Mh(r, k)v2 = ed,
with (v1)0 = 1, (v1)1 = 1, (v2)0 = 1, and (v2)1 = 2. By the Matrix Determinant Lemma,
det Mh(r′, k) = det Mh(r, k) · det
(
I2 −
(
1 1
1 2
))
= 1 · det
(
0 −1
−1 −1
)
= −1,
giving det T (k) r′ = −1. Similarly, for y(1b) = (−1, y(1a) 0 , . . . , y(1a) h−2)T : row h of M uni full (r′, k) (y(1b) 1 )
evaluates to − ∑d−2 q=0(−1)qy(1a) h−2−q − d−1 2 = −(1 − 2 + 3 − · · · − (d − 1)) − d−1 2 = d−1 2 − d−1 2 = 0.
For 0 ≤ i < h, since y(1b) 0 = −1 and y(1b) 1 = 0, the rank-2 omission −ed−1eT 0 − edeT 1 adds
+ed−1 to Mh(r, k)y(1b). Writing (Lhy(1b))i = ∑min(i,d−1) t=0 (−1)ty(1b) i−t : for i ≥ d, (Lhy(1b))i =
(Lhy(1a))i−1 = d−1 2 , cancelling the constant border ∑d−2 q=0(−1)qy(1b) h−1−q = − d−1 2 ; at i = d − 1,
y(1b) 0 = −1 (whereas y(1a) d−1 would be shifted from 0) reduces (Lhy(1b))d−1 by 1 to d−1 2 − 1, which
cancels the +1 from −ed−1eT 0 y(1b) and − d−1 2 from the constant border identically to 0; and for
0 ≤ i ≤ d − 2, (Lhy(1b))i = (−1)i(−1) + ⌊i/2⌋, the constant border is − d−1 2 , the wrapped sum
is ∑d−3−i q=0 (−1)q+i+2(q + 1), and column h adds 12|i, i≤d−3, summing identically to 0 for both
parities of i. Hence dim ker D(P k r′+1) = 1.
(c) Since k is even and d | k is odd, Q := k/d is even (2d | k), so h = Qd − 1 and
r = (d − 1)k = (d − 1)h + (d − 1). Thus s = qh + m runs over all 0 ≤ q ≤ d − 2, 0 ≤ m < h, plus
q = d − 1 (even) for 0 ≤ m ≤ d − 2. At q = d − 1 and 0 ≤ m ≤ d − 2, s = (d − 1)k + (m − (d − 1))
has s mod k = k + m − (d − 1), hitting column c = h − 1 − m at row d − 2 − m with entry −1
(and column h at the same row with entry −1). Consequently:
• The ﬁrst h − d + 1 columns 0 ≤ c ≤ h − d are identical to Lh(d), so L−1 h Mh has Ih−d+1 in its
ﬁrst h − d + 1 columns (in particular, column 0 of the bottom-right d × d block is e0).
• For each of the last d − 1 columns c = h − 1 − m (0 ≤ m ≤ d − 2), Mh(·, c) equals the
Branch 1a column minus ed−2−m. Since S1(−ed−2−m) = −ed−2−m − ed−1−m, (14) transforms
into
S1
(
Mh(·, c)
)
= 2(−1)m1h − ed−1−m + ec. (15)
Applying S2 on the bottom d − 1 rows i ∈ {h − d + 1, . . . , h − 1} (where ⌊i/d⌋ = Q − 1 is odd
since h = Qd−1): S2(1h)i = ∑Q−1 m′=0(−1)m′ = 0; because c+1 = h−m = (Q−1)d+(d−1−m),
S2(−ed−1−m)i = −(−1)Q−1δi,c+1 = +δi,c+1 (when c + 1 < h, i.e., m ≥ 1, and 0 at m = 0);
and S2(ec)i = δi,c. Thus the bottom-right (d − 1) × (d − 1) submatrix of L−1 h Mh is strictly
lower unitriangular (bidiagonal with 1’s on the diagonal and subdiagonal). At row i =
h − d = (Q − 2)d + (d − 1), ⌊i/d⌋ = Q − 2 is even, giving S2(2(−1)m1h)h−d = 2(−1)m and
S2(−ed−1−m)h−d = −δm,0, yielding top row (1, −2, 2, −2, . . . , 1). Expanding along the ﬁrst
column e0 of the bottom-right d × d block gives det(L−1 h Mh(r, k)) = +1, so det T (k) r = +1.
Finally, for y(2) ∈ Zh: since h = Qd − 1 ≡ 2d − 1 (mod 2d), for every 0 ≤ q ≤ d − 2 the index
i := h − 1 − q = Qd − 2 − q satisﬁes d ≤ (i mod 2d) ≤ 2d − 2 and i − d ≡ d − 2 − q ≡ 1 − q
(mod 2) (as d is odd), hence y(2) h−1−q = −12|q:
11

3 5 7 9 11 13 15 17 19 21 23
Odd bandwidth k
0
50
100
150
200
Sporadic nullity index r = n − 1
Zero-free
k = 2a + 1
(3, 5, 9, 17)
(a) Odd-k twin sporadic nullities (d ∣ h odd)
Branch 1a: r = (d − 1)h, det Tr = +1
Branch 1b (twin): r = (d − 1)h − 2, det Tr = −1
4 8 12 16 20 24 28 32 36
Even bandwidth k
0
100
200
300
400
500
Sporadic nullity index r = n − 1
(b) Even-k positive and negative divisor branches
Branch 2: r = (d − 1)k (d ∣ k), det Tr = +1
Branch 3: r = (d − 1)(k − 4) + 2 (d ∣ k + 4), det Tr = −1
Figure 2: Complete arithmetic atlas of sporadic nullities (Theorem 3.2 and Proposition 3.3):
(a) odd-k twin sporadic nullities r ∈ {(d − 1)h − 2, (d − 1)h} (d | h odd) with zero-free bands at
k = 2a + 1; (b) even-k positive (d | k) and negative (d | (k + 4), (k + 4)/d ≥ 4) divisor branches
across k = 2, . . . , 36.
• Row h: − ∑d−2 q=0(−1)qy(2) h−1−q − d−1 2 = − ∑ 2|q, 0≤q≤d−2(−1) − d−1 2 = d−1 2 − d−1 2 = 0.
• Column h: the ﬁrst (d − 1)h steps contribute ∑(d−3)/2 j=0 e2j − d−1 2 eh as in (a), while the extra
d − 1 steps at even q = d − 1 contribute − ∑d−2 i=0 ei, leaving − ∑(d−3)/2 j=0 e2j+1 − d−1 2 eh.
• Rows d − 1 ≤ i ≤ h − 1: on the period-2d vector y(2), the d-term alternating sum (Lhy(2))i =∑d−1
t=0 (−1)ty(2) i−t equals d−1 2 identically for every i ≥ d − 1 (e.g., at i = d − 1: (d − 1) − d +
(d − 1) − · · · + (d − 1) = d−1 2 , and advancing i → i + 1 replaces (−1)d−1y(2) i−d+1 with y(2) i+1
satisfying y(2) i+1 + y(2) i+1−d = d − 1 identically!). This cancels the constant border contribution ∑d−2
q=0(−1)qy(2) h−1−q = − d−1 2 to 0.
• Rows 0 ≤ i ≤ d − 2: the truncated sum (Lhy(2))i equals d − 1 − i 2 (even i) or i+1 2 (odd i); the
constant border is − d−1 2 ; the wrapped sum from columns c = h − 1 − q (0 ≤ q ≤ d − 3 − i)
is ∑d−3−i q=0 (−1)q+i+2(−12|q) = (−1)i+1⌈(d − 2 − i)/2⌉; the extra q = d − 1 entry −ed−2−m
in column c = h − 1 − m (m = d − 2 − i) contributes −y(2) h−1−(d−2−i) = +12|(d−2−i) = 12∤i;
and column h contributes −12∤i. Summing all ﬁve terms gives 0 identically for both even i
((d − 1 − i 2 ) − d−1 2 − d−1−i 2 + 0 − 0 = 0) and odd i ( i+1 2 − d−1 2 + d−2−i 2 + 1 − 1 = 0).
Hence M uni full (r, k) (y(2) 1 ) = 0, proving dim ker D(P k r+1) = 1.
Proposition 3.3 (Full-Period Non-Negativity and Exact-Q Classiﬁcation Audit across 12,404
Residues). Using exact integer Bareiss determinants on M uni full (r, k) and Mh(r, k) across complete
periods (1 ≤ r ≤ Lk for odd k, 1 ≤ r ≤ Pk for even k) for all k ∈ {3, 4, . . . , 24} and all even
k ∈ {26, 28, . . . , 36} (12,404 total residues, Suite 4):
(a) Universal Non-Negativity of γ(k, r): Whenever det T (k) r ̸= 0, one has γ(k, r) =
− det B(k) r / det T (k) r ≥ 0 with zero negative values across all 12,404 residues (Figure 3(a)).
By (11), for all audited odd k, no sporadic nullity can occur in any higher period t ≥ 1
(Figure 3(b)).
(b) Exact Bijection for All 43 Sporadic Nullities: Every sporadic nullity (det T (k) r ̸= 0,
det B(k) r = 0) in this range has det T (k) r ∈ {+1, −1} and belongs to the disjoint union of:
• Odd k: {(d−1)h−2, (d−1)h : d | h, d odd, d ≥ 3} (Theorem 3.2(a)–(b)); in particular,
k ∈ {3, 5, 9, 17} (k = 2a + 1) have zero sporadic nullities.
12

0 5 10 15 20 25 30
Dimension r = n − 1
0
1
2
3
4
5
6
Border Schur scalar γ(k, r) = 1T r (T(k) r )−11r
(a) Non-negativity of γ(k, r) and sporadic roots
k = 6 (P6 = 30, zero at r = 12)
k = 7 (r ≤ 30, twins r = 10, 12)
Sporadic nullities (γ = 0)
0 1 2 3 4 5
Period index t
0
50
100
150
200
250
300
350
−det(B(k) tP + r)/det(T(k) r )
(b) Escape from t = 0 sporadic nullities for t ≥ 1
Even k = 6, r = 12 (quadratic in t)
Even k = 8, r = 10 (quadratic in t)
Odd k = 7, r = 10 (linear 6t)
Odd k = 7, r = 12 (linear 6t)
Figure 3: Proposition 3.3 and Theorem 2.3(d): (a) exact Border-Schur scalar γ(k, r) =
1T r (T (k) r )−11r ≥ 0 for k = 6 and k = 7 touching 0 precisely at the sporadic nullities r = 12
(k = 6) and r = 10, 12 (k = 7); (b) linear (odd k) and quadratic (even k) escape of
− det B(k) tP +r/ det T (k) r away from 0 for all t ≥ 1.
Table 1: Complete atlas of sporadic nullities (det T (k) r ̸= 0, det B(k) r = 0) across full periods for
k = 3, . . . , 24 (Theorem 3.2 and Proposition 3.3).
Odd k h Sporadic r (det Tr = −1, +1 twins) Even k Pk Sporadic r (det = +1 / det = −1)
3 2 none (h = 21) 4 12 none / none
5 4 none (h = 22) 6 30 12 (d=3) / none
7 6 10, 12 (d=3) 8 56 none / 10 (d=3)
9 8 none (h = 23) 10 90 40 (d=5) / none
11 10 38, 40 (d=5) 12 132 24 (d=3) / none
13 12 22, 24 (d=3) 14 182 84 (d=7) / 22 (d=3)
15 14 82, 84 (d=7) 16 240 none / 50 (d=5)
17 16 none (h = 24) 18 306 36, 144 (d=3, 9) / none
19 18 34, 36 (d=3), 142, 144 (d=9) 20 380 80 (d=5) / 34 (d=3)
21 20 78, 80 (d=5) 22 462 220 (d=11) / none
23 22 218, 220 (d=11) 24 552 48 (d=3) / 122 (d=7)
• Even k (det Tr = +1): {(d − 1)k : d | k, d odd, d ≥ 3} (Theorem 3.2(c)).
• Even k (det Tr = −1, Branch 3): {(d−1)(k−4)+2 : d | (k+4), d odd, d ≥ 3, (k+4)/d ≥
4}.
(c) Boundary Singularity Collision: At the excluded quotient (k + 4)/d = 2 (i.e., k =
2d − 4, d ≥ 5 odd), setting d′ := d − 2 gives k = 2d′ and the algebraic identity (d −
1)(k − 4) + 2 = (d′ − 1)k − 2, where T (k) r is already singular (det T (k) r = 0, certiﬁed for
d ∈ {5, 7, 9, 11, 13, 15}).
4 Constructive Lean 4.36.0 Core and Zero-Float Exact-Q Veri-
ﬁcation
4.1 Standalone Constructive Lean 4.36.0 Core
The standalone module src/lean/KPathBorderedSporadicCore.lean compiles cleanly under Lean 4.36.0
with -DwarningAsError=true, zero Mathlib dependencies, zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool (exhaustive #print axioms audit):
• thm1_even_k_bordered_schur_and_rank2_core ([propext, Quot.sound]): proves the universal
integer/cleared-denominator identities underlying Theorem 2.3: kt(ht + 1) − t = ht(kt + 1),
13

Table 2: Summary of Lean 4.36.0 axiom audit and zero-ﬂoat exact-Q Python veriﬁcation
(data/f86_exact_verification.json).
Component / Suite Scope Certiﬁed Checks Status
Lean 4.36.0 thm1–thm3 Scalar bordered Schur, ramp, divisor & collision cores 3 univ. [propext, Quot.sound]
Lean 4.36.0 thm4 Concrete scalar numerator & index certiﬁcates 1 decide 0 axioms
Python Suite 1 Thm. 2.1 & Rem. 2.2: Mh shift, ramps, q(r) (k ≤ 22), ker ortho 281 100% passed
Python Suite 2 Thm. 2.3: direct D(P k n ) bridge, u1, ∆k shift, exact-Q inertia, dets 132 100% passed
Python Suite 3 Thms. 3.1–3.2: L−1 h Mh, v1, v2, y(1a,1b,2) (k ≤ 36), twin law 174 100% passed
Python Suite 4 Prop. 3.3: 12,404 residues (k ≤ 24, even k ≤ 36), 43 nullities 90 100% passed
Total Python AST audit: floats=0, true_divs=0 677 ALL PASSED
the Sherman–Morrison induction numerators −t((t+1)k +1)+tk = −t(tk +1) and ((t+1)k +
1) + t = (t + 1)(k + 1), the rank-2 determinant identity (tk + 1)(−mt) + t2m = −mt(ht + 1),
and the cleared-denominator λ2-cancellation identity in (12).
• thm2_even_k_kernel_shift_and_ramp_core ([propext, Quot.sound]): proves the universal de-
terminant identity 1 + 2tm = tk + 1, the strict all-q ramp margin k(q + 1) − kq = k > 0,
and the cleared-denominator inequality q + 1 ≤ k =⇒ kq ≤ (k − 1)(q + 1) underlying
Theorem 2.1.
• thm3_sporadic_nullity_divisor_and_twin_core ([propext, Quot.sound]): proves the period-
containment inequalities (d − 1)h < Lk and (d − 1)k < Pk, the universal 2 × 2 determinant
det
( 0 −1
−1 −1
)
= −1 of Theorem 3.2(b), even parity of d − 1, and the boundary collision identity
(d − 1)((2d − 4) − 4) + 2 = ((d − 2) − 1)(2d − 4) − 2 of Proposition 3.3(c).
• thm4_finite_exact_certificates (zero axioms, decide): veriﬁes concrete bordered Schur
numerators, sporadic-nullity indices across all three divisor branches, and tightness indices
r = (k − 2)h + 1.
Honest scope statement: The Lean module formally certiﬁes these scalar polynomial, inequal-
ity, parity, and cleared-denominator identities; the matrix-level kernel shifts, Sherman–Morrison
congruences, Toeplitz-inverse factorizations, and exact-Q audits of Theorems 2.1–3.2 and Propo-
sition 3.3 are proved analytically in Sections 2–3 and certiﬁed across 677 exact integer/rational
checks in Python below.
4.2 Zero-Float Exact-Q Veriﬁcation Suite
The script src/python/verify_f86_bordered_sporadic.py self-audits its AST (float_literals
= 0, true_divisions = 0) and certiﬁes 677 exact integer and fractions.Fraction assertions
written to data/f86_exact_verification.json (Table 2), including direct D(P k n ) instantiation
verifying (1) and sporadic-nullity kernels, direct N ×N exact-Q symmetric 1×1/2×2 congruence
inertia checks of (10) for k ∈ {2, 4, 6}, full L−1 h Mh and closed-form kernel veriﬁcations for all
odd and even divisor pairs with k ≤ 36, and the 12,404-residue Bareiss determinant audit of
Proposition 3.3.
5 Conclusion and Open Problems
Theorems 2.1–3.2 and Proposition 3.3 complete the bordered periodic Sylvester congruence
theory of D(P k n ), resolve even-k remainder inertia stability analytically on all multiples of h
(and computationally through k = 22), and uncover the exact odd-divisor arithmetic governing
sporadic nullities. Three sharp open problems naturally emerge:
1. Analytic Stability Bound for Non-Multiples of h: Prove analytically for all even k ≥ 4
and all nonsingular r ∈ {1, . . . , Pk − 1} that βT Mh(r, k)−1wL ≥ 1/2 (tight at r = Pk − 2h + 1
and Pk − 1), and that β ⊥ ker Mh(r, k) whenever T (k) r is singular.
14

2. Universal Non-Negativity of γ(k, r): Prove analytically that 1T r (T (k) r )−11r ≥ 0 for all
k ≥ 2 and all nonsingular T (k) r (which by (11) immediately forbids higher-period sporadic
nullities for all odd k).
3. Analytic Proof of Branch 3 and Global Completeness: Extend the Toeplitz-inverse
factorization of Theorem 3.2 to prove Branch 3 (r = (d − 1)(k − 4) + 2 for even k, d | (k + 4)
odd, (k + 4)/d ≥ 4) analytically for all k, d, and prove that Branches 1a, 1b, 2, and 3 exhaust
all sporadic nullities of D(P k n ) for every k ≥ 2 and n ≥ 2.
Acknowledgments and AI Disclosure
This work was produced in collaboration with Google Antigravity, an agentic AI research as-
sistant, which assisted with algebraic exploration, Lean 4.36.0 formalization, exact-Q Python
veriﬁcation, ﬁgure generation, and manuscript drafting. All mathematical statements, proofs,
and exact computational certiﬁcates were veriﬁed and are owned by the author.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Wei Cheng and Huiqiu Lin. Distance spectra of linear 2-trees. The Electronic Journal of
Combinatorics, 25(4):P4.47, 2018.
[3] Lluis Eriksson. Exact eigenvalue inertia, universal graham–pollak thresholds, and
periodic sylvester block-congruence decomposition of k-path distance matrices d(pk n).
AIRR.SCIENCE Preprint ARR-2026-4774FZYGYV8RYR5C, 2026.
[4] Lluis Eriksson. Universal bounded-rank unimodular reduction and exact smith normal
form periodicity of k-path distance matrices d(pk n). AIRR.SCIENCE Preprint ARR-2026-
4EKKK2227K738EKE, 2026.
[5] Lluis Eriksson. Universal odd-k 2-torsion pyramids and complete closed-form smith normal
forms of k-path distance matrices d(p5 n) and d(p6 n). AIRR.SCIENCE Preprint ARR-2026-
771SF3VWNH8WSTV9, 2026.
[6] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[7] Emilie V. Haynsworth. Determination of the inertia of a partitioned hermitian matrix.
Linear Algebra and its Applications, 1(1):73–81, 1968.
[8] Roger A. Horn and Charles R. Johnson. Matrix Analysis. Cambridge University Press,
Cambridge, 2nd edition, 2013.
[9] Jack Sherman and Winifred J. Morrison. Adjustment of an inverse matrix corresponding
to a change in one element of a given matrix. The Annals of Mathematical Statistics,
21(1):124–127, 1950.
15
