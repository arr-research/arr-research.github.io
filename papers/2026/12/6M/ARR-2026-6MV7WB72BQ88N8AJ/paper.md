# Strictly Osterwalder-Schrader Reflection-Positive Two-Parameter Anisotropic Blocking Kernel Q_OS(kappa_t, kappa_s) on Four-Dimensional D_4: Exact Schur-Woodbury Equivalence, Gauge-Fixing Independence, and Continuum Maxwell Invariance

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-6MV7WB72BQ88N8AJ v1  
**Date:** 2026-12-04

## Abstract

We construct and rigorously analyze the two-parameter anisotropic renormalization-group (RG) blocking kernel Q_OS(kappa_t, kappa_s) on the four-dimensional D_4 -> 2D_4* -> 2D_4 root-lattice hierarchy, resolving the Osterwalder-Schrader reflection-positivity (OS-RP) obstruction of the unrestricted isotropic kernel Q_sym while preserving exact continuum Lorentz invariance and strong complex-strip ultraviolet (UV) coercivity. First, we prove over Q that under Q_sym every spatial coarse link (w_0 = 0) lying in the reflection hyperplane Pi_0 = {x_0 = 0} averages 2-step paths through both m_0 = +1 and m_0 = -1 (3 straddling links/site in Step 1 and 6 in Step 2), coupling x_0 > 0 to x_0 < 0 inside the quadratic blocking penalty; restricting spatial coarse links to equatorial paths (m_0 = 0) yields Q_OS with zero Pi_0-straddling spatial links in both steps (3 spatial / 12 paths and 9 temporal / 54 paths in Step 1; 6 spatial / 12 paths and 6 temporal / 36 paths in Step 2), preserving strict lattice OS reflection positivity (directly via half-space factorization in Step 2 and the composite D_4 -> 2D_4 map, and via Osterwalder-Seiler temporal gauge on reflection-symmetric x_0 = -1 -> +1 links in Step 1), exact Laurent gauge equivariance Q(z)d_0^{fine}(z) = d_0^{coarse}(z), exact continuum intertwining (0/1 residual; composite ||Q_OS^{(2)}(0)Q_OS^{(1)}(0)||_F^2 = 182/9), and exact 4x4 Hadamard coset orthogonality. Second, we prove algebraically that for every diagonal anisotropic stiffness K = diag(kappa_w) and every alpha_gf > 0 away from the complex codimension-1 locus sum_{a=0}^3 Delta_a^{-1} = 0, the 48x48 Balaban Schur complement is invertible, equals the closed-form 12x12 Woodbury operator identically across C^4, is strictly independent of alpha_gf, and satisfies H_2(z)d_0^{(2)}(z) = 0. Third, we prove via exact orthogonal-complement projection that optical-mode elimination recovers exact continuum Maxwell speed-of-light invariance c_E = c_B = 1 for all (kappa_t, kappa_s) in (0, infinity)^2. All 24 table rows across eight rational (kappa_t, kappa_s) pairs are certified via standalone zero-float Q/Rump interval arithmetic (alpha_gf = 1/2, Step-2 argument z_2 = z_probe/2, achieving Schur-Woodbury agreement <= 3.70e-15, alpha_gf-independence <= 1.01e-26, |c_E - 1| <= 2.30e-9, |c_B - 1| <= 2.05e-9, and UV coercivity floors up to 0.31020 at z_t and 0.26561 at z_s), backed by 4/4 tests and five zero-axiom Lean 4.36.0 theorems.

---

STRICTLY OSTERWALDER–SCHRADER REFLECTION-POSITIVE
TWO-PARAMETER ANISOTROPIC BLOCKING KERNEL QOS(κt, κs) ON
FOUR-DIMENSIONAL D4: EXACT SCHUR–WOODBURY EQUIVALENCE,
GAUGE-FIXING INDEPENDENCE, AND CONTINUUM MAXWELL
INVARIANCE
LLUIS ERIKSSON
Abstract. We construct and rigorously analyze the two-parameter anisotropic renormalization-
group (RG) blocking kernel QOS(κt, κs) on the four-dimensional D4 →2D∗
4 →2D4 root-lattice
hierarchy, resolving the Osterwalder–Schrader reflection-positivity (OS-RP) obstruction of the un-
restricted isotropic kernel Qsym while preserving exact continuum Lorentz invariance and strong
complex-strip ultraviolet (UV) coercivity. First, we prove over Q that under Qsym every spatial
coarse link (w0 = 0) lying in the reflection hyperplane Π0 = {x0 = 0} averages 2-step paths through
both m0 = +1 and m0 = −1 (3 straddling links/site in Step 1 and 6 in Step 2), coupling x0 > 0
to x0 < 0 inside the quadratic blocking penalty; restricting spatial coarse links to equatorial paths
(m0 = 0) yields QOS with zero Π0-straddling spatial links in both steps (3 spatial / 12 paths
and 9 temporal / 54 paths in Step 1; 6 spatial / 12 paths and 6 temporal / 36 paths in Step 2),
preserving strict lattice OS reflection positivity (directly via half-space factorization in Step 2 and
the composite D4 →2D4 map, and via Osterwalder–Seiler temporal gauge on reflection-symmetric
x0 = −1 →+1 links in Step 1), exact Laurent gauge equivariance Q(z)dﬁne
0
(z) = dcoarse
0
(z),
exact continuum intertwining (0/1 residual; composite ∥Q(2)
OS(0)Q(1)
OS(0)∥2
F = 182/9), and exact
4 × 4 Hadamard coset orthogonality.
Second, we prove algebraically that for every diagonal
anisotropic stiffness K = diag(κw) and every αgf > 0 away from the complex codimension-1
locus ∑3
a=0 ∆−1
a
= 0, the 48 × 48 Balaban Schur complement is invertible, equals the closed-
form 12 × 12 Woodbury operator identically across C4, is strictly independent of αgf, and satis-
fies H2(z)d(2)
0 (z) = 0. Third, we prove via exact orthogonal-complement projection that optical-
mode elimination recovers exact continuum Maxwell speed-of-light invariance cE = cB = 1 for all
(κt, κs) ∈(0, ∞)2. All 24 table rows across eight rational (κt, κs) pairs are certified via standalone
zero-float Q/Rump interval arithmetic (αgf = 1/2, Step-2 argument z2 = zprobe/2, achieving Schur–
Woodbury agreement ≤3.70 × 10−15, αgf-independence ≤1.01 × 10−26, |cE −1| ≤2.30 × 10−9,
|cB −1| ≤2.05 × 10−9, and UV coercivity floors up to 0.31020 at zt and 0.26561 at zs), backed by
4/4 tests and five zero-axiom Lean 4.36.0 theorems.
1. Introduction
In Balaban’s multiscale renormalization-group (RG) framework for four-dimensional lattice gauge
theory [1, 2, 3], each coarsening step averages fine link fields onto a coarser sublattice via a gauge-
equivariant blocking kernel Q coupled to a Gaussian penalty 1
2⟨B −QA, K(B −QA)⟩. The four-
dimensional D4 root lattice offers exceptional rotational isotropy (W(F4) symmetry of order 1152,
24 nearest neighbors, 32 elementary triangles per site) together with a natural self-similar two-step
coarsening D4 →2D∗
4 →2D4 of scale factor b =
√
2 per step (b2 = 2 after two steps, so 2D4 is an
exact 2× rescaling of D4) [4].
However, constructing a D4 blocking kernel that simultaneously satisfies (i) strict lattice
Osterwalder–Schrader reflection positivity (OS-RP) [5] across the canonical site hyperplane
Π0 := {x0 = 0}, (ii) exact Laurent gauge equivariance and continuum intertwining, (iii) strong
Date: December 4, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-6MV7WB72BQ88N8AJ v1  [Mathematical Physics]  5 Dec 2026


2
LLUIS ERIKSSON
UV coercivity on complexified momentum strips, and (iv) unbiased continuum Maxwell dispersion
(cE = cB = 1) reveals a sharp structural subtlety. The maximally symmetric kernel Qsym averages
all 6 minimal 2-step paths for each coarse link, including off-plane paths (m0 = ±1) on spatial
coarse links (w0 = 0) lying inside Π0. Because a single spatial coarse link’s path-union support then
hits both x0 = +1 and x0 = −1, the quadratic penalty 1
2κs(Bw −(QsymA)w)2 introduces direct
cross-terms coupling fine links in x0 > 0 to fine links in x0 < 0 with negative sign −κsL+Θ(L+),
obstructing OS-RP.
Restricting spatial coarse links (w0 = 0) to equatorial paths (m0 = 0) eliminates all Π0-straddling
spatial paths while breaking 4D hyperoctahedral symmetry between spatial (w0 = 0) and temporal
(w0̸ = 0) coarse links. This naturally invites a two-parameter anisotropic blocking stiffness K =
diag(κw) assigning stiffness κs > 0 to spatial coarse links and κt > 0 to temporal coarse links—
raising two mathematical questions:
(1) Does splitting the blocking stiffness into (κt, κs) with κt̸ = κs preserve exact Schur–
Woodbury equivalence, exact UV gauge-fixing independence, and exact complexified gauge
invariance?
(2) Does strong blocking anisotropy (e.g., κs/κt = 4 or κt/κs = 4) distort the renormalized
continuum speed of light (cE/cB̸ = 1), or can κs be tuned freely to maximize complex-strip
UV coercivity without biasing the infrared Maxwell action?
In this paper we answer both questions in the aﬀirmative through three self-contained theorems
(Theorems 2.2, 3.1, and 4.1), accompanied by 24 rigorously certified table rows across Tables 1–3
using zero-float rational arithmetic and Rump’s preconditioned Neumann-series interval verifica-
tion [6] in mpmath.iv.
Remark 1.1 (Epistemic Scope). All results in this paper concern exact algebraic identities and
outward-rounded finite-dimensional complex-strip operator bounds for the free (Gaussian/Abelian)
two-step Balaban RG map R(2)
OS(κt, κs) on the D4 →2D∗
4 →2D4 hierarchy at fixed unit fine
spacing a = 1. In particular, we establish exact OS-RP of the quadratic blocking kernel, exact
Schur–Woodbury equivalence (away from the explicit complex locus ∑3
a=0 ∆−1
a
= 0), exact optical-
eliminated continuum Maxwell invariance cE = cB = 1, and certified complex-strip UV coercivity
at three representative momentum probes; we make no claims concerning non-Abelian large-field
stability, full-Brillouin-zone infima, or the continuum Yang–Mills mass gap.
2. Lattice Hierarchy, QOS Geometry, and Exact OS-RP Dichotomy
Let D4 := {x ∈Z4 : x0 + x1 + x2 + x3 ≡0 (mod 2)} denote the four-dimensional checkerboard
root lattice, with 24 minimal root vectors ΦD4 = {±ei ± ej : 0 ≤i < j ≤3} of squared norm
∥r∥2 = 2. We fix the 12 lexicographically positive representatives Φ+
D4 = (r1, . . . , r12) (first nonzero
entry positive). Define the orthogonal-dilation matrix
M :=




1
1
0
0
1
−1
0
0
0
0
1
1
0
0
1
−1



,
M T M = 2I4,
det M = 4.
(1)
Then 2D∗
4 := M(D4) is the intermediate sublattice of index [D4 : 2D∗
4] = 4, whose 24 minimal
vectors of squared norm 4 are Φ2D∗
4 = {±2eµ : 0 ≤µ ≤3} ∪{(±1, ±1, ±1, ±1)} (with 12 positive
representatives Φ+
2D∗
4), and 2D4 = M(2D∗
4) is the coarse sublattice of index [2D∗
4 : 2D4] = 4
(total index 16) with 12 positive minimal vectors Φ+
2D4 = {2r : r ∈Φ+
D4} of squared norm 8. We fix
explicit real-space coset representatives c(s)
b
and reciprocal-lattice coset shifts g(s)
a
(a, b ∈{0, 1, 2, 3})


STRICTLY OS-RP ANISOTROPIC D4 BLOCKING KERNEL QOS(κt, κs)
3
for Step 1 (D4/2D∗
4) and Step 2 (2D∗
4/2D4):
c(1) =
{
(0, 0, 0, 0), (1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1)
}
,
g(1) = π
2
{
(0, 0, 0, 0), (2, 2, 0, 0), (2, 0, 2, 0), (2, 0, 0, 2)
}
,
c(2) =
{
(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 1, 1), (−1, 1, 1, 1)
}
,
g(2) = π
2
{
(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 1, 1), (−1, 1, 1, 1)
}
.
(2)
For any directed edge (x, x + v) with v ∈Φ (either ΦD4 or Φ2D∗
4), define its canonical link
encoding canon(x, v) := (x, ℓ, +1) if v = rℓ∈Φ+ and (x+v, ℓ, −1) if −v = rℓ∈Φ+, so the oriented
field variable is A(x,x+v) = σAℓ(b) where (b, ℓ, σ) = canon(x, v).
On D4, the 192 ordered root
pairs (ra, rb) with ra · rb = −1 generate 192/6 = 32 translation-inequivalent unoriented elementary
triangles T = (v0, v1, v2) per site (fixing one representative (0, ra, ra + rb) per translation class).
With boundary links (bj, ℓj, sj) := canon(vj−1, vj −vj−1) (j = 1, 2, 3, v3 := v0), the bare Abelian
Wilson action is S0(A) := 1
4
∑
x∈D4
∑32
T=1 |(dT A)(x)|2, whose Fourier-space 1 × 12 triangle curl
row dT (z), 12 × 12 Hessian H0(z), and discrete exterior derivative d0(z) ∈C12×1 at complexified
momentum z ∈C4 are
dT (z)ℓ:=
3
∑
j=1
δℓj,ℓsjeiz·bj,
H0(z) := 1
2
32
∑
T=1
dT (z)∗dT (z),
d0(z)ℓ:= eiz·rℓ−1,
(3)
where for complex z, A(z)∗denotes the analytic continuation A(−z)T (coinciding with the Her-
mitian adjoint for z ∈R4). Every elementary triangle contains 3 links, and every positive link
participates in 8 triangles (contributing 8 × 1
2 = 4 on the diagonal); every pair of distinct positive
roots with rℓ· rℓ′ = ±1 co-occurs in exactly 2 triangles per site, each contributing −1
2(rℓ· rℓ′), so at
z = 0 the 12× 12 real symmetric matrix H0(0) has entries H0(0)ℓ,ℓ= 4, H0(0)ℓ,ℓ′ = −(rℓ· rℓ′) = ∓1
whenever rℓ· rℓ′ = ±1, and 0 whenever rℓ· rℓ′ = 0.
Lemma 2.1 (Bare D4 Optical Sector). At z = 0, the bare D4 Hessian H0(0) has trace Tr H0(0) =
48, nullspace of dimension 4 spanned by the continuum constant-field vectors v(ε)ℓ:= ε·rℓ(ε ∈R4),
and an 8-fold degenerate massive optical eigenvalue λopt = 6.
Proof. Because H0(0)ℓ,ℓ= 4, we have Tr H0(0) = 12 × 4 = 48. For any triangle (r1, r2, r3) with
r1 + r2 + r3 = 0, the signed incidence sum on v(ε) vanishes identically: ε · (r1 + r2 + r3) = 0, so
H0(0)v(ε) = 0 for all ε ∈R4. Moreover, r1, . . . , r12 form a tight frame in R4 with ∑12
ℓ=1 rℓrT
ℓ= 6I4,
so the Gram matrix Gℓ,ℓ′ := rℓ· rℓ′ satisfies G2 = 6G and has eigenvalues 6 (multiplicity 4)
and 0 (multiplicity 8). By the off-diagonal formula H0(0)ℓ,ℓ′ = −(rℓ· rℓ′) (ℓ̸ = ℓ′) and diagonal
6 −∥rℓ∥2 = 4, we have H0(0) = 6I12 −G identically. Since spec(G) = {6(4), 0(8)}, we conclude
spec(H0(0)) = {0(4), 6(8)}.
□
We now define the two-step blocking kernels Q(1) : D4 →2D∗
4 and Q(2) : 2D∗
4 →2D4. For any
coarse link vector w ∈Φ+
coarse in Step s ∈{1, 2}, a minimal 2-step path (0, m, w) consists of two
fine steps m ∈Φﬁne and w −m ∈Φﬁne. In both steps, every coarse link w admits exactly 6 minimal
2-step paths:
• Isotropic kernel Qsym: averages all 6 minimal 2-step paths with weight 1/6 for every
coarse link (12 × 6 = 72 paths in Step 1 and 72 in Step 2).
• OS-RP kernel QOS: for every temporal coarse link (w0̸ = 0), averages all 6 minimal 2-step
paths with weight 1/6; for every spatial coarse link (w0 = 0), restricts exclusively to the
equatorial minimal 2-step paths satisfying m0 = 0 with uniform weight 1/|Peq(w)|.
Specifically, for a spatial coarse link w (w0 = 0): in Step 1 (w ∈{2e1, 2e2, 2e3}, 3 spatial links),
the 6 midpoints m = ej ± ek (k̸ = j) comprise 4 equatorial midpoints (k ∈{1, 2, 3} \ {j}, m0 = 0)


4
LLUIS ERIKSSON
and 2 off-plane midpoints (k = 0, m0 = ±1), so Q(1)
OS retains 3 × 4 = 12 spatial paths (weight 1/4)
and 9 × 6 = 54 temporal paths (weight 1/6). In Step 2 (w = 2r with r0 = 0, 6 spatial links),
the 6 midpoints in Φ2D∗
4 comprise 2 equatorial midpoints (m0 = 0, of type ±2ek) and 4 off-plane
midpoints (m0 = ±1, of type (±1, ±1, ±1, ±1)), so Q(2)
OS retains 6 × 2 = 12 spatial paths (weight
1/2) and 6 × 6 = 36 temporal paths (weight 1/6).
In Fourier space, using the canonical link encoding E(w, m) := {canon(0, m), canon(m, w−m)}—
which automatically assigns the tail-shifted phase −eiz·(v−rℓ) whenever a step traverses a negatively
oriented link −rℓ(rℓ∈Φ+
ﬁne)—the 12 × 12 Laurent blocking matrix Q(s)(z) is defined explicitly by
Q(s)(z)w,ℓ:=
1
|P(w)|
∑
(0,m,w)∈P(w)
∑
(b,ℓ′,σ)∈E(w,m)
δℓ′,ℓσ eiz·b.
(4)
Theorem 2.2 (Exact OS-RP Dichotomy, Laurent Gauge Equivariance, and Intertwining). Let
Π0 := {x ∈Z4 : x0 = 0} be the canonical site reflection hyperplane with reflection θ(x0, x) =
(−x0, x) and induced link-field reflection (ΘA)(x,y) := A(θx,θy).
(1) Exact OS-RP Straddling Obstruction vs. Preservation: Define the path-union sup-
port of a coarse link w anchored at 0 ∈Π0 as S(w) := ∪
(0,m,w)∈P(w){0, m, w}. Under Qsym,
every spatial coarse link at x0 = 0 has S(w) containing both m0 = +1 and m0 = −1 (3 strad-
dling links/site in Step 1; 6 in Step 2), introducing negative-type cross-couplings between
x0 > 0 and x0 < 0. Under QOS, every spatial coarse link has S(w) ⊂Π0 (m0 = 0) and every
temporal coarse link with w0 > 0 anchored at 0 ∈Π0 has 0 ≤m0 ≤w0 (S(w) ⊂{x0 ≥0}),
yielding 0 Π0-straddling spatial links in both steps. Consequently, for all (κt, κs) ∈(0, ∞)2:
• in Step 2 (2D∗
4 →2D4) and the composite map (D4 →2D4), every coarse site has
even x0 ∈2Z so no coarse link crosses Π0, and the quadratic blocking weight obeys
strict half-space factorization F+(A+, B+) F0(A0, B0) Θ(F+) with F0 ≥0;
• in Step 1 (D4 →2D∗
4), the only coarse links crossing Π0 are pure-temporal links
w = 2e0 anchored at odd sites x = (−1, x) ∈2D∗
4, whose 6-path average is
reflection-antisymmetric ((Q(1)
OSA)w = L+ −ΘL+); in Osterwalder–Seiler temporal
gauge (Bw = 0 on Π0-crossing links) their weight expands as e−κt
2 (L+−ΘL+)2 =
e−κt
2 L2
+e−κt
2 (ΘL+)2e+κtL+ΘL+ with strictly positive cross-coupling +κt > 0, preserving
strict OS reflection positivity on gauge-invariant observables in {x0 ≥0}.
(2) Exact
Laurent
Gauge
Equivariance:
For both QOS and Qsym in both steps,
Q(s)(z) dﬁne
0
(z) = dcoarse
0
(z) holds identically over Q[e±iz0, . . . , e±iz3] (0/1 residual).
(3) Exact Continuum Intertwining, Frobenius Norms, and Coset Unitarity:
At
z = 0, ∑12
ℓ=1 Q(s)
w,ℓ(0) rµ
ℓ= wµ holds identically over Q (0/1 residual), with exact Frobenius
norms ∥Q(1),sp
OS
(0)∥2
F = 3, ∥Q(1),tm
OS
(0)∥2
F = 6, ∥Q(2),sp
OS
(0)∥2
F = 12, ∥Q(2),tm
OS
(0)∥2
F = 4, and
composite ∥Q(2)
OS(0)Q(1)
OS(0)∥2
F = 182/9. Moreover, with c(s)
b
and g(s)
a
from (2), the 4 × 4
coset-shift matrices U (s)
ab := eig(s)
a ·c(s)
b
∈{±1} satisfy U (s)T U (s) = 4I4 identically.
Proof. (1) For any 2-step path (0, m, w) with w0 > 0: in Step 1, w ∈{2e0} ∪{(1, ±1, ±1, ±1)}
and m, w −m ∈ΦD4 have 0-components in {−1, 0, 1}, forcing m0 = 1 ∈[0, 2] when w0 = 2 and
{m0, (w −m)0} = {0, 1} ⊂[0, 1] when w0 = 1. In Step 2, w = 2r with w0 = 2 and m, w −m ∈Φ2D∗
4
have 0-components in {−2, −1, 0, 1, 2}; m0 < 0 would force (w−m)0 ≥3, impossible, so 0 ≤m0 ≤2.
For spatial links (w0 = 0) at x0 = 0, equatorial confinement m0 = 0 keeps every vertex inside Π0,
whereas Qsym includes both (0, m, w) and (0, θ(m), w) with m0 = ±1 (3 in Step 1, 6 in Step 2).
In Step 2 and the composite map, every coarse site x ∈2D4 satisfies x0 ∈2Z and every coarse
temporal link has |w0| = 2, so no link connects x0 < 0 to x0 > 0 and the Boltzmann weight
factorizes directly as F+F0Θ(F+) with F0 ≥0. In Step 1, every coarse link anchored at x0 ∈2Z
lies in {x0 ≥0}, {x0 ≤0}, or Π0, while the only coarse links crossing Π0 are w = 2e0 anchored


STRICTLY OS-RP ANISOTROPIC D4 BLOCKING KERNEL QOS(κt, κs)
5
Table 1. Exact rational (Q) geometry, Π0-straddling spatial link count, Laurent
gauge equivariance, and continuum intertwining audit for QOS vs. Qsym across D4 →
2D∗
4 →2D4 (all residuals exact 0/1; Row 7 reports total elementary 2-step paths
66 + 48 = 114 across both steps).
Row
Kernel / Sector
Links
Paths
x0-Str.
Gauge
Intertw.
∥Q(0)∥2
F / Spectrum
1
Step 1 QOS spatial (w0 = 0)
3
12
0
0
0
3
2
Step 1 QOS temporal (w0̸ = 0)
9
54
0
0
0
6
3
Step 1 Qsym isotropic (all 12)
12
72
3
0
0
8
4
Step 2 QOS spatial (w0 = 0)
6
12
0
0
0
12
5
Step 2 QOS temporal (w0̸ = 0)
6
36
0
0
0
4
6
Step 2 Qsym isotropic (all 12)
12
72
6
0
0
8
7
Composite Q(2)
OS(0)Q(1)
OS(0)
12
66+48
0
0
0
182/9 (Had=0)
8
Bare D4 H0(0) optical sector
12
32
0
0
0
Tr =48, λ=6, rk=8
at odd sites (−1, x) ∈2D∗
4. Their 6 minimal paths run (−1, x) →(0, x + u) →(+1, x) for u ∈
{±e1, ±e2, ±e3}. Writing e+(u) := ((0, x+u), (+1, x)) ⊂{x0 ≥0}, the first step is the orientation-
reversed reflection −θ(e+(u)), so A((−1,x),(0,x+u)) + Ae+(u) = Ae+(u) −(ΘA)e+(u). Averaging over
the 6 directions gives (Q(1)
OSA)w = L+ −ΘL+ with L+ := 1
6
∑
u Ae+(u) supported in {x0 ≥0}.
Setting Bw = 0 on these crossing links (Osterwalder–Seiler temporal gauge [5]), the exponent
−κt
2 (L+ −ΘL+)2 = −κt
2 L2
+ −κt
2 (ΘL+)2 + κtL+ΘL+ expands via eκtL+ΘL+ = ∑∞
n=0
κn
t
n! Ln
+(ΘL+)n
into a convergent sum of positive-type terms, proving strict OS-RP for all κt, κs > 0.
(2) By (4), for any directed step (v, v+u) encoded as (b, ℓ, σ) = canon(v, u), we have σeiz·b(eiz·rℓ−
1) = eiz·(v+u)−eiz·v for both forward (u = rℓ, b = v, σ = +1) and backward (u = −rℓ, b = v−rℓ, σ =
−1) steps. Summing over (0, m) and (m, w−m) telescopes identically to (eiz·m−1)+(eiz·w−eiz·m) =
eiz·w −1 = (dcoarse
0
(z))w; averaging with weights summing to 1 yields Q(s)(z)dﬁne
0
(z) = dcoarse
0
(z).
(3) On any linear function Aℓ= ε · rℓ, each 2-step path sums to ε · m + ε · (w −m) = ε · w,
proving ∑
ℓQ(s)
w,ℓ(0)rµ
ℓ= wµ. For the Frobenius norms at z = 0, every path set P(w) of size p
pairs each midpoint m with its complementary midpoint w −m, so each of the p participating
fine links appears twice with the same sign, giving entry magnitude 2/p and squared row norm
p(2/p)2 = 4/p: hence Step 1 spatial (3 rows, p = 4) sums to 3 · 1 = 3; Step 1 temporal (9 rows,
p = 6) sums to 9 · 2
3 = 6; Step 2 spatial (6 rows, p = 2) sums to 6 · 2 = 12; Step 2 temporal (6
rows, p = 6) sums to 6 · 2
3 = 4; and multiplying Q(2)
OS(0)Q(1)
OS(0) yields 6 spatial rows of squared
norm 2 plus 6 temporal rows of squared norm 37/27, summing to 12+ 74
9 = 182
9 . Finally, evaluating
eig(s)
a ·c(s)
b
directly from (2) gives the symmetric Walsh–Hadamard matrix
U (1) = U (2) =




1
1
1
1
1
1
−1
−1
1
−1
1
−1
1
−1
−1
1



,
(U (s))T U (s) = 4I4.
□
3. Exact 48 × 48 Schur–Woodbury Equivalence and Rump Verification
In a single coarsening step of index 4 (either D4 →2D∗
4 or 2D∗
4 →2D4), a coarse momentum
zout ∈C4 unfolds into 4 fine coset momenta za := zout + g(s)
a
(a ∈{0, 1, 2, 3}) from (2), acting on
z2 := 1
2zc for coarse momentum zc in the 2D4 Brillouin zone (since Φ+
2D4 = 2Φ+
D4, z2 · (2r) = zc · r).
Assemble the 48×48 block-diagonal fine Hessian H := diag3
a=0 H(za), the 12×48 blocking operator
Q4 := 1
2[ Q(z0) Q(z1) Q(z2) Q(z3) ] (and Q∗
4 := 1
2[ Q(z0)∗· · · Q(z3)∗]T ), the 48 × 4 fine gauge-
mode matrix D0 := diag3
a=0 d0(za), the 4 × 4 internal UV gauge-fixing projector Pint := I4 −1
411T ,


6
LLUIS ERIKSSON
and the diagonal anisotropic stiffness matrix K := diag(κ1, . . . , κ12) with κw = κs if w0 = 0 and
κw = κt if w0̸ = 0.
The Balaban UV-gauge-fixed 48 × 48 fluctuation matrix and its 12 × 12 Schur-complement RG
map are
HUV(zout; αgf) := H + Q∗
4KQ4 + αgf D0PintD∗
0,
RSchur(H) := K −KQ4 H−1
UV Q∗
4K.
(5)
Theorem 3.1 (Exact Anisotropic Schur–Woodbury Identity and αgf-Independence). Suppose
Q(za)d0(za) = dc
0(zout), d0(za)∗Q(za)∗= (dc
0(zout))∗, H(za)d0(za) = 0, d0(za)∗H(za) = 0, and
∆a := d0(za)∗d0(za)̸ = 0 for all a ∈{0, 1, 2, 3}; suppose further that the complex nondegeneracy
condition
σ :=
3
∑
a=0
∆−1
a̸
= 0
(6)
holds, dc
0(zout)̸ = 0, the 12 × 12 matrices Ka := H(za) + d0(za)d0(za)∗and
M(zout) := K−1 + 1
4
3
∑
a=0
Q(za) K−1
a
Q(za)∗
(7)
are invertible, and (dc
0)∗M−1dc
0̸ = 0. Then for every diagonal positive stiffness K = diag(κw) and
every nonzero αgf ∈C \ {0} (in particular every αgf > 0):
(1) HUV(zout; αgf) is invertible and RSchur(H) is identically independent of αgf;
(2) RSchur(H) equals the closed-form 12 × 12 Woodbury operator identically:
RSchur(H) = RWood(H) := M−1 −M−1dc
0 (dc
0)∗M−1
(dc
0)∗M−1dc
0
;
(8)
(3) RSchur(H) dc
0(zout) = 0 and (dc
0(zout))∗RSchur(H) = 0 identically.
Remark 3.2 (Sharpness of σ̸ = 0). Condition (6) is automatically satisfied for real momenta
(where ∆a = ∥d0(za)∥2 > 0), but is sharp on C4: whenever ∑3
a=0 ∆−1
a
= 0, the nonzero vec-
tor v := D0(∆−1
0 , . . . , ∆−1
3 )T satisfies Hv = 0, Q4v =
σ
2 dc
0 = 0, and PintD∗
0v = Pint1 = 0, so
v ∈ker HUV(zout; αgf) for every αgf.
Proof. By the equivariance hypotheses, Q4D0 = 1
2dc
01T and D∗
0Q∗
4 = 1
21(dc
0)∗. Introduce K :=
H + D0D∗
0 = diag3
a=0 Ka (invertible by hypothesis) and u :=
1
2D01, so that HUV(1) = K +
Q∗
4KQ4 −uu∗. Since K, K, and M = K−1 + Q4K−1Q∗
4 are all invertible, the Woodbury matrix
G := (K + Q∗
4KQ4)−1 = K−1 −K−1Q∗
4M−1Q4K−1 exists and satisfies
K −KQ4GQ∗
4K = M−1,
KQ4G = M−1Q4K−1,
GQ∗
4K = K−1Q∗
4M−1.
(9)
From Kad0(za) = ∆ad0(za) we obtain K−1
a d0(za) = ∆−1
a d0(za) and symmetrically d0(za)∗K−1
a
=
∆−1
a d0(za)∗. Therefore
u∗K−1u = 1
4
3
∑
a=0
d0(za)∗∆−1
a d0(za) = 1,
Q4K−1u = σ
4 dc
0,
u∗K−1Q∗
4 = σ
4 (dc
0)∗.
Substituting G = K−1 −K−1Q∗
4M−1Q4K−1 yields the exact Sherman–Morrison scalar
1 −u∗Gu = (1 −u∗K−1u) + (u∗K−1Q∗
4)M−1(Q4K−1u) =
(σ
4
)2
(dc
0)∗M−1dc
0̸ = 0,
using (6) and (dc
0)∗M−1dc
0̸ = 0.
By the Sherman–Morrison formula, HUV(1) = G−1 −uu∗is
invertible with HUV(1)−1 = G+ Guu∗G
1−u∗Gu. Substituting into RSchur(H; 1) = K −KQ4HUV(1)−1Q∗
4K
and using (9) gives
RSchur(H; 1) = M−1 −(KQ4Gu)(u∗GQ∗
4K)
1 −u∗Gu
= M−1 −( σ
4 )2M−1dc
0(dc
0)∗M−1
( σ
4 )2(dc
0)∗M−1dc
0
= RWood(H),


STRICTLY OS-RP ANISOTROPIC D4 BLOCKING KERNEL QOS(κt, κs)
7
proving (2) at αgf = 1.
Next, let W ∈R4×3 have orthonormal columns spanning 1⊥(so W T W = I3, W T 1 = 0, Pint =
WW T ), and set ∆:= diag(∆0, . . . , ∆3) and A := W T ∆W ∈C3×3. We claim A is invertible: if
Aξ = 0 then c := Wξ ∈1⊥satisfies Pint∆c = 0, so ∆c = λ1 for some λ ∈C, whence ca = λ∆−1
a
and 0 = 1T c = λσ; by (6), λ = 0, so c = 0 and ξ = 0.
Because HD0 = 0 and Q4D0W =
1
2dc
0(1T W) = 0, we have HUV(1)(D0W) = D0W(W T D∗
0D0W) = (D0W)A, and symmetrically
(W T D∗
0)HUV(1) = A(W T D∗
0). Since HUV(1) and A are invertible, HUV(1)−1(D0W) = (D0W)A−1
and (W T D∗
0)HUV(1)−1 = A−1(W T D∗
0). Writing HUV(αgf) = HUV(1) + (αgf −1)(D0W)(W T D∗
0),
its 3 × 3 Woodbury capacitance matrix is
I3 + (αgf −1)(W T D∗
0)HUV(1)−1(D0W) = I3 + (αgf −1)A−1(W T ∆W) = αgfI3,
which is invertible for every αgf̸ = 0, proving that HUV(αgf) is invertible with
HUV(αgf)−1 = HUV(1)−1 +
( 1
αgf
−1
)
(D0W)A−2(W T D∗
0).
Because Q4(D0W) = 0 and (W T D∗
0)Q∗
4 = 0, left- and right-multiplying by Q4 and Q∗
4 annihi-
lates the second term identically, proving RSchur(H; αgf) = RSchur(H; 1) = RWood(H) and estab-
lishing (1)–(2).
Finally, direct substitution into (8) immediately yields RWood(H) dc
0 = 0 and
(dc
0)∗RWood(H) = 0, proving (3).
□
To verify Theorem 3.1 and certify complex-strip UV coercivity without interval wrapping across
two 48 × 48 RG steps, we employ Rump’s preconditioned Neumann-series verification [6]: given
an interval matrix A ∈ICn×n and a high-precision midpoint approximate inverse R ∈Cn×n, we
compute E := In −RA in outward-rounded mpmath.iv arithmetic and verify q := ∥E∥∞→∞< 1/2.
By the Neumann series (I −E)−1 = ∑∞
m=0 Em, every matrix in A is provably nonsingular with
∥A−1∥∞→∞≤∥R∥∞→∞
1 −q
,
(A−1B)i,j ∈
(
X0 + R(B −AX0)
)
i,j +
(
[−δj, δj] + i[−δj, δj]
)
,
δj :=
q
1 −q∥R∥∞∥(B −AX0)·,j∥∞.
(10)
In Tables 2 and 3, all coarse 2D4 momentum probes zc ∈{zt, zreal, zs} are passed to Step 2 via
the fine-lattice argument z2 := 1
2zc (so | Im zc| = 1/2 corresponds to Step-2 fine-lattice imaginary
strip width | Im z2| = 1/4); all reported UV inverse norms and coercivity floors are certified at
UV gauge-fixing parameter αgf = 1/2 (with ∥H−1
UV,1∥∞in Table 2 denoting the b = 0 Step-2
coset zout = zt/2, and αgf-independence comparing αgf = 1/2 against αgf = 2). Table 2 reports
the complete certified audit at the coarse temporal-strip probe zt = ( 1
5 + i
2, 3
10, 2
5, 1
10) across eight
anisotropic rational (κt, κs) pairs (mp.dps=38, iv.dps=30).
4. Exact Optical-Eliminated Continuum Maxwell Invariance (cE = cB = 1)
Because D4 has 12 links per site (4 continuum gauge polarizations and 8 massive optical modes of
eigenvalue λopt = 6, Lemma 2.1), directly evaluating v(ε)T H2(τˆk)v(ε) mixes the O(τ 2) continuum
branch with O(τ 2) optical backreaction. The clean, gauge-invariant observable that isolates the
true infrared Maxwell dispersion is the inverse-propagator projection orthogonal to d0(z):
pphys(H; z, ε) :=
∥v⊥(z, ε)∥4
v⊥(z, ε)†(
H(z) + d0(z)d0(z)†)−1v⊥(z, ε)
,
v⊥(z, ε) := v(ε) −d0(z)†v(ε)
d0(z)†d0(z) d0(z),
(11)
for real momentum z = τˆk and transverse polarization ˆk · ε = 0.


8
LLUIS ERIKSSON
Table 2. Outward-rounded Rump Neumann-series certification of the two-step
48 × 48 Schur vs. 12 × 12 Woodbury identity, αgf ∈{1/2, 2} independence, ex-
act complexified gauge invariance ∥H2(z2)d(2)
0 (z2)∥∞, and Step-1 (b = 0 coset) /
Step-2 UV inverse norms and coercivity floor ∥(H(2)
UV)−1∥−1
∞at αgf = 1/2 for coarse
probe zt = ( 1
5 + i
2, 3
10, 2
5, 1
10) (z2 = zt/2, | Im z2| = 1/4).
Row
(κt, κs)
∥H2,S−H2,W∥max
αgf-indep.
∥H2d(2)
0 ∥∞
∥H−1
UV,1∥∞≤∥H−1
UV,2∥∞≤coerc(t)
2
≥
1
(3/2, 1)
≤7.45×10−17
≤2.46×10−27
≤3.16×10−27
4.1201
10.0991
0.09901
2
(3/2, 4)
≤1.80×10−16
≤3.48×10−27
≤6.20×10−27
3.3554
6.0107
0.16637
3
(3/2, 6)
≤3.08×10−16
≤4.70×10−27
≤9.04×10−27
3.2398
5.9629
0.16770
4
(5/2, 1)
≤3.67×10−16
≤4.67×10−27
≤5.80×10−27
2.9872
7.2679
0.13759
5
(5/2, 5/2)
≤5.28×10−16
≤4.07×10−27
≤5.94×10−27
2.5484
5.3695
0.18623
6
(5/2, 4)
≤7.08×10−16
≤5.05×10−27
≤8.09×10−27
2.4533
4.6030
0.21725
7
(4, 1)
≤1.77×10−15
≤9.11×10−27
≤1.18×10−26
2.2413
5.3752
0.18604
8
(4, 6)
≤3.70×10−15
≤1.01×10−26
≤1.68×10−26
1.8625
3.2238
0.31020
Theorem 4.1 (Exact Anisotropic Continuum Maxwell Invariance). For every (κt, κs) ∈(0, ∞)2, let
H2(z) = R(2)
OS(κt, κs)(H0)(z) denote the two-step renormalized QOS Hessian on 2D4. Let cE(κt, κs)
and cB(κt, κs) be the electric (ˆk = e0, ε = e1) and magnetic (ˆk = e1, ε = e2) continuum Maxwell
renormalization ratios
cE(κt, κs) := lim
τ→0
pphys(H2; τ
2e0, e1)
4 pphys(H0; τe0, e1),
cB(κt, κs) := lim
τ→0
pphys(H2; τ
2e1, e2)
4 pphys(H0; τe1, e2).
(12)
Then cE(κt, κs) = cB(κt, κs) = 1 identically for all (κt, κs) ∈(0, ∞)2. In particular, the infrared
speed of light cE/cB = 1 is strictly invariant under arbitrary (κt, κs) blocking anisotropy.
Proof. Let z = τˆk with ∥ˆk∥= 1, ˆk · ε = 0, ∥ε∥= 1, and τ > 0 small. First, on any single RG step
j ∈{1, 2} at real momentum z, we prove the exact finite-τ identity
v†(
Hj(z) + d(j)
0 (z)d(j)
0 (z)†)−1v = v†Mj(z) v
∀v ⊥d(j)
0 (z).
(13)
Indeed, let Pj := I12 −d(j)
0 d(j)†
0
∥d(j)
0 ∥2 be the orthogonal projector onto d(j)⊥
0
. Because Hjd(j)
0
= 0 and Hj
is given by (8), for any v ⊥d(j)
0
we have
(
Hj + d(j)
0 d(j)†
0
)
(PjMjv) = Hj(Mjv) =
(
M−1
j
−
M−1
j
d(j)
0 d(j)†
0
M−1
j
d(j)†
0
M−1
j
d(j)
0
)
Mjv
= v −
d(j)†
0
v
d(j)†
0
M−1
j
d(j)
0
M−1
j
d(j)
0
= v.
Thus (Hj+d(j)
0 d(j)†
0
)−1v = PjMjv, and taking the inner product with v = Pjv proves (13) identically
(eliminating any matrix inversion of Mj or longitudinal mode mixing).
Next, denote vs(ε)ℓ:= ε·w(s)
ℓ
for s ∈{0, 1, 2} (D4, 2D∗
4, 2D4), with tight-frame norms ∥v0(ε)∥2 =
6, ∥v1(ε)∥2 = 12, ∥v2(ε)∥2 = 24 (so ∥vs+1∥2/∥vs∥2 = 2 and v2(ε) = 2v0(ε)). For z2 := τ
2 ˆk, apply (13)
at j = 2 to v2,⊥:= v(2)
⊥(z2, ε) ⊥d(2)
0 (z2):
v†
2,⊥
(
H2(z2) + d(2)
0 d(2)†
0
)−1v2,⊥= v†
2,⊥M2(z2) v2,⊥
= 1
4
(
Q(2)(z2)†v2,⊥
)†(
H1(z2) + d(1)
0 d(1)†
0
)−1(
Q(2)(z2)†v2,⊥
)
+ O(1),


STRICTLY OS-RP ANISOTROPIC D4 BLOCKING KERNEL QOS(κt, κs)
9
where K−1 = diag(κ−1
w ) = O(1) and the three nonzero cosets b ∈{1, 2, 3} (evaluated at UV mo-
menta g(2)
b̸
= 0, where H1 + d(1)
0 d(1)†
0
is strictly positive definite of order O(1)) contribute strictly
O(1). Moreover, by exact Laurent gauge equivariance (Theorem 2.2(2)), d(1)
0 (z2)†(Q(2)(z2)†v2,⊥) =
(Q(2)(z2)d(1)
0 (z2))†v2,⊥= d(2)
0 (z2)†v2,⊥= 0, so Q(2)(z2)†v2,⊥⊥d(1)
0 (z2) holds identically. Apply-
ing (13) a second time at j = 1 (again isolating the IR coset a = 0 from K−1 and UV cosets
a ∈{1, 2, 3}) gives
v†
2,⊥
(
H2(z2) + d(2)
0 d(2)†
0
)−1v2,⊥= 1
16 w(τ)†(
H0(z2) + d(0)
0 d(0)†
0
)−1w(τ) + O(1),
(14)
where w(τ) := Q(1)(z2)†Q(2)(z2)†v2,⊥⊥d(0)
0 (z2).
By continuum intertwining (Theorem 2.2(3)), for every η ∈R4,
⟨vs(η), Q(s+1)(0)T vs+1(ε)⟩= ⟨Q(s+1)(0)vs(η), vs+1(ε)⟩= ⟨vs+1(η), vs+1(ε)⟩= 2 ⟨vs(η), vs(ε)⟩,
so Q(s+1)(0)T vs+1(ε) = 2vs(ε) + u(s)
opt with u(s)
opt orthogonal to the entire 4-dimensional continuum
subspace span{vs(η)}. Because Q(1)(0)T maps optical modes orthogonal to im(v1) to vectors or-
thogonal to im(v0) (since ⟨v0(η), Q(1)(0)T u(1)
opt⟩= ⟨v1(η), u(1)
opt⟩= 0), iterating twice yields
w(0) = Q(1)(0)T Q(2)(0)T v2(ε) = 4 v0(ε) + wopt,
wopt ⊥span{v0(η) : η ∈R4}.
On the fine lattice, the W(F4)-invariant bare action S0(A) is strictly positive on every nonzero
continuum field strength Fµν = ˆkµεν −ˆkνεµ, and W(F4) admits a unique invariant quadratic
gauge-invariant form F 2
µν, so the acoustic Schur complement of H0(τˆk) equals c0τ 2P⊥+O(τ 4) with
a direction-independent constant c0 > 0, while the 8 optical eigenvalues are 6+O(τ 2) (Lemma 2.1).
Hence (H0(z2) + d(0)
0 d(0)†
0
)−1 has a leading
4
c0τ 2 pole on the 3-dimensional transverse subspace
(span{v0(ε′) : ε′ ⊥ˆk}), an O(τ −2) pole on span(d(0)
0 (z2)) (annihilated by w(τ) ⊥d(0)
0 (z2)), and an
O(1) remainder on the optical subspace. Furthermore, because H0(−z) = H0(z)T = H0(z) and
Q(s)(−z) = Q(s)(z) for real z while vs(ε) is real, the real quadratic form f(τ) := w(τ)†(H0( τ
2 ˆk) +
d(0)
0 d(0)†
0
)−1w(τ) is an even function of τ (f(−τ) = f(τ) = f(τ)), so all O(τ −1) cross-terms vanish
identically! Consequently, substituting w(τ) = 4v0,⊥+ wopt + O(τ) into (14) yields
v†
2,⊥
(
H2(z2) + d(2)
0 d(2)†
0
)−1v2,⊥= v†
0,⊥
(
H0( τ
2 ˆk) + d(0)
0 d(0)†
0
)−1v0,⊥+ O(1)
= 4 v†
0,⊥
(
H0(τˆk) + d(0)
0 d(0)†
0
)−1v0,⊥+ O(1).
Since ∥v2,⊥∥4 = ∥v2(ε)∥4 +O(τ 2) = 16∥v0(ε)∥4 +O(τ 2) = 16∥v0,⊥∥4 +O(τ 2), dividing in (11) yields
pphys(H2; τ
2 ˆk, ε) = 16
4 pphys(H0; τˆk, ε) + O(τ 4) = 4 pphys(H0; τˆk, ε) + O(τ 4). Taking τ →0 gives
cE(κt, κs) = cB(κt, κs) = 1 identically.
□
Table 3 certifies Theorem 4.1 across all eight anisotropic pairs using high-precision 12×12 Wood-
bury outward-rounded interval arithmetic (mp.dps=56, iv.dps=48) with Richardson extrapolation
at τ ∈{1/100, 1/200} (c = (4r(τ/2)−r(τ))/3), alongside certified Step-2 48×48 UV inverse norms
and coercivity floors at αgf = 1/2 for the coarse probes zreal = ( 1
2, 1
3, 1
4, 1
5) (z2 = zreal/2) and
zs = ( 1
5, 3
10 + i
2, 2
5, 1
10) (z2 = zs/2, | Im z2| = 1/4).
5. Discussion and Reproducibility
The physical takeaway of Tables 1–3 and Figure 1 is striking: fixing κt = 3/2 and increasing
the spatial blocking stiffness κs from 1 to 6 halves the spatial-strip UV inverse norm at αgf = 1/2
(z2 = zs/2) from 11.4669 down to 5.7051 (doubling the coercivity floor from 0.08720 to 0.17528),
and increasing (κt, κs) to (4, 6) raises the coercivity floor above 0.310 at zt/2 and 0.265 at zs/2—all


10
LLUIS ERIKSSON
Table 3. Outward-rounded certification of optical-eliminated continuum Maxwell
invariance (|cE −1|, |cB −1|, |cE −cB| via Richardson extrapolation at τ ∈
{1/100, 1/200}, mp.dps=56, iv.dps=48) together with certified Step-2 48 × 48 UV
inverse norms and coercivity floors at αgf = 1/2 for coarse probes zreal = ( 1
2, 1
3, 1
4, 1
5)
(z2 = zreal/2) and spatial complex strip zs = ( 1
5, 3
10 + i
2, 2
5, 1
10) (z2 = zs/2, | Im z2| =
1/4).
Row
(κt, κs)
|cE−1| ≤
|cB−1| ≤
|cE−cB| ≤
∥H−1
UV,2∥r ≤coercr
2 ≥∥H−1
UV,2∥s ≤coercs
2 ≥
1
(3/2, 1)
2.30×10−9
2.05×10−9
2.53×10−10
8.1431
0.12280
11.4669
0.08720
2
(3/2, 4)
2.84×10−10 1.89×10−10 9.53×10−11
5.2353
0.19101
6.4869
0.15415
3
(3/2, 6)
1.80×10−10 1.02×10−10 7.78×10−11
4.9932
0.20027
5.7051
0.17528
4
(5/2, 1)
2.13×10−9
1.90×10−9
2.37×10−10
6.0150
0.16625
8.6053
0.11620
5
(5/2, 5/2) 4.57×10−10 3.46×10−10 1.11×10−10
4.6559
0.21478
6.2365
0.16034
6
(5/2, 4)
2.31×10−10 1.52×10−10 7.94×10−11
4.0470
0.24709
5.2481
0.19054
7
(4, 1)
2.04×10−9
1.81×10−9
2.28×10−10
4.5281
0.22084
6.4909
0.15406
8
(4, 6)
1.19×10−10 6.54×10−11 5.30×10−11
2.8731
0.34806
3.7649
0.26561
(a) Spatial link (w0=0) at x0=0
x0 > 0
x0 < 0
Π0 : x0 = 0
0
w
m0 = +1 (Qsym)
m0 = −1 (Qsym)
m0=0 (QOS)
(b) Certified coerc2 ≥∥(H(2)
UV)−1∥−1
∞(αgf=1/2)
0.00
0.10
0.20
0.30
3
2 , 1
3
2 , 4
3
2 , 6
5
2 , 1
5
2 , 5
2
5
2 , 4
4, 1
4, 6
(κt, κs) pair (all 8 have cE = cB = 1 to ≤2.30 × 10−9)
Real BZ (zreal/2)
Temporal strip (zt/2)
Spatial strip (zs/2)
Figure 1. (a) Why Qsym violates OS-RP on Π0 = {x0 = 0} while QOS preserves it:
averaging m0 = ±1 paths straddles Π0, whereas equatorial confinement (m0 = 0)
keeps every spatial coarse-link support strictly inside Π0. (b) Certified Step-2 48×48
UV coercivity floors ∥(H(2)
UV)−1∥−1
∞at αgf = 1/2 and z2 = zprobe/2 across all eight
anisotropic (κt, κs) pairs from Tables 2–3, showing up to a 3.1× coercivity gain at
(4, 6) with zero Maxwell speed-of-light distortion.
while preserving strict x0 = 0 OS reflection positivity (0 straddling spatial links), exact Schur–
Woodbury equivalence (≤3.70 × 10−15), exact αgf-independence (≤1.01 × 10−26), and exact
continuum Maxwell speed-of-light invariance (|cE −cB| ≤5.30 × 10−11 at (4, 6)).
Remark 5.1 (Reproducibility). Every operator definition, coset representative, and algebraic proof
in Sections 2–4 is stated completely inline so that all 24 rows of Tables 1–3 are independently
reproducible from this manuscript alone.
In the accompanying record bundle, all 24 rows are
certified by an AST-audited zero-float Fraction/mpmath.iv script (dual precision mp.dps=56,
iv.dps=48 for 12×12 Maxwell IR extraction and mp.dps=38, iv.dps=30 for 48×48 Rump Schur
verification), checked by 4/4 automated tests, and paired with a zero-import, literally zero-axiom
Lean 4.36.0 formalization of five combinatorial and algebraic lemmas.
References
[1] Tadeusz Balaban. Propagators and renormalization transformations for lattice gauge theories. I. Communications
in Mathematical Physics, 95(1):17–40, 1984.


STRICTLY OS-RP ANISOTROPIC D4 BLOCKING KERNEL QOS(κt, κs)
11
[2] Tadeusz Balaban. Averaging operations for lattice gauge theories. Communications in Mathematical Physics,
98(1):17–51, 1985.
[3] Tadeusz Balaban. Large field renormalization. II. Localization, exponentiation, and bounds for the R operation.
Communications in Mathematical Physics, 122(3):355–392, 1989.
[4] John H. Conway and Neil J. A. Sloane. Sphere Packings, Lattices and Groups. Springer-Verlag, New York, 3rd
edition, 1999.
[5] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Annals of Physics, 110(2):440–471, 1978.
[6] Siegfried M. Rump. INTLAB — INTerval LABoratory. Developments in Reliable Computing, pages 77–104, 1999.

