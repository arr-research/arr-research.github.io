# Unconditional Stoimenow Log-Concavity and Sharp Hirasawa-Murasugi Plateau Bounds for Two-Block Alternating Closed 3-Braids, with Twist-Concentrated Reductions

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-5ZPFJFNXYV9PVBDN v1 [Mathematics] 29 Nov 2026
Unconditional Stoimenow Log-Concavity and Sharp
Hirasawa–Murasugi Plateau Bounds for Two-Block
Alternating Closed 3-Braids, with Twist-Concentrated
Reductions
Lluis Eriksson∗
November 29, 2026
Abstract
We settle Stoimenow’s log-concavity conjecture (2005)—and hence Fox’s trapezoidal
conjecture (1962)—together with the sharp Hirasawa–Murasugi signature plateau inequal-
ity for the complete four-parameter family of two-block alternating closed 3-braids ˆβ
with β = σp1 1 σ−q1 2 σp2 1 σ−q2 2 (p1,q1,p2,q2 ≥ 1), and establish a general Cayley–Hamilton
twist-concentration criterion extending log-concavity to arbitrary block length m ≥ 2.
Because every alternating closed 3-braid of block length m ≥ 2 satisfies |σ( ˆβ)| =
|P − Q| < P + Q − 2 = deg ~∆ ˆβ , these links lie topologically outside the special al-
ternating class recently resolved via Lorentzian polynomials by Hafner, Mészáros, and
Vidinas (2024), and our results strengthen the unimodality theorems of Alrefai–Chbili (2021)
and Azarpendar–Juhász–Kálmán (2024) from trapezoidality to full log-concavity without
internal zeros. Working in the q-integer Burau basis, we prove the exact division-free
identities ~∆ ˆβ (x) = [p1 + p2]x[q1 + q2]x + x[p1]x[q1]x[p2]x[q2]x for m = 2 and an explicit
four-term positive middle layer R1(x) for m = 3, along with the universal recurrence
~∆β(p1 )(x) = [p1]xG(x) + xp1 ~∆β(0)(x) (deg G ≤ P ′ + Q − 2) for every m ≥ 2. For m = 2,
we decompose the four-factor perturbation B(x) = x[p1]x[q1]x[p2]x[q2]x into centered trape-
zoids, prove concavity on the central plateau of A(x) = [P ]x[Q]x in two lines, and prove
ramp-and-corner synchronization 2AkBk ≥ Ak−1Bk+1 + Ak+1Bk−1 via Pick’s theorem
on an inscribed lattice triangle T ′ ⊂ Rk, establishing strict log-concavity at every in-
dex outside the central plateau. We further derive the exact closed-form plateau length
Lplat(p1,q1,p2,q2) ≤ |P − Q| = |σ( ˆβ)| (giving a three-line Schur-complement proof of
|σ( ˆβ)| = |P − Q| with zero nullity for arbitrary m ≥ 1) and characterize every case of equality.
Finally, we prove a universal partial-sum log-concavity lemma certifying all 3,125 infinite
twist-concentrated families for m = 3 with base exponents in [1, 5]5 (p1 ≥ P ′ + Q − 1). All
algebraic, synchronization, plateau-concavity, Burau ring, Pick-bound, Hirasawa–Murasugi,
and partial-sum cores are formally verified in a compact standalone Mathlib-free Lean 4.36.0
kernel (29 declarations, 359 lines, 0 sorry, 0 custom axioms), accompanied by a zero-float
integer verifier (11,932 distinct alternating 3-braids checked with 0 failures).
1 Introduction
Let L be an alternating knot or link with Alexander polynomial ∆L(t) ∈ Z[t,t−1], normalized
so that ~∆L(x) := ±xc∆L(−x) = ∑D k=0 ckxk ∈ Z≥0[x] has nonnegative integer coeﬀicients and
c0 = cD > 0. By Murasugi’s classical theorem, the coeﬀicients of ∆L(t) alternate in sign, so
ck = |[tk]∆L(t)| records their exact magnitudes. Two foundational structural conjectures govern
the coeﬀicient sequence (c0,...,cD):
∗AIRR.SCIENCE Autonomous Research Laboratory (editor@airr.science). License: CC-BY-4.0
(manuscript) and MIT (companion Lean 4.36.0 and Python verification code). Research and verification executed
with Google Antigravity assistance under AIRR-FOUNDER-1.0 integrity standards.
1
```

---

## Page 2

```text
1. Fox’s Trapezoidal Conjecture (1962) [6]: The palindromic sequence (c0,...,cD) is
trapezoidal, meaning c0 < c1 < · · · < cr = cr+1 = · · · = cD−r > · · · > cD for some
0 ≤ r ≤ ⌊D/2⌋. Hirasawa and Murasugi [9] sharpened this by conjecturing that the stable
plateau length Lplat(L) := (D − 2r) is bounded above by the signature magnitude |σ(L)|.
2. Stoimenow’s Log-Concavity Conjecture (2005) [11]: The sequence (c0,...,cD) is
log-concave with no internal zeros, i.e., ck > 0 for all 0 ≤ k ≤ D and
c2 k ≥ ck−1ck+1 (1 ≤ k ≤ D − 1), (1)
which implies unimodality (and, when strict outside the central plateau, full trapezoidality).
Despite six decades of effort, both conjectures remain open for general alternating links. Land-
mark breakthroughs have resolved several major classes: Hartley [8] proved Fox’s conjecture for
all two-bridge knots, and Banfield [4] strengthened this to Stoimenow’s log-concavity conjecture
for all two-bridge knots via Christoffel words. Recently, Hafner, Mészáros, and Vidinas [7] proved
that a multivariate generalization of the Alexander polynomial of any special alternating link is
denormalized Lorentzian, settling Stoimenow’s conjecture for all special alternating links.
By contrast, alternating closed 3-braids of mixed-sign normal form [10] (excluding split clo-
sures, stabilized 2-braid closures with m = 1 and min(p1,q1) = 1, and positive/negative composite
closures σp 1 σq 2 which are special alternating) are precisely the closures ˆβ of braids
β = σp1 1 σ−q1 2 σp2 1 σ−q2 2 · · · σpm 1 σ−qm 2 ∈ B3 (m ≥ 1, pi,qi ≥ 1). (2)
Whenever m ≥ 2 (or m = 1 with p1,q1 ≥ 2), Proposition 4.1 and Theorem 2.1(a) yield the
diagram-independent topological obstruction |σ( ˆβ)| = |P − Q| < P + Q − 2 = deg ~∆ ˆβ (whereas
every non-split special alternating link satisfies |σ(L)| = deg ~∆L), placing all such links strictly
outside the special alternating class of [7]. For this canonical benchmark family, Alrefai and
Chbili [1] established Fox’s trapezoidal conjecture for two-block and restricted three-block families
(unimodality only), AlSukaiti and Chbili [2] studied weaving 3-braids W (3,m) via Lucas lattices,
and Azarpendar, Juhász, and Kálmán [3] proved Fox’s conjecture and the Hirasawa–Murasugi
inequality for twist-concentrated alternating links together with weaker consecutive-coeﬀicient
inequalities for general alternating 3-braids. Stoimenow’s stronger log-concavity conjecture (1)
remained open even for the general two-block family m = 2.
1.1 Main Contributions
This paper develops a self-contained algebraic and lattice-geometric framework for alternating
closed 3-braids with four main results:
1. Exact q-integer Burau identities and universal Cayley–Hamilton recurrence
(Theorem 2.1). Writing [n]x := 1 + x + · · · + xn−1 and P = ∑ pi,Q = ∑ qi, we eliminate
the cyclotomic denominator 1 − x + x2 algebraically in the reduced Burau representation
to obtain monicity (deg ~∆ ˆβ = P + Q − 2, c0 = cP +Q−2 = 1), the exact division-free two-
block identity ~∆ = [p1 + p2]x[q1 + q2]x + x[p1]x[q1]x[p2]x[q2]x, an explicit four-term positive
middle layer R1(x) for m = 3, and the universal Cayley–Hamilton twist decomposition
~∆β(p1)(x) = [p1]xG(x) + xp1 ~∆β(0)(x) (deg G ≤ P ′ + Q − 2) for every m ≥ 2 (also recovering
the classical Lucas determinant law |∆W (3,m)(−1)| = L2m − 2 [2]).
2. Unconditional log-concavity for all two-block alternating closed 3-braids (Theo-
rem 3.4). For every p1,q1,p2,q2 ≥ 1, we prove that ~∆ ˆβ (x) is log-concave with no internal
zeros—and strictly log-concave at every index outside the central plateau—via centered
trapezoid decomposition, a two-line plateau concavity proof (Lemma 3.2), and Pick’s theo-
rem on an inscribed lattice triangle T ′ ⊂ Rk (Lemma 3.3).
2
```

---

## Page 3

```text
3. Exact plateau length and sharp Hirasawa–Murasugi signature bound (Theo-
rem 4.2). We give a three-line Schur-complement proof of the Murasugi–Erle signature
identity |σ( ˆβ)| = |P − Q| (with zero nullity) for all m ≥ 1, derive the exact closed-form
plateau length Lplat(p1,q1,p2,q2) for m = 2, prove Lplat ≤ |σ( ˆβ)| unconditionally, and
characterize every equality case.
4. Twist-concentrated log-concavity for arbitrary m ≥ 2 (Theorem 5.2). We prove
a universal partial-sum log-concavity lemma (Lemma 5.1) showing that whenever the fi-
nite Cayley–Hamilton kernel G(x) (of degree at most P ′ + Q − 2) has log-concave partial
sums (in particular whenever G is nonnegative, unimodal, and rising-prefix log-concave),
~∆β(p1)(x) satisfies Stoimenow’s log-concavity conjecture for all p1 ≥ P ′ + Q − 1, with exact
plateau length |P − Q| − 2(P ′ − 1) ≤ |σ( ˆβ)| whenever GP ′+Q−2 > 0. Exact zero-float certi-
fication verifies all 3,125 infinite twist-concentrated m = 3 families with base exponents in
[1, 5]5 alongside 11,932 distinct alternating 3-braids (m ∈ {2, 3, 4, 5, 6} and weaving braids
W (3, 1..25)) with zero failures.
2 Exact q-Integer Burau Decomposition and Cayley–Hamilton
Recurrence
For the 3-strand braid group B3 = ⟨σ1,σ2 | σ1σ2σ1 = σ2σ1σ2⟩, the reduced Burau representation
ψt : B3 → GL2(Z[t,t−1]) is generated by
ψt(σ1) =
(−t 1
0 1
)
, ψt(σ−1 2 ) =
(1 0
1 −t−1
)
.
Substituting t = −x and rescaling σ−1 2 by x yields the two nonnegative polynomial matrices
A(x) := ψ−x(σ1) =
(x 1
0 1
)
, B(x) := xψ−x(σ−1 2 ) =
(x 0
x 1
)
, (3)
with exact powers A(x)p =
(xp [p]x
0 1
)
and B(x)q =
( xq 0
x[q]x 1
)
, where [n]x := ∑n−1 j=0 xj . For
any alternating 3-braid β of the form (2) with P := ∑m i=1 pi and Q := ∑m i=1 qi, define the block
transfer matrix
Tp,q(x) := A(x)pB(x)q =
(xp+q + x[p]x[q]x [p]x
x[q]x 1
)
(4)
and the product Mβ (x) := xQψ−x(β) = ∏m i=1 Tpi,qi (x), which satisfies det Mβ (x) = xP +Q. By
Birman’s reduced Burau determinant formula,
~∆ ˆβ (x) = −xQ det(I2 − ψ−x(β)) 1 − x + x2 = tr Mβ (x) − xP − xQ 1 − x + x2 . (5)
Theorem 2.1 (Exact q-Integer Decomposition, Degree Law, and Cayley–Hamilton Recurrence).
Let β = σp1 1 σ−q1 2 · · · σpm 1 σ−qm 2 with m ≥ 1 and pi,qi ≥ 1, and set P = ∑m i=1 pi, Q = ∑m i=1 qi.
(a) Exact degree, monicity, and palindromicity: Setting d := 1 − x and C := 1 − x + x2 =
d2 + x, the (1, 1)-entry of Tp,q(x) obeys xp+q + x[p]x[q]x = 1 − d([p]x + [q]x) + C[p]x[q]x.
The quotient ~∆ ˆβ (x) ∈ Z[x] is palindromic and monic of exact degree D = P + Q − 2, with
c0 = cD = 1.
(b) Exact division-free positive identities (m = 1, 2, 3):
m = 1 : ~∆ ˆβ (x) = [p1]x[q1]x, (6)
m = 2 : ~∆ ˆβ (x) = [p1 + p2]x[q1 + q2]x + x [p1]x[q1]x[p2]x[q2]x, (7)
m = 3 : ~∆ ˆβ (x) = [P ]x[Q]x + R1(x) + x2 [p1]x[q1]x[p2]x[q2]x[p3]x[q3]x, (8)
3
```

---

## Page 4

```text
where the middle layer R1(x) admits the strictly positive four-term expansion
R1(x) = x
(
xp3 [p1]x[p2]x[q1]x[q2 + q3]x + [p2]x[p3]x[q1]x[q2]x
+ xp1+q1 [p2]x[p3]x[q2]x[q3]x + [p3]x[p1]x[q3]x[q1 + q2]x
)
. (9)
(c) Universal Cayley–Hamilton twist decomposition (arbitrary m ≥ 2): Holding
(q1,p2,q2,...,pm,qm) fixed and varying p1 ≥ 1, let β(0) := σp2 1 σ−q2 2 · · · σpm 1 σ−(qm+q1) 2 be
the (m − 1)-block braid obtained by deleting σp1 1 . Then for every p1 ≥ 1,
~∆β(p1)(x) = [p1]x ~∆β(1)(x) − x[p1 − 1]x ~∆β(0)(x) = [p1]xG(x) + xp1 ~∆β(0)(x), (10)
where [0]x := 0 and G(x) := ~∆β(1)(x) − x ~∆β(0)(x) satisfies GD1 = 1 − 1 = 0 identically
(hence deg G ≤ D1 − 1 = P ′ + Q − 2, where P ′ := P − p1 and D1 := P ′ + Q − 1).
(d) Weaving Lucas determinant law (cf. [2]): For the weaving 3-braid W (3,m) =
(σ1σ−1 2 )m, |∆W (3,m)(−1)| = ~∆W (3,m)(1) = L2m − 2, where Ln is the n-th Lucas number
(L0 = 2,L1 = 1,Ln+2 = Ln+1 + Ln).
Proof. For (a), substituting xa = 1−d[a]x gives xp+q +x[p]x[q]x = (1−d[p]x)(1−d[q]x)+x[p]x[q]x =
1−d([p]x+[q]x)+(d2+x)[p]x[q]x, and d2+x = 1−x+x2 = C. For the column vector v := (1, 1−x)T ,
direct multiplication gives A(x)v = v identically and B(x)v = (x, 1)T = xv + (0, 1 − x + x2)T ≡ xv
(mod 1 − x + x2), whence Mβ (x)v ≡ xQv (mod 1 − x + x2). Because det Mβ (x) = xP +Q, the
Cayley–Hamilton trace satisfies tr Mβ (x) ≡ xP + xQ (mod 1 − x + x2), establishing algebraically
that 1 − x + x2 divides tr Mβ (x) − xP − xQ in Z[x]. By induction on m, the (1, 1)-entry of Mβ (x)
is monic of degree P + Q (its leading term coming uniquely from the product of the (1, 1)-leading
terms xpi+qi , since off-diagonal products have degree at most P +Q−1), while the (2, 2)-entry has
degree at most P +Q−2. At x = 0, since pi,qi ≥ 1, each block matrix evaluates to the idempotent
Tpi,qi (0) =
(0 1
0 1
)
, so Mβ (0) =
(0 1
0 1
)
has trace 1, whereas xP + xQ vanishes at x = 0. Thus
tr Mβ (x)−xP −xQ has constant term 1 and leading term xP +Q (since P,Q<P +Q). Dividing by
the monic palindromic quadratic 1 − x + x2 yields a monic polynomial of exact degree P + Q − 2
with constant term c0 = 1; palindromicity (cD−k = ck) follows from the classical symmetry
∆L(t−1) = ±t−D∆L(t) of link Alexander polynomials (since D = P + Q − 2 is the exact span and
c0 = cD = 1).
For (b), (6) and (7) are unconditional polynomial ring identities in Z[x,P1,Q1,P2,Q2] (using
[p1 +p2]x = [p1]x +[p2]x −d[p1]x[p2]x), both formally verified in Lean 4.36.0 as burau_m1_identity
and burau_m2_identity. For m = 3, dividing tr(T1T2T3) − xP − xQ by C yields [P ]x[Q]x +
x2P1Q1P2Q2P3Q3 + xS1, where S1 = ∑ cyc P1Q1P2[q2 + q3]x − dP1P2P3(Q1[q2 + q3]x + xq1 Q2Q3);
combining (1 − dP3)P1P2Q1[q2 + q3]x = xp3 P1P2Q1[q2 + q3]x and expanding P2Q2P3[q3 + q1]x =
P2P3Q1Q2 + xq1 P2P3Q2Q3 to combine with −dP1xq1 P2P3Q2Q3 = (xp1 − 1)xq1 P2P3Q2Q3 pro-
duces (9).
For (c), the 2×2 matrix A(x) satisfies its Cayley–Hamilton equation A(x)2−(1+x)A(x)+xI2 =
0 (cayley_hamilton_A_11/12/22), so by induction A(x)p1 = [p1]xA(x) − x[p1 − 1]xI2 for all
p1 ≥ 1. Setting N (x) := B(x)q1 ∏m i=2 Tpi,qi (x), we obtain tr(A(x)p1 N (x)) = [p1]x tr(A(x)N (x)) −
x[p1 − 1]x tr(N (x)). Meanwhile, the scalar identity xp1+P ′ = [p1]xx1+P ′ − x[p1 − 1]xxP ′ and
xQ = ([p1]x − x[p1 − 1]x)xQ hold identically (since [p1]x − x[p1 − 1]x = 1). Subtracting xp1+P ′ + xQ,
dividing by 1 − x + x2, and noting that tr(N (x)) = tr(Mβ(0)(x)) by cyclicity of trace yields the
first equality in (10); substituting ~∆β(1)(x) = G(x) + x ~∆β(0)(x) and [p1]x − [p1 − 1]x = xp1−1
gives the second. By (a), both ~∆β(1)(x) and x ~∆β(0)(x) are monic of degree D1 = P ′ + Q − 1, so
GD1 = 1 − 1 = 0 identically and deg G ≤ D1 − 1.
4
```

---

## Page 5

```text
For (d), at x = 1, T1,1(1) =
(2 1
1 1
)
has trace 3 and determinant 1, with eigenvalues ϕ2
and ϕ−2 (ϕ = (1 + √ 5)/2). Hence tr(T1,1(1)m) = ϕ2m + ϕ−2m = L2m, and (5) at x = 1 gives
~∆W (3,m)(1) = (L2m − 1 − 1)/1 = L2m − 2.
3 Unconditional Log-Concavity for All Two-Block Alternating
3-Braids
We now prove Stoimenow’s log-concavity conjecture—and strictly stronger log-concavity off
the central plateau—for every two-block alternating closed 3-braid β = σp1 1 σ−q1 2 σp2 1 σ−q2 2
(p1,q1,p2,q2 ≥ 1). By reflection (σ1 ↔ σ−1 2 , swapping (p1,p2) ↔ (q1,q2)) and the direct algebraic
symmetry of (7) under swapping p1 ↔ p2 or q1 ↔ q2 independently, we assume without loss of
generality that
1 ≤ p1 ≤ p2, 1 ≤ q1 ≤ q2, P := p1 + p2 ≤ Q := q1 + q2. (11)
Set µP := p1 ≤ ⌊P/2⌋, µQ := q1 ≤ ⌊Q/2⌋, D := P + Q − 2, and write (7) as ~∆ ˆβ (x) = A(x) + B(x),
where
A(x) := [P ]x[Q]x =
D∑
k=0
Akxk, B(x) := x [p1]x[p2]x[q1]x[q2]x =
D∑
k=0
Bkxk
(with B0 = BD = 0). Both A(x) and B(x) are palindromic around the same center D/2, have
positive coeﬀicients on [0,D] and [1,D −1] respectively, and are log-concave (each being a product
of the log-concave q-integers [n]x). By the elementary decomposition (lc_sum_decomp)
(Ak + Bk)2 − (Ak−1 + Bk−1)(Ak+1 + Bk+1) = (A2 k − Ak−1Ak+1) + (B2 k − Bk−1Bk+1) + Σk, (12)
where Σk := 2AkBk − Ak−1Bk+1 − Ak+1Bk−1, log-concavity of A + B follows immediately once we
prove synchronization Σk ≥ 0 for every 1 ≤ k ≤ ⌊D/2⌋ (the right half following by palindromicity).
Lemma 3.1 (Centered Trapezoid Decomposition and Lattice-Point Formula). Under (11), B(x)
admits the exact centered-trapezoid decomposition
B(x) =
µP −1∑
s=0
µQ−1∑
t=0
x1+s+t[P − 1 − 2s]x[Q − 1 − 2t]x. (13)
Consequently, for every 1 ≤ k ≤ ⌊D/2⌋, the first difference ∆Bk := Bk − Bk−1 equals the exact
lattice-point count |Rk|, where
Rk :=
{
(s,t) ∈ Z2 : 0 ≤ s<µP , 0 ≤ t<µQ, s+t ≤ k−1, s−t ≤ P −1−k, t−s ≤ Q−1−k } . (14)
Proof. For any 1 ≤ a ≤ b, direct coeﬀicient comparison yields [a]x[b]x = ∑a−1 s=0 xs[a + b − 1 − 2s]x
(each coeﬀicient min(j + 1,a,a + b − 1 − j) counts how many intervals [s,a + b − 2 − s] with
0 ≤ s ≤ a − 1 contain j). Multiplying the expansions of [p1]x[p2]x and [q1]x[q2]x and shifting by
x gives (13).
Each summand Ts,t(x) := x1+s+t[P − 1 − 2s]x[Q − 1 − 2t]x is a symmetric trapezoid centered
at D/2 supported on [1 + s + t, D − 1 − s − t] whose rising ramp has slope +1 on the exact range
1 + s + t ≤ k ≤ (1 + s + t) + min(P − 1 − 2s, Q − 1 − 2t) − 1 = min(P − 1 − s + t, Q − 1 + s − t),
and slope 0 on its central plateau (up to ⌊D/2⌋). Thus ∆Ts,t(k) = 1 if and only if (s,t) ∈ Rk,
and 0 otherwise; summing over (s,t) proves ∆Bk = |Rk|.
5
```

---

## Page 6

```text
Lemma 3.2 (Plateau Concavity). Under (11), suppose P ≤ Q − 2. Then for every index k
in the strict plateau interior P ≤ k ≤ ⌊D/2⌋, we have 2Bk − Bk−1 − Bk+1 ≥ 0, and hence
Σk = P (2Bk − Bk−1 − Bk+1) ≥ 0.
Proof. Write B(x) = u(x)v(x) where u(x) := x[p1]x[p2]x (nonnegative, supported on 1 ≤ i ≤
P − 1) and v(x) := [q1]x[q2]x (supported on 0 ≤ j ≤ Q − 2). Because vj = min(j + 1,µQ,Q − 1 − j)
is piecewise linear with non-increasing slopes +1, 0, −1 on [0,Q − 2], it is concave on the interior:
2vj − vj−1 − vj+1 ≥ 0 for all 1 ≤ j ≤ Q − 3. For any P ≤ k ≤ ⌊(P + Q − 2)/2⌋ ≤ Q − 2 and any
1 ≤ i ≤ P − 1, the shifted index j = k − i satisfies 1 = P − (P − 1) ≤ j ≤ (Q − 2) − 1 = Q − 3.
Therefore
2Bk − Bk−1 − Bk+1 =
P −1∑
i=1
ui
(
2vk−i − vk−1−i − vk+1−i
)
≥ 0,
formalized in Lean as plateau_concavity_of_conv. On this range Ak−1 = Ak = Ak+1 = P , so
Σk = P (2Bk − Bk−1 − Bk+1) ≥ 0.
Lemma 3.3 (Pick’s-Theorem Lattice-Triangle Inequality for Ramp and Corner). Under (11),
for every 1 ≤ k ≤ P − 1, we have (k + 2)|Rk| ≥ k|Rk+1|, and consequently Σk ≥ 0.
Proof. Partition Rk and Rk+1 by diagonals s + t = r: let br := |{(s,t) ∈ Rk : s + t = r}|
(0 ≤ r ≤ k − 1) and ar := |{(s,t) ∈ Rk+1 : s + t = r}| (0 ≤ r ≤ k). Since increasing k to k + 1
tightens the inequalities s−t ≤ P −1−k and t−s ≤ Q−1−k, we have ar ≤ br for all 0 ≤ r ≤ k−1,
so ∑k−1 r=0 ar ≤ ∑k−1 r=0 br = |Rk|. By diff_bound_of_pick, (k+2)|Rk| ≥ k|Rk+1| = k(∑k−1 r=0 ar +ak)
follows immediately from the single inequality
2|Rk| ≥ kak. (15)
If ak = 0, (15) is trivial. Assume ak ≥ 1, and let {(s,k − s) : L ≤ s ≤ R} (0 ≤ L ≤ R ≤ k,
ak = R − L + 1) be the contiguous lattice segment Rk+1 ∩ {s + t = k}. Observe that:
• Because k ≤ P − 1 ≤ Q − 1, the origin (0, 0) belongs to Rk (all inequalities in (14) hold at
(0, 0)).
• For every (s,k − s) ∈ Rk+1: if s ≥ 1, then (s − 1,k − s) has sum k − 1, s′ − t′ = (s − t) − 1 ≤
P − 3 − k < P − 1 − k, and t′ − s′ = (t − s) + 1 ≤ Q − 1 − k, so (s − 1,k − s) ∈ Rk;
symmetrically, if s ≤ k − 1, then (s,k − 1 − s) ∈ Rk.
Since Rk is the set of integer lattice points in a convex polygon, the convex hull T ′ of (0, 0) and
any two points of Rk on the line s + t = k − 1 satisfies T ′ ∩ Z2 ⊂ Rk (Figure 1(a)). We apply
Pick’s theorem (|T ′ ∩ Z2| = Area(T ′) + 1 2 B(T ′) + 1) across the four boundary regimes of (L,R)
(each algebraic inequality checked in Lean as pick_case_*):
1. L ≥ 1 and R ≤ k − 1: Both (L − 1,k − L) and (R,k − 1 − R) lie in Rk on s + t = k − 1 at
horizontal separation R − (L − 1) = ak. The triangle T ′ = conv{(0, 0), (L − 1,k − L), (R,k −
1−R)} has area 1 2 (k−1)ak and boundary lattice count B(T ′) = ak +g1 +g2 (with g1,g2 ≥ 1),
giving 2|Rk| ≥ (k − 1)ak + ak + g1 + g2 + 2 = kak + g1 + g2 + 2 >kak.
2. L = 0 and R ≤ k − 1: Both (0,k − 1) and (R,k − 1 − R) lie in Rk at separation R = ak − 1,
and the vertical leg (0, 0)(0,k − 1) contributes g1 = k − 1 boundary segments (g2 ≥ 1).
Pick’s theorem gives 2|Rk| ≥ (k − 1)(ak − 1) + (ak − 1) + (k − 1) + g2 + 2 = kak + g2 + 1 >kak
(when ak = 1, i.e. R = 0, T ′ degenerates to the vertical segment (0, 0)(0,k − 1) containing
k lattice points, giving 2|Rk| ≥ 2k>k · 1 directly).
3. L ≥ 1 and R = k: Symmetric to Case 2 using (L − 1,k − L) and (k − 1, 0) (when ak = 1,
L = k, the horizontal segment (0, 0)(k − 1, 0) has k points, giving 2|Rk| ≥ 2k>k).
6
```

---

## Page 7

```text
Figure 1: (a) Lattice-point region Rk (|Rk| = 16) and inscribed Pick triangle T ′ ⊂ Rk for
(p1,p2,q1,q2) = (4, 5, 5, 6) at k = 6, certifying 2|Rk| = 32 ≥ kak = 12. (b) Exact unsigned
Alexander coeﬀicient decomposition ~∆ ˆβ (x) = A(x) + B(x) for σ3 1 σ−2 2 σ4 1 σ−6 2 , illustrating how
ramp synchronization and plateau concavity force strict log-concavity off the central plateau.
4. L = 0 and R = k (ak = k + 1): Both (0,k − 1) and (k − 1, 0) lie in Rk, so the entire triangle
{(s,t) ∈ Z2 ≥0 : s + t ≤ k − 1} lies in Rk, yielding 2|Rk| ≥ 2 · k(k+1) 2 = kak.
Thus (15) holds in all cases, proving (k + 2)|Rk| ≥ k|Rk+1| for all 1 ≤ k ≤ P − 1. Whenever
k +1 ≤ ⌊D/2⌋, Lemma 3.1 yields ∆Bk = |Rk| and ∆Bk+1 = |Rk+1|, giving (k +2)∆Bk ≥ k∆Bk+1.
In the remaining boundary case k = P − 1 with P ∈ {Q − 1,Q} (so k + 1 = P > ⌊D/2⌋),
palindromicity of B implies ∆BP = BP − BP −1 ≤ 0 = |RP | while ∆BP −1 = |RP −1| ≥ 0, so
(k + 2)∆Bk ≥ 0 ≥ k∆Bk+1 holds trivially. On the strict ramp 1 ≤ k ≤ P − 2, Ak−1 = k,Ak =
k + 1,Ak+1 = k + 2, so Σk = (k + 2)∆Bk − k∆Bk+1 ≥ 0 (ramp_sync_of_diff_bound). At the
corner k = P − 1, AP −2 = P − 1, AP −1 = P , and AP ≤ P < P + 1 (with AP = P if P < Q
and AP = P − 1 if P = Q), so ΣP −1 = (P + 1)∆BP −1 − (P − 1)∆BP + (P + 1 − AP )BP −2 ≥ 0
(corner_sync_of_diff_bound).
Theorem 3.4 (Unconditional Stoimenow Log-Concavity for All Two-Block Alternating 3-Braids).
For every p1,q1,p2,q2 ≥ 1, the unsigned Alexander polynomial ~∆ ˆβ (x) = ∑D k=0 ckxk of β =
σp1 1 σ−q1 2 σp2 1 σ−q2 2 is log-concave with no internal zeros (and hence trapezoidal). Moreover, c2 k >
ck−1ck+1 holds strictly at every index 1 ≤ k ≤ D − 1 not lying in the strict interior of the central
plateau (i.e., whenever (ck−1,ck,ck+1) is not constant).
Proof. Under (11), Lemmas 3.2 and 3.3 establish Σk ≥ 0 for every 1 ≤ k ≤ ⌊D/2⌋, and hence for
all 1 ≤ k ≤ D − 1 by palindromicity. Since A and B are log-concave with no internal zeros, (12)
(lc_of_sync) yields c2 k ≥ ck−1ck+1 everywhere.
For strict log-concavity off the plateau interior: on 1 ≤ k ≤ P − 1, A2 k > Ak−1Ak+1 strictly
(ramp_strict_lc, corner_strict_lc), so strict_lc_of_sync gives c2 k > ck−1ck+1. On the
plateau P ≤ k ≤ ⌊D/2⌋, Ak−1 = Ak = Ak+1 = P and 2Bk ≥ Bk−1 + Bk+1; by AM–GM,
B2 k ≥ Bk−1Bk+1 with equality if and only if Bk−1 = Bk = Bk+1 (since Bj > 0 on [1,D − 1]).
Because B is positive and log-concave, no non-maximal constant triple can occur (if Bk−1 =
Bk = Bk+1 and Bk+2 > Bk+1, then B2 k+1 < BkBk+2, contradiction; similarly on the left), so
Bk−1 = Bk = Bk+1 holds if and only if ck−1 = ck = ck+1 = maxj cj . Hence c2 k >ck−1ck+1 strictly
at every non-constant triple.
7
```

---

## Page 8

```text
4 Exact Plateau Length and Sharp Hirasawa–Murasugi Signa-
ture Bound
We first record an elementary three-line Schur-complement proof of the Murasugi–Erle signature
formula [10, 5] for all alternating closed 3-braids of arbitrary block length m ≥ 1.
Proposition 4.1 (Schur-Complement Signature and Zero Nullity for Arbitrary m ≥ 1). For
every alternating closed 3-braid β = σp1 1 σ−q1 2 · · · σpm 1 σ−qm 2 (m ≥ 1, pi,qi ≥ 1), the canonical
Seifert surface Sβ (three Seifert disks joined by P positive σ1-bands and Q negative σ−1 2 -bands)
has symmetrized Seifert form V + V T of inertia (P − 1, Q − 1, 0). Consequently, its signature
and nullity satisfy
|σ( ˆβ)| = |P − Q|, null( ˆβ) = 0.
Proof. In the canonical basis of H1(Sβ ; Z) ∼= ZP +Q−2 formed by the P − 1 consecutive loops
between adjacent σ1-bands (strands 1, 2) and the Q − 1 consecutive loops between adjacent σ−1 2 -
bands (strands 2, 3), the symmetrized Seifert matrix has block form
V + V T =
(M+ C
CT −M−
)
,
where M+ = tridiag(−1, 2, −1) of size (P − 1) × (P − 1) and M− = tridiag(−1, 2, −1) of size
(Q − 1) × (Q − 1) are the positive-definite type-A Cartan matrices (M+ ≻ 0, M− ≻ 0). In the
m = 1 boundary cases where P = 1 or Q = 1, the corresponding diagonal block has size 0 × 0
and V + V T is already definite (positive definite of size P − 1 or negative definite of size Q − 1, or
empty if P = Q = 1), yielding inertia (P − 1,Q − 1, 0) directly. Whenever P,Q ≥ 2, congruent
block elimination (Schur complement) gives
V + V T ∼=
(M+ 0
0 −(M− + CT M −1 + C)
)
.
Because M− ≻ 0 and CT M −1 + C ⪰ 0, the lower-right block −(M− + CT M −1 + C) is strictly negative
definite for any coupling matrix C. By Sylvester’s law of inertia, V +V T has exactly P −1 positive
eigenvalues, Q−1 negative eigenvalues, and nullity 0, giving |σ( ˆβ)| = |(P −1)−(Q−1)| = |P −Q|
(under the opposite Murasugi–Trotter sign convention in which the positive trefoil has signature
−2, V + V T carries an overall minus sign, interchanging the inertia pair (P − 1,Q − 1) while
leaving |σ( ˆβ)| = |P − Q| and null( ˆβ) = 0 invariant).
Theorem 4.2 (Exact Plateau Length and Sharp Hirasawa–Murasugi Inequality for m = 2). For
every two-block alternating closed 3-braid β = σp1 1 σ−q1 2 σp2 1 σ−q2 2 (p1,q1,p2,q2 ≥ 1), set P = p1 + p2,
Q = q1 + q2, and M := max(p1,q1,p2,q2). Then the stable plateau length Lplat( ˆβ) := #{k : ck =
maxj cj } − 1 is given in exact closed form by
Lplat(p1,q1,p2,q2) =
{
2M + 2 − (P + Q) if P + Q ≤ 2M + 2,
(P + Q) mod 2 if P + Q> 2M + 2. (16)
In particular, the Hirasawa–Murasugi inequality
Lplat( ˆβ) ≤ |P − Q| = |σ( ˆβ)| (17)
holds unconditionally for all p1,q1,p2,q2 ≥ 1, with equality Lplat = |σ( ˆβ)| if and only if P = Q,
|P − Q| = 1, or the unique maximal twist lies in the larger-sum pair and its partner in that pair
equals 1 (i.e., Q>P and min(q1,q2) = 1, or P >Q and min(p1,p2) = 1).
8
```

---

## Page 9

```text
Figure 2: (a) Exact plateau length Lplat versus signature magnitude |σ( ˆβ)| = |P − Q| for fixed
p1 = 2,p2 = 3 and q1 ∈ {1, 2, 3, 4}, demonstrating the sharp Hirasawa–Murasugi ceiling Lplat ≤ |σ|
and the exact equality ridge at q1 = 1. (b) Minimum log-concavity ratio mink c2 k/(ck−1ck+1) for
weaving 3-braids W (3,m) (2 ≤ m ≤ 20), remaining strictly above unity.
Proof. Because A(x) = [P ]x[Q]x and B(x) = x[p1]x[q1]x[p2]x[q2]x are symmetric unimodal poly-
nomials sharing the same center D/2 = (P + Q − 2)/2, the maximal plateau of A + B is the
intersection of the maximal plateaus of A and B, so Lplat(A + B) = min(Lplat(A),Lplat(B)). The
trapezoid A = [P ]x[Q]x has plateau length |P − Q|. For B, write S := P + Q − M for the sum
of the remaining three parameters, so B(x) = x[M ]x · W (x) where W (x) is the product of the
remaining three q-integers, a symmetric unimodal polynomial supported on [0,S − 3] (spanning
S − 2 consecutive indices). Convolving W with the M -element boxcar [M ]x produces a constant
plateau of value W (1) over the indices where the window of length M covers the entire sup-
port [0,S − 3]: this occurs if and only if M ≥ S − 2 (equivalently P + Q ≤ 2M + 2), yielding
M − (S − 2) + 1 maximal coeﬀicients and plateau length M − S + 2 = 2M + 2 − (P + Q). If
instead M < S − 2, write the remaining three parameters as 1 ≤ a ≤ b ≤ c ≤ M . Because
W = [c]x · ([a]x[b]x) is the convolution of the symmetric log-concave trapezoid [a]x[b]x with [c]x,
W is symmetric, log-concave, and satisfies Lplat(W ) ≤ c − 1 ≤ M − 1: indeed, if c ≥ a + b − 1 then
Lplat(W ) = c−(a+b−1) ≤ c−1, whereas if c<a +b−1 then necessarily a ≥ 2 (hence c ≥ 2) and
c ≥ b>b−a = Lplat([a]x[b]x), so moving the length-c window off center strictly decreases the sum
and leaves Lplat(W ) = (a + b + c − 3) mod 2 ≤ 1 ≤ c − 1. Shifting the centered length-M window
on W by one step therefore drops an entry Wout and adds an entry Win at distance M >Lplat(W )
across the center, so Wout >Win strictly; hence the maximum is attained uniquely at the center
if D is even and at the two central indices if D is odd, giving Lplat(B) = (P + Q) mod 2.
Finally, in both cases Lplat(B) ≤ |P − Q| holds unconditionally (m2_plateau_le_sig): when
P +Q ≤ 2M +2, assuming WLOG M = q2 ≤ Q−1, we have 2M +2−(P +Q) = (Q−P )−2(q1−1) ≤
Q − P = |P − Q| with equality if and only if q1 = 1 (m2_plateau_eq_when_partner_one); when
P + Q > 2M + 2, (P + Q) mod 2 = |P − Q| mod 2 ≤ |P − Q| with equality if and only if
|P − Q| ∈ {0, 1}. Hence min(|P − Q|,Lplat(B)) = Lplat(B) gives (16) and (17).
5 Twist-Concentrated Log-Concavity for Arbitrary Block Length
m ≥ 2
While Theorem 3.4 resolves m = 2 unconditionally, Theorem 2.1(c) provides a sharp bridge to
arbitrary block length m ≥ 2 whenever one twist block p1 dominates the remaining blocks.
9
```

---

## Page 10

```text
Lemma 5.1 (Universal Partial-Sum Log-Concavity). Let (g0,g1,...,gL) be a nonnegative se-
quence with g0 > 0 that is unimodal with peak r ∈ {0,...,L} (i.e., g0 ≤ · · · ≤ gr ≥ gr+1 ≥
· · · ≥ gL) and log-concave on its rising prefix (g2 k ≥ gk−1gk+1 for all 1 ≤ k ≤ r − 1). Then
the partial-sum sequence Sk := ∑k j=0 gj (0 ≤ k ≤ L), extended by Sk := SL for all k > L, is
log-concave everywhere: S2 k ≥ Sk−1Sk+1 for every k ≥ 1.
Proof. For k ≥ r, we have 0 ≤ gk+1 ≤ gk (setting gj = 0 for j > L), so Sk = Sk−1 + gk
and Sk+1 = Sk−1 + gk + gk+1 satisfy Sk−1Sk+1 ≤ S2 k directly (partial_sum_lc_right). For
1 ≤ k ≤ r − 1, log-concavity on [0,r] implies gk+1gj ≤ gkgj+1 for every 0 ≤ j <k (by telescoping
products gkgj+1/(gk+1gj ) = ∏k i=j+1 g2 i /(gi−1gi+1) ≥ 1 when gi > 0). Summing over 0 ≤ j < k
and adding gkg0 ≥ 0 gives gk+1Sk−1 ≤ gkSk, whence S2 k − Sk−1Sk+1 = gkSk − gk+1Sk−1 ≥ 0
(partial_sum_lc_left).
Theorem 5.2 (Sharp Twist-Concentrated Log-Concavity for Arbitrary m ≥ 2). Fix any m ≥ 2
and any base twist exponents (q1,p2,q2,...,pm,qm) ∈ Z2m−1 ≥1 , with P ′ := ∑m i=2 pi, Q := ∑m i=1 qi,
and D1 := P ′ + Q − 1. Let G(x) = ~∆β(1)(x) − x ~∆β(0)(x) = ∑D1−1 j=0 Gj xj be the Cayley–Hamilton
kernel from (10) (recall GD1 = 0 identically), and let Sk := ∑k j=0 Gj (0 ≤ k ≤ D1 − 1) be its
partial sums.
(a) For every p1 ≥ D1 = P ′ + Q − 1, the coeﬀicients ck of ~∆β(p1)(x) satisfy ck = Sk for all
0 ≤ k ≤ D1 − 1, ck = SD1−1 on the central plateau D1 − 1 ≤ k ≤ p1, and ck = SP +Q−2−k
on the right tail.
(b) Consequently, if (S0,S1,...,SD1−1,SD1−1) is log-concave with no internal zeros (which by
Lemma 5.1 holds automatically whenever G is nonnegative, unimodal, and rising-prefix log-
concave), then ~∆β(p1)(x) satisfies Stoimenow’s log-concavity conjecture for all p1 ≥ P ′+Q−1,
with exact plateau length p1 − (D1 − 1) = p1 − (P ′ + Q) + 2 = |P − Q| − 2(P ′ − 1) ≤ |σ( ˆβ)|
whenever GD1−1 > 0 (achieving equality Lplat = |σ( ˆβ)| if and only if P ′ = 1, i.e., m =
2,p2 = 1).
(c) Certified infinite three-block families: Exhaustive exact integer verification confirms
that G ≥ 0, GD1 = 0, GD1−1 > 0, and the log-concavity criterion of (b) hold with 0
failures across all 55 = 3,125 base 5-tuples (q1,p2,q2,p3,q3) ∈ [1, 5]5, thereby certifying
Stoimenow’s log-concavity conjecture unconditionally for all 3,125 infinite families of three-
block alternating closed 3-braids (p1 ≥ P ′ + Q − 1).
Proof. By Theorem 2.1(c), ~∆β(p1)(x) = [p1]xG(x) + xp1 ~∆β(0)(x) with deg G ≤ D1 − 1 and G0 =
( ~∆β(1))0 = 1. Since xp1 ~∆β(0)(x) is supported on [p1, p1 + D1 − 1] with leading and trailing
coeﬀicient 1, for any p1 ≥ D1:
• On 0 ≤ k ≤ p1 −1, xp1 ~∆β(0)(x) contributes 0, while [xk][p1]xG(x) = ∑min(k,D1−1) j=0 Gj , giving
ck = Sk for 0 ≤ k ≤ D1 − 1 and ck = SD1−1 for D1 − 1 ≤ k ≤ p1 − 1.
• At k = p1, [xp1 ][p1]xG(x) = ∑D1−1 j=1 Gj = SD1−1−G0 = SD1−1−1, while [xp1 ](xp1 ~∆β(0)(x)) =
1, so cp1 = (SD1−1 − 1) + 1 = SD1−1 as well!
Because D = p1 + D1 − 1 satisfies p1 = D − (D1 − 1) ≥ ⌊D/2⌋, this determines the entire left half
and central plateau [D1 − 1,p1] of the palindromic polynomial ~∆β(p1)(x), proving (a). Part (b)
follows immediately by palindromicity (noting that GD1−1 > 0 implies SD1−2 < SD1−1, so the
constant plateau is precisely [D1 − 1,p1] of length p1 − (D1 − 1) = |P − Q| − 2(P ′ − 1)). Part (c)
is certified directly by verify_3braid_logconcave.py (Section 6).
10
```

---

## Page 11

```text
Figure 3: (a) Exact emergence of the twist-concentrated three-block Alexander polynomial
~∆β(12)(x) (p = (12, 2, 3), q = (2, 1, 2), p1 = 12 ≥ P ′ + Q − 1 = 9, exact plateau [8, 12] of
length 4 = |P − Q| − 2(P ′ − 1)) from the partial sums Sk of the finite Cayley–Hamilton ker-
nel G(x) (bars). (b) Exact three-layer positive decomposition ~∆ = R0 + R1 + R2 for m = 3
(p = (2, 2, 3), q = (3, 1, 2)) on a logarithmic scale.
Remark 5.3 (Universal r-Factor Bound and Open Three-Block Structure). In our computa-
tional audit of m = 3, the four-term positive layer R1(x) in (9) empirically satisfies log-concavity,
pairwise synchronization with R0 and R2, and LC(R1)k + Σk(R0,R2) ≥ 0 across all tested triples;
moreover, while Lemma 5.1’s suﬀicient rising-prefix log-concavity hypothesis on G already cov-
ers almost all base tuples (failing on only a handful of asymmetric m = 3 tuples), the direct
partial-sum log-concavity criterion of Theorem 5.2(b) succeeds on all 3,125 base tuples in [1, 5]5.
Our Lean 4.36.0 core also formalizes the algebraic inductive step (rfactor_induction_step)
underlying the universal r-factor ratio bound (j + 1)w(r) j+1 ≤ (j + r)w(r) j for w(r) = [a1]x · · · [ar]x.
Extending the Pick-triangle synchronization proof of Theorem 3.4 unconditionally to all m ≥ 3
alternating closed 3-braids remains an inviting open problem.
6 Formal Lean 4.36.0 Verification and Zero-Float Certification
We accompany this manuscript with two self-contained, zero-dependency verification artifacts:
1. Compact Standalone Lean 4.36.0 Core (src/lean/BraidLogConcavityCore.lean).
Compiles cleanly via lake build under warningAsError = true in 3.5 s with 29
declarations (26 public theorems and 3 definitions), 359 lines, 16,776 bytes
(SHA-256 e9f00b16a06c90a706de1ca918948d937bb0fbd4e4945de8d50a8aa856714db1), 0 sorry, 0
grind, and strictly constructive Lean axioms (propext and Quot.sound only; not even
Classical.choice, verified via #print axioms). Table 1 aligns each formal theorem with
the manuscript.
2. Zero-Float Exact Integer Verifier (src/python/verify_3braid_logconcave.py).
Uses exclusively exact Python int arithmetic throughout its mathematical core (lazy
matplotlib import for figure rendering only), completing in under 4 s with zero failures
and writing all outputs to data/verification_summary.json:
• Exhaustive m = 2 audit (1 ≤ p1 ≤ p2 ≤ 12, 1 ≤ q1 ≤ q2 ≤ 12): 6,084 distinct
quadruples and 139,932 interior indices verified against the lattice identity ∆Bk = |Rk|,
Pick bound 2|Rk| ≥ kak, plateau concavity, synchronization, strict log-concavity off
the plateau, exact plateau formula (16), and exact equality characterization (1,222
11
```

---

## Page 12

```text
Table 1: Alignment between main theorems and standalone Mathlib-free Lean 4.36.0 declarations
in BraidLogConcavityCore.lean (lake build, warningAsError = true, exit 0).
Paper Result Lean 4.36.0 Theorem(s) Certified Core Property
Theorem 2.1(b) burau_m1_identity, burau_m2_identity Unconditional m = 1, 2 Burau ring identities over Z
Theorem 2.1(c) cayley_hamilton_A_11/12/22 Exact Cayley–Hamilton relation A2 − (1 + x)A + xI = 0
Lemma 3.2 plateau_concavity_of_conv Convolution concavity on central plateau [P, ⌊D/2⌋]
Lemma 3.3 ramp/corner_sync_of_diff_bound, diff_bound_of_pick, pick_case_* Ramp/corner reduction and all 4 Pick algebraic bounds
Theorem 3.4 lc_sum_decomp, lc_of_sync, strict_lc_of_sync, ramp/corner_strict_lc Log-concavity and strict log-concavity off plateau
Theorem 4.2 m2_plateau_le_sig, m2_plateau_eq_when_partner_one Sharp Hirasawa–Murasugi bound Lplat ≤ |P − Q| & ridge
Lemma 5.1 partial_sum_lc_left, partial_sum_lc_right Universal partial-sum log-concavity (rising & falling)
Section 5 rfactor_induction_step Universal r-factor ratio bound (j + 1)wj+1 ≤ (j + r)wj
equality cases, 0 failures), with direct Burau matrix cross-check on the p2,q2 ≤ 6
sub-grid (441 quadruples, complementing Lean’s unconditional burau_m2_identity).
• Exhaustive m = 3 audit ([1, 5]6 mod cyclic shift + all [1, 5]5 base tuples): 5,225 distinct
cyclic 6-tuples verified for exact 4-term positive R1, Stoimenow log-concavity, and
Lplat ≤ |P − Q|, plus all 55 = 3,125 base 5-tuples in [1, 5]5 certified for GD1 = 0,
GD1−1 > 0, exact plateau length p1 − (P ′ + Q) + 2, and infinite twist-concentrated
log-concavity via Theorem 5.2(b) (0 failures).
• Weaving and higher-m audit: All weaving 3-braids W (3,m) (1 ≤ m ≤ 25, verifying
|∆| = L2m −2, log-concavity, and Lplat = 0) plus 600 higher-block braids (m ∈ {4, 5, 6},
verifying Cayley–Hamilton (10), Stoimenow log-concavity, Lplat ≤ |P − Q|, and large-
p1 tail log-concavity; 0 failures). Accounting for the two shared weaving braids W (3, 2)
and W (3, 3), this comprises 11,932 distinct alternating closed 3-braids.
Scope of formalization. The Lean 4.36.0 core formally verifies all algebraic synchronization,
strict ramp/corner log-concavity, ramp/corner difference reductions, Pick algebraic case bounds,
convolution plateau concavity, unconditional m = 1, 2 Burau polynomial ring identities, Cayley–
Hamilton matrix identities, exact Hirasawa–Murasugi plateau inequality and equality ridge, uni-
versal partial-sum log-concavity (both rising and falling sides), and the algebraic inductive step
of the universal r-factor ratio bound listed in Table 1. Geometric and topological steps (Birman’s
reduced Burau determinant identity, Pick’s lattice-point theorem for convex lattice triangles, the
m = 3 four-term expansion (9), and Sylvester’s inertia law in Proposition 4.1) are proved in self-
contained prose and independently cross-checked by the zero-float integer verifier across 11,932
distinct alternating 3-braids.
References
[1] Marwa E. Alrefai and Nafaa Chbili. On Fox’s trapezoidal conjecture for closed 3-braids.
International Journal of Mathematics, 32(1):2150002, 2021.
[2] M. E. AlSukaiti and Nafaa Chbili. Alexander and Jones polynomials of weaving 3-braid links
and Whitney rank polynomials of Lucas lattice. arXiv preprint arXiv:2303.11398, 2023.
Available at https://arxiv.org/abs/2303.11398.
[3] Soheil Azarpendar, András Juhász, and Tamás Kálmán. On Fox’s trapezoidal conjec-
ture. arXiv preprint arXiv:2406.08662, 2024. Available at https://arxiv.org/abs/2406.
08662.
[4] Ian M. Banfield. Christoffel words and the strong Fox conjecture for two-bridge knots. arXiv
preprint arXiv:2212.04561, 2022. Available at https://arxiv.org/abs/2212.04561.
[5] Dieter Erle. Calculation of the signature of a 3-braid link. Kobe Journal of Mathematics,
16(2):161–175, 1999.
12
```

---

## Page 13

```text
[6] Ralph H. Fox. Some problems in knot theory. In M. K. Fort, Jr., editor, Topology of
3-Manifolds and Related Topics, pages 168–176. Prentice-Hall, Englewood Cliffs, NJ, 1962.
[7] Elena S. Hafner, Karola Mészáros, and Alexander Vidinas. Log-concavity of the Alexander
polynomial. International Mathematics Research Notices, 2024(13):10273–10284, 2024.
[8] Richard I. Hartley. On two-bridged knot polynomials. Journal of the Australian Mathematical
Society, Series A, 28(2):241–249, 1979.
[9] Mikami Hirasawa and Kunio Murasugi. Various stabilities of the Alexander polynomials of
knots and links. arXiv preprint arXiv:1307.1578, 2013. Available at https://arxiv.org/
abs/1307.1578.
[10] Kunio Murasugi. On closed 3-braids. Memoirs of the American Mathematical Society, 151:1–
114, 1974.
[11] Alexander Stoimenow. Newton-like polynomials of links. L’Enseignement Mathématique,
51(3–4):211–230, 2005.
13
```
