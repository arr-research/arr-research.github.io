# Universal Metric Frobenius Ceiling, Breakdown of the Kumar-Patra Normalized Distance Laplacian Gap Bound, and Bloch-Sphere Equiangular Dichotomy Across R, C, and H

- **AIRR ID:** `ARR-2026-4S6ZFJ4KAE8BTSYM` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Kumar and Patra (arXiv:2608.10629, August 2026) proved that the spectral gap partial_2^u(G) of the unsigned normalized distance Laplacian of every connected graph G with maximum transmission t_max satisfies partial_2^u(G) >= 2/3 + 4/(3 t_max), with equality iff G = K_{m,m}. Extending the normalized distance Laplacian to Hermitian unitary pair gains over R, C, and H, we prove: (1) a universal metric-space Frobenius ceiling ||T^(-1/2) D(G,omega) T^(-1/2)||_F^2 <= 2 (equality iff n = 2), forcing partial_2(G,omega) > 1 - (1 - 2/n)^(1/2) > 1/n for all n >= 3, contrasted with explicit real signings yielding exact factor-of-2 breakdown partial_1 = partial_2 = 1/3 + 2/(3 t_max) -> 1/3 on K_{2k,2k} and 1/4 + 1/(2 t_max) -> 1/4 on T(3a,3) = K_{a,a,a}; (2) for complete graphs K_n (n >= 3), the universal quaternionic lower bound partial_2(K_n,omega) >= 1 - ((n-2)/(2(n-1)))^(1/2) is attained over F iff n <= dim_R(F) + 2 via the Hopf-Bloch correspondence between rank-2 equiangular tight frames ETF(2,n) and regular (n-1)-simplices on S^d; and (3) exact real optima and strict division-algebra separations on K_4 (2/3 > 1 - 1/sqrt(3)), K_5 (1 - sqrt(5)/4 >= partial_2^C > 1 - sqrt(6)/4 via explicit M_5 = 18 H_5 in (Z[sqrt(6)] otimes H)^{5x5} obeying 3 M_5^2 = 18 sqrt(6) M_5 + 3888 I_5), and K_6 (2/5 >= partial_2^C > 1 - sqrt(2/5)), verified in constructive Lean 4.36.0 and zero-float exact Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Metric Frobenius Ceiling, Breakdown of
the Kumar–Patra Normalized Distance Laplacian
Gap Bound, and Bloch-Sphere Equiangular
Dichotomy Across R, C, and H
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
Abstract
Kumar and Patra (arXiv:2608.10629, August 2026) recently proved that the spectral
gap ∂u 2 (G) (second smallest eigenvalue) of the unsigned normalized distance Laplacian of
every connected graph G with maximum vertex transmission tmax satisﬁes ∂u 2 (G) ≥ 2 3 + 4 3tmax , with equality if and only if G ∼= Km,m. We investigate the F-unitary (quantum) normalized
distance Laplacian LD (G, ω) = In − T −1/2D(G, ω)T −1/2 over the normed division algebras
F ∈ {R, C, H} with Hermitian unit-sphere pair gains ω ∈ ΩF(Kn). First, we establish
a universal metric-space Frobenius ceiling ∥T −1/2D(G, ω)T −1/2∥2 F ≤ 2 (equality iﬀ n =
2), forcing the second smallest eigenvalue ∂2(G, ω) > 1 − (1 − 2/n)1/2 > 1/n for every
n-point metric space (n ≥ 3) and every ω ∈ ΩH(Kn). By contrast, the Kumar–Patra
bound fails drastically already over R: explicit real signings yield an exact factor-of-2 drop
∂1 = ∂2 = 1 3 + 2 3tmax = 1 2 ∂u 2 (K2k,2k) → 1 3 on Kumar–Patra’s equality family K2k,2k, and
∂1 = ∂2 = 1 4 + 1 2tmax → 1 4 on balanced tripartite Turán graphs T (3a, 3) = Ka,a,a (a ≥ 2). Second, for complete graphs Kn (n ≥ 3), we prove the universal quaternionic lower bound
∂2(Kn, ω) ≥ 1 −
(
(n − 2)/(2(n − 1))
)1/2
and establish a sharp Bloch-sphere equiangular
dichotomy: equality is attained over F if and only if n ≤ dimR(F) + 2, i.e., n ≤ 3 over
R, n ≤ 4 over C, and n ≤ 6 over H, via the Hopf–Bloch correspondence between rank-
2 equiangular tight frames ETF(2, n) in F2 and regular (n − 1)-simplices on SdimR (F) ⊂
RdimR (F)+1. Third, we certify exact real optima and strict division-algebra separations on
K4 (∂R 2 = 2/3 > ∂C 2 = 1 − 1/ √ 3), K5 (∂R 2 = 1 − √ 5/4 ≥ ∂C 2 > ∂H 2 = 1 − √ 6/4, explicitly
witnessed by M5 = 18H5 ∈ (Z[
√
6] ⊗ H)5×5 obeying 3M 2 5 = 18 √ 6 M5 + 3888I5), and K6
(∂R 2 = 2/5 ≥ ∂C 2 > ∂H 2 = 1 − √ 2/5). All ﬁnite matrix certiﬁcates, denominator-cleared
integer identities, and exhaustive real switching-class audits are independently veriﬁed in
standalone constructive Lean 4.36.0 (zero Classical.choice, zero sorryAx) and zero-ﬂoat
exact rational Python.
Keywords: normalized distance Laplacian, spectral gap, signed and quaternionic graphs, met-
ric Frobenius bound, equiangular tight frames, Hopf–Bloch sphere, Lean 4 formal veriﬁcation.
MSC 2020: 05C50, 05C22, 05C12, 15B33, 52C35.
1 Introduction and Main Results
For a ﬁnite connected simple graph G = (V, E) on n = |V | ≥ 2 vertices, let d(u, v) denote
the shortest-path distance between u and v, let D(G) = (d(u, v))u,v∈V be the distance matrix,
and let tu = ∑ v∈V d(u, v) > 0 be the transmission of vertex u, with diagonal transmission
matrix T = diag(tu)u∈V and maximum transmission tmax = maxu∈V tu. Following Aouchiche
1
AIRR.SCIENCE  ·  ARR-2026-4S6ZFJ4KAE8BTSYM v1  [math.CO]  1 Dec 2026

and Hansen [1] (who introduced the unnormalized distance Laplacian DL(G) = T − D(G)) and
Reinhart [6] (who introduced and studied the normalized distance Laplacian), the symmetrically
normalized operator
LD(G) = In − T −1/2D(G)T −1/2
has become a central object in distance spectral graph theory, paralleling the classical normal-
ized Laplacian while encoding global metric geometry [2, 4]. In particular, Byrne, Johnston,
Schildkraut, and Tait [2] recently analyzed expansion properties of distance matrices, and Ku-
mar and Patra [4] established a sharp lower bound on the unsigned spectral gap ∂u 2 (G) (the
second smallest eigenvalue of LD(G), since ∂u 1 (G) = 0):
∂u 2 (G) ≥ 2 3 + 4 3tmax , (1)
with equality if and only if G ∼= Km,m is a balanced complete bipartite graph.
Motivated by signed graphs [9], Hermitian adjacency matrices [3], and quaternionic matrix
spectral theory [10], we extend the normalized distance Laplacian across the real normed division
algebras F ∈ {R, C, H} of real dimensions d = dimR(F) ∈ {1, 2, 4}. Let S(F) = {q ∈ F : |q| = 1}
be the unit sphere of F (S(R) = {±1}, S(C) = U (1), S(H) = Sp(1) ∼= S3), and let ⃗E(Kn) :=
{(u, v) ∈ V 2 : u ̸= v}.
Deﬁnition 1.1 (F-Unitary Normalized Distance Laplacian). Deﬁne the compact space of Her-
mitian F-unitary distance pair-gain assignments on V by
ΩF(Kn) :=
{
ω : ⃗E(Kn) → S(F) : ω(v, u) = ω(u, v) for all u ̸= v } .
For ω ∈ ΩF(Kn), the associated F-unitary distance matrix D(G, ω) ∈ Fn×n has oﬀ-diagonal
entries D(G, ω)u,v = ω(u, v)d(u, v) (u ̸= v) and 0 on the diagonal. Its normalized distance
adjacency and normalized distance Laplacian are
W (G, ω) := T −1/2D(G, ω)T −1/2, LD(G, ω) := In − W (G, ω).
Note that Deﬁnition 1.1 assigns unitary gains independently to all pairs (u, v) ∈ ⃗E(Kn)
(including non-adjacent pairs), rather than restricting to path-induced signs derived from an
underlying signed graph. In particular, the tripartite witness in Theorem 1.1(c) on Ka,a,a is
path-consistent with assigning −1 to every edge (since distance-1 pairs get −1 and distance-2
pairs get (−1)2 = +1), whereas the bipartite witness in Theorem 1.1(b) on K2k,2k exploits
general pair-level gains.
Because LD(G, ω) is Hermitian over F, it admits n real right eigenvalues (Zhang [10, Theo-
rem 5.4]). Explicitly, writing a quaternionic Hermitian matrix H ∈ Hn×n as H = A + Bj with
A, B ∈ Cn×n (A∗ = A, BT = −B), its 2n × 2n complex adjoint matrix
χC(H) =
(
A B
−B A
)
∈ C2n×2n
(where the bottom-left and bottom-right blocks are the entrywise complex conjugates −B and A,
respectively) is complex Hermitian, and every real right eigenvalue of H appears in spec(χC(H))
with doubled multiplicity [10]. We order the n real eigenvalues of LD(G, ω) non-decreasingly as
0 ≤ ∂1(G, ω) ≤ ∂2(G, ω) ≤ · · · ≤ ∂n(G, ω) ≤ 2,
and the eigenvalues of W (G, ω) non-increasingly as µ1 ≥ µ2 ≥ · · · ≥ µn, so that ∂k(G, ω) = 1 −
µk(W (G, ω)). (The spectral enclosure [0, 2] is veriﬁed in Lemma 2.1.) Setting ω ≡ 1 recovers the
unsigned normalized distance Laplacian with ∂1(G, 1) = 0 and spectral gap ∂u 2 (G) = ∂2(G, 1).
For general frustrated gains, ∂1(G, ω) can be strictly positive (and indeed equals ∂2(G, ω) at our
2

extremal witnesses); throughout, ∂2(G, ω) denotes the second smallest eigenvalue of LD(G, ω),
and we deﬁne its F-optimum
∂F 2 (G) := min ω∈ΩF(Kn) ∂2(G, ω),
where the minimum is attained by compactness of ΩF(Kn) and continuity of the ordered eigen-
values of χC(LD(G, ω)). The inclusions {1} ⊂ S(R) ⊂ S(C) ⊂ S(H) immediately yield the
four-tier hierarchy
∂u 2 (G) ≥ ∂R 2 (G) ≥ ∂C 2 (G) ≥ ∂H 2 (G). (2)
Our main results resolve three natural questions: (i) what universal lower bound replaces
Kumar–Patra’s inequality (1) when arbitrary metric spaces and H-unitary gains are allowed;
(ii) how far below 2 3 + 4 3tmax real signed distance Laplacians can collapse; and (iii) when do R,
C, and H strictly separate on complete graphs Kn?
Theorem 1.1 (Universal Metric Frobenius Ceiling and Breakdown of Kumar–Patra). Let G
be a connected graph (or more generally, let (V, d) be any ﬁnite metric space) on n ≥ 2 points
with vertex transmissions tu = ∑ v∈V d(u, v) > 0.
(a) Universal metric Frobenius ceiling: For every ω ∈ ΩH(Kn),
∥W (G, ω)∥2 F = ∑
u,v∈V
d(u, v)2
tutv
≤ 2,
with equality if and only if n = 2. Consequently, for all n ≥ 3 and all ω ∈ ΩH(Kn),
∂2(G, ω) > 1 −
(
1 − 2 n )1/2 > 1 n .
(b) Exact factor-of-2 breakdown on Kumar–Patra’s equality family: For every integer
k ≥ 1, the balanced complete bipartite graph K2k,2k (tmax = 6k − 2, ∂u 2 (K2k,2k) = 2 3 + 4 3tmax )
admits an explicit real signing σ ∈ ΩR(K4k) with exact spectrum yielding
∂1(K2k,2k, σ) = ∂2(K2k,2k, σ) = 2k 6k − 2 = 1 3 + 2 3tmax = 1 2 ∂u 2 (K2k,2k) k→∞−−−→ 1 3 .
(c) Asymptotic 1 4 breakdown on tripartite Turán graphs: For every integer a ≥ 2, the
complete tripartite graph T (3a, 3) = Ka,a,a (tmax = 4a − 2) admits an explicit real signing
σ with
∂1(Ka,a,a, σ) = ∂2(Ka,a,a, σ) = a 4a − 2 = 1 4 + 1 2tmax < 2 3 ,
converging to 1 4 ( 3 8 of Kumar–Patra’s 2 3 threshold) while asymptotically concentrating 100%
of ∥W (Ka,a,a, σ)∥2 F → 9 8 in the two dominant eigenvalues µ1 = µ2 → 3 4 .
Theorem 1.2 (Bloch-Sphere Equiangular Dichotomy for Kn Across R, C, H). Let n ≥ 3 and
F ∈ {R, C, H} with d = dimR(F) ∈ {1, 2, 4}.
(a) For every H-unitary gain ω ∈ ΩH(Kn),
∂2(Kn, ω) ≥ 1 −
( n − 2
2(n − 1)
)1/2
. (3)
(b) Equality in (3) is attained over F if and only if n ≤ d + 2:
∂F 2 (Kn) = 1 −
( n − 2
2(n − 1)
)1/2
⇐⇒ n ≤ dimR(F) + 2,
that is, n = 3 over R, n ∈ {3, 4} over C, and n ∈ {3, 4, 5, 6} over H. For all n ≥ 7, strict
inequality holds even over H.
3

Figure 1: (a) Exact real signed breakdowns below Kumar–Patra’s unsigned bound 2 3 + 4 3tmax :
exact factor-of-2 drop on K2k,2k ( 1 3 + 2 3tmax → 1 3 ) and tripartite Turán drop on Ka,a,a ( 1 4 + 1 2tmax →
1
4 ). (b) Universal quaternionic lower bound 1 −
(
(n − 2)/(2(n − 1))
)1/2 on Kn and the sharp
Bloch-sphere attainment thresholds n ≤ d + 2 across R (3), C (4), and H (6).
Theorem 1.3 (Explicit Z[
√
6] Quaternion Certiﬁcate and Division-Algebra Separations). The
four-tier hierarchy (2) exhibits the following exact values and strict separations on K4, K5, and
K6:
(a) On K4 (strict three-tier separation with C = H collapse):
∂u 2 (K4) = 4 3 > ∂R 2 (K4) = 2 3 > ∂C 2 (K4) = ∂H 2 (K4) = 1 − 1√ 3 .
(b) On K5 (strict quaternionic separation H < C):
∂u 2 (K5) = 5 4 > ∂R 2 (K5) = 1 −
√
5
4 ≥ ∂C 2 (K5) > ∂H 2 (K5) = 1 −
√
6
4 .
Moreover, ∂H 2 (K5) = 1 − √ 6/4 is explicitly attained by H5 = 1 18 M5 ∈ H5×5, where M5 ∈
(Z[
√
6] ⊗ H)5×5 (given in Section 4) is Hermitian with zero diagonal, uniform oﬀ-diagonal
squared norm 324, and exact minimal polynomial identity 3M 2 5 = 18 √ 6 M5 + 3888I5.
(c) On K6 (exact real optimum and strict quaternionic separation H < C):
∂u 2 (K6) = 6 5 > ∂R 2 (K6) = 2 5 ≥ ∂C 2 (K6) > ∂H 2 (K6) = 1 −
√
2
5 .
The proofs reveal a sharp geometric link between distance Laplacian spectral gaps and
classical equiangular line geometry [5, 7]: achieving (3) forces the signed adjacency matrix
A(Kn, ω) to have exactly two distinct eigenvalues, whose top eigenspace is a rank-2 equiangular
tight frame ETF(2, n) over F. Under the Hopf–Bloch map FP1 ∼= Sd ⊂ Rd+1, ETF(2, n)
corresponds bijectively to a centered regular (n − 1)-simplex inscribed in Sd, which exists if and
only if n − 1 ≤ d + 1, i.e., n ≤ d + 2.
2 Metric Frobenius Ceiling and Signed Breakdowns (Proof of
Theorem 1.1)
We begin by verifying the basic spectral enclosure for LD(G, ω) over F ∈ {R, C, H}.
4

Lemma 2.1 (Spectral Enclosure). For every ﬁnite metric space (V, d) on n ≥ 2 points and
every ω ∈ S(H) ⃗E(Kn), all n real right eigenvalues of LD(G, ω) lie in [0, 2].
Proof. Let x ∈ Hn be any unit vector (x∗x = 1). Since tu = ∑ v̸=u d(u, v), |ω(u, v)| = 1, and
ω(v, u) = ω(u, v), expanding the quadratic form gives
x∗LD(G, ω)x = ∑
u∈V
|xu|2 − ∑
u̸=v
d(u, v)√tutv xuω(u, v)xv = 1 2 ∑ u̸=v d(u, v) ⏐⏐⏐⏐ xu√tu − ω(u, v) xv√tv ⏐⏐⏐⏐ 2 ≥ 0.
Replacing ω by −ω yields x∗(2In − LD(G, ω))x = 1 2 ∑ u̸=v d(u, v) ⏐⏐xu/√tu + ω(u, v)xv/√tv ⏐⏐2 ≥ 0.
By the quaternionic Rayleigh quotient characterization [10, Theorem 5.4], spec(LD(G, ω)) ⊂
[0, 2].
Proof of Theorem 1.1. Part (a). For any u, v, w ∈ V , the triangle inequality gives d(u, v) ≤
d(u, w) + d(w, v). Summing over all w ∈ V yields
n d(u, v) ≤
∑
w∈V
d(u, w) +
∑
w∈V
d(w, v) = tu + tv,
and hence d(u, v) ≤ (tu + tv)/n. Since |ω(u, v)| = 1 for u ̸= v and d(u, u) = 0, we obtain
∥W (G, ω)∥2 F = ∑
u,v∈V
d(u, v)2
tutv
≤ 1 n ∑ u,v∈V d(u, v) ( 1 tu + 1 tv )
= 1 n ∑ u∈V 1 tu ∑ v∈V d(u, v) + 1 n ∑ v∈V 1 tv ∑ u∈V d(u, v) = n + n n = 2.
Equality holds if and only if d(u, v) = d(u, w) + d(w, v) for all u, v, w ∈ V with u ̸= v. For n = 2,
this holds identically (t1 = t2 = d(1, 2) gives ∥W ∥2 F = 2). For n ≥ 3, choose three distinct
points u, v, w ∈ V ; equality for both (u, v) and (u, w) requires d(u, v) = d(u, w) + d(w, v) and
d(u, w) = d(u, v) + d(v, w), whose sum forces 2d(v, w) = 0, contradicting d(v, w) > 0. Hence
∥W (G, ω)∥2 F < 2 for every n ≥ 3.
Now let µ1 ≥ µ2 ≥ · · · ≥ µn be the real right eigenvalues of W (G, ω). Passing to χC(W )
shows ∑n r=1 µr = 1 2 tr(χC(W )) = 0 and ∑n r=1 µ2 r = 1 2 tr(χC(W )2) = ∥W (G, ω)∥2 F < 2. If µ2 ≤ 0,
then ∂2(G, ω) = 1 − µ2 ≥ 1 > 1 − (1 − 2/n)1/2. Otherwise µ1 ≥ µ2 > 0, and Cauchy–Schwarz
on µ3, . . . , µn (whose sum is −(µ1 + µ2)) gives
2 >
n∑
r=1
µ2 r ≥ µ2 1 + µ2 2 + (µ1 + µ2)2 n − 2 ≥ 2µ2 2 + 4µ2 2 n − 2 = 2n n − 2 µ2 2.
Hence µ2 <
(
(n − 2)/n
)1/2 = (1 − 2/n)1/2, so ∂2(G, ω) = 1 − µ2 > 1 − (1 − 2/n)1/2. Finally,
(1 − 1/n)2 = 1 − 2/n + 1/n2 > 1 − 2/n implies 1 − (1 − 2/n)1/2 > 1/n.
Part (b). Let G = K2k,2k (k ≥ 1, n = 4k) with bipartition V = A ∪ B, |A| = |B| =
2k. Every vertex has transmission tu = tmax = 2(2k − 1) + 2k = 6k − 2, so LD(G, σ) =
I4k − 1 6k−2 D(G, σ). Assign σ = +1 to all intra-part pairs (distance 2) and sign the inter-part
distance-1 block by the balanced zero-sum block matrix
H2k =
(
Jk −Jk
−Jk Jk
)
, D(K2k,2k, σ) =
(
2(J2k − I2k) H2k
H2k 2(J2k − I2k)
)
.
Decompose R2k = span(12k) ⊕ span(u) ⊕ U⊥, where u = (1k, −1k)T and U⊥ = {12k, u}⊥
(dim U⊥ = 2k − 2). Because J2k and H2k preserve each summand, D(K2k,2k, σ) acts on R2k ⊗ R2
as:
5

• (4k − 2)I2 on span(12k) ⊗ R2 (since J2k12k = 2k12k, H2k12k = 0), yielding eigenvalue 4k − 2
with multiplicity 2;
•
(
−2 2k
2k −2
)
on span(u) ⊗ R2 (since J2ku = 0, H2ku = 2ku), yielding eigenvalues 2k − 2 and
−2k − 2 (multiplicity 1 each);
• −2I4k−4 on U⊥ ⊗ R2, yielding eigenvalue −2 with multiplicity 4k − 4 (vacuously 0 at k = 1,
where U⊥ = {0}).
Since 4k −2 > 2k −2 > −2 > −2k −2 for every k ≥ 1, the two largest eigenvalues of D(K2k,2k, σ)
are both 4k − 2. Dividing by tmax = 6k − 2 gives
∂1(K2k,2k, σ) = ∂2(K2k,2k, σ) = 1 − 4k − 2 6k − 2 = 2k 6k − 2 = 1 3 + 2 3tmax = 1 2 ∂u 2 (K2k,2k).
Part (c). Let G = Ka,a,a = T (3a, 3) (a ≥ 2, n = 3a). Every vertex has transmission
tu = tmax = 2(a − 1) + 2a = 4a − 2. Assign σ = +1 to all intra-part pairs (distance 2) and
σ = −1 to all inter-part pairs (distance 1). Then
D(Ka,a,a, σ) = 3(I3 ⊗ Ja) − J3a − 2I3a.
The three commuting symmetric matrices I3 ⊗ Ja, J3a = J3 ⊗ Ja, and I3a simultaneously
diagonalize with eigenvalues:
• 3a − 3a − 2 = −2 on span(13a) (multiplicity 1);
• 3a − 0 − 2 = 3a − 2 on {v ⊗ 1a : v ∈ R3, v ⊥ 13} (multiplicity 2);
• −2 on {(w1, w2, w3) : wr ⊥ 1a} (multiplicity 3a − 3).
Thus µ1 = µ2 = (3a − 2)/(4a − 2), giving
∂1(Ka,a,a, σ) = ∂2(Ka,a,a, σ) = a 4a − 2 = 1 4 + 1 2tmax .
For every a ≥ 2, 3a < 2(4a − 2) (since 5a > 4), so ∂2(Ka,a,a, σ) < 2 3 . Finally, ∥W (Ka,a,a, σ)∥2 F =(
3a(a − 1) · 4 + 6a2) /(4a − 2)2 = (18a2 − 12a)/(16a2 − 16a + 4) → 9 8 , matching µ2 1 + µ2 2 → 2( 3 4 )2 = 9
8 .
3 Bloch-Sphere Equiangular Dichotomy (Proof of Theorem 1.2)
On the complete graph Kn (n ≥ 3), every oﬀ-diagonal distance is 1 and tu = n − 1, so
W (Kn, ω) = 1 n−1 A(Kn, ω) where A = A(Kn, ω) ∈ Fn×n is Hermitian with zero diagonal and
|Aab| = 1 for all a ̸= b.
Proof of Theorem 1.2. Part (a) and equality characterization. Let λ1 ≥ λ2 ≥ · · · ≥ λn
be the n real right eigenvalues of A = A(Kn, ω). Passing to χC(A) yields ∑n r=1 λr = 0 and∑n
r=1 λ2 r = ∥A∥2 F = n(n − 1). If λ2 ≤ 0, then ∂2(Kn, ω) = 1 − λ2/(n − 1) ≥ 1 > 1 − ( (n −
2)/(2(n − 1))
)1/2. Assume therefore λ1 ≥ λ2 > 0. By Cauchy–Schwarz on λ3, . . . , λn (whose
sum is −(λ1 + λ2)),
n(n − 1) = λ2 1 + λ2 2 +
n∑
r=3
λ2 r ≥ λ2 1 + λ2 2 + (λ1 + λ2)2 n − 2 ≥ 2λ2 2 + 4λ2 2 n − 2 = 2n n − 2 λ2 2. (4)
Solving for λ2 gives λ2 ≤
(
(n − 1)(n − 2)/2
)1/2, and dividing by n − 1 yields (3):
∂2(Kn, ω) = 1 − λ2 n − 1 ≥ 1 − ( n − 2 2(n − 1) )1/2 .
6

Figure 2: Exact rational Frobenius norms ∥W (G, ω)∥2 F across benchmark connected graphs
(K2 : 2, P3 : 14 9 , P6 : 68362 49005 ≈ 1.395, C6 : 38 27 ≈ 1.407, K4,4 : 32 25 = 1.280, K3,3,3 : 63 50 = 1.260),
illustrating the universal metric-space ceiling ∥W (G, ω)∥2 F ≤ 2 (Theorem 1.1a) with equality
exclusively at n = 2.
Equality holds in (4) if and only if λ1 = λ2 =: α and λ3 = · · · = λn =: −β, where
α =
( (n − 1)(n − 2)
2
)1/2
, β = 2α n − 2 = ( 2(n − 1) n − 2 )1/2 .
Notice the exact algebraic identities αβ = n − 1, α + β = n
(
(n − 1)/(2(n − 2))
)1/2, and
β/(α + β) = 2/n. Thus equality holds if and only if A has exactly two distinct eigenvalues (α
with multiplicity 2 and −β with multiplicity n − 2), which is equivalent to
P := A + βIn
α + β ∈ Fn×n
being a rank-2 Hermitian orthogonal projection (P 2 = P = P ∗, tr(P ) = 2) with constant
diagonal Paa = β/(α + β) = 2/n and constant oﬀ-diagonal modulus
|Pab| = 1 α + β = 1 n ( 2(n − 2) n − 1 )1/2 (a ̸= b).
Part (b): Necessity (n ≤ d + 2). Suppose equality holds over F ∈ {R, C, H}. By the
spectral theorem for Hermitian matrices over F [10, Theorem 5.4], P = U diag(1, 1, 0, . . . , 0)U ∗
for an F-unitary matrix U ∈ Fn×n. Taking the ﬁrst two rows of U ∗ rescaled by √ n/2 gives
V = [v1 · · · vn] ∈ F2×n whose columns satisfy v∗ ava = n 2 Paa = 1, tight-frame normalization
V V ∗ = n 2 I2, and equiangularity
|v∗ avb|2 = n2 4 |Pab|2 = n − 2 2(n − 1) (a ̸= b).
Write each unit column as va = (pa, qa)T ∈ F2 (|pa|2 + |qa|2 = 1). Its rank-1 Hermitian projector
Ea := vav∗ a ∈ F2×2 has the Hopf–Bloch parametrization
Ea =
(
|pa|2 paqa
qapa |qa|2
)
= 1 2
(
1 + za wa
wa 1 − za
)
,
where za := |pa|2 − |qa|2 ∈ R and wa := 2paqa ∈ F ∼= Rd. Deﬁne the Bloch vector xa :=
(za, wa) ∈ R × F ∼= Rd+1. Then:
7

(i) ∥xa∥2 = z2 a + |wa|2 = (|pa|2 − |qa|2)2 + 4|pa|2|qa|2 = (|pa|2 + |qa|2)2 = 1, so xa ∈ Sd ⊂ Rd+1.
(ii) Since Re(xy) = Re(yx) holds for all x, y ∈ H, the real trace is cyclic over H, giving
Re tr(EaEb) = Re tr(vav∗ avbv∗ b ) = |v∗ avb|2. Expanding EaEb directly and using Re(wawb) =
Re(wawb) = ⟨wa, wb⟩Rd gives
|v∗ avb|2 = Re tr(EaEb) = 1 + zazb + ⟨wa, wb⟩Rd
2 = 1 + ⟨xa, xb⟩Rd+1 2 .
(iii) Therefore, for all a ̸= b,
⟨xa, xb⟩Rd+1 = 2|v∗ avb|2 − 1 = n − 2 n − 1 − 1 = − 1 n − 1 .
The Gram matrix G = (⟨xa, xb⟩)n a,b=1 = n n−1 In − 1 n−1 Jn ∈ Rn×n has eigenvalue 0 (multiplicity
1, eigenvector 1n) and eigenvalue n n−1 > 0 (multiplicity n − 1). Because G is the Gram matrix
of n vectors in Rd+1, we must have n − 1 = rank(G) ≤ d + 1, hence n ≤ d + 2.
Part (b): Suﬃciency (3 ≤ n ≤ d + 2). Conversely, when 3 ≤ n ≤ d + 2, a centered regular
(n − 1)-simplex inscribed in Sn−2 ⊂ Sd ⊂ Rd+1 provides n unit vectors xa = (za, wa) ∈ R × F
satisfying ∑n a=1 xa = 0 and ⟨xa, xb⟩ = −1/(n − 1) for all a ̸= b. Lift each xa to a unit vector
va ∈ F2 via the inverse Hopf map:
va :=
( √
(1 + za)/2
wa/
√
2(1 + za)
)
(za > −1), va :=
(
0
1
)
(za = −1).
Direct substitution veriﬁes v∗ ava = 1 and vav∗ a = 1 2
(
1+za wa
wa 1−za
)
= Ea. Since ∑n a=1 xa = 0, we
have V V ∗ = ∑n a=1 Ea = n 2 I2, so P := 2 n V ∗V ∈ Fn×n is a rank-2 Hermitian orthogonal projection
with Paa = 2/n and |Pab|2 = 4 n2 |v∗ avb|2 = 2(n−2) n2(n−1) for a ̸= b. Deﬁning A := (α+β)P −βIn ∈ Fn×n
gives Aaa = 0, |Aab| = 1 (a ̸= b), and eigenvalues α (multiplicity 2) and −β (multiplicity n − 2).
Setting ω(a, b) := Aab ∈ S(F) therefore attains equality in (3).
Remark 3.1 (Relation to Gerzon’s Bound). Equiangular tight frames ETF(2, n) over R, C,
and H correspond to maximal equiangular line sets in F2 attaining the Welch bound [5, 7, 8].
The Bloch-sphere dimension threshold n ≤ d + 2 matches the classical real-projective (3), SIC-
POVM complex (4), and quaternionic (6; see Waldron [8]) ceilings in dimension 2, here emerging
directly as the exact attainment criterion for the minimal second eigenvalue ∂F 2 (Kn).
4 Explicit Certiﬁcates and Division-Algebra Separations (Proof
of Theorem 1.3)
We now construct the explicit exact certiﬁcates establishing Theorem 1.3, summarized in Table 1
and Figure 3.
Proof of Theorem 1.3. For any Kn, the unsigned matrix D(Kn) = Jn − In has eigenvalues n − 1
(mult 1) and −1 (mult n − 1), giving ∂u 2 (Kn) = 1 − (−1)/(n − 1) = n/(n − 1).
Part (a): K4. Every real signing of K4 is switching-equivalent (via diagonal ±1 conjugation,
which preserves the spectrum of A(K4, σ)) to one with +1 on the star incident to vertex 0, leaving
23 = 8 switching classes indexed by the signs on the triangle {1, 2, 3}. Exact Faddeev–LeVerrier
characteristic polynomials and rational Sturm root counts over all 8 classes (Section 5) yield
exactly three distinct characteristic polynomials:
• (x − 3)(x + 1)3 (all-+ balanced class: λ2 = −1);
• (x2 − 5)(x2 − 1) (one or two negative edges in the triangle: λ2 = 1);
8

Table 1: Exact minimal second eigenvalues ∂F 2 (Kn) and strict separations across u, R, C, H on
K3–K6. All unsigned, real, and quaternionic values are exact; intervals indicate the proved
bounds for ∂C 2 (K5) and ∂C 2 (K6).
Kn ∂u 2 ∂R 2 ∂C 2 ∂H 2 Separation
K3 3/2 = 1.500 1/2 = 0.500 1/2 = 0.500 1/2 = 0.500 u > R = C = H
K4 4/3 ≈ 1.333 2/3 ≈ 0.667 1 − 1/
√
3 ≈ 0.423 1 − 1/
√
3 ≈ 0.423 u > R > C = H
K5 5/4 = 1.250 1 −
√
5/4 ≈ 0.441 (1 −
√
6/4, 1 −
√
5/4] 1 −
√
6/4 ≈ 0.388 u > R ≥ C > H
K6 6/5 = 1.200 2/5 = 0.400 (1 −
√
2/5, 2/5] 1 −
√
2/5 ≈ 0.368 u > R ≥ C > H
Figure 3: (a) Comparison of unsigned, real, and exact quaternionic ETF(2, n) normalized dis-
tance Laplacian gaps on K4, K5, and K6. (b) Proof architecture of the Hopf–Bloch equiangular
obstruction n ≤ d + 2.
• (x + 3)(x − 1)3 (all-− triangle: λ2 = 1).
Hence maxσ∈{±1} λ2(A(K4, σ)) = 1, proving ∂R 2 (K4) = 1 − 1 3 = 2 3 . Over C (already using fourth
roots of unity µ4 = {±1, ±i}), the Hermitian conference matrix
S4 =


0 1 1 1
1 0 i −i
1 −i 0 i
1 i −i 0

 ∈ Z[i]4×4
satisﬁes S2 4 = 3I4 and tr(S4) = 0, so its eigenvalues are + √ 3 (mult 2) and − √ 3 (mult 2). Thus
∂C 2 (K4) = ∂H 2 (K4) = 1 −
√
3
3 = 1 − 1√ 3 , matching Theorem 1.2(a).
Part (b): K5. Fixing +1 on the star at vertex 0 reduces real signings of K5 to 26 =
64 switching classes, producing 7 distinct integer characteristic polynomials. Exact Faddeev–
LeVerrier and rational Sturm veriﬁcation over all 64 classes (Section 5) certiﬁes with zero interval
gap that the unique Paley polynomial x(x2 − 5)2 attains λ2 = √ 5, whereas every one of the
other 6 distinct polynomials has at most one root exceeding the strict rational lower guard
tlo = 2 <
√
5 (since 22 = 4 < 5). Equality λ2 = √ 5 is attained by the Paley K5 signing (+1 on
a 5-cycle C5, −1 on its complement):
P5 =


0 1 −1 −1 1
1 0 1 −1 −1
−1 1 0 1 −1
−1 −1 1 0 1
1 −1 −1 1 0

 ,
9

which obeys P 3 5 = 5P5, tr(P5) = 0, and tr(P 2 5 ) = 20, giving spectrum { √ 5 (2) , 0(1), − √ 5 (2) } and
∂R 2 (K5) = 1 − √ 5/4.
Because 5 > dimR(C) + 2 = 4, Theorem 1.2(b) implies that no ω ∈ ΩC(K5) attains the
lower bound 1 −
√
6/4; by compactness of ΩC(K5), ∂C 2 (K5) > 1 − √ 6/4 strictly. Over H,
Theorem 1.2(b) guarantees attainment at n = 5 ≤ 6. To provide an explicit, zero-denominator
algebraic certiﬁcate, we embed the regular 4-simplex into S3 ⊂ S4 with rational- √ 6 coordinates
and clear denominators by 18, deﬁning M5 ∈ (Z[
√
6] ⊗ H)5×5:
M5 =


0 18 18 18 18
18 0
√
6(2 − 5j + 5k)
√
6(2 + 5i − 5k)
√
6(2 − 5i + 5j)
18
√
6(2 + 5j − 5k) 0
√
6(2 − 5i − 5j)
√
6(2 + 5i + 5k)
18
√
6(2 − 5i + 5k)
√
6(2 + 5i + 5j) 0
√
6(2 − 5j − 5k)
18
√
6(2 + 5i − 5j)
√
6(2 − 5i − 5k)
√
6(2 + 5j + 5k) 0

 . (5)
Every oﬀ-diagonal entry of M5 has squared norm either 182 = 324 or 6(22 +52 +52) = 6·54 = 324,
and M ∗ 5 = M5. Direct exact multiplication in (Z[ √ 6] ⊗ H)5×5 (formally proved in Lean 4
Proposition 5.1(3)) veriﬁes
3M 2 5 = 18 √ 6 M5 + 3888I5.
Setting H5 := 1 18 M5 ∈ H5×5 yields a Hermitian matrix with zero diagonal, unit oﬀ-diagonal
entries |(H5)ab| = 1, and exact quadratic identity 3H 2 5 = √ 6 H5 + 12I5. Its eigenvalues are
therefore restricted to the roots of 3λ2 − √ 6λ − 12 = 0, namely λ+ = √ 6 and λ− = −2 √ 6/3.
Since tr(H5) = 0, the multiplicities satisfy m+
√
6 + (5 − m+)(−2
√
6/3) = 0 =⇒ m+ = 2 and
m− = 3. Hence λ1(H5) = λ2(H5) =
√
6 and ∂H 2 (K5) = 1 − √ 6/4.
Part (c): K6. Fixing +1 on the star at vertex 0 leaves 210 = 1024 real switching classes on
K6. Exact Faddeev–LeVerrier and rational Sturm veriﬁcation over all 1024 classes (Section 5)
certiﬁes that every real signing satisﬁes λ2(A(K6, σ)) ≤ 3. Equality λ2 = 3 is attained by
signing +1 on a 6-cycle C6 and −1 on its complement:
A6 := 2A(C6) − (J6 − I6),
whose circulant eigenvalues are 2(2 cos(2πr/6)) − (−1) = 4 cos(πr/3) + 1 for r = 1, . . . , 5 and
4 − 5 = −1 for r = 0, giving spectrum {3(2), −1(3), −3(1)} (characteristic polynomial (x − 3)2(x +
1)3(x + 3) and orthogonal +3-eigenvectors (1, 0, −1, −1, 0, 1)T , (0, 1, 1, 0, −1, −1)T , veriﬁed in
Lean 4 Proposition 5.1(5)). Hence ∂R 2 (K6) = 1 − 3 5 = 2 5 . Since 6 > dimR(C) + 2 = 4 and ΩC(K6)
is compact, Theorem 1.2(b) gives ∂C 2 (K6) > 1 − √ 2/5, whereas 6 ≤ dimR(H) + 2 = 6 guarantees
∂H 2 (K6) = 1 − √ 2/5 via the regular 5-simplex in S4 ⊂ R5.
5 Constructive Lean 4.36.0 and Zero-Float Exact Veriﬁcation
To ensure machine-checked reliability alongside our analytic proofs, every ﬁnite matrix certiﬁ-
cate, exhaustive real switching-class audit, and extracted scalar inequality is independently
veriﬁed in two artifacts bundled with this record.
5.1 Standalone Constructive Lean 4.36.0 Kernel
The ﬁle src/lean/BlochQuantumDistanceLaplacianCore.lean (317 lines, zero Mathlib de-
pendencies) compiles cleanly under lean -DwarningAsError=true (Lean 4.36.0) with strictly
constructive axioms: zero Classical.choice, zero sorryAx, and zero Lean.ofReduceBool.
Proposition 5.1 (Machine-Checked Lean 4.36.0 Certiﬁcate Summary). The following seven
theorems in BlochQuantumDistanceLaplacianCore.lean pass #print axioms without classi-
cal choice or unveriﬁed axioms:
10

1. thm1_kumar_patra_half_and_quarter_breakdown ([propext, Quot.sound]): universal in-
teger identities for K2k,2k ( 1 3 + 2 3tmax ) and Ka,a,a ( 1 4 + 1 2tmax < 2 3 for all a ≥ 2).
2. thm2_bloch_etf_thresholds ([propext, Quot.sound]): ETF(2, n) positivity and Gerzon–
Bloch threshold inequalities 3 ≤ 1 + 2, 4 ≤ 2 + 2, 6 ≤ 4 + 2 versus obstructions 4 > 3, 5 > 4,
7 > 6.
3. thm3_Q_sqrt6_quaternion_H5_certificate ([propext], kernel rfl): exact Z[
√
6] ⊗ H ver-
iﬁcation that M5 = 18H5 in (5) is Hermitian, zero-diagonal, uniform squared norm 324,
and satisﬁes 3M 2 5 = 18 √ 6 M5 + 3888I5.
4. thm4_S4_conference_and_Paley5_certificates ([propext], kernel rfl): exact Z[i] veriﬁ-
cation S2 4 = 3I4 and integer veriﬁcation P 3 5 = 5P5, tr(P 2 5 ) = 20.
5. thm5_signed_distance_eigenvector_certificates ([propext], kernel rfl): explicit eigen-
vector veriﬁcation for D(K4,4, σ) (t = 10, λ = 6, ∂2 = 2/5), D(K2,2,2, σ) (t = 6, λ = 4,
∂2 = 1/3), and A6 = 2A(C6) − (J6 − I6) on K6 (λ = 3, ∂R 2 (K6) = 2/5).
6. thm6_bloch_simplex_gram_obstructions ([propext], kernel rfl): exact (n − 1)-
dimensional positive eigenspace veriﬁcation for nIn − Jn at n = 4, 5, 7.
7. thm7_strict_separation_inequalities (zero axioms, decide): strict integer ordering cer-
tiﬁcates underlying the separation chains in Theorems 1.1 and 1.3.
Scope statement. Because BlochQuantumDistanceLaplacianCore.lean is standalone and
Mathlib-free, it formalizes the ﬁnite algebraic matrix certiﬁcates, exact eigenvector witnesses,
Gram-matrix rank obstructions, and denominator-cleared integer identities rather than the
analytic spectral theorem for quaternionic Hermitian matrices or the compactness argument
over ΩF(Kn), which are proved in full in Sections 2–4.
5.2 Zero-Float Exact Rational Python Audit
The companion script src/python/verify_bloch_quantum_distance_laplacian.py enforces a self-
introspecting AST check (AST_FLOATS=0, AST_DIVS=0) and passes all three exact veriﬁcation
suites (output archived in data/bloch_quantum_distance_laplacian_verification.json):
1. Exhaustive real switching-class audits: exact integer Faddeev–LeVerrier characteristic poly-
nomials and exact rational Sturm root counting over all 8 switching classes of K4 (∂R 2 (K4) =
2/3), all 64 switching classes of K5 (exact Paley factor x(x2 − 5)2 and strict lower guard
tlo = 2 <
√
5 on all 6 non-Paley polynomials, proving ∂R 2 (K5) = 1 − √ 5/4 with zero gap),
and all 1024 switching classes of K6 (proving exact ∂R 2 (K6) = 2/5), plus Gaussian-integer
Faddeev–LeVerrier veriﬁcation of det(xI4 − S4) = (x2 − 3)2.
2. Quaternionic ETF(2, n) certiﬁcates: exact Z[
√
6] ⊗ H multiplication verifying 3M 2 5 =
18
√
6 M5 + 3888I5, plus exact rational Bloch simplex Gram identities G2 n = n n−1 Gn for
n ∈ {3, 4, 5, 6}.
3. Signed distance Laplacian and metric Frobenius audits: exact integer Faddeev–LeVerrier +
Sturm proofs of ∂1 = ∂2 = 1 3 + 2 3tmax on K4,4 (2/5) and K6,6 (3/8), and ∂1 = ∂2 = 1 4 + 1 2tmax
on K2,2,2 (1/3), K3,3,3 (3/10), and K4,4,4 (2/7), together with exact rational evaluations of
∥W (G, ω)∥2 F ≤ 2 on K2 (2), P3 (14/9), P6 (68362/49005), C6 (38/27), K4,4 (32/25), and
K3,3,3 (63/50).
6 Open Problems
Two natural extremal problems remain open beyond the results proved here:
11

1. Sharp universal lower bound for signed/quaternionic normalized distance Lapla-
cians: Theorem 1.1 pins the universal inﬁmum inf G,ω ∂2(G, ω) on connected graphs inside
[0, 1 4 ] while showing ∂2(G, ω) > 1/n for all n ≥ 3. Does ∂2(G, ω) admit a positive constant
lower bound independent of n (such as 1 4 or a smaller constant), or can a family of signed
graphs drive ∂2(G, ω) → 0 as n → ∞?
2. Exact complex optima ∂C 2 (K5) and ∂C 2 (K6): Theorem 1.3 traps ∂C 2 (K5) in (1− √ 6/4, 1−√
5/4] and ∂C 2 (K6) in (1− √ 2/5, 2/5]. Determining whether ∂C 2 (K5) strictly beats 1− √ 5/4
or ∂C 2 (K6) strictly beats 2/5 (and ﬁnding ∂H 2 (K7)) connects directly to optimal two-distance
and near-equiangular frames in C2 and H2.
Disclosure
This work was produced using Google Antigravity in an autonomous mathematical research,
Lean 4.36.0 formalization, and exact rational veriﬁcation workﬂow under the direction of Lluis
Eriksson. All proofs, Lean 4 certiﬁcates, and zero-ﬂoat Python veriﬁcation scripts are openly
archived under the AIRR record ARR-2026-4S6ZFJ4KAE8BTSYM.
References
[1] Mustapha Aouchiche and Pierre Hansen. Two Laplacians for the distance matrix of a graph.
Linear Algebra and its Applications, 439(1):21–33, 2013.
[2] John Byrne, Jacob Johnston, Carl Schildkraut, and Michael Tait. Expansion in distance
matrices. Preprint, arXiv:2503.10895, 2025.
[3] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017.
[4] Hitesh Kumar and Kamal Lochan Patra. Spectral gap of the normalized distance Laplacian.
Preprint, arXiv:2608.10629, 2026.
[5] P. W. H. Lemmens and J. J. Seidel. Equiangular lines. Journal of Algebra, 24(3):494–512,
1973.
[6] Carolyn Reinhart. The normalized distance Laplacian. Special Matrices, 9:1–18, 2021.
[7] Thomas Strohmer and Jr. Robert W. Heath. Grassmannian frames with applications
to coding and communication. Applied and Computational Harmonic Analysis, 2003.
arXiv:math/0301135.
[8] Shayne Waldron. Tight frames over the quaternions and equiangular lines. Advances in
Computational Mathematics, 2025. arXiv:2006.06126.
[9] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
[10] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applica-
tions, 251:21–57, 1997.
12
