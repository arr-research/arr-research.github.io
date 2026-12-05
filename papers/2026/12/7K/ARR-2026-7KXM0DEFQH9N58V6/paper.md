# Path-Weighted and In-Slice Spatial-Staple Blocking Kernels Q_OS^{pw}(alpha_s1, alpha_s2, f_diag_t2, alpha_t1) on Four-Dimensional D_4: Exact Spatial-Staple Factorization, Universal Composite Frobenius Law, and Complex-Strip Coercivity Enhancement under Strict Lattice OS Reflection Positivity

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-7KXM0DEFQH9N58V6 v1  
**Date:** 2026-12-05

## Abstract

We construct and analyze the path-weighted and in-slice spatial-staple blocking kernel family Q_OS^{pw}(alpha_s1, alpha_s2, f_diag_t2, alpha_t1) on four-dimensional D_4 -> 2D_4* -> 2D_4, enhancing discrete-probe complex-strip ultraviolet coercivity under strict lattice Osterwalder-Schrader reflection positivity (OS-RP). First, over exact Q and Q(i), we prove across eight canonical geometries that augmenting Step-1/Step-2 spatial links with strictly in-slice multi-step paths (8 equatorial 2-step-midpoint 3-step paths in Step 1; 4 transverse 4-step spatial staples in Step 2) and reweighting Step-2 temporal diagonal vs. axial-corner paths yields zero x_0 = 0 crossings across all shifts, exact continuum intertwining (0/1 residual), exact Laurent gauge equivariance Q(z)d_0^{fine}(z) = d_0^{coarse}(z) (0/1 residual), exact Step-2 spatial row l_1-norm 2|1-alpha_s2| + 4|alpha_s2|, and the universal composite Frobenius law ||Q_2(0)Q_1(0)||_F^2 = 20 + 2(1 - f_diag_t2)^2 (unique global minimum 20 at f_diag_t2 = 1), while Q_1(z) is identically independent of (alpha_s1, alpha_t1) on C^4 (which act non-trivially only on non-Abelian averages). Second, we prove an exact closed-form Step-2 spatial-staple factorization decomposing Q_2^{pw}(z)_{w,.} into (1 - alpha_s2 + alpha_s2 cos(z.u_perp)) Q_2^{std}(z)_{w,.} + (alpha_s2/2)(1 - e^{i z.w})(1 - e^{-i z.u_perp}) e_{u_perp}^T (0/1 residual), certifying in outward-rounded Rump arithmetic along z_2(eta) (eta in [0, 7/5]) that (0, 11/20, 1, 0) boosts H_UV^{(2)} coercivity by +23.9% and M_2^{-1} coercivity by +7.9% at eta = 7/5 (while raising ||Q_2^{sp}||_{l_1} from 2 to 3.1). Third, across all eight geometries we prove and certify 48x48 Schur = 12x12 Woodbury equivalence, ||H_eff^{(2)} d_0^{(2)}||_inf = 0, spatial/temporal eta = 7/5 probe invertibility, and unbiased continuum speeds c_E = c_B = 1 on the 3x3 physical transverse block. All 24 rows pass zero-float certification, 4/4 tests, and five zero-axiom Lean 4.36.0 theorems.

---

PATH-WEIGHTED AND IN-SLICE SPATIAL-STAPLE BLOCKING KERNELS
QPW
OS (αS1, αS2, FDIAG,T2, αT1) ON FOUR-DIMENSIONAL D4: EXACT
SPATIAL-STAPLE FACTORIZATION, UNIVERSAL COMPOSITE FROBENIUS
LAW, AND COMPLEX-STRIP COERCIVITY ENHANCEMENT UNDER
STRICT LATTICE OS REFLECTION POSITIVITY
LLUIS ERIKSSON
Abstract. We construct and analyze the path-weighted and in-slice spatial-staple blocking kernel
family Qpw
OS(αs1, αs2, fdiag,t2, αt1) on four-dimensional D4 →2D∗
4 →2D4, enhancing discrete-probe
complex-strip ultraviolet coercivity under strict lattice Osterwalder–Schrader reflection positivity
(OS-RP). First, over exact Q and Q(i), we prove across eight canonical geometries that augmenting
Step-1/Step-2 spatial links with strictly in-slice multi-step paths (8 equatorial 2-step-midpoint 3-
step paths in Step 1; 4 transverse 4-step spatial staples in Step 2) and reweighting Step-2 temporal
diagonal vs. axial-corner paths yields zero x0 = 0 crossings across all shifts, exact continuum inter-
twining (0/1 residual), exact Laurent gauge equivariance Q(z)dfine
0
(z) = dcoarse
0
(z) (0/1 residual),
exact Step-2 spatial row ℓ1-norm 2|1 −αs2| + 4|αs2|, and the universal composite Frobenius law
∥Q2(0)Q1(0)∥2
F = 20 + 2(1 −fdiag,t2)2 (unique global minimum 20 at fdiag,t2 = 1), while Q1(z) is
identically independent of (αs1, αt1) on C4 (which act non-trivially only on non-Abelian averages).
Second, we prove an exact closed-form Step-2 spatial-staple factorization decomposing Qpw
2 (z)w,·
into (1−αs2+αs2 cos(z·u⊥))Qstd
2 (z)w,·+ αs2
2 (1−eiz·w)(1−e−iz·u⊥) eT
u⊥(0/1 residual), certifying in
outward-rounded Rump arithmetic along z2(η) (η ∈[0, 7/5]) that (0, 11
20, 1, 0) boosts H(2)
UV coercivity
by +23.9% and M −1
2
coercivity by +7.9% at η = 7/5 (while raising ∥Qsp
2 ∥ℓ1 from 2 to 3.1). Third,
across all eight geometries we prove and certify 48 × 48 Schur ≡12 × 12 Woodbury equivalence,
∥H(2)
eff d(2)
0 ∥∞= 0, spatial/temporal η = 7/5 probe invertibility, and unbiased continuum speeds
cE = cB = 1 on the 3 × 3 physical transverse block. All 24 rows pass zero-float certification, 4/4
tests, and five zero-axiom Lean 4.36.0 theorems.
1. Introduction
In Balaban’s multiscale renormalization-group (RG) construction of four-dimensional lattice
gauge theories [1, 2, 3], real-space exponential decay of fluctuation propagators is governed by the
maximal complex-momentum strip width η0 on which the blocked ultraviolet (UV) fluctuation oper-
ator HUV(z) and its 12×12 Woodbury reduction M(z) remain invertible. On the four-dimensional
D4 →2D∗
4 →2D4 root-lattice hierarchy [4], restricting spatial coarse links (w0 = 0) to equatorial
paths (m0 = 0) produces the strictly Osterwalder–Schrader reflection-positive (OS-RP) [7] blocking
kernel QOS [6], whose baseline geometry (2 equatorial L-paths per Step-2 spatial link and uniform
6-path averaging on temporal links, i.e. fdiag,t2 = 2/3) exhibits a dominant spatial complex-strip
bottleneck in Step 2 (2D∗
4 →2D4) that restricts baseline strip bounds to ηs ≤11/10 [5].
Because tuning diagonal stiffness parameters (κt, κs) alone leaves the Step-2 spatial path geom-
etry unchanged, overcoming this spatial complex-strip bottleneck while preserving strict lattice OS
reflection positivity requires modifying the blocking path geometry itself. In this paper we introduce
and analyze the four-parameter path-weighted and in-slice spatial-staple blocking kernel family
Qpw
OS(αs1, αs2, fdiag,t2, αt1)
and prove three self-contained theorems:
Date: December 5, 2026.
Independent Researcher, ¨Ostersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-7KXM0DEFQH9N58V6 v1  [Mathematical Physics]  5 Dec 2026


2
LLUIS ERIKSSON
(1) Exact Zero-Crossing OS-RP Classification, Laurent Gauge Equivariance, and
Universal Composite Frobenius Law (Theorem 2.1):
Over exact rational and
Gaussian-rational arithmetic Q(i), we prove that every (αs1, αs2, fdiag,t2, αt1) ∈R4 yields
0 crossings of the reflection hyperplane Π0 = {x0 = 0} across all shifts, exact Laurent
gauge equivariance Q(z)dfine
0
(z) = dcoarse
0
(z), exact continuum intertwining, exact Step-2
spatial row ℓ1-norm 2|1 −αs2| + 4|αs2|, and the universal composite Frobenius identity
∥Q2(0)Q1(0)∥2
F = 20 + 2(1 −fdiag,t2)2 (independent of αs1, αs2, αt1, with unique global
minimum 20 at fdiag,t2 = 1).
(2) Exact Closed-Form Spatial-Staple Symbol Factorization and Complex-Strip
Probe Coercivity Enhancement (Theorem 3.1): We derive an exact closed-form
factorization of the Step-2 spatial symbol Qpw
2 (z)w,·, proving algebraically how positive
αs2 injects a gauge-covariant transverse spatial leg into the orthogonal in-slice direction
u⊥while fdiag,t2 = 1 eliminates the two axial-corner temporal paths. Outward-rounded
Rump interval certification [8] along the discrete spatial strip probe z2(η) (η ∈[0, 7/5],
κ = 7/2, αgf = 1/2) confirms that the champion (0, 11
20, 1, 0) boosts 48 × 48 H(2)
UV coercivity
by +23.9% and 12 × 12 M−1
2
coercivity by +7.9% over the baseline at η = 7/5 (while
noting the +55% increase in ∥Qsp
2 ∥ℓ1 relevant to full-Brillouin-zone trade-offs).
(3) All-Geometry 48 × 48 Schur–Woodbury Equivalence and Unbiased Continuum
Maxwell Invariance (Theorem 4.1): Across all eight canonical path-weighted geome-
tries, we prove and certify exact 48 × 48 Schur ≡12 × 12 Sherman–Morrison–Woodbury
equivalence, coarse gauge invariance ∥H(2)
eff d(2)
0 ∥∞= 0, strict spatial and temporal η = 7/5
probe invertibility, and unbiased continuum Maxwell speed-of-light invariance cE = cB = 1
on the 3 × 3 physical transverse block.
Remark 1.1 (Epistemic Scope). All combinatorial, gauge-equivariance, Frobenius-norm, and
symbol-factorization theorems in Sections 2–3 hold identically over all of R4 and C4 for the
four-parameter path-weighted blocking family on D4 →2D∗
4 →2D4. The outward-rounded Rump
interval certificates in Tables 2–3 verify the free (Gaussian/Abelian) two-step blocked bare D4
triangle action at fixed unit spacing a = 1, κt = κs = 7/2, αgf = 1/2, at the specified discrete
complex-momentum probes (anchored at k0 = (1
5, 3
10, 2
5, 1
10) with Step-2 argument z2 = zprobe/2).
We make no claims regarding full-Brillouin-zone continuous strip infima, non-Abelian large-field
stability, or the continuum Yang–Mills mass gap.
2. The Four-Parameter Path-Weighted OS-RP Family Qpw
OS and Universal Frobenius
Law
Recall the self-similar two-step coarsening D4 →2D∗
4 →2D4 on four-dimensional D4 = {x ∈
Z4 : P3
µ=0 xµ ≡0 (mod 2)}, where 2D∗
4 = M(D4) via M(x) := (x0 + x1, x0 −x1, x2 + x3, x2 −x3)
and 2D4 = {2x : x ∈D4} [4, 6].
Denote by Φ(D4) (24 minimal-length roots ∥r∥2
2 = 2) and
Φ(2D∗
4) := M(Φ(D4)) (24 vectors of squared norm 4: 8 axial vectors ±2eµ and 16 body-diagonal
vectors (±1, ±1, ±1, ±1)) the fine and intermediate nearest-neighbor link sets, with lexicographi-
cally positive halves Φ+(D4), Φ+(2D∗
4), and Φ+(2D4) := 2Φ+(D4) (12 positive edges each). Let
R0, R1, R2 ∈Z12×4 be the respective edge-vector matrices (R2 = 2R0), and for z ∈C4 define the
lattice exterior derivative vectors (d(j)
0 (z))w := eiz·w −1 for w ∈Φ+(Lj) (L0 = D4, L1 = 2D∗
4,
L2 = 2D4).
For any four real parameters (αs1, αs2, fdiag,t2, αt1) ∈R4, define the two-step path-weighted
blocking operators Q1(z) (D4 →2D∗
4) and Q2(z) (2D∗
4 →2D4) by summing oriented fine-link
Fourier symbols along the following strictly one-sided / in-slice lattice paths from 0 to each coarse
link w:


PATH-WEIGHTED SPATIAL-STAPLE OS-RP BLOCKING KERNELS ON D4
3
• Step 1 spatial links (3 links w ∈Φ+(2D∗
4) with w0 = 0, i.e. 2e1, 2e2, 2e3): let Meq
2 (w) :=
{m ∈Φ(D4) : m0 = 0, w −m ∈Φ(D4)} (4 equatorial 2-step midpoints). Assign weight
1−αs1
4
on each of the 4 equatorial 2-step paths [m, w −m] (m ∈Meq
2 (w)) plus weight αs1
8
on each of the 8 equatorial 3-step paths [v1, v2 −v1, w −v2] with v1, v2 ∈Meq
2 (w) distinct
and v2 −v1 ∈Φ(D4) (12 2-step + 24 3-step paths, all lying strictly inside x0 = 0).
• Step 1 temporal links (9 links w ∈Φ+(2D∗
4) with w0 ∈{1, 2}): let M2(w) := {m ∈
Φ(D4) : w −m ∈Φ(D4)} (6 minimal 2-step midpoints, all having 0 ≤m0 ≤w0). Assign
weight 1−αt1
6
on each of the 6 minimal 2-step paths [m, w −m] (m ∈M2(w)) plus weight
αt1
24 on each of the 24 minimal 3-step paths [v1, v2 −v1, w −v2] with v1, v2 ∈M2(w) distinct
and v2 −v1 ∈Φ(D4) (54 2-step + 216 3-step paths, all vertices confined to x0 ∈[0, w0]).
• Step 2 spatial links (6 links w ∈Φ+(2D4) with w0 = 0, e.g. (0, 2, ±2, 0)): weight 1−αs2
2
on each of the 2 equatorial 2-step L-paths [m, w −m] (m ∈Φ(2D∗
4), m0 = 0) plus weight
αs2
4
on each of the 4 transverse-out-and-back 4-step spatial staples [s, m, w −m, −s] where
s ∈{±u⊥} with u⊥∈Φ+(2D∗
4) the unique positive spatial vector satisfying u⊥,0 = 0 and
u⊥· w = 0 (12 2-step + 24 4-step paths, all lying strictly inside x0 = 0).
• Step 2 temporal links (6 links w ∈Φ+(2D4) with w0 = 2, e.g. (2, ±2, 0, 0)): weight
fdiag,t2
4
on each of the 4 body-diagonal 2-step paths [m, w −m] with m0 = 1 plus weight
1−fdiag,t2
2
on each of the 2 axial-corner 2-step paths with m0 ∈{0, 2} (24 diagonal + 12 axial
paths, all vertices confined to x0 ∈[0, 2]).
Setting (αs1, αs2, fdiag,t2, αt1) = (0, 0, 2
3, 0) recovers the baseline strictly OS-RP blocking kernel QOS
of [6, 5].
Theorem 2.1 (Zero-Crossing OS-RP, Exact Laurent Gauge Equivariance, and Universal Compos-
ite Frobenius Minimum Law). For every (αs1, αs2, fdiag,t2, αt1) ∈R4:
(1) Zero Π0-Crossings and Strict Lattice OS-RP: Every path in both Step 1 and Step 2 has
zero crossings of the reflection hyperplane Π0 = {x0 = 0} across all coarse time-shifts; every
spatial coarse link is supported strictly inside its own time slice x0 = const, and every tem-
poral coarse link stays monotonically inside [min(x0,init, x0,end), max(x0,init, x0,end)]. Conse-
quently, for every positive time-reflection-invariant diagonal stiffness K = diag(κw) ≻0
(κ±θw = κw where ±θw ∈Φ+(Lj) is the positive time-reflected link, i.e. κθw = κw for
spatial w0 = 0 and κ−θw = κw for temporal w0 > 0, e.g. κw = κs for w0 = 0 and κw = κt
for w0̸ = 0), Step 2 and the composite map D4 →2D4 satisfy direct half-space OS reflection
positivity, while Step 1 preserves Osterwalder–Seiler temporal-gauge OS-RP on reflection-
symmetric x0 = −1 →+1 links.
(2) Exact Laurent Gauge Equivariance, Continuum Intertwining, and Exact Step-1
Linear Cancellation: As identities in the Laurent polynomial ring over C4,
Q1(z) d(0)
0 (z) = d(1)
0 (z),
Q2(z) d(1)
0 (z) = d(2)
0 (z),
(1)
and differentiating at z = 0 yields exact continuum intertwining Q1(0)R0 = R1 and
Q2(0)R1 = R2 = 2R0. Moreover, in the linearized Abelian Fourier operator Q1(z), the
paired Step-1 3-step paths cancel identically across all z ∈C4, so Q1(z) is strictly indepen-
dent of (αs1, αt1) for all z ∈C4 (thus (αs1, αt1) enter only in nonlinear non-Abelian link
averages, whereas (αs2, fdiag,t2) govern the linearized two-step kernel).
(3) Exact Spatial Row ℓ1-Norm and Universal Composite Frobenius Minimum Law:
For every Step-2 spatial coarse link w (w0 = 0), the absolute entry sum of row w in Q2
equals
∥Qsp
2 ∥ℓ1 :=
X
ℓ,sh
Q2; w,ℓ,sh
 = 2|1 −αs2| + 4|αs2|.
(2)


4
LLUIS ERIKSSON
Furthermore, the z = 0 matrices Q1(0) and Q2(0) are strictly independent of αs1, αs2, αt1,
and the composite zero-momentum blocking matrix C(fdiag,t2) := Q2(0)Q1(0) ∈R12×12
satisfies the exact universal quadratic identity
Q2(0) Q1(0)
2
F = 20 + 2
 1 −fdiag,t2
2 ≥20,
(3)
attaining its unique global minimum 20 over all of R4 precisely on the hyperplane fdiag,t2 = 1
(versus 182
9
at baseline fdiag,t2 = 2
3 and 22 at fdiag,t2 = 0).
Proof. (1) For every spatial link (w0 = 0), all equatorial midpoints m, v1, v2 and transverse steps
s = ±u⊥have zero x0-component, so every vertex along every spatial path in Step 1 and Step 2 has
x0-coordinate equal to the initial time slice. For every temporal link (w0 ∈{1, 2}), every midpoint
satisfies 0 ≤m0 ≤w0, so no edge reverses across Π0 under any integer time-shift. Half-space
factorization of the quadratic blocking penalty 1
2⟨B −QA, K(B −QA)⟩then follows identically
to [6].
(2) Let γ = (e1, . . . , eL) be any oriented path from v0 = 0 to vL = w with vertices vj = Pj
r=1 er.
When ej = +rℓ∈Φ+ it attaches phase eiz·vj−1 to d0,ℓ= eiz·ej −1, contributing eiz·vj −eiz·vj−1;
when ej = −rℓit attaches −eiz·(vj−1+ej) = −eiz·vj to e−iz·ej −1, again contributing eiz·vj −eiz·vj−1.
Summing j = 1, . . . , L telescopes identically to eiz·w −1 = dcoarse
0
(z)w. Since the affine path weights
on each coarse link sum to (1 −αs1) + αs1 = 1, (1 −αt1) + αt1 = 1, (1 −αs2) + αs2 = 1, and
fdiag,t2 + (1 −fdiag,t2) = 1, equation (1) holds identically on C4. Expanding (1) to first order in
z gives Q1(0)R0 = R1 and Q2(0)R1 = R2. For the Step-1 linear cancellation identity, consider
any ordered pair (v1, v2) of distinct midpoints in Meq
2 (w) (or M2(w)) with v2 −v1 ∈Φ(D4):
the reversed pair (v2, v1) also belongs to the same set and contributes the opposite middle edge
v1 −v2 = −(v2 −v1) anchored at the identical undirected fine lattice edge {v1, v2} (hence with
identical Fourier shift), so the two middle-edge contributions cancel identically for every z ∈C4!
Meanwhile, every v1 ∈Meq
2 (w) has exact degree 2 (and every v1 ∈M2(w) has exact degree 4) in
the midpoint adjacency graph, so the remaining first/last steps [v1] and [w −v2] sum to the exact
uniform 2-step average, proving Q1(z) is identically independent of (αs1, αt1) on C4.
(3) On each Step-2 spatial link w, the 2 equatorial L-paths contribute 4 distinct shifted entries
of magnitude |1 −αs2|/2 (total 2|1 −αs2|). The 4 transverse staples [s, m, w −m, −s] (s = ±u⊥,
2 choices of m) live at shifts strictly disjoint from s = 0: their 8 shifted L-link entries have
magnitude |αs2|/4 (total 2|αs2|), while the two choices of m coalesce on the 4 transverse ±u⊥legs
at 0, w, −u⊥, w −u⊥to yield 4 entries of magnitude |αs2|/2 (total 2|αs2|), proving (2).
At z = 0, every Step-2 staple [s, m, w −m, −s] cancels +s against −s identically, leaving Q2(0)
independent of αs2. Likewise, in Step 1 the 3-step paths [v1, v2−v1, w−v2] pair (v1, v2) with (v2, v1)
so all middle steps cancel in opposite pairs while every v1 and w −v2 appears uniformly, leaving
Q1(0) independent of αs1 and αt1. Evaluating C(f) := Q2(0)Q1(0) directly (writing f := fdiag,t2):
• Each of the 6 spatial coarse rows (w0 = 0) has squared ℓ2-norm identically 2, contributing
6 × 2 = 12.
• Each of the 6 temporal coarse rows (w0 = 2, e.g. w = (2, −2, 0, 0)) has exact nonzero entries:
4 spatial fine links equal to −3−f
6 , 4 transverse temporal fine links equal to +1
3, 1 aligned
temporal fine link equal to +1+f
3 , and 1 anti-aligned temporal fine link equal to +1−f
3 .
Summing squares gives
4
3 −f
6
2
+ 4
1
3
2
+
1 + f
3
2
+
1 −f
3
2
= 15 −6f + 3f2
9
= 4 + (1 −f)2
3
.
Summing over all 6 temporal rows and adding the 12 spatial contribution gives ∥C(f)∥2
F = 12 + 6 ·
4+(1−f)2
3
= 20 + 2(1 −f)2, proving (3). Table 1 certifies all identities over exact Q and Q(i) across
eight canonical geometries (evaluating Laurent identities at the unit-circle Pythagorean phases
u = (3+4i
5 , 5+12i
13 , 8+15i
17 , 7+24i
25 ) ∈Q(i)4 with exact 0/1 residual).
□


PATH-WEIGHTED SPATIAL-STAPLE OS-RP BLOCKING KERNELS ON D4
5
Table 1. Exact Q and Gaussian-rational Q(i) certification of eight canonical
path-weighted strictly OS-RP blocking geometries (αs1, αs2, fdiag,t2, αt1): zero Π0-
crossings, exact Step-1/Step-2 shift counts, exact Step-2 spatial row ℓ1-norm (2),
exact 0/1 residuals for continuum intertwining, Q(i) Laurent gauge equivari-
ance (1), and closed-form spatial-staple factorization (4), plus exact composite
∥Q2(0)Q1(0)∥2
F = 20 + 2(1 −fdiag,t2)2 (3).
Row Geometry
(αs1, αs2, fdiag,t2, αt1) x0-Cross Shifts ∥Qsp
2 ∥ℓ1
Intert. Laur. GC Staple Fac. ∥Q2(0)Q1(0)∥2
F
1
Baseline
(0, 0, 2
3 , 0)
0/0
27/22
2
0
0
0
182/9
2
FamA-S1( 1
4 )
( 1
4 , 0, 2
3 , 0)
0/0
27/22
2
0
0
0
182/9
3
FamA-S2(−1
4 )
(0, −1
4 , 2
3 , 0)
0/0
27/35
7/2
0
0
0
182/9
4
FamA-S2( 1
4 )
(0, 1
4 , 2
3 , 0)
0/0
27/35
5/2
0
0
0
182/9
5
FamA-S2( 1
2 )
(0, 1
2 , 2
3 , 0)
0/0
27/35
3
0
0
0
182/9
6
FamB-T2(0)
(0, 0, 0, 0)
0/0
27/14
2
0
0
0
22
7
FamB-T2(1)
(0, 0, 1, 0)
0/0
27/17
2
0
0
0
20
8
Champion
(0, 11
20 , 1, 0)
0/0
27/31
31/10
0
0
0
20
3. Exact Closed-Form Spatial-Staple Symbol Factorization and Complex-Strip
Probe Coercivity Enhancement
To explain algebraically why positive Step-2 spatial-staple weighting αs2 > 0 (paired with
fdiag,t2 = 1) enhances discrete-probe complex-strip UV coercivity, we derive an exact closed-form
decomposition of the Step-2 spatial symbol Qpw
2 (z)w,·.
Theorem 3.1 (Exact Closed-Form Step-2 Spatial-Staple Symbol Factorization). Let w ∈Φ+(2D4)
be any spatial coarse link (w0 = 0), let u⊥∈Φ+(2D∗
4) be the unique positive spatial vector with
u⊥,0 = 0 and u⊥· w = 0, and let Qstd
2 (z) denote the αs2 = 0 Step-2 kernel. Then for every z ∈C4
and every αs2 ∈C,
Qpw
2 (z)w,ℓ=

1 −αs2 + αs2 cos(z · u⊥)

Qstd
2 (z)w,ℓ+ αs2
2
 1 −eiz·w 1 −e−iz·u⊥
δℓ,idx(u⊥).
(4)
Proof. For each s ∈{+u⊥, −u⊥} and each of the 2 equatorial L-paths [m, w −m], the 4-step
staple [s, m, w −m, −s] traverses the L-path translated by +s, multiplying its Fourier symbol
by eiz·s, together with an outgoing step +s at vertex 0 and a return step −s at vertex s + w.
Averaging over s = ±u⊥with total weight αs2 multiplies the baseline L-path symbol Qstd
2 (z)w,ℓ
by (1 −αs2) + αs2
2 (eiz·u⊥+ e−iz·u⊥) = 1 −αs2 + αs2 cos(z · u⊥). On the transverse link +u⊥, the
s = +u⊥staples contribute (1 −eiz·w) (outgoing +u⊥at 0 minus outgoing +u⊥at w), while the
s = −u⊥staples contribute (−e−iz·u⊥+ eiz·(w−u⊥)) = −e−iz·u⊥(1 −eiz·w). Summing both choices
of m (factor 2 · αs2
4
= αs2
2 ) yields αs2
2 (1 −eiz·w)(1 −e−iz·u⊥), proving (4). Applying (4) to d(1)
0 (z)
directly verifies gauge equivariance via
 1 −αs2 + αs2 cos(z · u⊥)

(eiz·w −1) + αs2
2 (1 −eiz·w)(1 −e−iz·u⊥)(eiz·u⊥−1) = eiz·w −1,
since (1 −e−iz·u⊥)(eiz·u⊥−1) = −2(1 −cos(z · u⊥)), reducing to the polynomial identity (1 −αs2 +
αs2c) + αs2(1 −c) = 1.
□
Equation (4) exposes the exact geometric mechanism behind the discrete-probe coercivity en-
hancement: at αs2 = 0, each spatial coarse link w couples solely to the two coplanar spatial links
spanning its 2-plane, leaving the orthogonal third spatial coordinate u⊥decoupled in Q2. Turning
on αs2 > 0 injects the transverse coupling αs2
2 (1 −eiz·w)(1 −e−iz·u⊥) into u⊥(at the trade-off of
increasing ∥Qsp
2 ∥ℓ1 from 2 to 3.1 at αs2 = 11
20, which must be weighed in any future full-Brillouin-
zone analysis), while setting fdiag,t2 = 1 eliminates the 2 axial-corner temporal paths (reducing
Step-2 shift cardinality from 22 to 17 at αs2 = 0 and from 35 to 31 at αs2 > 0, while minimizing
∥Q2(0)Q1(0)∥2
F to 20).


6
LLUIS ERIKSSON
Table 2. Outward-rounded Rump Neumann-series certification (κt = κs =
7
2,
αgf = 1
2, max qRump ≤9.69×10−19) along the Step-2 spatial strip z2(η) = 1
2(k0+iηe1)
comparing Baseline (0, 0, 2
3, 0) against Champion (0, 11
20, 1, 0) on both M2 (12 × 12)
and H(2)
UV (48 × 48).
Columns 3–6 give certified lower bounds on ∥M−1
2 ∥−1
∞and
∥H(2),−1
UV
∥−1
∞; column 7 bounds the Champion minimum scalar gauge denominator
∆min(z2) across Step 2 (z2) and all four Step-1 cosets (z1,b = z2 + g(2)
b ) using the
holomorphic adjoint †; columns 8–9 bound Champion Schur–Woodbury (SW) and
gauge-invariance (GI) residuals.
Row
η
Base M2
Champ M2
Base H(2)
UV
Champ H(2)
UV
Gauge Den.
Champ SW
Champ GI
1
0
≥0.15997
≥0.16972
≥0.26967
≥0.27740
≥0.5812
≤6.04 × 10−20
≤1.84 × 10−19
2
1/2
≥0.10742
≥0.11149
≥0.21118
≥0.25528
≥0.7359
≤2.71 × 10−17
≤9.78 × 10−17
3
4/5
≥0.08485
≥0.07927
≥0.15707
≥0.18949
≥3.7704
≤3.45 × 10−18
≤1.32 × 10−17
4
1
≥0.08340
≥0.07775
≥0.11984
≥0.14464
≥10.0637
≤4.81 × 10−19
≤1.88 × 10−18
5
11/10 ≥0.08142
≥0.07772
≥0.10080
≥0.12273
≥13.5423
≤1.88 × 10−19
≤7.57 × 10−19
6
6/5
≥0.07760
≥0.07685
≥0.08276
≥0.10150
≥16.3849
≤7.72 × 10−20
≤3.25 × 10−19
7
13/10 ≥0.07243
≥0.07488
≥0.06610
≥0.08150
≥18.7438
≤3.65 × 10−20
≤1.59 × 10−19
8
7/5
≥0.06653
≥0.07180
≥0.05115
≥0.06335
≥20.9432
≤2.04 × 10−20
≤9.11 × 10−20
To make the two-step Gaussian operators completely self-contained on C4, adopt the holomorphic
adjoint convention A†(z) := A(−z)T for real-coefficient Laurent matrix polynomials A(z) (coincid-
ing with the Hermitian adjoint A(z)∗for z ∈R4 and continuing holomorphically to all z ∈C4 via
eiz·s 7→e−iz·s). Define the bare D4 triangle Hessian H0(z) := 1
2
P
△∈T0 F△(−z)T F△(z) over the 32
canonical unoriented triangles per site (where F△(z) ∈C1×12 is the linearized loop curvature row
vector, H0(0) = 6Popt, and H0(z)d(0)
0 (z) = 0). Using the dual reciprocal coset shifts
g(1) ∈π
2 {(0, 0, 0, 0), (2, 2, 0, 0), (2, 0, 2, 0), (2, 0, 0, 2)},
g(2) ∈π
2 {(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 1, 1), (−1, 1, 1, 1)},
at each step j ∈{1, 2} with coarse momentum z and fine coset momenta za := z+g(j)
a
(a = 0, 1, 2, 3),
define the 12 × 48 coset blocking matrix Qj(z) := 1
2

Qj(z0) Qj(z1) Qj(z2) Qj(z3)

, the 48 × 48
block-diagonal fine Hessian H(j−1)(z) := L3
a=0 H(j−1)
eff
(za) (H(0)
eff := H0), the 48 × 4 coset exterior
derivative D(j−1)
0
(z) := L3
a=0 d(j−1)
0
(za), the internal coset projector Pint,4 := I4 −1
4141T
4 , and
the constant diagonal stiffness matrices K1 := diag(κtI9, κsI3) (ordered by w0̸ = 0 vs. w0 = 0 on
Φ+(2D∗
4): 9 temporal and 3 spatial links) and K2 := diag(κtI6, κsI6) (6 temporal and 6 spatial links
on Φ+(2D4)). The 48 × 48 UV fluctuation operator and 12 × 12 holomorphic Woodbury matrix
are then
H(j)
UV(z; αgf) := H(j−1)(z) + Q†
j(z)KjQj(z) + αgf D(j−1)
0
(z)Pint,4D(j−1)
0
(z)†,
(5)
Mj(z) := K−1
j
+ 1
4
3
X
a=0
Qj(za)

H(j−1)
eff
(za) + d(j−1)
0
(za)d(j−1)
0
(za)†−1
Qj(−za)T .
(6)
Setting κt = κs = 7
2, αgf = 1
2, and probing along the Step-2 spatial strip z2(η) = 1
2(k0 + iηe1)
anchored at k0 = (1
5, 3
10, 2
5, 1
10), Table 2 reports outward-rounded Rump Neumann-series bounds [8]
on ∥M2(z2)−1∥−1
∞and ∥H(2)
UV(z2; 1
2)−1∥−1
∞, the minimum scalar gauge denominator ∆min(z2) :=
min

|d(2)
0 (z2)†M2(z2)−1d(2)
0 (z2)|, minb∈{0,1,2,3} |d(1)
0 (z2 + g(2)
b )†M1(z2 + g(2)
b )−1d(1)
0 (z2 + g(2)
b )|
	
, the
Schur–Woodbury residual SW := maxi,j |(H(2)
eff,Wood −H(2)
eff,Schur)ij|, and the coarse gauge-invariance
residual GI := ∥H(2)
eff,Wood(z2)d(2)
0 (z2)∥∞across all eight strip levels η ∈{0, 1
2, 4
5, 1, 11
10, 6
5, 13
10, 7
5}.


PATH-WEIGHTED SPATIAL-STAPLE OS-RP BLOCKING KERNELS ON D4
7
Table 2 reveals a sharp qualitative crossover on the discrete spatial probe: while the 48 × 48
UV fluctuation coercivity ∥H(2),−1
UV
∥−1
∞of the Champion strictly dominates the Baseline at every
η ∈[0, 7
5] (widening to +23.9% at η = 7
5: 0.06335 vs. 0.05115), the 12 × 12 Woodbury coercivity
∥M−1
2 ∥−1
∞dips slightly below Baseline at intermediate η ∈[4
5, 6
5] before crossing back above Baseline
at η ≥13
10 and achieving a +7.9% advantage at η = 7
5 (0.07180 vs. 0.06653). Throughout the entire
probe sweep, the minimum scalar gauge denominator remains strictly bounded away from zero
(≥0.5812) and both Schur–Woodbury (SW) and coarse gauge-invariance (GI) residuals stay below
10−16.
4. Schur–Woodbury Equivalence, Gauge-Fixing Invariance, and Continuum
Maxwell Speeds
We next prove that the entire path-weighted OS-RP family preserves exact two-step Schur–
Woodbury equivalence, UV gauge-fixing independence, and the continuum isotropic Maxwell dis-
persion relation c2
E = c2
B = 1 on the 3 × 3 physical transverse block.
Theorem 4.1 (Exact Two-Step Schur–Woodbury Equivalence, Gauge-Fixing Independence,
and Continuum Maxwell Limit). For every (αs1, αs2, fdiag,t2, αt1) ∈R4, every stiffness pair
κt, κs > 0, and every complex momentum z ∈C4 where the 48 × 48 UV fluctuation operators
H(j)
UV(z; αgf) (5), the 12 × 12 Woodbury matrices Mj(z) (6), and the scalar gauge denominators
∆j(z) := d(j)
0 (z)†Mj(z)−1d(j)
0 (z) (j = 1, 2) are invertible:
(i) Two-step Schur–Woodbury equivalence and αgf-independence. At each step j ∈{1, 2}, the
48 × 48 Schur complement and the 12 × 12 Sherman–Morrison–Woodbury reduction agree
identically and are strictly independent of αgf > 0:
H(j)
eff (z) := Kj −KjQj(z) H(j)
UV(z; αgf)−1 Q†
j(z)Kj
≡Mj(z)−1 −Mj(z)−1d(j)
0 (z) d(j)
0 (z)†Mj(z)−1
d(j)
0 (z)†Mj(z)−1d(j)
0 (z)
,
(7)
and satisfy exact coarse gauge invariance H(j)
eff (z)d(j)
0 (z) = 0.
(ii) Continuum Maxwell speeds.
As k →0 along any real momentum direction, the 3 × 3
physical transverse block of H(2)
eff (k) (inside the 4-dimensional acoustic subspace orthogonal
to d(2)
0 (k)) converges to the continuum isotropic Maxwell operator with unit electric and
magnetic speeds c2
E = c2
B = 1, independent of (αs1, αs2, fdiag,t2, αt1).
Proof. Part (i).
By exact Laurent gauge equivariance (Theorem 2.1(2)), on every coset a ∈
{0, 1, 2, 3} we have Qj(za)d(j−1)
0
(za) = d(j)
0 (z) (since g(j)
a
· w ∈2πZ for all coarse links w), whence
Qj(z)D(j−1)
0
(z) = 1
2d(j)
0 (z)1T
4 . Consequently, Qj(z)D(j−1)
0
(z)Pint,4 = 0 identically, and similarly
H(j−1)(z)D(j−1)
0
(z) = 0 by fine gauge invariance. Thus the 3-dimensional internal coset pure-gauge
subspace Vint := ran(D(j−1)
0
Pint,4) lies in ker(H(j−1) + Q†
jKjQj) and is orthogonal to ran Q†
j, so
the projected inverse QjH(j)
UV(z; αgf)−1Q†
j is strictly independent of αgf > 0.
Setting αgf = 1
and writing Kfine := H(j−1) + D(j−1)
0
D(j−1)†
0
(block-diagonal with 12 × 12 blocks H(j−1)
eff
(za) +
d(j−1)
0
(za)d(j−1)
0
(za)†), the identity I4 = Pint,4 + 1
4141T
4 yields
Kfine + Q†
jKjQj = H(j)
UV(z; 1) + uu†,
u := 1
2D(j−1)
0
(z)14 ∈C48×1.


8
LLUIS ERIKSSON
Table 3. Outward-rounded certification of Theorem 4.1 across all eight geometries
at κt = κs =
7
2, αgf =
1
2: two-step Schur–Woodbury (SW) and coarse gauge-
invariance (GI) residuals at z2( 9
20) = 1
2(k0 +i 9
20e1) (note Table 2 Row 2 is evaluated
at η = 1
2), spatial (e1) and temporal (e0) coercivity ∥M−1
2 ∥−1
∞at η = 7
5, and small-k
continuum Maxwell speed deviations |c2
E −1| and |c2
B −1| extracted via Richardson
extrapolation at ∥k∥∈{10−2, 5 × 10−3}.
Row
Geometry
SW Err
GI Err
Spatial η = 7
5
Temporal η = 7
5
|c2
E −1|
|c2
B −1|
1
Baseline
≤3.17 × 10−17
≤9.52 × 10−17
≥0.06653
≥0.08885
≤3.22 × 10−10
≤2.26 × 10−10
2
FamA-S1( 1
4 )
≤3.17 × 10−17
≤9.52 × 10−17
≥0.06653
≥0.08885
≤3.22 × 10−10
≤2.26 × 10−10
3
FamA-S2(−1
4 )
≤3.46 × 10−17
≤1.04 × 10−16
≥0.06584
≥0.09469
≤3.22 × 10−10
≤2.95 × 10−10
4
FamA-S2( 1
4 )
≤3.15 × 10−17
≤9.46 × 10−17
≥0.06697
≥0.08604
≤3.22 × 10−10
≤1.82 × 10−10
5
FamA-S2( 1
2 )
≤3.14 × 10−17
≤9.43 × 10−17
≥0.06721
≥0.08702
≤3.22 × 10−10
≤1.65 × 10−10
6
FamB-T2(0)
≤1.72 × 10−17
≤6.55 × 10−17
≥0.02579
≥0.07761
≤6.26 × 10−10
≤5.38 × 10−10
7
FamB-T2(1)
≤2.43 × 10−17
≤8.41 × 10−17
≥0.07176
≥0.10538
≤2.31 × 10−10
≤1.46 × 10−10
8
Champion
≤2.44 × 10−17
≤8.46 × 10−17
≥0.07180
≥0.10845
≤2.31 × 10−10
≤1.19 × 10−10
Writing B := Kfine + Q†
jKjQj = H(j)
UV(z; 1) + uu†, the standard Woodbury identity gives B−1 =
K−1
fine −K−1
fineQ†
jM−1
j
QjK−1
fine, KjQjB−1 = M−1
j
QjK−1
fine, and
Kj −KjQjB−1Q†
jKj =
 K−1
j
+ QjK−1
fineQ†
j
−1 = Mj(z)−1.
Because H(j−1)
eff
(za)d(j−1)
0
(za) = 0 on every coset a ∈{0, 1, 2, 3}, invertibility of Kfine ensures that
each scalar sa(z) := d(j−1)
0
(za)†d(j−1)
0
(za) is nonzero and (K−1
fineu)a =
1
2sa(z)d(j−1)
0
(za). Since 2g(j)
a
·
w ∈2πZ for all fine links w ∈Φ+(Lj−1), we have sa(−z) = sa(z) identically; setting c(z) :=
1
4
P3
a=0 sa(z)−1 (so c(−z) = c(z)) and using Qj(za)d(j−1)
0
(za) = d(j)
0 (z) gives u†K−1
fineu = 1
4
P3
a=0 1 =
1, QjK−1
fineu = c(z) d(j)
0 (z), and u†K−1
fineQ†
j = c(z) d(j)
0 (z)†. Consequently,
KjQjB−1u = c(z) M−1
j
d(j)
0 ,
1 −u†B−1u = 1 −
 1 −c(z)2d(j)†
0
M−1
j
d(j)
0

= c(z)2d(j)†
0
M−1
j
d(j)
0 .
Invertibility of H(j)
UV(z; 1) = B −uu† guarantees 1 −u†B−1u̸ = 0 (hence c(z)̸ = 0), so the Sherman–
Morrison formula (B −uu†)−1 = B−1 + (1 −u†B−1u)−1B−1uu†B−1 cancels c(z)2 identically and
yields (7) and H(j)
eff (z)d(j)
0 (z) = 0.
Part (ii). For real k →0, note that on D4 the 12-dimensional link space splits orthogonally into
the 4-dimensional acoustic subspace Vac = im R0 (containing the 1-dimensional pure-gauge mode
d0(k) = iR0k + O(∥k∥2) and the 3-dimensional physical transverse Maxwell subspace) and the
8-dimensional gapped optical subspace Vopt (H0(0) = 6Popt). Eliminating Vopt by Schur comple-
mentation (equivalently, using midpoint-centered phases eik·(x+r/2) to remove O(k) acoustic–optical
mixing) reduces H0(k) to the exact isotropic continuum Maxwell form c0(∥k∥2I4 −kkT ) + O(∥k∥4)
on the 4-dimensional acoustic subspace, i.e. c0∥k∥2I3 + O(∥k∥4) on the 3-dimensional physical
transverse subspace orthogonal to k, with c2
E = c2
B = 1. At k = 0, every path P ∈Pj(w) satisfies
P
e∈P e = w with P
P wP = 1, giving Qj(0)Rj−1 = Rj. Moreover, path-reversal / central-inversion
symmetry of the path sets ensures that the O(k) derivative of the midpoint-centered blocking sym-
bol vanishes on acoustic modes, so Schur complementation (7) preserves the exact leading O(∥k∥2)
isotropic Maxwell quadratic form on the 3 × 3 physical transverse block up to the overall scale-2
normalization, guaranteeing c2
E = c2
B = 1 independent of (αs1, αs2, fdiag,t2, αt1).
□
Table 3 and Figure 1 expose the clean structural hierarchy across all eight benchmark geometries:
• Exact Step-1 (αs1, αt1)-independence across C4. Rows 1 and 2 agree identically to all digits
because, by Theorem 2.1(2), the linearized Fourier operator Q1(z) is identically independent


PATH-WEIGHTED SPATIAL-STAPLE OS-RP BLOCKING KERNELS ON D4
9
η
∥H(2),−1
UV
∥−1
∞
(a) Spatial Strip H(2)
UV Coercivity
0
0.5
1.0
1.4
0.05
0.15
0.25
Champion (0, 11
20 , 1, 0)
Baseline (0, 0, 2
3 , 0)
+23.9%
at η = 1.4
Geom.
∥M−1
2
∥−1
∞at η = 7
5
(b) Spatial vs. Temporal (η = 1.4)
0.04
0.08
0.11
R1
R2
R3
R4
R5
R6
R7
R8
Spatial (e1)
Temporal (e0)
T2(0)
Champ
Figure 1. Quantitative discrete-probe complex-strip coercivity enhancement across
the path-weighted OS-RP kernel family (Tables 2–3). (a) Spatial strip sweep of
48×48 UV fluctuation coercivity ∥H(2),−1
UV
∥−1
∞from η = 0 to 7
5: Champion (0, 11
20, 1, 0)
strictly beats Baseline at every strip level, widening to +23.9% at η = 1.4. (b) All
eight geometries (R1–R8 matching Table 3) at η = 7
5: removing diagonal temporal
paths (R6, FamB-T2(0)) drops spatial coercivity by −61.2%, whereas minimum-
Frobenius temporal weighting paired with Step-2 spatial staples (R8, Champion)
maximizes both spatial (+7.9%) and temporal (+22.1%) probe coercivity.
of (αs1, αt1) for all z ∈C4 (opposite middle steps of paired 3-step paths cancel on identical
fine lattice edges).
• Temporal diagonal-corner collapse vs. minimum-Frobenius boost. Removing the diagonal
temporal paths entirely (FamB-T2(0), fdiag,t2 = 0, ∥Q2(0)Q1(0)∥2
F = 22) slashes spatial
η = 7
5 coercivity by −61.2% (down to 0.02579) and doubles the O(∥k∥2) finite-momentum
Maxwell discretization error (|c2
E −1| ≤6.26 × 10−10, |c2
B −1| ≤5.38 × 10−10). Conversely,
setting fdiag,t2 = 1 (FamB-T2(1), achieving the exact Frobenius minimum 20) boosts spatial
coercivity to 0.07176 (+7.9%) and temporal coercivity to 0.10538 (+18.6%).
• Synergistic Champion optimum. Combining fdiag,t2 = 1 with Step-2 spatial staples αs2 = 11
20
(Row 8) simultaneously maximizes both spatial (0.07180, +7.9% on M−1
2 ; 0.06335, +23.9%
on H(2),−1
UV
) and temporal (0.10845, +22.1%) strip coercivity at η = 7
5, while cutting |c2
B −1|
nearly in half (1.19 × 10−10 vs. 2.26 × 10−10).
5. Discussion and Reproducibility
Our three theorems establish an exact algebraic and analytic design principle for strictly
reflection-positive Gaussian/Abelian blocking kernels on four-dimensional D4 (with natural path-
ordered extensions to non-Abelian link averages, where (αs1, αt1) also act non-trivially): preserving
x0-slice locality (0/0 temporal-plane crossings) while minimizing the zero-momentum composite
Frobenius norm (∥Q2(0)Q1(0)∥2
F = 20 at fdiag,t2 = 1) and activating transverse spatial-staple cou-
pling (αs2 = 11
20) simultaneously strengthens both spatial (+23.9% on H(2)
UV, +7.9% on M−1
2 ) and
temporal (+22.1% on M−1
2 ) discrete-probe complex-strip coercivity at η = 7
5 without sacrificing
gauge equivariance, Schur–Woodbury equivalence, or the continuum Maxwell limit (while noting
the +55% increase in ∥Qsp
2 ∥ℓ1 for future full-Brillouin-zone studies).
Independent Reproducibility. All 24 numerical rows of Tables 1–3 are generated determin-
istically by a standalone zero-float Python script code/certify ym213.py audited at runtime
via Python’s ast module (0 float literals, 0 float() calls, 0 numpy/scipy/math imports), us-
ing exact fractions.Fraction arithmetic for Table 1 and outward-rounded 30-digit mpmath.iv
Rump Neumann-series enclosures (max qRump ≤9.69 × 10−19) for Tables 2–3.
The accompa-
nying automated test suite tests/test ym213.py passes 4/4 checks verifying the AST audit,


10
LLUIS ERIKSSON
exact algebraic laws, Table 2 dominance margins, and Table 3 Schur–Woodbury/Maxwell bounds.
All core integer and rational identities are independently machine-checked in lean/Core.lean
under Lean 4.36.0 (-DwarningAsError=true,
0 sorry) via five literally zero-axiom theo-
rems:
path counts and shift cards,
spatial staple l1 norm law,
composite frobenius
minimum law, staple gauge equivariance cancellation, and strip unpinning bounds (each
confirmed via #print axioms to depend on zero axioms).
References
[1] Tadeusz Balaban. Propagators and renormalization transformations for lattice gauge theories. I. Communications
in Mathematical Physics, 95:17–40, 1984.
[2] Tadeusz Balaban. Averaging operations for lattice gauge theories. Communications in Mathematical Physics,
98:17–51, 1985.
[3] Tadeusz Balaban. Large field renormalization. II. localization, exponentiation, and bounds for the R operation.
Communications in Mathematical Physics, 122:355–392, 1989.
[4] John H. Conway and Neil J. A. Sloane. Sphere Packings, Lattices and Groups. Springer, 3rd edition, 1999.
[5] Lluis Eriksson. Complex-strip analyticity, exact D4 ℓ1-shell generating function, and two-zone discrete summation-
by-parts Combes–Thomas bounds for QOS, 2026. AIRR Preprint ARR-2026-04NRECNHPF95B96Y.
[6] Lluis Eriksson. Strictly Osterwalder–Schrader reflection-positive two-parameter anisotropic blocking kernel
QOS(κt, κs) on four-dimensional D4, 2026. AIRR Preprint ARR-2026-6MV7WB72BQ88N8AJ.
[7] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Annals of Physics, 110:440–471, 1978.
[8] Siegfried M. Rump. INTLAB — INTerval LABoratory. In Tibor Csendes, editor, Developments in Reliable Com-
puting, pages 77–104. Kluwer Academic Publishers, 1999.

