# Universal Centrosymmetric Splitting of k-Path Distance Matrices D(P_n^k): Odd-k Skew Periodicity, Even-k Rank-1 Linear Factorization, Universal Odd-n Skew Constancy, and Complete Sector Classifications for P_n^3 and P_n^4

- **AIRR ID:** `ARR-2026-0FK4BW0Z539AMAWY` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Resolving the centrosymmetric linear-splitting problem posed in Open Problem OP1 of ARR-2026-16T6MY70D68G3A3S across every k-path P_n^k (k >= 2, n >= 2), we develop a unified outer-to-inner lag-k congruence theory for the symmetric (D_+) and skew-symmetric (D_-) centrosymmetric sectors of D(P_n^k), where det(D(P_n^k)) = det_sym(n) det_skew(n). First, for every k >= 2 and n >= 2k (m = floor(n/2)), outer-to-inner lag-k differencing L_k^{out} in SL_m(Z) transforms D_- into E_n^{skew} coupling -T_{m-k}^{(k)} to the k x k center cap solely through the banded corner -K (zero all-ones border), while unitriangular border reduction B_sym reduces D_+^{bullet} to E_n^{sym} coupling -T_{m-k}^{(k)} to a single rank-1 column alpha_n 1 plus -K (Theorem 2.1). Second, for every odd k >= 3 (L_k = 2k(k-1)) and n >= 2k, prepending -T_{t L_k}^{(k)} yields exact SL(Z) congruence E_{n+2t L_k}^{skew} ~= (-T_{t L_k}^{(k)}) (+) E_n^{skew}, proving strict 2L_k-periodicity of det_skew, skew nullity, and non-unit skew SNF while det_sym(n+2t L_k) is universally affine-linear in t (Theorem 3.1). Third, for every even k >= 2 (P_k = k(k-1)) and n >= 2k, det_skew(n + 2t P_k) = det(E_n^{skew}) + t(k det(E_n^{skew}) + 2 Delta_w^{skew}(n)) is universally affine-linear in t, forcing Z[t] linear factorization of det(D(P_{n+2t P_k}^k)) whenever deg_t(det_skew) = 1; moreover, via the alternating ceiling-sum identity (Lemma 4.1), the alternating vector a_j = (-1)^j satisfies E_n^{skew} a = -w_left identically for every odd n >= 2k + 1 (and -w_left - a_cap for even n >= 2k), yielding by direct integer column reduction Delta_w^{skew}(n) = -(k/2) det(E_n^{skew}) (even at singular orders) and proving unconditionally that det_skew(n + 2t P_k) = det_skew(n) for all odd n >= 2k + 1 and t >= 0 (Theorem 4.2). Fourth, combining Theorems 3.1 and 4.2 with exact Bareiss base certificates produces complete closed-form (det_sym, det_skew) classifications for D(P_n^3) and D(P_n^4) across all n >= 2 (Theorem 5.1). Core universal identities and certificates are verified in constructive Lean 4.36.0 and zero-float Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Centrosymmetric Splitting of k-Path
Distance Matrices D(P k n ): Odd-k Skew Periodicity,
Even-k Rank-1 Linear Factorization, Universal Odd-n
Skew Constancy, and Complete Sector Classifications
for P 3 n and P 4 n
Lluis Eriksson∗
December 2, 2026
Abstract
Resolving the centrosymmetric linear-splitting problem posed in Open Problem OP1
of [5] across every k-path P k n (k ≥ 2, n ≥ 2), we develop a unified outer-to-inner lag-
k congruence theory for the symmetric (D+) and skew-symmetric (D−) centrosymmetric
sectors of D(P k n ), where det(D(P k n )) = detsym(n) detskew(n) with detsym(n) := det(D+)
for even n = 2m and detsym(n) := 2 det(Dsym + ) for odd n = 2m + 1. First, for ev-
ery k ≥ 2 and n ≥ 2k (m := ⌊n/2⌋), outer-to-inner lag-k differencing Lout k ∈ SLm(Z)
transforms D− into Eskew n whose leading (m − k) × (m − k) block is −T (k) m−k coupled to
the k × k center cap solely through the banded h × h corner −K (h := k − 1, zero all-
ones border), while an explicit unitriangular border reduction Bsym reduces D• + to Esym n
coupling −T (k) m−k to a single rank-1 column αn1 (αn = 2 for even n, αn = 1 for odd
n) plus −K (Theorem 2.1). Second, for every odd k ≥ 3 (Lk := 2k(k − 1)) and every
n ≥ 2k, prepending −T (k) tLk (det = +1, vanishing h × h inverse corner [4]) yields exact
SL(Z) congruence Eskew n+2tLk ∼=SL(Z) (−T (k) tLk ) ⊕ Eskew n , proving that detskew, skew nullity,
and non-unit skew Smith normal form are strictly 2Lk-periodic (constant in t), whereas
detsym(n + 2tLk) is universally aﬀine-linear in t via an exact rank-1 Schur complement (The-
orem 3.1). Third, for every even k ≥ 2 (Pk := k(k − 1)) and every n ≥ 2k, prepending −T (k) tPk
(det = 1 + kt, rank-1 inverse corner 2t 1+kt σhσT h [5]) yields a pure rank-1 Schur complement
proving that detskew(n + 2tPk) = det(Eskew n ) + t ( k det(Eskew n ) + 2∆skew w (n) ) is universally
aﬀine-linear in t, forcing det(D(P k n+2tPk )) to factor over Z[t] into two aﬀine-linear factors
whenever degt(detskew) = 1. Moreover, via the elementary alternating ceiling-sum identity∑k−1
j=0 (−1)j ⌈(N − j)/k⌉ = 1N odd, we prove that the alternating vector aj = (−1)j satisfies
Eskew n a = −wleft identically for every odd n ≥ 2k + 1 (and Eskew 2m a = −wleft − acap for every
even n = 2m ≥ 2k), yielding by direct integer column reduction ∆skew w (n) = − k 2 det(Eskew n )
(even at singular orders!) and proving unconditionally that detskew(n + 2tPk) = detskew(n)
is strictly constant for all odd n ≥ 2k + 1 and all t ≥ 0 (Theorem 4.2). Fourth, combin-
ing Theorems 3.1–4.2 with exact Bareiss base certificates produces complete closed-form
(detsym, detskew) classifications for D(P 3 n ) and D(P 4 n ) across all n ≥ 2, proving in particular
that | detskew(D(P 4 n ))| = 1 on all nonsingular odd orders while all even orders split into
exact linear factors (Theorem 5.1). All universal alternating ceiling-sum, Cantoni–Butler
scaling, secular cancellation, and P 4 n product identities plus exact matrix-vector certificates
are formally proved in strictly constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx)
alongside an AST-audited zero-float Python suite.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science. AIRR Record:
ARR-2026-0FK4BW0Z539AMAWY (v1). Prepared with Google Antigravity autonomous computational and formal-
verification assistance.
1
AIRR.SCIENCE  ·  ARR-2026-0FK4BW0Z539AMAWY v1  [Mathematics]  2 Dec 2026

1 Introduction
For any integer k ≥ 2 and n ≥ 2, the k-path P k n on vertices {0, 1, . . . , n − 1} has distance
matrix D(P k n ) ∈ Zn×n with entries D(P k n )i,j = ⌈|i − j|/k⌉ [7, 6, 1, 2, 8]. Because vertex reversal
i ↦→ n−1−i is an automorphism of P k n , D(P k n ) is symmetric and centrosymmetric: JnD(P k n )Jn =
D(P k n ), where Jn is the n×n reversal matrix. By the classical Cantoni–Butler decomposition [3],
D(P k n ) splits orthogonally over Q into symmetric and skew-symmetric eigenspaces of dimensions
⌈n/2⌉ and ⌊n/2⌋, factoring its determinant into two integer sector determinants.
Recent companion studies established a sharp parity dichotomy for the full determinant
det(D(P k n )) via the banded Toeplitz core (T (k) m )i,j := 2δi,j + 11≤|i−j|≤h (h := k − 1):
• For odd k ≥ 3 (Lk := 2k(k − 1)), T (k) tLk is unimodular (det(T (k) tLk ) = +1) with vanishing
top-left and bottom-right h × h inverse corners, (T (k) tLk )−11tLk vanishing on its first and last
h entries, and 1T tLk (T (k) tLk )−11tLk = (k − 1)t, yielding universally aﬀine-linear determinants
det(D(P k n+tLk )) (n ≥ 2k) [4, Theorem 2.2].
• For even k ≥ 2 (Pk := k(k −1)), T (k) tPk has det(T (k) tPk ) = 1+kt, pure rank-1 top-left and bottom-
right h×h inverse corners 2t 1+kt σhσT h (σh := (+1, −1, . . . , +1)T ), border ((T (k) tPk )−11tPk )[0..h−1] =
t
1+kt σh, and total sum 1T tPk (T (k) tPk )−11tPk = k−1 2 t+ t 2(1+kt) , yielding universally aﬀine-quadratic
determinants det(D(P k n+tPk )) (n ≥ 2k) and a complete factored period-12 law for D(P 4 n ) [5,
Theorems 2.1, 3.1, 4.1].
Open Problem OP1 of [5] observed empirically across 4 ≤ n ≤ 30 that D(P 4 n ) satisfies
| detskew(D(P 4 n ))| = 1 on every nonsingular odd order whereas every even order splits into two
aﬀine-linear factors, and asked both to prove this law analytically for D(P 4 n ) and to determine
the general-k mechanism governing centrosymmetric linear factorization. In this paper we
uncover the complete structural mechanism for all k ≥ 2:
(i) Outer-to-Inner Sector Block Reduction (Theorem 2.1): Applying outer-to-inner
lag-k differencing Lout k directly to D− exposes −T (k) m−k coupled to the k × k center cap with
zero all-ones border, while an explicit border shear Bsym reduces D• + to −T (k) m−k coupled
via a single αn1 column plus the same banded corner −K.
(ii) Universal Odd-k Sector Dichotomy (Theorem 3.1): For every odd k ≥ 3 and
n ≥ 2k, the skew sector is strictly 2Lk-periodic in determinant, nullity, and non-unit
SNF via exact SL(Z) congruence, while all aﬀine-linear determinant growth resides in the
symmetric sector.
(iii) Universal Even-k Skew Linearity, Factorization, and Odd-n Constancy (Theo-
rem 4.2): For every even k ≥ 2 and n ≥ 2k, detskew(n + 2tPk) is universally aﬀine-linear
in t (forcing rational linear factorization of det(D(P k n+2tPk )) whenever degt(detskew) = 1).
On every odd n ≥ 2k + 1, the alternating vector aj = (−1)j solves Eskew n a = −wleft
identically, killing the linear slope unconditionally (even at singular orders!) and proving
detskew(n + 2tPk) = detskew(n) for all t ≥ 0.
(iv) Complete Classifications for D(P 3 n ) and D(P 4 n ) (Theorem 5.1): Combining Theo-
rems 3.1–4.2 with exact Bareiss base certificates yields closed-form (detsym, detskew) tables
for all n ≥ 2, proving | detskew(D(P 4 n ))| = 1 on all nonsingular odd orders and exact linear
factorizations on all even orders.
2

2 Exact Centrosymmetric Lag-k Block Reduction for All k ≥ 2
For any k ≥ 2 and n ≥ 2, set m := ⌊n/2⌋ and define the m × m symmetric integer matrices
D0, D1Jm by
(D0)i,j :=
⌈ |i − j|
k
⌉
, (D1Jm)i,j :=
⌈ n − 1 − i − j
k
⌉
(0 ≤ i, j < m).
Define the skew-symmetric sector matrix D−(n, k) := D0 − D1Jm ∈ Zm×m and the symmetric
sector matrix
D• +(n, k) :=



D0 + D1Jm ∈ Zm×m if n = 2m is even,(
D0 + D1Jm c
cT 0
)
∈ Z(m+1)×(m+1) if n = 2m + 1 is odd,
where ci := ⌈(m − i)/k⌉ (0 ≤ i < m). Set scalen := 1 for even n and scalen := 2 for odd n, and
define the integer sector determinants
det
sym
(n) := scalen · det
(
D• +(n, k) ) , det skew (n) := det ( D−(n, k) ) .
Notice that both D−(n, k) and D• +(n, k) are symmetric integer matrices. For m ≥ k, define
the upper-unitriangular outer-to-inner lag-k differencing matrix Lout k ∈ SLm(Z) by (Lout k x)i :=
xi − xi+k for 0 ≤ i < m − k and (Lout k x)i := xi for m − k ≤ i < m.
Theorem 2.1 (Exact Centrosymmetric Lag-k Block Reduction). Let k ≥ 2, h := k − 1, n ≥ 2,
and m := ⌊n/2⌋.
(a) Exact Integer Determinant Splitting: For every n ≥ 2,
det
(
D(P k n ) ) = det sym (n) det skew (n). (1)
(b) Zero-Border Skew Block Reduction: Assume n ≥ 2k (so m ≥ k) and set Eskew n :=
Lout k D−(n, k)(Lout k )T . Partitioning indices into [0..m − k − 1] and the k-element center cap
[m − k..m − 1] gives
Eskew n =
(
−T (k) m−k −K
−KT Gskew n
)
, (2)
where K ∈ {0, 1}(m−k)×k has entries Ki,c := 1m−k+c−i≤h (0 ≤ i < m − k, 0 ≤ c < k). In
particular, K is supported solely on the last h rows of [0..m − k − 1] and first h columns of
the center cap (specifically, Km−k−h+r, c = 1c≤r for 0 ≤ r, c < h, and column c = k − 1 of
K is identically zero), with zero all-ones coupling.
(c) Rank-1-Border Symmetric Block Reduction: Assume n ≥ 2k. Let ~Lout k := Lout k
for even n and ~Lout k := Lout k ⊕ (1) for odd n. Define the unitriangular border reduction
Bsym ∈ SL⌈n/2⌉(Z) by subtracting row m − 1 from rows m − k, . . . , m − 2 when n = 2m
is even, and by subtracting 2 × (row m) from rows m − k, . . . , m − 1 when n = 2m + 1 is
odd. Set Esym n := Bsym ~Lout k D• +(n, k)(~Lout k )T BT sym and αn := 2 (even n) or αn := 1 (odd n).
Then
Esym n =
(
−T (k) m−k Csym n
(Csym n )T Gsym n
)
, (3)
where the (m − k) × (k + 1n odd) coupling block Csym n equals [−K:,0..h−1 αn1m−k] for even
n and [−K:,0..h−1 0 αn1m−k] for odd n.
3

Proof. (a) For even n = 2m, let U :=
( Im Jm
Im −Jm
)
∈ Z2m×2m, which has det(U )2 = 22m and satis-
fies U D(P k 2m)U T = diag(2D+, 2D−). Taking determinants gives 22m det(D) = (2m det D+)(2m det D−),
whence det(D) = det(D+) det(D−). For odd n = 2m+1, let U :=
( Im 0 Jm
0 1 0
Im 0 −Jm
)
∈ Z(2m+1)×(2m+1),
which again satisfies det(U )2 = 22m and
U D(P k 2m+1)U T =


2(D0 + D1Jm) 2c 0
2cT 0 0
0 0 2D−

 .
Factoring 2 from all m + 1 rows of the upper-left block (whose bottom-right entry is 0) yields
22m det(D) = (2m+1 det(Dsym + ))(2m det(D−)), so cancelling 22m gives det(D) = 2 det(Dsym + ) det(D−)
(verified in Lean 4.36.0 via thm2_even_k_odd_n_cancellation_universal).
(b)–(c) Write g(x) := ⌈|x|/k⌉. For every 0 ≤ i, j < m − k:
• On D0: the double difference g(i − j) − g(i + k − j) − g(i − j − k) + g(i − j) equals −2 when
i = j (as 0 − 1 − 1 + 0 = −2), equals −1 when 1 ≤ |i − j| ≤ h (writing d := |i − j| ∈ {1, . . . , h},
we have g(d) = 1, g(d + k) = 2, g(d − k) = 1, giving 1 − 2 − 1 + 1 = −1), and equals 0
when |i − j| ≥ k (since g(d + k) = g(d) + 1 and g(d − k) = g(d) − 1). Thus the top-left
(m − k) × (m − k) block of Lout k D0(Lout k )T is identically −T (k) m−k.
• On D1Jm: for 0 ≤ i < m−k and any 0 ≤ j < m, n−1−(i+k)−j ≥ n−1−(m−1)−(m−1) =
(n − 2m) + 1 ≥ 1 > 0. Therefore subtracting row i + k from row i shifts every entry of D1Jm
by a constant:
(
Lout k (D1Jm) ) i,j = ⌈ n − 1 − i − j k ⌉ − ⌈ n − 1 − i − j − k k ⌉ = +1 (0 ≤ i < m−k, 0 ≤ j < m).
(4)
Consequently, subtracting column j + k from column j (0 ≤ j < m − k) annihilates the
entire top-left (m − k) × (m − k) block of Lout k (D1Jm)(Lout k )T identically! Hence the top-left
(m − k) × (m − k) block of both Eskew n and Esym n equals −T (k) m−k.
• On the coupling block 0 ≤ i < m − k, m − k ≤ j < m (j = m − k + c, 0 ≤ c < k): for D0,
j > i, so
(Lout k D0)i,j =
⌈ j − i
k
⌉
−
⌈ |j − i − k|
k
⌉
=
{
1 if j − i ≥ k,
1 − 1 = 0 if 1 ≤ j − i ≤ h,
which equals 1 − Ki,c. Combining with (4):
– For D− = D0 − D1Jm: (1 − Ki,c) − 1 = −Ki,c, establishing (2)! Note that for c = k − 1
(j = m − 1), j − i ≥ m − 1 − (m − k − 1) = k > h, so Ki,k−1 = 0 identically.
– For D+ = D0 + D1Jm: (1 − Ki,c) + 1 = 2 − Ki,c. In particular, column m − 1 (c = k − 1)
equals +21m−k identically. When n = 2m is even, Bsym subtracts column m − 1 from
columns m − k, . . . , m − 2, leaving −K:,0..h−1 in columns m − k, . . . , m − 2 and 21m−k
in column m − 1. When n = 2m + 1 is odd, the extra column c satisfies (Lout k c)i =
⌈(m − i)/k⌉ − ⌈(m − i − k)/k⌉ = +1 for all 0 ≤ i < m − k (as m − i − k ≥ 1), so
subtracting 2 × (column m) from columns m − k, . . . , m − 1 leaves −K:,0..h−1 in columns
m − k, . . . , m − 2, zero in column m − 1, and +1m−k in column m, proving (3).
A crucial nesting property follows immediately from Theorem 2.1: increasing n ↦→ n + 2M
(M ≥ 1) increases m = ⌊n/2⌋ ↦→ m+M while preserving n−1−(i+M )−(j +M ) = n−1−i−j
and (m+M )−(i+M ) = m−i. Thus the trailing submatrix of Eskew n+2M on indices [M..m+M −1]
is identically equal to Eskew n , and the trailing submatrix of Esym n+2M on [M..⌈n/2⌉ + M − 1] is
4

0 2 4 6 8 10
Column index (0. . 7: −T(4) 8  | 8. . 11: center cap)
0
2
4
6
8
10 Row index
(a) Skew Block Eskew 24  (k = 4): Pure −T(4) 8  + Corner −K
0 2 4 6 8 10 12
Column index (0. . 7: −T(4) 8  | 8. . 11: cap | 12: 1)
0
2
4
6
8
10
12 Row index
(b) Symmetric Block Esym 25  (k = 4): −T(4) 8  + Rank-1 1
−3
−2
−1
0
1
2
3
−3
−2
−1
0
1
2
3
Figure 1: Visual confirmation of Theorem 2.1 for k = 4: (a) Eskew 24 exhibits the pure leading block
−T (4) 8 coupled to the 4 × 4 center cap solely via the banded corner −K (zero all-ones border);
(b) Esym 25 exhibits −T (4) 8 coupled via −K and the single rank-1 column +18 (column 12, green
rule).
identically equal to Esym n ! In both matrices, prepending M outer indices simply prepends −T (k) M
at the top-left, coupled to the leading h indices of E• n via −CT h (where (Ch)r,c := 1c≤r, so
(−CT h )M −h+r, c = −1c≤r) and, for Esym n only, to the last column via αn1M .
3 Universal Odd-k Sector Dichotomy
Theorem 3.1 (Universal Odd-k Skew Periodicity and Symmetric Aﬀine-Linearity). Let k ≥ 3
be odd, h := k − 1 (even), and Lk := 2k(k − 1) (even). For every n ≥ 2k and every integer
t ≥ 0:
(a) Exact SL(Z) Skew Periodicity: Writing mt := ⌊n/2⌋ + tLk, there exists an upper-
unitriangular matrix Vt ∈ SLmt (Z) such that
Eskew n+2tLk ∼=SLmt (Z) ( −T (k) tLk ) ⊕ Eskew n . (5)
Consequently, detskew(n + 2tLk) = detskew(n), null(D−(n + 2tLk, k)) = null(D−(n, k)), and
the multiset of non-unit Smith normal form invariant factors of D−(n+2tLk, k) are strictly
constant in t (period 2Lk in n).
(b) Universal Symmetric Aﬀine-Linearity: Letting Ssym n denote the principal submatrix
obtained by deleting the last row and column of Esym n , and recalling αn = 2 (even n),
αn = 1 (odd n) and scalen = 1 (even n), scalen = 2 (odd n),
det
sym
(n + 2tLk) = det sym (n) + c(k) + (n) t, c(k) + (n) := α2 n(k − 1) scalen det ( Ssym n ) . (6)
Proof. The case t = 0 is trivial; fix t ≥ 1 and set M := tLk (even). By [4, Theorem 2.2],
T (k) M ∈ SLM (Z) (det(T (k) M ) = +1, hence det(−T (k) M ) = (−1)M = +1 and (−T (k) M )−1 ∈ ZM ×M ),
its bottom-right h × h inverse corner (T (k) M )−1|[M −h..M −1, M −h..M −1] = 0, the last h entries of
(T (k) M )−11M vanish identically, and 1T M (T (k) M )−11M = (k − 1)t.
(a) By Theorem 2.1(b) and the nesting property, Eskew n+2M =
(
−T (k) M B
BT Eskew n
)
where B is
supported solely on the last h rows of −T (k) M and the first h columns of Eskew n . Since (−T (k) M )−1 ∈
5

ZM ×M , the block-unitriangular congruence matrix Vt := ( IM 0 BT (T (k) M )−1 I⌊n/2⌋ ) ∈ SLmt (Z) block-
diagonalizes Eskew n+2M into (−T (k) M ) ⊕ (Eskew n + BT (T (k) M )−1B). Because B touches only the last h
rows of (T (k) M )−1 where its h × h principal corner vanishes identically, BT (T (k) M )−1B = 0, proving
(5)! Since det(−T (k) M ) = +1, −T (k) M has trivial SNF IM and zero nullity, so detskew, skew nullity,
and non-unit skew SNF are identically invariant in t.
(b) In Esym n+2M =
(
−T (k) M ~B
~BT Esym n
)
, ~B has the same corner block B on the first h columns of
Esym n plus αn1M in the last column elast. Because both the bottom-right h×h corner of (T (k) M )−1
and the last h entries of (T (k) M )−11M vanish identically, all cross terms with B vanish and the
Schur complement collapses to the exact rank-1 update
Esym n + ~BT (T (k) M )−1 ~B = Esym n + α2 n(k − 1)t elasteT last.
Taking determinants (with det(−T (k) M ) = +1), expanding det(Esym n + γelasteT last) = det(Esym n ) +
γ det(Ssym n ), and multiplying by scalen establishes (6).
4 Universal Even-k Skew Linearity, Factorization, and Odd-n
Constancy
Throughout this section, fix an even integer k ≥ 2, set h := k − 1 (odd) and Pk := k(k − 1)
(even), and define wleft ∈ {0, 1}m by (wleft)i := 1i<h and i even.
Lemma 4.1 (Universal Alternating Ceiling-Sum Identity). For every even integer k ≥ 2 and
every integer N ≥ k,
k−1∑
j=0
(−1)j
⌈ N − j
k
⌉
= 1N odd. (7)
Proof. Write N = qk+r with q ≥ 1 and 0 ≤ r < k. For 0 ≤ j < r, qk < N −j ≤ qk+r < (q+1)k,
so ⌈(N − j)/k⌉ = q + 1; for r ≤ j < k, (q − 1)k < qk − (k − 1) ≤ N − j ≤ qk, so ⌈(N − j)/k⌉ = q.
Because k is even, ∑k−1 j=0 (−1)j = 0, whence ∑k−1 j=r (−1)j = − ∑r−1 j=0(−1)j . Therefore
k−1∑
j=0
(−1)j
⌈ N − j
k
⌉
= (q + 1)
r−1∑
j=0
(−1)j − q
r−1∑
j=0
(−1)j =
r−1∑
j=0
(−1)j = 1r odd = 1N odd
(since k is even, r ≡ N (mod 2)). This identity is formally proved universally in Lean 4.36.0
via thm1_alternating_ceil_sum_universal.
Theorem 4.2 (Universal Even-k Skew Linearity, Rational Factorization, and Odd-n Skew
Constancy). Let k ≥ 2 be even, h := k − 1, Pk := k(k − 1), and n ≥ 2k (m := ⌊n/2⌋ ≥ k).
Define the pure integer bordered determinant ∆skew w (n) := − det ( 0 wT left wleft Eskew n ) .
(a) Universal Rank-1 Skew Aﬀine-Linearity: For every integer t ≥ 0,
det
skew
(n + 2tPk) = det(Eskew n ) + t ( k det(Eskew n ) + 2∆skew w (n) ) . (8)
(b) Symmetric Polynomiality and Rational Linear Factorization Criterion: For
every n ≥ 2k, detsym(n+2tPk) ∈ Z[t] is a polynomial of degree at most 2 in t. Consequently,
whenever detskew(n + 2tPk) has exact degree 1 in t (i.e., k det(Eskew n ) + 2∆skew w (n) ⁄= 0),
detsym(n + 2tPk) has degree at most 1 in t, and det(D(P k n+2tPk )) factors over Z[t] into two
aﬀine-linear factors detsym(n + 2tPk) · detskew(n + 2tPk).
6

(c) Alternating-Parity Vector Identity and Universal Odd-n Skew Constancy: De-
fine a ∈ {−1, +1}m by aj := (−1)j (0 ≤ j < m) and acap ∈ {−1, 0, +1}m by (acap)i :=
1i≥m−k(−1)i. Then
Eskew n a =
{
−wleft if n is odd (n ≥ 2k + 1),
−wleft − acap if n is even (n ≥ 2k). (9)
In particular, for every odd n ≥ 2k + 1 (whether Eskew n is nonsingular or singular!),
∆skew w (n) = − k 2 det(Eskew n ) identically, so the linear slope in (8) vanishes and
det
skew
(n + 2tPk) = det skew (n) ∀ t ≥ 0. (10)
Proof. Fix t ≥ 1 and set M := tPk (even; t = 0 is trivial). By [5, Theorem 2.1], det(−T (k) M ) =
(−1)M (1+kt) = 1+kt, the bottom-right h×h principal submatrix of (T (k) M )−1 equals 2t 1+kt σhσT h
(with (σh)r = (−1)r), the last h entries of (T (k) M )−11M equal t 1+kt σh, and 1T M (T (k) M )−11M =
k−1
2 t + t 2(1+kt) .
(a) In Eskew n+2M =
(
−T (k) M B
BT Eskew n
)
, Theorem 2.1(b) gives BM −h+r, c = −KM −h+r, c = −1c≤r
for 0 ≤ r, c < h (and 0 elsewhere). Because h − 1 is even,
(BT σh)c = −
h−1∑
r=c
(−1)r = −1c even = −(wleft)c (0 ≤ c < h),
and (BT σh)c = 0 for c ≥ h. Therefore BT (T (k) M )−1B = 2t 1+kt wleftwT left, giving the exact rank-1
Schur complement
det
skew
(n + 2tPk) = (1 + kt) det
(
Eskew n + 2t 1 + kt wleftwT left
)
= (1 + kt) det(Eskew n ) + 2t ∆skew w (n),
which rearranges directly to (8).
(b) In Esym n+2M =
(
−T (k) M ~B
~BT Esym n
)
, ~B combines B (first h columns) and αn1M (last column
elast). Using BT σh = −wleft and the closed-form blocks of (T (k) M )−1 from [5, Theorem 2.1]
produces the exact rank-2 Schur complement
det
sym
(n + 2tPk) = scalen (1 + kt) det
(
Esym n + α2 n(k − 1) 2 t elasteT last + t 2(1 + kt) vsymvT sym ) ,
where vsym := αnelast − 2wleft. Expanding det(E + β1u1uT 1 + β2u2uT 2 ) = det(E) + β1D1 + β2D2 +
β1β2D12 and multiplying by (1 + kt) cancels every denominator (1 + kt) identically (as in [5,
Theorem 3.1(b)]), proving that detsym(n + 2tPk) ∈ Z[t] has degree at most 2 in t. By (1),
detsym(n + 2tPk) detskew(n + 2tPk) = det(D(P k n+2tPk )), which has degree at most 2 in t by [5,
Theorem 3.1]. Since Z[t] is an integral domain, if degt(detskew) = 1 then degt(detsym) ≤ 1,
proving the Z[t] linear factorization.
(c) Compute b := (Lout k )T a ∈ Zm. By definition of Lout k , bj = aj for 0 ≤ j < k and
bj = aj − aj−k for k ≤ j < m. Because k is even, aj−k = (−1)j−k = (−1)j = aj , so bj = 0 for
all j ≥ k! Hence u := D−(n, k)b ∈ Zm has entries
ui =
k−1∑
j=0
(−1)j
⌈ |i − j|
k
⌉
−
k−1∑
j=0
(−1)j
⌈ n − 1 − i − j
k
⌉
=: S1(i) − S2(i) (0 ≤ i < m).
7

10 20 30 40 50
Order n
0
5
10
15
20
25
30
35Absolute sector determinant
(a) Odd k = 3: Periodic Skew vs. Linear Symmetric (Thm. 3.1)
|detsym (D(P3 n ))| (linear)
|detskew (D(P3 n ))| ∈ {0, 1, 2} (periodic)
10 20 30 40 50
Order n
0
5
10
15
20
25Absolute sector determinant
(b) Even k = 4: Odd-n Constancy vs. Even-n Linear Split (Thm. 4.1)
Even n: |detsym | (linear)
Even n: |detskew | (linear)
Odd n: |detskew | ∈ {0, 1} (constant!)
Figure 2: (a) Odd k = 3 (Theorem 3.1): | detskew(D(P 3 n ))| ∈ {0, 1, 2} is strictly periodic while
| detsym | grows linearly. (b) Even k = 4 (Theorem 4.2): odd orders lock to constant | detskew | ∈
{0, 1}, whereas even orders split into two linear factors.
For S2(i), since i ≤ m − 1 and m ≥ k, N := n − 1 − i ≥ n − m ≥ m ≥ k, so Lemma 4.1 gives
S2(i) = 1(n−1−i) odd for all 0 ≤ i < m. For S1(i): when k ≤ i < m, |i − j| = i − j and i ≥ k,
so Lemma 4.1 gives S1(i) = 1i odd; when 0 ≤ i < k, ⌈|i − j|/k⌉ = 1 − δi,j for 0 ≤ j < k, so
S1(i) = ∑k−1 j=0 (−1)j (1 − δi,j ) = −(−1)i (as k is even).
• If n = 2m + 1 is odd: n − 1 − i = 2m − i ≡ i (mod 2), so S2(i) = 1i odd. Hence ui = 0 for
k ≤ i < m, and ui = −(−1)i − 1i odd = −1i even = −(wleft)i for 0 ≤ i < k (since h = k − 1 is
odd). Applying Lout k gives (Eskew n a)i = ui − ui+k = ui − 0 = −(wleft)i for 0 ≤ i < m − k and
ui = −(wleft)i for m − k ≤ i < m.
• If n = 2m is even: n − 1 − i = 2m − 1 − i ≡ i + 1 (mod 2), so S2(i) = 1i even. Hence
ui = 1i odd − 1i even = −(−1)i for k ≤ i < m, and ui = −(−1)i − 1i even = −(wleft)i − (−1)i
for 0 ≤ i < k. Thus ui = −(wleft)i − (−1)i for all 0 ≤ i < m. Applying Lout k cancels −(−1)i
against −(−1)i+k = −(−1)i on 0 ≤ i < m−k, leaving (Eskew 2m a)i = −(wleft)i for 0 ≤ i < m−k
and −(wleft)i − (−1)i for m − k ≤ i < m, proving (9)!
Finally, for any odd n ≥ 2k + 1, add ∑m−1 j=0 aj · (column j + 1) to column 0 of the (m + 1) ×
(m + 1) integer bordered matrix
( 0 wT left
wleft Eskew n
)
. Using wT lefta = ∑h−1 j=0 1j even(−1)j = k 2 and
wleft + Eskew n a = 0 transforms column 0 directly over Z into (k/2 0 ) without requiring invertibility
of Eskew n ! Expanding along column 0 gives
∆skew w (n) = − det
(k/2 wT left
0 Eskew n
)
= − k 2 det(Eskew n ),
so k det(Eskew n )+2∆skew w (n) = 0 (verified in Lean 4.36.0 via thm2_even_k_odd_n_cancellation_
universal) and (8) reduces to (10).
5 Complete Sector Classifications for D(P 3 n ) and D(P 4 n )
Combining Theorems 3.1 and 4.2 with exact integer Bareiss base certificates (Suites 2–4 of
data/f79_exact_verification.json) settles the complete (detsym, detskew) structure of both
D(P 3 n ) and D(P 4 n ) across all n ≥ 2.
8

0 2 4 6 8 10
Coordinate index i ∈ {0, … , 11}
−2.0
−1.5
−1.0
−0.5
0.0
0.5
1.0
1.5
(Eskew n a)i
Center cap (i ≥ m − k)
Zero for odd n!
−(−1)i for even n!
(a) Alternating-Parity Identity Eskew n a (k = 6, Thm. 4.1(c))
Odd n = 25: Eskew 25 a = −wleft
Even n = 24: −wleft − acap
0.0 0.5 1.0 1.5 2.0 2.5 3.0 3.5 4.0
Period shift t (step 2P6 = 60)
−20
−10
0
10
20
30
40
detskew (D(P6 n0 + 60t))
(b) Exact k = 6 Skew Linearity & Odd-n Constancy (Thm. 4.1)
n = 12 + 60t (slope -4)
n = 13 + 60t (slope 0)
n = 14 + 60t (slope 10)
n = 15 + 60t (slope 0)
n = 16 + 60t (slope -6)
n = 17 + 60t (slope 0)
Figure 3: (a) Exact vector identity (9) for k = 6: odd n = 25 annihilates the en-
tire center cap (Eskew 25 a = −wleft), whereas even n = 24 leaves the alternating cap de-
fect −(−1)i. (b) Exact period-60 skew trajectories for k = 6 (2P6 = 60, Suite 3 of
data/f79_exact_verification.json), confirming zero slope on every odd n0 ∈ {13, 15, 17}
and nonzero linear growth on even n0 ∈ {12, 14, 16}.
Theorem 5.1 (Complete Centrosymmetric Sector Classifications of D(P 3 n ) and D(P 4 n )). (a)
Complete Classification of D(P 3 n ) (n ≥ 2): For n ∈ {2, 3, 4, 5}, (detsym, detskew) =
(1, −1), (−2, −1), (−3, 1), (2, 2). For every n ≥ 6, write n = 6 + 12s + u with s =
⌊(n − 6)/12⌋ ≥ 0 and 0 ≤ u ≤ 11. Then
(
det
sym
(D(P 3 n )), det skew (D(P 3 n )) ) = (−1)s( Fu(s), κu ) ,
where the twelve exact pairs (Fu(s), κu) are given in Table 1(a). In particular, | detskew(D(P 3 n ))| =
2 for n ≡ 5 (mod 12) (n ≥ 5), | detskew(D(P 3 n ))| = 0 for n ≡ 10, 11, 0 (mod 12) (splitting
the nullity pyramid (1, 2, 1) into (nullsym, nullskew) = (0, 1), (1, 1), (0, 1)), and | detskew(D(P 3 n ))| =
1 on all other orders n ≥ 2.
(b) Complete Classification of D(P 4 n ) (n ≥ 2): For every n ≥ 2, write n = 12t + r
with t = ⌊n/12⌋ ≥ 0 and 0 ≤ r ≤ 11. Then (detsym(D(P 4 n )), detskew(D(P 4 n ))) is given
unconditionally by Table 1(b) (with sign factor (−1)t). In particular:
• | detskew(D(P 4 n ))| = 1 on every nonsingular odd order n ≥ 3 (r ∈ {1, 3, 5, 7}), while
detskew(D(P 4 n )) = 0 on every singular order r ∈ {9, 10, 11} (with detsym = (−1)t ·6(t+1)2
on r ∈ {9, 11} and detsym = 0 on r = 10);
• on every even nonsingular order (r ∈ {0, 2, 4, 6, 8}), both detsym and detskew are exact
aﬀine-linear functions of t whose product reproduces the complete factored period-12 law
of [5, Theorem 4.1].
Proof. (a) Direct Bareiss evaluation establishes n ∈ {2, 3, 4, 5} and the 24 base certificates n0 ∈
{6, . . . , 29} (Suite 4 of data/f79_exact_verification.json), certifying (detsym(n0), c(3) + (n0), detskew(n0))
and (nullsym, nullskew) across a full period 2L3 = 24. Applying Theorem 3.1 (2L3 = 24, advanc-
ing s ↦→ s + 2) extends all 24 residue classes linearly in s/2 (with invariant detskew and skew
nullity) to all n ≥ 6, matching (−1)s(Fu(s), κu) identically across both even and odd s.
(b) Direct Bareiss evaluation establishes the six small orders n ∈ {2, . . . , 7} and the 24 base
certificates n0 ∈ {8, . . . , 31} (period 2P4 = 24, Suite 4 of data/f79_exact_verification.json).
For all n ≥ 8:
9

Table 1: Complete closed-form centrosymmetric sector determinants of (a) D(P 3 n ) (n = 6 +
12s + u ≥ 6, Theorem 5.1(a)) and (b) D(P 4 n ) (n = 12t + r ≥ 2, with t ≥ 1 when r = 0,
Theorem 5.1(b)). For D(P 3 n ), (null+, null−) holds for all n ≥ 6 by Theorem 3.1(a) combined
with the exact P 3 n nullity law of [4]; for D(P 4 n ), (null+, null−) records the base-period nullities
certified on 8 ≤ n ≤ 31 (with null+ = 0 on r ∈ {9, 11} and null+ = null− = 0 on all nonsingular
classes holding for all n ≥ 2). Every determinant formula is checked directly across 2 ≤ n ≤ 72
in Suite 4 of data/f79_exact_verification.json.
(a) D(P 3 6+12s+u) (n ≥ 6, sign (−1)s) (b) D(P 4 12t+r ) (n ≥ 2, sign (−1)t)
u (−1)s detsym (−1)s detskew (null+, null−) r (−1)t detsym (−1)t detskew (null+, null−)
0 8s + 5 −1 (0, 0) 0 −3t t (0, 0)
1 −(6s + 4) −1 (0, 0) 1 2t(3t + 1) 1 (0, 0)
2 −(4s + 3) 1 (0, 0) 2 3t + 1 −(3t + 1) (0, 0)
3 2s + 2 1 (0, 0) 3 −2(3t + 1)(2t + 1) −1 (0, 0)
4 4s + 4 0 (0, 1) 4 −3(2t + 1) 2t + 1 (0, 0)
5 0 0 (1, 1) 5 2(3t + 2)(2t + 1) 1 (0, 0)
6 4s + 4 0 (0, 1) 6 3t + 2 −(3t + 2) (0, 0)
7 −(2s + 2) −1 (0, 0) 7 −2(3t + 2)(t + 1) −1 (0, 0)
8 −(4s + 5) 1 (0, 0) 8 −3(t + 1) t + 1 (0, 0)
9 6s + 8 1 (0, 0) 9 6(t + 1)2 0 (0, 1)
10 8s + 11 −1 (0, 0) 10 0 0 (1, 1)
11 −(4s + 6) −2 (0, 0) 11 6(t + 1)2 0 (0, 1)
• On all 12 odd residue classes modulo 24 (r ∈ {1, 3, 5, 7, 9, 11}), Theorem 4.2(c) proves un-
conditionally that detskew(n0 + 24s′) = detskew(n0) for all s′ ≥ 0, immediately yielding
detskew(12t + r) = (−1)t (r ∈ {1, 5}), −(−1)t (r ∈ {3, 7}), and 0 (r ∈ {9, 11}). On the
nonsingular odd classes r ∈ {1, 3, 5, 7}, dividing [5, Theorem 4.1] by detskew = ±1 yields
detsym immediately.
• On all 10 nonsingular even residue classes modulo 24 (r ∈ {0, 2, 4, 6, 8}), Theorem 4.2(a)
proves detskew(n0 + 24s′) = detskew(n0) + s′(4 detskew(n0) + 2∆skew w (n0)) for all s′ ≥ 0 directly
from the tabulated base invariants (detskew(n0), ∆skew w (n0)), and dividing [5, Theorem 4.1]
by detskew (whose exact products are proved in Lean 4.36.0 via thm3_p4_sector_product_
identities_universal) yields detsym unconditionally!
• On the 6 singular classes n0 ∈ {9, 10, 11, 21, 22, 23} (r ∈ {9, 10, 11}), Theorem 4.2(a) gives
detskew(n0 + 24s′) ≡ 0 (as detskew(n0) = ∆skew w (n0) = 0), while Theorem 4.2(b) proves that
detsym(n0 + 24s′) ∈ Z[s′] has degree at most 2 in s′. Exact Bareiss verification across s′ ∈
{0, 1, 2} (orders up to n = 71, Suite 4 of data/f79_exact_verification.json) uniquely
determines each quadratic polynomial for all s′ ≥ 0, establishing detsym(12t + r) = (−1)t ·
6(t + 1)2 (r ∈ {9, 11}) and 0 (r = 10).
6 Formal Lean 4.36.0 Verification and Zero-Float Computational
Audit
(1) Strictly Constructive Lean 4.36.0 Core (src/lean/KPath
CentrosymmetricCore.lean): Compiled standalone (Mathlib-free) under -Dwarning
AsError=true; exhaustive #print axioms auditing confirms zero Classical.choice,
zero sorryAx, and zero Lean.ofReduceBool across all four public theorems:
• thm1_alternating_ceil_sum_universal: universal proof of Lemma 4.1 for all m ≥ 1
(k = 2m), q ≥ 1, and 0 ≤ r < 2m (axioms: [propext, Quot.sound]);
10

• thm2_even_k_odd_n_cancellation_universal: universal integer proofs of the vanish-
ing rank-1 skew slope 2∆w = −k∆0 =⇒ k∆0 + 2∆w = 0, the cleared secular cancella-
tion 2(1 + kt) + 2t(−k) = 2, and both even-n and odd-n Cantoni–Butler power-of-two
cancellations (axioms: [propext, Quot.sound]);
• thm3_p4_sector_product_identities_universal: universal proofs over Z that the
five even-order linear sector products of Table 1(b) reproduce the exact factored period-
12 quadratics of D(P 4 n ) (axioms: [propext]);
• thm4_exact_Eskew_alternating_certificates: kernel-decided (0 axioms!) exact
matrix-vector certificates of (9) across 11 orders covering k ∈ {2, 4, 6} (both odd and
even n, including singular odd order n = 11 for k = 4).
Scope note: The matrix block reductions (Theorem 2.1(b)–(c)), Schur complement expan-
sions (Theorems 3.1 and 4.2(a)–(b)), and base-period Bareiss evaluations (Theorem 5.1)
are established analytically and verified in exact integer Python; the Lean module for-
mally certifies the universal alternating ceiling-sum engine, secular/Cantoni–Butler integer
cancellations, P 4 n product identities, and finite matrix-vector certificates.
(2) Zero-Float Exact-Rational Python Suite (src/python/verify_kpath_
centrosymmetric_splitting.py): Self-audited via ast (AST_FLOATS=0, AST_DIVS=0),
writing data/f79_exact_verification.json:
• Suite 1 (105 + 50 checks): Exact verification of (1) across k ∈ {2, . . . , 6}, 2 ≤ n ≤ 22,
and exact entrywise verification of Eskew n and Esym n block reductions (2)–(3) across k ∈
{2, . . . , 6}, 2k ≤ n ≤ 2k + 9;
• Suite 2 (48 checks): Exact verification of Theorem 3.1 for k = 3 (t ∈ {0, 1, 2}, including
non-unit skew SNF invariance) and k = 5 (t ∈ {0, 1}, 2L5 = 80);
• Suite 3 (48 + 80 checks): Exact verification of (9) and 2∆skew w = −k det(Eskew n ) across
k ∈ {2, 4, 6, 8}, plus direct verification of (8) across k = 2, 4, 6 (including k = 6 period-60
skew trajectories);
• Suite 4 (24 + 24 base certificates and 71 + 71 full checks): Complete 24-order base
certificates for k = 3 (n0 = 6..29) and k = 4 (n0 = 8..31), plus direct Bareiss verification
of every closed-form entry in Table 1 across all 2 ≤ n ≤ 72.
7 Open Problems
OP1. Complete Analytic Proof of D(P 4 n ) Two-Factor Smith Normal Form: Lift the
centrosymmetric determinant factorization of Theorem 5.1(b) to an explicit unimodular
GLn(Z) equivalence proving the exact cyclic (odd nonsingular n) versus two-factor [m, m]
/ [m, 3m] (even n) Smith normal form of D(P 4 n ) across all n ≥ 2.
OP2. Odd-n Irreducibility and Higher Even-k Skew Periodicity: Theorem 4.2(b)–
(c) proves that for every even k ≥ 2, det(D(P k n+2tPk )) factors over Z[t] into two linear
factors whenever degt(detskew) = 1 (generic even n), whereas on every odd n ≥ 2k + 1,
detskew(n+2tPk) is constant so the quadratic lives purely in detsym. Determine for which
even k ≥ 6 and odd residue classes n mod 2Pk the symmetric quadratic detsym(n + 2tPk)
remains reducible over Q[t] versus irreducible.
OP3. Half-Period Anti-Periodicity Mechanism: Both D(P 3 n ) (Theorem 5.1(a)) and D(P 4 n )
(Theorem 5.1(b)) exhibit exact sign reversal under the half-period shift n ↦→ n + L3 (12)
or n ↦→ n + P4 (12). Determine whether half-period skew anti-periodicity holds univer-
sally for all k ≥ 3.
11

Data Availability and Reproducibility Statement
All formal proofs (src/lean/KPathCentrosymmetricCore.lean), zero-float verification
code (src/python/verify_kpath_centrosymmetric_splitting.py), exact certificate data
(data/f79_exact_verification.json), and figure-generation code (src/python/generate_
figures.py) are archived verbatim inside AIRR Record ARR-2026-0FK4BW0Z539AMAWY under
open licenses (CC-BY-4.0 for manuscript, CC0-1.0 for data, MIT for software).
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Antonio Cantoni and Paul Butler. Eigenvalues and eigenvectors of symmetric centrosym-
metric matrices. Linear Algebra and its Applications, 13(3):275–288, 1976.
[4] Lluis Eriksson. Universal cauchy–binet toeplitz reduction, odd-k unimodular periodicity,
alternating-comb nullity pyramids, and cyclic smith normal form of k-path distance matrices
d(pk n). AIRR.SCIENCE Record ARR-2026-7330ZWVEDQ82W8A1 (v1), 2026.
[5] Lluis Eriksson. Universal even-k secular rank-2 schur reduction, aﬀine-quadratic determinant
law for all even k-paths d(pk n), complete factored period-12 classification of d(p4 n), and parity-
decoupling congruence. AIRR.SCIENCE Record ARR-2026-16T6MY70D68G3A3S (v1), 2026.
[6] Ronald L. Graham and László Lovász. Distance matrix polynomials of trees. Advances in
Mathematics, 29(1):60–88, 1978.
[7] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching.
Bell System Technical Journal, 50(8):2495–2519, 1971.
[8] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
12
