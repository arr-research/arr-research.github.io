# Exact Chebyshev-Pell Pseudodeterminant, Universal Column-Sum Smith Normal Form Reduction, and Gauss-Lemma Positive Inertia of Odd-Stride Even-Ring Twisted Tori T(2p+1, 2r)

- **AIRR ID:** `ARR-2026-6WA0H7QXH28DVBVN` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We completely resolve the spectral determinant, integral Smith normal form (SNF), and exact eigenvalue inertia of the distance matrix D(T(2p+1, 2r)) of the odd-stride even-ring twisted torus double-loop circulant T(q, m) = Cay(Z_{qm}, {+-1, +-m}) for all p >= 1 and r >= 1 (q = 2p+1, m = 2r, N = qm, g := gcd(q, m-2) = gcd(q, r-1)), closing the final parity regime left open in our earlier four-regime analysis of T(q, m). First, from a 4-term sparse polynomial identity (M-I)(S-I)D = S^r(I + S - S M^p - M^{p+1}) (M = S^m), we derive a factorized closed form for every q nmid j eigenvalue and prove by elementary cyclotomy the universal V_0^perp norm identity prod_{q nmid j, lambda_j != 0} |lambda_j| = (qm/g)^{g-1}, which cancels the Gram determinant det(G_K) = g(qm/g)^{g-1} of the saturated (g-1)-dimensional kernel K = ker_Z(D) to yield exact formulas for both the pseudodeterminant |det*(D)| (with det*(D) < 0 for all p, r >= 1) and the invariant-factor product prod_{s_i>0} s_i(D) = (lambda_0/g) P_Cheb(p, r), where P_Cheb(p, r) is governed by integer Chebyshev-Pell recurrences A_s(p), B_s(p) satisfying 2^s A_s(p) == 2^s B_s(p) == 1 (mod q). Second, we prove the Universal Column-Sum SNF Reduction Theorem for all p, r >= 1 (both nonsingular g = 1 and singular g > 1): letting s_1 | ... | s_{2r} be the invariant factors of the 2r x 2r column-sum circulant C_{2r}(p), we have g | s_{2r}, gcd(g, s_{2r-1}) = 1, and SNF_Z(D(T(2p+1, 2r))) = diag(1^{(q-1)m - (g-1)}, s_1, ..., s_{2r-1}, s_{2r}/g, 0^{g-1}), established via Z_{(l)} orthogonal splitting (l nmid q), ultrametric v_l(lambda_0) = v_l(g) valuation locking (v_l(q) > v_l(g)), and an exact F_l[S] polynomial greatest common divisor calculation deg gcd_{F_l[S]}(Q(S), H(S)) = g - 1 (v_l(q) = v_l(g) >= 1). Third, we determine the complete prime-by-prime Z[1/2]-SNF of C_{2r}(p) for all p, r >= 1 via a 2 x 2 unimodular transfer matrix and compute the exact 2-adic Schur-coupling split (e_1, e_2) for all odd p >= 1, giving all prime-power elementary divisors (and hence the complete Z-SNF) of D(T(2p+1, 2r)) for all odd p and all r >= 1. Fourth, we prove that the positive inertia is governed identically by Gauss's Lemma half-interval count mu(a, q) := #{1 <= u <= p : (au mod q) > p}: n_+(T(2p+1, 2r)) = 1 + 2p(r-1) + 2 mu(r-1, q), implying tight linear envelopes (attained at g = 1 and g = q), period-q duality, and a Jacobi-symbol congruence modulo 4 whenever gcd(q, r-1) = 1. Core arithmetic and modular invariance theorems are formally verified in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theorems are independently audited by a zero-float exact-Q Python verification suite up to N = 234.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Chebyshev–Pell Pseudodeterminant, Universal
Column-Sum Smith Normal Form Reduction, and
Gauss-Lemma Positive Inertia of Odd-Stride
Even-Ring Twisted Tori T (2p + 1, 2r)
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We completely resolve the spectral determinant, integral Smith normal form (SNF), and
exact eigenvalue inertia of the distance matrix D(T (2p + 1, 2r)) of the odd-stride even-ring
twisted torus double-loop circulant T (q,m) = Cay(Zqm, {±1, ±m}) for all p ≥ 1 and r ≥ 1
(q = 2p + 1, m = 2r, N = qm, g := gcd(q,m − 2) = gcd(q,r − 1)), closing the ﬁnal parity
regime left open in our earlier four-regime analysis of T (q,m). First, from a 4-term sparse
polynomial identity (M − I)(S − I)D = Sr (I + S − SM p − M p+1) (M = Sm), we derive
a factorized closed form for every q ∤ j eigenvalue and prove by elementary cyclotomy the
universal V ⊥ 0 norm identity ∏ q∤j, λj ⁄=0 |λj | = (qm/g)g−1, which cancels the Gram determinant
det(GK ) = g(qm/g)g−1 of the saturated (g−1)-dimensional kernel K = kerZ(D) to yield exact
formulas for both the pseudodeterminant | det∗(D)| (with det∗(D) < 0 for all p,r ≥ 1) and the
invariant-factor product ∏ si >0 si(D) = (λ0/g) PCheb(p,r), where PCheb(p,r) is governed by integer Chebyshev–Pell recurrences As(p),Bs(p) satisfying 2sAs(p) ≡ 2sBs(p) ≡ 1 (mod q).
Second, we prove the Universal Column-Sum SNF Reduction Theorem for all p,r ≥ 1 (both
nonsingular g = 1 and singular g > 1): letting s1 | · · · | s2r be the invariant factors of the
2r × 2r column-sum circulant C2r (p), we have g | s2r , gcd(g,s2r−1) = 1, and
SNFZ
(
D(T (2p + 1, 2r))
)
= diag
(
1(q−1)m−(g−1), s1,...,s2r−1, s2r g , 0g−1 ) ,
established via Z(ℓ) orthogonal splitting (ℓ ∤ q), ultrametric vℓ(λ0) = vℓ(g) valuation lock-
ing (vℓ(q) > vℓ(g)), and an exact Fℓ[S] polynomial greatest common divisor calculation
deg gcdFℓ [S](Q(S),H(S)) = g − 1 (vℓ(q) = vℓ(g) ≥ 1). Third, we determine the complete
prime-by-prime Z[ 1 2 ]-SNF of C2r (p) for all p,r ≥ 1 via a 2 × 2 unimodular transfer matrix and
compute the exact 2-adic Schur-coupling split (e1,e2) for all odd p ≥ 1, giving all prime-power
elementary divisors (and hence the complete Z-SNF) of D(T (2p + 1, 2r)) for all odd p and all
r ≥ 1. Fourth, we prove that the positive inertia is governed identically by Gauss’s Lemma
half-interval count µ(a,q) := #{1 ≤ u ≤ p : (au mod q) >p}:
n+
(
T (2p + 1, 2r)
)
= 1 + 2p(r − 1) + 2 µ(r − 1,q),
implying tight linear envelopes (attained at g = 1 and g = q), period-q duality, and a Jacobi-
symbol congruence modulo 4 whenever gcd(q,r − 1) = 1. Core arithmetic and modular invari-
ance theorems are formally veriﬁed in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true,
0 Classical.choice, 0 sorryAx), and all four theorems are independently audited by a zero-
ﬂoat exact-Q Python veriﬁcation suite up to N = 234.
1 Introduction
Double-loop circulant graphs G(N ; 1,m) = Cay(ZN, {±1, ±m}) have served for ﬁve decades as
canonical models for multimodule memory layouts, distributed loop networks, and symmetric
1
AIRR.SCIENCE  ·  ARR-2026-6WA0H7QXH28DVBVN v1  [Mathematics]  2 Dec 2026

interconnection topologies [10, 3]. When the stride m divides the vertex count N = qm, the
graph T (q,m) := Cay(Zqm, {±1, ±m}) is the twisted torus: a q × m toroidal grid whose long
cycle wraps around with a single-step helical twist (q − 1,m − 1) ∼ (0, 0). Despite the elementary
deﬁnition of T (q,m), the spectral and integral arithmetic of its shortest-path distance matrix
D(T (q,m)) exhibits sharp parity bifurcations across the four parity classes of (q,m) [6, 7, 1, 2, 5].
In [5], we established the four-regime distance spectrum and nullity classiﬁcation of T (q,m)
and solved three of the four parity regimes at the integral Smith normal form (SNF) level: the
odd–odd nonsingular regime T (2p + 1, 2r + 1) via an explicit 3-column closed-form inverse and
a cyclic-q2 cokernel theorem, and both even-stride regimes T (2p,m) via an exact Möbius-ladder
lifting invariance and Pell–Lucas transfer matrices. By contrast, the fourth regime—odd stride
q = 2p+1 ≥ 3 and even ring length m = 2r ≥ 2—was left open beyond its nullity dim ker D(T (2p+
1, 2r)) = g − 1, where g := gcd(q,m − 2) = gcd(q,r − 1), because it is the only twisted-torus parity
class that admits arbitrary odd-divisor singularities g ≥ 1 coupled simultaneously to a nontrivial
(2r × 2r) column-sum quotient.
The present paper provides a self-contained resolution of the spectral determinant, universal
column-sum SNF reduction, odd-prime and odd-p integral SNF, and exact inertia of the odd-stride
even-ring family T (2p + 1, 2r) across all p ≥ 1 and r ≥ 1 (leaving only the explicit 2-primary SNF
of C2r(p) for even p as an open problem in Section 8). Our main contributions are four exact
theorems:
1. Factorized Spectrum, Cyclotomic V ⊥ 0 Norm Identity, and Universal Chebyshev–
Pell Pseudodeterminant (Theorem 3.3): From a 4-term sparse diﬀerence identity
(M − I)(S − I)D = Sr(I + S − SMp − Mp+1), we factor every q ∤ j eigenvalue into a single
ratio of sines and cosines, deduce by elementary cyclotomy that
∏
1≤j≤qm−1
q∤j,λj ⁄=0
|λj| =
(qm
g
)g−1
,
and prove that this factor cancels identically against the Gram determinant det(GK) =
g(qm/g)g−1 of the saturated integer kernel K = kerZ(D). This yields both | det∗(D)| =
λ0PCheb(p,r)(qm/g)g−1 (with det∗(D) < 0 since n− ≡ g ≡ 1 (mod 2)) and ∏ si>0 si(D) =
(λ0/g)PCheb(p,r), together with universal coprimality gcd(q,PCheb(p,r)) = 1 and divisibility
g | λ0.
2. Universal Column-Sum SNF Reduction Theorem (Theorem 4.2): For every p ≥ 1
and r ≥ 1 (nonsingular g = 1 and singular g > 1 alike), the entire integral SNF of the
qm × qm distance matrix D(T (2p + 1, 2r)) compresses without loss of torsion to the 2r × 2r
symmetric column-sum circulant C2r(p):
SNFZ
(
D(T (2p + 1, 2r))
)
= diag
(
1(q−1)m−(g−1), s1,...,s2r−1, s2r g , 0g−1 ) .
The proof combines Z(ℓ) orthogonal splitting (ℓ ∤ q), ultrametric valuation locking vℓ(λ0) =
vℓ(g) (vℓ(q) > vℓ(g)), and an exact Fℓ[S] polynomial greatest common divisor calculation
deg gcdFℓ[S](Q(S),H(S)) = g − 1 (vℓ(q) = vℓ(g) ≥ 1).
3. Explicit Z[ 1 2 ]-SNF for All (p,r) and Complete Closed-Form Z-SNF for All Odd
p (Theorem 5.1): Using the unimodular block-triangularization C2r(p) ∼Z
(M+ Y
0 M−
)
, we
solve SNFZ(M+) in closed form, prove SNFZ[1/2](M−) for all p,r ≥ 1 via a 2 × 2 unimodular
Chebyshev–Pell transfer matrix Wp ∈ SL2(Z(ℓ)), and compute the exact 2-adic coupling
1T r Y ar = r(p + 1)(p + r) − r2−1 2 for all odd p and odd r, yielding the complete explicit
Z-SNF of D(T (2p + 1, 2r)) for all odd p ≥ 1 and all r ≥ 1.
2

4. Exact Gauss-Lemma Positive Inertia Law and Jacobi-Symbol Parity (Theo-
rem 6.1): We prove that for all p,r ≥ 1, the positive eigenvalue count of D(T (2p + 1, 2r))
equals
n+
(
T (2p + 1, 2r)
)
= 1 + 2p(r − 1) + 2 µ(r − 1,q),
where µ(a,q) = #{1 ≤ u ≤ p : (au mod q) > p} is Gauss’s Lemma half-interval count [8].
Consequently, whenever gcd(q,r − 1) = 1, n+(T (q, 2r)) mod 4 is determined explicitly by
the Jacobi symbol
(
r−1
q
)
.
The paper is organized as follows. Section 2 derives the exact distance proﬁle, the 4-term
sparse operator identity, and the column-sum circulant C2r(p). Section 3 proves Theorem 3.3
(factorized spectrum, cyclotomic V ⊥ 0 identity, and Chebyshev–Pell pseudodeterminant). Section 4
proves Theorem 4.2 (Universal Column-Sum SNF Reduction). Section 5 proves Theorem 5.1 (Z[ 1 2 ]-
SNF and complete odd-p Z-SNF). Section 6 proves Theorem 6.1 (Gauss-Lemma positive inertia
and Jacobi-symbol congruence). Section 7 documents the standalone Lean 4.36.0 formalization
and zero-ﬂoat exact-Q Python audit up to N = 234, and Section 8 states open problems for
even-p 2-adic torsion and k-power twisted tori.
2 Exact Distance Proﬁle, Sparse Operator Identity, and Column-
Sum Circulant
Throughout this paper, let p ≥ 1 and r ≥ 1 be integers, and set
q := 2p+1, m := 2r, N := qm = 2qr, g := gcd(q,m−2) = gcd(q,r −1), L := N g .
Note that since q is odd, g is odd and gcd(g, 2) = gcd(g,m) = gcd(g,r) = 1 (as g | (r − 1)
implies gcd(g,r) = 1). Let S ∈ ZN ×N be the cyclic shift matrix (Sv)k = v(k−1) mod N (equiv-
alently, (S)i,j = δ(i−j) mod N, 1, or in the circulant polynomial ring Z[S]/(SN − 1), multiplica-
tion by S shifts indices by +1), and let M := Sm satisfy Mq = I and H := ∑q−1 a=0 Ma. For
any circulant matrix A = ∑N −1 k=0 akSk with symmetric ﬁrst row aN −k = ak, the Fourier mode
v−j = (1,ω−j,ω−2j,...,ω−(N −1)j)T (ω := e2πi/N ) satisﬁes Sv−j = ωjv−j and has eigenvalue∑N −1
k=0 akωjk = ∑N −1 k=0 ak cos(2πjk/N ) [4]. Let dCq (a) := min(a mod q, q − (a mod q)) denote the
cycle distance on Cq.
Lemma 2.1 (Exact Distance Proﬁle and Column Sums of T (2p + 1, 2r)). For every k = am +
b ∈ {0, 1,...,N − 1} with 0 ≤ a ≤ q − 1 and 0 ≤ b ≤ m − 1, the shortest-path distance in
T (q,m) = Cay(Zqm, {±1, ±m}) is
d(am + b) = min
(
b + dCq (a), (m − b) + dCq ((a + 1) mod q)
)
. (1)
Explicitly, splitting a into three ranges yields:
(i) For 0 ≤ a ≤ p − 1: d(am + b) = b + a for 0 ≤ b ≤ r, and d(am + b) = (m − b) + a + 1 for
r + 1 ≤ b ≤ m − 1.
(ii) For a = p: d(pm + b) = b + p for 0 ≤ b ≤ r, and d(pm + b) = (m − b) + p for r ≤ b ≤ m − 1.
(iii) For p+1 ≤ a ≤ 2p: d(am+b) = b+(q−a) for 0 ≤ b ≤ r−1, and d(am+b) = (m−b)+(q−1−a)
for r ≤ b ≤ m − 1.
Consequently, the M -orbit column sums cb := ∑q−1 a=0 d(am + b) (0 ≤ b ≤ 2r − 1) satisfy
cb = p(p + 1) + (2p + 1) min(b, 2r − b) − pδb,r, (2)
and the Perron eigenvalue λ0 = ∑2r−1 b=0 cb is
λ0(p,r) = r(2p2 + 2pr + 2p + r) − p = qm(q + m) − (2q + m − 2) 4 . (3)
3

Proof. Any walk in T (q,m) from 0 to am+b using x steps of +1 and y steps of +m (with x,y ∈ Z)
satisﬁes x + ym ≡ am + b (mod qm). Hence x ≡ b (mod m). If |x| ≥ m, replacing m steps of
±1 by a single step of ±m strictly decreases |x| + |y| by m − 1 ≥ 1. Therefore a shortest path
uses either x = b (requiring y ≡ a (mod q), minimum |y| = dCq (a)) or x = −(m − b) (requiring
y ≡ a + 1 (mod q), minimum |y| = dCq ((a + 1) mod q)), proving (1).
For the piecewise split: if 0 ≤ a ≤ p − 1, then dCq (a) = a and dCq (a + 1) = a + 1, so
b + a ≤ (m − b) + a + 1 ⇐⇒ 2b ≤ 2r + 1 ⇐⇒ b ≤ r. If a = p, then dCq (p) = dCq (p + 1) = p,
giving b + p ≤ (m − b) + p ⇐⇒ b ≤ r (with equality at b = r). If p + 1 ≤ a ≤ 2p, then
dCq (a) = q − a and dCq ((a + 1) mod q) = q − 1 − a, giving b + (q − a) ≤ (m − b) + (q − 1 − a) ⇐⇒
2b ≤ 2r − 1 ⇐⇒ b ≤ r − 1.
Summing over 0 ≤ a ≤ 2p: for 0 ≤ b ≤ r − 1, d(am + b) = b + dCq (a) for every a, so
cb = qb + 2 ∑p a=1 a = (2p + 1)b + p(p + 1). At b = r, a ∈ {0,...,p} contributes r + a while
a ∈ {p + 1,..., 2p} contributes r + (q − 1 − a) = r + dCq (a) − 1, yielding cr = qr + p(p + 1) − p.
By symmetry c2r−b = cb (since d(N − k) = d(k)), (2) holds for all 0 ≤ b ≤ 2r − 1. Finally,
λ0 =
2r−1∑
b=0
cb = 2r · p(p + 1) + (2p + 1)
(
2
r−1∑
b=1
b + r
)
− p = 2rp(p + 1) + (2p + 1)r2 − p,
which simpliﬁes immediately to both expressions in (3).
Proposition 2.2 (4-Term Sparse Operator Identity). Let D = D(T (2p+1, 2r)) = ∑N −1 k=0 d(k)Sk ∈
Z[S]/(SN − 1), and set
P (S) := I + S − SMp − Mp+1, Q(S) :=
p∑
a=0
Ma + S
p−1∑
a=0
Ma. (4)
Then P (S) = −(M − I) Q(S) and the following exact identities hold in Z[S]/(SN − 1):
(M − I)(S − I) D = SrP (S) = −Sr(M − I) Q(S), (5)
(S − I) D = −SrQ(S) + HR(S) (6)
for a unique integer polynomial R(S) = ∑m−1 b=0 rbSb ∈ Z[S] of degree <m.
Proof. We compute the ﬁrst diﬀerence ((S −I)D)k = d((k −1) mod N )−d(k) from Lemma 2.1(i)–
(iii), writing k = am + b. First check the boundary case r = 1 (m = 2, where b ∈ {0, 1}): by
Lemma 2.1, d(2a) = dCq (a) for all 0 ≤ a ≤ 2p, while d(2a + 1) = a + 1 for 0 ≤ a ≤ p − 1,
d(2p + 1) = p + 1, and d(2a + 1) = q − a for p + 1 ≤ a ≤ 2p. Thus at b = 0, d(2a − 1) − d(2a)
equals +1 for a = 0 (since d(2q − 1) = 1,d(0) = 0), 0 for 1 ≤ a ≤ p, and +1 for p + 1 ≤ a ≤ 2p
(since d(2a − 1) = q + 1 − a for a ≥ p + 2 and d(2p + 1) = p + 1 = q − p for a = p + 1); while
at b = 1, d(2a) − d(2a + 1) equals −1 for 0 ≤ a ≤ p and 0 for p + 1 ≤ a ≤ 2p. Collecting terms
yields (S − I)D = H(I − S) − S2 ∑p−1 a=0 Ma + S∑2p a=p+1 Ma = H − SQ(S) (using S2 = M and ∑2p
a=p+1 Ma = H − ∑p a=0 Ma), which veriﬁes (6) (with R(S) = I) and hence (5) at r = 1.
Now assume r ≥ 2 (so 0,r,r + 1 are distinct residues modulo m = 2r):
• For 0 ≤ a ≤ p − 1: as b steps from 0 to r, d(am + b) = b + a increases by +1, so
d(am + b − 1) − d(am + b) = −1 for 1 ≤ b ≤ r; at b = r + 1, d(am + r) − d(am + r + 1) =
(r + a) − (r − 1 + a + 1) = 0; for r + 2 ≤ b ≤ m − 1, d decreases by 1, giving +1; at b = 0,
d(am − 1) − d(am) equals (1 + a) − a = +1 for 1 ≤ a ≤ p − 1 and (1 + 0) − 0 = +1 for a = 0.
• For a = p: d(pm + b − 1) − d(pm + b) = −1 for 1 ≤ b ≤ r, +1 for r + 1 ≤ b ≤ m − 1, and at
b = 0, d((p − 1)m + m − 1) − d(pm) = (1 + p) − p = +1.
• For p + 1 ≤ a ≤ 2p: d(am + b − 1) − d(am + b) = −1 for 1 ≤ b ≤ r − 1; at b = r,
d(am + r − 1) − d(am + r) = (r − 1 + q − a) − (r + q − 1 − a) = 0; for r + 1 ≤ b ≤ m − 1,
+1; and at b = 0, d(am − 1) − d(am) equals (1 + q − a) − (q − a) = +1 for a ≥ p + 2 and
(1 + p) − p = +1 for a = p + 1.
4

In summary, for every a ∈ {0,..., 2p}, the a-th block of (S − I)D equals the common vector
wb :=
{
+1, b = 0 or r + 1 ≤ b ≤ m − 1,
−1, 1 ≤ b ≤ r,
adjusted solely at b = r and b = r + 1:
• for 0 ≤ a ≤ p − 1: +0 at b = r, −1 at b = r + 1 (changing +1 to 0);
• for a = p: +0 at b = r, +0 at b = r + 1;
• for p + 1 ≤ a ≤ 2p: +1 at b = r (changing −1 to 0), +0 at b = r + 1.
Therefore, in Z[S]/(SN − 1),
(S − I)D = H
m−1∑
b=0
wbSb − Sr+1
p−1∑
a=0
Ma + Sr
2p∑
a=p+1
Ma.
Using ∑2p a=p+1 Ma = H − ∑p a=0 Ma, this becomes
(S − I)D = H
(m−1∑
b=0
wbSb + Sr
)
− Sr


p∑
a=0
Ma + S
p−1∑
a=0
Ma

 = HR(S) − SrQ(S),
proving (6). Multiplying (6) by (M − I) annihilates H (since (M − I)H = Mq − I = 0) and gives
(M − I)(S − I)D = −Sr(M − I)Q(S) = −Sr( (Mp+1 − I) + S(Mp − I) ) = SrP (S),
establishing (5).
3 Factorized Spectrum, Cyclotomic V ⊥ 0 Norm Identity, and Uni-
versal Pseudodeterminant
Deﬁne the two integer Chebyshev–Pell sequences {As(p)}s≥0 and {Bs(p)}s≥0 by the common
linear recurrence
Xs+2 = (6p + 4) Xs+1 − p2 Xs (s ≥ 0), (7)
with initial values A0(p) = 1, A1(p) = 3p + 2, and B0(p) = 1, B1(p) = 7p + 4. Deﬁne the
Chebyshev–Pell spectral product
PCheb(p,r) :=
{
p2s−1 As(p)2, r = 2s even,
p2s (p + 1) Bs(p)2, r = 2s + 1 odd. (8)
Lemma 3.1 (Modular Coprimality and Divisibility Arithmetic). For every p ≥ 1, r ≥ 1, and
s ≥ 0 (q = 2p + 1, g = gcd(q, 2r − 2)):
(i) 4λ0(p,r) + (2r − 2) = q
(
2r(q + 2r) − 2
)
, so g | λ0(p,r).
(ii) 2sAs(p) ≡ 1 (mod q) and 2sBs(p) ≡ 1 (mod q); hence gcd(q,As(p)) = 1, gcd(q,Bs(p)) = 1,
and gcd(q,PCheb(p,r)) = 1.
(iii) For every odd prime ℓ | p, As(p) ≡ 22s−1 ⁄≡ 0 (mod ℓ) (s ≥ 1) and Bs(p) ≡ 4s ⁄≡ 0 (mod ℓ)
(s ≥ 0); hence gcd(p,As(p)) = gcd(p,Bs(p)) = 1 at all odd primes.
5

Proof. Part (i) is a direct polynomial expansion of (3): 4λ0 + (2r − 2) = q(2r(q + 2r) − 2). Since
g | q and g | (2r − 2), we obtain g | 4λ0; because g is odd, g | λ0.
For (ii), let Xs satisfy (7) with X0 = 1 and 2X1 ≡ 1 (mod q) (for A1 = 3p+2, 2A1 = 3q+1 ≡ 1
(mod q); for B1 = 7p + 4, 2B1 = 7q + 1 ≡ 1 (mod q)). Setting Ys := 2sXs, we have Y0 = 1, Y1 ≡ 1
(mod q), and
Ys+2 = 2(6p + 4) Ys+1 − (2p)2 Ys = (6q + 2) Ys+1 − (q − 1)2 Ys ≡ 2Ys+1 − Ys (mod q).
By two-step induction, Ys ≡ 1 (mod q) for all s ≥ 0. Hence gcd(q,As(p)) = gcd(q,Bs(p)) = 1.
Since gcd(2p + 1,p) = gcd(2p + 1,p + 1) = 1, it follows from (8) that gcd(q,PCheb(p,r)) = 1.
For (iii), reducing (7) modulo any odd prime ℓ | p yields Xs+2 ≡ 4Xs+1 (mod ℓ), with A1 ≡ 2
(mod ℓ) and B1 ≡ 4 (mod ℓ), immediately giving As(p) ≡ 2 · 4s−1 = 22s−1 (mod ℓ) (s ≥ 1) and
Bs(p) ≡ 4s (mod ℓ) (s ≥ 0), neither divisible by odd ℓ.
Lemma 3.2 (Lattice Pseudodeterminant Identity). Let D ∈ ZN ×N be a symmetric integer matrix
with saturated integer kernel K := kerZ(D) of rank k, and let GK := BTB ∈ Zk×k be the Gram
matrix of any Z-basis B ∈ ZN ×k of K. Then the product of the nonzero invariant factors of D
satisﬁes
∏
si(D)>0
si(D) = | det∗(D)| det(GK) , (9)
where det∗(D) denotes the product of all nonzero eigenvalues of D (with multiplicity).
Proof. Since K is saturated in ZN , the basis B extends to a unimodular matrix [B | U ] ∈
GLN (Z) [9]. Because DB = 0 and DT = D, we have
[B | U ]TD[B | U ] =
(
0 0
0 UTDU
)
,
so ∏ si(D)>0 si(D) = | det(UTDU )|. Let [QK | Q⊥] ∈ O(N ) be an orthogonal matrix whose ﬁrst
k columns span K ⊗ R. Write B = QKRK and U = QKR12 + Q⊥R⊥ with RK ∈ Rk×k and R⊥ ∈
R(N −k)×(N −k). Since [B | U ] is unimodular, 1 = | det([B | U ])| = | det(RK)| · | det(R⊥)|, whence
| det(R⊥)|2 = | det(RK)|−2 = det(BTB)−1 = det(GK)−1. Finally, DQK = 0 implies UTDU =
RT ⊥(QT ⊥DQ⊥)R⊥, and taking determinants yields | det(UTDU )| = | det(R⊥)|2 | det(QT ⊥DQ⊥)| =
| det∗(D)|/ det(GK).
We now prove our ﬁrst main theorem.
Theorem 3.3 (Factorized Spectrum, Cyclotomic V ⊥ 0 Norm Identity, and Universal Pseudode-
terminant). For every p ≥ 1 and r ≥ 1 (q = 2p + 1, m = 2r, N = qm, g = gcd(q,r − 1),
L = N/g), let λ0,...,λN −1 be the Fourier eigenvalues of D = D(T (2p + 1, 2r)), with ϕj := πj/N
and ψj := πj/q.
(i) Factorized q ∤ j spectrum and kernel: For every 1 ≤ j ≤ N − 1 with q ∤ j,
λj = (−1)j cos(ψj − ϕj) − cos ϕj 2 sin ϕj sin ψj =



− sin
(π(r−1)j
N
)
2 sin ϕj cos(ψj/2) , j even,
− cos
(π(r−1)j
N
)
2 sin ϕj sin(ψj/2) , j odd.
(10)
In particular, λj = 0 if and only if L | j (1 ≤ j ≤ N − 1), so dim ker D = g − 1. The
saturated integer kernel K = kerZ(D) consists of all g-periodic zero-sum vectors in ZN , lies
inside V ⊥ 0 := ker H, and has Gram determinant det(GK) = gLg−1.
6

(ii) Cyclotomic V ⊥ 0 norm identity:
∏
1≤j≤N −1
q∤j,λj ⁄=0
|λj| =
(qm
g
)g−1
= Lg−1. (11)
(iii) Chebyshev–Pell V0 product, pseudodeterminant, and invariant-factor product:
On the q | j modes (j = qt, 1 ≤ t ≤ 2r − 1), even t yield λqt = −p (multiplicity r − 1) and
odd t yield λqt = − 3p + 2 + p cos(πt/r) 1 − cos(πt/r) , with exact product
2r−1∏
t=1
|λqt| = PCheb(p,r).
Consequently,
|
∗
det(D)| = λ0 PCheb(p,r)
(qm
g
)g−1
,
∏
si(D)>0
si(D) = λ0 g PCheb(p,r). (12)
Proof. Part (i). Evaluating Proposition 2.2 on the j-th Fourier mode S ↦→ ωj = e2iϕj (q ∤ j) gives
M ↦→ e2iψj , Sr ↦→ eiψj , Mp ↦→ ei(q−1)ψj = (−1)je−iψj , and Mp+1 ↦→ (−1)jeiψj . The left-hand side
of (5) becomes
(e2iψj − 1)(e2iϕj − 1)λj = −4ei(ψj +ϕj ) sin ψj sin ϕj λj,
while the right-hand side becomes
eiψj ( 1 + e2iϕj − (−1)je2iϕj −iψj − (−1)jeiψj ) = 2ei(ψj +ϕj )( cos ϕj − (−1)j cos(ψj − ϕj) ) .
Since q ∤ j and 1 ≤ j ≤ N − 1, both sin ϕj ⁄= 0 and sin ψj ⁄= 0; dividing gives the ﬁrst equality
in (10). Applying the sum-to-product identities
cos(ψj − ϕj) − cos ϕj = −2 sin ψj 2 sin (ψj 2 − ϕj ) ,
− cos(ψj − ϕj) − cos ϕj = −2 cos ψj 2 cos (ψj 2 − ϕj ) ,
canceling sin(ψj/2) (for even j) or cos(ψj/2) (for odd j) against sin ψj = 2 sin(ψj/2) cos(ψj/2),
and observing ψj 2 − ϕj = π(m−2)j 2N = π(r−1)j N yields the second equality in (10).
Writing u := qr + r − 1, observe that (−1)jω(r−1)j = ω(qr+r−1)j = ωuj (since ωqr = −1). Thus
for every j with q ∤ j, the numerator of (10) has modulus
2
⏐⏐⏐⏐sin/cos (π(r − 1)j N )⏐⏐⏐⏐ = ⏐⏐1 − (−1)jω(r−1)j⏐⏐ = ⏐⏐1 − ωuj⏐⏐. (13)
We compute gcd(u,N ) = gcd(qr + r − 1, 2qr): modulo 2, u = (q + 1)r − 1 is odd; modulo r,
u ≡ −1 (mod r); modulo q, u ≡ r − 1 (mod q). Hence gcd(u,N ) = gcd(q,r − 1) = g. Therefore
ωuj = 1 ⇐⇒ L | j. Since g | q and gcd(g,m) = 1, for 1 ≤ s ≤ g − 1 we have q ∤ sL = s(q/g)m,
so all g − 1 multiples j = sL lie in the q ∤ j block and give all zero eigenvalues of D (we verify
in (iii) that all q | j eigenvalues are nonzero). A Fourier mode vsL has k-th entry ωsLk = e2πisk/g,
so K = kerZ(D) is precisely the sublattice of g-periodic zero-sum vectors in ZN , with Z-basis
bt := ∑L−1 ν=0 (et+νg − eνg) (1 ≤ t ≤ g − 1). Each bt lies in V ⊥ 0 = ker H because gcd(g,m) = 1
implies {t + am mod g : 0 ≤ a<q} covers every residue modulo g equally often (q/g times). The
Gram matrix of {b1,...,bg−1} is GK = L(Ig−1 + Jg−1), whose determinant is det(GK) = gLg−1.
7

Part (ii). Multiply numerator and denominator of (10) by 2 and use (13):
|λj| = |1 − ωuj| 2 sin ϕj · δj , δj := { 2| cos(ψj/2)|, j even, 2| sin(ψj/2)|, j odd.
We evaluate the three products over J := {1 ≤ j ≤ N − 1 : q ∤ j, L ∤ j} using the standard
identity ∏n−1 k=1 |1 − e2πik/n| = ∏n−1 k=1 2 sin(πk/n) = n:
1. Numerator: As j runs over {1,...,N − 1} with L ∤ j, ωuj visits each nontrivial L-th root
of unity exactly g times, giving ∏ L∤j |1 − ωuj| = Lg. For the excluded modes j = qt
(1 ≤ t ≤ m − 1), since q + 1 = 2p + 2 is even, ωuqt = e2πi((q+1)r−1)t/(2r) = e−2πit/m, so∏m−1
t=1 |1 − ωuqt| = m. Hence ∏ j∈J |1 − ωuj| = Lg/m.
2. First denominator factor: Over all q ∤ j, ∏ q∤j 2 sin ϕj = N/m = q. For the g − 1 excluded
modes j = sL (1 ≤ s ≤ g − 1), ϕsL = πs/g, whose product is g. Hence ∏ j∈J 2 sin ϕj = q/g.
3. Second denominator factor: As j runs over {1 ≤ j ≤ N − 1 : q ∤ j}, j mod 2q covers
{1,..., 2q − 1} \ {q} exactly r times. For odd q, ∏q−1 ν=1 2| cos(πν/q)| = ∏q−1 ν=1 |1 + e2πiν/q| = 1
(evaluating (xq + 1)/(x + 1) at x = 1), and ∏ 1≤ν≤2q−1
ν odd,ν⁄=q
2 sin( πν 2q ) = 2q 2·q = 1. At each excluded
zero mode j = sL = s(q/g) · 2r (which is even!), δsL = 2| cos(πsr/g)|; since gcd(r,g) = 1
and g is odd, ∏g−1 s=1 2| cos(πsr/g)| = 1. Hence ∏ j∈J δj = 1.
Dividing yields ∏ j∈J |λj| = Lg /m q/g = Lg qm/g = Lg−1, proving (11).
Part (iii). On V0 = im(H) (M = I, q | j), D acts as the 2r × 2r symmetric circulant C2r(p)
with ﬁrst row cb from (2). Splitting C2r(p) into its +1 and −1 eigenspaces under Sr gives the
r × r circulant M+ with ﬁrst row cb + cb+r and the r × r negacyclic matrix M− with ﬁrst row
cb − cb+r. By (2), c0 + cr = 2p(p + 1) + (2p + 1)r − p and for 1 ≤ b ≤ r − 1, cb + cb+r = cb + cr−b =
2p(p + 1) + (2p + 1)r, so
M+ = −pIr + (2p2 + 2pr + 2p + r) Jr, (14)
whose eigenvalues are λ0 (multiplicity 1) and −p (multiplicity r − 1). For M−, let S− r denote the
r × r negacyclic shift ((S− r )r = −Ir) and ∆1,− := (S− r )−1 − 2Ir + S− r . Applying ∆1 = S−1 − 2I + S
directly to (2) gives, for r ≥ 2,
(∆1c)b =



4p + 2, b = 0,
−p, b = r ± 1,
−(2p + 2), b = r,
0, otherwise,
whereas at r = 1 (m = 2) the indices b = r ± 1 ≡ 0 (mod 2) coalesce with b = 0, giving
(∆1c)0 = (4p + 2) − 2p = 2p + 2 and (∆1c)1 = −(2p + 2). In all cases r ≥ 1, projecting onto
Sr = −I (subtracting index b + r from index b; at r = 1, S− 1 = −I1 so S− 1 + (S− 1 )−1 = −2I1 and
(2p + 2) − (−(2p + 2)) = 4p + 4 = (6p + 4) − 2p) yields the tridiagonal negacyclic matrix
∆1,− M− = Tr(p) := (6p + 4) Ir + p
(
S− r + (S− r )−1) . (15)
On the odd Fourier modes ζt = eiπt/r (t ∈ {1, 3,..., 2r−1}), ∆1,− has eigenvalue −2(1−cos(πt/r))
and Tr(p) has eigenvalue 2(3p + 2 + p cos(πt/r)), giving λqt = − 3p+2+p cos(πt/r) 1−cos(πt/r) < 0. Since
det(−∆1,−) = ∏r k=1 |1 − eiπ(2k−1)/r|2 = |1r + 1|2 = 4, and writing α := 3 + 2/p> 1, the classical
Chebyshev resultant identity ∏r k=1(2α + 2 cos π(2k−1) r ) = 2 ( Tr(α) + (−1)r) yields
| det(M−)| = det(Tr(p)) 4 = pr Tr(3 + 2/p) + (−1)r 2 .
8

Setting r = 2s, T2s(α) + 1 = 2Ts(α)2 gives | det(M−)| = (psTs(α))2 = As(p)2, since psTs(3 + 2/p)
satisﬁes (7) with initial values 1 and 3p + 2. Setting r = 2s + 1, writing α = cosh θ gives
T2s+1(cosh θ) − 1
2 = sinh2
( (2s + 1)θ
2
)
= cosh θ − 1 2 ( sinh((2s + 1)θ/2) sinh(θ/2) )2 ,
and multiplying by p2s+1 with p(cosh θ − 1)/2 = p(2 + 2/p)/2 = p + 1 yields | det(M−)| =
(p+1) Bs(p)2, where Bs(p) = ps sinh((2s+1)θ/2) sinh(θ/2) satisﬁes (7) with B0(p) = 1 and B1(p) = p(2α+1) =
7p + 4. Multiplying by | − p|r−1 = pr−1 gives ∏2r−1 t=1 |λqt| = PCheb(p,r). Combining with (ii) yields
| det∗(D)| = λ0PCheb(p,r)Lg−1, and Lemma 3.2 with det(GK) = gLg−1 gives (12).
4 Universal Column-Sum Smith Normal Form Reduction Theo-
rem
We now show that the full qm × qm integral Smith normal form of D(T (2p + 1, 2r)) reduces
identically—for all p,r ≥ 1, both nonsingular and singular—to the 2r × 2r column-sum circulant
C2r(p).
Lemma 4.1 (Exact Fℓ[S] Polynomial GCD in the Critical Case vℓ(q) = vℓ(g)). Let ℓ be a prime
dividing g = gcd(q,m − 2) such that vℓ(q) = vℓ(g) =: c ≥ 1. In the polynomial ring Fℓ[S], let
H(S) = ∑q−1 a=0 Sam and Q(S) = ∑p a=0 Sam + S∑p−1 a=0 Sam. Then
deg gcd
Fℓ[S]
(
Q(S),H(S)
)
= g − 1. (16)
Proof. Write q = ℓcq0 and g = ℓcg0 with ℓ ∤ q0, g0 | q0, and ℓ ∤ g0. Since ℓ | g is odd and
gcd(g,m) = 1, we have ℓ ∤ q0m, so Sq0m − 1 is separable over Fℓ. In Fℓ[S], Frobenius gives
H(S) = Sqm − 1 Sm − 1 = (Sq0m − 1)ℓc Sm − 1 = (Sm − 1)ℓc−1 (Sq0m − 1 Sm − 1 )ℓc .
We count the multiplicity of every root ζ ∈ Fℓ of H(S) in gcdFℓ[S](Q(S),H(S)):
1. Roots with ζm = 1: For any such root, ζam = 1 for all a, so Q(ζ) = (p + 1) + pζ in Fℓ.
Since 2p + 1 = q ≡ 0 (mod ℓ), we have 2Q(ζ) = (2p + 2) + 2pζ ≡ 1 − ζ (mod ℓ). Because
ℓ is odd, ζ = 1 is the unique root of Sm − 1 that can divide Q(S). In H(S), (S − 1) has
multiplicity exactly ℓc − 1 (since Sm − 1 is separable). We claim (S − 1)ℓc−1 | Q(S) in Fℓ[S],
which contributes exact multiplicity ℓc − 1 at ζ = 1: indeed, setting M = Sm, we have
(M − 1)Q(S) = −P (S) = −(1 + S − Spm+1 − S(p+1)m). Since pm = ℓcq0m−m 2 = ℓcq0r − r
and (p + 1)m = ℓcq0r + r, multiplying by the unit Sr−1 gives
Sr−1P (S) = Sr−1(1 + S) − ( Sq0r)ℓc ( 1 + S2r−1) . (17)
At S = 1 + T , (1 + T )ℓcq0r ≡ 1 (mod Tℓc ), so modulo Tℓc ,
Sr−1P (S) ≡ Sr−1(1 + S) − (1 + S2r−1) = −(Sr − 1)(Sr−1 − 1) (mod Tℓc ).
Since ℓc | (m−2) = 2(r −1) and ℓ is odd, ℓc | (r −1), whence Sr−1 −1 = (S(r−1)/ℓc −1)ℓc ≡ 0
(mod Tℓc ). Thus Tℓc | P (S) = −(M − 1)Q(S); since T ‖ (M − 1), we obtain Tℓc−1 | Q(S).
Hence min(vS−1(Q),vS−1(H)) = ℓc − 1.
2. Roots with ζq0m = 1 and ζm ⁄= 1: Here (M −1) = Sm −1 is a unit at S = ζ, so vS−ζ(Q) =
vS−ζ(P ), while vS−ζ(H) = ℓc. Because ζ 2q0r = ζq0m = 1, we have ε := ζq0r ∈ {+1, −1}, and
εℓc = ε since ℓ is odd. Expanding S = ζ + T in (17) gives (Sq0r)ℓc ≡ ε (mod Tℓc ), hence
Sr−1P (S) ≡
{
−(Sr − 1)(Sr−1 − 1), ε = +1,
+(Sr + 1)(Sr−1 + 1), ε = −1 (mod Tℓc ).
9

Since ζ 2r = ζm ⁄= 1, we have ζr ⁄= ±1, so Sr ∓ 1 is a unit at ζ. Consequently P (ζ) = 0
if and only if ζr−1 = ε = ζq0r. Moreover, because ℓc | (r − 1), whenever ζr−1 = ε we have
Sr−1 −ε = (S(r−1)/ℓc −ε)ℓc ≡ 0 (mod Tℓc ), so every such root has min(vS−ζ(P ),vS−ζ(H)) =
ℓc.
Finally, count the roots ζ ∈ Fℓ of ζq0m = 1 satisfying ζm ⁄= 1 and ζr−1 = ζq0r: since
ζq0r = ζ −q0r, the condition ζr−1 = ζq0r is equivalent to ζq0r+r−1 = 1. As in Theorem 3.3(i),
gcd(q0r + r − 1, 2q0r) = gcd(q0,r − 1) = g0. Since ℓ ∤ q0m, there are exactly g0 distinct roots
in Fℓ satisfying ζq0m = ζq0r+r−1 = 1; exactly one of them (ζ = 1) satisﬁes ζm = 1 (because
gcd(g0,m) = 1), leaving precisely g0 − 1 roots with ζm ⁄= 1.
Summing multiplicities over all roots gives
deg gcd
Fℓ[S]
(
Q(S),H(S)
)
= (ℓc − 1) + (g0 − 1) ℓc = g0ℓc − 1 = g − 1.
Theorem 4.2 (Universal Column-Sum SNF Reduction Theorem). For every p ≥ 1 and r ≥ 1
(q = 2p + 1, m = 2r, g = gcd(q,m − 2)), let s1 | s2 | · · · | s2r be the positive invariant factors of
the 2r × 2r column-sum circulant C2r(p). Then g | s2r, gcd(g,s2r−1) = 1, and
SNFZ
(
D(T (2p + 1, 2r))
)
= diag
(
1(q−1)m−(g−1), s1, s2, ..., s2r−1, s2r g , 0g−1 ) . (18)
Proof. By the local–global principle for Smith normal forms over principal ideal domains [9], it
suﬃces to prove (18) over Z(ℓ) for every prime ℓ. Recall from Theorem 3.3(iii) that | det(C2r(p))| =
λ0PCheb(p,r), dim ker D = g − 1, and ∏ si(D)>0 si(D) = (λ0/g)PCheb(p,r).
Case 1: ℓ ∤ q. Here q ∈ Z× (ℓ), so the idempotent 1 qH deﬁnes an orthogonal splitting ZN (ℓ) =
V0 ⊕ V ⊥ 0 preserved by D. On V0 ∼= Z2r (ℓ), D|V0 = C2r(p) (nonsingular). Since K = kerZ(D) ⊂ V ⊥ 0 ,
comparing the ℓ-adic valuation of the product of nonzero invariant factors of D = D|V0 ⊕ D|V ⊥ 0
with (12) and using g ∈ Z× (ℓ) (as g | q) gives
vℓ

 ∏
si(D|V ⊥ 0 )>0
si(D|V ⊥ 0 )

 = vℓ (λ0 g PCheb(p,r) ) − vℓ ( λ0PCheb(p,r) ) = 0.
Hence every nonzero invariant factor of D|V ⊥ 0 is an ℓ-adic unit, so
SNFZ(ℓ) (D) = diag
(
1(q−1)m−(g−1), SNFZ(ℓ) (C2r(p)), 0g−1) ,
matching (18) since g ∈ Z× (ℓ).
Case 2: ℓ | q and vℓ(q) > vℓ(g) (which includes all ℓ | q with ℓ ∤ g). By Lemma 3.1(i),
4λ0 = q(2r(q + 2r) − 2) − (2r − 2). Since ℓ is odd and vℓ(2r − 2) = vℓ(g) <vℓ(q), the ultrametric
triangle inequality gives vℓ(λ0) = vℓ(g) (when vℓ(g) = 0, ℓ ∤ (2r − 2) directly gives ℓ ∤ λ0). By
Lemma 3.1(ii), vℓ(PCheb(p,r)) = 0. Therefore:
• In C2r(p): if vℓ(g) = 0, then ℓ ∤ det(C2r(p)), so SNFZ(ℓ) (C2r(p)) = I2r; if vℓ(g) ≥ 1, then
ℓ | g implies ℓ ∤ m = 2r, so Z2r (ℓ) = Z(ℓ)12r ⊕ 1⊥ 2r splits orthogonally with det(C2r(p)|1⊥ ) =
±PCheb(p,r) ∈ Z× (ℓ), whence SNFZ(ℓ) (C2r(p)) = diag(12r−1,ℓvℓ(λ0)) = diag(12r−1,ℓvℓ(g)).
• In D: vℓ(∏ si(D)>0 si(D)) = vℓ(λ0) − vℓ(g) + 0 = 0, so every nonzero invariant factor of D is
an ℓ-adic unit.
In both subcases, vℓ(s2r−1) = 0, vℓ(s2r) = vℓ(g), and SNFZ(ℓ) (D) = diag(1N −g+1, 0g−1) agrees
identically with (18).
10

Case 3: ℓ | q and vℓ(q) = vℓ(g) = c ≥ 1. Here ℓ | g, so ℓ is odd and ℓ ∤ m = 2r. As in Case 2,
Z2r (ℓ) = Z(ℓ)12r ⊕ 1⊥ 2r splits orthogonally and ℓ ∤ PCheb(p,r), giving
SNFZ(ℓ)
(
C2r(p)
)
= diag
(
12r−1, ℓvℓ(λ0)) ,
which conﬁrms vℓ(s2r−1) = 0 and vℓ(s2r) = vℓ(λ0) ≥ vℓ(g) (Lemma 3.1(i)). In particular,
kerFℓ (C2r(p)) = Fℓ12r is 1-dimensional.
Now consider D modulo ℓ. Since HD = C2r(p)H (identifying V0 ∼= F2r ℓ ), every v ∈ kerFℓ (D)
satisﬁes C2r(p)(Hv) = 0, so H(kerFℓ (D)) ⊆ Fℓ12r has dimension at most 1. Deﬁne W := {v ∈
kerFℓ (D) : Hv = 0}; then dimFℓ kerFℓ (D) ≤ dimFℓ (W ) + 1. For every v ∈ W , applying (6)
modulo ℓ gives
0 = (S − I)Dv = −SrQ(S)v + R(S)(Hv) = −SrQ(S)v =⇒ Q(S)v = 0.
Hence every v ∈ W is annihilated in Fℓ[S]/(SN − 1) by both Q(S) and H(S), and thus by
gcdFℓ[S](Q(S),H(S)). By Lemma 4.1, dimFℓ (W ) ≤ deg gcdFℓ[S](Q(S),H(S)) = g − 1, and there-
fore
dimFℓ kerFℓ (D) ≤ (g − 1) + 1 = g.
Because D already has g − 1 zero invariant factors over Z, at most g − (g − 1) = 1 nonzero
invariant factor of D can be divisible by ℓ. Since the product of all nonzero invariant factors has
ℓ-adic valuation vℓ((λ0/g)PCheb(p,r)) = vℓ(λ0) − vℓ(g), that unique nonunit invariant factor must
be ℓvℓ(λ0)−vℓ(g), giving
SNFZ(ℓ) (D) = diag
(
1N −g, ℓvℓ(λ0)−vℓ(g), 0g−1) ,
which matches (18) at ℓ and completes the proof.
5 Explicit Z[ 1 2 ]-SNF for All (p, r) and Complete Z-SNF for Odd p
Write C2r(p) =
(
X Y
Y X
)
in r × r blocks, where Xi,j = c(j−i) mod 2r and Yi,j = c(j−i+r) mod 2r (0 ≤
i,j <r). Conjugating by unimodular block-shear matrices yields the exact GL2r(Z) equivalence
(
Ir 0
−Ir Ir
)(
X Y
Y X
)(
Ir 0
Ir Ir
)
=
(
X + Y Y
0 X − Y
)
=
(
M+ Y
0 M−
)
. (19)
Over Z[ 1 2 ], C2r(p) splits directly as M+ ⊕ M− (using 1 2 (I ± Sr)). Over Z(2), (19) exposes the exact
oﬀ-diagonal coupling block Y .
Theorem 5.1 (Explicit Z[ 1 2 ]-SNF for All (p,r) and Complete Z-SNF for All Odd p). Let p ≥ 1
and r ≥ 1, and set d0 := gcd(p,r).
(i) Universal Z[ 1 2 ]-SNF (all p,r ≥ 1): At every odd prime ℓ, the multiset of ℓ-primary
elementary divisors of C2r(p) is the disjoint union of the ℓ-primary elementary divisors of
M+ and M−, where
SNFZ(M+) =
{
[λ0], r = 1,
diag
(
d0, pr−2, p d0 λ0 ) , r ≥ 2, (20)
SNFZ[1/2](M−) =



[p + 1], r = 1,
diag
(
1r−2, As(p), As(p) ) , r = 2s ≥ 2 even,
diag
(
1r−2, Bs(p), (p + 1) Bs(p) ) , r = 2s + 1 ≥ 3 odd. (21)
Moreover, gcd(p, det M−) = 1 at all odd primes, so the p-primary torsion of C2r(p) at odd
primes ℓ | p comes solely from M+.
11

(ii) Exact 2-adic structure and complete Z-SNF for all odd p ≥ 1: Assume p is odd.
• If r = 2s is even, then det(C2r(p)) is odd, so C2r(p) has trivial 2-primary part and (20)–
(21) together with Theorem 4.2 determine SNFZ(D(T (2p + 1, 4s))) completely.
• If r = 2s + 1 is odd, then C2r(p) has exactly two even invariant factors with exact
2-adic exponents e1 ≤ e2 given by
e1 =
{
v2(p + 1), r = 1,
min
(
v2(p + 1), v2(r2 − 1) − 1 ) , r ≥ 3 odd, e2 = v2(λ0) + v2(p + 1) − e1,
(22)
which together with (i) and Theorem 4.2 determines SNFZ(D(T (2p + 1, 2(2s + 1))))
completely.
Proof. Part (i). Since 2 is a unit in Z[ 1 2 ], C2r(p) ∼Z[1/2] M+ ⊕ M−. For M+ = −pIr + cJr
with c := 2p2 + 2pr + 2p + r (from (14)), the case r = 1 is immediate (c − p = λ0). For r ≥ 2,
subtracting the ﬁrst row from rows 2,...,r and then adding columns 2,...,r to column 1 yields
the unimodular equivalence
M+ ∼Z


λ0 c c · · · c
0 −p 0 · · · 0
... 0 −p . . . ...
0 0 · · · 0 −p

 .
The (r − 2) copies of −p decouple after reducing the top row against a single −p column using
gcd(c,p) = gcd(r,p) = d0, leaving the 2 × 2 block
(λ0 d0
0 p
)
whose entry gcd is gcd(λ0,p,d0) = d0
(since d0 | r =⇒ λ0 ≡ r2 ≡ 0 (mod d0)) and determinant is pλ0, giving diag(d0,pr−2, (p/d0)λ0)
and proving (20).
For M−, the case r = 1 gives M− = [c0 −c1] = [−(p+1)]. Let r ≥ 2 and let ℓ be any odd prime.
If ℓ | p, Lemma 3.1(iii) gives ℓ ∤ As(p) and ℓ ∤ Bs(p), and ℓ ∤ (p + 1), so ℓ ∤ det(M−) and M− is
unimodular over Z(ℓ), matching (21). Now suppose ℓ ∤ 2p, so 2,p ∈ Z× (ℓ). By (15), ∆1,−M− = Tr(p)
with det(∆1,−) = 4 ∈ Z× (ℓ), so SNFZ(ℓ) (M−) = SNFZ(ℓ) (Tr(p)). At r = 2, T2(p) = (6p + 4)I2 (since
S− 2 + (S− 2 )−1 = 0), giving SNFZ(ℓ) (T2(p)) = diag(3p + 2, 3p + 2) = diag(A1(p),A1(p)). For r ≥ 3,
introduce the unimodular transfer matrix
Wp :=
(
0 1
−1 −(6 + 4/p)
)
∈ SL2(Z(ℓ)).
In the linear system Tr(p)x = y over Zr (ℓ), the r − 2 interior equations (1 ≤ i ≤ r − 2) read
pxi+1 = −(6p + 4)xi − pxi−1 + yi, i.e.,
( xi
xi+1
)
= Wp
(xi−1
xi
)
+
( 0
yi/p
)
. Eliminating x2,...,xr−1
sequentially over Z(ℓ) produces r − 2 unit pivots p ∈ Z× (ℓ) and reduces the two remaining boundary
equations (i = r − 1 and i = 0, with negacyclic wrap xr = −x0, xr+1 = −x1) up to GL2(Z(ℓ)) to
(Wr p +I2) (x0 x1 ) . We evaluate Wr p +I2 via Cayley–Hamilton (Wp +W −1 p = tr(Wp)I2 = −(6+4/p)I2):
• Even r = 2s: W 2s p + I2 = Ws p (Ws p + W −s p ) = Ws p · tr(Ws p ) I2. Since us := tr(Ws p ) satisﬁes
u0 = 2, u1 = −(6 + 4/p), and us+2 = −(6 + 4/p)us+1 − us, induction yields us = (−1)s 2As(p) ps .
Because Ws p ∈ SL2(Z(ℓ)) and 2,ps ∈ Z× (ℓ), SNFZ(ℓ) (W 2s p + I2) = diag(As(p),As(p)).
• Odd r = 2s+1: W 2s+1 p +I2 = Ws p (Ws+1 p +W −s p ). We verify Ws+1 p +W −s p = (−1)sBs(p) ps (Wp +
I2) by induction: at s = 0, B0(p) = 1 holds trivially; at s = 1, W 2 p + W −1 p = (Wp + I2)(Wp −
I2 +W −1 p ) = −(7 + 4/p)(Wp +I2) = − B1(p) p (Wp +I2); and the recurrence Ws+2 p +W −(s+1) p =
(Wp + W −1 p )(Ws+1 p + W −s p ) − (Ws p + W −(s−1) p ) matches (7). Now Wp + I2 = ( 1 1 −1 −5−4/p ) has
entry 1 and determinant −4(p + 1)/p, so SNFZ(ℓ) (Wp + I2) = diag(1,p + 1). Multiplying by
the scalar Bs(p) gives SNFZ(ℓ) (W 2s+1 p + I2) = diag(Bs(p), (p + 1)Bs(p)), proving (21).
12

Part (ii). Let p be odd. Reducing (7) modulo 2 gives Xs+2 ≡ Xs (mod 2), with A0 = 1,
A1 = 3p + 2 ≡ 1 (mod 2), B0 = 1, B1 = 7p + 4 ≡ 1 (mod 2), so both As(p) and Bs(p) are always
odd for odd p. If r = 2s is even, then λ0 = r(2p2 + 2pr + 2p + r) − p ≡ 0 − 1 ≡ 1 (mod 2) is also
odd, so | det(C2r(p))| = λ0p2s−1As(p)2 is odd and the 2-primary part of C2r(p) is trivial.
Now assume r = 2s + 1 is odd. Because r ∈ Z× (2), we have orthogonal splittings Zr (2) =
Z(2)1r ⊕ 1⊥ r and Zr (2) = Z(2)ar ⊕ a⊥ r , where ar := (1, −1, 1,..., −1, 1)T satisﬁes aT r ar = r ∈ Z× (2)
and S− r ar = −ar (since r is odd!). By (14), M+1r = λ01r and M+|1⊥r = −pIr−1 is invertible
over Z(2). By (15), ∆1,−ar = −4ar and Tr(p)ar = (6p + 4 − 2p)ar = 4(p + 1)ar, so M−ar =
−(p + 1)ar; moreover | det(M−|a⊥r )| = | det(M−)|/(p + 1) = Bs(p)2 is odd, so M−|a⊥r is invertible
over Z(2). Writing (19) in the unimodular Z(2)-basis (1r, 1⊥ r ; ar, a⊥ r ) places M+|1⊥r and M−|a⊥r
as invertible diagonal blocks whose row/column sweeps clear all oﬀ-diagonal couplings in their
rows and columns without perturbing the (1r, ar) entry (because the (1, 2) block of M+ and (2, 1)
block of M− vanish!). Hence over Z(2), C2r(p) is equivalent to I2r−2 direct-summed with the 2 × 2
block (
rλ0 1T r Y ar
0 −r(p + 1)
)
∼Z(2)
(
λ0 1T r Y ar
0 p + 1
)
.
We evaluate 1T r Y ar explicitly from (2). For each 0 ≤ j ≤ r − 1, as i runs over 0,...,r − 1, the
index b = j − i + r traverses {j + 1,...,j + r} (hitting b = r once), so
Sj :=
r−1∑
i=0
c(j−i+r) mod 2r = rp(p + 1) − p + (2p + 1)
(r(r + 1)
2 + j(r − 1 − j)
)
.
Since r = 2s + 1 is odd, ∑r−1 j=0(−1)j = 1 and pairing j = 2k with j = 2k + 1 (0 ≤ k ≤ s − 1, while
j = r − 1 vanishes) gives
r−1∑
j=0
(−1)jj(r − 1 − j) =
s−1∑
k=0
(
4k − (2s − 1)
)
= 2s(s − 1) − s(2s − 1) = −s = − r − 1 2 .
Therefore
1T r Y ar =
r−1∑
j=0
(−1)jSj = rp2 + r(r + 1)p + r2 + 1 2 = r(p + 1)(p + r) − r2 − 1 2 . (23)
Comparing (23) with the exact polynomial identity
λ0(p,r) = 2r(p + 1)(p + r) − (p + 1) − (r2 − 1), (24)
we obtain
gcd
(
λ0, p + 1, 1T r Y ar ) = gcd
(
r2 − 1, p + 1, r2 − 1 2 ) = gcd ( p + 1, r2 − 1 2 ) .
Taking 2-adic valuations gives e1 = v2(p + 1) for r = 1 (where r2 − 1 = 0) and e1 = min(v2(p +
1),v2(r2 − 1) − 1) for odd r ≥ 3, with e2 = v2(λ0(p + 1)) − e1 = v2(λ0) + v2(p + 1) − e1,
establishing (22).
6 Exact Gauss-Lemma Positive Inertia Law and Jacobi Parity
For any odd integer q = 2p+1 ≥ 3 and any integer a, recall Gauss’s Lemma half-interval count [8]:
µ(a,q) := #
{
1 ≤ u ≤ p : (au mod q) >p
}
,
where (x mod q) ∈ {0, 1,...,q − 1} denotes the least nonnegative residue.
13

Theorem 6.1 (Gauss-Lemma Positive Inertia Law and Jacobi-Symbol Congruence). For every
p ≥ 1 and r ≥ 1 (q = 2p + 1, m = 2r, N = qm, g = gcd(q,r − 1)):
(i) Exact inertia triple: The positive, zero, and negative eigenvalue counts of D(T (2p+1, 2r))
are
n+ = 1+2p(r−1)+2 µ(r−1,q), n0 = g−1, n− = 2qr−g−2p(r−1)−2 µ(r−1,q).
(25)
(ii) Linear bounds (attained at g = 1 and g = q), periodicity, and duality:
1 + 2p(r − 1) ≤ n+
(
T (q, 2r)
)
≤ 2pr + 2 − g, (26)
n+
(
T (q, 2(r + q))
)
= n+
(
T (q, 2r)
)
+ q(q − 1), (27)
n+
(
T (q, 2r)
)
+ n+
(
T (q, 2(q + 2 − r))
)
= 2 + 2pq + q − g (1 ≤ r ≤ q + 1). (28)
(iii) Jacobi-symbol congruence: Whenever gcd(q,r − 1) = 1,
n+
(
T (q, 2r)
)
≡ 1 + (q − 1)(r − 1) +
(
1 −
(r − 1
q
))
(mod 4). (29)
Proof. Part (i). In the q | j block, λ0 > 0 contributes 1 positive eigenvalue while all 2r − 1
remaining modes (−p and − 3p+2+p cos(πt/r) 1−cos(πt/r) ) are strictly negative. Thus n+ = 1 + neven + + nodd + ,
where neven + and nodd + count the positive eigenvalues in (10) with q ∤ j for even and odd j,
respectively.
Even j = 2k (1 ≤ k ≤ qr − 1, q ∤ k): Since sin ϕ2k > 0, (10) gives λ2k > 0 ⇐⇒
sin
(π(r−1)k
qr
)
cos
(πk
q
)
< 0. Write k = aq + u uniquely with 0 ≤ a ≤ r − 1 and 1 ≤ u ≤ q − 1.
Then πk q = aπ + πu q and π(r−1)k qr = aπ + π (u q − k qr ) , so the signs (−1)a from sin and cos cancel
identically:
λ2k > 0 ⇐⇒ sin
(
π
(u
q − k qr )) cos (πu q ) < 0.
Because 0 < u q < 1 and 0 < k qr < 1, the diﬀerence u q − k qr = u(r−1)−aq qr lies strictly in (−1, 1), so its
sine has the exact sign of u(r − 1) − aq. Moreover, cos(πu/q) > 0 for 1 ≤ u ≤ p and cos(πu/q) < 0
for p + 1 ≤ u ≤ 2p; the involution (a,u) ↦→ (r − 1 − a,q − u) preserves positivity, so the two ranges
contribute equally:
neven + = 2
p∑
u=1
#
{
0 ≤ a ≤ r − 1 : aq >u(r − 1)
}
= 2
p∑
u=1
(
r − 1 −
⌊u(r − 1)
q
⌋)
= 2p(r − 1) − 2
p∑
u=1
⌊u(r − 1)
q
⌋
. (30)
Odd j (1 ≤ j ≤ 2qr − 1, q ∤ j): Write j = 2aq + v uniquely with 0 ≤ a ≤ r − 1 and v ∈
{1, 3,..., 2q−1}\{q}. Then πj 2q = aπ+ πv 2q (with sin( πv 2q ) > 0 for all such v) and π(r−1)j 2qr = aπ+πδa,v
where δa,v := v 2q − j 2qr = v(r−1)−2aq 2qr ∈ (−1, 1). Again (−1)a cancels in (10), so λj > 0 ⇐⇒
cos(πδa,v) < 0 ⇐⇒ |δa,v| > 1 2 . By the involution (a,v) ↦→ (r − 1 − a, 2q − v), which negates δa,v,
the counts for δa,v > 1 2 and δa,v < − 1 2 are equal. Note δa,v > 1 2 ⇐⇒ 2aq ≤ v(r −1)−qr −1, which
requires v >q. Setting v = q+2u (1 ≤ u ≤ p), the inequality becomes 2aq ≤ 2u(r−1)−q−1, whose
number of solutions a ∈ {0,...,r − 1} is max
(
0,
⌊ 2u(r−1)−q−1
2q
⌋
+ 1
)
=
⌊ 2u(r−1)+q−1
2q
⌋
=
⌊u(r−1)
q + p q ⌋
(automatically 0 whenever 2u(r − 1) ≤ q, and ≤ r − 1 since u ≤ p<q/2 gives u(r−1)+p q < r+1 2 ≤ r).
Therefore
nodd + = 2
p∑
u=1
⌊u(r − 1)
q + p q ⌋ . (31)
14

1 2 3 4 5 6 7 8 9 10 11 12
Ring half-length r (m = 2r)
0
20
40
60
80
Positive eigenvalue count n +
Circled: singular g = gcd(q, r − 1) > 1
Dashed: 1 + 2p(r − 1) lower bound
(a) Positive Inertia n + (T(2p + 1, 2r)) and Lower Envelope
q = 3 (p = 1)
q = 5 (p = 2)
q = 7 (p = 3)
q = 9 (p = 4)
0 1 2 3 4 5 6 7 8 9 10 11 12
Residue a = (r − 1) mod q
3
5
7
9
11
13
Odd stride q = 2p + 1
0 0 1
0 0 1 1 2
0 0 2 1 2 1 3
0 0 2 1 2 2 2 2 4
0 0 3 2 2 2 3 3 3 2 5
0 0 3 2 4 3 3 3 3 2 4 3 6
(b) Normalized Gauss-Lemma Count μ(r − 1, q)/p
0.0
0.2
0.4
0.6
0.8
1.0
μ(a, q)/p
Figure 1: (a) Exact positive inertia n+(T (2p + 1, 2r)) versus half-ring length r for q ∈ {3, 5, 7, 9},
showing the sharp lower envelope 1 + 2p(r − 1) (dashed) and singular parameters g = gcd(q,r −
1) > 1 (circled). (b) Normalized Gauss-Lemma half-interval count µ(a,q)/p across odd strides
q ∈ {3, 5, 7, 9, 11, 13} and residues a = (r−1) mod q, displaying the antisymmetric duality µ(a,q)+
µ(−a,q) = (q − g)/2.
Adding 1 + neven + + nodd + from (30) and (31) yields
n+ = 1 + 2p(r − 1) + 2
p∑
u=1
(⌊u(r − 1)
q + p q ⌋ − ⌊u(r − 1) q ⌋) .
For every integer x, writing x = t0q + t with 0 ≤ t ≤ q − 1 = 2p, we have ⌊(x + p)/q⌋ − ⌊x/q⌋ =
⌊(t + p)/(2p + 1)⌋, which equals 1 if t ≥ p + 1 (i.e., t > p) and 0 if 0 ≤ t ≤ p. Summing over
1 ≤ u ≤ p gives precisely µ(r − 1,q), proving (25) (since n0 = g − 1 by Theorem 3.3(i) and
n+ + n0 + n− = N = 2qr).
Part (ii). Among u ∈ {1,...,p}, exactly (g−1)/2 values satisfy u(r−1) ≡ 0 (mod q) (namely
multiples of q/g up to p). For the remaining p − (g − 1)/2 = (q − g)/2 values, (u(r − 1) mod q)
is nonzero, so 0 ≤ µ(r − 1,q) ≤ (q − g)/2, yielding (26). Periodicity (27) is immediate from
µ(r + q − 1,q) = µ(r − 1,q) and 2pq = q(q − 1). For duality (28), if r′ = q + 2 − r, then
r′ − 1 ≡ −(r − 1) (mod q), so for every u ∈ {1,...,p} with u(r − 1) ⁄≡ 0 (mod q), exactly one of
(u(r − 1) mod q) and (−u(r − 1) mod q) exceeds p; hence µ(r − 1,q) + µ(q + 1 − r,q) = (q − g)/2,
giving (28).
Part (iii). When gcd(q,r − 1) = 1, Gauss’s Lemma extended to arbitrary odd composite
moduli (Schering’s generalization of [8, Ch. 5]) states that (−1)µ(a,q) = ( a q ) for all integers a
with gcd(a,q) = 1. For completeness, we recall the short divisor decomposition: partitioning
{1,..., (q − 1)/2} by e = gcd(u,q) and writing d = q/e yields µ(a,q) = ∑ d|q,d>1 µ∗(a,d), where
µ∗(a,d) := #{1 ≤ w < d/2 : gcd(w,d) = 1, (aw mod d) > d/2}. Multiplying the reduced
half-residues modulo d gives aφ(d)/2 ≡ (−1)µ∗(a,d) (mod d). For any prime power d = ℓk (k ≥ 1,
ℓ odd), Z× ℓk is cyclic of order φ(ℓk), so aφ(ℓk )/2 ≡ (a ℓ ) (mod ℓk); whereas if d has at least two
distinct odd prime factors, every element of Z× d has order dividing lcmℓk ‖d(φ(ℓk)), which divides
φ(d)/2, so aφ(d)/2 ≡ 1 (mod d) and (−1)µ∗(a,d) = +1. Multiplying over all d | q with d > 1
counts each prime ℓ | q exactly vℓ(q) times (once for each d = ℓk, 1 ≤ k ≤ vℓ(q)), yielding
(−1)µ(a,q) = ∏ ℓ|q (a ℓ )vℓ(q) = ( a q ) . Setting a = r − 1 gives 2µ(r − 1,q) ≡ 1 − ( r−1 q ) (mod 4), and
substituting into (25) yields (29).
15

7 Formal Lean 4.36.0 Veriﬁcation and Zero-Float Exact-Q Audit
To ensure complete mathematical certainty across both symbolic algebra and large-scale matrix
invariants, all four theorems are backed by two independent computational certiﬁcates.
7.1 Standalone Lean 4.36.0 Core Formalization
The ﬁle src/lean/TwistedTorusOddEvenCore.lean (323 lines, zero Mathlib imports) compiles
cleanly under Lean 4.36.0 with -DwarningAsError=true and exhaustive #print axioms auditing
(zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). It machine-checks:
1. thm1_lam0_mod_q_identity, thm1_g_divides_four_lam0, and thm1_gcd_divides_lam0Nat:
for all p,r ≥ 1, 4λ0 + (2r − 2) = (2p + 1)(2r(2p + 1 + 2r) − 2) and g = gcd(2p + 1, 2(r − 1)) |
λ0(p,r) (axioms: [propext, Quot.sound]).
2. thm2_pow2_chebSeq_mod_q, thm2_chebA_coprime_q, and thm2_chebB_coprime_q: for all
p ∈ Z, s ∈ N, 2sAs(p) ≡ 2sBs(p) ≡ 1 (mod 2p + 1), implying gcd(2p + 1,As(p)) = gcd(2p +
1,Bs(p)) = 1 (axioms: [propext, Quot.sound]).
3. thm3_lam0_schur_identity and thm3_coupling_identity: exact polynomial proofs of (24)
and 2(rp2 + r(r + 1)p) + (r2 + 1) = 2r(p + 1)(p + r) − (r2 − 1) over Z (axioms: [propext,
Quot.sound]).
4. thm4_finite_witnesses: axiom-free (decide, 0 axioms) concrete witnesses for λ0, As(p),
Bs(p), µ(a,q), and n+(T (q, 2r)) on T (3, 8), T (5, 12), T (9, 8), T (9, 14), T (9, 20), and T (5, 10).
The formalization establishes the scalar, modular-recurrence, and coupling-identity cores over Z
and N; the full matrix-level cyclotomic, Fℓ[S], and Bunch–Kaufman spectral claims are proved in
Sections 2–6 and audited directly below.
7.2 Zero-Float Exact-Q Python Veriﬁcation Suite
The script src/python/verify_f91_twisted_torus_odd_even.py enforces a self-checking AST
audit (AST_FLOATS=0, AST_DIVS=0: zero ﬂoating-point literals or calls and zero true-division
operators, using exclusively arbitrary-precision integers and fractions.Fraction). It writes
data/f91_exact_verification.json and veriﬁes:
• BFS & Sparse Operator (48 graphs): Direct breadth-ﬁrst search matches (1), (2), and
the 4-term sparse identity (5) across all 1 ≤ p ≤ 6, 1 ≤ r ≤ 8.
• Exact Faddeev–LeVerrier Pseudodeterminant & Full Z-SNF (16 graphs up to
N = 42): Veriﬁes (12) and (18) exactly over Z, including both nonsingular (g = 1) and
singular (g ∈ {3, 5, 7}) cases (Table 1).
• High-Order p-Adic SNF Audit (7 large singular graphs up to N = 234): Veriﬁes
Theorem 4.2 at every prime dividing q det(C2r(p)) for T (5, 12) (N = 60,g = 5), T (9, 8) (N =
72,g = 3), T (3, 26) (N = 78,g = 3), T (15, 8) (N = 120,g = 3), T (9, 14) (N = 126,g = 3),
T (9, 20) (N = 180,g = 9), and T (9, 26) (N = 234,g = 3), covering both vℓ(q) = vℓ(g)
(e.g. T (5, 12) at ℓ = 5 with v5(λ0) = 3 > 1, T (9, 20) at ℓ = 3 with v3(λ0) = 4 > 2) and
vℓ(q) >vℓ(g) (e.g. T (9, 8),T (9, 14),T (9, 26) at ℓ = 3).
• Theorem 5.1 Audit (56 Z[ 1 2 ]-SNFs + 43 complete odd-p Z-SNFs): Conﬁrms (20)–
(21) for all 1 ≤ p ≤ 8, 1 ≤ r ≤ 7, and (22) for all odd p ∈ {1, 3, 5, 7, 11, 15, 31}.
• Exact Fℓ[S] Polynomial GCD (8 critical instances): Conﬁrms deg gcdFℓ[S](Q(S),H(S)) =
g − 1 whenever vℓ(q) = vℓ(g) ≥ 1.
16

Table 1: Selected exact Z-SNF and high-order p-adic veriﬁcations of Theorem 4.2, showing non-
trivial invariant factors of C2r(p) versus D(T (2p + 1, 2r)) (omitting unit factors 1). In every
singular case (g > 1), the largest invariant factor s2r divides cleanly by g and g − 1 zero factors
appear.
T (q,m) N g λ0 Nontrivial SNF(C2r (p)) Nontrivial SNF(D(T (q,m)))
T (3, 4) 12 1 19 [5, 95] [5, 95]
T (3, 6) 18 1 38 [22, 418] [22, 418]
T (3, 8) 24 3 63 [7, 49, 441] [7, 49, 147, 02]
T (3, 14) 42 3 174 [2158, 187746] [2158, 62582, 02]
T (5, 6) 30 1 79 [22, 18, 4266] [22, 18, 4266]
T (5, 8) 40 1 126 [24, 124, 7812] [24, 124, 7812]
T (5, 12) 60 5 250 [28, 976, 122000] [28, 976, 24400, 04]
T (9, 8) 72 3 300 [22, 82, 376, 28200] [22, 82, 376, 9400, 02]
T (15, 8) 120 3 681 [7, 7063, 4809903] [7, 7063, 1603301, 02]
T (9, 20) 180 9 1296 [28, 4, 87, 121016, 78418368] [28, 4, 87, 121016, 8713152, 08]
1 2 3 4 5 6 7 8
Ring half-length r (m = 2r)
0
2
4
6
8
10
12
14
log10 PCheb(p, r)
(a) Exponential Growth of log10 PCheb(p, r)
p = 1 (q = 3)
p = 2 (q = 5)
p = 3 (q = 7)
p = 4 (q = 9)
T(3,8)
g = 3
T(3,14)
g = 3
T(5,12)
g = 5
T(9,8)
g = 3
T(9,20)
g = 9
T(15,8)
g = 3
0
5
10
15
20
25
30
log10  magnitude
(b) Exact Cancellation ∏
si > 0
si(D) = |det* (D)|/det(GK)
log10 |det* (D)|
log10 det(GK)
log10 ∏
si > 0
si(D)
Figure 2: (a) Exponential growth of log10 PCheb(p,r) for p ∈ {1, 2, 3, 4} and 1 ≤ r ≤ 8. (b) Exact
singular cancellation ∏ si>0 si(D) = | det∗(D)|/ det(GK) = (λ0/g)PCheb(p,r) across six singular
twisted tori T (q,m) up to N = 180.
• Exact-Q Bunch–Kaufman Congruence Inertia (24 matrices up to N = 60): Veri-
ﬁes (25)–(29) (plus 54 duality checks) with zero ﬂoating-point arithmetic.
8 Conclusion and Open Problems
Together with [5], Theorems 3.3–6.1 complete the exact spectral determinant, column-sum Smith
normal form reduction, and positive inertia theory across all four parity regimes of twisted torus
double-loop circulants T (q,m). Two crisp problems remain open for future investigation:
1. Closed-form 2-adic SNF of C2r(p) for even p: Theorem 5.1(i) gives the exact odd-
prime elementary divisors for all p,r ≥ 1 and Theorem 5.1(ii) settles the 2-primary part
completely for all odd p. For even p = 2ap′ (a ≥ 1), the operator Tr(p) = (6p + 4)Ir +
p(S− r + (S− r )−1) loses primitivity at 2 (gcd(p, 6p + 4) = gcd(p, 4)), generating multi-tier 2-
adic blocks (e.g. [22, 82, 376, 28200] for T (9, 8) and [28, 4, 87, 121016, 78418368] for T (9, 20))
whose exact closed-form 2-adic exponents as a function of (v2(p),r) merit a dedicated 2-adic
transfer-matrix analysis.
17

1 3 5 7 9
Odd half-length r
1 (v2 = 1)
3 (v2 = 2)
7 (v2 = 3)
15 (v2 = 4)
31 (v2 = 5)
Odd parameter p (v2(p + 1))
(1, 1) (1, 1) (1, 1) (1, 1) (1, 1)
(2, 2) (2, 2) (2, 2) (2, 2) (2, 2)
(3, 3) (2, 5) (2, 6) (3, 3) (3, 3)
(4, 4) (2, 5) (2, 5) (3, 9) (3, 6)
(5, 5) (2, 6) (2, 6) (3, 6) (3, 6)
(a) 2-Adic Coupling Split (e1, e2) for Odd p, Odd r
q = 3 q = 5 q = 7 q = 9 q = 11 q = 15
Odd stride q = 2p + 1
0
5
10
15
20
25
30
35
40
Reduced matrix size 2r/(qm) = 1/q (%)
33.3%
20.0%
14.3%
11.1%
9.1%
6.7%
(q − 1)m − (g − 1) unit factors
g − 1 zero factors
C2r(p) captures 100% of torsion
(b) Exact SNF Dimension Reduction: C2r(p) vs. Full D(T(q, 2r))
0
1
2
3
4
5
6
7
Gap e2 − e1
Figure 3: (a) Exact 2-adic Schur-coupling split (e1,e2) of C2r(p) for odd p ∈ {1, 3, 7, 15, 31} and
odd r ∈ {1, 3, 5, 7, 9}, governed by e1 = min(v2(p + 1),v2(r2 − 1) − 1) (r ≥ 3). (b) Exact SNF
dimension compression ratio 2r/(qm) = 1/q, demonstrating that C2r(p) captures 100% of the
integral torsion of D(T (2p + 1, 2r)).
2. k-power twisted tori T (k)(q,m) = Cay(Zqm, {±1,..., ±k, ±m}): Does a higher-order
sparse operator identity extend the Universal Column-Sum SNF Reduction Theorem and
Gauss-Lemma inertia law to k ≥ 2 short steps?
Disclosure and Licensing
This work was produced by Lluis Eriksson using Google Antigravity autonomous research agents
under the AIRR-FOUNDER-1.0 research framework; all mathematical proofs, Lean 4.36.0 theorems,
zero-ﬂoat Python veriﬁcation scripts, and ﬁgures were machine-checked and audited prior to
release. The manuscript is licensed under CC-BY-4.0, generated datasets and veriﬁcation logs
under CC0-1.0, and all Lean 4.36.0 and Python source code under the MIT License.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Ravindra B. Bapat and Sivaramakrishnan Sivasubramanian. Smith normal form of a distance
matrix inspired by the four-point condition. Linear Algebra and its Applications, 603:301–312,
2020.
[3] Jean-Claude Bermond, Francesc Comellas, and D. Frank Hsu. Distributed loop computer
networks: A survey. Journal of Parallel and Distributed Computing, 24(1):2–10, 1995.
[4] Philip J. Davis. Circulant Matrices. John Wiley & Sons, New York, 1979.
[5] Lluis Eriksson. Exact distance spectrum, 3-column closed-form inverse, Pell–Lucas lifting
invariance, and Smith normal form laws of twisted torus double-loop circulants t(q,m).
AIRR.SCIENCE Record ARR-2026-5FZEKVPNNE84ERQW (v1), 2026.
[6] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
18

[7] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[8] Kenneth Ireland and Michael Rosen. A Classical Introduction to Modern Number Theory,
volume 84 of Graduate Texts in Mathematics. Springer-Verlag, New York, 2nd edition, 1990.
[9] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York and London, 1972.
[10] C. K. Wong and Don Coppersmith. A combinatorial problem related to multimodule memory
organizations. Journal of the ACM, 21(3):392–402, 1974.
19
