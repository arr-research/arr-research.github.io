# Exact Eigenvalue Inertia, Universal Graham-Pollak Thresholds, and Periodic Sylvester Block-Congruence Decomposition of k-Path Distance Matrices D(P_n^k)

- **AIRR ID:** `ARR-2026-4774FZYGYV8RYR5C` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We establish the exact Graham-Pollak inertia phase boundary n_GP(k), exact periodic Sylvester block-congruence decompositions of T_N^{(k)} (and -D(P_n^k) for odd k), exact periodic negative-inertia increments, the exact rational positive-inertia density rho_+(k), and the Border-Schur Jump Law for the n x n distance matrix D(P_n^k) of the k-th power of a path P_n^k (k >= 2, n >= 2), addressing Open Problem 2 of Frontier F84 (ARR-2026-771SF3VWNH8WSTV9) via the self-contained SL_n(Z) congruence -P_n^{(k)} D(P_n^k) (P_n^{(k)})^T = B_{n-1}^{(k)} = [[T_{n-1}^{(k)}, -1], [-1^T, 0]] (Appendix A). First (Theorem 2.3), we determine the complete Graham-Pollak phase boundary n_GP(k): for k = 2, T_N^{(2)} > 0 recovers In(D(P_n^2)) = (1, 0, n - 1) for all n >= 2 (consistent with Cheng and Lin 2018); for all k >= 3, orthogonal symmetry decompositions prove T_{k+1}^{(k)} > 0 (det = 4), det T_{k+2}^{(k)} = 7 - k, and det B_{k+2}^{(k)} = k - 8, implying strict (1, 0, n - 1) inertia for all 2 <= n <= k + 2, a boundary sporadic nullity (1, 1, 9) at k = 8, n = 11, and universal breakdown n_GP(k) = k + 2 directly to nonsingular (2, 0, k + 1) at n = k + 3 for every k >= 9, alongside exact small-k thresholds for 3 <= k <= 8. Second (Theorem 3.1), we prove exact periodic Sylvester block-congruence decompositions: for odd k >= 3 (L_k = 2kh), T_{t L_k + r}^{(k)} ~ (T_{L_k}^{(k)})^{oplus t} oplus T_r^{(k)} and -D(P_{t L_k + r + 1}^k) ~ (T_{L_k}^{(k)})^{oplus t} oplus [[T_r^{(k)}, -1], [-1^T, -th]]; for even k >= 2 (P_k = kh), the closed-form integer solution (y_L)_i = (-1)^i (k - floor(i/h)) of T_{P_k}^{(k)} y_L = (k+1) v_L drives a Sherman-Morrison induction yielding det T_{t P_k}^{(k)} = tk + 1, n_-(T_{t P_k}^{(k)}) = t n_-(T_{P_k}^{(k)}), and T_{t P_k + r}^{(k)} ~ T_{t P_k}^{(k)} oplus (T_r^{(k)} - (2t/(tk+1)) w_r w_r^T). Third (Theorem 4.1 and Corollary 4.2), exact finite-DFT interval counting on the factorized Toeplitz symbol 2 sin(k theta/2) cos(h theta/2)/sin(theta/2) and two-line Cauchy-interlacing pinching prove n_-(T_{L_k}^{(k)}) = (k-1)^2/2 (odd k) and n_-(T_{P_k}^{(k)}) = k(k-2)/4 (even k), yielding purely algebraically the exact rational positive-inertia density rho_+(k) = (k-1)/(4k) (odd k), (k-2)/(4(k-1)) (even k), converging to 1/4, and clarifying sporadic nullities via the Border-Schur Jump Law. Universal scalar cores are formalized in standalone Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and certified across 621 exact integer/rational checks in an AST-audited zero-float Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Eigenvalue Inertia, Universal Graham–Pollak
Thresholds, and Periodic Sylvester
Block-Congruence Decomposition of k-Path Distance
Matrices D(P k n )
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We establish the exact Graham–Pollak inertia phase boundary nGP(k), exact periodic
Sylvester block-congruence decompositions of T (k) N (and −D(P k n ) for odd k), exact peri-
odic negative-inertia increments, the exact rational positive-inertia density ρ+(k), and the
Border-Schur Jump Law for the n × n distance matrix D(P k n ) of the k-th power of a path
P k n (k ≥ 2, n ≥ 2), addressing Open Problem 2 of Frontier F84 [5] in a self-contained
framework built on the SLn(Z) congruence −P (k) n D(P k n )(P (k) n )T = B(k) n−1 = ( T (k) n−1 −1n−1 −1T n−1 0 )
(proved in Appendix A). First (Theorem 2.3), we determine the complete Graham–Pollak
phase boundary nGP(k): for k = 2, T (2) N ≻ 0 recovers In(D(P 2 n )) = (1, 0, n − 1) for all
n ≥ 2 (consistent with the linear 2-tree result of [3]); for all k ≥ 3, orthogonal symmetry
decompositions prove T (k) k+1 ≻ 0 (det T (k) k+1 = 4), det T (k) k+2 = 7−k, and det B(k) k+2 = k −8. Con-
sequently, D(P k n ) satisfies strict Graham–Pollak inertia (1, 0, n − 1) for all 2 ≤ n ≤ k + 2; at
k = 8, n = 11 yields a boundary sporadic nullity In(D(P 8 11)) = (1, 1, 9); and for every k ≥ 9,
Graham–Pollak inertia breaks sharply at n = k +3 directly to nonsingular (2, 0, k +1), along-
side exact small-k thresholds nGP(k) ∈ {8, 9, 10} for 3 ≤ k ≤ 8. Second (Theorem 3.1),
we prove exact periodic Sylvester block-congruence decompositions: for every odd k ≥ 3
(h := k − 1, Lk := 2kh), the period block T (k) Lk satisfies det T (k) Lk = 1, ET (T (k) Lk )−1E = 0,
1T Lk (T (k) Lk )−1E = 0, and 1T Lk (T (k) Lk )−11Lk = h, yielding the exact global congruence
T (k) tLk +r ∼ ( T (k) Lk )⊕t ⊕ T (k) r , −D(P k tLk +r+1) ∼ ( T (k) Lk )⊕t ⊕ ( T (k) r −1r −1T r −th )
for all t ≥ 0 and r ≥ 1; for every even k ≥ 2 (Pk := kh), the explicit closed-form vec-
tor (yL)i := (−1)i(k − ⌊i/h⌋) solves T (k) Pk yL = (k + 1)vL directly and yields via Sherman–
Morrison induction the exact rank-1 congruence T (k) tPk +r ∼ T (k) tPk ⊕ ( T (k) r − 2t tk+1 wr wT r ) with
det T (k) tPk = tk + 1 and n−(T (k) tPk ) = t n−(T (k) Pk ) for all t ≥ 1. Third (Theorem 4.1 &
Corollary 4.2), factoring the Toeplitz symbol fk(θ) = 2 sin( k 2 θ) cos( h 2 θ) sin(θ/2) , counting negative
circulant DFT eigenvalues elementarily, and applying a two-line Cauchy-interlacing pinch-
ing argument C (k) P → T (k) P −h → T (k) P yields exact closed-form periodic inertia increments
n−(T (k) Lk ) = (k−1)2 2 (odd k) and n−(T (k) Pk ) = k(k−2) 4 (even k), proving purely algebraically the
universal rational positive-inertia density
lim
n→∞
n+(D(P k n ))
n = ρ+(k) =



k − 1
4k , k ≥ 3 odd,
k − 2
4(k − 1) , k ≥ 2 even,
lim
k→∞
ρ+(k) = 1 4 ,
1
AIRR.SCIENCE  ·  ARR-2026-4774FZYGYV8RYR5C v1  [Mathematics]  2 Dec 2026

and clarifying via the Border-Schur Jump Law n+(D(P k n )) − n−(T (k) n−1) ∈ {0, 1} the spectral
mechanism of sporadic nullities such as k = 6, n = 13 and k = 8, n = 11 (leaving general re-
mainder inertias, even-k rank-1 remainder stability, and full sporadic-nullity classification as
explicit open problems). Universal scalar determinant, pinching, parity, and Möbius-update
identities are formalized constructively in standalone Lean 4.36.0 (zero Classical.choice,
zero sorryAx, -DwarningAsError=true), and all matrix congruences, exact-Q symmetric
inertias, and DFT counts are certified across 621 exact integer/rational checks in a zero-float
Python suite.
1 Introduction
In their celebrated 1971 study of loop switching, Graham and Pollak [8] proved that the distance
matrix D(T ) of every tree T on n ≥ 2 vertices has determinant det D(T ) = (−1)n−1(n − 1)2n−2
and exact eigenvalue inertia In(D(T )) := (n+, n0, n−) = (1, 0, n − 1) — one positive eigenvalue
and n − 1 negative eigenvalues. Understanding which non-tree graph families preserve the
Graham–Pollak inertia (1, 0, n − 1), when positive inertia first exceeds 1, and how n+(D(G))
scales with n is a core problem in distance spectral graph theory [7, 2, 1].
For the k-th power of a path P k n (k ≥ 2, n ≥ 2), whose distance matrix has entries D(P k n )i,j =
⌈|i−j|/k⌉, recent work in Frontiers F82–F84 [4, 6, 5] developed a complete integral Smith Normal
Form (SNF) theory via the exact SLn(Z) congruence
−P (k) n D(P k n )(P (k) n )T = B(k) n−1 :=
(
T (k) n−1 −1n−1
−1T n−1 0
)
, (1)
where (T (k) N )i,j := 2δi,j + 10<|i−j|≤h (N := n − 1, h := k − 1) is the symmetric (2h + 1)-banded
Toeplitz matrix with 2 on the diagonal and 1 on the first h off-diagonals. While [4, 6, 5] ex-
ploited (1) for unimodular equivalence and distance SNF [10], the identity (1) is simultaneously
a symmetric congruence over Z. By Sylvester’s Law of Inertia,
n+
(
D(P k n ) ) = n− ( B(k) n−1 ) , n0 ( D(P k n ) ) = n0 ( B(k) n−1 ) , n− ( D(P k n ) ) = n+ ( B(k) n−1 ) . (2)
This observation addresses Open Problem 2 of [5] and reveals a rigid algebraic architecture
governing the threshold, periodic block-congruence structure, and asymptotic positive-inertia
density of D(P k n ) for every k ≥ 2:
• Section 2 (Theorem 2.3): We determine the exact Graham–Pollak inertia phase bound-
ary nGP(k) for every k ≥ 2, proving that D(P 2 n ) satisfies (1, 0, n − 1) for all n ≥ 2 (re-
covering the linear 2-tree case of [3]), that T (k) k+1 ≻ 0 (det = 4), det T (k) k+2 = 7 − k, and
det B(k) k+2 = k − 8 for all k ≥ 3, so nGP(k) = k + 2 universally for every k ≥ 9 (breaking
directly to nonsingular (2, 0, k + 1) at n = k + 3), while k = 8 exhibits a boundary sporadic
nullity at n = 11.
• Section 3 (Theorem 3.1): We prove exact periodic Sylvester block-congruence decom-
positions of T (k) N (and −D(P k n ) for odd k): an exact direct-sum splitting over Lk := 2kh for
all odd k ≥ 3, and an exact Sherman–Morrison rank-1 splitting of T (k) N over Pk := kh for
all even k ≥ 2 driven by the explicit closed-form integer solution (yL)i = (−1)i(k − ⌊i/h⌋)
of T (k) Pk yL = (k + 1)vL.
• Section 4 (Theorem 4.1, Corollary 4.2, Proposition 4.3): Using the factorized
Toeplitz symbol fk(θ) =
2 sin( k 2 θ) cos( h 2 θ)
sin(θ/2) , exact integer interval counting on the circulant
C(k) P , and a two-line Cauchy-interlacing pinching argument C(k) P → T (k) P −h → T (k) P , we
prove the exact closed-form periodic inertia increments n−(T (k) Lk ) = (k − 1)2/2 (odd k)
2

and n−(T (k) Pk ) = k(k − 2)/4 (even k), deduce the exact rational positive-inertia density ρ+(k) purely algebraically (without appealing to Szegő’s analytic limit theorem), and
characterize the border-Schur mechanism of sporadic nullities.
• Section 5 & Appendix A: We document our standalone constructive Lean 4.36.0 core,
our 621-check zero-float exact-Q Python verification suite (using exact symmetric 1 ×
1/2 × 2 congruence over Q with zero floating-point tolerances), and the self-contained
proof of (1) and the k × k determinant/nullity bridge.
2 Universal Graham–Pollak Inertia Thresholds for All k ≥ 2
For any real symmetric matrix M , let In(M ) = (n+(M ), n0(M ), n−(M )) denote its numbers
of strictly positive, zero, and strictly negative eigenvalues. We recall Haynsworth’s inertia
additivity formula [9]: if M =
( A B
BT C
)
is symmetric with A nonsingular, then M is congruent
to A ⊕ (C − BT A−1B) and hence In(M ) = In(A) + In(C − BT A−1B).
Proposition 2.1 (Strict Positive Definiteness of T (k) k+1). For every integer k ≥ 2, the (k + 1) ×
(k + 1) matrix T (k) k+1 is strictly positive definite with det(T (k) k+1) = 4. Consequently, T (k) N ≻ 0 for
all 1 ≤ N ≤ k + 1, and D(P k n ) satisfies strict Graham–Pollak inertia In(D(P k n )) = (1, 0, n − 1)
for all 2 ≤ n ≤ k + 2.
Proof. Index rows and columns by {0, 1, . . . , k}. Since h = k − 1, every pair (i, j) satisfies
|i − j| ≤ h except the single corner pair (0, k), so
T (k) k+1 = Ik+1 + 1k+11T k+1 − (e0eT k + ekeT 0 ).
Decompose Rk+1 orthogonally into three T (k) k+1-invariant subspaces:
1. Wanti := span{e0 − ek}: T (k) k+1(e0 − ek) = (1 + 0 + 1)(e0 − ek) = 2(e0 − ek), giving eigenvalue
2 > 0 (multiplicity 1).
2. Wint := {x ∈ Rk+1 : x0 = xk = 0, ∑k−1 i=1 xi = 0} (dimension k − 2, empty at k = 2):
T (k) k+1x = x, giving eigenvalue 1 > 0 (multiplicity k − 2).
3. Wsym := span{u1, u2} with orthonormal basis u1 := (e0 + ek)/
√
2 and u2 := 1√ k−1 ∑k−1 i=1 ei:
direct inner products yield
T (k) k+1 ⏐⏐ Wsym = ( 2 √ 2(k − 1)√ 2(k − 1) k ) ,
whose trace is k + 2 > 0 and determinant is 2k − 2(k − 1) = 2 > 0.
Thus every eigenvalue of T (k) k+1 is strictly positive, and det(T (k) k+1) = 2 · 1k−2 · 2 = 4. By Cauchy
Interlacing, every principal submatrix T (k) N (1 ≤ N ≤ k + 1) is strictly positive definite; by
Haynsworth’s formula [9], B(k) N ∼ T (k) N ⊕ [−1T N (T (k) N )−11N ] has inertia (N, 0, 1), so (2) gives
In(D(P k n )) = (1, 0, n − 1) for all 2 ≤ n := N + 1 ≤ k + 2.
Proposition 2.2 (Exact Threshold Determinants at N = k + 2). For every integer k ≥ 3,
det
(
T (k) k+2 ) = 7 − k, det ( B(k) k+2 ) = k − 8. (3)
Proof. On {0, 1, . . . , k + 1}, the only pairs with |i − j| > h = k − 1 are (0, k), (0, k + 1), and
(1, k + 1). Decompose Rk+2 orthogonally into three T (k) k+2-invariant subspaces:
3

1. Wint := {x : x0 = x1 = xk = xk+1 = 0, ∑k−1 i=2 xi = 0} (dimension k − 3, empty at k = 3):
T (k) k+2x = x, giving eigenvalue 1 with determinant 1.
2. Wanti := span{w1, w2} with orthonormal basis w1 := (e0 − ek+1)/
√
2 and w2 := (e1 −
ek)/
√
2: since (1, k) is inside the band while (0, k), (0, k + 1), (1, k + 1) are outside, direct
computation gives T (k) k+2w1 = 2w1 + w2 and T (k) k+2w2 = w1 + w2, so
T (k) k+2 ⏐⏐ Wanti = (2 1 1 1 ) ,
which is strictly positive definite with determinant 1.
3. Wsym := span{u1, u2, u3} with orthogonal vectors u1 := e0 + ek+1 (‖u1‖2 = 2), u2 :=
e1 + ek (‖u2‖2 = 2), and u3 := ∑k−1 i=2 ei (‖u3‖2 = k − 2). The Gram matrix Asym :=
(⟨ua, T (k) k+2ub⟩)1≤a,b≤3 is
Asym =


4 2 2(k − 2)
2 6 2(k − 2)
2(k − 2) 2(k − 2) (k − 2)(k − 1)

 .
Dividing by ‖u1‖2‖u2‖2‖u3‖2 = 4(k − 2) (factoring 2, 2, k − 2 from rows 1, 2, 3) yields
det
(
T (k) k+2 ) = det


2 1 k − 2
1 3 k − 2
2 2 k − 1

 = 2(k + 1) − (3 − k) − 4(k − 2) = 7 − k.
Finally, 1k+2 = u1 + u2 + u3 ∈ Wsym is orthogonal to Wint ⊕ Wanti, so bordering T (k) k+2 by −1k+2
acts exclusively on Wsym ⊕ span{elast}. Dividing rows 1, 2, 3 by 2, 2, k − 2 again gives
det
(
B(k) k+2 ) = det


2 1 k − 2 −1
1 3 k − 2 −1
2 2 k − 1 −1
−2 −2 −(k − 2) 0

 .
Adding row 4 to row 3 replaces row 3 by (0, 0, 1, −1), and then adding column 3 to column 4
replaces row 3 by (0, 0, 1, 0). Expanding along row 3 leaves the 3 × 3 cofactor
det
(
B(k) k+2 ) = det


2 1 k − 3
1 3 k − 3
−2 −2 −(k − 2)

 = (k−3)(−2+6)−(k−3)(−4+2)−(k−2)(6−1) = k−8.
Theorem 2.3 (Universal Graham–Pollak Inertia Phase Boundary). For each integer k ≥ 2, let
nGP(k) denote the largest integer n such that In(D(P k m)) = (1, 0, m − 1) holds for all 2 ≤ m ≤ n
(or ∞ if it holds for all m ≥ 2). Then:
(a) For k = 2, nGP(2) = ∞: In(D(P 2 n )) = (1, 0, n − 1) for all n ≥ 2.
(b) For 3 ≤ k ≤ 8, the exact thresholds are nGP(3) = 9, nGP(4) = 8, nGP(5) = 9, and
nGP(6) = nGP(7) = nGP(8) = 10. At k = 8, n = 11 exhibits a boundary sporadic nullity
In(D(P 8 11)) = (1, 1, 9) despite T (8) 10 being nonsingular with In(T (8) 10 ) = (9, 0, 1).
(c) For every k ≥ 9, nGP(k) = k+2 universally: In(D(P k n )) = (1, 0, n−1) for all 2 ≤ n ≤ k+2,
and at n = k + 3 Graham–Pollak inertia breaks immediately to the nonsingular signature
In(D(P k k+3)) = (2, 0, k + 1).
4

4 6 8 10 12 14
Path power k
−8
−6
−4
−2
0
2
4
6
Exact integer determinant
k = 7: det T = 0 k = 8: det B = 0 (n = 11)
(a) Exact Threshold Determinants (Prop. 2.2)
det(T(k) k + 2) = 7 − k
det(B(k) k + 2) = k − 8
4 6 8 10 12 14
Path power k
2
4
6
8
10
12
14
16
18
Largest n with strict inertia (1, 0, n − 1)
(b) Exact Graham--Pollak Phase Boundary nGP(k) (Thm. 2.3)
Universal bound n = k + 2 (T(k) k + 1 ≻ 0)
Small-k regime 3 ≤ k ≤ 8
Universal regime k ≥ 9: nGP(k) = k + 2
Strict Graham--Pollak (1, 0, n − 1)
Figure 1: Theorem 2.3 and Proposition 2.2: (a) exact threshold determinants det T (k) k+2 = 7 − k
and det B(k) k+2 = k − 8 crossing zero at k = 7 and k = 8; (b) exact Graham–Pollak phase
boundary nGP(k) merging onto the universal line k + 2 for all k ≥ 9.
Proof. (a) For k = 2, T (2) N is the symmetric tridiagonal matrix with 2 on the diagonal and 1 on
the sub- and super-diagonals, whose eigenvalues are 2 + 2 cos( jπ N +1 ) > 0 (1 ≤ j ≤ N ). Thus
T (2) N ≻ 0 for all N ≥ 1, so Haynsworth’s formula and (2) yield In(D(P 2 n )) = (1, 0, n − 1) for all
n ≥ 2 (consistent with the linear 2-tree result of Cheng and Lin [3]).
(c) Fix k ≥ 8. By Proposition 2.1, T (k) k+1 ≻ 0 is a principal (k + 1) × (k + 1) submatrix
of T (k) k+2, so by Cauchy Interlacing T (k) k+2 has at least k + 1 strictly positive eigenvalues. By
Proposition 2.2, det(T (k) k+2) = 7 − k < 0, which forces exact inertia In(T (k) k+2) = (k + 1, 0, 1).
Applying Haynsworth’s formula to B(k) k+2 yields the scalar Schur complement
sk := −1T k+2 ( T (k) k+2 )−11k+2 = det B(k) k+2
det T (k) k+2 = k − 8 7 − k .
For every k ≥ 9, sk < 0, so In(B(k) k+2) = (k + 1, 0, 2) and (2) gives In(D(P k k+3)) = (2, 0, k + 1).
Combined with Proposition 2.1 for 2 ≤ n ≤ k + 2, this proves nGP(k) = k + 2. At k = 8, s8 = 0
gives In(B(8) 10 ) = (9, 1, 1) and In(D(P 8 11)) = (1, 1, 9), proving nGP(8) = 10.
(b) For 3 ≤ k ≤ 7, exact symmetric congruence over Q (Suite 1 of Section 5) verifies
In(D(P k n )) = (1, 0, n − 1) for all 2 ≤ n ≤ nGP(k) and In(D(P k nGP(k)+1)) = (1, 1, nGP(k) − 1) at
the first singular point (n = 10, 9, 10, 11, 11 for k = 3, 4, 5, 6, 7, respectively).
3 Exact Periodic Sylvester Block-Congruence Decomposition
We now prove that T (k) N and B(k) N admit exact periodic block-congruence decompositions valid
for all k ≥ 2 and all N ≥ 1. Recall from Appendix A that T (k) N = U1(IN + AB)L1 with
U1, L1 ∈ SLN (Z), so det T (k) N = det(Ih+BA) and dim ker T (k) N = dim ker(Ih+BA), where Ih+BA
is the leading h×h principal submatrix of the k×k kernel M uni full (N, k) = diag(Ih, 0)+∑N −1 s=0 usvT s
defined in (11)–(12).
For any integers M ≥ h and r ≥ 1, partition T (k) M +r into its leading M × M block T (k) M ,
5

trailing r × r block T (k) r , and off-diagonal coupling EM,r ∈ {0, 1}M ×r:
T (k) M +r =
(
T (k) M EM,r
ET M,r T (k) r
)
, (EM,r)M −h+a, b = 1a≥b (0 ≤ a < h, 0 ≤ b < min(h, r)),
with all other entries of EM,r equal to 0. For even k ≥ 2, define the indicator vector wr ∈ {0, 1}r
by (wr)b := 1b<h and 2|b (0 ≤ b < r), and write wL := wh = (1, 0, 1, 0, . . . , 1)T ∈ {0, 1}h and
c := (1, −1, 1, −1, . . . , 1)T ∈ {±1}h.
Theorem 3.1 (Exact Periodic Sylvester Block-Congruence Decomposition). Let k ≥ 2 and
h := k − 1.
(a) (Odd k ≥ 3, Exact Direct-Sum Congruence) Set Lk := 2kh. Then det(T (k) Lk ) = 1,
ET Lk ,r(T (k) Lk )−1ELk ,r = 0, 1T Lk (T (k) Lk )−1ELk ,r = 0, and 1T Lk (T (k) Lk )−11Lk = h. Consequently, for every t ≥ 0 and every r ≥ 1, there exist exact symmetric congruences over Q:
T (k) tLk +r ∼ ( T (k) Lk )⊕t ⊕ T (k) r , −D(P k tLk +r+1) ∼ ( T (k) Lk )⊕t ⊕
(
T (k) r −1r
−1T r −th
)
. (4)
In particular, n−(T (k) tLk +r) = t n−(T (k) Lk ) + n−(T (k) r ) and n0(T (k) tLk +r) = n0(T (k) r ) identically for all t ≥ 0 and r ≥ 1.
(b) (Even k ≥ 2, Exact Rank-1 Sherman–Morrison Congruence) Set Pk := kh. Then
for every t ≥ 1 and every r ≥ 1, the matrix T (k) tPk is nonsingular with det(T (k) tPk ) =
tk + 1, exact negative inertia n−(T (k) tPk ) = t n−(T (k) Pk ), and exact rank-1 Schur coupling
ET tPk ,r(T (k) tPk )−1EtPk ,r = 2t tk+1 wrwT r , yielding the symmetric congruence
T (k) tPk +r ∼ T (k) tPk ⊕ ( T (k) r − 2t tk + 1 wrwT r ) . (5)
Proof. Part (a) (Odd k ≥ 3, h even). Since k is odd and 2h is even with gcd(k, 2h) = 1, as
s runs over 0, . . . , Lk − 1, (s mod k, s mod 2h) traverses (Z/kZ) × (Z/2hZ) bijectively. By (11),∑k−1
a=0 ua = −eh and ∑2h−1 b=0 vb = heh (as opposite parities of ⌊b/h⌋ cancel columns 0, . . . , h − 1
while contributing h to column h). Hence
M uni full (Lk, k) = diag(Ih, 0) + (−eh)(heT h ) = diag(Ih, −h).
By Proposition A.1, det(T (k) Lk ) = det(Ih) = 1 and det(B(k) Lk ) = det M uni full (Lk, k) = −h, so
1T Lk (T (k) Lk )−11Lk = − det B(k) Lk
det T (k) Lk = h.
Next, consider the last h terms s = Lk − h + j (0 ≤ j < h). Since s ≡ j + 1 (mod k) we
have us = −eh−1−j , while ⌊s/h⌋ = 2k − 1 is odd so vs = −eh−1−j ; thus usvT s = eh−1−j eT h−1−j .
Subtracting these h terms from M uni full (Lk, k) = diag(Ih, −h) cancels Ih identically:
M uni full (Lk − h, k) = diag(0h, −h). (6)
Therefore dim ker(T (k) Lk −h) = h and dim ker(B(k) Lk −h) = h. Let V ∈ R(Lk −h)×h be a basis of
ker(T (k) Lk −h). Since dim ker B(k) Lk −h = h = dim ker T (k) Lk −h, every vector in ker(T (k) Lk −h) must satisfy
6

1T Lk −hV = 0 (otherwise bordering by −1Lk −h would lower the nullity). Extend V by h zero
rows to ~V := ( V 0h ) ∈ RLk ×h. Writing T (k) Lk = ( T (k) Lk −h F F T T (k) h ) , we have
T (k) Lk ~V =
(
T (k) Lk −hV
F T V
)
=
( 0
F T V
)
.
Because T (k) Lk is invertible and rank( ~V ) = h, the h × h matrix F T V is invertible. Since ELk ,r =( 0
E0
)
is supported solely on the bottom h rows,
(T (k) Lk )−1ELk ,r = ~V (F T V )−1E0 =
(V (F T V )−1E0
0h×r
)
.
Because its bottom h rows vanish identically and 1T Lk −hV = 0, we obtain immediately
ET Lk ,r(T (k) Lk )−1ELk ,r = ET 0 · 0h×r = 0, 1T Lk (T (k) Lk )−1ELk ,r = (1T Lk −hV )(F T V )−1E0 = 0.
Taking the Schur complement of the leading block T (k) Lk in T (k) Lk +N and B(k) Lk +N therefore gives
T (k) Lk +N ∼ T (k) Lk ⊕ T (k) N and B(k) Lk +N ∼ T (k) Lk ⊕ ( T (k) N −1N −1T N −h ) ; iterating t times yields (4) and the exact inertia additivity.
Part (b) (Even k ≥ 2, h odd). Step 1 (Leading h × h block at Pk and Pk − h). Since k is
even and h = k −1 is odd, gcd(k, h) = 1, and for every 0 ≤ s < Pk = kh, s = ⌊s/h⌋h+ (s mod h)
implies ⌊s/h⌋ ≡ (s mod k) − (s mod h) (mod 2). Hence (−1)⌊s/h⌋ = (−1)s mod k(−1)s mod h, so
the top-left h × h block of ∑Pk −1 s=0 usvT s factors via CRT as
(k−1∑
a=0
(−1)a(ua)0..h−1
)(h−1∑
b=0
(−1)beT h−1−b
)
=
(h−1∑
i=0
(
1 + (−1)i) ei
)(h−1∑
j=0
(−1)j eT j
)
= 2wLcT .
Thus M uni full (Pk, k)0..h−1, 0..h−1 = Ih + 2wLcT , and by the matrix determinant lemma
det
(
T (k) Pk ) = det(Ih + 2wLcT ) = 1 + 2cT wL = 1 + 2 · k 2 = k + 1.
Subtracting the last h terms s = Pk − h + j (0 ≤ j < h, where ⌊s/h⌋ = k − 1 is odd so
usvT s = eh−1−j eT h−1−j ) removes Ih identically, leaving M uni full (Pk − h, k)0..h−1, 0..h−1 = 2wLcT of
exact rank 1. Hence
dim ker
(
T (k) Pk −h ) = h − 1. (7)
Step 2 (Explicit closed-form solution T (k) Pk yL = (k + 1)vL). Define vL, yL ∈ ZPk by vL :=
(wT L , 0, . . . , 0)T and
(yL)i := (−1)i( k − ⌊i/h⌋ ) (0 ≤ i < kh). (8)
Write i = qh + r (0 ≤ q < k, 0 ≤ r < h) and evaluate (T (k) Pk yL)i = (yL)i + ∑min(kh−1,i+h) j=max(0,i−h) (yL)j .
Because h is odd, every alternating block of even length sums to 0, every alternating block of
odd length equals its first entry, and the full block q sums to (−1)qh(k − q):
• For interior 1 ≤ q ≤ k − 2: the sum splits into block q − 1 (length h − r), full block q,
and block q + 1 (length r + 1). If r is odd, both h − r and r + 1 are even (so blocks q ± 1
vanish) and (yL)i = −(−1)qh(k − q) cancels block q, giving 0. If r is even, h − r and r + 1
are odd, giving (−1)qh[ (k − q) + (k − q) − (k − q + 1) − (k − q − 1) ] = 0.
• For q = k − 1 (right end): block q + 1 is absent, which agrees with k − (q + 1) = 0 in the
interior formula, giving 0 for all 0 ≤ r < h.
7

• For q = 0 (left end): block q − 1 is absent. If r is odd, (yL)r = −k cancels block 0 (+k)
and block 1 (0), giving 0. If r is even, (yL)r + block 0 + block 1 = k + k − (k − 1) = k + 1.
Hence T (k) Pk yL = (k + 1)vL identically. Three identities follow at once:
1. vT L (T (k) Pk )−1vL = 1 k+1 vT L yL = 1 k+1 · k 2 · k = k2 2(k+1) .
2. On the last block q = k − 1, (yL)(k−1)h+a = (−1)h+a = (−1)a+1, so for ER := EPk ,h:
(
ET R (T (k) Pk )−1vL ) b = 1 k + 1 h−1∑ a=b (−1)a+1 = − 1 k + 1 (wL)b =⇒ ET R (T (k) Pk )−1vL = − 1 k + 1 wL.
3. By centrosymmetry (J T (k) Pk J = T (k) Pk ), yR := J yL satisfies T (k) Pk yR = (k + 1)vR, where vR :=
J vL = (0, . . . , 0, wT L )T (as wL is palindromic). Notice that ERc = vR because (E0c)a =∑a
b=0(−1)b = (wL)a. Let V ∈ R(Pk −h)×(h−1) be a basis of ker(T (k) Pk −h) (dimension h − 1
by (7)), extended to ~V := ( V 0h ) . Then T (k) Pk ~V = ( 0 F T V ) has rank h−1 inside {0}Pk −h ×Rh, so
rank(ET R (T (k) Pk )−1ER) ≤ 1 (every vector x ∈ Rh with E0x ∈ im(F T V ) yields (T (k) Pk )−1ERx
supported outside the bottom h rows, hence ET R (T (k) Pk )−1ERx = 0). Furthermore, since yL
and yR satisfy yT R ( 0 F T V ) = (k+1)vT R ~V = 0, the unique surviving direction in ET R (T (k) Pk )−1ER
is orthogonal to im(E−1 0 F T V ); evaluating against x = c (where ERc = vR and wT L c = k/2)
gives ET R (T (k) Pk )−1ERc = 1 k+1 ET R yR = 1 k+1 (ET R J yL): directly, on the last block q = k − 1
we have (yR)(k−1)h+a = (yL)h−1−a = (−1)ak, so (ET R yR)b = k ∑h−1 a=b (−1)a = k(wL)b.
Thus ET R (T (k) Pk )−1ER is symmetric of rank 1 mapping c ↦→ k k+1 wL = 2 k+1 (wT L c)wL, which uniquely forces
ET R (T (k) Pk )−1ER = 2 k + 1 wLwT L .
Step 3 (Sherman–Morrison induction on t ≥ 1). We prove by induction on t ≥ 1 that
det(T (k) tPk ) = tk+1, n−(T (k) tPk ) = t n−(T (k) Pk ), and ET tPk ,h(T (k) tPk )−1EtPk ,h = αtwLwT L where αt := 2t tk+1 .
The base case t = 1 was just established. Assume the claim holds for t, and partition T (k) (t+1)Pk =
( T (k) tPk E
ET T (k) Pk
)
. By the induction hypothesis, the Schur complement of T (k) tPk is St := T (k) Pk − αtvLvT L .
By the matrix determinant lemma and Step 2(1), for every λ ∈ [0, αt]:
det
(
T (k) Pk −λvLvT L ) = (k+1) ( 1−λ k2 2(k + 1) ) ≥ (k+1) ( 1− 2t tk + 1 · k2 2(k + 1) ) = (t + 1)k + 1 tk + 1 > 0.
Because the determinant never vanishes along the continuous path λ ∈ [0, αt], St has the exact
same inertia as T (k) Pk , giving
det
(
T (k) (t+1)Pk ) = (tk + 1) · (t + 1)k + 1 tk + 1 = (t + 1)k + 1, n− ( T (k) (t+1)Pk ) = (t + 1) n− ( T (k) Pk ) .
Finally, by the Sherman–Morrison formula and Step 2(1)–(3), the trailing coupling of T (k) (t+1)Pk
is ET R S−1 t ER:
ET R S−1 t ER = ET R (T (k) Pk )−1ER + αt 1 − αt k2 2(k+1) ( ET R (T (k) Pk )−1vL )( ET R (T (k) Pk )−1vL )T
=
( 2
k + 1 + 2t (k + 1)((t + 1)k + 1) ) wLwT L = 2(t + 1) (t + 1)k + 1 wLwT L ,
completing the induction and proving (5) (restricting wL to the first min(h, r) coordinates gives
wr).
8

4 Exact Finite-DFT Inertia, Cauchy Pinching, and Rational
Density
For k ≥ 2 (h := k − 1), set P := Lk = 2kh if k is odd and P := Pk = kh if k is even. Define the
P × P symmetric circulant matrix C(k) P by adding 1 to the diagonal and 1 to (i, (i + ℓ) mod P )
for each −h ≤ ℓ ≤ h (which coincides with the wrapped (2h + 1)-banded Toeplitz matrix for all
k ≥ 3, and equals
( 2 2
2 2
)
at k = 2). Its eigenvalues are λj = fk(2πj/P ) (0 ≤ j < P ), where the
Toeplitz symbol factors identically by sum-to-product trigonometry:
fk(θ) = 2 + 2
h∑
ℓ=1
cos(ℓθ) = 1 + sin
(
(k − 1 2 )θ )
sin(θ/2) = 2 sin
( k
2 θ
)
cos
( h
2 θ
)
sin(θ/2) . (9)
Theorem 4.1 (Exact Finite-DFT Inertia and Cauchy-Interlacing Pinching). For every integer
k ≥ 2 (h := k − 1):
(a) (Odd k ≥ 3, Lk = 2kh) The circulant C(k) Lk has n0(C(k) Lk ) = 2h and n−(C(k) Lk ) = (k−1)(k−3) 2 . Furthermore,
n−
(
T (k) Lk −h ) = (k − 1)(k − 3) 2 , n− ( T (k) Lk ) = (k − 1)2 2 .
(b) (Even k ≥ 2, Pk = kh) The circulant C(k) Pk has n0(C(k) Pk ) = 2h − 1 and n−(C(k) Pk ) =
(k−2)(k−4)
4 (for k ≥ 4; 0 at k = 2). Furthermore,
n−
(
T (k) Pk −h ) = (k − 2)(k − 4) 4 (k ≥ 4), n− ( T (k) Pk ) = k(k − 2) 4 (k ≥ 2).
Proof. Step 1 (Exact Finite-DFT Sign Count of C(k) P ). At j = 0, λ0 = fk(0) = 2k > 0.
For 1 ≤ j < P , sin(πj/P ) > 0, so by (9) the sign of λj equals the sign of sin(kπj/P ) cos(hπj/P ),
with λP −j = λj .
• Odd k = 2m + 1 (m ≥ 1, h = 2m, P = 2kh, P/2 = kh): At the midpoint j = kh,
λkh = fk(π) = 2 > 0. On 1 ≤ j < kh, the zeros of cos( πj 2k ) are aℓ := (2ℓ − 1)k and the
zeros of sin( πj 2h ) are bℓ := 2ℓh (1 ≤ ℓ ≤ m). Since gcd(2h, k) = 1, these 2m zeros are
distinct, giving n0(C(k) Lk ) = 2(2m) = 2h. Moreover, they strictly interlace:
bℓ − aℓ = 2(m − ℓ) + 1 > 0, aℓ+1 − bℓ = h + 2ℓ + 1 > 0.
Since sin( πj 2h ) cos( πj 2k ) > 0 on (0, a1) and flips sign at every simple zero, the strictly negative
indices in (0, kh) are precisely the open integer intervals (aℓ, bℓ) (1 ≤ ℓ ≤ m), containing∑m
ℓ=1(bℓ − aℓ − 1) = ∑m ℓ=1 2(m − ℓ) = m(m − 1) integers. Doubling by symmetry yields
n−(C(k) Lk ) = 2m(m − 1) = (k−1)(k−3) 2 .
• Even k = 2m (m ≥ 1, h = 2m − 1, P = kh, P/2 = mh): At the midpoint j = mh,
λmh = fk(π) = 0 (contributing 1 zero; at k = 2, this is the sole index j = 1, giving
n0 = 1, n− = 0). For m ≥ 2 on 1 ≤ j < mh, the zeros of cos( πj k ) are aℓ := (2ℓ − 1)m and
the zeros of sin( πj h ) are bℓ := ℓh (1 ≤ ℓ ≤ m − 1), which are distinct (since gcd(h, m) = 1
and 2ℓ − 1 < h), giving n0(C(k) Pk ) = 1 + 4(m − 1) = 2h − 1. They strictly interlace with bℓ − aℓ = m − ℓ > 0 and aℓ+1 − bℓ = m + ℓ > 0, so the negative indices in (0, mh) are
precisely (aℓ, bℓ) (1 ≤ ℓ ≤ m − 1), containing ∑m−1 ℓ=1 (m − ℓ − 1) = (m−1)(m−2) 2 integers.
Doubling yields n−(C(k) Pk ) = (m − 1)(m − 2) = (k−2)(k−4) 4 .
9

Step 2 (Two-Line Cauchy-Interlacing Pinching C(k) P → T (k) P −h). Because T (k) P −h is the
leading (P − h) × (P − h) principal submatrix of C(k) P (deleting the last h rows and columns
eliminates every wrap-around entry), Cauchy Interlacing gives both
n−
(
T (k) P −h ) ≤ n− ( C(k) P ) and n+ ( T (k) P −h ) ≤ n+ ( C(k) P ) .
However, by (6) and (7), the rank of T (k) P −h equals the rank of C(k) P identically in both parities:
n+
(
T (k) P −h ) +n− ( T (k) P −h ) =
{
(Lk − h) − h = Lk − 2h = n+(C(k) Lk ) + n−(C(k) Lk ), k odd,
(Pk − h) − (h − 1) = Pk − (2h − 1) = n+(C(k) Pk ) + n−(C(k) Pk ), k even.
Therefore both Cauchy-interlacing inequalities must be exact equalities, proving n−(T (k) P −h) =
n−(C(k) P ).
Step 3 (Hyperbolic-Pair Splitting T (k) P −h → T (k) P ). Write T (k) P = ( T (k) P −h F F T T (k) h ) , obtained
by bordering T (k) P −h by h rows and columns. In general, if a symmetric matrix A of nullity d
is bordered by h rows/columns to a nonsingular matrix M =
( A F
F T G
)
, choosing an orthogonal
basis splitting ker(A) from ker(A)⊥ shows that F T V (V a basis of ker(A)) must have full column
rank d; applying congruence to eliminate the invertible A|ker(A)⊥ block leaves a (d + h) × (d + h)
symmetric matrix with a d × d zero top-left block and rank-d off-diagonal border, which is
congruent to d hyperbolic pairs
( 0 1
1 0
)
(contributing d positive and d negative eigenvalues) plus
an (h − d) × (h − d) nonsingular block.
• For odd k: d = h, so h − d = 0 and all h zero eigenvalues split into h hyperbolic pairs,
giving
n−
(
T (k) Lk ) = n− ( T (k) Lk −h ) + h = (k − 1)(k − 3) 2 + (k − 1) = (k − 1)2 2 .
• For even k = 2m: d = h − 1 = 2m − 2 (at k = 2, T (2) 2 = ( 2 1 1 2 ) ≻ 0 directly), so
h − d = 1. The h − 1 zeros split into h − 1 hyperbolic pairs, leaving one nonzero scalar µ
with n−(T (k) Pk ) = n−(T (k) Pk −h) + (h − 1) + 1µ<0 = m(m − 1) + 1µ<0. Because m(m − 1) is
always even while det(T (k) Pk ) = k+1 > 0 (Theorem 3.1(b)), the sign (−1)m(m−1)+1µ<0 = +1
forces µ > 0, proving n−(T (k) Pk ) = m(m − 1) = k(k−2) 4 .
Corollary 4.2 (Purely Algebraic Positive-Inertia Density ρ+(k)). For every integer k ≥ 2,
lim
n→∞
n+
(
D(P k n ) )
n = ρ+(k) =



k − 1
4k , k ≥ 3 odd,
k − 2
4(k − 1) , k ≥ 2 even,
lim
k→∞
ρ+(k) = 1 4 . (10)
Proof. By (2) and Cauchy Interlacing on the rank-1 border B(k) N , |n+(D(P k N +1))−n−(T (k) N )| ≤ 1.
For odd k ≥ 3, write N = tLk + r (1 ≤ r ≤ Lk); Theorems 3.1(a) and 4.1(a) give n−(T (k) N ) =
t · (k−1)2 2 + O(k2), so dividing by N = t · 2k(k − 1) + O(k2) yields (k−1)2/2 2k(k−1) = k−1 4k . For even k ≥ 2,
write N = tPk + r (1 ≤ r ≤ Pk); Theorems 3.1(b) and 4.1(b) give n−(T (k) N ) = t · k(k−2) 4 + O(k2)
(since the trailing block T (k) r − 2t tk+1 wrwT r has size r ≤ Pk), so dividing by N = t· k(k − 1) + O(k2)
yields k(k−2)/4 k(k−1) = k−2 4(k−1) .
10

0.0 0.2 0.4 0.6 0.8 1.0
Normalized frequency θ/π
−2
−1
0
1
2
3
4
5
Toeplitz symbol fk(θ)
(a) Factorized Symbol 2sin(k 2θ)cos(h 2θ)/sin(θ 2)
k = 3 (ρ + = 1/6)
k = 5 (ρ + = 1/5)
k = 6 (ρ + = 1/5)
2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0
Path power k
0.00
0.05
0.10
0.15
0.20
0.25
Positive-inertia density ρ + (k) = limn→∞ n + (D(Pk n))/n (b) Exact Rational Positive-Inertia Density (Cor. 4.2)
Odd k: ρ + (k) = k − 1 4k
Even k: ρ + (k) = k − 2 4(k − 1)
Universal limit limk→∞ ρ + (k) = 1/4
Figure 2: Theorem 4.1 and Corollary 4.2: (a) factorized Toeplitz symbol fk(θ) with shaded
negative intervals (aℓ, bℓ); (b) exact rational positive-inertia density ρ+(k) converging monoton-
ically in pairs to 1/4.
Proposition 4.3 (Border-Schur Jump Law and Spectral Origin of Sporadic Nullities). For all
k ≥ 2 and n ≥ 2 (N := n − 1),
n+
(
D(P k n ) ) − n− ( T (k) N ) ∈ {0, 1}.
Specifically, whenever T (k) N is nonsingular, n+(D(P k n )) = n−(T (k) N )+1 if and only if 1T N (T (k) N )−11N >
0, whereas 1T N (T (k) N )−11N = 0 produces a sporadic nullity with n+(D(P k n )) = n−(T (k) N ) and
n0(D(P k n )) = 1 (e.g. k = 6, n = 13 where In(T (6) 12 ) = (10, 0, 2) and In(D(P 6 13)) = (2, 1, 10), and
k = 8, n = 11 where In(T (8) 10 ) = (9, 0, 1) and In(D(P 8 11)) = (1, 1, 9)).
Proof. By (2), n+(D(P k n )) = n−(B(k) N ). Because T (k) N is a principal N × N submatrix of B(k) N ,
Cauchy Interlacing immediately enforces n−(T (k) N ) ≤ n−(B(k) N ) ≤ n−(T (k) N ) + 1. When T (k) N
is nonsingular, Haynsworth’s formula gives B(k) N ∼ T (k) N ⊕ [−1T N (T (k) N )−11N ], so n−(B(k) N ) =
n−(T (k) N ) + 1 iff −1T N (T (k) N )−11N < 0, while 1T N (T (k) N )−11N = 0 yields n−(B(k) N ) = n−(T (k) N ) and
n0(B(k) N ) = 1.
5 Constructive Lean 4.36.0 Formalization and Exact-Q Verifica-
tion
5.1 Standalone Constructive Lean 4.36.0 Core
The module src/lean/KPathInertiaSylvesterCore.lean compiles cleanly under Lean 4.36.0 with
-DwarningAsError=true, zero Mathlib dependencies, zero Classical.choice, zero sorryAx, and
zero Lean.ofReduceBool (exhaustive #print axioms audit):
• thm1_graham_pollak_threshold_determinants_universal ([propext, Quot.sound]): proves
the scalar cofactor determinant formulas 2(2k − 2(k − 1)) = 4, 7 − k (vanishing iff k = 7,
negative for k ≥ 8), and (k −3)(−2 + 6) −(k −3)(−4 + 2) −(k −2)(6 −1) = k −8 (vanishing
iff k = 8, positive for k ≥ 9) underlying Propositions 2.1–2.2.
• thm2_exact_periodic_inertia_and_density_universal ([propext, Quot.sound]): proves the
universal Cauchy-pinching rank equalities, hyperbolic-pair splitting sums, even parity
11

5 10 15 20 25 30 35 40 45
Graph order n
0
2
4
6
8
10
Positive eigenvalue count n + (D(Pk n))
(a) Exact Periodic Inertia Staircases (Thms. 3.1 \& 4.1)
k = 2: n + = 1 (Δ = 0)
k = 3: Δ12n + = 2
k = 4: Δ12n + = 2
k = 5: Δ40n + = 8
k = 6: Δ30n + = 6
5 10 15 20 25 30
Graph order n
0
1
2
3
4
5
6
7
8Eigenvalue count
n = 13: 1TT−1 12 1 = 0
(b) Border-Schur Shift n + (D) − n − (T) ∈ {0, 1} (k = 6)
n + (D(P6 n ))
n − (T(6) n − 1)
Sporadic nullity n = 13: n + (D) = n − (T) = 2
Figure 3: (a) Exact periodic positive-inertia staircases n+(D(P k n )) for k = 2, 3, 4, 5, 6 illustrating
Theorem 3.1 and Theorem 4.1; (b) Border-Schur shift n+(D(P 6 n )) − n−(T (6) n−1) ∈ {0, 1} highlight-
ing the sporadic nullity n = 13 where 1T 12(T (6) 12 )−1112 = 0 (Proposition 4.3).
Table 1: Summary of standalone Lean 4.36.0 axiom audit and zero-float exact-Q Python verifi-
cation (data/f85_exact_verification.json).
Component / Suite Scope Certified Checks Status
Lean 4.36.0 thm1–thm3 Scalar determinant, pinching, and Möbius cores 3 univ. [propext, Quot.sound]
Lean 4.36.0 thm4 Concrete scalar boundary & increment checks 1 decide 0 axioms
Python Suite 1 Props. 2.1–2.2, Thm. 2.3: k = 2, Tk+1, Tk+2, Bk+2, nGP(3..8), D(P k k+3) 137 100% passed
Python Suite 2 Thm. 3.1: odd-k direct sum & even-k yL / rank-1 Schur 171 100% passed
Python Suite 3 Thm. 4.1: pure-integer DFT counts (k = 2..15) & exact-Q pinch 43 100% passed
Python Suite 4 Full-matrix D(P k n ) exact-Q inertia, k = 4, 6 remainder inv., n = 13 270 100% passed
Total Python AST audit: floats=0, true_divs=0 621 ALL PASSED
of m(m − 1), and cleared-denominator rational density identities 4k(2m2) = hLk and
4h(m(m − 1)) = (k − 2)Pk underlying Theorem 4.1 and Corollary 4.2.
• thm3_even_k_sherman_morrison_mobius_universal ([propext, Quot.sound]): proves the Sherman–
Morrison numerator identity (tk+1)(k+1)−tk2 = (t+1)k+1 > 0, the cleared-denominator
Möbius update 2((t + 1)k + 1) + 2t = 2(t + 1)(k + 1), and k2 − 1 = (k − 1)(k + 1) underlying
Theorem 3.1(b).
• thm4_finite_exact_certificates (zero axioms, decide): verifies concrete scalar boundary-
formula values (7 − k, k − 8 at k = 7, 8, 9) and periodic-increment arithmetic expressions
for k = 2, . . . , 10.
Honest scope statement: The Lean module formally certifies these scalar polynomial, parity,
divisibility, and cleared-denominator arithmetic identities; the orthogonal subspace decomposi-
tions, Sylvester/Sherman–Morrison matrix congruences, Cauchy-interlacing pinching, and exact
rational inertia computations of Theorems 2.3, 3.1, and 4.1 and Appendix A are proved ana-
lytically in this paper and independently certified across 621 exact integer/rational checks in
Python below.
5.2 Zero-Float Exact-Q Verification Suite
The script verify_kpath_inertia_sylvester.py (under src/python/) self-audits its abstract syn-
tax tree (float_literals = 0, true_divisions = 0) and computes exact matrix inertias over
12

Q via symmetric 1×1 and 2×2 hyperbolic-pair congruence using Python’s exact fractions.Fraction
(zero floating-point tolerances or rounding errors), certifying 621 exact assertions in data/f85_exact_verification.json
(Table 1):
• Suite 1 (Propositions 2.1–2.2 & Theorem 2.3, 137 checks): exact-Q inertia (1, 0, n−
1) of D(P 2 n ) (n = 2..20); det T (k) k+1 = 4 and T (k) k+1 ≻ 0 (k = 2..15); det T (k) k+2 = 7 − k and
det B(k) k+2 = k − 8 (k = 3..15); exact inertia of D(P k k+3) for k = 8..15; and exact small-
k thresholds nGP(k) together with the exact first-failure signature (1, 1, nGP(k) − 1) at
n = nGP(k) + 1 for k = 3..8.
• Suite 2 (Theorem 3.1, 171 checks): exact-Q verification for odd k ∈ {3, 5, 7} of
det T (k) Lk = 1, ET T −1 Lk E = 0, 1T T −1 Lk E = 0, and 1T T −1 Lk 1 = k − 1; exact integer verification
of T (k) Pk yL = (k + 1)vL (k ∈ {2, 4, 6, 8, 10}); and exact-Q verification of det T (k) tPk = tk + 1
and ET T −1 tPk E = 2t tk+1 wLwT L (k ∈ {2, 4, 6}, t ∈ {1, 2}).
• Suite 3 (Theorem 4.1, 43 checks): pure-integer modular sign count of sin(kπj/P ) cos(hπj/P )
for k = 2..15, plus exact-Q inertia of C(k) P , T (k) P −h, and T (k) P for k = 2..6.
• Suite 4 (Direct Full-Matrix Ground Truth & Even-k Remainder Invariance,
270 checks): direct exact-Q inertia of D(P k n ), B(k) n−1, and T (k) n−1 across two full periods of
k = 3 and k = 4, plus k = 5 (n = 2..18) and k = 6 (n = 2..16, explicitly certifying the
sporadic nullity n = 13 with In(T (6) 12 ) = (10, 0, 2) and In(D(P 6 13)) = (2, 1, 10)), together
with exact-Q verification of n−(T (k) r − 2t tk+1 wrwT r ) = n−(T (k) r ) across all 1 ≤ r ≤ 12
(t = 1, 2) for k = 4 and all 1 ≤ r ≤ 30 (t = 1) for k = 6.
6 Conclusion and Open Problems
Theorems 2.3, 3.1, and 4.1, together with Corollary 4.2 and Proposition 4.3, establish a self-
contained algebraic framework for the Graham–Pollak threshold, periodic Sylvester congruence
structure, exact period inertia increments, and rational positive-inertia density of k-path dis-
tance matrices D(P k n ). Two natural problems remain open:
1. Uniform Periodicity of n−(T (k) tPk +r) for Even k ≥ 4: Suite 4 confirms via exact-Q
congruence that n−(T (k) r − 2t tk+1 wrwT r ) = n−(T (k) r ) holds with zero exceptions across all
1 ≤ r ≤ Pk for k = 4 (t = 1, 2) and k = 6 (t = 1). Does n−(T (k) r − λwrwT r ) = n−(T (k) r )
hold on λ ∈ [0, 2/k) for all even k ≥ 4 and all 1 ≤ r ≤ Pk (requiring, whenever T (k) r
is singular, that wr ⊥ ker T (k) r and that the restricted determinant on ker(T (k) r )⊥ never
vanishes on [0, 2/k))?
2. Classification of Sporadic Nullities 1T N (T (k) N )−11N = 0: Beyond k = 6, n = 13 and the
universal threshold-boundary root k = 8, n = 11, classify all pairs (k, n) with nonsingular
T (k) n−1 and 1T n−1(T (k) n−1)−11n−1 = 0.
A Self-Contained Proof of the Bordered Toeplitz Congruence
and k × k Determinant/Nullity Bridge
For completeness, we include a condensed self-contained proof of (1) and the exact determi-
nant/nullity bridge between T (k) N , B(k) N , and M uni full (N, k) following [4].
13

For k ≥ 2 (h := k − 1) and s ≥ 0, define us, vs ∈ Zk and M uni full (N, k) ∈ Zk×k by
us :=
{∑h−1
i=0 ei − eh, k | s,
−eh−(s mod k), k ∤ s, vs := (−1)⌊s/h⌋eh−1−(s mod h) + 12|⌊s/h⌋ eh, (11)
M uni full (N, k) := diag(Ih, 0) +
N −1∑
s=0
usvT s (N ≥ 1). (12)
Proposition A.1 (Bordered Toeplitz Congruence and k × k Kernel Bridge [4]). For all k ≥ 2
and n ≥ 2 (N := n − 1, h := k − 1):
(a) Defining (P (k) n )i,j := δi,j − 1i<N δj, min(i+k,N ) ∈ SLn(Z), one has −P (k) n D(P k n )(P (k) n )T =
B(k) N entrywise.
(b) det(B(k) N ) = det(M uni full (N, k)) and dim ker(B(k) N ) = dim ker(M uni full (N, k)); moreover, letting
Mh(N, k) denote the leading h × h principal submatrix of M uni full (N, k), one has det(T (k) N ) =
det(Mh(N, k)) and dim ker(T (k) N ) = dim ker(Mh(N, k)).
Proof. (a) Let f (x) := ⌈|x|/k⌉ (x ∈ Z), so f (x) − f (x − k) = 1 (x ≥ k), 0 (0 < x < k), and
−1 (x ≤ 0). Set E := P (k) n D(P k n )(P (k) n )T and α(i) := min(i + k, N ). Then EN,N = f (0) = 0,
Ei,N = EN,i = f (N − i) − f (N − α(i)) = 1 (0 ≤ i < N ), and for 0 ≤ i ≤ j < N , Ei,j =
f (j − i) − f (α(i) − j) − f (α(j) − i) + f (α(j) − α(i)) = −(2δi,j + 10<j−i≤h) across all three cases
(j < N − k; i < N − k ≤ j; N − k ≤ i ≤ j).
(b) Factor T (k) N = UN LN with (UN )i,r := δr,i + δr,i+h and (LN )r,j := 10≤r−j≤h (0 ≤ i, j < N ,
0 ≤ r < N +h), partitioned as UN = [U1 U2] and LN =
(L1
L2
)
with U1, L1 ∈ SLN (Z) upper/lower
unitriangular. Setting A := U −1 1 U2, B := L2L−1 1 , u := U −1 1 1N , and vT := 1T N L−1 1 yields
U −1 1 T (k) N L−1 1 = IN + AB,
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
Block-unitriangular eliminations on
(
IN −A
B Ih
)
and
( IN −A −u
B Ih 0
−vT 0 0
)
yield SL(Z) equivalences (IN +
AB) ⊕ Ih ∼ IN ⊕ (Ih + BA) and
( IN +AB −u
−vT 0
)
⊕ Ih ∼ IN ⊕
( Ih+BA Bu
−vT A −vT u
)
. Evaluating column
c = N − 1 − s (0 ≤ s < N ) via (U −1 1 )c,i = (−1)(i−c)/h1i≥c, h|(i−c) and (L−1 1 )j,c = 1j≥c, k|(j−c) −
1j≥c+1, k|(j−c−1) identifies
( B·,c
−(vT )c
)
= us and (Ac,· uc) = vT s , giving ( Ih+BA Bu −vT A −vT u ) = M uni full (N, k)
and Ih + BA = Mh(N, k). Since SL(Z) equivalence preserves determinants and kernel dimen-
sions, part (b) follows.
Acknowledgments and AI Disclosure
This work was produced in collaboration with Google Antigravity, an agentic AI research as-
sistant, which assisted with algebraic exploration, Lean 4.36.0 formalization, exact-Q Python
verification, figure generation, and manuscript drafting. All mathematical statements, formal
proofs, and exact computational certificates were verified and are owned by the author.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
14

[3] Yen-Jen Cheng and Jephian C.-H. Lin. Graph families with constant distance determinant.
The Electronic Journal of Combinatorics, 25(4):P4.45, 2018.
[4] Lluis Eriksson. Universal full-matrix k × k Smith Normal Form collapse, exact even-k
terminal SNF pyramids, direct-sum GCD-circulant families, and complete closed-form SNF
of D(P 4 n ). AIRR.SCIENCE Record ARR-2026-31PJ1W2WBT8FSV8D (v1), 2026.
[5] Lluis Eriksson. Universal odd-k nonsingular 2-elementary torsion pyramids and complete
closed-form integral Smith Normal Forms of D(P 5 n ) and D(P 6 n ). AIRR.SCIENCE Record
ARR-2026-771SF3VWNH8WSTV9 (v1), 2026.
[6] Lluis Eriksson. Universal odd-k terminal SNF pyramids, even-k composite-h interior sub-
pyramids, and the complete 2-adic negacyclic dichotomy for all k-path distance matrices
D(P k n ). AIRR.SCIENCE Record ARR-2026-792TMPAHVB8D4T6V (v1), 2026.
[7] Ronald L. Graham and László Lovász. Distance matrix polynomials of trees. Advances in
Mathematics, 29(1):60–88, 1978.
[8] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching.
Bell System Technical Journal, 50(8):2495–2519, 1971.
[9] Emilie V. Haynsworth. Determination of the inertia of a partitioned Hermitian matrix.
Linear Algebra and its Applications, 1(1):73–81, 1968.
[10] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
15
