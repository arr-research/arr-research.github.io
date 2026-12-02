# ARR-2026-72QT3JERPK84DVKA

EXACT SCHUR-COMPLEMENT ZERO-IMS OVERLAPPING-PATCH
SPECTRAL BOUNDS AND ZERO-SLACK CONVERSE, THE ALL-SU(N)
POLAR-AVERAGING PARALLELOGRAM LAW, AND THE EXACT 4D D4
RADIAL-TREE TRIANGLE-DEPTH LAW
LLUIS ERIKSSON
Abstract. We prove three analytical theorems targeting small-field coercivity, block-spin holo-
nomy fluctuation bounds, and local spanning-tree gauge control in four-dimensional lattice Yang–
Mills theory. First (Theorem 2.1), for any translation-invariant Hermitian operator H = ∑
c∈Λc H(w)
Pc
decomposed over congruent overlapping patches Pc = Cc ⊔Bc using orbit-normalized nonneg-
ative term weights (producing an exact decomposition with zero IMS commutator error), we
prove that for every diagonal boundary shift ∆B satisfying ABB + ∆B ≻0, a single finite core-
cell Schur complement yields the volume-uniform infinite-lattice spectral lower bound λmin(H) ≥
λmin
(
S(∆B) −diagf∈C0(∑
e∈B0: orb(e)=f δe)
)
. On staggered two-site chains with strictly positive
ground state v = (va, vb)⊤, we prove an exact zero-slack converse: choosing δ∗= J2(vb/va −1) re-
covers 100% of the exact infinite-volume gap from a single 1-cell patch (6−
√
13 vs. naive Neumann
5−2
√
2, a +10.26% gain; and 9−4
√
2 vs. 7−2
√
5, a +32.25% gain). Second (Theorem 3.1), for any
M ≥2 unitary matrices U1, . . . , UM ∈U(N) (in particular SU(N)) with sum S = ∑M
a=1 Ua = W|S|
(W ∈U(N)) and relative holonomies Ma := UaW †, we prove the exact Polar-Averaging Par-
allelogram Identity ∑M
a=1 ∥Ma −IN∥2
HS ≡2
(
MN −Tr(|S|)
)
(specializing on SU(2) ∼= S3(1) to
∑M
a=1 ∥Ma −I∥2
2 ≡2(M −r)), establishing an exact (M −1)-fold small-angle improvement over
naive M maxa ∥Ma −I∥2
2 bounds (3× for M = 4 OS-RP spatial, 5× for M = 6 4D D4, 7× for
M = 8 4D Z4) and closed-form finite-angle gains Rorth(M) = M(1 −1/r)/(M −r) at θ = π/2.
Third (Theorem 4.1), for every radial spanning tree on the 4D D4 Euclidean balls B√
2(0) (25 sites,
120 edges) and B2(0) (49 sites, 264 edges), we prove that the Bellman–Ford triangle-closing depth
Ntri(e) has an invariant, parent-independent distribution: {0 : 24, 1 : 96} (mean 4/5) on B√
2(0),
and {0 : 48, 1 : 96, 2 : 96, 3 : 0, 4 : 24} on B2(0) (mean 16/11 over all edges, 16/9 over off-tree
edges, exact octahedral gap at depth 3, max depth 4). All 24 quantitative entries across Tables 1–3
are certified by a zero-float exact rational and 140-digit interval certifier, cross-checked by four
pytest tests and a zero-axiom Lean 4.36.0 kernel certificate.
1. Introduction
In Balaban’s multi-scale renormalization-group (RG) framework for four-dimensional pure lattice
Yang–Mills theory [8, 1, 2, 3], volume-uniform lower bounds on covariant fluctuation Hessians
require three distinct local-to-global control tools: (i) decomposing an infinite-volume operator
into finite patches without losing excessive positivity to Ismagilov–Morgan–Sigal (IMS) localization
commutators [6], (ii) bounding the squared fluctuation of M-path block-spin parallel-transport
averages around their polar unitary factor in SU(N), and (iii) bounding the number of elementary
plaquettes Ntri(e) needed to express every off-tree link in local spanning-tree axial gauge on a finite
Euclidean ball of 4D D4 [5].
Section 2 introduces a zero-IMS Schur-complement overlapping-patch theorem together with
an exact zero-slack converse on staggered two-site chains. Section 3 proves the all-SU(N) Polar-
Averaging Parallelogram Identity and its sharp (M −1)-fold outlier gain. Section 4 proves the exact
Date: December 2, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-72QT3JERPK84DVKA v1  [Mathematical physics]  2 Dec 2026

2
LLUIS ERIKSSON
parent-independent radial-tree triangle-depth law on B√
2(0) and B2(0) ⊂D4. Section 5 records
the three-tier verification protocol and explicit scope (Remark 5.1).
2. Schur-Complement Zero-IMS Overlapping-Patch Theorem and Zero-Slack
Converse
Let Λ be a finite periodic or infinite lattice with translation group Λc and fundamental core
cell C0 carrying mC scalar (or vector-block) degrees of freedom. Suppose a translation-invariant
Hermitian operator H on ℓ2(Λ) is written as an exact sum of congruent finite-patch operators
H =
∑
c∈Λc
H(w)
Pc ,
(1)
where each patch operator H(w)
Pc
= Π†
cH(w)
P0 Πc is the pullback from a formal reference patch P0 =
C0 ⊔B0 (with disjoint core C0 of scalar dimension mC and outer boundary B0; so (1) holds even
on minimal periodic lattices where Cc and Bc overlap modulo the period) obtained by assigning
nonnegative orbit-normalized weights ∑
t′∈orb(t)∩P0 wt′ = 1 to complete local interaction terms t
(incurring zero IMS commutator error). For each boundary index e ∈B0, let orb(e) ∈C0 denote
its unique Λc-equivalent core index. Partition the Hermitian patch operator H(w)
P0
on C0 ⊔B0 as
H(w)
P0 =
(
ACC
ACB
ABC
ABB
)
,
ACC = A†
CC,
ABB = A†
BB,
ABC = A†
CB.
(2)
Theorem 2.1 (Schur-Complement Zero-IMS Patch Lower Bound and Zero-Slack Converse).
(a) One-shot volume-uniform Schur lower bound. For any real diagonal boundary shift ∆B =
diag(δe : e ∈B0) such that ABB + ∆B ≻0, define the mC × mC Schur complement
S(∆B) := ACC −ACB(ABB + ∆B)−1ABC. Then on P0,
H(w)
P0
⪰block_diag
(
S(∆B), −∆B
)
,
(3)
and summing over c ∈Λc yields the exact volume-uniform lower bound
λmin(H) ≥λmin

S(∆B) −diagf∈C0
(
∑
e∈B0: orb(e)=f
δe
)


(∀|Λ| ≤∞).
(4)
(b) Exact zero-slack converse on staggered two-site chains. Consider the 2-site periodic/infinite
staggered chain (mC = 2, Cc = {ac, bc}) with µa, µb, J1, J2 > 0:
⟨ψ, Hψ⟩=
∑
c
[
µa|ψac|2 + µb|ψbc|2 + J1|ψac −ψbc|2 + J2|ψbc −ψac+1|2]
,
(5)
decomposed without IMS error into 1-cell patches Pc = {ac, bc} ⊔{ac+1} with ACC =
( µa+J1
−J1
−J1
µb+J1+J2
)
, ACB = (0, −J2)⊤, and ABB = (J2).
Let λ∗:= λmin(H(0)) and v =
(va, vb)⊤> 0 be the Perron–Frobenius ground eigenvalue and eigenvector of the k = 0 Bloch
matrix H(0) =
( µa+J1+J2 −(J1+J2)
−(J1+J2) µb+J1+J2
)
. Then λmin(H) = λ∗, and choosing the exact boundary
shift δ∗:= J2(vb/va −1) satisfies ABB + δ∗= J2(vb/va) > 0 and achieves exact zero slack
in (4):
λmin
(
S(δ∗) −diag(δ∗, 0)
)
≡λ∗= λmin(H).
(6)
In contrast, naive Neumann decoupling (δ = 0) incurs strictly positive slack whenever
µa̸ = µb: e.g., at (µa, µb, J1, J2) = (1, 5, 2, 1), λ∗= 6 −
√
13 beats naive Neumann 5 −2
√
2
by +10.26% (δ∗= (
√
13 −5)/3), and at (1, 9, 2, 2), λ∗= 9 −4
√
2 beats naive Neumann
7 −2
√
5 by +32.25% (Table 1).

ZERO-IMS SCHUR PATCH BOUNDS, POLAR PARALLELOGRAM LAW, AND D4 Ntri LAW
3
Proof. Part (a). Since ABB + ∆B ≻0, let R := (ABB + ∆B)1/2. Direct block multiplication [7]
gives
H(w)
P0 −block_diag
(
S(∆B), −∆B
)
=
(
ACBR−1
R
) (R−1ABC
R)
⪰0,
proving (3). Because H is a translation-invariant sum of congruent finite-range patch operators, H
is a bounded self-adjoint operator on ℓ2(Λ) with λmin(H) := inf σ(H). For any finitely supported
vector ψ (when |Λ| = ∞) or any vector ψ ∈ℓ2(Λ) (when |Λ| < ∞), substituting (3) into (1) yields
⟨ψ, Hψ⟩≥
∑
c∈Λc
(
⟨ψCc, S(∆B)ψCc⟩−
∑
e∈Bc
δe|ψe|2)
.
By Λc-translation invariance, each core index f ∈Cc receives exactly the sum −∑
e∈B0: orb(e)=f δe
from neighboring patches whose boundaries cover f. Regrouping cell by cell produces a block-
diagonal operator whose blocks are all identical to M(∆B) := S(∆B)−diagf∈C0(∑
e∈B0: orb(e)=f δe),
establishing (4) by density of finitely supported vectors in ℓ2(Λ).
Part (b). The Bloch fiber at momentum k ∈[−π, π) is H(k) =
( µa+J1+J2
−(J1+J2e−ik)
−(J1+J2eik)
µb+J1+J2
)
. Since
|J1+J2eik| ≤J1+J2 with equality at k = 0 and the trace is independent of k, the smaller eigenvalue
is minimized uniquely at k = 0, so λmin(H) = λ∗. Because H(0) has strictly negative off-diagonal
entries −(J1 + J2) < 0, its ground eigenvector v = (va, vb)⊤has strictly positive entries. Setting
δ∗:= J2(vb/va −1) gives J2 + δ∗= J2(vb/va) > 0, and the shifted core matrix is
M(δ∗) := S(δ∗) −diag(δ∗, 0) =
(
µa + J1 −δ∗
−J1
−J1
µb + J1 + J2 −
J2
2
J2+δ∗
)
.
Multiplying M(δ∗)v explicitly gives:
(M(δ∗)v)a = (µa + J1 + J2 −J2vb/va)va −J1vb = (µa + J1 + J2)va −(J1 + J2)vb = λ∗va,
(M(δ∗)v)b = −J1va +
(
µb + J1 + J2 −J2va/vb
)
vb = −(J1 + J2)va + (µb + J1 + J2)vb = λ∗vb.
Since M(δ∗) has strictly negative off-diagonal entries −J1 < 0 and strictly positive eigenvector
v > 0, Perron–Frobenius guarantees that λ∗is the minimum eigenvalue of M(δ∗), proving (6). For
naive Neumann decoupling (δ = 0), direct subtraction yields M(0) = S(0) = H(0) −J2
( 1 −1
−1 1
)
, so
testing on the ground eigenvector v = (va, vb)⊤> 0 of H(0) gives λmin(M(0)) ≤⟨v, M(0)v⟩/∥v∥2 =
λ∗−J2(va −vb)2/(v2
a + v2
b). Since H(0)(1, 1)⊤= (µa, µb)⊤, va = vb holds if and only if µa = µb;
thus whenever µa̸ = µb (with J2 > 0), va̸ = vb and λmin(M(0)) < λ∗incurs strictly positive slack.
Direct evaluation at (1, 5, 2, 1) and (1, 9, 2, 2) certifies Table 1.
□
3. All-SU(N) Polar-Averaging Parallelogram Law and Outlier Gains
In Balaban block-spin averaging [2], M parallel-transport paths U1, . . . , UM ∈U(N) (in partic-
ular SU(N)) are averaged by forming their matrix sum S := ∑M
a=1 Ua and projecting S onto its
unitary polar factor W ∈U(N) via the polar decomposition S = W|S|, where |S| := (S†S)1/2 ⪰0
[4]. Let Ma := UaW † ∈U(N) denote the relative holonomy of path a around the polar average.
On SU(2) ∼= S3(1) (identifying U = q0I + iq · σ with unit quaternion q ∈S3(1) ⊂R4), S = rW
with r := ∥∑M
a=1 qa∥2, Tr(|S|) = 2r, and ∥Ma −I2∥2
HS = 2∥Ma −I∥2
2.
Theorem 3.1 (All-SU(N) Polar-Averaging Parallelogram Law and Outlier Gains).
(a) Exact Polar-Averaging Parallelogram Identity. Let U1, . . . , UM ∈U(N) (M ≥2) have polar
decomposition S = ∑M
a=1 Ua = W|S| (W ∈U(N)) and relative holonomies Ma := UaW †.

4
LLUIS ERIKSSON
Then
M
∑
a=1
∥Ma −IN∥2
HS ≡2
(
MN −Tr(|S|)
)
,
(7)
M
∑
a=1
∥Ma −IN∥HS ≤
√
2M
(
MN −Tr(|S|)
)
.
On SU(2) ∼= S3(1) with r = ∥∑M
a=1 qa∥2 > 0, (7) reduces to the exact S3 identity
M
∑
a=1
∥Ma −I∥2
2 ≡2(M −r).
(8)
(b) Exact (M −1)-fold small-angle and orthogonal outlier gains. Consider the 1-outlier family
on SU(2) ∼= S3(1) with U1 = · · · = UM−1 = I and UM = (cos θ, sin θ, 0, 0) (θ ∈(0, π/2]).
Then r(θ) =
√
M2 −4(M −1) sin2(θ/2), the exact polar fluctuation sum is Σ(M, θ) =
2(M −r(θ)), and the naive uniform bound Nnaive(M, θ) := M maxa ∥Ma −I∥2
2 satisfies
maxa ∥Ma −I∥2
2 = 2(1 −cos ϕM) with cos ϕM = ((M −1) cos θ + 1)/r(θ). Their ratio obeys
lim
θ→0+
Nnaive(M, θ)
Σ(M, θ)
= M −1
(9)
(3× for M = 4 OS-RP spatial paths, 5× for M = 6 4D D4 paths, 7× for M = 8 4D Z4
staple paths). At the orthogonal angle θ = π/2, r =
√
(M −1)2 + 1 and cos ϕM = 1/r,
giving the exact closed-form finite-angle gain
Rorth(M) := Nnaive(M, π/2)
Σ(M, π/2)
= M(1 −1/r)
M −r
{
= 1 = M −1,
M = 2,
> M −1,
M ≥3
(10)
(3.2649×, 5.3534×, 7.3941× at M = 4, 6, 8; Table 2).
Similarly, for a symmetric pair
U1,2 = e±i(θ/2)σ3 at θ = π/2, the pairwise diameter bound 2∥U1 −U2∥2
2 = 4 (which upper-
bounds Σ(2, π/2) since ∥Ma −I∥2 = ∥Ua −W∥2 ≤∥U1 −U2∥2 when U1 · U2 ≥0) exceeds
Σ(2, π/2) = 4 −2
√
2 by the exact factor 2 +
√
2 ≈3.4142×.
Proof. Part (a). Since Ma ∈U(N), ∥Ma −IN∥2
HS = Tr((M†
a −IN)(Ma −IN)) = 2N −2 Re Tr(Ma).
Summing over a = 1, . . . , M yields ∑M
a=1 ∥Ma−IN∥2
HS = 2MN −2 Re Tr(SW †). Because S = W|S|,
SW † = W|S|W † is unitarily similar to the positive-semidefinite matrix |S|, so Re Tr(SW †) =
Tr(|S|), proving the identity in (7). Cauchy–Schwarz over a = 1, . . . , M gives the ℓ1 inequality, and
substituting ∥Ma −I2∥2
HS = 2∥Ma −I∥2
2 and Tr(|S|) = 2r gives (8).
Part (b).
For S = (M −1 + cos θ, sin θ, 0, 0), r(θ)2 = (M −1)2 + 2(M −1) cos θ + 1 =
M2−4(M−1) sin2(θ/2), whence Σ(M, θ) = 2(M−r) = 8(M−1) sin2(θ/2)/(M+r) = M−1
M θ2+O(θ4).
The angle ϕM between UM and W = S/r satisfies cos ϕM = (UM · S)/r = ((M −1) cos θ + 1)/r
and sin ϕM = ((M −1)/r) sin θ (which strictly exceeds the angle of U1 = · · · = UM−1 whenever
M ≥3, and equals it at M = 2), giving 1 −cos ϕM = 1
2ϕ2
M + O(θ4) = (M−1)2
2M2 θ2 + O(θ4). Thus
Nnaive(M, θ) = 2M(1−cos ϕM) = (M−1)2
M
θ2+O(θ4), proving (9). Setting θ = π/2 yields r =
√
k2 + 1
with k := M −1 ≥1 and cos ϕM = 1/r, giving Rorth(M) = (k+1)(r−1)
r(k+1−r) . At k = 1 (M = 2), r =
√
2
yields Rorth(2) = 1 = M −1. For k ≥2 (M ≥3), since r < k + 1, Rorth(M) > k is equivalent to
k3 −1 > (k2 −1)
√
k2 + 1, which holds strictly because k3 −1 > 0 and (k3 −1)2 −(k2 −1)2(k2 +1) =
k2(k −1)2 > 0, proving (10). For M = 2 with U1,2 = e±i(π/4)σ3 = (cos π
4 , 0, 0, ± sin π
4 ), r =
√
2,
Σ = 4 −2
√
2, and ∥U1 −U2∥2
2 = 2, giving 4/(4 −2
√
2) = 2 +
√
2.
□

ZERO-IMS SCHUR PATCH BOUNDS, POLAR PARALLELOGRAM LAW, AND D4 Ntri LAW
5
4. Exact 4D D4 Radial-Cone Spanning-Tree Triangle-Depth Law
In local spanning-tree axial gauge on a finite Euclidean ball BR(0) ⊂D4 rooted at the origin 0,
a tree gauge sets Ue = I on every edge e ∈Trad of a radial spanning tree Trad (connecting every
x ∈BR(0) \ {0} to a nearest neighbor p(x) ∈BR(0) with ∥p(x)∥2 < ∥x∥2). Every off-tree link
holonomy Ue is then controlled by Ntri(e) elementary triangular plaquettes via the exact Bellman–
Ford triangle-closing recursion over all 3-edge triangles ∆= {e, e′, e′′} in the nearest-neighbor graph
of BR(0):
Ntri(e) = 0
(e ∈Trad),
Ntri(e) =
min
∆={e,e′,e′′}⊂BR(0)
(
1 + Ntri(e′) + Ntri(e′′)
)
(e /∈Trad).
(11)
Because every triangle step adds +1 > 0 and every edge of B2(0) is triangle-reachable from Trad,
(11) admits a unique finite nonnegative solution (the Bellman–Ford least fixed point).
Theorem 4.1 (Parent-Independent Ntri Law on B√
2(0) and B2(0) ⊂D4). Let Trad be any radial
spanning tree on the 4D D4 balls B√
2(0) or B2(0) (where each shell-2 vertex u ∈Φ∗(2D∗
4) =
{±2eµ} ∪{(±1, ±1, ±1, ±1)} independently selects any one of its 6 shell-1 nearest neighbors p(u) ∈
Φ(D4) as parent).
(a) Shell-1 ball B√
2(0) (25 sites, 120 edges).
Every radial spanning tree has 24 tree edges
(Ntri = 0) and 96 equatorial shell-1 edges, every one of which satisfies Ntri(e) = 1, giving
exact mean depth 96/120 = 4/5.
(b) Shell-2 ball B2(0) (49 sites, 264 edges). Independent of the 624 possible choices of radial
spanning tree Trad, the exact triangle-closing depth histogram on B2(0) is
{
0 : 48, 1 : 96, 2 : 96, 3 : 0, 4 : 24
}
,
(12)
with an exact octahedral depth gap at depth 3 (zero edges with Ntri = 3), maximum depth
maxe∈B2(0) Ntri(e) = 4, exact overall mean depth 384/264 = 16/11, and exact off-tree mean
depth 384/216 = 16/9 (Table 3).
Proof. Part (a). The ball B√
2(0) = {0} ∪Φ(D4) has 1 + 24 = 25 vertices. Every r ∈Φ(D4) has
unique radial parent 0 (giving 24 tree edges with Ntri = 0) and 8 nearest neighbors in Φ(D4) (giving
1
2 · 24 · 8 = 96 shell-1 edges, totaling 120 edges). Each shell-1 edge e = {r1, r2} closes the triangle
{0, r1, r2} with two tree edges, so Ntri(e) = 1 + 0 + 0 = 1, giving mean 96/120 = 4/5.
Part (b). The ball B2(0) = {0} ∪Φ(D4) ∪Φ∗(2D∗
4) has 1 + 24 + 24 = 49 vertices. For any two
distinct shell-2 vertices u, u′ ∈Φ∗(2D∗
4), ∥u−u′∥2 ∈{4, 8, 12, 16}̸ = 2, so there are zero edges inside
shell-2. Each u ∈Φ∗(2D∗
4) has exactly 6 shell-1 neighbors N1(u) = {r ∈Φ(D4) : u −r ∈Φ(D4)}
(forming a regular 3-dimensional octahedron inside Φ(D4)), contributing 24 × 6 = 144 shell-2–
to–shell-1 edges and 120 + 144 = 264 total edges. Choosing any parent p(u) ∈N1(u) for each
u ∈Φ∗(2D∗
4) gives 24 + 24 = 48 tree edges (Ntri = 0), leaves all 96 shell-1 edges at Ntri = 1, and
partitions the 5 remaining off-tree edges from u to N1(u) \ {p(u)} into two octahedral classes:
• 4 equatorial neighbors r′ ∈N1(u) adjacent to p(u): Since r′ −p(u) ∈Φ(D4), the triangle
{u, p(u), r′} gives Ntri({u, r′}) ≤1 + Ntri({u, p(u)}) + Ntri({p(u), r′}) = 1 + 0 + 1 = 2.
Conversely, Ntri({u, r′}) = 1 would require a triangle on {u, r′} whose other two edges are
both tree edges; the sole tree edge incident to u is {u, p(u)}, while {p(u), r′} is a shell-1
off-tree edge. Hence Ntri({u, r′}) = 2 for all 24 × 4 = 96 such edges.
• 1 antipodal neighbor ropp := u −p(u) ∈N1(u): We have ∥ropp −p(u)∥2 = ∥u −2p(u)∥2 =
4 + 8 −8 = 4̸ = 2, so ropp is not adjacent to p(u). Because shell-2 has no internal edges,
every triangle in B2(0) containing {u, ropp} has its third vertex r′ among the 4 equatorial
neighbors in N1(u)\{p(u), ropp}. For every such r′, Ntri({u, r′}) = 2 and Ntri({ropp, r′}) = 1,
forcing Ntri({u, ropp}) = 1 + 2 + 1 = 4 for all 24 × 1 = 24 antipodal edges.
This proves (12) identically for all 624 radial spanning trees, with weighted sum 0 · 48 + 1 · 96 +
2 · 96 + 4 · 24 = 384, overall mean 384/264 = 16/11, and off-tree mean 384/216 = 16/9. (Note

6
LLUIS ERIKSSON
(a) B2(0) Ntri Histogram & Schur Boost
30
60
90
120
48
0
96
1
96
2
0
3
24
4
Depth Ntri(e) on B2(0)
2.53
Neum.
δ=0
3.34
Schur
δ∗
+32.3%
(b) Polar-Averaging Outlier Gain R(M)
M
2
4
6
8
1
3
5
7
Naive uniform (1×)
Small-θ: M−1
Orth. (θ= π
2 )
3.26×
5.35×
7.39×
Figure
1. (a) Exact parent-independent Ntri
histogram on B2(0)
⊂
D4
(48, 96, 96, 0, 24, exact gap at depth 3), alongside staggered chain #2 Schur-
complement zero-slack recovery (3.34 vs. naive Neumann 2.53, +32.3%; right bars
plotted at 25× vertical scale). (b) Exact polar-averaging outlier gain R(M) vs. path
count M in the small-angle limit (M −1) and at θ = π/2 (3.26×, 5.35×, 7.39× for
M = 4, 6, 8).
that exact parent-independence relies on shell-2 having zero internal edges and need not persist for
larger balls R > 2 where outer shells contain internal links.)
□
5. Certified Tables, Three-Tier Verification, and Scope
All analytical proofs in Sections 2–4 are completely self-contained; in addition, all 24 quantitative
rows across Tables 1–3 are certified by a three-tier companion verification suite:
(1) Zero-float exact rational + 140-digit interval certifier (code/certify_ym165.py): AST
self-audited for 0 float literals and 0 float() calls, outputting exact Fraction and strict
outward-rounded 12-decimal mpmath.iv enclosures at 140-digit precision.
(2) Independent pytest cross-check (code/test_ym165.py, 4/4 passing): diagonalizes 48-site
periodic rings (including non-unit parameters (µa, µb, J1, J2) = (1.3, 6.7, 2.4, 1.5)) verifying
zero-slack Schur recovery to < 10−12; checks (7) on random U(N) ensembles (N = 2, 3, 5;
M = 6, 8) to < 10−12 and the small-angle (M −1) limit; verifies invariance of (12) across
20 independent random radial spanning trees on B2(0) ⊂D4; and checks the AST audit
and 24-row JSON.
(3) Zero-import, zero-axiom Lean 4.36.0 kernel certificate (lean/Core.lean, compiled with
lean -DwarningAsError=true): certifies the integer and cross-multiplied rational and com-
binatorial cores of Theorems 2.1–4.1 via pure Nat reduction (#print axioms confirms zero
axioms for all three rational and combinatorial core certificates, while the full analytical
proofs are proved in Sections 2–4).
Remark 5.1 (Scope and Non-Claims). Theorems 2.1–4.1 provide exact operator-theoretic, matrix-
analytic, and combinatorial building blocks for finite-patch spectral bounds, block-spin polar aver-
aging, and spanning-tree axial gauge control on 4D D4. They do not establish a four-dimensional
continuum Yang–Mills mass gap or close the nonperturbative multi-scale large-field remainder prob-
lem; rather, they eliminate IMS commutator losses, sharpen multi-path holonomy bounds by exact
(M −1) factors, and establish exact tree-depth laws for local small-field patches.

ZERO-IMS SCHUR PATCH BOUNDS, POLAR PARALLELOGRAM LAW, AND D4 Ntri LAW
7
Table 1. Certified Zero-IMS Schur-complement patch lower bounds and zero-slack
converse benchmarks (Theorem 2.1).
Quantity
Exact Formula
Certified Lower
Certified Upper
Staggered chain #1 exact gap
6 −
√
13
2.394448724536
2.394448724537
Staggered chain #1 naive Neumann (δ = 0)
5 −2
√
2
2.171572875253
2.171572875254
Staggered chain #1 rational shift (δ = −1/2)
(19 −
√
89)/4
2.391504716985
2.391504716986
Staggered chain #1 optimal shift δ∗
(
√
13 −5)/3
−0.464816241513
−0.464816241512
Staggered chain #1 Schur-to-Neumann boost
(6 −
√
13)/(5 −2
√
2)
1.102633373174
1.102633373175
Staggered chain #1 Neumann relative slack
1 −(5 −2
√
2)/(6 −
√
13)
0.093080234710
0.093080234711
Staggered chain #2 exact gap
9 −4
√
2
3.343145750507
3.343145750508
Staggered chain #2 Schur-to-Neumann boost
(9 −4
√
2)/(7 −2
√
5)
1.322518019558
1.322518019559
Table 2. Certified SU(N) / S3 Polar-Averaging Parallelogram Law and outlier gain
benchmarks (Theorem 3.1).
Quantity
Exact Formula
Certified Lower
Certified Upper
Small-angle outlier gain (M = 4, OS-RP spatial)
4 −1 = 3
3.000000000000
3.000000000000
Small-angle outlier gain (M = 6, 4D D4)
6 −1 = 5
5.000000000000
5.000000000000
Small-angle outlier gain (M = 8, 4D Z4)
8 −1 = 7
7.000000000000
7.000000000000
Exact sum 2(M −r) at θ = π/2, M = 6
12 −2
√
26
1.801960972814
1.801960972815
Orthogonal outlier ratio Rorth(M = 4)
4(1 −1/
√
10)/(4 −
√
10)
3.264911064067
3.264911064068
Orthogonal outlier ratio Rorth(M = 6)
6(1 −1/
√
26)/(6 −
√
26)
5.353393621658
5.353393621659
Orthogonal outlier ratio Rorth(M = 8)
8(1 −1/(5
√
2))/(8 −5
√
2)
7.394112549695
7.394112549696
Pairwise-vs-polar ratio (M = 2, θ = π/2)
2 +
√
2
3.414213562373
3.414213562374
Table 3. Certified 4D D4 radial spanning-tree triangle-depth (Ntri) constants on
B√
2(0) and B2(0) (Theorem 4.1).
Quantity
Exact Formula
Certified Lower
Certified Upper
B√
2(0) total edges (25 sites)
24 + 96 = 120
120.000000000000
120.000000000000
B√
2(0) mean triangle depth Ntri
96/120 = 4/5
0.799999999999
0.800000000000
B2(0) total edges (49 sites)
48 + 96 + 96 + 24 = 264
264.000000000000
264.000000000000
B2(0) depth-2 equatorial off-tree edges
24 · 4 = 96
96.000000000000
96.000000000000
B2(0) depth-3 edges (octahedral gap)
0
0.000000000000
0.000000000000
B2(0) depth-4 antipodal off-tree edges
24 · 1 = 24
24.000000000000
24.000000000000
B2(0) mean Ntri (all 264 edges)
384/264 = 16/11
1.454545454545
1.454545454546
B2(0) mean Ntri (216 off-tree edges)
384/216 = 16/9
1.777777777777
1.777777777778
6. Conclusion
We have established three exact structural theorems for constructive lattice gauge theory: (1) the
Schur-Complement Zero-IMS Overlapping-Patch Lower Bound Theorem with an exact zero-slack
ground-state converse on staggered chains (+10.26% and +32.25% over naive Neumann decoupling),
(2) the All-SU(N) Polar-Averaging Parallelogram Identity ∑M
a=1 ∥Ma −IN∥2
HS ≡2(MN −Tr(|S|))
with exact (M −1)-fold small-angle and closed-form orthogonal outlier gains, and (3) the exact
parent-independent radial-tree triangle-depth law {0 : 48, 1 : 96, 2 : 96, 3 : 0, 4 : 24} (mean 16/11,
max 4) on B2(0) ⊂D4.

8
LLUIS ERIKSSON
References
[1] Tadeusz Balaban. Propagators and renormalization transformations for lattice gauge theories. I. Communications
in Mathematical Physics, 95(1):17–40, 1984.
[2] Tadeusz Balaban. Averaging operations for lattice gauge theories. Communications in Mathematical Physics,
98(1):17–51, 1985.
[3] Tadeusz Balaban. Large field renormalization. II. Localization, exponentiation, and bounds for the R operation.
Communications in Mathematical Physics, 122(3):355–392, 1989.
[4] Rajendra Bhatia. Matrix Analysis. Springer-Verlag, New York, 1997.
[5] John H. Conway and Neil J. A. Sloane. Sphere Packings, Lattices and Groups. Springer-Verlag, New York, 3rd
edition, 1999.
[6] Hans L. Cycon, Richard G. Froese, Werner Kirsch, and Barry Simon. Schrödinger Operators with Application to
Quantum Mechanics and Global Geometry. Springer-Verlag, Berlin, 1987.
[7] Roger A. Horn and Charles R. Johnson. Matrix Analysis. Cambridge University Press, Cambridge, 2nd edition,
2013.
[8] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.
