# Exact Graham-Lovasz Inverse, Smith Normal Form Collapse, and Mod-4/Mod-12 Circulant Inertia Dichotomy for Distance Matrices of 2-Paths P_n^2 and Cycle Squares C_n^2

- **AIRR ID:** `ARR-2026-5Q81NFMHXH8CY991` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Resolving the closed-form inverse problem posed in Eriksson (2026) for 2-path distance matrices D(P_n^2) (n >= 2) and comparing the linear path square P_n^2 against its cyclic circulant closure C_n^2 (n >= 5), we establish three exact algebraic and spectral classification theorems. First, applying the Sherman-Morrison-Woodbury formula to the rank-2 identity D(P_n^2) = (1/2)D(P_n) + (1/4)J_n - (1/4)ss^T (s_j = (-1)^{j-1}) together with the Graham-Lovasz inverse of D(P_n), we obtain the exact Graham-Lovasz-type closed-form inverse of D(P_n^2) for all n >= 2. Second, in sharp contrast to Hou and Woo's theorem for ordinary paths (SNF(D(P_n)) = diag(1, 1, 2^{n-3}, 2(n-1)) for n >= 3, carrying n-2 non-unit invariant factors and n-3 factors of 2), we prove total Smith Normal Form collapse for D(P_n^2) across all n >= 2: SNF(D(P_{2m+1}^2)) = diag(1^{2m}, m(m+1)) and SNF(D(P_{2m}^2)) = diag(1^{2m-2}, m, m), by combining exact inverse-denominator extraction with a universal two-step unimodular reduction proving det(D(P_n^2)[2..n-1, 0..n-3]) = -1 for all n >= 4, using a self-contained determinant derivation from the 2x2 Schur complement. Third, extending prior distance-spectrum studies of cycle squares via a unified lag-2 circulant second-difference derivation, we establish the complete exact distance inertia classification (n_+, n_0, n_-) of every cycle square C_n^2 (n >= 5): closing the endpoints triggers a stark mod-4/mod-12 quadruple dichotomy: (1, 2q-2, 2q+1) for n = 4q, (1, 2q, 2q+1) for n = 4q+2, (2q+1, 0, 2q+2) for n = 4q+3 (positive-inertia density 1/2), and n_+ = 1 + 2((n-1)/4 - floor((floor(n/3)+1)/2)) ~ n/6 for n = 4q+1, with exact nullity n_0 = 2 iff n == 9 (mod 12). All discrete unimodular-reduction identities, coprimality proofs, lag-2 vanishing laws, mod-12 counting identities, and exact finite inverse checks are formally certified in strictly constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and independently verified by an AST-audited zero-float Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Graham–Lovász Inverse, Smith Normal Form
Collapse, and Mod-4/Mod-12 Circulant Inertia
Dichotomy for Distance Matrices of 2-Paths P 2 n and
Cycle Squares C 2 n
Lluis Eriksson∗
December 2, 2026
Abstract
Resolving the closed-form inverse problem posed in [5] for 2-path distance matrices D(P 2 n )
(n ≥ 2) and comparing the linear path square P 2 n against its cyclic circulant closure C 2 n (n ≥ 5),
we establish three exact algebraic and spectral classiﬁcation theorems. First, applying the
Sherman–Morrison–Woodbury formula to the rank-2 identity D(P 2 n ) = 1 2 D(Pn) + 1 4 Jn − 1 4 ssT
(sj = (−1)j−1) together with the Graham–Lovász inverse of D(Pn) [6], we obtain the exact
Graham–Lovász-type closed-form inverse of D(P 2 n ) for all n ≥ 2 (Theorem 2.1):
D(P 2 n )−1 = −L(Pn) + 1 n (e1 + en)(e1 + en)T
+



1
n (2s − e1 + en)(2s − e1 + en)T (n even),
4n
n2 − 1
(
s − n + 1 2n (e1 + en) )( s − n + 1 2n (e1 + en) )T (n odd).
Second, in sharp contrast to Hou and Woo’s theorem [8] for ordinary paths (SNF(D(Pn)) =
diag(1, 1, 2n−3, 2(n − 1)) for n ≥ 3, carrying n − 2 non-unit invariant factors and n − 3 factors
of 2), we prove total Smith Normal Form collapse for D(P 2 n ) across all n ≥ 2 (Theorem 2.2):
SNF
(
D(P 2 2m+1) ) = diag ( 12m, m(m + 1) ) , SNF ( D(P 2 2m) ) = diag ( 12m−2, m, m ) ,
by combining exact inverse-denominator extraction with a universal two-step unimodular re-
duction proving det(D(P 2 n )[2..n − 1, 0..n − 3]) = −1 for all n ≥ 4, using a self-contained
determinant derivation from the 2 × 2 Schur complement of Theorem 2.1. Third, extending
prior distance-spectrum studies of cycle squares [3, 1] via a uniﬁed lag-2 circulant second-
diﬀerence derivation ∆2(r) = d(r + 2) − 2d(r) + d(r − 2), we establish the complete exact
distance inertia classiﬁcation (n+, n0, n−) of every cycle square C 2 n (n ≥ 5, Theorem 3.1).
Even though P 2 n satisﬁes universal Graham–Pollak inertia (1, 0, n − 1) for all n ≥ 2, closing
the endpoints into C 2 n triggers a stark mod-4/mod-12 quadruple dichotomy: (1, 2q − 2, 2q + 1)
for n = 4q, (1, 2q, 2q + 1) for n = 4q + 2, (2q + 1, 0, 2q + 2) for n = 4q + 3 (positive-inertia
density 1 2 !), and n+ = 1 + 2( n−1 4 −⌊(⌊n/3⌋ + 1)/2⌋) ∼ n 6 for n = 4q + 1, with exact nullity
n0 = 2 if and only if n ≡ 9 (mod 12) (from the exact zero mode j = n/3). All discrete
unimodular-reduction identities, coprimality proofs, lag-2 circulant vanishing laws, mod-12
counting identities, and exact ﬁnite inverse checks (n = 4..8) are formally certiﬁed in strictly
constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx), and every ﬁnite matrix law (in-
verses up to n = 20, exact integer SNFs up to n = 18, and exact Q-rational Sylvester inertias
of C 2 n for 5 ≤ n ≤ 36) is independently veriﬁed by an AST-audited zero-ﬂoat Python suite.
∗Independent Researcher, Östersund, Sweden. Correspondence: editor@airr.science. AIRR Record:
ARR-2026-5Q81NFMHXH8CY991 (v1, 2026-12-02).
1
AIRR.SCIENCE  ·  ARR-2026-5Q81NFMHXH8CY991 v1  [Mathematics]  2 Dec 2026

1 Introduction and Preliminaries
For a ﬁnite simple connected graph G = (V, E) on n ≥ 2 vertices, its distance matrix D(G) ∈
Zn×n encodes both analytic spectral invariants—its eigenvalues λ1 ≥···≥ λn and inertia triple
(n+, n0, n−)—and arithmetic lattice invariants—its determinant det(D(G)) and Smith Normal
Form SNF(D(G)) = diag(d1, . . . , dn) with d1 | d2 |···| dn [2, 4]. For any tree T on n ≥ 2 vertices,
three classical theorems completely describe D(T ):
(i) Graham–Pollak (1971) [7]: det(D(T )) = (−1)n−1(n − 1)2n−2 and (n+, n0, n−)(D(T )) =
(1, 0, n − 1).
(ii) Graham–Lovász (1978) [6]: D(T )−1 = − 1 2 L(T ) + 1 2(n−1) τ τ T , where τv = 2 − degT (v)
(so for the path Pn, τ = e1 + en).
(iii) Hou–Woo (2008) [8]: For n ≥ 3, SNF(D(T )) = diag(1, 1, 2, . . . , 2| {z }
n−3
, 2(n−1)) (and diag(1, 1)
for n = 2), so the cokernel Zn/D(T )Zn ∼= (Z/2Z)n−3 ⊕ Z/(2n − 2)Z carries n − 2 non-unit
invariant factors (with product (n − 1)2n−2 = | det(D(T ))|).
For the 2-path P 2 n (the square of the path Pn, with entries D(P 2 n )ij = ⌈|i − j|/2⌉, indexed
1 ≤ i, j ≤ n or 0-indexed 0 ≤ i, j ≤ n − 1 in matrix slices), direct entrywise inspection of
⌈|i − j|/2⌉ = 1 2 |i − j| + 1 4 (1 − (−1)i−j ) yields the exact rank-2 perturbation identity (also studied
in [5], which proved universal Graham–Pollak inertia (1, 0, n − 1) for P 2 n and left the closed-form
inverse as Open Problem OP2):
D(P 2 n ) = 1 2 D(Pn) + 1 4 Jn − 1 4 ssT , det ( D(P 2 n ) ) = (−1)n−1
⌊ n2
4
⌋
, (1)
where Jn = 1n1T n and s = (1, −1, 1, −1, . . . , (−1)n−1)T ∈{±1}n. For completeness, the deter-
minant formula in (1) is re-derived self-containedly in two lines inside the proof of Theorem 2.1
directly from Graham–Pollak [7] and the 2 × 2 Schur complement K.
In this paper, we complete the Graham–Lovász and Hou–Woo picture for P 2 n and then contrast
it with the cyclic closure C2 n (the square of the n-cycle Cn, n ≥ 5, with circulant entries D(C2 n)ij =
⌈min(|i − j|, n −|i − j|)/2⌉). Speciﬁcally:
• Section 2 derives the exact Graham–Lovász-type closed-form inverse D(P 2 n )−1 (Theorem 2.1)
and proves total Smith Normal Form collapse SNF(D(P 2 2m+1)) = diag(12m, m(m + 1)) and
SNF(D(P 2 2m)) = diag(12m−2, m, m) (Theorem 2.2), showing that squaring the path annihilates
all n − 3 factors of 2 in Hou–Woo’s formula (n ≥ 3).
• Section 3 builds on prior distance-spectrum results for cycle squares—speciﬁcally Atik and
Panigrahi [3] for even cycle squares C2 2m and Alhevaz, Baghipur, Ganie, and Das [1] for the
generalized distance spectrum Dα(C2 n)—by giving a uniﬁed lag-2 circulant second-diﬀerence
derivation of all eigenvalues across every parity class and proving the complete mod-4/mod-
12 quadruple dichotomy of distance inertia and nullity on C2 n (Theorem 3.1), revealing that
adding just three wrap-around edges to P 2 n can boost the positive distance-inertia fraction
from 1/n → 0 all the way to 1 2 (n ≡ 3 (mod 4)) or 1 6 (n ≡ 1 (mod 4)), while preserving
n+ = 1 with linear nullity for all even n.
• Section 4 documents our strictly constructive Lean 4.36.0 formalization and zero-ﬂoat exact-
rational Python audit.
2

2 Closed-Form Graham–Lovász Inverse and Total SNF Collapse
of D(P 2 n )
Let L(Pn) ∈ Zn×n denote the combinatorial Laplacian of the path Pn (diagonal (1, 2, . . . , 2, 1) for
n ≥ 2, super/sub-diagonals −1), and let e1, . . . , en be the standard basis of Rn with u := e1 + en.
Theorem 2.1 (Exact Graham–Lovász Inverse of D(P 2 n )). For every integer n ≥ 2, the distance
matrix D(P 2 n ) is invertible with exact inverse:
(a) Even order n = 2m (m ≥ 1): Letting w := 2s − e1 + en (so w = (1, −1)T for n = 2, and
w = (1, −2, 2, −2, . . . , 2, −1)T for n ≥ 4),
D(P 2 2m)−1 = −L(P2m) + 1 2m uuT + 1 2m wwT . (2)
(b) Odd order n = 2m + 1 (m ≥ 1): Letting v := s − n+1 2n u,
D(P 2 2m+1)−1 = −L(P2m+1) + 1 n uuT + 4n n2 − 1 vvT . (3)
Proof. Set A := 1 2 D(Pn). By Graham and Lovász [6], A−1 = −L(Pn) + 1 n−1 uuT . Writing (1) as
D(P 2 n ) = A + U CU T with U = [1n, s] ∈ Rn×2 and C = 1 4 diag(1, −1), the Sherman–Morrison–
Woodbury identity gives
D(P 2 n )−1 = A−1 − A−1U ( C−1 + U T A−1U )−1U T A−1. (4)
Direct computation using L(Pn)1n = 0 and L(Pn)s = 4s − 2e1 − 2snen (where sn = (−1)n−1)
yields:
A−11n = 2 n − 1 u, A−1s = −4s + 2e1 + 2snen + 1 + sn n − 1 u,
and 1T n A−11n = 4 n−1 , 1T n A−1s = 2(1+sn) n−1 , sT A−1s = −4(n − 1) + (1+sn)2 n−1 .
(a) Even n = 2m: Here sn = −1, so 1 + sn = 0, A−1s = −2w, and C−1 + U T A−1U =
4 diag
( n
n−1 , −n
)
. Substituting into (4) gives
D(P 2 n )−1 = ( −L(Pn)+ 1 n − 1 uuT ) − n − 1 4n · 4 (n − 1)2 uuT + 1 4n ·4wwT = −L(Pn)+ 1 n uuT + 1 n wwT ,
proving (2) (since 1 n−1 − 1 n(n−1) = 1 n ).
(b) Odd n = 2m + 1: Here sn = +1, so A−1s = −4s + 2n n−1 u, and
K := C−1 + U T A−1U = 4 n − 1 (n 1 1 −n(n − 1) + 1 ) , det(K) = − 16(n2 − 1) n − 1 .
Hence K−1 = 1 4(n2−1)
(
n(n−1)−1 1
1 −n
)
. Expanding A−1 − A−1U K−1U T A−1 with A−1U =[ 2
n−1 u, −4s + 2n n−1 u ] directly yields the three rank-1 coeﬃcients:
• coeﬃcient of ssT : − −n 4(n2−1) · 16 = 4n n2−1 ;
• coeﬃcient of usT + suT : − 1 4(n2−1)
[
1 · 2 n−1 (−4) − n · 2n n−1 (−4) ] = − 2(n2−1) (n−1)(n2−1) = − 2 n−1 ;
• coeﬃcient of uuT :
1
n − 1 − 1 4(n2 − 1) · 4 (n − 1)2 [ (n2 − n − 1) + 2n − n3 ] = 1 n − 1 + (n − 1)2(n + 1) (n − 1)2(n2 − 1) = 2 n − 1 .
3

Since 1 n + 4n n2−1 ( n+1 2n )2 = 1 n + n+1 n(n−1) = 2 n−1 and − 4n n2−1 · n+1 2n = − 2 n−1 , completing the square in
v = s − n+1 2n u produces (3) identically.
Finally, by the matrix determinant lemma and Graham–Pollak [7], det(A) = 2−n det(D(Pn)) =
(−1)n−1(n − 1)/4 and det(C) = −1/16, so det(D(P 2 n )) = det(A) det(C) det(K) immedi-
ately recovers (1) self-containedly: (−1)n−1 n−1 4 (− 1 16 )(− 16n2 n−1 ) = (−1)n−1 n2 4 for even n and
(−1)n−1 n−1 4 (− 1 16 )(− 16(n2−1) n−1 ) = (−1)n−1 n2−1 4 for odd n.
Theorem 2.2 (Total Smith Normal Form Collapse of D(P 2 n )). For every integer n ≥ 2, the
Smith Normal Form of D(P 2 n ) over Z collapses to at most two non-unit invariant factors:
SNF
(
D(P 2 2m+1) ) = diag ( 12m, m(m + 1) ) , SNF ( D(P 2 2m) ) = diag ( 12m−2, m, m ) (m ≥ 1),
(5)
where 1k denotes k unit invariant factors. Equivalently, the distance cokernel group Zn/D(P 2 n )Zn
is cyclic of order m(m+ 1) for odd n = 2m+ 1 and isomorphic to Z/mZ⊕Z/mZ for even n = 2m.
Proof. For n = 2 (m = 1), D(P 2 2 ) = ( 0 1 1 0 ) has SNF = diag(1, 1); for n = 3 (m = 1), D(P 2 3 ) =
J3 − I3 has SNF = diag(1, 1, 2). Assume now n ≥ 4.
Case 1 (Odd n = 2m+1, m ≥ 2): Recall that for any nonsingular integer matrix M , the largest
invariant factor dn(M ) equals the least positive integer q such that qM −1 ∈ Zn×n (equivalently,
the least common multiple of the reduced denominators of all entries of M −1). By (3), the (2, 3)
interior entry of D(P 2 2m+1)−1 is
(
D(P 2 2m+1)−1) 2,3 = 1 − 4n n2 − 1 = 1 − 2m + 1 m(m + 1) .
Since (2m + 1)2 − 4m(m + 1) = 1, we have gcd(2m + 1, m(m + 1)) = 1 (formally veriﬁed in
Lean 4.36.0 via thm2_snf_coprimality_and_even_integrality), so the reduced denominator of
this single entry is already m(m+1). Because dn(D(P 2 2m+1)) divides | det(D(P 2 2m+1))| = m(m+1)
by (1), we conclude immediately that dn = m(m + 1) and hence d1 = ··· = d2m = 1.
Case 2 (Even n = 2m, m ≥ 2): First, multiply (2) by m:
m D(P 2 2m)−1 = −mL(P2m) + 1 2 ( uuT + wwT ) .
Because ui − wi ∈ 2Z for every 1 ≤ i ≤ 2m (indeed u1 = w1 = 1, u2m = 1 ≡−1 = w2m (mod 2),
and ui = 0 ≡±2 = wi (mod 2) for 2 ≤ i ≤ 2m − 1), we have uiuj + wiwj ∈ 2Z for all i, j, so
m D(P 2 2m)−1 ∈ Z2m×2m. Moreover, the (1, 2) entry of D(P 2 2m)−1 is 1 + 1 2m (0 + 1 · (−2)) = 1 − 1 m ,
which has reduced denominator m. Hence d2m(D(P 2 2m)) = m.
Second, consider the (n − 2) × (n − 2) submatrix Msub := D(P 2 n )[2..n − 1, 0..n − 3] (0-indexed:
rows 2, . . . , n−1 and columns 0, . . . , n−3), with entries (Msub)i,j = ⌈|i+2−j|/2⌉ for 0 ≤ i, j ≤ ℓ−1,
where ℓ := n − 2 ≥ 2. Perform two sequences of unit-determinant integer operations:
(1) For i = ℓ − 1 down to 2, replace row Ri ← Ri − Ri−2;
(2) For j = ℓ − 1 down to 1, replace column Cj ← Cj − Cj−1.
Let ~M be the resulting ℓ × ℓ integer matrix. By direct entrywise evaluation (formally veriﬁed for
all i, j ∈ N in Lean 4.36.0 via thm1_unimodular_minor_universal):
• For every i ≥ 2, ~Mi,0 = 1, ~Mi,j = 0 for 1 ≤ j ≤ i, ~Mi,i+1 = ~Mi,i+2 = −1 (when in bounds),
and ~Mi,j = 0 for j ≥ i + 3;
• In particular, row ℓ − 1 is [1, 0, . . . , 0], column 1 has its unique nonzero entry ~M1,1 = −1, and
column 2 (after deleting row 1) has its unique nonzero entry ~M0,2 = −1.
4

4 6 8 10 12 14 16 18 20
Order n
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0Number of non-unit SNF invariant factors
(a) Total SNF Collapse from D(Pn) to D(P2 n )
Pn (Hou-Woo, n ≥ 3): n − 2 non-unit factors
P2 n  (Thm. 2.2, n ≥ 3): 1 (odd) or 2 (even)
2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0
Order n
0
20
40
60
80
100Invariant factor magnitude
(b) Parity Split of Largest Invariant Factor dn(D(P2 n ))
Odd n = 2m + 1: dn = m(m + 1) = |det| (cyclic)
Even n = 2m: dn − 1 = dn = m (ℤ/m ⊕ ℤ/m)
Even |det| = m2
Figure 1: (a) Total Smith Normal Form collapse for n ≥ 3: ordinary paths Pn carry n − 2
non-unit invariant factors [8], whereas 2-paths P 2 n collapse to 1 (odd n) or 2 (even n) non-unit
factors (Theorem 2.2; at n = 2, both P2 and P 2 2 have 0 non-unit factors). (b) Parity split of the
largest invariant factor dn(D(P 2 n )): cyclic dn = m(m + 1) = | det | for odd n = 2m + 1 versus
dn−1 = dn = m for even n = 2m.
Expanding det( ~M ) successively along row ℓ−1 (sign (−1)ℓ−1), then column 1 (sign (−1)1+0(−1) =
+1), then column 2 (sign (−1)0+0(−1) = −1) leaves an (ℓ − 3) × (ℓ − 3) upper-triangular matrix
with −1 on every diagonal entry (for ℓ = 3, this remaining block is 0 × 0 with determinant 1; for
ℓ = 2, ~M = ( 1 0 2 −1 ) has det = −1 directly). Thus
det(Msub) = det( ~M ) = (−1)ℓ−1 · (+1) · (−1) · (−1)ℓ−3 = (−1)2ℓ−3 = −1.
Because D(P 2 2m) contains a unimodular (2m − 2) × (2m − 2) minor, gcd of all (2m − 2) × (2m − 2)
minors equals 1, forcing d1 = ··· = d2m−2 = 1. Since d2m = m and ∏2m i=1 di = | det(D(P 2 2m))| =
m2, we obtain d2m−1 = m, completing (5).
3 Complete Mod-4/Mod-12 Circulant Inertia Dichotomy on Cy-
cle Squares C 2 n
Whereas P 2 n satisﬁes universal Graham–Pollak inertia (1, 0, n − 1) for every n ≥ 2 [5], closing the
endpoints into the cycle square C2 n (n ≥ 5) dramatically alters the distance spectrum in a manner
controlled completely by n mod 4 and n mod 12. Prior spectral work determined the distance
spectrum of even cycle squares C2 2m [3] and the generalized distance spectrum Dα(C2 n) [1]; here
we give a uniﬁed lag-2 circulant second-diﬀerence derivation of all eigenvalues across every parity
class and establish the complete exact inertia classiﬁcation, asymptotic positive-inertia densities
(0, 1/6, 1/2), and isolated mod-12 nullity law.
Theorem 3.1 (Exact Circulant Eigenvalues and Mod-4/Mod-12 Inertia Classiﬁcation of C2 n). Let
n ≥ 5, and let λj := ∑n−1 r=0 dC2n (0, r)eirθj (θj := 2πj n , 0 ≤ j ≤ n − 1) be the circulant eigenvalues
of D(C2 n), with Perron eigenvalue λ0 > 0.
(a) Even n = 2m (m ≥ 3): For all 1 ≤ j ≤ n − 1 with j ̸= m,
λj =



0 j even,
− 1 2 sin2(πj/n) < 0 j odd, and λm = −
⌈ m
2
⌉
< 0. (6)
5

Hence (n+, n0, n−)(D(C2 n)) equals (1, 2q − 2, 2q + 1) for n = 4q (q ≥ 2) and (1, 2q, 2q + 1)
for n = 4q + 2 (q ≥ 1). In particular, n+(D(C2 n)) = 1 for every even n ≥ 6.
(b) Case n = 4q + 3 (q ≥ 1): For every 1 ≤ j ≤ n − 1,
λj = (−1)j − cos(πj/n) 4 sin2(πj/n) cos(πj/n) . (7)
On 1 ≤ j ≤ 2q + 1, λj > 0 for all even j and λj < 0 for all odd j, with λn−j = λj . Hence
(n+, n0, n−)
(
D(C2 4q+3) ) = (2q + 1, 0, 2q + 2), lim q→∞ n+(D(C2 4q+3)) 4q + 3 = 1 2 .
(c) Case n = 4q + 1 (q ≥ 1): For every 1 ≤ j ≤ n − 1,
λj = (−1)j cos(2πj/n) − cos(πj/n) 4 sin2(πj/n) cos(πj/n) . (8)
On 1 ≤ j ≤ 2q, λj < 0 for all even j, whereas for odd j the sign of λj equals sgn(j − n/3).
Consequently, n0(D(C2 4q+1)) = 2 if and only if n ≡ 9 (mod 12) (from j = n/3 and j = 2n/3,
and n0 = 0 otherwise), and
n+
(
D(C2 4q+1) ) = 1 + 2 ( n − 1 4 − ⌊ ⌊n/3⌋ + 1 2 ⌋) = 2 ⌊ n 12 ⌋ + 1 ∼ n 6 . (9)
Proof. Let d(r) := ⌈min(r, n − r)/2⌉ (r mod n), and consider its lag-2 circulant second diﬀerence
∆2(r) := d(r + 2) − 2d(r) + d(r − 2) (r mod n). Taking the discrete Fourier transform gives, for
every 1 ≤ j ≤ n − 1 (θ := θj = 2πj n ),
(
e2iθ − 2 + e−2iθ) λj = −4 sin2 θ · λj = n−1∑
r=0
∆2(r) eirθ. (10)
For every n ≥ 6, ∆2(0) = 2, ∆2(1) = ∆2(n − 1) = 1, and ∆2(r) = 0 on the entire in-
terior ramp 2 ≤ r ≤ ⌊n/2⌋− 2 (and symmetrically on ⌈n/2⌉ + 2 ≤ r ≤ n − 2), because
d(r + 2) = d(r) + 1 and d(r − 2) = d(r) − 1 there (formally veriﬁed in Lean 4.36.0 via
thm3_cycle_square_lag2_interior_and_origin). At n = 5, D(C2 5 ) = J5 − I5 directly satisﬁes
(8) with λj = −1 (1 ≤ j ≤ 4) and inertia (1, 0, 4). Assume n ≥ 6, and evaluate the remaining
antipodal entries of ∆2 in each residue class:
(a) Even n = 2m (m ≥ 3): Direct evaluation gives the exact nonzero antipodal entries
∆2(m) = −2 and ∆2(m ± 1) = −1 (for both m even and m odd, since d(m − 1) = d(m) = q
and d(m − 2) = q − 1 when m = 2q, whereas d(m) = q + 1 and d(m − 1) = d(m − 2) = q when
m = 2q + 1). Using eimθ = (−1)j , (10) becomes
−4 sin2 θ · λj = ( 1 − (−1)j ) (2 + 2 cos θ) = 4 ( 1 − (−1)j ) cos2(θ/2).
For j ̸= m, sin θ = 2 sin(θ/2) cos(θ/2) ̸= 0; cancelling 4 cos2(θ/2) > 0 yields (6). At j = m (θ = π),
direct alternating summation gives λm = ∑2m−1 r=0 (−1)rd(r) = −q when m = 2q and −(q +1) when
m = 2q + 1, i.e., λm = −⌈m/2⌉ < 0. Counting even and odd j ∈{1, . . . , 2m − 1}\{m} yields
(1, 2q − 2, 2q + 1) for n = 4q and (1, 2q, 2q + 1) for n = 4q + 2.
(b) n = 4q + 3 (q ≥ 1): Here ⌊n/2⌋ = 2q + 1, with d(2q + 1) = d(2q + 2) = q + 1, d(2q) =
d(2q−1) = q, and d(2q−2) = q−1 (for q ≥ 2; at q = 1, d(0) = 0 and ∆2(2) = 1−2+1 = 0 directly).
Thus ∆2(2q) = ∆2(2q + 3) = (q + 1) − 2q + (q − 1) = 0 and the only nonzero antipodal entries are
∆2(2q + 1) = ∆2(2q + 2) = −2. Since ei(2q+1)θ + ei(2q+2)θ = ei(n/2)θ · 2 cos(θ/2) = 2(−1)j cos(θ/2),
(10) becomes
−16 sin2(θ/2) cos2(θ/2) λj = 4 cos2(θ/2) − 4(−1)j cos(θ/2),
6

10 20 30 40 50
Cycle order n in C2 n
0.0
0.1
0.2
0.3
0.4
0.5Positive distance-inertia fraction n + /n
(a) Mod-4 Quadruple Dichotomy of n + (D(C2 n ))/n
n ≡ 3 (mod 4): (n − 1)/(2n) → 1/2
n ≡ 1 (mod 4): exact mod-12 → 1/6
n ≡ 0 (mod 4): 1/n → 0
n ≡ 2 (mod 4): 1/n → 0
10 20 30 40 50
Cycle order n in C2 n
0
5
10
15
20
Exact distance nullity n0(D(C2 n ))
(b) Exact Nullity Law of D(C2 n ) Across n mod 12
n ≡ 2 (mod 4): n0 = n/2 − 1
n ≡ 0 (mod 4): n0 = n/2 − 2
n ≡ 9 (mod 12): exact n0 = 2 (j = n/3)
Other odd n: n0 = 0
Figure 2: (a) Exact mod-4 quadruple dichotomy of positive distance-inertia fraction n+(D(C2 n))/n
for 5 ≤ n ≤ 48: density 0 for even n, density 1/6 for n ≡ 1 (mod 4), and density 1/2 for n ≡ 3
(mod 4) (Theorem 3.1). (b) Exact distance nullity n0(D(C2 n)) across n mod 12, showing linear
nullity for even n, isolated nullity 2 at n ≡ 9 (mod 12), and zero nullity for all other odd n.
and dividing by −16 sin2(θ/2) cos2(θ/2) ̸= 0 (as n is odd, θ/2 = πj/n ̸= π/2) yields (7). For
1 ≤ j ≤ 2q + 1, πj/n ∈ (0, π/2), so 0 < cos(πj/n) < 1; thus (−1)j − cos(πj/n) is strictly positive
for even j (q modes, giving 2q paired eigenvalues plus λ0) and strictly negative for odd j (q + 1
modes, giving 2q + 2 paired eigenvalues), with n0 = 0.
(c) n = 4q + 1 (q ≥ 2): Here ⌊n/2⌋ = 2q, with d(2q − 2) = q − 1 and d(2q − 1) = d(2q) =
d(2q + 1) = d(2q + 2) = q. Thus the four antipodal entries ∆2(2q − 1) = ∆2(2q) = ∆2(2q + 1) =
∆2(2q+2) = −1 are nonzero. Using ei(n/2)θ = (−1)j and 2 cos(3θ/2)+2 cos(θ/2) = 4 cos θ cos(θ/2),
(10) becomes
−16 sin2(θ/2) cos2(θ/2) λj = 4 cos2(θ/2) − 4(−1)j cos θ cos(θ/2),
yielding (8). Set αj := πj/n ∈ (0, π/2) for 1 ≤ j ≤ 2q. If j is even, the numerator is
cos(2αj ) − cos(αj ) = −2 sin( 3αj 2 ) sin( αj 2 ) < 0 strictly (as 0 < 3αj 2 < 3π 4 < π). If j is odd,
the numerator is − cos(2αj ) − cos(αj ) = −2 cos( 3αj 2 ) cos( αj 2 ); since cos( αj 2 ) > 0, sgn(λj ) =
− sgn(cos( 3αj 2 )) = sgn(αj − π/3) = sgn(j − n/3). Thus λj = 0 occurs iﬀ j = n/3 is an odd integer,
which holds iﬀ 3 | n and n ≡ 1 (mod 4), i.e., n ≡ 9 (mod 12) (giving n0 = 2 from j = n/3
and 2n/3). Finally, the number of odd integers j ∈ (n/3, 2q] equals q −⌊(⌊n/3⌋ + 1)/2⌋, which
equals ⌊n/12⌋ for all three residue classes n ≡ 1, 5, 9 (mod 12) (formally veriﬁed in Lean 4.36.0
via thm4_cycle_square_mod12_exact_counts), proving (9).
4 Formal Lean 4.36.0 Veriﬁcation and Exact Zero-Float Compu-
tational Audit
Every algebraic core identity and ﬁnite matrix veriﬁcation in Sections 2–3 is backed by two
self-contained artifacts in this deposit:
(1) Strictly Constructive Lean 4.36.0 Core (src/lean/TwoPathSNFCycleSquare
Core.lean): Compiled standalone (Mathlib-free) under -DwarningAsError=true; ex-
haustive #print axioms checks conﬁrm zero Classical.choice, zero sorryAx, and zero
Lean.ofReduceBool across all ﬁve theorems:
7

1 2 3 4 5 6 7 8 9 10
Fourier mode j ∈ {1, … , ⌊n/2⌋}
−101
−100
−10−1
0
λj(D(C2 n ))
C2 20 (n ≡ 0 (mod 4), (1, 8, 11))
1 2 3 4 5 6 7 8 9 10
Fourier mode j ∈ {1, … , ⌊n/2⌋}
−101
−100
−10−1
0
10−1
100
λj(D(C2 n ))
Exact zero j = n/3 = 7
C2 21 (n ≡ 9 (mod 12), (3, 2, 16))
1 2 3 4 5 6 7 8 9 10 11
Fourier mode j ∈ {1, … , ⌊n/2⌋}
−101
−100
−10−1
0
λj(D(C2 n ))
C2 22 (n ≡ 2 (mod 4), (1, 10, 11))
1 2 3 4 5 6 7 8 9 10 11
Fourier mode j ∈ {1, … , ⌊n/2⌋}
−101
−100
−10−1
0
10−1
100
λj(D(C2 n ))
C2 23 (n ≡ 3 (mod 4), (11, 0, 12))
Figure 3: Exact circulant eigenvalue proﬁles λj (D(C2 n)) (1 ≤ j ≤⌊n/2⌋, symlog scale) across four
consecutive orders n = 20, 21, 22, 23, illustrating all four mod-4/mod-12 regimes simultaneously,
including the exact zero mode j = n/3 = 7 on C2 21 (21 ≡ 9 (mod 12)) and the alternating
positive/negative spectrum of C2 23.
• thm1_unimodular_minor_universal: universal entrywise proof for all i, j ∈ N of the
exact two-step unimodularly reduced matrix ~M certifying det(D(P 2 n )[2..n − 1, 0..n − 3]) =
−1;
• thm2_snf_coprimality_and_even_integrality: universal proof of gcd(2m + 1, m(m +
1)) = 1 via (2m+1)2 = 4m(m+1)+1, the full oﬀ-diagonal parity lemma (a−b) ≡ (c−d) ≡ 0
(mod 2) =⇒ ac + bd ≡ 0 (mod 2), and the entrywise congruence ui − wi ∈ 2Z certifying
mD(P 2 2m)−1 ∈ Z2m×2m;
• thm3_cycle_square_lag2_interior_and_origin: universal proof of ∆2(n, 0) = 2,
∆2(n, 1) = 1 (n ≥ 6), and ∆2(n, r) = 0 on 2 ≤ r ≤⌊n/2⌋− 2 (n ≥ 8);
• thm4_cycle_square_mod12_exact_counts: universal proof of (3 | n ∧ n ≡ 1
(mod 4)) ⇐⇒ n ≡ 9 (mod 12) and exact simpliﬁcation n+(D(C2 12t+r)) = 2t + 1 for
r ∈{1, 5, 9};
• thm5_exact_inverse_and_circulant_certificates: kernel-decided (0 axioms) check
of D(P 2 n )Mn = σnIn (n = 4..8, with integer scale σn = n for even n and σn = n(n2 − 1)
for odd n) and antipodal ∆2 values (n = 8..11).
Scope note: The Sherman–Morrison–Woodbury algebra (Theorem 2.1), cofactor expansion
(Theorem 2.2), and discrete Fourier trigonometric identities (Theorem 3.1) are proved ana-
lytically in Sections 2–3; the Lean module formally certiﬁes the unimodular reduction entries,
coprimality/integrality, lag-2 vanishing, mod-12 counts, and ﬁnite inverse checks.
(2) Zero-Float Exact-Rational Python Suite (src/python/verify_twopath_snf_cycle_
squares.py): Self-audited via Python’s ast module (AST_FLOATS=0, AST_DIVS=0), writing
data/f74_exact_verification.json (Table 1):
8

Table 1: Selected exact zero-ﬂoat inverse, Smith Normal Form, and Sylvester inertia certiﬁcates
in data/f74_exact_verification.json (AST_FLOATS=0, AST_DIVS=0).
Graph Family Orders Checked Exact Veriﬁed Invariant Closed-Form Law Status
D(P 2 n )−1 2 ≤ n ≤ 20 DM = In, lcm(den(M )) = dn (2)–(3) Exact
SNF(D(P 2 2m+1)) n = 3, 5, . . . , 17 Non-unit: [m(m + 1)] Cyclic Z/m(m + 1)Z Exact
SNF(D(P 2 2m)) n = 4, 6, . . . , 18 Non-unit: [m, m], minor det = −1 Z/mZ ⊕ Z/mZ Exact
D(C 2 4q ) n = 8, 12, . . . , 36 (1, 2q − 2, 2q + 1) Density 0, linear nullity Exact
D(C 2 4q+2) n = 6, 10, . . . , 34 (1, 2q, 2q + 1) Density 0, linear nullity Exact
D(C 2 4q+3) n = 7, 11, . . . , 35 (2q + 1, 0, 2q + 2) Density 1/2, nonsingular Exact
D(C 2 12t+1), D(C 2 12t+5) n = 5, 13, 17, 25, 29 (2t + 1, 0, n − 2t − 1) Density 1/6, nonsingular Exact
D(C 2 12t+9) n = 9, 21, 33 (2t + 1, 2, n − 2t − 3) Density 1/6, exact n0 = 2 (j = n/3) Exact
• Suite 1: Exact rational veriﬁcation D(P 2 n )Mn = In and exact inverse-denominator lcm dn
for all 2 ≤ n ≤ 20;
• Suite 2: Exact integer Smith Normal Form computation over Z for 2 ≤ n ≤ 18 and exact
Bareiss minor determinant det(Msub) = −1 for 4 ≤ n ≤ 18;
• Suite 3: Exact Q-rational congruent Sylvester inertia (n+, n0, n−) of D(C2 n) for all 5 ≤
n ≤ 36, matching Theorem 3.1 on every single order across all twelve mod-12 residue
classes.
5 Open Problems
OP1. Smith Normal Form of higher k-paths P k n (k ≥ 3): Does SNF(D(P k n )) exhibit
bounded-rank non-unit collapse (at most k non-unit invariant factors) for all k ≥ 3 when
det(D(P k n )) ̸= 0, or can arbitrarily many prime-power invariant factors recur for k ≥ 3?
OP2. Complete mod-2k circulant inertia dichotomy for Ck n (k ≥ 3): Extending the
lag-k circulant second diﬀerence ∆k(r) = d(r + k) − 2d(r) + d(r − k) from Theorem 3.1
to general cycle powers Ck n (k ≥ 3) to determine the exact residue-class densities
limq→∞ n+(D(Ck 2kq+r))/(2kq + r) as a function of r mod 2k.
OP3. Exact determinant of nonsingular odd cycle squares D(C2 2m+1): Computing the
closed-form product ∏2m j=0 λj from (7)–(8) to determine the exact integer determinant and
Smith Normal Form of D(C2 4q+3) and D(C2 12t+1,5).
Acknowledgments and Provenance Disclosure
This work was prepared and veriﬁed within the AIRR Research Registry (AIRR-FOUNDER-1.0)
with computational, formalization, and manuscript-preparation assistance from Google Antigrav-
ity. All mathematical claims, proofs, Lean 4.36.0 scripts, and zero-ﬂoat Python veriﬁcation suites
were audited and approved by the author. Manuscript text and ﬁgures are licensed under CC-
BY-4.0, veriﬁcation data under CC0-1.0, and source code under MIT.
References
[1] Abdollah Alhevaz, Maryam Baghipur, Hilal A. Ganie, and Kinkar Ch. Das. On the generalized
distance eigenvalues of graphs. Matematički Vesnik, 76(1–2):29–42, 2024.
[2] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear Algebra
and its Applications, 458:301–386, 2014.
9

[3] Fouzul Atik and Pratima Panigrahi. Graphs with few distinct distance eigenvalues irrespective
of the diameters. The Electronic Journal of Linear Algebra, 29:194–205, 2015.
[4] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer, New
York, 2012.
[5] Lluis Eriksson. Exact graham–pollak distance inertia breakdown on k-trees: The turán deter-
minant law for 2-paths, four-band toeplitz spectral density, and adjacency–distance threshold
bifurcation. AIRR Research Registry, Record ARR-2026-2AVPKYGCK28VPVGQ (v1), 2026.
[6] R. L. Graham and L. Lovász. Distance matrix polynomials of trees. Advances in Mathematics,
29(1):60–88, 1978.
[7] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. The Bell
System Technical Journal, 50(8):2495–2519, 1971.
[8] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
10
