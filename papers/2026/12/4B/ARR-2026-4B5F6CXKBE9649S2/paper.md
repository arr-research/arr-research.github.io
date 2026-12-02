# Exact SO(3)-Equivariant Two-Link Dirichlet Form on SU(2)^2, Universal Multi-Link Dobrushin-Shlosman Conservation Defect on 4D D_4, and Sharp All-SU(N) Weyl-Casimir Hypercontractive Heat-Kernel Tails

EXACT SO(3)-EQUIVARIANT TWO-LINK DIRICHLET FORM ON SU(2)2,
UNIVERSAL MULTI-LINK DOBRUSHIN–SHLOSMAN CONSERVATION DEFECT ON
4D D4, AND SHARP ALL-SU(N) WEYL–CASIMIR HYPERCONTRACTIVE
HEAT-KERNEL TAILS
LLUIS ERIKSSON
Abstract. Rigorous multi-link W1-Dobrushin–Shlosman contraction on the four-dimensional body-centered
hypercubic lattice D4 and zero-seed all-SU(N) heat-kernel certification require exact non-Abelian two-link
Dirichlet forms, exact accounting of internal block-propagation matrices (I −Cint)−1, and sharp truncation-
free infinite-irrep tail bounds. We prove three unconditional, self-contained theorems. First, on SU(2)2 ∼
=
S3 ×S3 with Hilbert–Schmidt metric ⟨X, Y ⟩HS = −Tr(XY ), we derive the exact 9-component orthonormal-
frame Riemannian gradient ∇1V of every SO(3)-equivariant vector field V (u1, u2) = A(ψ1, ψ2, µ)n1 +
B(ψ1, ψ2, µ)n2 + C(ψ1, ψ2, µ)(n1 × n2) (µ := n1 · n2), prove the parity-antisymmetric swap involution
(ψ1 ↔ψ2, A ↔B, C 7→−C) generating ∇2V , prove that all 9 gradient components of the coupled group-
product field (u1u2)vec collapse pointwise at every (ψ1, ψ2, µ) to 1
2 (cos2 ψ12 + 2) (total Haar Dirichlet ratio
3 = 2λgap(SU(2)), matching the pure curl mode sin ψ1 sin ψ2(n1 × n2)), and establish the exact Gegenbauer
l = 1 norm–eigenvalue doubling law λk+2 = 2∥sin ψ C(2)
k
(cos ψ)∥2
L2(S3) = (k+1)(k+3)
2
. Second, for every
finite block B ⊂Y = I1 ∪I2 of non-Color-0 links on 4D D4, we prove the exact single-link conservation
law Sint(B)+S(1)
ext(B) = 168 and the universal Dobrushin–Shlosman conservation-defect identity Seﬀ(B) :=
Sint(B)+Sblock
ext
(B) = 168−∆DS(B), with ∆DS(B) =
1
|B|
∑
e0∈I0[nfull(16−kin)+khalf(nfull+khalf −1)] ≥0
strictly positive iff B shares a Color-0 star (coinciding identically with the ℓ∞row sums on every link-
transitive block). Even under worst-case frozen (I −Cint)−1 propagation, this yields the exact monotone
resolvent contraction ladder 168 (B1) →158 (B2) →152 (B⋆
4) →141 (B16) (gains 84
79 , 21
19 , 56
47 ), while reveal-
ing that body-diagonal Q3 pairs Bbody
4
(Seﬀ= 159, ∆DS = 9) strictly underperform a single staple B2.
Third, for every N ≥2 and every SU(N) highest weight a ∈ZN−1
≥0
with L = ∑N−1
r=1 ar ≥1, we prove the
sharp two-sided Cartan–Casimir bracket L2
2 + (N −1)L ≤C2(a) ≤⌊N/2⌋⌈N/2⌉
N
L2 + ⌊N/2⌋⌈N/2⌉L with
explicit infinite attainment towers at both endpoints, prove the exact harmonic Weyl-dimension polynomial
constant MN = N(H2⌊N/2⌋−H⌊N/2⌋) satisfying the exact parity-doubling identity M2m+1/(2m + 1) =
M2m/(2m) = H2m −Hm ∈[ 1
2 , ln 2), and certify explicit monotone geometric-majorant tail bounds for the
2tshift Bakry–Émery hypercontractive heat-kernel series. All 24 rows across Tables 1–3 are verified by an
ast-audited zero-float Q/140-digit certifier (4/4 pytest) and a zero-axiom Lean 4.36.0 kernel.
1. Introduction
Quantitative strong-coupling mass-gap certification for four-dimensional SU(N) lattice Yang–Mills theory
[7] on the body-centered hypercubic lattice D4 [2] passes through Color-0 link decimation followed by multi-
link Dobrushin–Shlosman W1-contraction [3] on the remaining links Y = I1 ∪I2, coupled with Bakry–Émery
hypercontractive heat-kernel estimates [1, 5] over the full infinite representation ring of SU(N) [4]. Advancing
beyond single-link bounds and finite-irrep truncations requires three exact analytical ingredients:
(1) Theorem 2.1 (Exact SO(3)-Equivariant Two-Link Dirichlet Form and Gegenbauer Eigen-
basis on SU(2)2): Reduces the six-dimensional interacting Poisson/Stein operator −LB2 on SU(2)2
to an exact three-variable (ψ1, ψ2, µ) 9-component orthonormal-frame gradient with an exact parity-
antisymmetric swap involution, proves pointwise gradient collapse of (u1u2)vec, and proves the exact
l = 1 Gegenbauer norm–eigenvalue doubling identity.
(2) Theorem 3.1 (Universal Multi-Link Dobrushin–Shlosman Conservation Defect on 4D
D4): Accounts rigorously for internal block propagation (I −Cint)−1, proving Sint(B) + Sblock
ext
(B) =
168−∆DS(B) for every finite B ⊂Y , certifying strict contraction gain across B1 →B2 →B⋆
4 →B16,
and classifying all
(8
2
)
= 28 two-staple blocks inside Star(e0).
Date: December 2, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-4B5F6CXKBE9649S2 v1  [Mathematical physics]  2 Dec 2026


2
LLUIS ERIKSSON
(3) Theorem 4.1 (Sharp All-SU(N) Cartan–Casimir Bracket, Harmonic Weyl Constant, and
2tshift Hypercontractive Heat-Kernel Tails): Establishes sharp two-sided Casimir bounds with
explicit infinite attainment towers at both ends, proves the exact harmonic closed form MN =
N(H2⌊N/2⌋−H⌊N/2⌋) with exact even/odd parity doubling, and proves a strictly monotone geometric
majorant for the 2tshift hypercontractive tail.
2. Exact SO(3)-Equivariant Two-Link Dirichlet Form on SU(2)2
Parametrize uj = cos ψjI2+i sin ψj(nj·σ) ∈SU(2) (ψj ∈[0, π], nj ∈S2, j ∈{1, 2}), and endow SU(2) with
the bi-invariant Hilbert–Schmidt metric ⟨X, Y ⟩HS = −Tr(XY ) on su(2). Because ∂ψjuj = i(nj · σ)uj has
∥∂ψjuj∥HS =
√
2, SU(2) is isometric to the 3-sphere S3(
√
2) of radius
√
2, with normalized Haar measure
dµHaar(u) =
2
π sin2 ψ dψ dΩ(n)
4π , Riemannian gradient squared |∇HSf|2 =
1
2(∂ψf)2 +
1
2 sin2 ψ|∇S2f|2, and
Laplacian eigenvalues λn = n2−1
2
on Peter–Weyl level n ≥1 (so the spectral gap is λgap(SU(2)) := λ2 = 3
2).
For any smooth scalar f : SU(2)2 →R, write Ej(f) :=
∫
SU(2)2 |∇jf|2 dµ⊗2
Haar (j = 1, 2) and E1+2(f) :=
E1(f) + E2(f). On the dense full-measure open chart U := {(ψ1, ψ2, n1, n2) : ψ1, ψ2 ∈(0, π), µ := n1 ·
n2 ∈(−1, 1)} (with sθ :=
√
1 −µ2 > 0), every smooth SO(3)-equivariant vector field V : SU(2)2 →R3
(V (gu1g−1, gu2g−1) = RgV (u1, u2)) decomposes uniquely into three scalar channels:
V (u1, u2) = A(ψ1, ψ2, µ) n1 + B(ψ1, ψ2, µ) n2 + C(ψ1, ψ2, µ) (n1 × n2),
(1)
where smoothness of V on SU(2)2 enforces boundary vanishing/parity of (A, B, C) so coordinate singularities
cancel across ∂U. For fixed unit axis e3 ∈S2, set Vz := V ·e3, and introduce the orthonormal frame (n1, eθ, eϕ)
on R3 with eθ := (n2 −µn1)/sθ and eϕ := (n1 × n2)/sθ (so Tn1S2 = span{eθ, eϕ}).
Theorem 2.1 (Exact SO(3)-Equivariant Two-Link Gradient, Swap Involution, and Gegenbauer Eigenbasis).
(a) (Exact SO(3) inner product and 9-component orthonormal-frame gradient.)
On U, for any two
smooth SO(3)-equivariant fields V = (A1, B1, C1) and W = (A2, B2, C2) in (1), averaging over
SO(3) at fixed (ψ1, ψ2, µ) gives
ESO(3)[VzWz] = 1
3
(
A1A2 + B1B2 + µ(A1B2 + B1A2) + (1 −µ2)C1C2
)
.
(2)
In the orthonormal frame (n1, eθ, eϕ), the three components of the SU(2) Hilbert–Schmidt gradient
∇1V = (∇rad
1
V, ∇θ
1V, ∇ϕ
1V ) ∈(R3)3 are given identically on U by
∇rad
1
V =
1
√
2
[
(Aψ1 + µBψ1)n1 + (sθBψ1)eθ + (sθCψ1)eϕ
]
,
(3)
∇θ
1V =
1
√
2 sin ψ1
[
sθ(Aµ + µBµ)n1 + (A + s2
θBµ)eθ + (s2
θCµ −µC)eϕ
]
,
(4)
∇ϕ
1V =
1
√
2 sin ψ1
[
(−sθC)n1 + (µC)eθ + A eϕ
]
,
(5)
with ESO(3)[⟨∇1Vz, ∇1Wz⟩HS] = 1
3
(
∇rad
1
V ·∇rad
1
W +∇θ
1V ·∇θ
1W +∇ϕ
1V ·∇ϕ
1W
)
. Moreover, the second-
link gradient ∇2V in the frame (n2, ˜eθ, ˜eϕ) (˜eθ = (n1−µn2)/sθ, ˜eϕ = (n2×n1)/sθ = −eϕ) is obtained
identically from (3)–(5) by the parity-antisymmetric swap involution (ψ1 ↔ψ2, A ↔B, C 7→−C)
acting accordingly on partial derivatives (Aψ1 7→Bψ2, Bψ1 7→Aψ2, Cψ1 7→−Cψ2, Aµ 7→Bµ,
Bµ 7→Aµ, Cµ 7→−Cµ).
(b) (Pointwise non-Abelian product collapse and exact Haar Dirichlet ratios.) For the coupled group-
product field V (12)(u1, u2) := (u1u2)vec = (cos ψ2 sin ψ1)n1+(cos ψ1 sin ψ2)n2−(sin ψ1 sin ψ2)(n1×n2)
(where cos ψ12 := cos ψ1 cos ψ2 −µ sin ψ1 sin ψ2), all 9 components of (3)–(5) collapse pointwise on
U—and by smoothness across all of SU(2)2—to
|∇1V (12)|2 = |∇2V (12)|2 = 1
2
(
cos2 ψ12 + 2
)
,
(6)
yielding E1(V (12)
z
) = E2(V (12)
z
) = 3
8, ∥V (12)
z
∥2
L2 = 1
4, and total 2-link ratio E1+2(V (12)
z
)/∥V (12)
z
∥2
L2 =
3 = 2λgap(SU(2)). Likewise, the single-link mode V (1) = sin ψ1 n1 has ∥V (1)
z
∥2
L2 = 1
4 and ratio 3
2 =


SO(3) DIRICHLET FORM ON SU(2)2, D4 DS CONSERVATION DEFECT, AND SU(N) WEYL–CASIMIR TAILS
3
λgap(SU(2)), while the pure cross-channel curl mode V (×) = (sin ψ1 sin ψ2)(n1 × n2) has ∥V (×)
z
∥2
L2 =
1
8, E1 = E2 =
3
16, and ratio 3 = 2λgap(SU(2)).
(c) (Exact Gegenbauer l = 1 radial factor and norm–eigenvalue doubling.)
For every k ∈Z≥0, the
radial factor ϕ(1)
k (ψ) := sin ψ C(2)
k (cos ψ) of the l = 1 spherical-harmonic eigenfunction ϕ(1)
k (ψ)nz on
S3(
√
2) (where C(2)
k
is the Gegenbauer polynomial of index 2 [6]) satisfies exact S3 radial orthogonality
and the exact norm–eigenvalue doubling identity
∥ϕ(1)
k ∥2
L2(S3) = 2
π
∫π
0
sin4 ψ [C(2)
k (cos ψ)]2 dψ = (k + 1)(k + 3)
4
,
λk+2 = (k + 1)(k + 3)
2
= 2∥ϕ(1)
k ∥2
L2(S3).
(7)
Proof. Part (a). For any v, w ∈R3, isotropy of S2 gives Ee3∈S2[(v · e3)(w · e3)] = 1
3(v · w); substituting
n2 = µn1 + sθeθ and n1 × n2 = sθeϕ into V = (A + µB)n1 + (sθB)eθ + (sθC)eϕ yields (2). Along the radial
direction ∂ψ1 (scaling by 1/
√
2), (n1, n2, n1 × n2) are fixed, giving (3). On Tn1S2 (scaling by 1/(
√
2 sin ψ1)),
holding n2 fixed:
• Along eθ: ∂θn1 = eθ, ∂θµ = eθ · n2 = sθ, and ∂θ(n1 × n2) = eθ × n2 = (n2−µn1)×n2
sθ
= −µeϕ, giving
∂θV = (sθAµ)n1 + Aeθ + (sθBµ)(µn1 + sθeθ) + (sθCµ)(sθeϕ) −µCeϕ, which is (4).
• Along eϕ: ∂ϕn1 = eϕ, ∂ϕµ = eϕ · n2 = 0, and ∂ϕ(n1 × n2) = eϕ × n2 = (n1×n2)×n2
sθ
= µn2−n1
sθ
=
−sθn1 + µeθ, giving ∂ϕV = Aeϕ + C(−sθn1 + µeθ), which is (5).
Swapping u1 ↔u2 exchanges ψ1 ↔ψ2 and n1 ↔n2 while sending n1 × n2 7→n2 × n1 = −(n1 × n2), so
A ↔B and C 7→−C generates ∇2V identically.
Part (b). Expanding u1u2 via (in1 · σ)(in2 · σ) = −(n1 · n2)I2 −i(n1 × n2) · σ gives A = c2s1, B = c1s2,
C = −s1s2 (with cj = cos ψj, sj = sin ψj, Aµ = Bµ = Cµ = 0). Substituting into (3)–(5) gives:
2|∇rad
1
V (12)|2 = (c1c2 −µs1s2)2 + s2
θs2
2(s2
1 + c2
1) = cos2 ψ12 + (1 −µ2)s2
2,
2|∇θ
1V (12)|2 = c2
2 + µ2s2
2,
2|∇ϕ
1V (12)|2 = s2
θs2
2 + µ2s2
2 + c2
2 = 1.
Adding the three identities cancels µ2s2
2 identically and uses s2
2 + c2
2 = 1, proving 2|∇1V (12)|2 = cos2 ψ12 + 2;
the swap involution gives |∇2V (12)|2 = |∇1V (12)|2 identically (confirming bi-invariance of the Haar metric
under u1 7→u1u2). Using the exact S3 radial moments ES3[cos2 ψ] = 1
4, ES3[sin2 ψ] = 3
4, and E[−1,1][µ2] = 1
3
yields E[cos2 ψ12] =
1
16 + 1
3 · 9
16 = 1
4, hence E1(V (12)
z
) = 1
6( 1
4 + 2) = 3
8, ∥V (12)
z
∥2
L2 = 1
3( 3
16 + 3
16 + 2
3 · 9
16) = 1
4,
and ratio (3/8 + 3/8)/(1/4) = 3. For V (×) (A = B = 0, C = s1s2), ∥V (×)
z
∥2
L2 =
1
3 · 2
3 · ( 3
4)2 =
1
8 and
E1 = 1
6( 2
3 · 1
4 · 3
4 + 1
3 · 3
4 + 3
4) =
3
16 = E2, giving ratio (3/8)/(1/8) = 3.
Part (c). Setting x = cos ψ transforms the S3 integral into 2
π
∫1
−1(1−x2)3/2[C(2)
k (x)]2dx. By the standard
Gegenbauer orthogonality formula
∫1
−1(1 −x2)λ−1/2[C(λ)
k (x)]2dx = π 21−2λΓ(k+2λ)
k!(k+λ)Γ(λ)2
[6] at λ = 2, we obtain
2
π · π·2−3(k+3)!
k!(k+2)
= (k+1)(k+3)
4
. Since ϕ(1)
k (ψ)nz is a degree-(k + 1) harmonic polynomial on S3 (Peter–Weyl
level n = k + 2), its eigenvalue is λk+2 = (k+2)2−1
2
= (k+1)(k+3)
2
= 2∥ϕ(1)
k ∥2
L2(S3).
□
3. Universal Multi-Link Dobrushin–Shlosman Conservation Defect on 4D D4
On 4D D4, the 12 positive root directions partition into three 4-direction color classes I0 ⊔I1 ⊔I2,
with I0 = {(1, ±1, 0, 0), (0, 0, 1, ±1)}, I1 = {(1, 0, ±1, 0), (0, 1, 0, ±1)}, and I2 = {(1, 0, 0, ±1), (0, 1, ±1, 0)}.
Every Color-0 link e0 ∈I0 bounds 8 minimal equilateral triangles forming 8 two-link staples in Y :=
I1 ∪I2 (16 distinct links in Star(e0)), and every link e ∈Y belongs to exactly 8 Color-0 stars.
After
exact Color-0 decimation, each star e0 produces a leading pairwise staple-coupling Hamiltonian H(2)
e0
∝
−∑
1≤a<b≤8 Re Tr(SaS†
b). For a single link e ∈Y , its 8 stars yield 8 × (7 + 14) = 168 leading ℓ1 Stein
sensitivity slots (7 from its same-staple partner coupled to the 7 other staples, plus 14 from the 7 other
staples’ two links each).
When grouping Y into a finite multi-link block B ⊂Y of size k = |B|, rigorous Dobrushin–Shlosman
contraction [3] requires controlling both the external block sensitivity αext(B) and the internal block-
propagation matrix Cint(B) via (I −Cint(B))−1: for αint(B) := ∥Cint(B)∥∞→∞< 1, the resolvent condition
αDS(B) :=
αext(B)
1−αint(B) < 1 holds if and only if αext(B)+αint(B) < 1. Whenever B is link-transitive (its lattice


4
LLUIS ERIKSSON
Table 1. Certified Q/140-digit brackets for Theorem 2.1. Pointwise collapse (6) is also
audited exactly in Q across 27 Pythagorean-triple test points (cos ψ1, sin ψ1, cos ψ2, sin ψ2, µ),
and Gegenbauer orthogonality (7) is cross-checked to < 10−35 in pytest.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Single-link fundamental norm ∥V (1)
z
∥2
L2
1/4
[0.250000000000, 0.250000000000]
2
Single-link Dirichlet ratio E(V (1)
z
)/∥V (1)
z
∥2
L2
3/2 = λgap(SU(2))
[1.500000000000, 1.500000000000]
3
Product-mode partial energy E1(V (12)
z
) = E2(V (12)
z
)
3/8 (pointwise collapse)
[0.375000000000, 0.375000000000]
4
Product-mode total ratio E1+2(V (12)
z
)/∥V (12)
z
∥2
L2
3 = 2λgap(SU(2))
[3.000000000000, 3.000000000000]
5
Pure curl-mode norm ∥V (×)
z
∥2
L2
1/8
[0.125000000000, 0.125000000000]
6
Pure curl-mode total ratio E1+2(V (×)
z
)/∥V (×)
z
∥2
L2
3 = 2λgap(SU(2))
[3.000000000000, 3.000000000000]
7
Gegenbauer l = 1 norm ∥ϕ(1)
0 ∥2
L2(S3) (k = 0)
3/4 (λ2 = 2 · 3
4 )
[0.750000000000, 0.750000000000]
8
Gegenbauer l = 1 norm ∥ϕ(1)
2 ∥2
L2(S3) (k = 2)
15/4 (λ4 = 2 · 15
4 )
[3.750000000000, 3.750000000000]
automorphism group acts transitively on its links—true of every canonical block B1, B2, B⋆
4, Bface
4
, Bbody
4
, B16
below), every link e ∈B has identical internal and external row sums, so the per-link averages Sint(B) and
Sblock
ext
(B) in Theorem 3.1 coincide identically with the ℓ∞row-sum norms entering αDS(B). For any finite
B ⊂Y and any e0 ∈I0, let kin(e0) := | Star(e0) ∩B|, let nfull(e0) be the number of complete 2-link sta-
ples of Star(e0) contained in B, let khalf(e0) := kin(e0) −2nfull(e0) be the number of half-staples, and let
next(e0) := 16 −kin(e0) be the number of external links in Star(e0).
Theorem 3.1 (Universal Multi-Link Dobrushin–Shlosman Conservation Defect on 4D D4). For every finite
nonempty block B ⊂Y = I1 ∪I2 on 4D D4 (with per-link averages coinciding identically with the ℓ∞
Dobrushin–Shlosman row sums whenever B is link-transitive):
(a) (Exact single-link conservation law.) Define the per-link average internal propagation sum Sint(B)
and single-link external sum S(1)
ext(B) by summing over all e ∈B and e0 ∈I0 with e ∈Star(e0) the
leading same-staple (weight 7) and different-staple (weight 1) slots landing inside B versus outside
B. Then
Sint(B) =
1
|B|
∑
e0∈I0
(
2nfull(e0)
(
kin(e0) + 5
)
+ khalf(e0)
(
kin(e0) −1
))
,
(8)
S(1)
ext(B) =
1
|B|
∑
e0∈I0
(
6khalf(e0) + kin(e0) next(e0)
)
,
Sint(B) + S(1)
ext(B) = 168.
(9)
(b) (Universal conservation-defect identity under product-Laplacian Stein compression.) Under the k-
link product-Laplacian Poisson equation (−LB)ϕ = f on SU(N)B (with fundamental Casimir λfund =
N 2−1
N
), every multilinear degree-m monomial (m ∈{1, 2, 3}) over m distinct links in B (with each
link factor in the fundamental or antifundamental λfund-eigenspace) has eigenvalue mλfund and total
ℓ1 L2(HaarB)-gradient norm ∑m
r=1 ∥∇jrϕ∥L2(HaarB) = λ−1/2
fund ∥f∥L2(HaarB). Because all 16 links of
Star(e0) are distinct and products of m independent Haar-distributed SU(N) variables remain Haar-
distributed (so ∥f∥L2(HaarB) is identical across m ∈{1, 2, 3}), the leading block external ℓ1 sensitivity
is
Sblock
ext
(B) =
1
|B|
∑
e0∈I0
(
7khalf(e0) +
(
next(e0) −khalf(e0)
)(
nfull(e0) + khalf(e0)
))
,
(10)
and the effective per-link sensitivity Seﬀ(B) := Sint(B) + Sblock
ext
(B) obeys the universal conservation-
defect identity
Seﬀ(B) = 168 −∆DS(B),
∆DS(B) :=
1
|B|
∑
e0∈I0
(
nfull(e0) next(e0) + khalf(e0)
(
nfull(e0) + khalf(e0) −1
))
≥0,
(11)
with ∆DS(B) > 0 if and only if B contains at least two links in a common Color-0 star.


SO(3) DIRICHLET FORM ON SU(2)2, D4 DS CONSERVATION DEFECT, AND SU(N) WEYL–CASIMIR TAILS
5
Table 2. Certified Q/140-digit brackets for Theorem 3.1. All star-incidence histograms
and exact conservation-defect sums (8)–(11) are independently verified across all 512 Color-
0 stars on L = 4 D4 and replicated on L = 6 (20736 triangles) in pytest.
Row Certified Quantity
Exact Formula / Witness
Certified Bracket
1
B1 (k = 1): internal propagation Sint(B1)
0 (Seﬀ= 168)
[0.000000000000, 0.000000000000]
2
B2 (k = 2, staple): internal propagation Sint(B2)
10 (∆DS = 10, Seﬀ= 158) [10.000000000000, 10.000000000000]
3
B2 (k = 2): DS resolvent gain 168/Seﬀ(B2)
84/79
[1.063291139240, 1.063291139241]
4
B⋆
4 (k = 4, edge): internal propagation Sint(B⋆
4)
22 (∆DS = 16, Seﬀ= 152) [22.000000000000, 22.000000000000]
5
B⋆
4 (k = 4, edge): DS resolvent gain 168/Seﬀ(B⋆
4)
21/19
[1.105263157894, 1.105263157895]
6
Bbody
4
(k = 4, body): defect ∆DS(Bbody
4
)
9 (Seﬀ= 159 > 158)
[9.000000000000, 9.000000000000]
7
B16 (k = 16, star): internal propagation Sint(B16)
57 (∆DS = 27, Seﬀ= 141) [57.000000000000, 57.000000000000]
8
B16 (k = 16, star): DS resolvent gain 168/Seﬀ(B16) 56/47
[1.191489361702, 1.191489361703]
(c) (Exact resolvent contraction ladder and Q3 two-staple classification.) On the canonical D4 blocks
B1 (k = 1), B2 (k = 2, one staple), B⋆
4 (k = 4, edge-adjacent Q3 two-staple), and B16 = Star(e0)
(k = 16), (Sint, Sblock
ext
, ∆DS, Seﬀ) takes the exact values
B1 : (0, 168, 0, 168),
B2 : (10, 148, 10, 158),
gain 84
79,
B⋆
4 : (22, 130, 16, 152),
gain 21
19,
B16 : (57, 84, 27, 141),
gain 56
47.
Across all
(8
2
)
= 28 two-staple blocks inside Star(e0) indexed by apices on the 3-cube Q3: the 12 edge-
adjacent pairs achieve Seﬀ= 152 (∆DS = 16), the 12 face-diagonal pairs achieve (13, 145, 10, 158)
(tying B2), and the 4 body-diagonal pairs Bbody
4
achieve (12, 147, 9, 159)—strictly worse than a single
staple B2 under (I −Cint)−1.
Proof. Part (a). Fix a star e0 with (kin, nfull, khalf, next). Each of the 2nfull links in full internal staples has
its same-staple partner inside B (weight 7) plus kin −2 other internal links (weight 1 each), contributing
7 + (kin −2) = kin + 5 to Sint and next to S(1)
ext. Each of the khalf links in half staples has its same-staple
partner outside B (weight 7) plus next −1 other external links and kin −1 internal links, contributing kin −1
to Sint and next + 6 to S(1)
ext. Summing over all kin = 2nfull + khalf links in Star(e0) ∩B gives (8) and (9),
with per-star sum 2nfull(kin + 5 + next) + khalf(kin −1 + next + 6) = 21kin. Summing over e0 ∈I0 uses
∑
e0∈I0 kin(e0) = 8|B|, yielding Sint(B) + S(1)
ext(B) = 21 · 8 = 168.
Part (b). Fix e0 ∈I0. Because all 16 links of Star(e0) are distinct, in H(2)
e0
each of the khalf external
partners of a half-staple couples to the 8 −nfull −khalf completely external staples (multilinear degree 1
in B), to the khalf −1 other half-staples (degree 2), and to the nfull full internal staples (degree 3). By
product-Laplacian Stein invariance on SU(N)B (every multilinear degree-m monomial over m distinct links
satisfies −LBf = mλfundf, so ∑m
r=1 ∥∇jr(−LB)−1f∥L2(HaarB) =
m
m√λfund ∥f∥L2(HaarB) = λ−1/2
fund ∥f∥L2(HaarB),
with identical Haar L2 norm for m = 1, 2, 3), each of the 7 coupled staples contributes exact weight 1,
totaling 7khalf. Each of the 2(8 −nfull −khalf) = next −khalf completely external links couples to each full
internal staple as a degree-2 monomial (weight 1, not 2) and to each half-staple as a degree-1 monomial
(weight 1), totaling (next −khalf)(nfull + khalf), proving (10). Subtracting (10) from (9) term by term using
kin = 2nfull + khalf gives
(
6khalf + (2nfull + khalf)next
)
−
(
7khalf + (next −khalf)(nfull + khalf)
)
= nfull next + khalf(nfull + khalf −1),
proving (11). Every summand is nonnegative (since nfull + khalf ≥1 whenever khalf ≥1) and vanishes iff
kin ≤1 (note kin = 16 on a star forces other stars incident to B to have 1 < kin < 16).
Part (c). Direct evaluation of (8)–(11) on the exact D4 star-incidence histograms—B2: {(1, 0) : 8, (2, 0) :
3, (2, 1) : 1}; B⋆
4: {(1, 0) : 8, (2, 0) : 8, (4, 2) : 2}; Bface
4
: {(1, 0) : 12, (2, 0) : 8, (4, 2) : 1}; Bbody
4
: {(1, 0) :
16, (2, 0) : 6, (4, 2) : 1}; B16: {(1, 0) : 16, (4, 0) : 12, (4, 2) : 12, (16, 8) : 1}—yields all stated exact integers and
rational gains (independently verified on both L = 4 and L = 6 periodic D4 tori).
□


6
LLUIS ERIKSSON
4. Sharp All-SU(N) Cartan–Casimir Bracket, Harmonic Weyl Constant, and 2tshift Tail
Fix N ≥2 and any nontrivial SU(N) irrep R with Dynkin labels a = (a1, . . . , aN−1) ∈ZN−1
≥0
and total
Dynkin weight L := ∑N−1
r=1 ar ≥1.
Under Hilbert–Schmidt normalization ⟨X, Y ⟩HS = −Tr(XY ), the
quadratic Casimir and Weyl dimension formula [4] read
C2(a) = a⊤Ga +
N−1
∑
r=1
r(N −r)ar,
dR(a) =
∏
1≤i<j≤N
(
1 +
∑j−1
r=i ar
j −i
)
,
(12)
where G = A−1
N−1 is the inverse Cartan matrix of slN with entries Grs = min(r, s) −rs
N . Let Hn := ∑n
k=1
1
k
denote the n-th harmonic number, and let Kt(U) := ∑
R dRe−tC2(R)χR(U) be the SU(N) heat kernel at
time t > 0.
Theorem 4.1 (Sharp Cartan–Casimir Bracket, Harmonic Weyl Constant, and 2tshift Hypercontractive Tail).
Let N ≥2, m := ⌊N/2⌋, and rmid := m(N −m) = ⌊N/2⌋⌈N/2⌉.
(a) (Sharp two-sided Cartan–Casimir bracket with explicit infinite attainment towers.) For every a ∈
ZN−1
≥0
with L = ∑N−1
r=1 ar ≥1,
L2
2 + (N −1)L ≤C2(a) ≤rmid
N
L2 + rmid L ≤N
4 L2 + N 2
4 L.
(13)
The lower bound is attained identically on the infinite self-conjugate tower a = k(ω1+ωN−1) (L = 2k,
all k ≥1; and all a = Lω1 at N = 2), while the parity-exact upper bound rmid
N L2 + rmidL is attained
identically on the infinite middle-fundamental tower a = L ωm (and a = L ωN−m) for every L ≥1.
(b) (Exact harmonic Weyl-dimension polynomial bound and parity-doubling identity.) Defining MN :=
max1≤r≤N−1 SN(r) with SN(r) := ∑r
i=1
∑N
j=r+1
1
j−i and αN := MN/
(N
2
)
, we have for every a ∈
ZN−1
≥0
with ∑ar = L:
dR(a) ≤
(
1 + αNL
)(N
2),
(14)
where SN(r) = NHN −rHr −(N −r)HN−r attains its maximum value precisely at r ∈{m, N −m}
with exact closed form
MN = N
(
H2m −Hm
)
,
αN =
2
N −1
(
H2m −Hm
)
<
2 ln 2
N −1,
(15)
satisfying the exact even/odd parity-doubling identity M2m+1
2m+1 = M2m
2m = H2m −Hm ∈[ 1
2, ln 2) for all
m ≥1.
(c) (Certified 2tshift Bakry–Émery hypercontractive heat-kernel tail majorant.)
On (SU(N), ⟨·, ·⟩HS),
the Ricci curvature is Ric = N
2 , giving the Bakry–Émery curvature log-Sobolev lower bound ρLS ≥N
2
[1, 5]. Hence for every q > 2, Lcut ∈Z≥0, and t > sq(N) := ln(q−1)
N
, setting t′ := t −sq(N) > 0,
hypercontractivity yields ∥Kt∥Lq(SU(N)) ≤∥Kt′∥L2(SU(N)) whose infinite tail
T 2
B0(N, t′, Lcut) :=
∑
L>Lcut
∑
a:∑
r ar=L
e−2t′C2(a)dR(a)2
is bounded by ∑
L>Lcut τL, where τL :=
(L+N−2
N−2
)
(1+αNL)2(N
2) exp(−2t′( L2
2 +(N −1)L)). Moreover,
the consecutive ratio bound
τL+1
τL
= rmax(N, t′, L) := L + N −1
L + 1
(1 + αN(L + 1)
1 + αNL
)2(N
2)
exp
(
−2t′(
L + N −1
2
))
(16)
is non-increasing in L ≥1; whenever rmax(N, t′, Lex) < 1 for some integer Lex > Lcut,
T 2
B0(N, t′, Lcut) ≤
Lex
∑
L=Lcut+1
τL + τLex
rmax(N, t′, Lex)
1 −rmax(N, t′, Lex).
(17)


SO(3) DIRICHLET FORM ON SU(2)2, D4 DS CONSERVATION DEFECT, AND SU(N) WEYL–CASIMIR TAILS
7
Table 3. Certified Q/140-digit brackets for Theorem 4.1. The bracket (13) and polynomial
bound (14) are also verified exhaustively over all 330 nontrivial irreps with N ∈{2, . . . , 6}
(L ≤5 for N ≤5, L ≤4 for N = 6). Rows 7–8 use q = 4 (s4(3) = ln 3
3 , s4(4) = ln 3
4 ), t′ = 1
2,
and Lex = 44 in Row 8.
Row Certified Quantity
Exact Formula / Witness
Certified Bracket
1
SU(3), L = 4: sharp upper Casimir C2(4ω1) 56/3 (< N
4 L2 + N2
4 L = 21)
[18.666666666666, 18.666666666667]
2
SU(4), L = 4: sharp lower/upper C2 ratio
20/32 = 5/8 (both attained)
[0.625000000000, 0.625000000000]
3
SU(4) harmonic Weyl constant α4 = M4/6
7/18 (M4 = 7/3)
[0.388888888888, 0.388888888889]
4
SU(5) harmonic Weyl constant α5 = M5/10 7/24 (M5/5 = M4/4 = 7/12)
[0.291666666666, 0.291666666667]
5
SU(6) harmonic Weyl constant α6 = M6/15 37/150 (M6 = 37/10)
[0.246666666666, 0.246666666667]
6
SU(7) harmonic Weyl constant α7 = M7/21 37/180 (M7/7 = M6/6 = 37/60) [0.205555555555, 0.205555555556]
7
SU(3) 2t′ tail ratio rmax(3, 1
2 , 6)
(16) (140-digit iv)
[4.714156384e−4, 4.714156385e−4]
8
SU(4) 2t′ tail sum T 2
B0(4, 1
2 , Lcut = 4)
(17) (Lex = 44, 140-digit iv)
[1.017849004e−5, 1.017849005e−5]
Proof. Part (a). Since G = A−1
N−1 is symmetric positive definite and the Cartan matrix AN−1 has row sums
(1, 0, . . . , 0, 1) (or [2] at N = 2), 1⊤AN−11 = 2 for every N ≥2. By Cauchy–Schwarz in the G-inner product,
a⊤Ga = ∥A−1/2
N−1 a∥2
2 ≥⟨A−1/2
N−1 a, A1/2
N−11⟩2
∥A1/2
N−11∥2
2
=
(1⊤a)2
1⊤AN−11 = L2
2 ,
with equality iff a ∝AN−11 = ω1 + ωN−1 (or a = Lω1 at N = 2). Simultaneously, min1≤r≤N−1 r(N −
r) = N −1 is attained precisely at r ∈{1, N −1}, so both terms of (12) attain their lower bounds
simultaneously on a = k(ω1 + ωN−1). For the upper bound, Grs = min(r, s) −rs
N ≤min(r, s)
(
1 −max(r,s)
N
)
≤
max1≤r≤N−1
r(N−r)
N
= rmid
N
for all r, s, so a⊤Ga ≤rmid
N (∑ar)2 = rmid
N L2, and ∑r(N −r)ar ≤rmidL; both
are attained simultaneously at a = Lωm (and a = LωN−m), with rmid ≤N 2/4.
Part (b). By AM–GM over the
(N
2
)
positive-root factors of (12),
dR(a) 1/(N
2) ≤1 +
1
(N
2
)
∑
1≤i<j≤N
∑j−1
r=i ar
j −i
= 1 +
1
(N
2
)
N−1
∑
r=1
SN(r) ar ≤1 + αNL,
proving (14).
To evaluate SN(r), group by d = j −i ∈{1, . . . , N −1} with a0 := min(r, N −r) and
b0 := max(r, N −r) = N −a0: the number of pairs (i, j) with 1 ≤i ≤r < j ≤N and j −i = d is d for
1 ≤d ≤a0, a0 for a0 < d ≤b0, and N −d for b0 < d ≤N −1. Summing count/d gives
SN(r) = a0 + a0(Hb0 −Ha0) + N(HN−1 −Hb0) −(N −1 −b0) = NHN −rHr −(N −r)HN−r,
since NHN−1 + 1 = NHN and a0 + b0 = N. Its discrete second difference is SN(r + 1) −2SN(r) + SN(r −
1) = −1
r −
1
N−r < 0, so SN(r) is strictly concave and symmetric (SN(r) = SN(N −r)), maximized at
r = m = ⌊N/2⌋. At N = 2m, M2m = 2m(H2m −Hm). At N = 2m + 1,
M2m+1 = (2m + 1)
(
H2m +
1
2m + 1
)
−mHm −(m + 1)
(
Hm +
1
m + 1
)
= (2m + 1)(H2m −Hm),
proving (15) and the exact parity-doubling identity. Since H2m −Hm = ∑m
j=1
1
m+j is a strictly increasing
lower Riemann sum for
∫1
0
dx
1+x = ln 2, we have 1
2 ≤H2m −Hm < ln 2.
Part (c).
On SU(N) with ⟨X, Y ⟩HS = −Tr(XY ), the Killing form is B(X, Y ) = 2N Tr(XY ) =
−2N⟨X, Y ⟩HS, giving Ric = −1
4B = N
2 and Bakry–Émery log-Sobolev constant ρLS = N
2 [1]. By Gross’s
theorem [5], the heat semigroup Ps contracts L2 →Lq for s ≥ln(q−1)
2ρLS
= ln(q−1)
N
= sq(N), so ∥Kt∥Lq =
∥Psq(N)Kt′∥Lq ≤∥Kt′∥L2. Applying (13), (14), and the exact composition count |{a ∈ZN−1
≥0
: ∑ar =
L}| =
(L+N−2
N−2
)
bounds each L-shell by τL. Each of the three factors in (16) is non-increasing in L ≥1
( L+N−1
L+1
= 1 + N−2
L+1 , 1+αN(L+1)
1+αNL
= 1 +
αN
1+αNL, and exp(−2t′(L + N −1
2))), yielding the exact geometric
majorant (17).
□


8
LLUIS ERIKSSON
Seff(B)
120
140
160
180
Single-link wall 168
168
B1
159
Bbody
4
158
B2
152
B⋆
4
141
B16
(a) D4 DS effective budget Seﬀ(B)
N
MN/N
0.45
0.50
0.55
0.60
0.65
0.70
2
3
4
5
6
7
8
9
ln 2 ≈0.69315
1
2
7
12
37
60
533
840
(b) Harmonic parity doubling MN/N
Figure 1. (a) Exact 4D D4 Dobrushin–Shlosman effective budget Seﬀ(B) = Sint(B) +
Sblock
ext
(B) = 168 −∆DS(B) (Theorem 3.1), showing strict contraction across B1 →B2 →
B⋆
4 →B16 even under worst-case frozen (I −Cint)−1, while body-diagonal Q3 pairs
Bbody
4
(159) strictly underperform B2 (158). (b) Exact harmonic Weyl-dimension constant
MN/N = H2⌊N/2⌋−H⌊N/2⌋(Theorem 4.1(b)), illustrating exact even/odd parity-doubling
plateaus converging monotonically to ln 2.
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-4B5F6CXKBE9649S2 and verified by three
standalone artifacts:
(1) the ast-audited zero-float Q/140-digit verifier (certify_so3_ds_weyl_tail.py), auditing pointwise collapse
(6) at 27 Pythagorean triples, exact 4D D4 star-incidence histograms and Q3 two-staple classes, 330
nontrivial SU(N) irreps against (13)–(14), and 140-digit mpmath.iv 2tshift tails;
(2) the 4/4 pytest suite (test_so3_ds_weyl_tail.py), independently replicating 60-digit Gegenbauer quad-
rature to < 10−35, L = 6 D4 conservation defects (20736 triangles), and Cartan-matrix identities;
and
(3) So3DsWeylTailCerts.lean, a standalone zero-axiom Lean 4.36.0 kernel compiled with zero warnings under
-DwarningAsError=true and empty #print axioms output.
Remark 5.1 (Honest scope). Theorems 2.1–4.1 establish exact two-link Riemannian Stein–Dirichlet formulas
on SU(2)2, exact leading-order multi-link Dobrushin–Shlosman conservation defects on 4D D4, and exact
all-SU(N) representation-theoretic and hypercontractive heat-kernel tail bounds; they do not claim a proof of
the interacting 4D continuum Yang–Mills mass gap. Nonlinear strong-coupling certification of full interacting
k-link block Hamiltonians combines these exact structural theorems with numerical or interval-verified multi-
link Poisson/Stein solvers.
References
[1] Dominique Bakry and Michel Émery. Diffusions hypercontractives. Séminaire de Probabilités XIX, Lecture Notes in Math-
ematics, 1123:177–206, 1985.
[2] William Celmaster. Gauge theories on the body-centered hypercubic lattice. Physical Review D, 26(10):2955–2963, 1982.
[3] Roland L. Dobrushin and Senya B. Shlosman. Constructive criterion for the uniqueness of Gibbs field. Statistical Physics
and Dynamical Systems, pages 347–370, 1985.
[4] William Fulton and Joe Harris. Representation Theory: A First Course. Springer-Verlag, New York, 1991.
[5] Leonard Gross. Logarithmic Sobolev inequalities. American Journal of Mathematics, 97(4):1061–1083, 1975.
[6] Gábor Szegő. Orthogonal Polynomials. American Mathematical Society, Providence, RI, 4th edition, 1975.
[7] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.

