# Universal Even-k Secular Rank-2 Schur Reduction, Affine-Quadratic Determinant Law for All Even k-Paths D(P_n^k), Complete Factored Period-12 Classification of D(P_n^4), and Parity-Decoupling Congruence

- **AIRR ID:** `ARR-2026-16T6MY70D68G3A3S` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Resolving Open Problem OP1 of ARR-2026-7330ZWVEDQ82W8A1 in complete generality across every even k-path P_n^k (k >= 2 even, h = k - 1 odd, period P_k = k(k - 1)), we prove unconditionally that det(D(P_{n + t P_k}^k)) is affine-quadratic in t on every residue class modulo P_k (n >= 2k), derive explicit four-determinant formulas for all three quadratic coefficients, and settle the complete period-12 determinant law for D(P_n^4). First, for the banded Toeplitz core T_{t P_k}^{(k)} (k >= 2 even, t >= 1), we prove det(T_{t P_k}^{(k)}) = 1 + kt, construct an explicit alternating staircase vector z solving T_{t P_k}^{(k)} z = (1 + kt) w_left, prove via the double root z = -1 of p_k(z) that the top-left and bottom-right h x h inverse corners collapse to the pure rank-1 matrix (2t/(1 + kt)) sigma_h sigma_h^T, and construct a pure +/-1 periodic sign-flip vector Y_1 yielding by exact Sherman-Morrison induction both (y_{k,t})_{[0..h-1]} = (t/(1+kt)) sigma_h and 1^T (T_{t P_k}^{(k)})^{-1} 1 = ((k - 1)/2) t + t/(2(1 + kt)) (Theorem 2.1). Second, substituting these blocks into the Schur complement of -T_{t P_k}^{(k)} in E_{n + t P_k}^{(k)} collapses the update to a rank-2 perturbation E_n^{(k)} + ((k-1)/2) t e_0 e_0^T + (t/(2(1+kt))) v_n v_n^T, proving det(D(P_{n + t P_k}^k)) = c_0(n) + c_1(n) t + c_2(n) t^2 explicitly via four integer determinants with universal divisibility (k - 1) | c_2(n) (Theorem 3.1). Third, applying Theorem 3.1 across n_0 = 8..19 proves the complete factored period-12 determinant law of D(P_n^4) for all n >= 2 (Theorem 4.1). Fourth, separating even and odd vertices yields an exact unimodular GL_n(Z) parity-decoupling congruence linking D(P_n^{2r}) directly to D(P_{ceil(n/2)}^r) coupled to -bigoplus_{c=0}^{r-1}(I_{m_c} + J_{m_c}) (Theorem 5.1). Core universal identities and certificates are formally verified in constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and zero-float Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Even-k Secular Rank-2 Schur Reduction,
Aﬀine-Quadratic Determinant Law for All Even
k-Paths D(P k n ), Complete Factored Period-12
Classification of D(P 4 n ), and Parity-Decoupling
Congruence
Lluis Eriksson∗
December 2, 2026
Abstract
Resolving Open Problem OP1 of [5] in complete generality across every even k-path
P k n (k ≥ 2 even, h := k − 1 odd, period Pk := k(k − 1)), we prove unconditionally that
det(D(P k n+tPk )) is aﬀine-quadratic in t on every residue class modulo Pk, derive explicit
four-determinant formulas for all three quadratic coeﬀicients, and settle the complete period-
12 determinant law for D(P 4 n ). First, for the banded Toeplitz core T (k) tPk (k ≥ 2 even,
t ≥ 1), we prove that det(T (k) tPk ) = 1 + kt, construct an explicit alternating staircase vector
zbh+r = (kt − b)(−1)bh+r solving T (k) tPk z = (1 + kt)wleft, prove via the double root z =
−1 of pk(z) that the top-left h × h inverse corner collapses to the pure rank-1 matrix
2t
1+kt σhσT h (σh = (+1, −1, . . . , +1)T ), and construct a pure ±1 periodic sign-flip vector Y1
solving T (k) Pk Y1 = 21Pk + wleft + wright, yielding by exact Sherman–Morrison induction both
(yk,t)[0..h−1] = t 1+kt σh and 1T tPk (T (k) tPk )−11tPk = k−1 2 t + t 2(1+kt) (Theorem 2.1). Second,
substituting these closed-form blocks into the Schur complement of −T (k) tPk inside the lag-k
bordered reduction E(k) n+tPk collapses the coupling update into an exact rank-2 perturbation
E(k) n + k − 1 2 t e0eT 0 + t 2(1 + kt) vnvT n (vn := e0 − 2wn, n ≥ 2k),
proving det(D(P k n+tPk )) = c0(n) + c1(n) t + c2(n) t2 explicitly in terms of four pure in-
teger determinants (det E(k) n , ∆1, ∆2, ∆w) and establishing the universal divisibility law
(k − 1) | c2(n) (Theorem 3.1). Third, applying Theorem 3.1 across the twelve base orders
n0 ∈{8, . . . , 19} of k = 4 yields an unconditional analytic proof of the complete factored
period-12 quadratic determinant law of D(P 4 n ) for all n ≥ 2 (Theorem 4.1), complemented
by empirical centrosymmetric and two-factor SNF diagnostics. Fourth, for every even k = 2r
(r ≥ 1) and n ≥ 2, separating even and odd vertices yields an exact unimodular GLn(Z)
parity-decoupling congruence (preserving both signed determinant and Smith normal form)
linking D(P 2r n ) directly to D(P r ⌈n/2⌉) coupled to −⨁r−1 c=0 (Imc + Jmc ) (Theorem 5.1). Core
Sherman–Morrison cancellation, universal parity-decoupling ceiling identities, P 4 n algebraic
factorizations, and staircase/sign-flip matrix certificates are formally proved in strictly con-
structive Lean 4.36.0 (0 Classical.choice, 0 sorryAx) alongside an AST-audited zero-
float Python suite.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science. AIRR Record:
ARR-2026-16T6MY70D68G3A3S (v1). Prepared with Google Antigravity autonomous computational and formal-
verification assistance.
1
AIRR.SCIENCE  ·  ARR-2026-16T6MY70D68G3A3S v1  [Mathematics]  2 Dec 2026

1 Introduction
For a k-path P k n (k ≥ 1, n ≥ 2) on vertices {0, 1, . . . , n − 1}, the distance matrix D(P k n ) ∈ Zn×n
has entries D(P k n )i,j = ⌈|i−j|/k⌉ [1, 2]. Whereas ordinary paths (k = 1, Graham–Pollak [7, 6, 8])
and 2-paths (k = 2 [4, 3]) are universally nonsingular with det(D(Pn)) = (−1)n−1(n − 1)2n−2
and det(D(P 2 n )) = (−1)n−1⌊n2/4⌋, a sharp parity dichotomy governs all k ≥ 3 [5]:
• Lag-k unimodular congruence E(k) n := BkLkD(P k n )LT k BT k (n ≥ k + 1), where Lk ∈ SLn(Z)
subtracts row i − k from row i for k ≤ i < n ((Lk)i,i = 1, (Lk)i,i−k = −1) and Bk ∈
SLn(Z) subtracts row 0 from rows 1, . . . , k − 1 ((Bk)i,i = 1, (Bk)i,0 = −1 for 1 ≤ i <
k), produces a k × k border coupled to −T (k) n−k, where (T (k) m )i,j = 2δi,j + 11≤|i−j|≤h (h :=
k − 1). Factoring T (k) m = UmLm via the (m + h) × m lower-window factor (Lm)r,c :=
10≤r−c≤h and (Um)c,r := 10≤r−c≤h + δr,c+h yields the exact h × h Cauchy–Binet determinant
det(T (k) m ) = (−1)mh det(M (k) m ) [5, Theorem 2.1], where M (k) m ∈ Zh×h is the exact h × h border
transfer matrix whose columns track the m-step window-sum recurrence with characteristic
polynomial pk(z) = zk −1 z−1 (zk−1 + 1).
• For odd k ≥ 3 (Lk = 2k(k −1)), all roots of the recurrence polynomial pk(z) = zk −1 z−1 (zk−1 +1)
are simple roots of unity, so T (k) Lk is unimodular (det = +1) with vanishing h × h inverse
corners, yielding a rank-1 Schur complement (k − 1)e0eT 0 and universally aﬀine-linear deter-
minants det(D(P k n+tLk )) [5, Theorem 2.2].
• For even k ≥ 2 (Pk = k(k − 1)), z = −1 is a double root of pk(z), creating a rank-1 secular
shift M (k) m+Pk − M (k) m = (−1)m+a((−1)c + 1) that makes det(T (k) m+tPk ) aﬀine-linear in t [5, Proposition 2.3].
Open Problem OP1 of [5] asked to prove analytically that det(D(P k n+tPk )) is universally
aﬀine-quadratic in t for every even k ≥ 2 and to establish the factored period-12 quadratic
law observed empirically for D(P 4 n ). In this paper we resolve OP1 completely and uncover two
deeper algebraic mechanisms for even k-paths:
(i) Secular Rank-1 Inverse Theorem (Theorem 2.1): Although T (k) tPk is non-unimodular (det = 1 + kt), its top-left h × h inverse corner collapses to the pure rank-1 matrix
2t
1+kt σhσT h , proved cleanly from an explicit alternating staircase vector z, a pure ±1 peri-
odic sign-flip vector Y1, and Sherman–Morrison induction.
(ii) Universal Even-k Aﬀine-Quadratic Law (Theorem 3.1): The Schur complement
of −T (k) tPk in E(k) n+tPk reduces to a rank-2 perturbation of E(k) n whose determinant multiplied
by (1 + kt) is an explicit quadratic polynomial c0(n) + c1(n)t + c2(n)t2 determined by four
pure integer determinants of E(k) n , with (k − 1) | c2(n) universally.
(iii) Complete Classification of D(P 4 n ) (Theorem 4.1): Applying Theorem 3.1 to n0 ∈
{8, . . . , 19} proves all twelve factored period-12 quadratics of D(P 4 n ) for all n ≥ 2.
(iv) Universal Parity-Decoupling Congruence (Theorem 5.1): Separating even and
odd vertices links every even k-path D(P 2r n ) unimodularly to D(P r ⌈n/2⌉) coupled to −⨁r−1 c=0 (Imc +
Jmc ).
2 Universal Even-k Secular Rank-1 Inverse Theorem for T (k) tPk
Throughout Sections 2–3, fix an even integer k ≥ 2, set h := k −1 (odd) and Pk := kh = k(k −1)
(even), and let σh ∈{−1, +1}h denote the alternating vector (σh)r := (−1)r (0 ≤ r < h). For
2

any m = tPk (t ≥ 1), define the left and right even-parity boundary vectors wleft, wright ∈{0, 1}m
by (wleft)i := 1i<h and i even and wright := rev(wleft) (so (wright)m−1−r = 1r<h and r even).
Theorem 2.1 (Universal Even-k Secular Inverse Structure of T (k) tPk ). Let k ≥ 2 be even, h = k−1, Pk = kh, and t ≥ 1, and set m := tPk.
(a) Linear Determinant Law: det
(
T (k) tPk ) = 1 + kt.
(b) Explicit Alternating Staircase Vector: Define z ∈ Zm by zj := (kt −⌊j/h⌋)(−1)j
(0 ≤ j < m). Then
T (k) tPk z = (1 + kt) wleft, T (k) tPk rev(z) = (1 + kt) wright. (1)
(c) Rank-1 Inverse Corner Block: Both the top-left and bottom-right h × h principal
submatrices of (T (k) tPk )−1 equal the pure rank-1 matrix
(
T (k) tPk )−1⏐⏐ [0..h−1, 0..h−1] = 2t 1 + kt σhσT h . (2)
(d) Explicit Sign-Flip Vector and Exact yk,t := (T (k) tPk )−11m Border/Sum Laws: For
t = 1, define Y1 ∈{−1, +1}Pk symmetrically (YPk −1−j = Yj ) on its left half 0 ≤ b < k/2,
0 ≤ r < h by
(Y1)bh+r :=
{
(−1)b−1−r if 0 ≤ r < b,
(−1)b+r if b ≤ r < h. (3)
Then T (k) Pk Y1 = 21Pk + wleft + wright and 1T Pk Y1 = k. Moreover, for every t ≥ 1, the unique
solution yk,t := (T (k) tPk )−11m satisfies
(yk,t)[0..h−1] = t 1 + kt σh, 1T myk,t = k − 1 2 t + t 2(1 + kt) . (4)
Proof. (a) By [5, Theorem 2.1(c) and Proposition 2.3], det(T (k) tPk ) = (−1)tPk h det(M (k) tPk ) where
M (k) tPk = Ih + t uvT with ua = (−1)a and vc = (−1)c + 1 (0 ≤ a, c < h). Since Pk = kh is even,
(−1)tPk h = +1. Because h = k − 1 is odd, there are k/2 even indices c ∈{0, 2, . . . , k − 2}, each
contributing ucvc = (+1)(2) = 2, while odd c contribute 0; hence vT u = k and det(Ih + t uvT ) =
1 + t(vT u) = 1 + kt.
(b) Write i = bh + r with 0 ≤ b < kt and 0 ≤ r < h. Note that (T (k) m z)i = zi +∑min(m−1,i+h)
j=max(0,i−h) zj .
• For b ≥ 1: writing A := kt − b, the window [i − h, i + h] covers [i − h, bh − 1] (block b − 1,
amplitude A + 1), [bh, (b + 1)h − 1] (block b, amplitude A, with zi counted twice), and
[(b + 1)h, i + h] (block b + 1, amplitude A − 1; note that when b = kt − 1, A − 1 = 0, so
truncating at m − 1 changes nothing!). Separating the uniform amplitude A from the ±1
step gives
(T (k) m z)i = A ( (−1)i + i+h∑
j=i−h
(−1)j
)
+
bh−1∑
j=i−h
(−1)j −
i+h∑
j=(b+1)h
(−1)j .
Because h is odd, ∑i+h j=i−h(−1)j = (−1)i ∑h ℓ=−h(−1)ℓ = −(−1)i, so the coeﬀicient of A
vanishes identically. For the remaining difference, the alternating-sum endpoint identity
gives ∑bh−1 j=i−h(−1)j = 1 2 ((−1)i−h +(−1)bh−1) and ∑i+h j=(b+1)h(−1)j = 1 2 ((−1)(b+1)h +(−1)i+h).
Since h is odd, (−1)i−h = (−1)i+h and (−1)bh−1 = (−1)(b+1)h, so the two sums are identical
and (T (k) m z)i = 0.
3

• For b = 0 (i = r ∈{0, . . . , h − 1}): the window [0, r + h] covers block 0 (amplitude kt) and
[h, h + r] (amplitude kt − 1), giving
(T (k) m z)r = kt ( (−1)r + r+h∑
j=0
(−1)j
)
−
h+r∑
j=h
(−1)j .
Since h is odd, ∑r+h j=0 (−1)j = 1r odd, so (−1)r + 1r odd = 1r even; likewise ∑h+r j=h(−1)j =
(−1)h1r even = −1r even. Thus (T (k) m z)r = (1 + kt)1r even = (1 + kt)(wleft)r.
Centrosymmetry of T (k) m immediately gives T (k) m rev(z) = (1 + kt)wright.
(c) Let u := (T (k) m )−1es for any s ∈{0, . . . , h − 1}. Extend u to Z by setting uj = 0 for
m ≤ j ≤ m + h − 1 and propagating via the homogeneous recurrence ∑h ℓ=−h(1 + δℓ,0)ui+ℓ = 0,
which agrees with (T (k) m u)i = 0 on h ≤ i ≤ m − 1 and hence matches u on all 0 ≤ j ≤ m − 1.
Its characteristic polynomial pk(z) = zk −1 z−1 (zk−1 + 1) has simple roots at all k-th roots of unity
̸= 1, −1 and all (k − 1)-th roots of −1 except −1, together with a double root at z = −1 (since k
is even and k − 1 is odd). Because every simple root has order dividing Pk = k(k − 1) (as k | Pk
and 2(k − 1) | Pk), every solution takes the exact form uj = ϕj + cs j(−1)j with ϕj+Pk = ϕj .
Since m = tPk is even, for every r ∈{0, . . . , h − 1} (using um+r = 0 and (−1)m+r = (−1)r),
ur = um+r − csm(−1)r = −csm (−1)r.
Hence every column of the top-left h×h block of (T (k) m )−1 is a scalar multiple of σh; by symmetry
of (T (k) m )−1, the entire block must equal γk,t σhσT h for a single scalar γk,t. Multiplying on the right
by wleft and comparing the first h entries against (1) (using σT h wleft = k/2 and z[0..h−1] = kt σh)
yields
γk,t
k
2 σh =
(
(T (k) m )−1wleft ) [0..h−1] = 1 1 + kt z[0..h−1] = kt 1 + kt σh =⇒ γk,t = 2t 1 + kt .
Because T (k) m is centrosymmetric (JmT (k) m Jm = T (k) m ) and h is odd so Jhσh = σh, the bottom-
right h × h principal submatrix of (T (k) m )−1 equals Jh(γk,tσhσT h )Jh = 2t 1+kt σhσT h identically.
(d) First check t = 1 (m = Pk). On each left-half block 0 ≤ b < k/2, (3) gives ∑h−1 r=0 (Y1)bh+r =∑b−1
r=0(−1)b−1−r + ∑h−1 r=b (−1)b+r = 1−(−1)b 2 + 1+(−1)b 2 = 1 (since h is odd!). By mirror symme-
try, all k blocks have sum 1, so 1T Pk Y1 = k. For (T (k) Pk Y1)i, observe that by (3), on block b,
(Y1)bh+r = (−1)b+r · (1 − 21r<b); in other words,
Y1 = pure (−1)j alternating wave + 2 ˜ytri,
where ˜ytri is the exact odd-k alternating-triangle vector of [5, Theorem 2.2(c)] (entries (−1)b−1−r
on 0 ≤ r < b for 1 ≤ b < k/2, mirrored on the right half). By direct block telescoping identical
to [5, Theorem 2.2(c)], for i = bh + r (0 ≤ b < k/2):
• For b = 0: block 0 contributes ∑h−1 s=0 (−1)s + (−1)r = 1 + (−1)r (since h is odd). For k = 2
(h = 1, r = 0), mirror symmetry gives (Y1)1 = (Y1)0 = +1, so (T (2) 2 Y1)0 = 2 + 1 = 3 =
2 + 10 even; for k ≥ 4, block 1 lies in the left half with (Y1)h = +1 and (Y1)h+s = (−1)1+s
for 1 ≤ s ≤ r, contributing ∑r s=0(Y1)h+s = 1 + 1r odd. Adding both blocks gives (T (k) Pk Y1)r = 2 + (−1)r + 1r odd = 2 + 1r even.
• For 1 ≤ b ≤ k/2 − 2 (occurring for k ≥ 6): splitting the window across blocks b − 1, b, b + 1
gives for 0 ≤ r < b: block b − 1 sums to ∑b−2 s=r(−1)b−2−s + ∑h−1 s=b−1(−1)b−1+s = 1−(−1)b−1−r 2 +
1−(−1)b
2 , block b contributes 1 + (−1)b−1−r, and block b + 1 contributes ∑r s=0(−1)b−s =
4

(−1)b+(−1)b−r
2 , summing identically to 2. For b ≤ r < h: since h − 1 is even, block b − 1
contributes ∑h−1 s=r (−1)b−1+s = −(−1)b+(−1)b−1+r 2 , block b contributes 1 + (−1)b+r, and block
b + 1 contributes ∑b s=0(−1)b−s + ∑r s=b+1(−1)b+1+s = 1+(−1)b 2 + 1+(−1)b+1+r 2 (with the second
sum vanishing when r = b, where b + 1 + r = 2b + 1 is odd). Using (−1)b−1+r = (−1)b+1+r =
−(−1)b+r, the three blocks sum identically to 2.
• For b = k/2 − 1 (adjacent to the mirror plane kh/2): by mirror symmetry, (Y1)(b+1)h+s =
(Y1)bh+(h−1−s) equals (−1)b+h−1−s = (−1)b−s for 0 ≤ s ≤ h − 1 − b and (−1)b−1−(h−1−s) =
(−1)b+1+s for h − b ≤ s < h, matching the exact block-(b + 1) formulas above (since b + 1 =
k/2 = h − b), so (T (k) Pk Y1)i = 2 for every 0 ≤ r < h as well.
Therefore T (k) Pk Y1 = 21Pk + wleft + wright. Subtracting 1 1+k (T (k) Pk (z + rev(z))) = wleft + wright from (1) gives the exact t = 1 solution
yk,1 = 1 2 Y1 − 1 2(1 + k) ( z + rev(z) ) .
Reading off its first h coordinates (where (Y1)[0..h−1] = σh and (z + rev(z))[0..h−1] = (k − 1)σh)
yields (yk,1)[0..h−1] =
( 1
2 − k−1 2(1+k) ) σh = 1 1+k σh. Since 1T Pk z = ∑k−1 b=0 (k − b)(−1)b = k 2 , we get
1T Pk yk,1 = k 2 − k 2(1+k) = k2 2(1+k) = k−1 2 + 1 2(1+k) , establishing (4) for t = 1.
Finally, we prove (4) for all t ≥ 2 by Sherman–Morrison induction on t. Partition T (k) tPk = ( A K
KT B
)
with A := T (k) (t−1)Pk , B := T (k) Pk , and K supported solely on the last h rows of A and
first h columns of B via (Ch)i,j := 1j≤i (0 ≤ i, j < h). Because (Chσh)i = ∑i j=0(−1)j = 1i even
matches wright on the last h rows of A, part (c) for B gives the pure rank-1 Schur complement
S := A − KB−1KT = A − 2 1 + k wrightwT right.
Solving T (k) tPk (x1 x2 ) = (1 1 ) gives Sx1 = 1 − KB−11 = 1 − 1 1+k wright (by the t = 1 head law
(B−11)[0..h−1] = 1 1+k σh) and x2 = B−1(1 − KT x1). Applying Sherman–Morrison to S−1 with
A−1wright = 1 1+k(t−1) rev(zt−1) (part (b)), wT rightA−1wright = k2(t−1) 2(1+k(t−1)) , and denominator
1 − 2 1 + k wT rightA−1wright = (1 + k)(1 + k(t − 1)) − k2(t − 1) (1 + k)(1 + k(t − 1)) = 1 + kt (1 + k)(1 + k(t − 1))
(exact polynomial cancellation verified in Lean 4.36.0 via thm1_sherman_morrison_and_rowsum_
universal) yields
S−1 = A−1 + 2(1 + k(t − 1)) 1 + kt (A−1wright)(A−1wright)T .
Using the induction hypothesis wT rightA−11 = k(t−1) 2(1+k(t−1)) and S−1( 1 1+k wright ) = 1+k(t−1) 1+kt A−1wright,
we obtain
x1 = A−11 + k(t − 1) − (1 + k(t − 1)) 1 + kt A−1wright = yk,t−1 − 1 (1 + kt)(1 + k(t − 1)) rev(zt−1).
Reading off the first h entries of x1 (where (rev(zt−1))[0..h−1] = −σh) gives
(yk,t)[0..h−1] = (x1)[0..h−1] =
( t − 1
1 + k(t − 1) + 1 (1 + kt)(1 + k(t − 1)) ) σh = t 1 + kt σh.
5

0 5 10 15 20
Coordinate index j
−8
−6
−4
−2
0
2
4
6
8
Entry (z4, 2)j
(a) Secular Staircase z4, 2 (T(4) 24 z4, 2 = 9wleft)
0 5 10 15 20 25 30
Coordinate index j
−1.0
−0.5
0.0
0.5
1.0
Entry (Y1)j ∈ {−1, + 1}
(b) Pure ±1 Sign-Flip Vector Y1 (k = 6, P6 = 30)
Figure 1: (a) Explicit alternating staircase vector z4,2 solving T (4) 24 z4,2 = 9wleft (Theorem 2.1(b)).
(b) Pure ±1 symmetric sign-flip vector Y1 for k = 6 (P6 = 30) solving T (6) 30 Y1 = 2130 + wleft +
wright with sum 1T 30Y1 = 6 (Theorem 2.1(d)).
For the total coordinate sum, we compute wT rightx1 = k(t−1) 2(1+k(t−1)) − k2(t−1) 2(1+kt)(1+k(t−1)) = k(t−1) 2(1+kt) ,
whence 1T B−1KT x1 = 1 1+k wT rightx1 = k(t−1) 2(1+k)(1+kt) . Combining 1T x1 = 1T yk,t−1− k(t−1) 2(1+kt)(1+k(t−1))
(as 1T rev(zt−1) = k(t−1) 2 ) with 1T x2 = 1T yk,1 − 1T B−1KT x1 gives
1T yk,t = k − 1 2 (t − 1) + k − 1 2 + ( t − 1 2(1 + k(t − 1)) − k(t − 1) 2(1 + kt)(1 + k(t − 1)) )
+
( 1
2(1 + k) − k(t − 1) 2(1 + k)(1 + kt) ) = k − 1 2 t + t − 1 2(1 + kt) + 1 2(1 + kt) = k − 1 2 t + t 2(1 + kt) ,
completing the induction.
3 Universal Even-k Aﬀine-Quadratic Determinant Law
Theorem 3.1 (Universal Even-k Rank-2 Schur Reduction and Aﬀine-Quadratic Determinant
Law). Let k ≥ 2 be even, h := k−1, Pk := k(k−1), and n ≥ 2k. Let E(k) n = BkLkD(P k n )LT k BT k be
the lag-k bordered congruence of [5, Theorem 2.1(a)], define wn ∈{0, 1}n by (wn)n−h+i := 1i even
for 0 ≤ i < h (and 0 elsewhere), and set vn := e0 − 2wn.
(a) Exact Rank-2 Schur Complement: For every integer t ≥ 0,
det
(
D(P k n+tPk ) ) = (1 + kt) det ( E(k) n + k − 1 2 t e0eT 0 + t 2(1 + kt) vnvT n ) . (5)
(b) Universal Four-Determinant Aﬀine-Quadratic Formula: Define the four pure in-
teger determinants of E(k) n (with Sn := E(k) n [1..n − 1, 1..n − 1] and ˜wn := wn[1..n − 1]):
∆0 := det
(
E(k) n ) , ∆1 := det(Sn), ∆2 := − det
(
0 vT n
vn E(k) n
)
, ∆w := det
( 0 ˜wT n
˜wn Sn
)
.
Then for every t ≥ 0, det
(
D(P k n+tPk ) ) = c0(n) + c1(n) t + c2(n) t2, where
c0(n) = ∆0, c1(n) = k∆0 + k − 1 2 ∆1 + 1 2 ∆2, c2(n) = (k − 1) ( k 2 ∆1 − ∆w ) . (6)
6

In particular, det(D(P k n+tPk )) is universally aﬀine-quadratic in t on every residue class
modulo Pk, and its leading coeﬀicient c2(n) is universally divisible by k − 1.
Proof. (a) Partition E(k) n+tPk into its leading n × n block E(k) n and trailing m × m block −T (k) m
(m = tPk, t ≥ 1; the t = 0 case is trivial). Since n ≥ 2k, rows 1, . . . , k − 1 of E(k) n+m vanish on
all m trailing columns [5, Theorem 2.1(a)], so the coupling matrix C ∈ Zn×m is nonzero only
in row 0 (equal to 1T m) and rows n − h, . . . , n − 1 (equal to −Ch on the first h columns, where
(Ch)i,j = 1j≤i). Because det(−T (k) m ) = (−1)m det(T (k) m ) = 1 + kt (m even, Theorem 2.1(a)),
the Schur complement identity gives det(E(k) n+m) = (1 + kt) det(E(k) n + C(T (k) m )−1CT ). Using
Chσh = wn[n − h..n − 1] together with Theorem 2.1(c)–(d):
• (0, 0) entry: 1T m(T (k) m )−11m = k−1 2 t + t 2(1+kt) ;
• (0, n − h..n − 1) entries: −wT n · t 1+kt ;
• (n − h..n − 1, n − h..n − 1) block: + 2t 1+kt wnwT n .
Recognizing t 2(1+kt) (e0 −2wn)(e0 −2wn)T = t 2(1+kt) e0eT 0 − t 1+kt (e0wT n +wneT 0 )+ 2t 1+kt wnwT n yields
C(T (k) m )−1CT = k−1 2 t e0eT 0 + t 2(1+kt) vnvT n , proving (5).
(b) For any symmetric matrix E ∈ Qn×n, vectors u1, u2 ∈ Qn, and scalars α, β ∈ Q, the
rank-2 matrix determinant identity (obtained by expanding det
( I2 ...
... E
)
in powers of α, β) gives
det(E + αu1uT 1 + βu2uT 2 ) = det(E) + αD1 + βD2 + αβD12,
where Dj = − det
( 0 uT j
uj E
)
and D12 = det
( 0 U T
U E
)
with U = [u1 u2]. Setting u1 = e0 and
u2 = vn = e0 − 2wn:
• D1 = − det
( 0 eT 0
e0 E(k) n
)
= det(Sn) = ∆1;
• D2 = − det
( 0 vT n
vn E(k) n
)
= ∆2;
• subtracting row/col 0 of the border (corresponding to e0) from row/col 1 (corresponding to
vn) replaces vn by −2wn, so expanding along the e0 border gives D12 = − det
(
0 (−2 ˜wn)T
−2 ˜wn Sn
)
=
−4∆w.
Substituting α = k−1 2 t and β = t 2(1+kt) into (5) and multiplying by (1 + kt) yields
det
(
D(P k n+tPk ) ) = (1 + kt)∆0 + k − 1 2 t(1 + kt)∆1 + t 2 ∆2 − (k − 1)t2∆w,
whose coeﬀicients of 1, t, t2 are precisely (6). Since k is even, k 2 ∆1 − ∆w ∈ Z, so (k − 1) | c2(n)
identically.
7

Table 1: Exact four-determinant certificates (∆0, ∆1, ∆2, ∆w) of E(4) n0 (n0 ∈{8, . . . , 19}) yielding
all twelve factored period-12 quadratics of Theorem 4.1 via (6) (k = 4, c1 = 4∆0 + 3 2 ∆1 + 1 2 ∆2,
c2 = 6∆1 − 3∆w).
n0 r (∆0, ∆1, ∆2, ∆w) (c0, c1, c2) Factored form (t = ⌊n/12⌋)
8 8 (−3, −2, 18, −3) (−3, −6, −3) −3(t + 1)2
9 9 (0, 0, 0, 0) (0, 0, 0) 0
10 10 (0, 0, 0, 0) (0, 0, 0) 0
11 11 (0, 0, 0, 0) (0, 0, 0) 0
12 0 (−3, −2, 18, −3) (−3, −6, −3) −3t2
13 1 (8, 5, −51, 8) (8, 14, 6) 2t(3t + 1)
14 2 (−16, −8, 104, −13) (−16, −24, −9) −(3t + 1)2
15 3 (24, 11, −157, 18) (24, 34, 12) 2(3t + 1)(2t + 1)
16 4 (−27, −12, 180, −20) (−27, −36, −12) −3(2t + 1)2
17 5 (30, 13, −203, 22) (30, 38, 12) 2(3t + 2)(2t + 1)
18 6 (−25, −10, 170, −17) (−25, −30, −9) −(3t + 2)2
19 7 (20, 7, −137, 12) (20, 22, 6) 2(3t + 2)(t + 1)
4 Complete Factored Period-12 Determinant Law for D(P 4 n )
Theorem 4.1 (Complete Factored Period-12 Determinant Law of D(P 4 n )). For every integer
n ≥ 2, write n = 12t + r with t = ⌊n/12⌋≥ 0 and 0 ≤ r ≤ 11. Then
det
(
D(P 4 12t+r) ) =



−3t2 r = 0,
2t(3t + 1) r = 1,
−(3t + 1)2 r = 2,
2(3t + 1)(2t + 1) r = 3,
−3(2t + 1)2 r = 4,
2(3t + 2)(2t + 1) r = 5,
−(3t + 2)2 r = 6,
2(3t + 2)(t + 1) r = 7,
−3(t + 1)2 r = 8,
0 r ∈{9, 10, 11}.
(7)
Proof. For the six base orders n ∈{2, 3, 4, 5, 6, 7}, direct Bareiss computation gives det(D(P 4 n )) =
−1, 2, −3, 4, −4, 4 (matching (7) at t = 0: −(1)2, 2(1)(1), −3(1)2, 2(2)(1), −(2)2, 2(2)(1)). For all
n ≥ 8 = 2k, write n = n0+12s with n0 ∈{8, . . . , 19} and s ≥ 0 (so t = s for n0 ≤ 11 and t = s+1
for n0 ≥ 12). Applying Theorem 3.1(b) (k = 4, P4 = 12) to each fixed n0 ∈{8, . . . , 19} yields
the twelve exact integer four-determinant quadruples (∆0, ∆1, ∆2, ∆w) and resulting quadratic
polynomials c0 + c1s + c2s2 listed in Table 1 (certified by exact Bareiss evaluation in Suite 3
of data/f78_exact_verification.json). Algebraic factorization of all nine nonzero polyno-
mials into (7) holds identically for all s ∈ Z (formally verified in Lean 4.36.0 via thm3_p4_
factored_quadratics_universal), while (∆0, ∆1, ∆2, ∆w) = (0, 0, 0, 0) for n0 ∈{9, 10, 11}
proves det(D(P 4 12t+r)) = 0 for all t ≥ 0 and r ∈{9, 10, 11}.
Remark 4.2 (Centrosymmetric Factorization and Two-Factor SNF of D(P 4 n )). Because D(P 4 n )
is centrosymmetric, decomposing into symmetric and skew-symmetric sectors gives det(D(P 4 n )) =
detsym · detskew (verified across 4 ≤ n ≤ 30 in Suite 3 of data/f78_exact_verification.json
and plotted in Figure 2(b)). Empirically (asserted identically across all 4 ≤ n ≤ 30), | detskew | =
1 on every nonsingular odd order (consistent with cyclic SNF diag(1n−1, | det |)), whereas every
8

0 10 20 30 40
Order n (blue: even, green: odd, red: zero band)
0
20
40
60
80
100
120
140
160
|det(D(P4 n ))|
(a) Factored Period-12 Quadratics |det(D(P4 n ))| (Theorem 4.1)
5 10 15 20 25 30
Order n
0
10
20
30
40
50
60
70
80Sector determinant magnitude
(b) Centrosymmetric Factorization of D(P4 n )
|detsym |
|detskew | ( = 1 on nonsing. odd n)
Figure 2: (a) Proved factored period-12 quadratic determinants | det(D(P 4 n ))| across 2 ≤ n ≤ 44
(Theorem 4.1). (b) Centrosymmetric sector factorization det(D(P 4 n )) = detsym · detskew across
4 ≤ n ≤ 30: on all nonsingular odd orders | detskew | = 1 (unimodular), while on even orders
both sectors are aﬀine-linear in t with ratio 1 or 3.
even order splits into two linear factors (| detskew | equal to t, 3t + 1, 2t + 1, 3t + 2, or t + 1 and
| detsym | equal to 3t, 3t + 1, 3(2t + 1), 3t + 2, or 3(t + 1)), matching exact two-factor non-unit
SNFs (omitting any entry equal to 1) [t, 3t] (r = 0), [3t + 1, 3t + 1] (r = 2), [2t + 1, 3(2t + 1)]
(r = 4), [3t + 2, 3t + 2] (r = 6), [t + 1, 3(t + 1)] (r = 8), [t + 1, 3(t + 1), 0] (nullity 1, r ∈{9, 11}),
and [t + 1, 3(t + 1), 0, 0] (nullity 2, r = 10).
5 Universal Parity-Decoupling GL(Z) Congruence for D(P 2r n )
Theorem 5.1 (Universal Parity-Decoupling Congruence for Even k-Paths). Let k = 2r (r ≥ 1)
be any even integer and n ≥ 2. Set me := ⌈n/2⌉ and mo := ⌊n/2⌋. Permuting rows and
columns to list even vertices (0, 2, . . . , 2me − 2) before odd vertices (1, 3, . . . , 2mo − 1), and
applying the unitriangular row/column shears Rme+a ← Rme+a − Ra and Cme+a ← Cme+a − Ca
(0 ≤ a < mo), yields an exact unimodular congruence over GLn(Z) (preserving both the signed
determinant det(U AU T ) = (det U )2 det(A) = det(A) and the exact Smith normal form):
D(P 2r n ) ∼=GLn(Z)
(D(P r me ) W
W T Q
)
, (8)
where W ∈{0, 1}me×mo has Wa,b = 1b≥a and r|(b−a), and Q ∈{−2, −1, 0}mo×mo has Qa,b =
−2δa,b − 1a̸=b and r|(a−b); equivalently, reordering the odd-difference indices by residue class mod-
ulo r decomposes Q over GLmo (Z) into a pure block-diagonal direct sum
Q ∼=GLmo (Z) −
r−1⨁
c=0
(
Imc + Jmc
)
, mc :=
⌈ mo − c
r
⌉
.
Proof. Set gm(u) := ⌈|u|/m⌉. By Theorem thm2_parity_decoupling_ceil_universal (proved
for all r ≥ 1 and d ∈ N in Lean 4.36.0), for every integer d ≥ 0:
g2r(2d) = gr(d), g2r(2d + 1) = gr(d) + 1r|d, g2r(2d − 1) = gr(d) (d ≥ 1).
Consequently, on even–even pairs (2a, 2b) (0 ≤ a, b < me), D(P 2r n )2a,2b = g2r(2|a − b|) =
gr(|a − b|) = D(P r me )a,b. For the upper-right block (0 ≤ a < me, 0 ≤ b < mo),
Wa,b = g2r(2b + 1 − 2a) − g2r(2b − 2a) =
{
g2r(2(b − a) + 1) − g2r(2(b − a)) = 1r|(b−a) (b ≥ a),
g2r(2(a − b) − 1) − g2r(2(a − b)) = 0 (b < a).
9

0.0 2.5 5.0 7.5 10.0 12.5 15.0
Even indices (0. . 7) | Odd-diff indices (8. . 15)
0
2
4
6
8
10
12
14 Row index
(a) Parity-Decoupled D(P6 16) → D(P3 8) + −(I + J) (Thm. 5.1)
0 1 2 3 4 5
Period shift t
0
200
400
600
800
1000
1200
1400
|det(D(P6 n0 + 30t))|
(b) Exact Period-30 Quadratics |det(D(P6 n0 + 30t))| (Thm. 3.1)
n = 12 + 30t (c2 = 0)
n = 13 + 30t (c2 = 5)
n = 14 + 30t (c2 = −25)
n = 15 + 30t (c2 = 45)
−2
−1
0
1
2
3
Figure 3: (a) Exact parity-decoupled matrix (8) for D(P 6 16) (r = 3), exposing the embedded
D(P 3 8 ) top-left block and the decoupled −⨁2 c=0(Imc + Jmc ) bottom-right block (Theorem 5.1).
(b) Exact period-30 aﬀine-quadratic growth of | det(D(P 6 n0+30t))| predicted by Theorem 3.1(b),
showing universal divisibility 5 | c2(n0).
For the lower-right block (0 ≤ a, b < mo), since g2r(2(a − b)) = g2r(2(b − a)),
Qa,b = 2g2r(2(a − b)) − g2r(2(a − b) + 1) − g2r(2(a − b) − 1).
When a = b, Qa,a = 0 − 1 − 1 = −2. When a ̸= b, set d := |a − b| ≥ 1; then Qa,b =
2gr(d) − (gr(d) + 1r|d) − gr(d) = −1r|d, establishing (8) and the exact direct-sum decomposition
into −⨁r−1 c=0 (Imc + Jmc ).
6 Formal Lean 4.36.0 Verification and Zero-Float Computational
Audit
(1) Strictly Constructive Lean 4.36.0 Core (src/lean/EvenKPathQuadraticCore.lean):
Compiled standalone (Mathlib-free) under -DwarningAsError=true; exhaustive #print
axioms auditing confirms zero Classical.choice, zero sorryAx, and zero Lean.of
ReduceBool across all four public theorems:
• thm1_sherman_morrison_and_rowsum_universal: universal proofs over Z of (1+k)(1+
k(t − 1)) − k2(t − 1) = 1 + kt, the head-coordinate update, and the cleared row-sum
identity;
• thm2_parity_decoupling_ceil_universal: universal proofs for all r ≥ 1, d ∈ N of the
three parity-decoupling ceiling laws underlying Theorem 5.1;
• thm3_p4_factored_quadratics_universal: universal proofs over Z of the eight dis-
tinct nonzero polynomial factorizations in Theorem 4.1 (Table 1);
• thm4_exact_staircase_and_signflip_certificates: kernel-decided (0 axioms) ex-
act matrix-vector checks of (1) across (k, t) ∈ {(2, 1), (2, 2), (4, 1), (4, 2), (6, 1)} and
T (k) Pk Y1 = 21Pk + wleft + wright across k ∈{2, 4, 6}.
Scope note: The double-root z = −1 corner argument (Theorem 2.1(c)), general-k
alternating-sum block telescoping for z and Y1 (Theorem 2.1(b), (d)), and rank-2 Schur
determinant expansion (Theorem 3.1) are proved analytically in Sections 2–5; the Lean
module formally certifies the universal integer cancellation/ceiling/factorization engines
and finite matrix-vector certificates.
10

(2) Zero-Float Exact-Rational Python Suite (src/python/verify_even_kpath_
quadratic_det.py): Self-audited via ast (AST_FLOATS=0, AST_DIVS=0), writing data/
f78_exact_verification.json:
• Suite 1 (6 full inverse checks): Exact verification of det(T (k) tPk ) = 1 + kt, (1), (2), (3), and (4) across (k, t) ∈{(2, 1), (2, 2), (2, 3), (4, 1), (4, 2), (6, 1)};
• Suite 2 (48 checks): Exact four-determinant prediction (6) cross-checked against direct
Bareiss det(D(P k n+tPk )) across k = 2, 4, 6 and t ∈{0, 1, 2} (including full t ∈{0, 1, 2}
k = 6 period-30 quadratics up to n = 75 with 5 | c2);
• Suite 3 (12 + 44 + 27 checks): Exact base quadruples (∆0, ∆1, ∆2, ∆w) for n0 = 8..19
(Table 1), direct Bareiss verification of (7) across 2 ≤ n ≤ 45, and complete centrosym-
metric factorization + exact integer SNF assertions across all 27 orders 4 ≤ n ≤ 30;
• Suite 4 (32 checks): Direct matrix verification of the parity-decoupling congruence (8)
across r = 1, 2, 3, 4 (k = 2, 4, 6, 8).
7 Open Problems
OP1. Analytic Proof of Complete D(P 4 n ) SNF and Centrosymmetric Linear Split-
ting: Prove analytically that | detskew(D(P 4 n ))| = 1 on all nonsingular odd orders and
that SNF(D(P 4 n )) follows the exact cyclic (odd n) versus two-factor [m, m] / [m, 3m]
(even n) law observed in Section 4, and determine whether every even-k quadratic
det(D(P k n+tPk )) splits into rational linear factors in t on every residue class.
OP2. Iterated Parity-Decoupling Hierarchy for Powers of 2: Iterate Theorem 5.1
(D(P 2j n ) → D(P 2j−1 ⌈n/2⌉) →···→ D(Pm)) to obtain closed-form inertia or SNF bounds
for 2j -paths.
Data Availability and Reproducibility Statement
All formal proofs (src/lean/EvenKPathQuadraticCore.lean), zero-float verification code
(src/python/verify_even_kpath_quadratic_det.py), exact certificate data (data/f78_
exact_verification.json), and figure-generation code (src/python/generate_figures.py)
are archived verbatim inside AIRR Record ARR-2026-16T6MY70D68G3A3S under open licenses
(CC-BY-4.0 for manuscript, CC0-1.0 for data, MIT for software).
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Lluis Eriksson. Exact Graham–Lovász inverse, Smith normal form collapse, and mod-4/mod-
12 circulant inertia dichotomy for distance matrices of 2-paths P 2 n and cycle squares C2 n.
AIRR.SCIENCE Record ARR-2026-5Q81NFMHXH8CY991 (v1), 2026.
[4] Lluis Eriksson. Exact Graham–Pollak distance inertia breakdown on k-trees: The Turán
determinant law for 2-paths, four-band Toeplitz spectral density, and adjacency–distance
threshold bifurcation. AIRR.SCIENCE Record ARR-2026-2AVPKYGCK28VPVGQ (v1), 2026.
11

[5] Lluis Eriksson. Universal Cauchy–Binet Toeplitz reduction, odd-k unimodular periodicity,
alternating-comb nullity pyramids, and cyclic Smith normal form of k-path distance matrices
D(P k n ). AIRR.SCIENCE Record ARR-2026-7330ZWVEDQ82W8A1 (v1), 2026.
[6] R. L. Graham and L. Lovász. Distance matrix polynomials of trees. Advances in Mathe-
matics, 29(1):60–88, 1978.
[7] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[8] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
12
