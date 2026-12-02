# Universal Layer-Cake Factorization, Cyclotomic Determinant Law, Explicit Circulant Inverse, and Smith Normal Form of Distance Matrices of All Cycle Powers C_n^k

- **AIRR ID:** `ARR-2026-6W42AS89H394BBK8` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Resolving Open Problems OP2 and OP3 of Eriksson (2026) in full generality across all cycle powers C_n^k (k >= 1, n >= 2k + 1), we establish four universal algebraic and spectral classification theorems for the distance matrix D(C_n^k). Writing n = 2kq + s (0 <= s <= 2k - 1), g = gcd(n, k), m = n / g, and Delta = diam(C_n^k) = ceil(floor(n/2)/k), with (c_1, c_2) = (kq + k - 1, kq) for s = 0 and (k(q+1), kq + s - 1) for 1 <= s <= 2k - 1: First, via a four-line layer-cake geometric-series identity in Z[x]/(x^n - 1), we prove (1 - x)(1 - x^k) P_{n,k}(x) == x(1 - x^{c_1})(1 - x^{c_2}) (mod x^n - 1), yielding the exact spectrum of every D(C_n^k): Perron row sum R(n, k), constant resonant eigenvalues -Delta of multiplicity g - 1, and factored non-resonant eigenvalues. Second, we obtain the complete exact arithmetic nullity n_0(D(C_n^k)) and prove that D(C_n^k) is nonsingular iff s not in {0, 2}, gcd(q + 1, m) = 1, and gcd(kq + s - 1, n) = 1. Third, by root-of-unity bijection, we prove the universal cyclotomic determinant law det(D(C_n^k)) = (-1)^{n-1} R(n, k) Delta(n, k)^{g-1} on every nonsingular cycle power. Fourth, for every nonsingular D(C_n^k), we construct an explicit closed-form circulant inverse proving R D(C_n^k)^{-1} is integral and establish the universal Smith Normal Form SNF(D(C_n^k)) = diag(1^{n-g}, Delta^{g-1}, R(n, k)), so the distance cokernel is universally cyclic Z/R(n,k)Z whenever gcd(n, k) = 1 and (Z/Delta Z)^{g-1} (+) Z/R(n,k)Z in general. Core algebraic theorems and finite certificates are verified in strictly constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and audited by an AST-verified zero-float Python suite across 490 polynomial identities, 132 Bareiss determinants/Sylvester inertias, 78 inverses, and 57 exact SNFs.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Layer-Cake Factorization, Cyclotomic
Determinant Law, Explicit Circulant Inverse, and
Smith Normal Form of Distance Matrices of All
Cycle Powers C k n
Lluis Eriksson∗
December 2, 2026
Abstract
Resolving Open Problems OP2 and OP3 of [5] in full generality across all cycle powers C k n
(k ≥ 1, n ≥ 2k +1), we establish four universal algebraic and spectral classification theorems
for the distance matrix D(C k n) ∈ Zn×n. Write n = 2kq + s (0 ≤ s ≤ 2k − 1), g := gcd(n, k),
m := n/g, and ∆ := diam(C k n) = ⌈⌊n/2⌋/k⌉, and set (c1, c2) := (kq + k − 1, kq) for s = 0
and (c1, c2) := (k(q + 1), kq + s − 1) for 1 ≤ s ≤ 2k − 1. First, via a four-line layer-cake
geometric-series identity in Z[x]/(xn −1), we prove (1−x)(1−xk)Pn,k(x) ≡ x(1−xc1 )(1−xc2 )
(mod xn − 1), yielding the exact spectrum of every D(C k n): Perron row sum λ0 = R(n, k)
(q(kq + k − 1) for s = 0, (q + 1)(kq + s − 1) for s ≥ 1), constant resonant eigenvalues
λtm = −∆ for all 1 ≤ t ≤ g −1 (proved in three lines by k-block orthogonality), and factored
non-resonant eigenvalues λj = ζ(1 − ζ c1 )(1 − ζ c2 )/((1 − ζ)(1 − ζ k)) (ζ = e2πij/n, n ∤ kj)
(Theorem 2.2). Second, we obtain the complete exact arithmetic nullity n0(D(C k n)) across
all (n, k) and prove that D(C k n) is nonsingular if and only if s /∈ {0, 2}, gcd(q + 1, m) = 1,
and gcd(kq + s − 1, n) = 1 (Theorem 2.3). Third, by root-of-unity bijection, we prove the
universal cyclotomic determinant law (Theorem 3.1):
det
(
D(C k n) ) =
{
0 if n0(D(C k n)) > 0,
(−1)n−1 R(n, k) ∆(n, k)g−1 if n0(D(C k n)) = 0.
Fourth, for every nonsingular D(C k n), we construct an explicit closed-form circulant inverse
D(C k n)−1 = H(S) + L q+1 Cg − ( L(c2 +1) gR + αM c2 ) Jn with H(S) ∈ Zn×n and R D(C k n)−1 ∈ Zn×n,
and prove the universal Smith Normal Form (Theorem 3.2):
SNF
(
D(C k n) ) = diag ( 1n−g , ∆g−1, R(n, k) ) ,
so the distance cokernel is universally cyclic Z/R(n, k)Z whenever gcd(n, k) = 1, and iso-
morphic to (Z/∆Z)g−1 ⊕ Z/R(n, k)Z in general. Core divisibility, coprimality, layer-cake
polynomial (k = 2), row-sum, inverse-integrality, and finite matrix-inverse certificates are
formally verified in strictly constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx),
and all four theorems are independently audited over exact integers and rationals by an
AST-verified zero-float Python suite across 490 polynomial identities, 132 Bareiss determi-
nant/Sylvester inertia checks, 78 closed-form inverses, and 57 exact integer Smith Normal
Forms.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science. AIRR Record:
ARR-2026-6W42AS89H394BBK8 (v1). Prepared with Google Antigravity autonomous computational and formal-
verification assistance.
1
AIRR.SCIENCE  ·  ARR-2026-6W42AS89H394BBK8 v1  [Mathematics]  2 Dec 2026

1 Introduction and Preliminaries
For a finite simple connected graph G = (V, E) on n vertices, its distance matrix D(G) ∈ Zn×n
has entries D(G)uv = dG(u, v) equal to the shortest-path distance in G [2, 4]. Classic theorems
of Graham and Pollak [7], Graham and Lovász [6], and Hou and Woo [9] completely determine
the determinant, inertia, closed-form inverse, and Smith Normal Form SNF(D(T )) of every
tree T . For cycles Cn, Graovac, Jashari, and Strunje [8] computed the distance spectrum of Cn
(k = 1), showing that even cycles C2m have singular D(C2m) while odd cycles C2m+1 satisfy
det(D(C2m+1)) = m(m + 1) = R(2m + 1, 1) with cyclic Smith Normal Form diag(12m, m(m +
1)) [9].
Much less was known for higher cycle powers Ck n (k ≥ 2, n ≥ 2k + 1), obtained from the
n-cycle Cn on Z/nZ by joining all pairs of vertices at cyclic distance at most k. Prior work de-
termined the distance spectrum of even cycle squares C2 2m [3], the generalized distance spectrum
Dα(C2 n) [1], and the complete mod-4/mod-12 inertia dichotomy of D(C2 n) [5], which explicitly
left open the general-k distance spectrum/inertia of Ck n (OP2) and the exact determinants of
nonsingular cycle squares D(C2 n) (OP3).
In this paper, we resolve both problems simultaneously for every power k ≥ 1 and every non-
complete order n ≥ 2k+1. The key structural insight is a four-line layer-cake factorization of the
circulant generator polynomial Pn,k(x) := ∑n−1 r=0 dCkn (0, r) xr in the quotient ring Z[x]/(xn − 1):
(1 − x)(1 − xk) Pn,k(x) ≡ x (1 − xc1 )(1 − xc2 ) (mod xn − 1). (1)
Because every factor on the right-hand side is a pure binomial (1 − xc), the non-resonant
eigenvalues of D(Ck n) become pure quotients of cyclotomic differences ζ(1 − ζ c1 )(1 − ζ c2 )/((1 −
ζ)(1 − ζ k))! From this single identity flow four exact, completely unconditional theorems:
(i) Complete Spectrum (Theorem 2.2): Exact closed-form Perron eigenvalue R(n, k),
constant resonant eigenvalues −∆ = − diam(Ck n) of multiplicity at least g − 1 (g =
gcd(n, k)), and exact rational/trigonometric formulas for all n − g non-resonant modes.
(ii) Exact Nullity and Nonsingularity (Theorem 2.3): Closed-form nullity n0(D(Ck n))
for all (n, k) across s = 0, s = 2, and s /∈ {0, 2}, proving nonsingularity iff s /∈ {0, 2},
gcd(q + 1, m) = 1, and gcd(kq + s − 1, n) = 1.
(iii) Universal Cyclotomic Determinant Law (Theorem 3.1): For every nonsingular
Ck n, det(D(Ck n)) = (−1)n−1R(n, k) ∆(n, k)g−1, so the product of all n − g non-resonant
eigenvalues is universally the pure sign (−1)n−g.
(iv) Explicit Circulant Inverse and Universal SNF (Theorem 3.2): Exact closed-
form inverse D(Ck n)−1 via modular inverses of q + 1 (mod m) and c2 (mod n), proving
R D(Ck n)−1 ∈ Zn×n and SNF(D(Ck n)) = diag(1n−g, ∆g−1, R(n, k)) for every nonsingular
Ck n.
2 Layer-Cake Factorization, Spectrum, and Exact Nullity
Throughout, fix integers k ≥ 1 and n ≥ 2k + 1 (for n ≤ 2k + 1, Ck n ∼= Kn has ∆ = 1 and distance
matrix Jn − In; all theorems below hold uniformly for every n ≥ 2k + 1, with Ck n non-complete
and ∆ ≥ 2 for n ≥ 2k + 2). Write the Euclidean division n = 2kq + s with q = ⌊n/(2k)⌋ ≥ 1
and 0 ≤ s ≤ 2k − 1. Set
g := gcd(n, k), m := n g , ∆ := diam(Ck n) = ⌈ ⌊n/2⌋ k ⌉ = { q s ∈ {0, 1}, q + 1 2 ≤ s ≤ 2k − 1,
2

and define the pair of integer exponents
(c1, c2) :=
{
(kq + k − 1, kq) s = 0,
(k(q + 1), kq + s − 1) 1 ≤ s ≤ 2k − 1. (2)
Note that D(Ck n) is the symmetric circulant matrix with first row d(r) := dCkn (0, r) = ⌈min(r, n−
r)/k⌉ (0 ≤ r ≤ n − 1). Let S ∈ Zn×n be the cyclic shift matrix (Sv)i = v(i+1) mod n, so
D(Ck n) = Pn,k(S) where Pn,k(x) := ∑n−1 r=0 d(r)xr. For 0 ≤ j ≤ n − 1, let θj := 2πj n and ζj := eiθj ;
the circulant eigenvalues of D(Ck n) are λj = Pn,k(ζj ). Call a nonzero mode j ∈ {1, . . . , n − 1}
resonant if n | kj (equivalently ζ k j = 1, i.e., j = tm for 1 ≤ t ≤ g − 1), and non-resonant
otherwise.
Lemma 2.1 (Divisibility and Coprimality of c2). For every k ≥ 1, q ≥ 1, and 0 ≤ s ≤ 2k − 1
with n = 2kq + s and g = gcd(n, k):
(a) g | (kq + s); in particular, for s ≥ 1, c2 = kq + s − 1 ≡ −1 (mod g) and gcd(c2, g) = 1;
(b) if s = 1, then g = gcd(2kq + 1, k) = 1;
(c) m = n/g ≥ 3 whenever n ≥ 2k + 1, and m ≥ 2q + 1 whenever s ≥ 1.
Proof. Since g | n = 2kq +s and g | k, we have g | kq, so g | (2kq +s)−kq = kq +s. Thus c2 +1 =
kq+s ≡ 0 (mod g), forcing gcd(c2, g) = 1. If s = 1, then g | (2kq+1)−2kq = 1, so g = 1. Finally,
g ≤ k implies m = n/g ≥ (2kq +s)/k = 2q +s/k. When s ≥ 1, integrality forces m ≥ 2q +1 ≥ 3;
when s = 0, n = 2kq ≥ 2k + 1 forces q ≥ 2, so m ≥ 2q ≥ 4 ≥ 3. (Parts (a)–(b) are formally
verified universally in Lean 4.36.0 via thm1_divisibility_and_coprimality_universal.)
Theorem 2.2 (Universal Layer-Cake Factorization and Exact Distance Spectrum of Ck n). For
every integer k ≥ 1 and n = 2kq + s ≥ 2k + 1 (0 ≤ s ≤ 2k − 1), let b :=
⏐⏐k − ((n − 1) mod 2k) ⏐⏐ ∈
{0, . . . , k}.
(a) Ring Identity in Z[x]/(xn − 1): The generator polynomial Pn,k(x) satisfies
(1 − x)(1 − xk) Pn,k(x) ≡ x (1 − xc1 )(1 − xc2 ) (mod xn − 1). (3)
(b) Perron Eigenvalue (j = 0): The Wiener row sum λ0 = R(n, k) := ∑n−1 r=0 d(r) equals
R(n, k) =
{
q (kq + k − 1) s = 0,
(q + 1) (kq + s − 1) 1 ≤ s ≤ 2k − 1. (4)
(c) Resonant Modes (j = tm, 1 ≤ t ≤ g − 1): Every resonant mode has constant eigenvalue
λtm
(
D(Ck n) ) = −∆ = − diam(Ck n). (5)
(d) Non-Resonant Modes (1 ≤ j ≤ n − 1, n ∤ kj): With ζ = ζj = eiθj ,
λj
(
D(Ck n) ) = ζ · (1 − ζ c1 )(1 − ζ c2 ) (1 − ζ)(1 − ζ k) = − cos
( (k−1)θj
2
)
− (−1)j cos ( b θj 2 )
2 sin(θj /2) sin(kθj /2) . (6)
Proof. (a) Because d(r) ≥ u if and only if (u − 1)k + 1 ≤ r ≤ n − (u − 1)k − 1, the layer-cake
representation d(r) = ∑∆ u=1 1d(r)≥u gives, in Z[x]/(xn − 1),
Pn,k(x) =
T∑
t=0
n−tk−1∑
r=tk+1
xr,
3

where T = q − 1 if s = 0 and T = q if 1 ≤ s ≤ 2k − 1 (note that for s = 1, the t = q inner range
[kq + 1, kq] is empty, contributing 0). Multiplying by (1 − x) telescopes every inner sum:
(1 − x) Pn,k(x) ≡
T∑
t=0
(
xtk+1 − xn−tk) ≡ T∑
t=0
(
xtk+1 − x−tk) (mod xn − 1).
Multiplying next by (1 − xk) telescopes both geometric sums in t:
(1 − x)(1 − xk) Pn,k(x) ≡ x ( 1 − xk(T +1)) − x−kT ( 1 − xk(T +1))
= x
(
1 − xk(T +1))( 1 − x−(kT +1)) (mod xn − 1).
Using xn ≡ 1, we have −(kT + 1) ≡ n − kT − 1 (mod n). When 1 ≤ s ≤ 2k − 1 (T = q),
k(T + 1) = k(q + 1) = c1 and n − kq − 1 = kq + s − 1 = c2. When s = 0 (T = q − 1),
k(T + 1) = kq = c2 and n − k(q − 1) − 1 = kq + k − 1 = c1. In both cases (3) follows identically.
(b) Partitioning {1, . . . , n − 1} into pairs of k-blocks at distances 1, . . . , ∆ − 1 plus the
antipodal plateau of size n − 1 − 2k(∆ − 1) at distance ∆: for s = 0 (∆ = q), R = 2k (q−1)q 2 +
(2k − 1)q = q(kq + k − 1); for s = 1 (∆ = q), R = 2k q(q+1) 2 = (q + 1)(kq); for 2 ≤ s ≤ 2k − 1
(∆ = q + 1), R = 2k q(q+1) 2 + (s − 1)(q + 1) = (q + 1)(kq + s − 1).
(c) Let ζ = ζtm = e2πit/g (1 ≤ t ≤ g − 1), a nontrivial g-th root of unity. Because g | k,
every full k-block B+ u = {(u − 1)k + 1, . . . , uk} and B− u = {n − uk, . . . , n − (u − 1)k − 1}
(1 ≤ u ≤ ∆ − 1) consists of k/g complete periods of ζ r and therefore satisfies ∑ r∈B± u ζ r = 0. The remaining indices in {0, . . . , n − 1} are {0} (with d(0) = 0) and the antipodal plateau A
(on which d(r) ≡ ∆ is constant). Since ∑n−1 r=0 ζ r = 0, we obtain ∑ r∈A ζ r = −ζ 0 = −1, whence
λtm = ∆ ∑ r∈A ζ r = −∆.
(d) For any non-resonant j, ζ ⁄= 1 and ζ k ⁄= 1, so evaluating (3) at x = ζ and dividing by
(1 − ζ)(1 − ζ k) yields the rational form in (6). To obtain the trigonometric form, verify from (2)
that in all cases 0 ≤ s ≤ 2k − 1, c1 + c2 = n + k − 1 and |c1 − c2| = b. Multiplying numerator
and denominator of ζ(1 − ζ c1 )(1 − ζ c2 )/((1 − ζ)(1 − ζ k)) by ζ −(k+1)/2, the denominator becomes
(ζ −1/2 − ζ 1/2)(ζ −k/2 − ζ k/2) = −4 sin(θj /2) sin(kθj /2), while the numerator becomes
ζ −(k−1)/2 + ζ n+(k−1)/2 − ζ c1−(k−1)/2 − ζ c2−(k−1)/2 = 2 cos
( (k − 1)θj
2
)
− 2(−1)j cos
( b θj
2
)
,
using ζ n = 1 and ζ (c1+c2−(k−1))/2 = ζ n/2 = (−1)j . Cancelling the factor of 2 gives (6).
Theorem 2.3 (Complete Exact Nullity and Nonsingularity Classification of D(Ck n)). For every
k ≥ 1 and n = 2kq+s ≥ 2k+1 (0 ≤ s ≤ 2k−1), let reven := g−1 if 2 | m and reven := ⌊(g−1)/2⌋
if 2 ∤ m.
(a) Half-period singular band s = 0 (n = 2kq): Letting d1 := gcd(kq + k − 1, n),
n0
(
D(Ck n) ) = ( n 2 − 1 − reven ) + 12∤(n/d1) ⌊ d1 2 ⌋ ≥ 1.
(b) Half-period singular band s = 2 (n = 2kq + 2): Letting d∆ := gcd(q + 1, m),
n0
(
D(Ck n) ) = ( n 2 − 1 − reven ) + 12∤(m/d∆) (⌊ g d∆ 2 ⌋ − 12∤d∆ ⌊ g 2 ⌋) ≥ 1.
(c) Generic regime s /∈ {0, 2}:
n0
(
D(Ck n) ) = g ( gcd(q + 1, m) − 1 ) + ( gcd(c2, n) − 1 ) − ( gcd(k(q + 1), c2, n) − 1 ) . (7)
4

(d) Nonsingularity Criterion: D(Ck n) is nonsingular if and only if
s /∈ {0, 2}, gcd(q + 1, m) = 1, and gcd(kq + s − 1, n) = 1. (8)
Proof. Because λ0 = R(n, k) > 0 and every resonant eigenvalue is λtm = −∆ < 0, zeros occur
exclusively among non-resonant modes j ∈ {1, . . . , n − 1} (m ∤ j) where ζ c1 j = 1 or ζ c2 j = 1.
(a) s = 0: Here c2 = n/2, so ζ c2 j = (−1)j = 1 holds for every even non-resonant j. Among
the n 2 − 1 even indices in {1, . . . , n − 1}, the resonant ones j = tm (1 ≤ t ≤ g − 1) are even for all
t if 2 | m and for even t if 2 ∤ m, leaving n 2 −1−reven = kq −1−reven ≥ k(q −1) ≥ 1 (as s = 0 and
n ≥ 2k+1 force q ≥ 2) even non-resonant zeros. For odd j, ζ c1 j = 1 ⇐⇒ n | c1j ⇐⇒ (n/d1) | j.
Since gcd(c1, k) = gcd(kq + k − 1, k) = 1 and g | k, we have gcd(c1, g) = 1, so no root of ζ c1 j = 1
is resonant (n | c1tm =⇒ g | c1t =⇒ g | t); an odd multiple u(n/d1) (1 ≤ u ≤ d1 − 1) exists
iff n/d1 is odd, contributing ⌊d1/2⌋ odd zeros.
(b) s = 2: Here 2 = s ≤ 2k − 1 forces k ≥ 2, and c2 = kq + 1 = n/2, again giving
n
2 − 1 − reven = kq − reven ≥ 2 − 1 = 1 even non-resonant zeros (since g = gcd(2kq + 2, k) | 2, so
reven ≤ 1, and kq ≥ 2). For odd non-resonant j, ζ k(q+1) j = 1 ⇐⇒ m | (q + 1)j ⇐⇒ (m/d∆) | j
with m ∤ j. Writing j = u(m/d∆) (1 ≤ u ≤ gd∆ − 1, d∆ ∤ u), odd solutions exist iff m/d∆ is
odd, in which case there are ⌊gd∆/2⌋ odd values of u, of which ⌊g/2⌋ are multiples of d∆ when
d∆ is odd (and 0 when d∆ is even).
(c)–(d) s /∈ {0, 2}: Here c1 = k(q + 1) and c2 = kq + s − 1. Let Z1 := {1 ≤ j ≤ n − 1 : m ∤
j, n | c1j} and Z2 := {1 ≤ j ≤ n − 1 : m ∤ j, n | c2j}.
• n | k(q +1)j ⇐⇒ m | (q +1)j ⇐⇒ (m/ gcd(q +1, m)) | j. There are g gcd(q +1, m)−1 such
indices in {1, . . . , n − 1}, of which g − 1 are resonant (m | j), so |Z1| = g(gcd(q + 1, m) − 1).
• n | c2j ⇐⇒ (n/ gcd(c2, n)) | j, giving gcd(c2, n) − 1 indices in {1, . . . , n − 1}. Because
gcd(c2, g) = 1 by Lemma 2.1(a), no multiple of m satisfies n | c2j (if n | c2tm, then g |
c2t =⇒ g | t), so ALL of them are non-resonant: |Z2| = gcd(c2, n) − 1.
• j ∈ Z1 ∩ Z2 ⇐⇒ n | gcd(c1, c2)j (automatically non-resonant since j ∈ Z2), so |Z1 ∩ Z2| =
gcd(c1, c2, n) − 1.
Inclusion–exclusion |Z1 ∪ Z2| = |Z1| + |Z2| − |Z1 ∩ Z2| gives (7). Clearly |Z1 ∪ Z2| = 0 ⇐⇒
|Z1| = |Z2| = 0 ⇐⇒ gcd(q + 1, m) = 1 and gcd(c2, n) = 1, proving (8).
Remark 2.4 (Recovery of Cn and C2 n Specializations). At k = 1, s ∈ {0, 1}, g = 1: even C2q
has s = 0 and n0 = q − 1 [8], while odd C2q+1 has s = 1, c2 = q, and gcd(q + 1, 2q + 1) =
gcd(q, 2q + 1) = 1, so every odd cycle is nonsingular. At k = 2, even C2 n falls into s ∈ {0, 2};
C2 4q+3 has s = 3, gcd(q + 1, 4q + 3) = gcd(2q + 2, 4q + 3) = 1 (always nonsingular); and C2 4q+1
has s = 1, gcd(2q, 4q + 1) = 1, and gcd(q + 1, 4q + 1) = gcd(q + 1, 3), giving n0 = 2 ⇐⇒ n ≡ 9
(mod 12)—recovering Theorem 3.1 of [5] in two lines.
3 Universal Cyclotomic Determinant Law, Explicit Circulant
Inverse, and Smith Normal Form
Theorem 3.1 (Universal Cyclotomic Determinant Law of D(Ck n)). For every k ≥ 1 and every
n ≥ 2k + 1,
det
(
D(Ck n) ) =



0 if n0
(
D(Ck n) ) > 0,
(−1)n−1 R(n, k) ∆(n, k)g−1 if n0 ( D(Ck n) ) = 0. (9)
5

10 20 30 40 50
Cycle order n
1
2
3
4
5
6
7
8
9
10
Power k in Ck n
(a) Exact Nonsingularity & Resonance Map of D(Ck n)
Nonsing. g = 1: |det| = R (cyclic SNF)
Nonsing. g ≥ 2: |det| = R Δg − 1
Singular: gcd(q + 1, n/g) > 1 or gcd(c2, n) > 1
Singular: half-period s ∈ {0, 2}
2 3 4 5 6 7
Diameter Δ = q + 1
101
102
103
104
|det(D(Ck n))|/R(n, k) = Δg − 1
(b) Resonant Determinant Factor Δg − 1 at n = k(2q + 1)
k = 3, n = k(2q + 1) (g = 3): Δ2
k = 4, n = k(2q + 1) (g = 4): Δ3
k = 5, n = k(2q + 1) (g = 5): Δ4
k = 6, n = k(2q + 1) (g = 6): Δ5
Figure 1: (a) Exact nonsingularity and resonance phase map of D(Ck n) across 1 ≤ k ≤ 10 and
2k + 1 ≤ n ≤ 50, separating cyclic nonsingular cases (g = 1, blue), resonant nonsingular cases
(g ≥ 2, red), cyclotomic gcd zeros (amber), and the universal half-period singular bands s ∈
{0, 2} (gray). (b) Exponential scaling of the normalized determinant | det(D(Ck n))|/R(n, k) =
∆g−1 along the fully resonant half-shifted families n = k(2q + 1) (g = k).
Proof. If n0 > 0, det(D(Ck n)) = 0 immediately. Suppose n0 = 0, so by Theorem 2.3(d),
s /∈ {0, 2}, gcd(q + 1, m) = 1, and gcd(c2, n) = 1. Factor det(D(Ck n)) = λ0 · (∏g−1 t=1 λtm ) ·(∏
1≤j≤n−1
m∤j
λj
)
:
(1) λ0 = R(n, k), and by Theorem 2.2(c), ∏g−1 t=1 λtm = (−∆)g−1 = (−1)g−1∆g−1.
(2) For the non-resonant product, substitute (6):
∏
1≤j≤n−1
m∤j
λj =

∏
m∤j
ζj



∏
m∤j
1 − ζ k(q+1) j
1 − ζ k j



∏
m∤j
1 − ζ c2 j
1 − ζj

 .
• Since ∏n−1 j=1 ζj = (−1)n−1 and ∏g−1 t=1 ζtm = (−1)g−1, the first factor equals (−1)n−1/(−1)g−1 =
(−1)n−g.
• As j ranges over {1, . . . , n − 1} with m ∤ j, ω := ζ k j runs g times over µm \ {1}. Since
gcd(q + 1, m) = 1, ω ↦→ ωq+1 is a bijection on µm \ {1}, so the second factor equals

 ∏
ω∈µm\{1}
1 − ωq+1
1 − ω


g
= 1g = 1.
• Since gcd(c2, n) = 1, the map ζ ↦→ ζ c2 is a bijection on µn \ {1}. Moreover, by
Lemma 2.1(a), c2 ≡ −1 (mod g), so ζ ↦→ ζ c2 maps the resonant subset µg \ {1} bi-
jectively onto itself (via ζ ↦→ ζ −1). Hence it restricts to a bijection on the non-resonant
complement µn \ µg, making the third factor equal to +1.
Multiplying all factors gives det(D(Ck n)) = (−1)g−1R(n, k) ∆g−1(−1)n−g = (−1)n−1R(n, k) ∆g−1.
Theorem 3.2 (Explicit Circulant Inverse and Universal Smith Normal Form of Nonsingular
D(Ck n)). Let k ≥ 1 and n = 2kq + s ≥ 2k + 1 be such that D(Ck n) is nonsingular (i.e., (8) holds).
6

Choose modular inverses α ∈ {1, . . . , m − 1} with α(q + 1) ≡ 1 (mod m) and β ∈ {1, . . . , n − 1}
with βc2 ≡ 1 (mod n), and define integers
L := α(q + 1) − 1 m ∈ Z, M := c2β − 1 n ∈ Z,
the integer circulant matrix H(S) ∈ Zn×n by
H(S) := Sn−1
(α−1∑
u=0
Suk(q+1)
)(β−1∑
v=0
Svc2
)
, (10)
and the 0/1 coset-sum circulant matrix Cg := ∑m−1 r=0 Srg ∈ Zn×n. Then:
(a) Closed-Form Inverse and Integrality:
D(Ck n)−1 = H(S) + L q + 1 Cg − ( L(c2 + 1) g R(n, k) + αM c2 ) Jn, (11)
and R(n, k) D(Ck n)−1 ∈ Zn×n unconditionally. In particular, when g = 1 (so C1 = Jn),
(11) simplifies to D(Ck n)−1 = H(S) − Rαβ−1 nR Jn.
(b) Universal Smith Normal Form:
SNF
(
D(Ck n) ) = diag ( 1, . . . , 1| {z }
n−g
, ∆, . . . , ∆| {z }
g−1
, R(n, k)
)
, (12)
so Zn/D(Ck n)Zn ∼= (Z/∆Z)g−1 ⊕ Z/R(n, k)Z. In particular, the distance cokernel is cyclic
of order R(n, k) if and only if gcd(n, k) = 1 (since ∆ = 1 occurs only at n = 2k + 1, where
s = 1 and g = 1 by Lemma 2.1(b)).
Proof. (a) Because D := D(Ck n), H(S), Cg, and Jn are all circulant matrices, they are simul-
taneously diagonalized by the Fourier basis {χj }n−1 j=0 (χj = (1, ζj , . . . , ζ n−1 j )T ). Evaluate the
integer circulant DH(S) on every χj :
• Non-resonant j (m ∤ j): Since α(q + 1) ≡ 1 (mod m) and ζ km j = 1, we have ζ k(q+1)α j = ζ k j ;
similarly ζ c2β j = ζj . Summing the two finite geometric series in (10) gives
H(ζj ) = ζ −1 j · 1 − ζ k j
1 − ζ k(q+1) j · 1 − ζj 1 − ζ c2 j = λ−1 j ,
so (DH(S) − In)χj = 0.
• Resonant j = tm (1 ≤ t ≤ g − 1): Here g ≥ 2, so by Lemma 2.1(b) s ⁄= 1, whence s ≥ 3
and ∆ = q + 1. With ζ = ζtm ∈ µg \ {1}, we have ζ k = 1, ζ c2 = ζ −1 (Lemma 2.1(a)), and
β ≡ c−1 2 ≡ −1 (mod g) (as g | n and βc2 ≡ 1 (mod n)). Hence the first sum in (10) equals α,
while the second equals ∑β−1 v=0 ζ −v = 1−ζ−β 1−ζ−1 = 1−ζ 1−ζ−1 = −ζ, yielding H(ζ) = ζ −1 · α · (−ζ) =
−α. By Theorem 2.2(c), λtm = −(q + 1), so
(
DH(S) − In
)
χtm =
(
α(q + 1) − 1
)
χtm = Lm χtm.
• Perron mode j = 0: H(1) = αβ, so (DH(S) − In)1n = (Rαβ − 1)1n.
7

Now Cgχj = mχj if m | j and 0 otherwise, while Jnχj = nδj,0χj . Since R = (q + 1)c2 by (4)
(as s ≥ 1), we have Rαβ − 1 − Lm = α(q + 1)(c2β − 1) = α(q + 1)M n, giving the exact integer
matrix identity
D H(S) = In + L Cg + α(q + 1)M Jn. (13)
Next, compute DCg on every Fourier mode: on non-resonant modes both sides give 0; on
resonant modes (g ≥ 2, ∆ = q + 1) DCgχtm = −(q + 1)mχtm; on j = 0, DCg1n = Rm1n =
−(q+1)m1n +(q+1)(c2 +1)m1n = −(q+1)Cg1n +(q+1) c2+1 g Jn1n (using m = n/g). Notice that
for g = 1 (C1 = Jn), the same formula DC1 = −(q +1)Jn +(q +1)(c2 +1)Jn = (q +1)c2Jn = RJn
holds identically! Thus for all g ≥ 1,
D Cg = −(q + 1) Cg + (q + 1) c2 + 1 g Jn. (14)
Multiplying (14) by D−1 (using D−1Jn = 1 R Jn = 1 (q+1)c2 Jn) gives
D−1Cg = − 1 q + 1 Cg + c2 + 1 g R Jn.
Multiplying (13) by D−1 and substituting this expression for D−1Cg yields (11). Finally, mul-
tiplying (11) by R = (q + 1)c2 gives
R D−1 = R H(S) + c2L Cg −
(
L c2 + 1 g + α(q + 1)M ) Jn ∈ Zn×n,
because g | (c2 + 1) by Lemma 2.1(a). When g = 1, C1 = Jn and L q+1 − L(c2+1) R − αM c2 =
− L+α(q+1)M R = − Rαβ−1 nR .
(b) Let d1 | d2 | · · · | dn be the invariant factors of D(Ck n). Because R D−1 ∈ Zn×n, the
largest invariant factor satisfies dn | R. Conversely, D−11n = 1 R 1n implies dn · 1 R 1n ∈ Zn, so
R | dn, hence dn = R. If g = 1, Theorem 3.1 gives ∏n i=1 di = | det(D)| = R = dn, forcing
d1 = · · · = dn−1 = 1.
Now assume g ≥ 2 (so s ≥ 3 and ∆ = q + 1). Let v0, . . . , vg−1 ∈ {0, 1}n be the indicator
vectors of the g residue classes modulo g, i.e., the g distinct columns of Cg. Because v0, . . . , vg−1
have pairwise disjoint nonempty supports, Vg := spanZ(v0, . . . , vg−1) is a primitive rank-g direct
summand of Zn. By (14) and g | (c2 + 1), every vu satisfies Dvu = −∆vu + ∆ c2+1 g 1n ∈
∆Zn. For any prime power pe | ∆, reducing modulo pe embeds the free (Z/peZ)-module
Vg/peVg ∼= (Z/peZ)g into ker(D mod pe) ⊆ (Z/peZ)n. Writing D = W1 diag(d1, . . . , dn)W2 with
W1, W2 ∈ GLn(Z), we have ker(D mod pe) ∼= ⨁n i=1 pmax(0,e−vp(di))(Z/peZ), so the Fp-subspace
pe−1 ker(D mod pe) has dimension exactly #{i : pe | di}. Since pe−1(Z/peZ)g ∼= Fg p injects into
pe−1 ker(D mod pe), we obtain #{i : pe | di} ≥ g, whence pe | dn−g+1 by divisibility ordering
d1 | · · · | dn. As this holds for every prime power dividing ∆, we conclude ∆ | dn−g+1 | · · · | dn−1.
Comparing the product of invariant factors with Theorem 3.1,
d1 · · · dn−g · dn−g+1| {z }
≥∆
· · · dn−1|{z}
≥∆
· dn|{z}
=R
= | det(D)| = ∆g−1R,
forces d1 = · · · = dn−g = 1 and dn−g+1 = · · · = dn−1 = ∆, proving (12).
Corollary 3.3 (Trigonometric Sign Factorization and Asymptotic Inertia Landscape). For
every k ≥ 1 and n = 2kq + s ≥ 2k + 1, let a1 := k − 1 + b and a2 := k − 1 − b (so {a1, a2} =
{2k − s, s − 2} for 1 ≤ s ≤ 2k − 1, and {2k − 2, 0} for s = 0). Then for every non-resonant
mode j with xj := j/n ∈ (0, 1 2 ),
sgn
(
λj (D(Ck n)) ) =



+ sgn
( sin( a1πxj 2 ) sin( a2πxj 2 )
sin(kπxj )
)
j even,
− sgn
( cos( a1πxj 2 ) cos( a2πxj 2 )
sin(kπxj )
)
j odd.
8

C2 11 C2 13 C3 15 C3 16 C3 21 C4 12 C4 14 C4 20 C5 25 C6 18
0
5
10
15
20
25Number of SNF invariant factors (n total)
[18]
[24]
[32, 24] [27]
[42, 44]
[23, 14]
[21, 18]
[33, 33]
[34, 42]
[25, 22]
Universal Smith Normal Form Decomposition SNF(D(Ck n)) = diag(1n − g, Δg − 1, R(n, k))
Unit factors 1 (n − g) Resonant diameter factors Δ (g − 1) Wiener row-sum factor R(n, k) (1)
Figure 2: Universal Smith Normal Form decomposition SNF(D(Ck n)) =
diag(1n−g, ∆g−1, R(n, k)) across ten nonsingular cycle powers Ck n spanning g = gcd(n, k) ∈
{1, 2, 3, 4, 5, 6}, illustrating cyclic cokernels for g = 1 and the exact g − 1 resonant diameter
factors ∆ for g ≥ 2 (Theorem 3.2).
Consequently, as n → ∞ along any fixed residue class n ≡ s (mod 2k), the positive distance-
inertia fraction n+(D(Ck n))/n converges to an exact rational limit α+(k, s) ∈ Q∩[0, 1] determined
solely by the sign-change intervals of these two piecewise-constant functions on (0, 1 2 ) (Figure 3).
Proof. Immediate from applying the product-to-sum identities cos α−cos β = −2 sin α+β 2 sin α−β 2
(even j) and cos α + cos β = 2 cos α+β 2 cos α−β 2 (odd j) to (6), noting sin(πxj ) > 0 on (0, 1 2 ).
For each fixed (k, s), every zero of sin(kπx) and of any nonzero factor sin( aiπx 2 ) or cos( aiπx 2 ) on
(0, 1 2 ) is a rational point (when s ∈ {0, 2}, a2 = 0 makes all even non-resonant modes vanish
identically and leaves only odd modes; when k = 1, s = 0, a1 = a2 = 0 makes all odd modes neg-
ative, giving α+(1, 0) = 0). Because even and odd modes j/n each have density 1 2 on (0, 1 2 ) and
spectral symmetry λn−j = λj multiplies each subinterval’s contribution by 2 (while the Perron
mode, j = n/2 if even, and at most k − 1 negative resonant modes contribute O(k/n) → 0), the
limiting fraction α+(k, s) equals the sum of the Lebesgue measures of the positive subintervals
of the even-mode and odd-mode sign functions on (0, 1 2 ), hence lies in Q ∩ [0, 1] with O(1/n)
convergence rate.
4 Formal Lean 4.36.0 Verification and Exact Zero-Float Com-
putational Audit
All core arithmetic identities and finite exact-matrix checks supporting Sections 2–3 are backed
by two self-contained artifacts in this deposit:
(1) Strictly Constructive Lean 4.36.0 Core (src/lean/CyclePowerCyclotomic
Core.lean): Compiled standalone (Mathlib-free) under -DwarningAsError=true; ex-
haustive #print axioms checks confirm zero Classical.choice, zero sorryAx, and zero
Lean.ofReduceBool across all four theorems:
• thm1_divisibility_and_coprimality_universal: universal proof for all k, q, s ∈ N
of Lemma 2.1(a)–(b): g | (kq + s), gcd(kq + s − 1, g) = 1, and gcd(2kq + 1, k) = 1;
• thm2_layer_cake_poly_k2_universal: universal entrywise proof for all n ≥ 5 and
0 ≤ r < n of the Z[x]/(xn − 1) coeﬀicient identity (3) at k = 2;
9

10 20 30 40 50
Cycle order n
0.0
0.1
0.2
0.3
0.4
0.5
Positive inertia fraction n + (D(Ck n))/n
(a) C3 n  Positive-Inertia Fraction (n ≡ s (mod 6))
s = 0
s = 1
s = 2
s = 3
s = 4
s = 5
10 20 30 40 50 60 70
Cycle order n
0.0
0.1
0.2
0.3
0.4
0.5
Positive inertia fraction n + (D(Ck n))/n
(b) C4 n  Positive-Inertia Fraction (n ≡ s (mod 8))
s = 0
s = 1
s = 2
s = 3
s = 4
s = 5
s = 6
s = 7
Figure 3: Exact positive distance-inertia fraction n+(D(Ck n))/n across all residue classes s =
n mod 2k for (a) C3 n (2k = 6) and (b) C4 n (2k = 8), illustrating the convergence along each
residue class to the exact rational limit α+(k, s) predicted by Corollary 3.3.
• thm3_half_period_rowsum_and_integrality: universal proof of 2(kq + 1) = 2kq + 2,
both row-sum identities (4) (s ≥ 1 and s = 0), and the divisibility g((q + 1)c2) |
((q + 1)c2)(L(c2 + 1) + gα(q + 1)M ) ensuring R D−1 ∈ Zn×n;
• thm4_exact_poly_and_inverse_certificates: kernel-decided (0 axioms) verifica-
tion of the layer-cake identity (3) across k ∈ {3, 4, 5, 6} and of the scaled closed-
form circulant inverse D(Ck n)(R D(Ck n)−1) = R In across g ∈ {1, 2, 3, 4, 6} ((n, k) ∈
{(7, 2), (9, 3), (12, 4), (14, 4), (15, 3), (15, 6), (18, 6)}).
Scope note: The general-k layer-cake telescoping (Theorem 2.2), root-of-unity bijections
(Theorem 3.1), and prime-power module-kernel SNF argument (Theorem 3.2(b)) are proved
analytically in Sections 2–3; the Lean module formally certifies the universal divisibil-
ity/coprimality, k = 2 polynomial coeﬀicients, row-sum/integrality identities, and finite
inverse checks.
(2) Zero-Float Exact-Rational Python Suite (src/python/verify_cycle_powers_
cyclotomic_det_snf.py): Self-audited via Python’s ast module (AST_FLOATS=0,
AST_DIVS=0), writing data/f75_exact_verification.json (Table 1):
• Suite 1 (490 checks): Exact coeﬀicientwise verification of (3) in Z[x]/(xn − 1) and (4)
across all 1 ≤ k ≤ 10 and 2k + 1 ≤ n ≤ 60;
• Suite 2 (132 checks, 72 nonsingular): Exact integer Bareiss determinant det(D(Ck n))
and exact Q-rational Sylvester inertia (n+, n0, n−) across 1 ≤ k ≤ 6, 2k + 1 ≤ n ≤
min(34, 2k + 22), confirming Theorems 2.3 and 3.1 with zero discrepancies;
• Suite 3 (78 checks): Exact rational verification of the closed-form inverse (11) and
integrality R D(Ck n)−1 ∈ Zn×n across all nonsingular (k, n) with 1 ≤ k ≤ 6, 2k + 1 ≤
n ≤ 2k + 24;
• Suite 4 (57 checks): Exact integer Smith Normal Form computation over Z for every
nonsingular D(Ck n) with 1 ≤ k ≤ 6 and n ≤ 26, matching (12) on every single instance.
5 Open Problems
OP1. Closed-Form Rational Formula for α+(k, s): Derive a direct closed-form algebraic
expression for the limiting positive-inertia density α+(k, s) ∈ Q of Corollary 3.3 as a
10

Table 1: Selected exact zero-float certificates from data/f75_exact_verification.json
(AST_FLOATS=0, AST_DIVS=0), verifying Theorems 2.3, 3.1, and 3.2 across resonant and non-
resonant cycle powers Ck n.
k n g ∆ R(n, k) (n+, n0, n−) det(D(C k n)) Non-unit SNF
2 7 1 2 8 (3, 0, 4) +8 [8]
2 9 1 2 12 (1, 2, 6) 0 singular (n0 = 2)
2 11 1 3 18 (5, 0, 6) +18 [18]
2 13 1 3 24 (3, 0, 10) +24 [24]
3 9 3 2 10 (3, 0, 6) +40 [2, 2, 10]
3 15 3 3 24 (5, 0, 10) +216 [3, 3, 24]
3 16 1 3 27 (7, 0, 9) −27 [27]
3 21 3 4 44 (7, 0, 14) +704 [4, 4, 44]
3 25 1 4 60 (3, 4, 18) 0 singular (n0 = 4)
4 12 4 2 14 (3, 0, 9) −112 [2, 2, 2, 14]
4 14 2 2 18 (3, 0, 11) −36 [2, 18]
4 15 1 2 20 (3, 4, 8) 0 singular (n0 = 4)
4 20 4 3 33 (5, 0, 15) −891 [3, 3, 3, 33]
5 25 5 3 42 (7, 0, 18) +3402 [3, 3, 3, 3, 42]
6 15 3 2 16 (5, 0, 10) +64 [2, 2, 16]
6 18 6 2 22 (5, 0, 13) −704 [2, 2, 2, 2, 2, 22]
function of (k, s) (extending the exact k = 2 values α+(2, 0) = α+(2, 2) = 0, α+(2, 1) = 1 6 ,
α+(2, 3) = 1 2 ).
OP2. Smith Normal Form of Singular D(Ck n) and Higher k-Paths D(P k n ): Determine
the exact Smith Normal Form of the rank-deficient matrices D(Ck n) (especially along the
half-period bands s ∈ {0, 2}) and extend the SNF collapse theorem of [5] from P 2 n to
higher path powers P k n (k ≥ 3).
Data Availability and Reproducibility Statement
All formal proofs (src/lean/CyclePowerCyclotomicCore.lean), zero-float verification
code (src/python/verify_cycle_powers_cyclotomic_det_snf.py), exact certificate data
(data/f75_exact_verification.json), and figure-generation code (src/python/generate_
figures.py) are archived verbatim inside AIRR Record ARR-2026-6W42AS89H394BBK8 under
open licenses (CC-BY-4.0 for manuscript, CC0-1.0 for data, MIT for software).
References
[1] Abdollah Alhevaz, Maryam Baghipur, Hilal A. Ganie, and Kinkar Ch. Das. On the gener-
alized distance eigenvalues of graphs. Matematički Vesnik, 76(1–2):29–42, 2024.
[2] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[3] Fouzul Atik and Pratima Panigrahi. Graphs with few distinct distance eigenvalues irrespec-
tive of the diameters. The Electronic Journal of Linear Algebra, 29:27–40, 2015.
[4] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer,
New York, 2012.
11

[5] Lluis Eriksson. Exact graham–lovász inverse, smith normal form collapse, and mod-4/mod-
12 circulant inertia dichotomy for distance matrices of 2-paths p2 n and cycle squares c2 n.
AIRR Research Registry, Record ARR-2026-5Q81NFMHXH8CY991 (v1), 2026.
[6] R. L. Graham and L. Lovász. Distance matrix polynomials of trees. Advances in Mathe-
matics, 29(1):60–88, 1978.
[7] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. The Bell
System Technical Journal, 50(8):2495–2519, 1971.
[8] Ante Graovac, Gani Jashari, and Mate Strunje. On the distance spectrum of a cycle. Aplikace
matematiky, 30(4):286–290, 1985.
[9] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
12
