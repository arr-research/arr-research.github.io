# Exact Integral Smith Normal Forms of Distance Matrices on Cartesian Products, Mixed Hamming Graphs, and Arbitrary Tree-Hamming Hybrids

- **AIRR ID:** `ARR-2026-6DW6TP5GA69CWAZZ` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish three general integral Smith normal form (SNF) reduction theorems over Z for shortest-path distance matrices of graph Cartesian products G_1 box ... box G_d across N = prod n_k vertices. First, for any d-tuple of integer matrices A_1, ..., A_d (and hence all connected graphs G_k), the additive Cartesian tensor satisfies boxsum A_k ~=_Z A(A_1,...,A_d) (+) 0_{N - 1 - sum(n_k - 1)} via an explicit Kronecker shear U = P (otimes U_{n_k}) (det U = +-1), collapsing exponential product dimension to additive factor size 1 + sum(n_k - 1). Second, for arbitrary mixed Hamming graphs H(q_1,...,q_d) (d >= 2, q_k >= 2), explicit unimodular transformations isolate a (d+1)x(d+1) bordered core whose determinantal divisors satisfy s_1 = s_2 = 1 (plus sum(q_k - 2) units), D_r = gcd_{|S|=r-2} prod_{j in S} q_j (equivalently v_p(s_r) = v_p(q_{(r-2)}) prime-by-prime), and top invariant factor Delta/D_d. Third, for arbitrary finite trees T_1,...,T_r (n_i >= 2) with total edges S_T >= 2, rooted ancestor-edge path incidence congruence establishes D(T_1 box ... box T_r) ~=_Z D(K_{1,S_T}) (+) 0, and extends when S_T + s >= 2 to arbitrary tree-Hamming hybrids. Verified on 23,589 zero-float Python assertions.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Integral Smith Normal Forms of Distance
Matrices on Cartesian Products, Mixed Hamming
Graphs, and Arbitrary Tree–Hamming Hybrids
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
Distance matrices of graph Cartesian products G1 □ · · · □ Gd govern routing, metric em-
beddings, and critical-group invariants across N = ∏d k=1 nk vertices, yet their integral Smith
Normal Form (SNF) has previously been solved only piecemeal for special families such as hy-
percubes Qd and single trees (Graham–Pollak; Hou–Woo). Let M ∼=Z M ′ denote unimodular
congruence (M ′ = U M U ⊤, U ∈ GLN (Z)) and M ∼Z M ′ denote unimodular equivalence (M ′ =
U M V ). We establish three general reduction theorems over Z. First, for any d-tuple of integer
matrices A1, . . . , Ad (and hence all connected graphs Gk), the additive Cartesian tensor ⊞d k=1Ak
satisfies ⊞d k=1Ak ∼=Z A(A1, . . . , Ad) ⊕ 0N −1−∑(nk −1) via a Kronecker shear U = P ⨂d k=1 Unk
(det U = ±1), collapsing exponential dimension into additive factor size 1 + ∑d k=1(nk − 1). Sec-
ond, for arbitrary mixed Hamming graphs H(q1, . . . , qd) = Kq1 □· · ·□Kqd (d ≥ 2, qk ≥ 2), explicit
unimodular transformations isolate a (d + 1) × (d + 1) bordered core whose determinantal divisor
laws are solved in closed form: s1 = s2 = 1 (plus ∑(qk − 2) units), Dr = gcd|S|=r−2 ∏ j∈S qj
for 3 ≤ r ≤ d (equivalently vp(sr ) = vp(q)(r−2) prime-by-prime), and top invariant factor
sd+1 = ∆(q1, . . . , qd)/Dd where ∆ = ∑d k=1(qk − 1) ∏ j̸=k qj . Third, for arbitrary finite trees
T1, . . . , Tr (ni ≥ 2) with total edge count ST = ∑r i=1(ni − 1) ≥ 2, rooted ancestor-edge path
incidence congruence establishes D(T1 □ · · · □ Tr ) ∼=Z D(K1,ST ) ⊕ 0∏ ni −1−ST with universal
invariant factors (12, 2ST −2, 2ST , 0...), and extends when ST + s ≥ 2 to arbitrary tree–Hamming
hybrids D(T1□· · ·□Tr □Kq1 □· · ·□Kqs ) ∼=Z A(D(K2)×ST , D(Kq1 ), . . . , D(Kqs ))⊕0∆0 . All claims
are corroborated by exact-integer Python checks (72 benchmark configurations totaling 23,589
elementwise/invariant assertions, ast_floats = 0, ast_divs = 0) alongside 16 Lean 4.36.0
auxiliary scalar/determinant arithmetic checks under -DwarningAsError=true.
1 Introduction
Let G = (V, E) be a finite connected simple graph with shortest-path distance matrix D(G) ∈
Z|V |×|V |. We write M ∼=Z M ′ when M ′ = U M U ⊤ for U ∈ GLN (Z) (unimodular congruence) and
M ∼Z M ′ when M ′ = U M V for U, V ∈ GLN (Z) (unimodular equivalence), which preserves the
Smith Normal Form SNF(M ) = (s1, s2, . . . , sN ) (si | si+1, or 0). Over Q, Graham and Pollak’s
formula det D(T ) = (−1)n−1(n−1)2n−2 holds for every n-vertex tree T [1]. Over Z, Hou and Woo [2]
proved that trees satisfy SNF(D(T )) = (12, 2n−3, 2(n−1)) for all n ≥ 3 (while SNF(D(K2)) = (1, 1))
alongside exact reductions for cycles, wheels, and complete multipartite graphs, while Bapat and
Sivasubramanian [3] extended tree-distance SNFs to four-point condition matrices and Aalipour et
1
AIRR.SCIENCE  ·  ARR-2026-6DW6TP5GA69CWAZZ v1  [math.CO]  4 Dec 2026

al. [4] analyzed real distance spectra and determinants of structured graph classes. Still, closed-
form integral SNFs for multi-factor Cartesian distance products G1 □ · · · □ Gd, heterogeneous mixed
Hamming products Kq1 □ · · · □ Kqd , and hybrid tree–Hamming products remained open in general.
Cartesian products G1 □ · · · □ Gd multiply vertex counts exponentially (N = ∏d k=1 nk), yet
metric distance decomposes additively across coordinates:
D(G1 □ · · · □ Gd)
[
(u1, . . . , ud), (v1, . . . , vd)
]
=
d∑
k=1
D(Gk)[uk, vk]. (1)
Notice that (1) is an instance of the Cartesian additive tensor
⊞d k=1Ak :=
d∑
k=1
Jn1 ⊗ · · · ⊗ Jnk−1 ⊗ Ak ⊗ Jnk+1 ⊗ · · · ⊗ Jnd ,
where Jm = 1m1⊤ m ∈ Zm×m is the all-ones matrix and Ak ∈ Znk ×nk need not even be symmetric
or zero-diagonal. In this paper we exploit a single canonical Kronecker change of basis over Z to
solve the entire integral equivalence theory of three large graph-product classes simultaneously.
1.1 Contributions
1. Universal Multi-Factor Arrow-Core Collapse (Theorem 2.2): For arbitrary integer
matrices A1, . . . , Ad of sizes nk ≥ 1, ⊞d k=1Ak is explicitly unimodularly congruent (U M U ⊤)
to an arrow-block core A(A1, . . . , Ad) of dimension 1 + ∑d k=1(nk − 1) padded with N − 1 −∑d
k=1(nk − 1) exact zero rows and columns.
2. Arbitrary Mixed Hamming Graphs Kq1 □ · · · □ Kqd (Theorem 3.2): We prove an
explicit unimodular equivalence to I∑(qk −2) ⊕ Md+1(q1, . . . , qd) ⊕ 0∆0 , determine det Md+1
exactly, and prove by a two-sided Bezout–minor argument that Dr = gcd|S|=r−2
∏
j∈S qj for
3 ≤ r ≤ d, solving homogeneous H(d, q) and Qd immediately.
3. Universal Tree-Product Isomorphism & Hybrid Law (Theorem 4.1): Via rooted
ancestor-edge path incidence congruence R−⊤ k BkR−1 k = −2Ink −1, every tree product T1 □
· · · □ Tr (ST ≥ 2) collapses congruently to the single star K1,ST (ST = ∑(ni − 1)), and for
ST + s ≥ 2 arbitrary tree–Hamming hybrids T1 □ · · · □ Tr □ Kq1 □ · · · □ Kqs are unimodularly
congruent over Z to the arrow core A(D(K2)×ST , D(Kq1 ), . . . , D(Kqs )) ⊕ 0∆0 .
2 Universal Multi-Factor Cartesian Arrow-Core Collapse
Fix ordered factor dimensions n1, . . . , nd ≥ 1 with product N = ∏d k=1 nk, and fix an arbitrary root
vertex 0 ∈ {0, . . . , nk − 1} in each factor. For any m ≥ 1, define the unimodular lower-triangular
shear matrix Um ∈ SLm(Z) by
(Um)0,j = δ0,j , (Um)i,j = δi,j − δ0,j (1 ≤ i ≤ m − 1).
Form the Kronecker tensor product ~U = Un1 ⊗ · · · ⊗ Und ∈ SLN (Z), whose determinant satisfies
det ~U = ∏d k=1(det Unk )N/nk = 1. Partition multi-indices α = (α1, . . . , αd) ∈ ∏d k=1{0, . . . , nk − 1}
into three subsets:
• the global root 0 = (0, . . . , 0),
2

• the k-th coordinate spine Sk = {α : αk ⁄= 0 and αj = 0 for all j ⁄= k} (|Sk| = nk − 1),
• the off-spine complement Ω≥2 = {α : |{k : αk ⁄= 0}| ≥ 2} (|Ω≥2| = N − 1 − ∑d k=1(nk − 1)).
Let P ∈ ZN ×N be the permutation matrix ordering rows as (0, S1, . . . , Sd, Ω≥2), and set U = P ~U ,
so det U = ±1.
Definition 2.1 (Arrow-Block Core). Given matrices A1 ∈ Zn1×n1 , . . . , Ad ∈ Znd×nd , define the
(1 + ∑d k=1(nk − 1))-square arrow-block core A(A1, . . . , Ad) in block order (0, S1, . . . , Sd) by
A(A1, . . . , Ad) =


a00 d⊤ 1 d⊤ 2 · · · d⊤ d
˜d1 B1 0 · · · 0
˜d2 0 B2 · · · 0
... ... ... . . . ...
˜dd 0 0 · · · Bd

 ,
where a00 = ∑d k=1(Ak)0,0, (dk)i = (Ak)0,i − (Ak)0,0, ( ˜dk)i = (Ak)i,0 − (Ak)0,0, and (Bk)i,j =
(Ak)i,j − (Ak)i,0 − (Ak)0,j + (Ak)0,0 for 1 ≤ i, j ≤ nk − 1.
Theorem 2.2 (Universal Cartesian Arrow-Core Collapse). For all integers d ≥ 1 and all matrices
Ak ∈ Znk ×nk (1 ≤ k ≤ d), writing M = ⊞d k=1Ak, the explicit unimodular congruence C = U M U ⊤
satisfies
U
(
⊞d k=1Ak
)
U ⊤ = A(A1, . . . , Ad) ⊕ 0N −1−∑d k=1(nk −1). (2)
Consequently, for any connected graphs G1, . . . , Gd on n1, . . . , nd vertices,
D(G1 □ · · · □ Gd) ∼Z A(D(G1), . . . , D(Gd)) ⊕ 0N −1−∑d k=1(nk −1),
and rank(D(G1 □ · · · □ Gd)) ≤ 1 + ∑d k=1(nk − 1).
Proof. Because Um1m = e(m) 0 (since (Um1m)0 = 1 and (Um1m)i = 1 − 1 = 0 for i ≥ 1), every
all-ones tensor factor collapses to a single basis rank-1 projector e0e⊤ 0 under congruence by Um:
UmJmU ⊤ m = e(m) 0 (e(m) 0 )⊤. By bilinearity of Kronecker products,
~U
(
⊞d k=1Ak
)
~U ⊤ =
d∑
k=1
(
e(n1) 0 (e(n1) 0 )⊤) ⊗ · · · ⊗ ( Unk AkU ⊤ nk ) ⊗ · · · ⊗ ( e(nd) 0 (e(nd) 0 )⊤) .
In the k-th summand, an entry indexed by (α, β) vanishes identically whenever either αj ⁄= 0 or
βj ⁄= 0 for any j ⁄= k. In particular:
1. Any index α ∈ Ω≥2 has at least two nonzero coordinates, so for every k ∈ {1, . . . , d} at least
one j ⁄= k satisfies αj ⁄= 0. Thus every row and column in Ω≥2 is identically zero across all d
summands.
2. For α ∈ Sk and β ∈ Sℓ with k ⁄= ℓ, every summand m ∈ {1, . . . , d} satisfies either m ⁄= k (so
αk ⁄= 0 kills summand m) or m ⁄= ℓ (so βℓ ⁄= 0 kills summand m), leaving every off-diagonal
(Sk, Sℓ) block identically zero.
3. Within summand k, only rows/columns in {0} ∪ Sk survive, producing a00 = ∑ k(Ak)0,0 at
(0, 0), d⊤ k and ˜dk on the borders, and (Unk AkU ⊤ nk )i,j = (Ak)i,j − (Ak)i,0 − (Ak)0,j + (Ak)0,0 =
(Bk)i,j on Sk × Sk.
Applying the permutation P gives (2) verbatim. Setting Ak = D(Gk) gives a00 = 0, ˜dk = dk, and
the rank bound.
3

0 2 4 6 8 10
Transformed index
0
2
4
6
8
10 Transformed index
(D1, D2)
(6 × 6 core)
06 × 6
(a) Explicit Shear Collapse U D(P3 □ C4) UT
P3 □ K4 H(3, 4)
K3 □ C4 □ P3 Bin7 □ Deep8 K4^□4 H(6,6,10,15)
101
102
103
104
Matrix dimension (log scale)
6
10 8
14 13
34
(b) Rank Upper Bound vs. Ambient Dimension N
Ambient N = ∏nk
Arrow-core bound 1 + ∑(nk − 1)
−4
−3
−2
−1
0
1
2
3
4
Entry value
Figure 1: (a) Literal zero annihilation outside the 6×6 arrow core A(D(P3), D(C4)) under U D(P3 □
C4)U ⊤. (b) Exponential ambient matrix dimension N = ∏ nk compared against the sharp arrow-
core rank ceiling 1 + ∑(nk − 1) across benchmark Cartesian products.
3 Mixed and Homogeneous Hamming Distance SNF
Let H(q1, . . . , qd) := Kq1 □ · · · □ Kqd (d ≥ 1, integers qk ≥ 2). Each factor distance matrix
D(Kq) = Jq − Iq yields in Definition 2.1 a border vector dk = 1qk −1 and diagonal block
(Bk)i,j = (1 − δij ) − 1 − 1 + 0 = −(Iqk −1 + Jqk −1)i,j .
Let Md+1(q1, . . . , qd) ∈ Z(d+1)×(d+1) be the bordered asymmetric diagonal matrix indexed by
{0, 1, . . . , d}:
Md+1(q1, . . . , qd) =


0 1 1 · · · 1
q1 − 1 −q1 0 · · · 0
q2 − 1 0 −q2 · · · 0
... ... ... . . . ...
qd − 1 0 0 · · · −qd

 . (3)
Lemma 3.1 (Unimodular Clique-Block Collapse). For every d ≥ 1 and q1, . . . , qd ≥ 2, the arrow
core A(D(Kq1 ), . . . , D(Kqd )) is unimodularly equivalent over Z to I∑d k=1(qk −2) ⊕ Md+1(q1, . . . , qd).
Proof. Inspect each (qk −1)-dimensional block Sk with local coordinates {1, . . . , m} (m = qk −1 ≥ 1).
For m = 1 (qk = 2), the block contributes qk − 2 = 0 unit diagonal entries and already equals
[qk − 1, −qk] in spine position k with border entry 1. For m ≥ 2, execute three unimodular moves
within block k and column 0:
1. Add rows 1, . . . , m − 1 of block k into row m of block k: border entry m changes from 1 to
m = qk − 1, and every entry of row m in block k becomes − ∑m i=1(δij + 1) = −(m + 1) = −qk.
2. Subtract column m from columns 1, . . . , m − 1 inside block k: border row 0 in block k turns
from 1⊤ m into (0, . . . , 0, 1); row m turns from −qk1⊤ m into (0, . . . , 0, −qk); and for 1 ≤ i, j ≤
m − 1, (−(I + J))i,j − (−(I + J))i,m = −δij . Meanwhile column 0 in row i < m remains 1
and column m in row i < m remains −1.
4

3. Add columns 1, . . . , m − 1 into column 0 and subtract columns 1, . . . , m − 1 from column m
using the post-Step-2 columns C′ j = −e(k) j (1 ≤ j ≤ m − 1). Because each C′ j vanishes on
rows 0, m, and all blocks ℓ ⁄= k, adding ∑m−1 j=1 C′ j to column 0 and subtracting ∑m−1 j=1 C′ j from
column m zeroes both column 0 and column m in all rows 1 ≤ i ≤ m − 1 without disturbing
row 0 or row m. Negating rows 1, . . . , m − 1 turns −Im−1 into +Im−1.
Permuting all ∑d k=1(qk − 2) isolated 1 × 1 unit blocks first and ordering the remaining 1 + d
rows/columns as (0, m1, . . . , md) yields I∑(qk −2) ⊕ Md+1(q1, . . . , qd) with unimodular left/right mul-
tipliers | det UH | = | det VH | = 1.
Theorem 3.2 (Exact SNF of Mixed and Homogeneous Hamming Graphs). Let d ≥ 2, q1, . . . , qd ≥
2, and N = ∏d k=1 qk. Define the global determinant factor
∆(q1, . . . , qd) :=
d∑
k=1
(qk − 1)
d∏
j=1
j̸=k
qj .
Then the invariant factors of Md+1(q1, . . . , qd) satisfy s1 = s2 = 1, Dr := ∏r i=1 si is given for all
3 ≤ r ≤ d by
Dr(Md+1) = gcd
S⊆{1,...,d}
|S|=r−2
∏
j∈S
qj , (4)
and Dd+1(Md+1) = | det Md+1| = ∆(q1, . . . , qd), so sd+1 = ∆(q1, . . . , qd)/Dd (with D2 = 1 directly
at d = 2). Equivalently, at each prime p, ordering vp(q(1)) ≤ vp(q(2)) ≤ · · · ≤ vp(q(d)) gives
vp(sr) = vp(q(r−2)) for 3 ≤ r ≤ d. In particular:
(i) For any homogeneous Hamming graph H(d, q) = K□d q (d ≥ 2, q ≥ 2),
SNF
(
D(H(d, q))
)
=
(
1d(q−2)+2, qd−2, dq(q − 1), 0qd−1−d(q−1)) .
(ii) For the d-dimensional hypercube Qd = H(d, 2) (d ≥ 2), SNF(D(Qd)) = (12, 2d−2, 2d, 02d−d−1).
Proof. By Theorem 2.2 and Lemma 3.1, D(H(q1, . . . , qd)) ∼Z I∑(qk −2) ⊕ Md+1 ⊕ 0N −1−∑(qk −1).
Since sr = Dr/Dr−1 where Dr is the gcd of all r × r minors of Md+1:
• Cases r = 1, 2: Entry (0, 1) = 1 gives D1 = 1. For r = 2, choosing rows {0, 1} and
columns {0, 2} yields det
( 0 1
q1 − 1 0
)
= −(q1 − 1), while rows {0, 1} and columns {1, 2} yield
det
( 1 1
−q1 0
)
= q1. Since gcd(q1 − 1, q1) = 1, D2 = 1 unconditionally.
• Lower divisibility (gr−2 | Dr for 3 ≤ r ≤ d): Let gr−2 = gcd|S|=r−2
∏
j∈S qj . In Md+1,
deleting row 0 and column 0 leaves the purely diagonal matrix − diag(q1, . . . , qd). Expanding
any r × r minor of Md+1 along row 0 (if present) and column 0 (if present) shows that every
nonzero term chooses at least r − 2 indices from {1, . . . , d} whose diagonal entries multiply
to ± ∏ j∈T qj with |T | ≥ r − 2. Since every |T |-product is a multiple of an (r − 2)-product,
gr−2 divides every r × r minor and hence gr−2 | Dr.
5

p = 2 p = 3 p = 5
0
1
2
Exact p-adic exponent vp(sr)
SNF = (132, 6, 3150, 05366)
(a) Local Valuation Law for K6 □ K6 □ K10 □ K15
vp(sr = 3) = vp(q)(1)
vp(sr = 4) = vp(q)(2)
vp(sr = 5) = vp(Δ/D4)
2 3 4 5 6 7
Clique size q in homogeneous Hamming graph H(d, q)
0
25
50
75
100
125
150
175
Top invariant factor sd + 1
(b) Homogeneous Top Factor sd + 1 = d q(q − 1)
d = 2: sd + 1 = 2q(q − 1)
d = 3: sd + 1 = 3q(q − 1)
d = 4: sd + 1 = 4q(q − 1)
Figure 2: (a) Prime-by-prime sorted p-adic valuation law vp(sr) = vp(q)(r−2) illustrated on
H(6, 6, 10, 15), yielding SNF = (132, 6, 3150, 05366). (b) Exact top invariant factor scaling sd+1 =
dq(q − 1) in homogeneous Hamming graphs.
• Upper divisibility (Dr | gr−2 for 3 ≤ r ≤ d): Fix any subset S ⊆ {1, . . . , d} of cardinality
|S| = r − 2. Since r ≤ d, |S| ≤ d − 2, so there exist two distinct indices a, b ∈ {1, . . . , d} \ S.
Consider the two r × r submatrices on rows R = {0, a} ∪ S. In Md+1[R, {0, b} ∪ S], column b
has a single nonzero entry 1 (at row 0), and after deleting row 0 and column b, row a has a
single nonzero entry qa − 1 (at column 0); hence successive Laplace expansion along column
b and row a gives
det Md+1[R, {0, b} ∪ S] = ±(qa − 1)
∏
j∈S
(−qj ) = ±(qa − 1)
∏
j∈S
qj .
Similarly, in Md+1[R, {a, b} ∪ S], column b has a single nonzero entry 1 (at row 0), after whose
deletion row a has a single nonzero entry −qa (at column a), giving
det Md+1[R, {a, b} ∪ S] = ±(−qa)
∏
j∈S
(−qj ) = ±qa
∏
j∈S
qj .
By the Bezout identity qaP − (qa − 1)P = P , the gcd of these two explicit r × r minors equals∏
j∈S qj . Taking gcd over all (r − 2)-subsets S yields Dr | gr−2, proving (4).
• Determinant Dd+1: Expanding det Md+1 along column 0 (or taking the Schur complement of
− diag(q1, . . . , qd)) gives det Md+1 = (−1)d ∑d k=1(qk − 1) ∏ j̸=k qj = (−1)d∆(q1, . . . , qd).
At any prime p, vp(Dr) = min|S|=r−2
∑
j∈S vp(qj ) = ∑r−2 t=1 vp(q(t)), whence vp(sr) = vp(q(r−2)).
When q1 = · · · = qd = q, Dr = qr−2 (3 ≤ r ≤ d) and ∆ = d(q − 1)qd−1, giving s3 = · · · = sd = q
and sd+1 = ∆/qd−2 = dq(q − 1), establishing (i) and q = 2 specialization (ii).
4 Universal Tree-Product Isomorphism and Hybrids
We now show that the arrow-core block (dk, Bk) of every finite tree is integrally congruent to
(1nk −1, −2Ink −1), completely erasing combinatorial tree topology.
6

Theorem 4.1 (Universal Tree-Product Isomorphism & Hybrid Law). Let T1, . . . , Tr (r ≥ 1) be
arbitrary finite trees on n1, . . . , nr ≥ 2 vertices with total edge count ST = ∑r i=1(ni − 1), and let
Kq1 , . . . , Kqs (s ≥ 0, qj ≥ 2) be arbitrary complete graphs with N = (∏r i=1 ni)(∏s j=1 qj ). Then:
(i) ( Single-Tree Congruence) For any tree T on n ≥ 2 vertices in topological BFS ordering
0, 1, . . . , n − 1 rooted at 0 (so p(v) < v), let R ∈ Z(n−1)×(n−1) be the upper-triangular ancestor-
path incidence matrix (Ru,v = 1 iff u ≤ v lies on the unique 0–v path in T ). Then R ∈
SLn−1(Z) and
R−⊤dT = 1n−1, R−⊤BT R−1 = −2In−1.
(ii) ( Pure Multi-Tree Star Collapse) Whenever ST ≥ 2, every Cartesian product of trees is uni-
modularly congruent to the distance matrix of a single star K1,ST :
D(T1 □ · · · □ Tr) ∼=Z D(K1,ST ) ⊕ 0∏ ni−1−ST ,
SNF
(
D(T1 □ · · · □ Tr)
)
=
(
12, 2ST −2, 2ST , 0 ∏ ni−1−ST ) .
(iii) ( Hybrid Tree–Hamming Law) Whenever ST + s ≥ 2, replacing all r tree factors by QST =
K□ST 2 inside the arrow core preserves integral congruence:
D
(
T1 □ · · · □ Tr □ Kq1 □ · · · □ Kqs
) ∼=Z A ( D(K2)×ST , D(Kq1 ), . . . , D(Kqs ) ) ⊕ 0∆0 , (5)
where ∆0 = N − 1 − ST − ∑s j=1(qj − 1), so its exact nonzero SNF matches the nonzero part
of SNF
(
D(H(2(ST ), q1, . . . , qs)) ) from Theorem 3.2.
Proof. Because vertex 0 is the root and every vertex v ≥ 1 has parent p(v) < v, every u on the
0–v path P (0, v) satisfies u ≤ v, so Ru,v = 0 for u > v: R is upper-triangular with unit diagonal
(det R = 1). Explicitly, (R−1)w,v = δw,v − δw,p(v) for w, v ∈ {1, . . . , n − 1}. Because every vertex
u has (dT )u = DT (0, u) = depth(u) = |P (0, u)| = ∑n−1 w=1 Rw,u, we have dT = R⊤1n−1, hence
R−⊤dT = 1n−1. Moreover, for any u, v ≥ 1, the tree metric satisfies
DT (u, v) = depth(u) + depth(v) − 2 depth(lca(u, v)),
where depth(lca(u, v)) = |P (0, u) ∩ P (0, v)| = (R⊤R)u,v. Hence (BT )u,v = DT (u, v) − depth(u) −
depth(v) = −2(R⊤R)u,v, giving R−⊤BT R−1 = −2In−1 and proving (i).
Applying block-diagonal congruence W = diag(1, R−⊤ 1 , . . . , R−⊤ r , I) to A in Theorem 2.2 re-
places all r tree blocks simultaneously by the single bordered diagonal block (1ST , −2IST ). For
pure tree products (s = 0), that core is literally A(D(K1,ST )), whose ST diagonal −2 entries
coincide with ST copies of K2 (since qk = 2 gives [qk − 1, −qk] = [1, −2] in (3)). Substituting
into Theorem 3.2(ii) with d = ST yields SNF = (12, 2ST −2, 2ST , 0...) for (ii), and substituting
q = (2(ST ), q1, . . . , qs) proves (iii).
5 Exact Computational & Formal Verification
All numerical benchmarks (72 Cartesian configurations spanning N ≤ 5,400, totaling 23,589 ele-
mentwise and invariant assertions) are verified without floating-point arithmetic (ast_floats = 0,
ast_divs = 0) by verify_f131_cartesian_distance_hamming_snf.py, matching direct Bareiss
determinants and explicit unimodular factors. Complementing the analytical proofs, CartesianDistanceHammingSNFCore.lean
proves 16 auxiliary scalar ring identities and fixed numerical determinantal/product checks under
Lean 4.36.0 (-DwarningAsError=true) with axioms confined to [propext, Quot.sound] (without
formalizing matrices, graphs, or SNFs). Representative benchmarks appear in Table 1.
7

4 6 8 10 12
Total edge count ST =
r
∑
k = 1
(nk − 1)
5
10
15
20
25Invariant factor / rank value
Identical across paths,
stars, caterpillars,
binary trees
(a) Universal Star Collapse D(∏ □ Tk) ∼ ℤD(K1, ST) ⊕ 0
Top factor 2ST
Repeated factor 2 (mult.\ ST − 2)
Active rank ST + 1
101 102 103
Top invariant factor stop (log scale)
P4 □ K3
Fork5 □ P3 □ K4
K1,3 □ Cat6 □ K4 □ K6
Bin7 □ K3 □ K6 □ K9
stop = 26 (21)
stop = 30 (25)
stop = 134 (28)
stop = 582 (24, 61)
(b) Hybrid Reduction T1 □ ⋯ □ Tr ↦ QST
Figure 3: (a) Topology invariance across pure multi-tree products: every tree tuple of total edge
count ST shares the exact spectrum of K1,ST . (b) Hybrid tree–Hamming reductions verified in
f131_exact_verification.json via T1 □ · · · □ Tr ↦→ QST .
Table 1: Exact verified nonzero SNF profiles across mixed Hamming, multi-tree, and hybrid prod-
ucts.
Product Graph N = ∏ nk Core Size Verified Nonzero SNF(D)
P3 □ C4 (C4 ∼= Q2) 12 6 (12, 22, 8)
H(3, 4) = K□3 4 64 10 (18, 4, 36)
H(6, 6, 10, 15) 5,400 34 (132, 6, 3150)
Bin7 □ Deep8 (ST = 13) 56 14 (12, 211, 26)
P4 □ K3 (ST = 3) 12 6 (14, 2, 26)
Fork5 □ P3 □ K4 (ST = 6) 60 10 (14, 25, 30)
K1,3 □ Cat6 □ K4 □ K6 (ST = 8) 576 17 (18, 28, 134)
Bin7 □ K3 □ K6 □ K9 (ST = 6) 1,134 22 (116, 24, 6, 582)
References
[1] R. L. Graham and H. O. Pollak, On the addressing problem for loop switching, Bell System
Technical Journal 50 (1971), 2495–2519.
[2] Y. Hou and C. Woo, Distance unimodular equivalence of graphs, Linear and Multilinear Algebra
56(6) (2008), 611–626.
[3] R. B. Bapat and S. Sivasubramanian, Smith Normal Form of a distance matrix inspired by the
four-point condition, Linear Algebra and its Applications 603 (2020), 301–312.
[4] G. Aalipour, A. Abiad, Z. Berikkyzy, J. Cummings, J. De Silva, W. Gao, K. Heysse, L. Hogben,
F. H. J. Kenter, J. C.-H. Lin, and M. Tait, On the distance spectra of graphs, Linear Algebra
and its Applications 497 (2016), 66–87.
8
