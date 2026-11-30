# Iterated Buzano Numerical-Radius Hierarchies, Adjugate-Weyl Fredholm and Carleman Determinant Perturbation, and DAG-Truncated Schur Resolvent-Semigroup Geometry

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical Source of Truth:** `paper.pdf` (11 pages)

**Verification Repository:** https://github.com/lluiseriksson/functional-operator-fredholm-geometry (`v1.0.0`)

---

Iterated Buzano Numerical-Radius Hierarchies,
Adjugate–Weyl Fredholm and Carleman Determinant
Perturbation, and DAG-Truncated Schur
Resolvent–Semigroup Geometry
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
November 29, 2026
Abstract
We establish four self-contained, non-asymptotic theorems in non-normal Hilbert-space op-
erator geometry, trace-ideal determinant perturbation, and finite-dimensional Schur dynamics,
each achieving a provable strict improvement over its canonical literature baseline. First, com-
bining two short Hilbert-space norm lemmas (∥A2∥≤1
2∥A∗A + AA∗∥and ∥A∗A + AA∗∥≤
∥A∥2 + ∥A∗A2A∗∥1/2) with Buzano’s inequality, we construct an interleaved m-step recur-
sive numerical-radius hierarchy { eBm(A), Bm(A)}m≥1 on B(H) satisfying w(A) ≤eBm(A) ≤
Bm(A) ≤eBm−1(A) ≤· · · ≤B1(A) ≤min(K03(A), K05(A)) ≤∥A∥, universally dominating both
Kittaneh (2003) and Kittaneh (2005) and cutting the ceiling on Jordan blocks J3, J4 from 1
to
√
3/2 ≈0.8660. Second, via Jacobi’s adjugate formula and Courant–Fischer singular-value
bounds along a linear homotopy, we prove a finite-rank (n ≥2) Weyl–AM-GM bound and its
dimension-free S1(H) limit | det(I + A) −det(I + B)| ≤∥A −B∥1L(e∥A∥1, e∥B∥1), sharpening
Simon’s (2005, Theorem 3.4) ceiling for all A ̸= B by at least e1+min(∥A∥1,∥B∥1) ≥e and also
eliminating the additive +1 exponent slack in Bornemann’s (2010) bound. Third, using the exact
pointwise identity |(1+z)e−z|2e−|z|2 = |1+z|2e1−|1+z|2 ≤1 (attained precisely on |1+z| = 1) for
Carleman’s inequality and optimizing the Cauchy contour radius R∗(s) = (
√
s2 + 4−s)/2 along
the segment joining A, B ∈S2(H), we derive a closed-form Hilbert–Schmidt Lipschitz bound
for the Carleman–Fredholm determinant det2(I + A) that strictly improves Simon (2005, The-
orem 9.2(c)) for all A ̸= B and lowers its quadratic exponent along the diagonal ∥A∥2 = ∥B∥2
by a factor of four, yielding up to 3.98 × 104-fold tighter bounds at (∥A∥2, ∥B∥2) = (2.5, 2.0).
Fourth, indexing a Schur decomposition A = U(D + N)U∗by the longest directed path length
ℓ(N) ≤n −1 of the support DAG G(N) and operator norm ∥N∥2 ≤∥N∥F , we establish
exact finite-sum resolvent, defective eigenvalue, second-order Neumann remainder, and semi-
group bounds strictly dominating Henrici (1962) and (for t > 0) Van Loan (1977) whenever
ℓ(N) ≥1 and (ℓ(N) < n −1 or ∥N∥2 < ∥N∥F ), and prove via strict log-concavity of the trun-
cated exponential polynomial Pℓthat the DAG–Schur and Lumer–Phillips envelopes cross at
a unique positive time t∗> 0. Deterministic Python benchmarks verify all four theorems and
strict-dominance margins.
1
Introduction
Non-normal linear operators on a complex Hilbert space H govern transient amplification, pseu-
dospectral sensitivity, and regularized Fredholm determinants in mathematical physics and numer-
ical functional analysis [11, 10]. Four classical non-asymptotic tools anchor this literature: (i) Kit-
taneh’s numerical-radius bounds K03(A) := 1
2(∥A∥+∥A2∥1/2) [8] and K05(A) := (1
2∥A∗A+AA∗∥)1/2
[9], together with Abu-Omar and Kittaneh’s one-step Buzano refinement [1]; (ii) Simon’s trace-class
perturbation bound | det(I+A)−det(I+B)| ≤∥A−B∥1 exp(∥A∥1+∥B∥1+1) [10, Theorem 3.4]; (iii)
Simon’s Hilbert–Schmidt Carleman determinant perturbation bound | det2(I +A)−det2(I +B)| ≤
1


∥A−B∥2 exp(Γ(∥A∥2+∥B∥2+1)2) [10, Theorem 9.2(c)]; and (iv) Henrici’s departure-from-normality
resolvent bound [5] and Van Loan’s Frobenius–Schur matrix-exponential bound [12].
Each of these classical estimates leaves substantial, structurally avoidable slack: single-step
numerical-radius ceilings discard higher-power cancellation on nilpotent chains; Cauchy-integral
determinant proofs with fixed unit radius R = 1 introduce extraneous additive constants (even
sharper refinements such as Bornemann’s ∥A −B∥1e1+max(∥A∥1,∥B∥1) [3] retain an additive +1 in
the exponent, while Ipsen–Rehman [6] focus on finite-dimensional absolute determinant differences
rather than S1(H) Fredholm homotopies); and Frobenius Schur bounds ignore both operator-norm
compression ∥N∥2 ≤∥N∥F and sparsity of the strictly upper-triangular coupling graph.
The
purpose of this paper is to close these four gaps through short, completely self-contained operator-
theoretic proofs that explicitly dominate the classical baselines across their full domains.
Notation.
Throughout, H is a separable complex Hilbert space with inner product ⟨·, ·⟩, B(H)
is the algebra of bounded linear operators with operator norm ∥· ∥(denoted ∥· ∥op on Cn×n
in Section 3 and ∥· ∥2 in Section 5, where it is contrasted with the Frobenius norm ∥· ∥F ),
w(A) := sup∥x∥=1 |⟨Ax, x⟩| is the numerical radius, and r(A) is the spectral radius. For compact A,
σ1(A) ≥σ2(A) ≥· · · ≥0 denote its singular values, S1(H) is the trace class with ∥A∥1 = P
i σi(A),
and S2(H) is the Hilbert–Schmidt class with Hilbert–Schmidt norm ∥A∥2 = (P
i σi(A)2)1/2 (used
throughout Section 4). Verification code and deterministic benchmarks (seed 20261280, release
v1.0.0) are archived at:
https://github.com/lluiseriksson/functional-operator-fredholm-geometry.
2
Interleaved m-Step Iterated Buzano Hierarchy
We begin by proving two short, self-contained operator-norm lemmas on B(H): the first is the
B = A∗specialization of the Bhatia–Kittaneh arithmetic–geometric singular-value inequality [2];
the second specializes Kittaneh’s positive-sum norm inequality [7] to A∗A + AA∗.
Lemma 2.1 (Block-unitary square bound). For every A ∈B(H),
∥A2∥≤1
2 ∥A∗A + AA∗∥.
(1)
Proof. Define R : H →H ⊕H by Rx := (Ax, A∗x)T .
Then T := RR∗=

AA∗
A2
(A∗)2 A∗A

≥0
and R∗R = A∗A + AA∗≥0, so by the C∗-identity ∥T∥= ∥RR∗∥= ∥R∗R∥= ∥A∗A + AA∗∥.
With the self-adjoint unitary J :=

I
0
0 −I

, both T and JTJ satisfy 0 ≤T, JTJ ≤∥T∥I, whence
−∥T∥I ≤T −JTJ ≤∥T∥I. Because M := 1
2(T −JTJ) =

0
A2
(A∗)2
0

is self-adjoint, ∥M∥≤1
2∥T∥.
Evaluating M(0, v)T = (A2v, 0)T for unit v ∈H yields ∥A2∥≤∥M∥≤1
2∥A∗A + AA∗∥.
Lemma 2.2 (Positive-sum bound for A∗A + AA∗). For every A ∈B(H),
∥A∗A + AA∗∥≤∥A∥2 + ∥A∗A2A∗∥1/2 ≤∥A∥2 + ∥A∥∥A2∥1/2.
(2)
Proof. Let P := A∗A ≥0 and Q := AA∗≥0, so ∥P∥= ∥Q∥= ∥A∥2.
On H ⊕H, set
L :=

P 1/2 Q1/2
0
0

.
Then LL∗=

P+Q 0
0
0

, giving ∥P + Q∥= ∥LL∗∥= ∥L∗L∥, where L∗L =

P
P 1/2Q1/2
Q1/2P 1/2
Q

≥0. For any unit vector (x, y)T ∈H ⊕H (∥x∥2 + ∥y∥2 = 1),
*
L∗L
 
x
y
!
,
 
x
y
!+
≤∥P∥∥x∥2 + ∥Q∥∥y∥2 + 2∥Q1/2P 1/2∥∥x∥∥y∥≤∥A∥2 + ∥Q1/2P 1/2∥,
using 2∥x∥∥y∥≤∥x∥2 + ∥y∥2 = 1. Since P 1/2QP 1/2 is self-adjoint and the spectral radius satisfies
r(XY ) = r(Y X) for all X, Y ∈B(H), we obtain
∥Q1/2P 1/2∥2 = ∥P 1/2QP 1/2∥= r(P 1/2QP 1/2) = r(PQ) ≤∥PQ∥= ∥A∗A2A∗∥≤∥A∥2∥A2∥.
Taking square roots and taking the supremum over unit (x, y)T proves (2).
2


Define H0(A) := 1
4∥A∗A + AA∗∥, so K05(A) =
p
2H0(A). Set B0(A) := ∥A∥and eB0(A) :=
K05(A), and for every integer m ≥1 define recursively
Bm(A) :=
r
H0(A) + 1
2 Bm−1(A2),
eBm(A) :=
r
H0(A) + 1
2
eBm−1(A2).
(3)
Theorem 2.3 (Interleaved m-step iterated Buzano hierarchy). For every A ∈B(H) and every
integer m ≥1:
(a) Interleaved monotone contraction and universal dominance:
w(A) ≤eBm(A) ≤Bm(A) ≤eBm−1(A) ≤· · · ≤eB1(A) ≤B1(A)
≤min
 K03(A), K05(A)
 ≤∥A∥.
(4)
(b) Exactness and strict dominance on nilpotent Jordan blocks: Every inequality in (4)
is an equality whenever A is normal.
On the n × n nilpotent Jordan block Jn (w(Jn) =
cos(π/(n + 1))), B1(J2) = eB1(J2) = w(J2) = 1
2 <
1
√
2 = K05(J2), whereas for n ∈{3, 4},
K03(Jn) = K05(Jn) = B1(Jn) = 1 > eB1(Jn) =
s
1
2 +
√
2
4
≈0.9239
> B2(Jn) = eB2(Jn) =
√
3
2
≈0.8660.
(5)
Proof. We first recall Buzano’s inequality [4]: for any u, v, e ∈H with ∥e∥= 1, decompose u =
⟨u, e⟩e + u⊥and v = ⟨v, e⟩e + v⊥with u⊥, v⊥⊥e.
Set α := ⟨u, e⟩and β := ⟨e, v⟩.
Then
⟨u, v⟩= αβ + ⟨u⊥, v⊥⟩, so by the triangle inequality and Cauchy–Schwarz,
2|αβ| −|⟨u, v⟩| ≤|αβ −⟨u⊥, v⊥⟩| ≤|α||β| + ∥u⊥∥∥v⊥∥≤
q
|α|2 + ∥u⊥∥2
q
|β|2 + ∥v⊥∥2 = ∥u∥∥v∥,
giving |⟨u, e⟩⟨e, v⟩| ≤1
2(∥u∥∥v∥+ |⟨u, v⟩|). Taking u = Ax, v = A∗x, and e = x (∥x∥= 1) gives
|⟨Ax, x⟩|2 ≤1
2
 ∥Ax∥∥A∗x∥+ |⟨A2x, x⟩|
 ≤1
4⟨(A∗A + AA∗)x, x⟩+ 1
2|⟨A2x, x⟩| ≤H0(A) + 1
2w(A2),
recovering the one-step recursion w(A) ≤
q
H0(A) + 1
2w(A2) of [1].
To establish the base comparison at m = 1, Lemma 2.1 gives ∥A2∥≤2H0(A), so
B1(A)2 = H0(A) + 1
2∥A2∥≤2H0(A) = K05(A)2 = eB0(A)2 ≤∥A∥2 = B0(A)2.
Simultaneously, Lemma 2.2 and ∥A2∥= ∥A2∥1/2∥A2∥1/2 ≤∥A∥∥A2∥1/2 yield
B1(A)2 ≤1
4
 ∥A∥2 + ∥A∥∥A2∥1/2 + 1
2∥A2∥≤1
4
 ∥A∥2 + 2∥A∥∥A2∥1/2 + ∥A2∥
 = K03(A)2.
Hence B1(T) ≤min(K03(T), K05(T)) ≤
eB0(T) ≤B0(T) holds for every T ∈B(H).
Because
w(T) ≤K05(T) = eB0(T) and t 7→
q
H0(A) + 1
2t is strictly increasing on [0, ∞), induction on m
yields w(A) ≤eBm(A) ≤Bm(A) ≤eBm−1(A) ≤· · · ≤B1(A), proving (a).
For (b), if A is normal then A∗A = AA∗and ∥A2k∥= ∥A∥2k = w(A)2k, so H0(A2k) = 1
2∥A∥2k+1
and every entry of (4) equals ∥A∥. For J2, J∗
2J2 + J2J∗
2 = I2 and J2
2 = 0, giving H0(J2) = 1
4,
K05(J2) =
1
√
2, and B1(J2) = 1
2 = w(J2). For n ∈{3, 4}, J∗
nJn + JnJ∗
n = diag(1, 2, . . . , 2, 1) has
norm 2, ∥J2
n∥= 1, J4
n = 0, and (J2
n)∗J2
n + J2
n(J2
n)∗is diagonal with maximum entry 1 (since n ≤4
prevents any index from having both an incoming and outgoing step of length 2), so H0(Jn) = 1
2,
H0(J2
n) = 1
4, eB0(J2
n) =
1
√
2, and B1(J2
n) = 1
2. Substituting into (3) gives eB1(Jn) =
q
1
2 +
√
2
4
and
B2(Jn) = eB2(Jn) =
q
1
2 + 1
4 =
√
3
2 .
3


3
Adjugate–Weyl Fredholm Determinant Perturbation on S1(H)
For A ∈S1(H), the Fredholm determinant det(I + A) is continuous in the trace norm ∥· ∥1 and
satisfies det(I + A) = limk→∞det(I + Ak) for any finite-rank sequence Ak →A in S1(H) [10].
Define the logarithmic mean L(ea, eb) := ea−eb
a−b
for a ̸= b and L(ea, ea) := ea.
Theorem 3.1 (Finite-n and S1(H) adjugate–Weyl perturbation).
(a) Finite-rank Weyl–AM-GM bound: For every integer n ≥2 and all A, B ∈Cn×n,
| det(I + A) −det(I + B)| ≤∥A −B∥1 · n −1
n
 1 + ∥A∥1
n−1
n −
 1 + ∥B∥1
n−1
n
∥A∥1 −∥B∥1
,
(6)
where the entire factor multiplying ∥A −B∥1 is understood by continuity as (1 + ∥A∥1
n−1 )n−1
whenever ∥A∥1 = ∥B∥1.
(b) Dimension-free S1(H) bound and strict dominance over Simon (2005): For all
A, B ∈S1(H),
| det(I + A) −det(I + B)| ≤∥A −B∥1 L
 e∥A∥1, e∥B∥1 ≤∥A −B∥1 emax(∥A∥1,∥B∥1).
(7)
Moreover, whenever A ̸= B, (7) strictly improves upon the classical ceiling ∥A−B∥1e∥A∥1+∥B∥1+1
of [10, Theorem 3.4] by a factor of at least
∥A −B∥1e∥A∥1+∥B∥1+1
∥A −B∥1L(e∥A∥1, e∥B∥1) ≥e1+min(∥A∥1,∥B∥1) ≥e.
(8)
Proof. Fix n ≥2 and A, B ∈Cn×n, and consider the linear homotopy Xt := (1−t)B+tA (t ∈[0, 1]).
By Jacobi’s derivative formula for the determinant (a polynomial identity in the matrix entries,
requiring no invertibility of I + Xt),
d
dt det(I + Xt) = Tr
  adj(I + Xt)(A −B)
.
By von Neumann’s trace–operator duality | Tr(Y Z)| ≤∥Y ∥op∥Z∥1, we have
 d
dt det(I + Xt)
 ≤
∥adj(I + Xt)∥op∥A −B∥1. For any M ∈Cn×n with singular value decomposition M = UΣV ∗
(Σ = diag(s1, . . . , sn), s1 ≥· · · ≥sn ≥0), continuity from invertible Σ + εI gives adj(M) =
det(U) det(V ∗)V adj(Σ)U∗. Since the diagonal entries of adj(Σ) are Q
j̸=k sj, the operator norm is
∥adj(M)∥op = Qn−1
i=1 si(M).
For each i ∈{1, . . . , n}, let Vi ⊂Cn be the (n−i+1)-dimensional span of right singular vectors
of Xt associated with σi(Xt), . . . , σn(Xt). On Vi, ∥(I + Xt)v∥≤∥v∥+ ∥Xtv∥≤(1 + σi(Xt))∥v∥, so
by the Courant–Fischer min-max characterization of singular values, si(I + Xt) ≤1 + σi(Xt) for
every i = 1, . . . , n. Applying AM–GM to the n −1 nonnegative factors 1 + σi(Xt) yields
∥adj(I + Xt)∥op ≤
n−1
Y
i=1
 1 + σi(Xt)
 ≤
 
1 +
Pn−1
i=1 σi(Xt)
n −1
!n−1
≤

1 + ∥Xt∥1
n −1
n−1
≤e∥Xt∥1. (9)
By the triangle inequality, ∥Xt∥1 ≤(1 −t)∥B∥1 + t∥A∥1 =: st. Since s 7→(1 +
s
n−1)n−1 is strictly
increasing on [0, ∞), integrating over t ∈[0, 1] yields
| det(I + A) −det(I + B)| ≤∥A −B∥1
Z 1
0

1 +
st
n −1
n−1
dt,
whose exact antiderivative evaluates to (6).
For (b), the inequality (1+
s
n−1)n−1 ≤es (valid for all s ≥0, n ≥2, and strict for s > 0; at n = 1,
| det(I+A)−det(I+B)| = |A−B| ≤|A−B|L(e|A|, e|B|) directly) yields
R 1
0 est dt = L(e∥A∥1, e∥B∥1) ≤
4


emax(∥A∥1,∥B∥1) for every finite-rank pair (A, B).
For general A, B ∈S1(H), let Ak →A and
Bk →B in S1(H) be finite-rank approximations. Each pair (Ak, Bk) simultaneously reduces the
finite-dimensional subspace Vk := ran(Ak) + ran(A∗
k) + ran(Bk) + ran(B∗
k) (padded if necessary to
dim Vk ≥2) and vanishes on V⊥
k , so the finite-dimensional bound applies verbatim to (Ak, Bk);
passing k →∞by ∥· ∥1-continuity of det(I + ·) establishes (7). Finally, since L(ea, eb) ≤emax(a,b)
and a + b = max(a, b) + min(a, b), dividing ea+b+1 by L(ea, eb) yields (8).
4
Sharp Carleman–Fredholm det2 Identity and Optimal Cauchy-
Radius Perturbation on S2(H)
For a finite-rank operator Y with eigenvalues {λj}n
j=1 (counted with algebraic multiplicity), the
Carleman–Fredholm regularized determinant is det2(I + Y ) := det(I + Y )e−Tr(Y ) = Qn
j=1(1 +
λj)e−λj, which extends continuously to all Y ∈S2(H) [10, Chapter 9]. Define for s ≥0
u(s) := s +
√
s2 + 4
2
≥1,
R∗(s) :=
1
u(s) =
√
s2 + 4 −s
2
∈(0, 1],
ψ(s) := u(s) e
1
2 u(s)2,
(10)
and for 0 ≤a ≤b set
F(a, b) :=








1 +
1
u(a)2
 e
1
2 u(b)2 −e
1
2 u(a)2
b −a
,
a < b,
ψ(a),
a = b.
(11)
Theorem 4.1 (Sharp det2 modulus and optimal Cauchy-radius perturbation).
(a) Exact pointwise complex identity for Carleman’s inequality: For every z ∈C,
|(1 + z)e−z|2e−|z|2 = |1 + z|2 e1−|1+z|2 ≤1,
(12)
with equality if and only if |1 + z| = 1 (in particular at z = 0 and z = −2). Consequently,
Carleman’s inequality | det2(I + Y )| ≤e
1
2 ∥Y ∥2
2 holds for all Y ∈S2(H) [10, Theorem 9.2(b)].
(b) Optimal Cauchy-radius Lipschitz enclosure on S2(H): For all A, B ∈S2(H), let
a := min(∥A∥2, ∥B∥2), b := max(∥A∥2, ∥B∥2), and st := (1 −t)a + tb. Then
| det
2 (I + A) −det
2 (I + B)| ≤∥A −B∥2
Z 1
0
ψ(st) dt ≤∥A −B∥2 min
 F(a, b), ψ(b)
.
(13)
(c) Strict super-exponential dominance over Simon (2005): For every A, B ∈S2(H)
with A ̸= B (hence b = max(∥A∥2, ∥B∥2) > 0) and every Γ ≥1
2,
min
 F(a, b), ψ(b)
 ≤ψ(b) < e
1
2 (b+1)2 ≤eΓ(a+b+1)2,
(14)
so (13) strictly improves upon Simon’s ceiling ∥A −B∥2 exp(Γ(∥A∥2 + ∥B∥2 + 1)2) [10, The-
orem 9.2(c)].
Along the diagonal a = b = s →∞, the quadratic exponent drops from
4Γs2 ≥2s2 to 1
2s2+1+O(s−2), yielding an asymptotic improvement factor of Ω
 s−1e
3
2 s2+2s−1
2 
already at Γ = 1
2.
Proof. For (a), write z = x + iy (x, y ∈R). Since |1 + z|2 −|z|2 = 1 + 2x = 1 + 2 Re(z),
|(1 + z)e−z|2e−|z|2 = |1 + z|2e−2x−|z|2 = |1 + z|2e1−|1+z|2.
Because ew−1 ≥1 + (w −1) = w for all w ≥0 with equality if and only if w = 1, setting
w = |1+z|2 gives (12) and its exact equality locus |1+z| = 1. For any finite-rank Y with eigenvalues
5


{λj}n
j=1, Schur’s inequality Pn
j=1 |λj|2 ≤∥Y ∥2
2 and (12) yield | det2(I +Y )| = Qn
j=1 |(1+λj)e−λj| ≤
exp(1
2
Pn
j=1 |λj|2) ≤e
1
2 ∥Y ∥2
2, which extends to all Y ∈S2(H) by finite-rank density.
For (b), we first prove (13) for finite-rank A, B (with A ̸= B; otherwise (13) is 0 ≤0), which
simultaneously reduce their finite-dimensional joint range/corange subspace V = ran(A)+ran(A∗)+
ran(B)+ran(B∗) and vanish on V⊥. Set E := (A−B)/∥A−B∥2 (∥E∥2 = 1) and Xt := (1−t)B+tA
for t ∈[0, 1]. For each fixed t ∈[0, 1], ζ 7→gt(ζ) := det2(I + Xt + ζE) is a polynomial times an
exponential in ζ, hence entire on C with
d
dt det2(I + Xt) = ∥A −B∥2g′
t(0). Applying Cauchy’s
integral formula on |ζ| = R > 0 together with part (a) yields
|g′
t(0)| ≤1
R max
|ζ|=R |gt(ζ)| ≤1
R exp
1
2(∥Xt∥2 + R)2

.
For s ≥0, the strictly convex function R 7→1
2(s + R)2 −ln R on (0, ∞) attains its unique global
minimum where s + R −1
R = 0, namely at R = R∗(s) =
1
u(s) with s + R∗(s) = u(s).
Thus
|g′
t(0)| ≤ψ(∥Xt∥2). Since u and ψ are strictly increasing on [0, ∞) and ∥Xt∥2 ≤(1−t)∥B∥2+t∥A∥2,
integrating over t ∈[0, 1] (reversing t 7→1 −t if ∥B∥2 > ∥A∥2) gives (13) for all finite-rank pairs
(A, B), and passing to the limit along finite-rank approximations Ak →A, Bk →B in S2(H)
(using continuity of det2(I + ·) on S2(H) [10, Theorem 9.2]) extends (13) to all A, B ∈S2(H).
Monotonicity gives
R 1
0 ψ(st) dt ≤ψ(b).
For the closed-form factor F(a, b) when a < b, observe that s = u−u−1 implies ds = (1+u−2) du.
Substituting u = u(s) yields
Z 1
0
ψ(st) dt =
1
b −a
Z u(b)
u(a)
u

1 + 1
u2

e
1
2 u2 du ≤

1 +
1
u(a)2

1
b −a
Z u(b)
u(a)
u e
1
2 u2 du = F(a, b),
since 1+u−2 ≤1+u(a)−2 on [u(a), u(b)]. Because u′(a) = (1+u(a)−2)−1, L’Hôpital’s rule confirms
limb→a+ F(a, b) = ψ(a), completing (b).
For (c), differentiate ln ψ(s) = ln u(s) + 1
2u(s)2 using u′(s) = (1 + u(s)−2)−1:
(ln ψ)′(s) = u′(s)
 1
u(s) + u(s)

= u(s)
 1 + u(s)−2
1 + u(s)−2
= u(s).
For every s > 0,
√
s2 + 4 < s + 2 (squaring gives 0 < 4s), whence u(s) < s + 1. Integrating from 0
to b > 0 with ln ψ(0) = 1
2 gives
ln ψ(b) = 1
2 +
Z b
0
u(s) ds < 1
2 +
Z b
0
(s + 1) ds = 1
2(b + 1)2 ≤Γ(a + b + 1)2
for every Γ ≥1
2, proving (14). For a = b = s →∞, u(s) = s + s−1 + O(s−3) implies 1
2u(s)2 =
1
2s2 + 1 + O(s−2), while 1
2(2s + 1)2 = 2s2 + 2s + 1
2, giving the stated Ω(s−1e
3
2 s2+2s−1
2 ) ratio.
5
DAG-Truncated Schur Resolvent, Defective Perturbation, and
Semigroup Crossover
Let A ∈Cn×n admit a unitary Schur decomposition A = U(D + N)U∗with D = diag(λ1, . . . , λn)
and N strictly upper triangular. Associate to N its directed acyclic support graph G(N) := {(i, j) :
1 ≤i < j ≤n, Nij ̸= 0}, and define the DAG coupling depth ℓ(N) ∈{0, . . . , n−1} to be the length
(number of edges) of the longest directed path in G(N) (with ℓ(0) := 0). Denote the spectral
abscissa by α(A) := maxi Re(λi), the numerical abscissa by ω(A) := λmax(A+A∗
2
), the spectral
distance by δ(z) := dist(z, σ(A)), and the truncated exponential polynomial by Pℓ(x) := Pℓ
k=0
xk
k! .
Theorem 5.1 (DAG-truncated Schur resolvent, Neumann remainder, and unique crossover). Let
A = U(D +N)U∗∈Cn×n with DAG coupling depth ℓ= ℓ(N) ≤n−1; throughout this section ∥·∥2
denotes the Euclidean spectral operator norm on Cn×n.
6


(a) DAG-truncated operator-norm resolvent and defective eigenvalue perturbation:
For every z /∈σ(A),
∥(zI −A)−1∥2 ≤
ℓ
X
k=0
∥N∥k
2
δ(z)k+1 ≤
n−1
X
k=0
∥N∥k
F
δ(z)k+1 ,
(15)
strictly dominating Henrici’s Frobenius resolvent bound [5] whenever ℓ≥1 and (ℓ< n −1 or
∥N∥2 < ∥N∥F ). Consequently, every eigenvalue µ ∈σ(A+E)\σ(A) of any perturbed matrix
A + E satisfies (using 00 := 1, so ℓ= 0 reduces to Bauer–Fike δ(µ) ≤∥E∥2, while µ ∈σ(A)
gives δ(µ) = 0 trivially)
δ(µ)ℓ+1
Pℓ
k=0 ∥N∥k
2 δ(µ)ℓ−k ≤∥E∥2,
(16)
which remains finite on every defective Jordan block (where Bauer–Fike gives +∞). Moreover,
writing Rz := (zI −A)−1, whenever ∥Rz∥2∥E∥2 < 1 the perturbed resolvent Rz(E) := (zI −
A −E)−1 exists and obeys the exact second-order Neumann remainder bound
∥Rz(E) −Rz −RzERz∥2 ≤
∥Rz∥3
2 ∥E∥2
2
1 −∥Rz∥2∥E∥2
.
(17)
(b) DAG-truncated semigroup envelope and unique Lumer–Phillips crossover: For
every t ≥0,
∥etA∥2 ≤min

etω(A), etα(A)Pℓ(t∥N∥2)

≤etα(A)
n−1
X
k=0
(t∥N∥F )k
k!
,
(18)
strictly dominating Van Loan’s Frobenius–Schur bound [12] whenever t > 0, ℓ≥1, and
(ℓ< n −1 or ∥N∥2 < ∥N∥F ). Furthermore, ω(A) −α(A) ≤∥N∥2 always holds; whenever
ℓ≥1 and 0 < ω(A) −α(A) < ∥N∥2, the polynomial Pℓis strictly log-concave on [0, ∞) and
the Lumer–Phillips and DAG–Schur envelopes cross at a unique positive time t∗> 0, with
etω(A) < etα(A)Pℓ(t∥N∥2) for t ∈(0, t∗) and etα(A)Pℓ(t∥N∥2) < etω(A) for all t > t∗.
Proof. We first note the exact DAG vanishing identity: for any diagonal matrices D0, D1, . . . , Dk ∈
Cn×n and any integer k > ℓ, the (i, j) entry of D0ND1N · · · NDk is
X
i=i0<i1<···<ik=j
(D0)i0i0Ni0i1(D1)i1i1 · · · Nik−1ik(Dk)ikik = 0,
because every nonzero summand corresponds to a directed path of length k in G(N), whereas no
directed path exceeds length ℓ.
For (a), by unitary invariance we replace A by D + N. Set R0 := (zI −D)−1, which is diag-
onal with ∥R0∥2 = δ(z)−1. By the DAG identity, (NR0)k = 0 for all k > ℓ, so (I −NR0)−1 =
Pℓ
k=0(NR0)k is an exact finite identity. Hence (zI −D −N)−1 = R0
Pℓ
k=0(NR0)k, and submulti-
plicativity gives ∥(zI −A)−1∥2 ≤Pℓ
k=0 ∥N∥k
2δ(z)−(k+1). Since ℓ≤n −1 and ∥N∥2 ≤∥N∥F , (15)
follows. If µ ∈σ(A + E) \ σ(A) (for µ ∈σ(A), (16) is 0 ≤∥E∥2), then I −(µI −A)−1E is singular,
forcing 1 ≤∥(µI −A)−1∥2∥E∥2; combining with (15) yields (16). For (17), when ∥Rz∥2∥E∥2 < 1,
the convergent Neumann series Rz(E) = (I −RzE)−1Rz = P∞
m=0(RzE)mRz gives
∥Rz(E) −Rz −RzERz∥2 =

∞
X
m=2
(RzE)mRz

2
≤
∞
X
m=2
∥Rz∥m+1
2
∥E∥m
2 =
∥Rz∥3
2∥E∥2
2
1 −∥Rz∥2∥E∥2
.
For (b), the Lumer–Phillips bound ∥etA∥2 ≤etω(A) follows immediately from
d
dt∥etAv∥2
2 =
2 Re⟨AetAv, etAv⟩≤2ω(A)∥etAv∥2
2 and Grönwall’s inequality. For the DAG–Schur branch, iterating
Duhamel’s formula for X′(t) = (D + N)X(t), X(0) = I, generates the Dyson expansion
et(D+N) = etD +
∞
X
k=1
Z
∆k(t)
e(t−s1)DNe(s1−s2)DN · · · NeskD ds1 · · · dsk,
7


Table 1: Deterministic benchmark verification (seed 20261280) of Theorems 2.3–5.1 against clas-
sical literature ceilings.
Theorem / Benchmark
Exact
Ours
Classical baseline
Gain
Thm. 2.3: J3 (B2 vs. K03, K05)
0.7071
0.8660
1.0000 [8, 9]
1.155×
Thm. 2.3: J4 (B2 vs. K03, K05)
0.8090
0.8660
1.0000 [8, 9]
1.155×
Thm. 2.3: 1000 rand. (n ∈[2, 6], e
B2)
—
med. 1.10×/1.07×
K03/K05 (max 1.265×)
1000/1000
Thm. 3.1: n = 6, ∥A∥1 = 2.5, ∥B∥1 = 2.0
0.7663
27.52 (18.48 fin.)
702.50 [10, Thm. 3.4]
25.5× (38.0×)
Thm. 4.1: n = 6, ∥A∥2 = 2.5, ∥B∥2 = 2.0
1.0900
281.94
1.122 × 107 [10, Thm. 9.2]
39,779×
Thm. 5.1(a): Sparse n = 8, ℓ= 2, δ = 1
2.4428
4.7500
6,803.90 [5]
1,432×
Thm. 5.1(a): 2nd-ord. Neumann (∥E∥2 = 0.05)
0.00643
0.04151 (0.3514 DAG)
—
certified
Thm. 5.1(b): Sparse n = 8, ℓ= 2, t = 4
2.1262
5.0474
5,876.00 [12]
1,164×
Thm. 5.1(b): Hurwitz J6 (t = 8, t∗= 2.53)
176.34
225.22
10,349 [12] / 33,373 LP
46.0× / 148×
where ∆k(t) := {0 ≤sk ≤· · · ≤s1 ≤t} has volume tk/k!. Because every factor eτD is diagonal,
the DAG identity forces every integrand with k > ℓto vanish identically. Using ∥eτD∥2 ≤eτα(A)
for τ ≥0 gives ∥e(t−s1)DN · · · NeskD∥2 ≤etα(A)∥N∥k
2, and integrating over ∆k(t) establishes (18).
Finally, A+A∗
2
= U(Re(D) + N+N∗
2
)U∗gives ω(A) ≤α(A) + ∥N+N∗
2
∥2 ≤α(A) + ∥N∥2. For
ℓ≥1 and x > 0, set P−1(x) := 0, so P ′
ℓ(x) = Pℓ−1(x) and P ′′
ℓ(x) = Pℓ−2(x). A direct algebraic
identity gives
P ′′
ℓ(x)Pℓ(x) −P ′
ℓ(x)2 = Pℓ−2(x)
 
Pℓ−1(x) + xℓ
ℓ!
!
−Pℓ−1(x)
 
Pℓ−2(x) +
xℓ−1
(ℓ−1)!
!
= xℓ−1
ℓ!
 xPℓ−2(x) −ℓPℓ−1(x)
 = xℓ−1
ℓ!
 
−ℓ+
ℓ−1
X
k=1
k −ℓ
k! xk
!
< 0,
because every coefficient satisfies k −ℓ< 0 (and for ℓ= 1, P ′′
1 P1 −(P ′
1)2 = −1 < 0).
Thus
(ln Pℓ)′′(x) < 0 for all x > 0, making ln Pℓstrictly concave on [0, ∞). Hence g(t) := (ω(A) −
α(A))t−ln Pℓ(t∥N∥2) is strictly convex on [0, ∞) with g(0) = 0, g′(0) = (ω(A)−α(A))−∥N∥2 < 0,
and limt→∞g(t) = +∞(since ω(A) > α(A) and ln Pℓ(t∥N∥2) = O(ln t)). Consequently g vanishes
at a unique t∗> 0, negative on (0, t∗) and positive on (t∗, ∞).
6
Deterministic Numerical Benchmarks
All four theorems and strict-dominance margins were verified in Python 3.12 (NumPy/SciPy, de-
terministic seed 20261280, 4/4 pytest checks passing in 2.49 s) in the open MIT repository
https://github.com/lluiseriksson/functional-operator-fredholm-geometry (tag
v1.0.0). Table 1 summarizes representative quantitative comparisons against the classical base-
lines, and Figures 1–2 display the full scaling curves.
Three quantitative features stand out across the benchmarks (whose test matrices are specified
explicitly below for standalone reproduction):
1. Higher-order nilpotent cancellation: Across 1,000 standard complex Gaussian matrices
A ∈Cn×n (n uniform on {2, . . . , 6}, independent N(0, 1) + iN(0, 1) entries), eB2(A) strictly
beats both K03(A) and K05(A) on every instance (1000/1000), with median tightening factors
1.099× (K03) and 1.069× (K05) and peak gain 1.265×. For Jn (n ∈{5, 6, 8}), J4
n ̸= 0 while
J8
n = 0, giving B3(Jn) =
r
1
2 + 1
2
q
1
2 + 1
4 =
√
2+
√
3
2
≈0.9659 < 1 = K03(Jn) = K05(Jn).
2. Exponential and super-exponential determinant tightening: Drawing a single fixed
pair of 6×6 standard complex Gaussian matrices GA, GB (immediately after the 1,000 Buzano
draws under seed 20261280), normalizing A0 = GA/∥GA∥1, B0 = GB/∥GB∥1 for Theorem 3.1
(∥A−B∥1 = 2.871 at s = 2.5) and reusing the same pair normalized in Hilbert–Schmidt norm
A(2)
0
= GA/∥GA∥2, B(2)
0
= GB/∥GB∥2 for Theorem 4.1 (∥A −B∥2 = 3.028 at s = 2.5), and
scaling A = sA0, B = 0.8sB0 across s ∈[0.25, 2.5], the logarithmic-mean S1(H) bound
8


2
3
4
5
6
8
Jordan block dimension n
0.5
0.6
0.7
0.8
0.9
1.0
Numerical radius / upper ceiling
(a) Interleaved Buzano Hierarchy vs. Kittaneh
Kittaneh (2003) / B1(Jn)
Interleaved 
̃
B1(Jn)
2-Step Buzano B2(Jn)
3-Step Buzano B3(Jn)
Exact w(Jn) = cos(π/(n + 1))
0.5
1.0
1.5
2.0
2.5
Trace-norm scale s = ‖A‖1 (‖B‖1 = 0.8s)
10−1
100
101
102
103
Determinant perturbation / bound (log scale)
(b) Fredholm det(I + A) Perturbation vs. Simon (2005)
Simon (2005) Thm. 3.4: e1 + ‖A‖1 + ‖B‖1
Thm. 3.1 1: L(e‖A‖1, e‖B‖1)
Thm. 3.1 finite-n Weyl-AM-GM (n = 6)
Exact |det(I + A) −det(I + B)|
Figure 1: (a) Interleaved Buzano hierarchy { eBm, Bm} on nilpotent Jordan blocks J2–J6, J8 strictly
beating Kittaneh (2003, 2005) and B1 on J3–J6, J8 (with exact attainment at J2). (b) Finite-
n Weyl–AM-GM and dimension-free S1(H) logarithmic-mean Fredholm determinant perturbation
ceilings (Theorem 3.1, all curves including the ∥A−B∥1 prefactor) versus Simon (2005, Theorem 3.4)
across ∥A∥1 ∈[0.25, 2.5], ∥B∥1 = 0.8∥A∥1 (n = 6).
beats Simon’s Theorem 3.4 from 3.40× at s = 0.25 up to 25.5× at s = 2.5 (38.0× for the
finite-n AM–GM ceiling), consistent with e1+min(∥A∥1,∥B∥1) = e3 ≈20.09 at s = 2.5 (and
beating Bornemann’s e1+max(∥A∥1,∥B∥1) by 3.45×). On the Hilbert–Schmidt det2 benchmark
at s = 2.5, optimizing the Cauchy contour radius lowers the bound from 1.122×107 to 281.94
(39,779× gain).
3. DAG depth and operator-norm compression: Take the explicit sparse 8 × 8 matrix
Asp = Dsp + Nsp with Dsp = diag(−0.6, −0.5, −0.7, −0.4, −0.8, −0.5, −0.9, −0.6) and five
nonzero superdiagonal entries (Nsp)12 = (Nsp)23 = (Nsp)45 = (Nsp)56 = (Nsp)78 = 1.5,
which has ℓ(Nsp) = 2 ≪n −1 = 7, ∥Nsp∥2 = 1.5, and ∥Nsp∥F = 1.5
√
5 ≈3.354.
At
z = 0.6 (δ(z) = 1.0), Theorem 5.1 sharpens Henrici’s resolvent bound by 1,432× (4.75 vs.
6,803.9, exact 2.443) and Van Loan’s semigroup bound at t = 4 by 1,164× (5.047 vs. 5,876.0,
exact 2.126). For the second-order Neumann remainder (17) at z = 0.6 with an 8 × 8 real
standard Gaussian perturbation E (drawn immediately after GA, GB under seed 20261280
and normalized to ∥E∥2 = 0.05), exact ∥Rz∥2 = 2.4428 yields 0.04151 (exact error 0.00643;
substituting the DAG bound 4.75 in place of ∥Rz∥2 yields the purely a priori ceiling 0.3514).
Even on the dense Jordan chain A = −0.5I6+2J6 (ℓ(N) = n−1 = 5), replacing ∥N∥F = 2
√
5
by ∥N∥2 = 2 yields 225.22 versus 10,349.3 (46.0× tighter than Van Loan, within 1.28× of
exact 176.34) past the unique crossover t∗= 2.528.
7
Scope, Limitations, and Conclusion
The four theorems established here provide sharp, completely elementary, non-asymptotic refine-
ments of foundational estimates in Hilbert-space operator theory. Their scope is clear and transpar-
ent: (i) the Buzano hierarchy Bm(A) requires computing m repeated operator squarings A2k and
self-adjoint norms H0(A2k) (bounded by O(mn3) in finite dimensions), and its limit as m →∞
need not reach w(A) on non-normal matrices such as J3 (B∞(J3) =
√
3/2 > 1/
√
2); (ii) the
adjugate–Weyl and optimal-radius Cauchy determinant bounds depend only on Schatten norms
∥A∥p, ∥B∥p, ∥A−B∥p and do not exploit signed eigenvalue cancellation between A and B; and (iii)
the DAG coupling depth ℓ(N) is basis-dependent across non-unique Schur orderings, so selecting
a Schur ordering that minimizes ℓ(N) or ∥N∥2 is an interesting direction for numerical linear al-
gebra. Together, Theorems 2.3–5.1 supply a unified, strictly sharper operator-norm toolkit across
9


0.5
1.0
1.5
2.0
2.5
Hilbert-Schmidt scale s = ‖A‖2 (‖B‖2 = 0.8s)
10−2
100
102
104
106
Carleman det2  perturbation / bound (log)
(a) Carleman det2  Perturbation vs. Simon (2005)
Simon (2005) Thm. 9.2(c) (Γ = 1
2)
Thm. 4.1 Optimal Cauchy-Radius Bound
Exact |det2 (I + A) −det2 (I + B)|
0
1
2
3
4
5
6
7
8
Time t
100
101
102
103
104
105
Semigroup norm ‖etA‖2 / ceiling (log)
(b) Hurwitz Defective Block (n = 6): Crossover t *
Lumer-Phillips etω(A)
Van Loan (1977) Frobenius ‖N‖F
Thm. 5.1 DAG-Schur Operator ‖N‖2
Exact ‖etA‖2
Unique crossover t * = 2.53
Figure 2: (a) Optimal Cauchy-radius Carleman det2(I + A) perturbation bound (Theorem 4.1)
versus Simon (2005, Theorem 9.2(c) with Γ = 1
2), illustrating the 4× quadratic exponent reduction
(up to 39,779× tighter at ∥A∥2 = 2.5). (b) Hurwitz-stable defective Jordan block A = −0.5I6 +2J6
(α = −0.5, ω = 1.302, ℓ(N) = 5), confirming the unique crossover time t∗= 2.53 between Lumer–
Phillips and the DAG–Schur operator-norm envelope, with 46.0× gain over Van Loan (1977) and
148.2× over Lumer–Phillips at t = 8.
numerical ranges, trace-ideal determinants, and non-normal semigroup dynamics.
References
[1] A. Abu-Omar and F. Kittaneh, Upper and lower bounds for the numerical radius with an
application to involution operators, Rocky Mountain J. Math. 45 (2015), 1055–1065.
[2] R. Bhatia and F. Kittaneh, On the singular values of a product of operators, SIAM J. Matrix
Anal. Appl. 11 (1990), 272–277.
[3] F. Bornemann, On the numerical evaluation of Fredholm determinants, Math. Comp. 79
(2010), 871–915.
[4] M. L. Buzano, Generalizzazione della disuguaglianza di Cauchy–Schwarz, Rend. Sem. Mat.
Univ. Polit. Torino 31 (1971/73), 405–409 (1974).
[5] P. Henrici, Bounds for iterates, inverses, spectral variation and fields of values of non-normal
matrices, Numer. Math. 4 (1962), 24–40.
[6] I. C. F. Ipsen and R. Rehman, Perturbation bounds for determinants and characteristic poly-
nomials, SIAM J. Matrix Anal. Appl. 30 (2008), 762–776.
[7] F. Kittaneh, Norm inequalities for sums of positive operators, J. Operator Theory 48 (2002),
95–103.
[8] F. Kittaneh, A numerical radius inequality and an estimate for the numerical radius of the
Frobenius companion matrix, Studia Math. 158 (2003), 11–17.
[9] F. Kittaneh, Numerical radius inequalities for Hilbert space operators, Studia Math. 168
(2005), 73–80.
[10] B. Simon, Trace Ideals and Their Applications, 2nd ed., Mathematical Surveys and Mono-
graphs 120, American Mathematical Society, Providence, RI, 2005.
10


[11] L. N. Trefethen and M. Embree, Spectra and Pseudospectra: The Behavior of Nonnormal
Matrices and Operators, Princeton University Press, 2005.
[12] C. Van Loan, The sensitivity of the matrix exponential, SIAM J. Numer. Anal. 14 (1977),
971–981.
11
