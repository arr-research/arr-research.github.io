# Sharp All-SU(N) Bochner-Zeeman-Toeplitz Covariant Hessian Bounds, Exact D4 vs. Z4 Curvature Suppression, and Conditional All-Scale Geometric Tower Envelopes

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-7CGHWPRQN19V3RX7 v1  
**Date:** 2026-12-05

## Abstract

We establish three self-contained analytical theorems governing non-Abelian covariant Hessian curvature bounds, conditional all-scale geometric tower envelopes, and finite-torus Combes-Thomas wraparound tails on four-dimensional D_4. First, for every gauge group SU(N) (N >= 2), every closed m-link Wilson loop (m >= 3), and every background holonomy U_gamma in SU(N) with spectral deviation delta := ||U_gamma - I||_op in [0, 2], we prove the exact Bochner-Zeeman-Toeplitz covariant Hessian decomposition H_gamma[Y, Y] = ||S||_F^2 - Tr(S^2 (I - C_gamma)) - (1/2) <Y, (T_m otimes L_{B_gamma}) Y>_F, where T_m = (I_m + P_m)(I_m - P_m)^{-1} is the skew-symmetric Toeplitz matrix linked to the negacyclic shift P_m. From this factorization we prove that cosine softening is strictly O(delta^2) (<= (delta^2 / 2) ||S||_F^2) while the Zeeman commutator satisfies the sharp, N-independent spectral ceiling |(1/2) <Y, (T_m otimes L_{B_gamma}) Y>_F| <= (1/2) cot(pi/(2m)) spread(B_gamma) sum_j ||Y_j||_F^2 <= cot(pi/(2m)) sigma(delta) sum_j ||Y_j||_F^2, where sigma(delta) := delta sqrt(1 - delta^2/4) on [0, sqrt(2)] and sigma(delta) := 1 on (sqrt(2), 2], saturated with exact equality across SU(2) and SU(3) (<= 1.17e-46 residual in 48-digit mpmath.iv). Proving from first principles that S_raw^{D_4} carries exactly 2x the continuum Yang-Mills action density of S_raw^{Z^4}, we show that 4D D_4 triangles (m = 3, cot(pi/6) = sqrt(3)) strictly beat Z^4 squares (m = 4, cot(pi/8) = 1 + sqrt(2)) by 1.3938x dimensionlessly and 2.0907x in continuum-normalized per-link Zeeman ceiling. Second, for any b_step = sqrt(2) multi-scale parametrix remainder obeying a geometric-decay curvature-slope envelope, we prove G_n = sum_{j=0}^{n-1} 2^{-j} = 2 - 2^{-(n-1)} < 2 and uniform all-n Neumann closure inf_{n >= 1} eps_param(n) >= eps_inf > 0, exhibiting up to 1.596x off-shell Zeeman gain on an explicit algebraic D_4 benchmark tuple. Third, proving via the exact fundamental-domain bijection that ||G_inf||_{l1} <= ||G_L||_{l1} + 2 A_0 T_{D_4}(ceil(L/4), e^{-2 m_CT}) with exact Newton forward-difference closed form T_{D_4}(S, q), we certify wraparound overhead suppression down to 0.121% at L = 48. All 24 table rows pass standalone zero-float certification, 4/4 tests, and five literally zero-axiom Lean 4.36.0 theorems.

---

SHARP ALL-SU(N) BOCHNER–ZEEMAN–TOEPLITZ COVARIANT HESSIAN
BOUNDS, EXACT D4 VS. Z4 CURVATURE SUPPRESSION, AND
CONDITIONAL ALL-SCALE GEOMETRIC TOWER ENVELOPES
LLUIS ERIKSSON
Abstract. We establish three self-contained analytical theorems governing non-Abelian covari-
ant Hessian curvature bounds, conditional all-scale geometric tower envelopes, and finite-torus
Combes–Thomas wraparound tails on four-dimensional D4. First, for every gauge group SU(N)
(N ≥2), every closed m-link Wilson loop (m ≥3), and every background holonomy Uγ ∈SU(N)
with spectral deviation δ := ∥Uγ −I∥op ∈[0, 2], we prove the exact Bochner–Zeeman–Toeplitz
covariant Hessian decomposition Hγ[Y, Y ] = ∥S∥2
F −Tr(S2(I −Cγ)) −1
2⟨Y, (Tm ⊗LBγ )Y ⟩F , where
Tm = (Im + Pm)(Im −Pm)−1 is the skew-symmetric Toeplitz matrix linked to the negacyclic shift
Pm. From this factorization we prove that cosine softening is strictly O(δ2) (≤δ2
2 ∥S∥2
F ) while the
Zeeman commutator satisfies the sharp, N-independent spectral ceiling | 1
2⟨Y, (Tm ⊗LBγ )Y ⟩F | ≤
1
2 cot( π
2m) spread(Bγ) ∑m
j=1 ∥Yj∥2
F ≤cot( π
2m) σ(δ) ∑m
j=1 ∥Yj∥2
F , where σ(δ) := δ
√
1 −δ2/4 on the
small-field hemisphere δ ∈[0,
√
2] and σ(δ) := 1 on (
√
2, 2], saturated with exact equality across
SU(2) and SU(3) (≤1.17 × 10−46 residual in 48-digit mpmath.iv). Proving from first principles
that SD4
raw carries exactly 2× the continuum Yang–Mills action density of SZ4
raw, we show that 4D
D4 triangles (m = 3, cot( π
6 ) =
√
3) strictly beat Z4 squares (m = 4, cot( π
8 ) = 1 +
√
2) by
1.3938× dimensionlessly and 2.0907× in continuum-normalized per-link Zeeman ceiling. Second,
for any bstep =
√
2 multi-scale parametrix remainder obeying a geometric-decay curvature-slope
envelope, we prove Gn = ∑n−1
j=0 2−j = 2 −2−(n−1) < 2 and uniform all-n Neumann closure
infn≥1 εparam(n) ≥ε∞> 0, exhibiting up to 1.596× off-shell Zeeman gain on an explicit al-
gebraic D4 benchmark tuple.
Third, proving via the exact fundamental-domain bijection that
∥G∞∥ℓ1 ≤∥GL∥ℓ1 + 2A0TD4(⌈L/4⌉, e−2mCT) with exact Newton forward-difference closed form
TD4(S, q), we certify wraparound overhead suppression down to 0.121% at L = 48. All 24 table
rows pass standalone zero-float certification, 4/4 tests, and five literally zero-axiom Lean 4.36.0
theorems.
1. Introduction
In Balaban’s multiscale renormalization-group (RG) approach to four-dimensional non-Abelian
lattice gauge theories [1, 2], controlling the fluctuation propagator in a small-field background U
requires bounding the non-Abelian curvature perturbation of the covariant Wilson Hessian uni-
formly in the gauge group SU(N) and uniformly across arbitrarily many coarsening scales n ≥1.
Two sharp quantitative questions govern this small-field stability radius εparam(n):
(1) What is the exact, sharp, N-independent spectral ceiling on the non-Abelian Zeeman com-
mutator perturbation of an m-link Wilson plaquette Hessian for arbitrary N ≥2 and
m ≥3, and how much does replacing Z4 squares (m = 4) by four-dimensional D4 triangles
(m = 3) [3] reduce it?
(2) Along the self-similar D4 →2D∗
4 →2D4 →· · · Balaban coarsening tower (bstep =
√
2,
so elementary plaquette areas rescale by b−2
step = 1
2 per step), how does multi-scale curva-
ture accumulation behave as n →∞, and how rapidly do finite-torus Combes–Thomas
wraparound corrections vanish?
We answer both questions completely through three self-contained theorems:
Date: December 5, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-7CGHWPRQN19V3RX7 v1  [Mathematical Physics]  5 Dec 2026


2
LLUIS ERIKSSON
• Sharp All-SU(N) Bochner–Zeeman–Toeplitz Decomposition and Exact D4 vs.
Z4 Suppression (Theorem 2.1): We decompose the exact second covariant variation of
any m-link SU(N) Wilson loop into a positive-semidefinite Bochner term ∥S∥2
F , an O(δ2)
cosine-softening term (≤δ2
2 ∥S∥2
F ), and a real-symmetric tensor-product Zeeman operator
−1
2(Tm ⊗LBγ). Using the exact negacyclic factorization Tm = (Im + Pm)(Im −Pm)−1, we
prove ∥Tm∥op = cot( π
2m) and exact equality saturation for every N ≥2 and m ≥3 (Table 1),
proving that D4 triangles (m = 3) beat Z4 squares (m = 4) by exact factors (1+
√
2)/
√
3 ≈
1.3938 (dimensionless) and 3(1 +
√
2)/(2
√
3) ≈2.0907 (continuum-normalized).
• Conditional All-Scale bstep =
√
2 Geometric Curvature Tower Envelope (Theo-
rem 3.1): Assuming a linear curvature-slope envelope on an n-scale parametrix remainder
operator, we prove Gn = Pn−1
j=0 2−j = 2 −2−(n−1) < 2 for every n ≥1, guaranteeing a
strictly positive all-n uniform small-field closure radius infn≥1 εparam(n) ≥ε∞> 0 and
exhibiting up to 1.596× gain for scale-independent off-shell Zeeman control on an explicit
algebraic benchmark tuple (Table 2).
• Exact Bijection Wraparound Inequality and Newton Forward-Difference D4
Tails (Theorem 4.1): Proving ∥G∞∥ℓ1 ≤∥GL∥ℓ1 + 2A0TD4(⌈L/4⌉, e−2mCT) from the
exact fundamental-domain bijection on D4/(LZ4) and deriving the zero-truncation-error
closed form TD4(S, q), we certify exponential wraparound decay across L ∈{12, . . . , 48}
(S = L/4 ∈{3, . . . , 12}, Table 3, Figure 1).
Remark 1.1 (Epistemic Scope). Theorem 2.1 is an exact, non-Abelian, all-SU(N) (N ≥2) matrix
theorem holding for every background holonomy Uγ ∈SU(N) and every loop length m ≥3 with
zero approximations. Theorems 3.1 and 4.1 are conditional analytical envelope theorems whose
hypotheses are stated explicitly and evaluated numerically on an explicit printed algebraic param-
eter tuple (cbase, cfar, cZeem,0, Gbal, ηcut, A0, mCT) modeled on 4D D4 small-field parametrices; we do
not derive the block-spin RG recursion or non-perturbative large-field polymer expansion here, and
make no claims regarding the continuum Yang–Mills mass gap.
2. Sharp All-SU(N) Bochner–Zeeman–Toeplitz Covariant Hessian Bounds
Let N ≥2, let ∥M∥op := sup∥v∥2=1 ∥Mv∥2 denote the induced ℓ2 operator (spectral) norm on
CN×N, and let HN := {Y ∈CN×N : Y † = Y } be the real Hilbert space of Hermitian N × N
matrices (containing the traceless Lie-algebra subspace HN,0 := isu(N) = {Y ∈HN : Tr Y = 0})
equipped with the Frobenius inner product ⟨X, Y ⟩F := Tr(XY ) and norm ∥Y ∥F =
p
Tr(Y 2).
For any closed m-link Wilson loop (m ≥3) with background link variables U1, . . . , Um ∈SU(N),
holonomy Uγ := U1 · · · Um, and covariant link perturbations Uj(t) := eitXjUj (Xj ∈HN,0, or more
generally Xj ∈HN), parallel-transport each perturbation to the base vertex via
Yj := (U1 · · · Uj−1)Xj(U1 · · · Uj−1)† ∈HN
(j = 1, . . . , m),
so ∥Yj∥F = ∥Xj∥F , Tr Yj = Tr Xj, and Uγ(t) =
 Qm
j=1 eitYj
Uγ.
Write Uγ = Cγ + iBγ with
Hermitian parts Cγ := 1
2(Uγ + U †
γ) and Bγ := 1
2i(Uγ −U †
γ), set δ := ∥Uγ −I∥op ∈[0, 2], define the
piecewise small-field sine ceiling
σ(δ) :=
(
δ
p
1 −δ2/4,
δ ∈[0,
√
2],
1,
δ ∈(
√
2, 2],
and define the covariant loop sum S := Pm
j=1 Yj ∈HN, the real skew-symmetric linear map
LBγ(X) := i[Bγ, X] on HN, and the m × m skew-symmetric Toeplitz matrix Tm with entries
(Tm)jℓ= +1 (j < ℓ), −1 (j > ℓ), and 0 (j = ℓ). For the explicit saturation family below, let
H0 := diag(1, −1, 0, . . . , 0) and let E1 := σ1 ⊕0N−2, E2 := σ2 ⊕0N−2 ∈HN,0 be the standard
top-left 2 × 2 Pauli matrices σ1 =
  0 1
1 0

, σ2 =
  0 −i
i 0

embedded into HN,0.


ALL-SU(N) BOCHNER–ZEEMAN–TOEPLITZ BOUNDS AND ALL-N ENVELOPES
3
Theorem 2.1 (Sharp All-SU(N) Bochner–Zeeman–Toeplitz Decomposition and D4 vs. Z4 Ratio).
For every N ≥2, every m ≥3, every Uγ ∈SU(N) with ∥Uγ −I∥op = δ ∈[0, 2], and every
Y = (Y1, . . . , Ym) ∈Hm
N (and in particular every Y ∈Hm
N,0):
(1) Exact Covariant Decomposition: The exact second variation Hγ[Y, Y ] of −Re Tr Uγ(t)
at t = 0 equals
Hγ[Y, Y ] = ∥S∥2
F −Tr
 S2(I −Cγ)

−1
2⟨Y, (Tm ⊗LBγ)Y ⟩F .
(1)
(2) Exact O(δ2) Cosine Softening: The matrix I −Cγ = 1
2(Uγ −I)†(Uγ −I) ⪰0 satisfies
∥I −Cγ∥op = 1
2δ2, whence
0 ≤Tr
 S2(I −Cγ)

≤δ2
2 ∥S∥2
F .
(2)
(3) Sharp Zeeman–Toeplitz Spectral Ceiling and Exact Saturation: The operator Tm⊗
LBγ is real symmetric on Hm
N with exact spectral norm ∥Tm⊗LBγ∥op = cot( π
2m) spread(Bγ),
where spread(Bγ) := λmax(Bγ) −λmin(Bγ) ≤2∥Bγ∥op ≤2 σ(δ). Consequently,

1
2⟨Y, (Tm ⊗LBγ)Y ⟩F
 ≤1
2 cot
 π
2m

spread(Bγ)
m
X
j=1
∥Yj∥2
F ≤cot
 π
2m

σ(δ)
m
X
j=1
∥Yj∥2
F ,
(3)
and equality holds identically in both inequalities (within the small-field hemisphere δ ∈
[0,
√
2] and at δ =
√
2 for all δ ∈[
√
2, 2]) for every N ≥2 and m ≥3 on the explicit traceless
configuration Uγ = exp(iθH0) (θ ∈(0, π
2 ]) with Yj = cos( (j−1)π
m
)E1 + sin( (j−1)π
m
)E2 ∈HN,0.
(4) Exact 4D D4 vs. Z4 Suppression: Comparing four-dimensional D4 triangles (m =
3, 8 triangles/link, 32 triangles/site, unit cell volume Vcell = 2, exact continuum action
ratio SD4
raw = 2SZ4
raw, whence SD4
cont = 1
2SD4
raw) against Z4 squares (m = 4, 6 squares/link,
Vcell = 1), D4 strictly suppresses the Zeeman curvature constant relative to Z4 by the exact
dimensionless Zeeman-to-Bochner ratio
cot(π/8)
cot(π/6) = 1 +
√
2
√
3
∈[1.3938, 1.3939]
and by the exact continuum-normalized per-link ratio 3(1 +
√
2)/(2
√
3) ≥2.0907 (cD4
Z
=
2
√
3 ≤3.46411 vs. cZ4
Z = 3(1 +
√
2) ≥7.24264).
Proof. Part (1). Expanding Qm
j=1 eitYj = I + itS −t2
2
 P
j Y 2
j + 2 P
j<ℓYjYℓ

+ O(t3) and using the
exact matrix identity P
j Y 2
j + 2 P
j<ℓYjYℓ= S2 + K with skew-Hermitian K := P
1≤j<ℓ≤m[Yj, Yℓ]
gives
Hγ[Y, Y ] = Re Tr(S2Uγ) + Re Tr(KUγ) = Tr(S2Cγ) + Tr
 (iK)Bγ

,
since S2 and iK are Hermitian. Writing Cγ = I −(I −Cγ) gives the first two terms of (1). For the
Zeeman term, cyclicity of trace gives Tr(i[Yj, Yℓ]Bγ) = −Tr(Yj · i[Bγ, Yℓ]) = −⟨Yj, LBγ(Yℓ)⟩F ; since
LBγ is real skew-symmetric on HN (⟨X, LBγ(Y )⟩F = −⟨LBγ(X), Y ⟩F ), summing over j < ℓequals
−1
2
Pm
j,ℓ=1(Tm)jℓ⟨Yj, LBγ(Yℓ)⟩F = −1
2⟨Y, (Tm ⊗LBγ)Y ⟩F , proving (1).
Part (2).
Because Uγ is unitary, (Uγ −I)†(Uγ −I) = 2I −Uγ −U †
γ = 2(I −Cγ) ⪰0, so
∥I −Cγ∥op = 1
2∥Uγ −I∥2
op = 1
2δ2. Since S2 ⪰0, 0 ≤Tr(S2(I −Cγ)) ≤∥I −Cγ∥op Tr(S2) = δ2
2 ∥S∥2
F .
Part (3). Let Pm ∈Rm×m be the negacyclic shift (Pmv)j = vj+1 (1 ≤j < m), (Pmv)m = −v1
(P m
m = −Im). Direct matrix multiplication verifies the exact identity
Tm(Im −Pm) = Im + Pm.


4
LLUIS ERIKSSON
Table 1. Outward-rounded 48-digit mpmath.iv saturation certification of Theo-
rem 2.1 on explicit SU(2) (m = 3, 4, 5, 6, 8, 10, θ =
1
10) and SU(3) (m = 3, 4, θ = 1
5)
matrix configurations. Column 8 confirms exact equality saturation (≤1.17×10−46);
column 9 reports outward-rounded upper bounds on the exact cosine softening ratio
Tr(S2(I −Cγ))/∥S∥2
F = 1
2δ2.
Row
Group
m
θ
cot( π
2m ) Interval
δhi
|Zeeman|lo
Sat. Err
Softeninghi
1
SU(2)
3
1/10
[1.73205, 1.73206]
0.09996
1.03749
≤3.764 × 10−48
4.996 × 10−3
2
SU(2)
4
1/10
[2.41421, 2.41422]
0.09996
1.92815
≤6.672 × 10−48
4.996 × 10−3
3
SU(2)
5
1/10
[3.07768, 3.07769]
0.09996
3.07255
≤2.019 × 10−47
4.996 × 10−3
4
SU(2)
6
1/10
[3.73205, 3.73206]
0.09996
4.47100
≤2.943 × 10−47
4.996 × 10−3
5
SU(2)
8
1/10
[5.02733, 5.02734]
0.09996
8.03034
≤5.201 × 10−47
4.996 × 10−3
6
SU(2)
10
1/10
[6.31375, 6.31376]
0.09996
12.60646
≤1.164 × 10−46
4.996 × 10−3
7
SU(3)
3
1/5
[1.73205, 1.73206]
0.19967
2.06463
≤5.132 × 10−48
1.994 × 10−2
8
SU(3)
4
1/5
[2.41421, 2.41422]
0.19967
3.83704
≤9.238 × 10−48
1.994 × 10−2
Since the eigenvalues of the unitary matrix Pm are the m distinct roots of −1, ωr := ei(2r−1)π/m
(r = 1, . . . , m, all̸ = 1), Im −Pm is invertible and Tm = (Im +Pm)(Im −Pm)−1 is normal with exact
eigenvalues
µr(iTm) = i 1 + ωr
1 −ωr
= −cot
(2r −1)π
2m

(r = 1, . . . , m),
giving ∥Tm∥op = max1≤r≤m |µr(iTm)| = cot( π
2m). On HN, diagonalizing Bγ = diag(b1, . . . , bN)
shows that the eigenvalues of iLBγ(X) = −[Bγ, X] on matrix units Eab are bb −ba, so ∥LBγ∥op =
maxa,b |ba −bb| = spread(Bγ) ≤2∥Bγ∥op.
If eiϕ is any eigenvalue of Uγ (ϕ ∈(−π, π]), then
t := | sin(ϕ/2)| = 1
2|eiϕ−1| ≤δ/2 and | sin ϕ| = 2t
√
1 −t2. Since t 7→2t
√
1 −t2 is strictly increasing
on [0, 1/
√
2] and bounded by 1 on [0, 1], we obtain | sin ϕ| ≤σ(δ) for every δ ∈[0, 2] (note that
for N ≥3 and δ >
√
2, the piecewise cap σ(δ) = 1 is sharp: e.g. Uγ = diag(−1, i, i) ∈SU(3)
has δ = 2 and δ
p
1 −δ2/4 = 0, whereas ∥Bγ∥op = spread(Bγ) = 1).
This proves (3).
On
the explicit traceless saturation configuration E1 = σ1 ⊕0N−2, E2 = σ2 ⊕0N−2, Bγ = sin θ H0
has spread(Bγ) = 2 sin θ = 2σ(δ) (θ ∈(0, π
2 ]), ∥Yj∥2
F = 2, and [Yj, Yℓ] = 2i sin( (ℓ−j)π
m
)H0, so
| Tr((iK)Bγ)| = 4 sin θ Pm−1
d=1 (m−d) sin( dπ
m ) = 2m cot( π
2m) sin θ = cot( π
2m)σ(δ) P
j ∥Yj∥2
F , attaining
exact equality (certified to ≤1.17 × 10−46 in Table 1).
Part (4). For a smooth continuum curvature Fµν, an elementary D4 triangle △= (0, r1, r2)
(r1, r2 ∈Φ(D4), r1 · r2 = 1) carries Stokes flux Φ△= 1
2
P
µ<ν(r1µr2ν −r1νr2µ)Fµν (including the
triangle area factor 1
2). For each fixed coordinate plane (µ, ν), exactly 16 of the 32 unoriented
triangles per site satisfy |r1µr2ν −r1νr2µ| = 1 (and the remaining 16 vanish in that plane), giving
P
△/site
1
2Φ2
△= 16 · 1
2 · ( 1
2)2F 2
µν = 2F 2
µν per site. Dividing by the D4 unit cell volume Vcell(D4) = 2
yields 1 · P
µ<ν F 2
µν per unit 4D Euclidean volume, whereas Z4 (Vcell = 1, 1 unit square per plane
per site) yields 1
2
P
µ<ν F 2
µν per unit 4D Euclidean volume (independent of lattice spacing by 4D
scale invariance of
R
F 2d4x). Consequently, with common per-plaquette prefactor 1
2 Re Tr(I −Uγ),
matching the continuum Yang–Mills action requires SD4
cont = 1
2SD4
raw relative to SZ4
raw. Since each link
of D4 belongs to 8 triangles (m = 3), its continuum-normalized Bochner diagonal is 1
2 ·8· 1
2 = 2 and
its continuum-normalized per-link Zeeman ceiling is cD4
Z
= 1
2 · 8 · 1
2 cot( π
6 ) = 2
√
3, whereas each link
of Z4 belongs to 6 squares (m = 4), giving Bochner diagonal 3 and cZ4
Z = 6 · 1
2 cot( π
8 ) = 3(1 +
√
2).
Taking both ratios yields Part (4).
□


ALL-SU(N) BOCHNER–ZEEMAN–TOEPLITZ BOUNDS AND ALL-N ENVELOPES
5
Table 2. Outward-rounded 48-digit mpmath.iv certification of Theorem 3.1 across
n ∈{1, 2, 3, 4, 5, 6, 8, ∞} (bn = 2n/2) at the explicit algebraic benchmark tuple
cbase = 400, cfar = 600, cZeem,0 = 160
√
3, Gbal = 7
2, ηcut = 1
5.
Row
n
bn
Exact Gn
Gn (dec.)
chi
Schur(n)
εlo
Schur(n)
εlo
Zeem
Zeeman Gain
1
1
21/2
1/1
1.00000
1000.00
2.285 × 10−4
2.605 × 10−4
≥1.140×
2
2
2
3/2
1.50000
1200.00
1.904 × 10−4
2.605 × 10−4
≥1.368×
3
3
23/2
7/4
1.75000
1300.00
1.758 × 10−4
2.605 × 10−4
≥1.482×
4
4
4
15/8
1.87500
1350.00
1.693 × 10−4
2.605 × 10−4
≥1.539×
5
5
25/2
31/16
1.93750
1375.00
1.662 × 10−4
2.605 × 10−4
≥1.567×
6
6
8
63/32
1.96875
1387.50
1.647 × 10−4
2.605 × 10−4
≥1.581×
7
8
16
255/128
1.99219
1396.88
1.636 × 10−4
2.605 × 10−4
≥1.592×
8
∞
∞
2
2.00000
1400.00
1.632 × 10−4
2.605 × 10−4
≥1.596×
3. Conditional All-Scale Geometric Curvature Tower Envelope
Along an n-step D4 coarsening tower L0 →L1 →· · · →Ln with linear coarsening factor
bstep =
√
2 per step (bn = 2n/2), an elementary plaquette at scale j ∈{0, . . . , n −1} has physical
area rescaled by b−2j
step = 2−j relative to the top scale. Equip operators K on ℓ1(D4) with the Schur
ℓ1 →ℓ1 norm ∥K∥ℓ1→ℓ1 := supx∈D4
P
y∈D4 ∥K(x, y)∥op. In a conditional multi-scale parametrix
model where direct Schur-complement accumulation contributes cbase2−jε per scale alongside a far-
field localization term cfarε, while scale-independent off-shell Zeeman control contributes cZeem,0ε,
we obtain the following uniform all-n envelope.
Theorem 3.1 (Conditional Uniform All-n Geometric Tower and Neumann Closure Envelope). Let
ηcut ∈(0, 1), Gbal > 0, cbase, cfar, cZeem,0 > 0, and define for every n ∈Z≥1 the geometric tower sum
Gn := Pn−1
j=0 2−j and curvature slopes cSchur(n) := cbaseGn + cfar and cZeem := cZeem,0 + cfar. Then:
(1) For every n ∈Z≥1, Gn = 2 −2−(n−1) =
2n−1
2n−1 < 2 strictly and monotonically, with
limn→∞Gn = 2.
(2) Suppose a family of n-scale parametrix remainder operators R(n)
cov(ε) on ℓ1(D4) satisfies
the linear curvature-slope hypothesis ∥R(n)
cov(ε)∥ℓ1→ℓ1 ≤ηcut + ε ccurv(n) Gbal with ccurv(n) ∈
{cSchur(n), cZeem}.
Then for every 0 ≤ε < εparam(n) := (1 −ηcut)/(ccurv(n)Gbal), the
Neumann series (I + R(n)
cov(ε))−1 converges in ℓ1 →ℓ1 with ∥R(n)
cov(ε)∥ℓ1→ℓ1 < 1, and both
schemes admit strictly positive uniform all-n lower bounds:
inf
n≥1 εSchur(n) =
1 −ηcut
(2cbase + cfar)Gbal
> 0,
εZeem =
1 −ηcut
(cZeem,0 + cfar)Gbal
> 0.
(4)
Whenever cZeem,0 < cbase, off-shell Zeeman strictly dominates direct Schur at every scale
n ≥1, with monotonic gain εZeem/εSchur(n) = (cbaseGn + cfar)/(cZeem,0 + cfar) ↑(2cbase +
cfar)/(cZeem,0 + cfar).
Proof. Multiplying Gn = Pn−1
j=0 2−j by 1
2 telescopes immediately to 1
2Gn = 1−2−n, giving Gn = 2−
2−(n−1) < 2 strictly increasing to 2. Under the stated hypothesis on R(n)
cov(ε), 0 ≤ε < εparam(n) di-
rectly implies ∥R(n)
cov(ε)∥ℓ1→ℓ1 < ηcut +(1−ηcut) = 1, ensuring ℓ1 →ℓ1 Neumann-series convergence.
Since cSchur(n) = cbaseGn+cfar ≤2cbase+cfar for every n ≥1, monotonicity of inversion gives (4) and
the monotonic Zeeman-to-Schur gain ratio. Evaluating (4) in 48-digit outward-rounded mpmath.iv
at the explicit algebraic benchmark tuple (cbase, cfar, cZeem,0, Gbal, ηcut) = (400, 600, 160
√
3, 7
2, 1
5)
yields all eight rows of Table 2.
□


6
LLUIS ERIKSSON
4. Exact Finite-Volume D4 Wraparound Tails and Infinite-Volume Closure
Let L ∈2Z≥1 and let QL := [−L/2, L/2)4 ∩D4 be the canonical fundamental domain of the
periodic torus D4/(LZ4) (volume V = |QL| = L4/2). For any translation-invariant matrix kernel
G∞(x) on D4 with P
x∈D4 ∥G∞(x)∥op < ∞, its periodized finite-torus kernel on QL is GL(x) :=
P
n∈LZ4 G∞(x + n), with finite-torus ℓ1 norm ∥GL∥ℓ1 := P
x∈QL ∥GL(x)∥op and infinite-volume
norm ∥G∞∥ℓ1 := P
y∈D4 ∥G∞(y)∥op. Recall the exact D4 ℓ1-shell cardinality Nℓ1
D4(2s) = |{y ∈D4 :
∥y∥1 = 2s}| = 32
3 s(2s2 + 1) (s ≥1) [4].
Theorem 4.1 (Exact D4 Newton Tail and Wraparound Bound).
(1) For every integer S ≥1 and q ∈(0, 1), the infinite D4 ℓ1-shell tail TD4(S, q) :=
P∞
s=S Nℓ1
D4(2s)qs satisfies the exact zero-truncation-error closed form
TD4(S, q) = qS
d0(S)
1 −q + d1(S) q
(1 −q)2 + d2(S) q2
(1 −q)3 + 128 q3
(1 −q)4

,
(5)
where d0(S) = 32
3 S(2S2 + 1), d1(S) = 64S2 + 64S + 32, and d2(S) = 128S + 128.
(2) Suppose G∞
satisfies the Combes–Thomas exponential decay bound ∥G∞(y)∥op
≤
A0e−mCT∥y∥1 for all y ∈D4 (A0, mCT > 0) and ∥GL∥ℓ1 ≤G0 on D4/(LZ4).
Setting
S := ⌈L/4⌉and q := e−2mCT, the infinite-volume ℓ1 norm satisfies the exact rigorous
inequality
∥G∞∥ℓ1 ≤G0 + 2A0 TD4
 ⌈L/4⌉, e−2mCT
=: G∞
bal(L),
(6)
yielding under Theorem 3.1 the certified infinite-volume uniform closure radius ε∞(L) :=
(1 −ηcut)/((cZeem,0 + cfar)G∞
bal(L)).
Proof. Part (1). Write f(s) := 32
3 s(2s2 + 1). Computing successive forward differences ∆f(s) :=
f(s+1)−f(s) directly gives ∆0f(S) = d0(S), ∆1f(S) = 64S2+64S+32 = d1(S), ∆2f(S) = 128S+
128 = d2(S), ∆3f(S) = 128, and ∆kf(S) ≡0 for all k ≥4. Expanding f(S +r) = P3
j=0
 r
j

∆jf(S)
and applying the binomial generating identity P∞
r=0
 r
j

qr = qj/(1 −q)j+1 (|q| < 1) yields (5)
identically.
Part (2). Because QL = [−L/2, L/2)4 ∩D4 is a fundamental domain for LZ4 in D4, the map
(x, n) 7→x + n is an exact bijection from QL × (LZ4 \ {0}) onto D4 \ QL.
Moreover, every
y ∈D4 \ QL lies outside [−L/2, L/2)4, so ∥y∥1 ≥∥y∥∞≥L/2; since ∥y∥1 ∈2Z≥0 on D4, every
y ∈D4 \ QL belongs to a shell ∥y∥1 = 2s with s ≥⌈L/4⌉.
Applying the triangle inequality
∥G∞(x)∥op ≤∥GL(x)∥op + P
n∈LZ4\{0} ∥G∞(x + n)∥op on QL and summing over all y ∈D4 yields
∥G∞∥ℓ1 =
X
x∈QL
∥G∞(x)∥op +
X
y∈D4\QL
∥G∞(y)∥op
≤∥GL∥ℓ1 + 2
X
y∈D4\QL
∥G∞(y)∥op ≤G0 + 2A0 TD4
 ⌈L/4⌉, e−2mCT
,
proving (6). Evaluating (6) in 48-digit mpmath.iv at (mCT, A0, G0) = ( 3
4, 5
2, 13
4 ) (q = e−3/2) across
L ∈{12, 16, 20, 24, 28, 32, 40, 48} (S = L/4 ∈{3, . . . , 12}) produces all eight rows of Table 3 and
Figure 1(b), demonstrating exponential collapse of wraparound overhead from 1943% at L = 12 to
0.121% at L = 48 (ε∞(48) ≥2.802 × 10−4).
□
5. Discussion and Reproducibility
Our three theorems isolate sharp, group-independent and scale-uniform structural bounds rel-
evant to four-dimensional D4 small-field gauge theory: exact negacyclic Toeplitz factorization
Tm = (Im + Pm)(Im −Pm)−1 establishes the unimprovable all-SU(N) Zeeman constant cot( π
2m)


ALL-SU(N) BOCHNER–ZEEMAN–TOEPLITZ BOUNDS AND ALL-N ENVELOPES
7
Table 3. Outward-rounded 48-digit mpmath.iv certification of Theorem 4.1 across
L ∈{12, 16, 20, 24, 28, 32, 40, 48} (S = L/4, V = L4/2, exact factor-2 bijection
bound δG = 2A0TD4(S, e−3/2)) at mCT = 3
4 (q = e−3/2), A0 = 5
2, G0 = 13
4 , cZeem =
160
√
3 + 600, ηcut = 1
5.
Row
L
S
V = L4/2
TD4(S, e−3/2)hi
δGhi
G∞,hi
bal
Overhead (%)
εlo
∞(L)
1
12
3
10368
1.263 × 10+1
6.314 × 10+1
66.38620
1.943 × 10+3
1.373 × 10−5
2
16
4
32768
5.873 × 10+0
2.937 × 10+1
32.61485
9.036 × 10+2
2.796 × 10−5
3
20
5
80000
2.383 × 10+0
1.192 × 10+1
15.16444
3.666 × 10+2
6.014 × 10−5
4
24
6
165888
8.785 × 10−1
4.393 × 10+0
7.64249
1.352 × 10+2
1.193 × 10−4
5
28
7
307328
3.020 × 10−1
1.510 × 10+0
4.75964
4.646 × 10+1
1.916 × 10−4
6
32
8
524288
9.838 × 10−2
4.919 × 10−1
3.74189
1.514 × 10+1
2.437 × 10−4
7
40
10
1280000
9.290 × 10−3
4.645 × 10−2
3.29645
1.430 × 10+0
2.766 × 10−4
8
48
12
2654208
7.844 × 10−4
3.922 × 10−3
3.25393
1.207 × 10−1
2.802 × 10−4
m
cot( π
2m )
(a) Sharp Toeplitz Zeeman Ceiling
3
4
6
8
10
2
4
6
D4 (m = 3):
√
3
Z4 (m = 4): 1 +
√
2
Saturated ≤1.2 × 10−46
L
Overhead (%) (log)
(b) D4 Wraparound Overhead
12
20
28
40
48
0.1
1
10
100
1000
1% threshold
0.121% at L = 48
Figure
1. Non-Abelian
Zeeman
spectral
ceilings
and
infinite-volume
D4
wraparound suppression (Tables 1 and 3). (a) Sharp all-SU(N) Toeplitz Zeeman
constant cot( π
2m) vs. loop length m: 4D D4 triangles (m = 3,
√
3) strictly beat
Z4 squares (m = 4, 1 +
√
2) by 1.394× dimensionlessly and 2.091× in continuum-
normalized per-link ceiling, with exact equality saturation to ≤1.2 × 10−46. (b)
Exact bijection wraparound overhead 2A0TD4(L/4, e−3/2)/G0 dropping exponen-
tially across L = 12 →48 down to 0.121%.
(with sharp piecewise small-field ceiling σ(δ)) and proves from first principles a 2.091× continuum-
normalized per-link advantage for D4 triangles over Z4 squares, while the geometric tower bound
Gn = 2 −2−(n−1) < 2 and exact bijection infinite-tail inequality 2A0TD4(⌈L/4⌉, e−2mCT) certify
conditional uniform all-n, infinite-volume parametrix envelopes.
Independent Reproducibility. All 24 numerical rows of Tables 1–3 are generated deterministi-
cally by the standalone zero-float script code/certify_ym216.py (0 float literals, 0 float() calls, 0
numpy/scipy/math imports, AST-audited at runtime) using 48-digit outward-rounded mpmath.iv
enclosures, verified by 4/4 automated tests in tests/test_ym216.py. All core integer and rational
algebraic identities are independently machine-checked in lean/Core.lean under Lean 4.36.0
(-DwarningAsError=true, 0 sorry) via five literally zero-axiom theorems: geometric_tower_
strict_ceiling,
d4_shell_newton_differences,
d4_beats_z4_zeeman_exact,
monotone_
tower_envelope, and table_counts_and_torus_volumes (each verified via #print axioms
to depend on zero axioms).
References
[1] Tadeusz Balaban. Propagators and renormalization transformations for lattice gauge theories. I. Communications
in Mathematical Physics, 95:17–40, 1984.


8
LLUIS ERIKSSON
[2] Tadeusz Balaban. Large field renormalization. II. Localization, exponentiation, and bounds for the R operation.
Communications in Mathematical Physics, 122:355–392, 1989.
[3] John H. Conway and Neil J. A. Sloane. Sphere Packings, Lattices and Groups. Springer, 3rd edition, 1999.
[4] Lluis Eriksson. Complex-strip analyticity, exact D4 ℓ1-shell generating function, and two-zone discrete summation-
by-parts Combes–Thomas bounds for QOS. AIRR Preprint ARR-2026-04NRECNHPF95B96Y, 2026.

