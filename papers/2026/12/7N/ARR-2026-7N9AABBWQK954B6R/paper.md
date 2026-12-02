# Quantum Inertia Bounds on Graph Powers: Exact Magnetic Tightness on Cycle Squares, Breaking the Hypercube Gaussian Barrier, and Cotangent Spectra of Cross-Polytope Powers

- **AIRR ID:** `ARR-2026-7N9AABBWQK954B6R` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Abiad, van de Berg, and Mattheus (arXiv:2611.24865, November 2026) demonstrated fundamental limitations of classical Cvetkovic and polynomial-based inertia bounds (Abiad, Coutinho, and Fiol, Discrete Math. 342 (2019), 2875-2885) on graph powers G^k, highlighting obstructions from continuous limiting spectral distributions. Extending the polynomial inertia framework to F-unitary gain adjacency operators across R, C, and H, we prove: (1) universal validity of the quaternionic polynomial inertia bound alpha_k(G) <= iota_k(G,omega;p) for all omega in Omega_H(G) and deg p <= k, and exact tightness in^C(C_n^2) = in^H(C_n^2) = floor(n/3) = alpha_2(C_n) for every n >= 5 via the universal magnetic phase theta_n = pi/3 + pi/(6n); (2) on the d-dimensional hypercube Q_d, the exact unsigned degree-2 Gaussian limit lim_{d->inf} iota_2^u(Q_d)/2^d = 2(1 - Phi(1)) approx 0.31731, strictly broken for all large d by Huang's Clifford-signed product Q_{d-1}^H box K_2 with p(x) = x^2 + 2x giving iota_2^R(Q_d) <= 2^{d-2} = 0.25*2^d (for all d >= 3, improving Q_4: 5->4, Q_8: 74->56, Q_12: 1093->928); and (3) on cross-polytope powers (C_{2r})^{r-1} = K_r[2] (r >= 3, unsigned bound r + 1), explicit real symmetric representations Phi_R(H_r^trans) with exact cotangent spectrum lambda_k = -1 - cot((4k+3)pi/(4r)) (multiplicity 2), proving in^R(K_r[2]) <= 2*floor((r+3)/4) (exact tightness 2 on C_6^2 and Q_3^2, halving r + 1 asymptotically), verified in constructive Lean 4.36.0 and zero-float exact rational Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Quantum Inertia Bounds on Graph Powers: Exact
Magnetic Tightness on Cycle Squares, Breaking the
Hypercube Gaussian Barrier, and Cotangent Spectra
of Cross-Polytope Powers
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
Abstract
Abiad, van de Berg, and Mattheus (arXiv:2611.24865, November 2026) recently demon-
strated fundamental limitations of classical Cvetković and polynomial-based inertia bounds
(Abiad, Coutinho, and Fiol, Discrete Math. 342 (2019), 2875–2885) when applied to graph
powers Gk, highlighting the obstruction posed by continuous limiting spectral distributions.
We extend the polynomial inertia framework to F-unitary (quantum) gain adjacency oper-
ators A(G,ω) across the normed division algebras F ∈ {R, C, H} and establish three exact
breakthroughs overcoming unsigned inertia barriers on graph powers. First, we prove the
universal validity of the quaternionic polynomial inertia bound αk(G) ≤ ιk(G,ω; p) for all
ω ∈ ΩH(G) and real polynomials deg p ≤ k, and prove that a single explicit complex magnetic
ﬂux θn = π 3 + π 6n achieves exact tightness inC(C 2 n) = inH(C 2 n) = ⌊n/3⌋ = α2(Cn) on every
cycle square C 2 n (n ≥ 5), eliminating the unsigned spectral-zero excess at x ∈ {±π/3,π}. Sec-
ond, on the d-dimensional hypercube Qd, we determine the exact unsigned degree-2 polyno-
mial inertia limit limd→∞ ιu 2 (Qd)/2d = 2(1 − Φ(1)) ≈ 0.31731 (via a three-line log-derivative
uniqueness proof ψ′(u) = −(u − 1)2/(2u2) < 0), and prove that Huang’s Cliﬀord-signed
product QH d−1□K2 with p(x) = x2 + 2x − d strictly breaks below this Gaussian barrier for
all suﬃciently large d, achieving ιR 2 (Qd) ≤ 2d−2 = 0.25 · 2d for every d ≥ 3 (and explicitly
improving Q4 : 5 → 4, Q8 : 74 → 56, Q12 : 1093 → 928). Third, on cross-polytope graph
powers (C2r )r−1 = Kr [2] (r ≥ 3, α = 2, unsigned inertia bound r + 1), we construct ex-
plicit real symmetric representations ΦR(H trans r ) with exact closed-form cotangent spectrum
λk = −1 − cot
(
(4k + 3)π/(4r)
)
(each of multiplicity 2), proving inR(Kr [2]) ≤ 2⌊(r + 3)/4⌋
(exact tightness 2 on C 2 6 and Q2 3 = K4[2], cutting r + 1 in half asymptotically). All integer
counting theorems, ﬁnite matrix certiﬁcates, and exact Sturm inertia audits are veriﬁed in
standalone constructive Lean 4.36.0 and zero-ﬂoat exact rational Python.
Keywords: graph powers, k-independence number, inertia bound, polynomial inertia bound,
magnetic graphs, hypercube, Huang signing, Lean 4 formal veriﬁcation.
MSC 2020: 05C50, 05C22, 05C69, 15B33, 60F05.
1 Introduction and Main Results
For a simple ﬁnite graph G = (V,E) on n = |V | vertices and an integer k ≥ 1, the k-th graph
power Gk has vertex set V and an edge between distinct vertices u,v whenever their shortest-
path distance in G satisﬁes 1 ≤ dG(u,v) ≤ k. Its independence number αk(G) := α(Gk) is
the k-independence number of G, central to coding theory, distance-regular graphs, and zero-
error quantum information. Cvetković’s classical inertia bound asserts α(H) ≤ inu(H) :=
min(n≥0(A(H)), n≤0(A(H))) for any graph H. To bound αk(G) directly from the spectrum
1
AIRR.SCIENCE  ·  ARR-2026-7N9AABBWQK954B6R v1  [math.CO]  1 Dec 2026

of G, Abiad, Coutinho, and Fiol [1] introduced the polynomial inertia bound: for any real
polynomial p ∈ R[x] of degree at most k, setting w(p) := minu∈V p(A(G))u,u and W (p) :=
maxu∈V p(A(G))u,u, one has
αk(G) ≤ min
(
|{i : p(λi(A(G))) ≥ w(p)}|, |{i : p(λi(A(G))) ≤ W (p)}|
)
. (1)
Recently, Abiad, van de Berg, and Mattheus [2] investigated the fundamental limitations of both
classical inertia bounds on Gk and polynomial inertia bounds (1), showing in particular that
continuous limiting spectral distributions obstruct sharp unsigned polynomial inertia bounds
on graph powers.
Motivated by signed graphs [6], Hermitian adjacency matrices [4], weighted/unitary inertia
bounds [3], Huang’s signed hypercube proof of the Sensitivity Conjecture [5], and quaternionic
matrix spectral theory [7], we ask: how much sharper do graph-power inertia bounds become
when the underlying adjacency operator carries F-unitary edge gains over F ∈ {R, C, H}?
Deﬁnition 1.1 (F-Unitary Inertia and Polynomial Inertia Bounds). Let ⃗E(G) = {(u,v) ∈ V 2 :
{u,v} ∈ E} and S(F) = {q ∈ F : |q| = 1} for F ∈ {R, C, H}. Deﬁne the compact space of
Hermitian F-unitary gain assignments
ΩF(G) :=
{
ω : ⃗E(G) → S(F) : ω(v,u) =ω(u,v) for all (u,v) ∈ ⃗E(G) } .
For ω ∈ ΩF(G), let A(G,ω) ∈ Fn×n have entries ω(u,v) on edges and 0 elsewhere. Writing a
quaternionic Hermitian matrix H = A + Bj ∈ Hn×n (A,B ∈ Cn×n), its 2n × 2n complex adjoint
matrix χC(H) =
( A B
−B A
)
(where the bottom blocks are the entrywise complex conjugates −B
and A) is complex Hermitian, and the n real right eigenvalues λ1(H) ≥ · · · ≥ λn(H) appear in
spec(χC(H)) with doubled multiplicity [7, Section 4 and Corollary 6.2]. We deﬁne:
(i) the F-unitary Cvetković inertia bound on a graph H:
inF(H) := min
ω∈ΩF(H)
min
(
n≥0(A(H,ω)), n≤0(A(H,ω))
)
;
(ii) the F-unitary degree-k polynomial inertia bound on G: for p ∈ R[x] with deg p ≤ k, letting
w(p,ω) := minu∈V p(A(G,ω))u,u and W (p,ω) := maxu∈V p(A(G,ω))u,u,
ιk(G,ω; p) := min
(
|{i : p(λi(A(G,ω))) ≥ w(p,ω)}|, |{i : p(λi(A(G,ω))) ≤ W (p,ω)}|
)
,
and ιF k (G) := inf ω∈ΩF(G), deg p≤k ιk(G,ω; p) (with unsigned optimum ιu k(G) at ω ≡ 1).
Our three main theorems prove that unitary gains break classical unsigned inertia barri-
ers across three canonical graph-power families: cycle squares C2 n, hypercubes Qd, and cross-
polytope powers (C2r)r−1 = Kr[2].
Theorem 1.1 (Quaternionic Polynomial Inertia Bound and Magnetic C2 n Tightness).
(a) Universal quaternionic validity: For every ﬁnite graph G, integer k ≥ 1, gain ω ∈
ΩH(G), and real polynomial p ∈ R[x] with deg p ≤ k, every diagonal entry of p(A(G,ω)) is
real and
αk(G) = α(Gk) ≤ ιk(G,ω; p).
In particular, αk(G) ≤ ιH k (G) ≤ ιC k (G) ≤ ιR k (G) ≤ ιu k(G) and
α(Gk) ≤ inH(Gk) ≤ inC(Gk) ≤ inR(Gk) ≤ inu(Gk).
2

(b) Exact magnetic tightness on all cycle squares C2 n (n ≥ 5): On C2 n (α2(Cn) = ⌊n/3⌋),
the unsigned inertia bound fails strictly for all n ≡ 0, 2 (mod 6) (hitting inu(C2 6m) = 2m +
2 = α2 + 2 and inu(C2 6m+2) = 2m + 2 = α2 + 2) and for all n ≡ 1, 4 (mod 6). By
contrast, assigning the path-consistent complex magnetic gain ωθn (j,j + 1) = eiθn and
ωθn (j,j + 2) = e2iθn with universal phase
θn := π 3 + π 6n
achieves exact tightness for every integer n ≥ 5:
inC(C2 n) = inH(C2 n) =
⌊n
3
⌋
= α2(Cn).
Over R, the anti-periodic real signing (θ = π/n) already achieves exact tightness inR(C2 n) =
⌊n/3⌋ for all n ≡ 0, 2 (mod 6) (e.g., C2 8 : 4 → 2 and C2 12 : 6 → 4).
Theorem 1.2 (Hypercube Gaussian Barrier and Cliﬀord–Huang Signed Breakdown). Let Qd
be the d-dimensional hypercube (n = 2d, d-regular) and let Φ(t) = (2π)−1/2 ∫ t −∞ e−s2/2 ds be the
standard normal CDF.
(a) Exact unsigned degree-2 Gaussian barrier:
lim
d→∞
ιu 2 (Qd)
2d = 2
(
1 − Φ(1)
)
≈ 0.3173105.
(b) Cliﬀord–Huang signed breakthrough for every d ≥ 3: Let Hd−1 = A(Qd−1,σH ) ∈
ΩR(Qd−1) be Huang’s real signed adjacency matrix [5] obeying H 2 d−1 = (d − 1)I2d−1 , and
deﬁne the real signed d-cube Ad := Hd−1 ⊗I2 +I2d−1 ⊗A(K2) on Qd ∼= Qd−1□K2. Evaluating
p(x) = x2 + 2x yields diagonal entries p(Ad)u,u = d and exact non-negative count 2d−2,
proving
ιR 2 (Qd) ≤ 2d−2 = 0.25 · 2d (∀ d ≥ 3).
Thus real signings strictly break below the unsigned Gaussian barrier 2(1 − Φ(1)) ≈ 0.31731
by a permanent constant factor (> 21% reduction) for all suﬃciently large d, and explicitly
improve ﬁnite benchmarks including Q4 (5 → 4), Q7 (30 → 28), Q8 (74 → 56 via Q5□QH 3 ),
and Q12 (1093 → 928).
Theorem 1.3 (Cotangent Spectrum and Factor-of-2 Real Improvement on Cross-Polytope
Powers). For every integer r ≥ 3, the (r − 1)-th power of the even cycle C2r is the r-dimensional
cross-polytope Kr[2] = (C2r)r−1 on n = 2r vertices with α(Kr[2]) = 2 and unsigned Cvetković
inertia bound inu(Kr[2]) = r + 1. Deﬁne the r × r Gaussian-integer Hermitian transitive-
tournament matrix H trans r = (Jr − Ir) + iT trans r (entries 1 + i for a<b and 1 − i for a>b), and
let ΦR(H trans r ) ∈ {±1, 0}2r×2r be its real symmetric representation replacing each (a,b)-entry
x + iy by the 2 × 2 block
( x −y
y x
)
. Then:
(a) ΦR(H trans r ) ∈ ΩR(Kr[2]) has exact eigenvalues (each with multiplicity 2)
λk = −1 − cot
( (4k + 3)π
4r
)
, k = 0, 1,...,r − 1.
(b) Its non-negative inertia equals 2⌊(r + 3)/4⌋ for every r ≥ 3, proving
inR( (C2r)r−1) = inR(Kr[2]) ≤ 2 ⌊r + 3 4 ⌋ < r + 1 = inu(Kr[2]).
In particular, real signings achieve exact tightness inR(C2 6 ) = 2 (vs. 4 unsigned) and
inR(Q2 3) = inR(K4[2]) = 2 (vs. 5 unsigned), and improve the unsigned bound by an asymp-
totic factor of 2 as r → ∞.
3

Figure 1: (a) Normalized unsigned degree-2 polynomial inertia bound ιu 2 (Qd)/2d converging to
2(1 − Φ(1)) ≈ 0.3173 versus the Cliﬀord–Huang real signed ceiling 2d−2/2d = 0.25 (∀ d ≥ 3) and
Q5□QH 3 at d = 8 (56/256 = 0.2188). (b) Uniqueness of the unsigned Gaussian tail minimum at
t = 1 (b = 0).
2 Quaternionic Polynomial Inertia and Magnetic C 2 n Tightness
(Proof of Theorem 1.1)
Proof of Theorem 1.1. Part (a). Let ω ∈ ΩH(G) and p(x) = ∑k r=0 crxr ∈ R[x]. Because
A := A(G,ω) is quaternionic Hermitian and every cr ∈ R, the matrix M := p(A) is quaternionic
Hermitian; in particular, every diagonal entry Mu,u is real, and χC(M ) = p(χC(A)) (since χC
is an R-algebra homomorphism [7, Section 4]). Let S ⊂ V be a k-independent set of size
s := αk(G), so dG(u,v) > k for all distinct u,v ∈ S. Because (Ar)u,v sums gain products over
walks of length r from u to v, (Ar)u,v = 0 for all 0 ≤ r ≤ k and distinct u,v ∈ S. Hence the
principal submatrix M [S] is real diagonal with entries Mu,u ∈ [w(p,ω),W (p,ω)] (u ∈ S).
Passing to the 2n × 2n complex Hermitian matrix χC(M ), the 2s × 2s principal submatrix
corresponding to S is real diagonal with entries {M (2) u,u : u ∈ S}, all at least w(p,ω) and at most
W (p,ω). By standard complex Cauchy interlacing applied to χC(M ) (whose eigenvalues are
{p(λi(A))(2)}n i=1 by [7, Corollary 6.2]),
2s ≤ |{j ∈ {1,..., 2n} : λj (χC(M )) ≥ w(p,ω)}| = 2 |{i : p(λi(A)) ≥ w(p,ω)}|,
and analogously 2s ≤ 2 |{i : p(λi(A)) ≤ W (p,ω)}|. Dividing by 2 yields αk(G) ≤ ιk(G,ω; p).
Applying this to Gk with p(x) = x (zero diagonal) gives α(Gk) ≤ inH(Gk).
Part (b). On C2 n (n ≥ 5), vertex j ∈ Z/nZ is adjacent to j ± 1 and j ± 2. Assigning
ωθ(j,j + 1) = eiθ and ωθ(j,j + 2) = e2iθ makes A(C2 n,ωθ) a complex Hermitian circulant matrix
diagonalized by the Fourier vectors vj = (e2πijr/n)n−1 r=0 (j = 0,...,n − 1), with exact eigenvalues
λj (θ) = 2 cos xj + 2 cos(2xj ) = 2(2 cos xj − 1)(cos xj + 1), xj := 2πj n + θ.
For x ∈ [−π,π), one has 2(2 cos x − 1)(cos x + 1) ≥ 0 if and only if x ∈ [− π 3 , π 3 ] ∪ {π} (strictly
positive on (− π 3 , π 3 ), vanishing at {± π 3 ,π}, and strictly negative elsewhere).
For θ = 0 (unsigned C2 n), xj = 2πj/n (mod 2π) hits 0, hits π whenever 2 | n, and hits ±π/3
whenever 3 | n. Counting j ∈ [−n/6,n/6] plus the extra hit at j = n/2 (when n is even) gives:
• n = 6m: 2m + 1 points in [−m,m] plus j = 3m (π), giving n≥0 = 2m + 2 = ⌊n/3⌋ + 2
(while n≤0 = 4m + 1 > 2m + 2 for m ≥ 1);
• n = 6m+ 2: 2m+ 1 points in [−m,m] plus j = 3m+ 1 (π), giving n≥0 = 2m+ 2 = ⌊n/3⌋+ 2;
4

Figure 2: (a) Exact magnetic spectrum f2(x) = 2(2 cos x − 1)(cos x + 1) on C2 12: unsigned
eigenvalues hit ±π/3 and π (n≥0 = 6), whereas θ12 = π 3 + π 72 avoids all boundary zeros and
achieves exact tightness n≥0 = 4 = α2(C12). (b) Real signed factor-of-2 improvement 2⌊(r +
3)/4⌋ vs. r + 1 on Kr[2] = (C2r)r−1.
• n = 6m + 1 (m ≥ 1): 2m + 1 points in [−m,m], giving n≥0 = 2m + 1 = ⌊n/3⌋ + 1;
• n = 6m + 4 (m ≥ 1): 2m + 1 points in [−m,m] plus j = 3m + 2 (π), giving n≥0 = 2m + 2 =
⌊n/3⌋ + 1.
Now set θn := π 3 + π 6n . A residue class xj = 2πj n + π 3 + π 6n lies in [− π 3 , π 3 ] (mod 2π) if and
only if there is a representative j ∈ Z with
− π 3 ≤ 2πj n + π 3 + π 6n ≤ π 3 ⇐⇒ − 2n 3 − 1 12 ≤ 2j ≤ − 1 12 ⇐⇒ −4n − 1 ≤ 12j ≤ −1.
Writing n = 3q + r with q = ⌊n/3⌋ and r ∈ {0, 1, 2}, we have −4n − 1 = −12q − (4r + 1) with
4r + 1 ∈ {1, 5, 9} ⊂ [1, 11], so −4n − 1 ≤ 12j ≤ −1 holds if and only if j ∈ {−q, −q + 1,..., −1}
— precisely q = ⌊n/3⌋ distinct indices modulo n (since q < n). Moreover, xj ≡ π (mod 2π)
would require
2j
n + 1 3 + 1 6n = 1 + 2m ⇐⇒ 4n = 12j + 1 − 12nm (m ∈ Z),
which is impossible modulo 2 because the left-hand side is even and the right-hand side is odd.
Hence n≥0(A(C2 n,ωθn )) = ⌊n/3⌋ = α2(Cn), proving inC(C2 n) = inH(C2 n) = ⌊n/3⌋.
Finally, over R, ﬂipping the sign of every edge crossing the cut between {0, 1} and {n −
2,n − 1} is diagonally equivalent (via diag(eiπr/n)n−1 r=0 ) to ωπ/n (θ = π/n, xj = (2j+1)π n ). When
n = 6m or n = 6m + 2, n is even so (2j + 1)/n ̸= 1 (missing π), and (2j + 1)/n ∈ [− 1 3 , 1 3 ] holds
iﬀ |2j + 1| ≤ 2m (for n = 6m) or |2j + 1| ≤ 2m + 2 3 (for n = 6m + 2); since 2j + 1 is odd
and 2m is even, both conditions select the exact 2m integers j ∈ {−m,...,m − 1}, giving exact
tightness inR(C2 n) = 2m = ⌊n/3⌋.
3 Hypercube Gaussian Barrier and Cliﬀord–Huang Breakdown
(Proof of Theorem 1.2)
Proof of Theorem 1.2. Part (a). For the d-dimensional hypercube Qd (d-regular), every degree-
2 real polynomial p(x) = ax2 +bx+c with a ̸= 0 reduces (by rescaling a = 1, absorbing c into the
threshold, and noting p(A(Qd))u,u = d + c) to qb(x) := x2 + bx − d, while degree-1 polynomials
bx + c give n≥0 = n≤0 ≥ 2d−1 by spectral symmetry of bipartite Qd. The roots of qb(x) = 0
5

are r+(b) = t
√
d and r−(b) = −t−1√ d where t = ( −b + (b2 + 4d)1/2) /(2 √ d) ∈ (0, ∞) ranges
bijectively over (0, ∞) as b ∈ R.
Let Xd = d − 2Bd where Bd ∼ Bin(d, 1/2) represents the uniform spectral measure of Qd
(since eigenvalue d − 2j has multiplicity
(d
j
)
). Because qb(x) < 0 ⇐⇒ x ∈ (−t−1√ d, t √ d)
and Zd := Xd/
√
d has mean 0, variance 1, and third absolute moment O(1) per summand, the
uniform Berry–Esseen theorem yields a universal constant C > 0 such that for all t> 0 and all
d ≥ 1, ⏐⏐⏐⏐ |{i : qb(λi) < 0}| 2d − ( Φ(t) − Φ(−t−1) )⏐⏐⏐⏐ ≤ C√ d .
Similarly, |{i : qb(λi) ≤ 0}|/2d = Φ(t) − Φ(−t−1) + O(d−1/2) uniformly in t > 0. Deﬁne
g(t) := Φ(t) − Φ(−t−1) = Φ(t) + Φ(t−1) − 1 for t ∈ (0, ∞). Diﬀerentiating gives
g′(t) = 1√ 2π ( e−t2/2 − 1 t2 e−1/(2t2) ) .
Setting u := t2 > 0, the log-ratio ψ(u) := log ( t2e−t2/2/e−1/(2t2)) = log u − u 2 + 1 2u satisﬁes
ψ(1) = 0 and
ψ′(u) = 1 u − 1 2 − 1 2u2 = − (u − 1)2 2u2 < 0 (∀ u ̸= 1).
Hence ψ(u) > 0 (g′(t) > 0) on (0, 1) and ψ(u) < 0 (g′(t) < 0) on (1, ∞). Thus g(t) increases
strictly from 1 2 to g(1) = 2Φ(1)−1 on (0, 1] and decreases strictly back to 1 2 on [1, ∞). Therefore
min(1 − g(t),g(t)) = 1 − g(t) for all t > 0, minimized uniquely at t = 1 (b = 0) with value
1 − g(1) = 2(1 − Φ(1)). By uniform Berry–Esseen convergence over t ∈ (0, ∞),
lim
d→∞
ιu 2 (Qd)
2d = 1 − sup t>0 g(t) = 2
(
1 − Φ(1)
)
≈ 0.3173105.
Part (b). Let Hd−1 ∈ ΩR(Qd−1) be Huang’s inductively deﬁned real signed adjacency
matrix [5] (H1 = ( 0 1 1 0 ), Hm = ( Hm−1 I I −Hm−1 ) ), which satisﬁes H 2 d−1 = (d − 1)I2d−1 and
tr(Hd−1) = 0, hence has eigenvalues +
√
d − 1 and −
√
d − 1, each of multiplicity 2d−2. Form-
ing the Cartesian product Qd ∼= Qd−1□K2 with unsigned matching edges gives the real signed
adjacency matrix
Ad := Hd−1 ⊗ I2 + I2d−1 ⊗
(
0 1
1 0
)
∈ ΩR(Qd),
whose spectrum consists of the four eigenvalues ±
√
d − 1 ± 1, each of multiplicity 2d−2. Because
Ad is a real signing of d-regular Qd, (A2 d + 2Ad)u,u = d for every vertex u, so w(p,σ) =
W (p,σ) = d for p(x) = x2 + 2x. Evaluating q(x) := x2 + 2x − d on the four branches for d ≥ 3
(s :=
√
d − 1 ≥
√
2):
q(s + 1) = (d − 1 + 2s + 1) + (2s + 2) − d = 4s + 2 > 0,
q(s − 1) = (d − 1 − 2s + 1) + (2s − 2) − d = −2 < 0,
q(−s + 1) = (d − 1 − 2s + 1) + (−2s + 2) − d = 2 − 4s< 0 (since 16(d − 1) ≥ 32 > 4),
q(−s − 1) = (d − 1 + 2s + 1) + (−2s − 2) − d = −2 < 0.
Hence exactly one of the four branches is non-negative, giving ι2(Qd,σ; x2+2x) = 2d−2 = 0.25·2d.
Finally, for d = 8, replacing Q8 = Q5□Q3 by A(Q5)⊗I8 +I32 ⊗H3 yields eigenvalues (5−2j)±
√
3
with multiplicities 4
(5
j
)
, and qb(x) = x2 +bx−8 achieves 56 < 74 = ιu 2 (Q8) (and similarly Q5□QH 2
at d = 7 gives 28 < 30, and Q10□QH 2 at d = 12 gives 928 < 1093).
6

Figure 3: Exact cotangent spectrum λk = −1 − cot
(
(4k + 3)π/(4r)
)
(k = 0, 1, 2, 3, each of
multiplicity 2) of ΦR(H trans 4 ) on Q2 3 = K4[2], showing six strictly negative eigenvalues and two
positive eigenvalues (inR(Q2 3) = 2 = α(Q2 3), improving unsigned 5).
4 Cotangent Spectra of Cross-Polytope Powers (Proof of The-
orem 1.3)
Proof of Theorem 1.3. In the even cycle C2r, opposite vertices {a,a + r} lie at distance r,
whereas every other pair of distinct vertices lies at distance at most r−1; hence (C2r)r−1 ∼= Kr[2]
(the r-dimensional cross-polytope, whose complement is rK2, so α(Kr[2]) = 2). Unsigned
A(Kr[2]) = (Jr − Ir) ⊗ J2 has eigenvalues 2(r − 1) (mult 1), −2 (mult r − 1), and 0 (mult r),
giving inu(Kr[2]) = min(1 + r, 2r − 1) = r + 1.
Part (a). Write H trans r = X + iY ∈ Z[i]r×r where X = Jr − Ir (symmetric) and Y = T trans r
(skew-symmetric, Yab = +1 for a<b, −1 for a>b). Replacing each entry x + iy by the 2 × 2
real block
( x −y
y x
)
yields a 2r × 2r real matrix ΦR(H trans r ) that is:
• symmetric, since
( xba −yba
yba xba
)
=
( xab yab
−yab xab
)
=
( xab −yab
yab xab
)T ;
• supported on Kr[2] with entries in {±1}, since diagonal 2 × 2 blocks vanish and oﬀ-diagonal
blocks are
( 1 −1
1 1
)
(a<b) or
( 1 1
−1 1
)
(a>b);
• spectrally doubled: spec(ΦR(H trans r )) = spec(H trans r ) ∪ spec(H trans r ) via unitary similarity to
diag(H trans r ,H transr ).
To compute spec(H trans r ) explicitly, let ξk := ei(4k+3)π/(2r) (k = 0,...,r − 1), which are the r
distinct roots of ξr = −i = (1 − i)/(1 + i), and set vk := (1,ξk,ξ2 k ,...,ξr−1 k )T ∈ Cr. For each
row a ∈ {0,...,r − 1}, using (1 − i) = (1 + i)ξr k:
(H trans r vk)a = (1 + i)
r−1∑
b=a+1
ξb k + (1 − i)
a−1∑
b=0
ξb k
= (1 + i)ξa k
r−1∑
m=1
ξm k = (1 + i)ξa k ξk − ξr k 1 − ξk = ξa k · (1 + i)ξk − (1 − i) 1 − ξk .
Writing ϕk := (4k+3)π 4r ∈ (0,π) so ξk = e2iϕk , we simplify the eigenvalue using 2 1−e2iϕk = 1 + i cot ϕk:
λk = (1 + i)ξk − (1 − i) 1 − ξk = −(1 + i) + 2i 1 − e2iϕk = −(1 + i) + i(1 + i cot ϕk) = −1 − cot ϕk.
7

Table 1: Summary of exact unsigned versus quantum/signed inertia bounds across the three
graph-power families studied in Theorems 1.1–1.3.
Graph Power n αk Unsigned Signed / Magnetic Improvement
C 2 8 8 2 4 2 (R, anti-periodic) Exact (inR = α2)
C 2 12 12 4 6 4 (R, anti-periodic) Exact (inR = α2)
C 2 n (n ≥ 5) n ⌊n/3⌋ ⌊n/3⌋ + {0, 1, 2} ⌊n/3⌋ (C, θn) Exact ∀ n ≥ 5
Q4 (deg-2) 16 2 5 4 (R, QH 3 □K2) −20.0%
Q8 (deg-2) 256 ≤ 28 74 56 (R, Q5□QH 3 ) −24.3%
Qd (d → ∞) 2d ≤ 2d/(d + 1) ≈ 0.3173 · 2d ≤ 0.25 · 2d (R) > 21% permanent
C 2 6 = K3[2] 6 2 4 2 (R, ΦR(H trans 3 )) Exact (inR = α)
Q2 3 = K4[2] 8 2 5 2 (R, ΦR(H trans 4 )) Exact (−60%)
(C2r )r−1 = Kr [2] 2r 2 r + 1 2⌊(r + 3)/4⌋ (R) Asymptotic 2×
Since the r angles ϕ0 < · · · < ϕr−1 are distinct in (0,π), these are all r eigenvalues of H trans r ,
each appearing with multiplicity 2 in ΦR(H trans r ).
Part (b). Because cot ϕ is strictly decreasing on (0,π) with cot(3π/4) = −1, we have
λk = −1 − cot ϕk ≥ 0 ⇐⇒ ϕk ∈ [ 3π 4 ,π) ⇐⇒ 4k + 3 ≥ 3r (0 ≤ k ≤ r − 1). The number of
such integers k is r − ⌈(3r − 3)/4⌉ = ⌊(r + 3)/4⌋. Doubling for ΦR yields
n≥0
(
ΦR(H trans r ) ) = 2 ⌊r + 3 4 ⌋ .
For every r ≥ 3, 2⌊(r + 3)/4⌋ ≤ (r + 3)/2 <r + 1; at r = 3 (C2 6 = K3[2]) and r = 4 (Q2 3 = K4[2]),
this equals 2 = α(Kr[2]).
5 Constructive Lean 4.36.0 and Zero-Float Exact Veriﬁcation
5.1 Standalone Constructive Lean 4.36.0 Kernel
The ﬁle src/lean/QuantumGraphPowerInertiaCore.lean (zero Mathlib dependencies) compiles
cleanly under lean -DwarningAsError=true (Lean 4.36.0) with strictly constructive axioms: zero
Classical.choice, zero sorryAx, and zero Lean.ofReduceBool.
Proposition 5.1 (Machine-Checked Lean 4.36.0 Certiﬁcate Summary). All six theorems in
QuantumGraphPowerInertiaCore.lean pass #print axioms without classical choice or unveriﬁed
axioms:
1. thm1_magnetic_Cn2_lattice_and_parity: exact equivalence −4n − 1 ≤ 12j ≤ −1 ⇐⇒
−⌊n/3⌋ ≤ j ≤ −1 and parity obstruction 4n ̸= 12j + 1 + 12nm for all n ≥ 5.
2. thm2_clifford_huang_Qd_polynomial_signs: denominator-free sign identities proving three
of the four branches of p(x) = x2 + 2x − d on QH d−1□K2 are strictly negative for all d ≥ 3.
3. thm3_transitive_cotangent_count_and_half_ratio: exact inequality 2⌊(r + 3)/4⌋ < r + 1
for all r ≥ 3 and equality 2 at r = 3, 4.
4. thm4_PhiR_H3_and_H4_support_certificates (kernel rfl): exact symmetry and Kr[2]-
support veriﬁcation of ΦR(H trans 3 ) and ΦR(H trans 4 ).
5. thm5_huang_H3_and_Q3_quartic_certificates (kernel rfl): exact matrix identities H 2 3 =
3I8 and (A2 3 − 3I8)2 = 8I8 for Q3 = QH 2 □K2.
6. thm6_benchmark_separation_inequalities (zero axioms, decide): integer ordering inequal-
ities underlying Table 1.
8

Scope statement. Because QuantumGraphPowerInertiaCore.lean is standalone and Mathlib-
free, it certiﬁes the ﬁnite matrix identities, lattice counting equivalence, parity obstruction, and
integer inequalities rather than the Berry–Esseen CLT or quaternionic spectral diagonalization,
which are proved analytically in Sections 2–4.
5.2 Zero-Float Exact Rational Python Audit
The script src/python/verify_quantum_graph_power_inertia.py enforces a self-
introspecting AST check (AST_FLOATS=0, AST_DIVS=0) and archives its output in
data/quantum_graph_power_inertia_verification.json:
1. Cross-polytope cotangent inertia audit: exact integer Faddeev–LeVerrier characteristic poly-
nomials and rational Sturm non-negative root counts for ΦR(H trans r ) on Kr[2] (r = 3,..., 8),
certifying exact 2⌊(r + 3)/4⌋ (2, 2, 4, 4, 4, 4 vs. unsigned 4, 5, 6, 7, 8, 9).
2. Hypercube Qd audit: exact 16 × 16 integer Faddeev–LeVerrier and Sturm count certifying
n≥0(A2 4+2A4−4I16) = 4 on signed Q4 = QH 3 □K2, plus exact rational binomial optimization
of ιu 2 (Qd) for d = 3,..., 12.
3. Magnetic and anti-periodic C2 n audit: exact lattice/parity veriﬁcation for n = 5,..., 100
and exact Faddeev–LeVerrier + Sturm veriﬁcation of real anti-periodic tightness on C2 8
(2 < 4) and C2 12 (4 < 6).
6 Open Problems
1. Sublinear degree-2 signed polynomial inertia on Qd: Theorem 1.2(b) breaks the
unsigned Gaussian barrier 0.3173 · 2d down to 0.25 · 2d, while the Hamming bound is
α2(Qd) ≤ 2d/(d + 1). Can an F-unitary signing ω ∈ ΩH(Qd) achieve ι2(Qd,ω; x2 + bx) =
o(2d) as d → ∞, or does every ω ∈ ΩH(Qd) still satisfy ιH 2 (Qd) = Ω(2d)?
2. Tightness on higher cycle powers Ck n (k ≥ 3) and real vs. complex separation
on C2 7 : Theorem 1.1(b) achieves exact tightness inC(C2 n) = ⌊n/3⌋ for all n ≥ 5. Does
inR(C2 7 ) = 3 > 2 = inC(C2 7 ) hold over all (non-circulant) real signings of C2 7 , and what is
the optimal complex/quaternionic inertia bound on Ck n for k ≥ 3?
Disclosure
This work was produced using Google Antigravity in an autonomous mathematical research,
Lean 4.36.0 formalization, and exact rational veriﬁcation workﬂow under the direction of Lluis
Eriksson. All proofs, Lean 4 certiﬁcates, and zero-ﬂoat Python veriﬁcation scripts are openly
archived under the AIRR record ARR-2026-7N9AABBWQK954B6R.
References
[1] Aida Abiad, Gabriel Coutinho, and Miquel Àngel Fiol. On the k-independence number of
graphs. Discrete Mathematics, 342(10):2875–2885, 2019.
[2] Aida Abiad, Nils van de Berg, and Sam Mattheus. The limits of inertia bounds on graph
powers. Preprint, arXiv:2611.24865, 2026.
[3] Clive Elphick and Pawel Wocjan. An inertial lower bound for the chromatic number of a
graph. The Electronic Journal of Combinatorics, 24(1):#P1.58, 2017.
9

[4] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017.
[5] Hao Huang. Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture.
Annals of Mathematics, 190(3):949–955, 2019.
[6] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
[7] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applications,
251:21–57, 1997.
10
