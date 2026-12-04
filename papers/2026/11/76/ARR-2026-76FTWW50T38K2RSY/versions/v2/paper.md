# Exact Distributional Envelopes, Continuum Quadratic Moment Duality, Scarf Curvature Bounds, and a 37-Site U.S. Census of Wind-Turbine Ranking Reversals

Exact Distributional Envelopes, Continuum Quadratic
Moment Duality, Scarf Curvature Bounds, and a
37-Site U.S. Census of Wind-Turbine Ranking
Reversals
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Version 2 (substantive upgrade of ARR-2026-76FTWW50T38K2RSY v1)
Abstract
When screening wind turbines from coarse wind-speed summaries, replacing an hourly wind
distribution V by within-bin mean wind speeds can invert the predicted mean-power ranking
of two equally rated turbines. Version 1 of this record (ARR-2026-76FTWW50T38K2RSY v1) ob-
served 19/395 equal-rating reversals under a 4-mean summary on a single northern North Dakota
site and veriﬁed one focal 1.5 MW pair (Fuhrlander FL 1500_70 vs. GE 1.5sle) on a sec-
ond Minnesota site. This version 2 upgrades v1 into a general mathematical, moment-duality,
and nationwide empirical theory backed by 23 standalone Mathlib-free Lean 4.36.0 theorems
(-DwarningAsError=true, zero sorry, zero native_decide, zero custom axioms) and an AST-
audited zero-ﬂoat stdlib veriﬁer (ZERO_FLOAT_AST_CLEAN, 24/24 live red-team rejections):
1. Hinge-basis stop-loss recovery, convex-order monotonicity, and sharp Scarf–
Gallego–Moon curvature bounds (Theorem 1): Every piecewise-linear diﬀerential
power curve D = PA −PB decomposes exactly into call-option hinges (v −kj)+, yield-
ing exact ﬁnite-moment recovery of E[D(V )], convex-order monotonicity, Edmundson–
Madansky support bounds, and a sharp second-moment Scarf–Gallego–Moon inequality
0 ≤E[(V −k)+] −(µ −k)+ ≤1
2(
√
σ2 + (µ −k)2 −|µ −k|) (proved via weighted Cauchy–
Schwarz with constructive general asymmetric 2-point attainment).
2. Richter–Rogosinski envelopes, knot-aligned zero-error reﬁnement, and con-
tinuum quadratic moment duality (Theorem 2):
We establish sharp 2-point
support-only hulls, necessary and suﬃcient distributional reversal immunity, aggregate
mixture partition-reﬁnement contraction, one-sided curvature-sign Jensen immunity, exact
zero-error knot-aligned partitioning, and a complete three-case continuum Borel-measure
quadratic polynomial dominance criterion certiﬁed purely via endpoints and discriminants
4AC −B2 ≥0.
3. Continuum
variance-dual
falsiﬁcation
of
4-mean
plug-in
estimates
(The-
orem
3(1)–(2)):
On North Dakota and Minnesota,
exact continuum quadratic
duals for FL 1500_70 minus GE 1.5sle shrink the support-only hulls by 35.09%
(ND: [−48.99, +19.62] →[−31.49, +13.05] kW) and 38.32% (MN: [−47.30, +18.29] →
[−30.23, +10.23] kW), matched by exact-Q 3-point primal witnesses to < 0.01 kW. The
continuum upper bounds strictly falsify the 4-mean plug-in estimates (+16.97 > +13.05 kW
on ND; +15.05 > +10.23 kW on MN) over all Borel laws with matching bin means and
variances, while 0 ∈[−31.4890, +13.0369] kW proves bin variances still cannot certify the
winner.
4. 37-site U.S. SAM census (324,120 hours) and K-bin phase transition (Theo-
rem 3(3)–(4)): Auditing all 37 oﬃcial NREL SAM 80 m U.S. sites reveals reversals at
37/37 sites (779/15,788 = 4.93% of pairs, up to 7.34% in MI and 7.18% in WY), with FL
1500_70 vs. GE 1.5sle reversing on 29/37 sites (78.38%). On ND, even K = 32 quantile
1
AIRR.SCIENCE  ·  ARR-2026-76FTWW50T38K2RSY v2  [Wind Power]  4 Dec 2026


bins leave 6/395 (1.52%) reversals, whereas knot-aligned partitioning achieves exact 0 kW
error.
1
Introduction and Advances over Version 1
Preliminary wind-turbine selection often relies on binned or clustered wind-speed summaries rather
than full 8,760-hour time series [1, 2, 4]. While energy discretization bias is well known, ranking
reversals—where replacing hourly wind speeds inside each bin by the exact bin mean ﬂips the
predicted winner between two equally rated turbines—pose a sharper decision hazard because bias
cannot be dismissed as a uniform scaling factor.
Version 1 of this record (ARR-2026-76FTWW50T38K2RSY v1 [8]) demonstrated 19/395 equal-rating
reversals under a 4-center speed partition on a single northern North Dakota NREL System Advisor
Model (SAM) ﬁle [3] and conﬁrmed that one selected 1.5 MW pair (Fuhrlander FL 1500_70 vs.
GE 1.5sle) also reversed on a southwestern Minnesota ﬁle. However, v1 was a two-page empirical
note without ﬁgures, without formal theorems or machine-checked proofs, without second-moment
(variance-constrained) analysis, without multi-site U.S. generalization beyond 1–2 sites, without
K-bin reﬁnement analysis, and without zero-ﬂoat or adversarial veriﬁcation.
This version 2 resolves all of those limitations. It develops a complete algebraic and moment-
duality theory of piecewise-linear ranking reversals, proves 23 standalone Mathlib-free Lean 4.36.0
theorems, certiﬁes continuum Borel-measure quadratic duals and 3-point exact-Q primal witnesses,
and executes an exact rational census across all 37 oﬃcial NREL SAM 80 m U.S. wind resource
ﬁles (324,120 hourly observations, 15,788 equal-rating pairwise comparisons), archived in the public
MIT repository:
https://github.com/lluiseriksson/wind-turbine-reversal-bounds-v2.
2
Mathematical Theory: Hinge Recovery, Scarf Bounds, and Con-
tinuum Duality
Let PA, PB : [vmin, vmax] →R≥0 be continuous piecewise-linear turbine power curves and let D(v) :=
PA(v) −PB(v) denote their diﬀerential curve on the merged sorted knot grid k0 < k1 < · · · < km
covering [vmin, vmax]. Write segment slopes sj := (D(kj+1) −D(kj))/(kj+1 −kj) (0 ≤j < m) and
interior slope jumps (discrete curvature) δj := sj −sj−1 (1 ≤j < m). For any real number x, write
x+ := max(x, 0).
Theorem 1 (Hinge-Basis Stop-Loss Recovery, Convex Order, and Sharp Scarf–Gallego–Moon
Bounds). For every random wind speed V supported on [k0, km] with mean µ = E[V ] and vari-
ance σ2 = Var(V ):
1. Exact stop-loss / hinge-basis recovery:
E[D(V )] = D(k0) + s0(µ −k0) +
m−1
∑
j=1
δj E
[(V −kj)+
].
(1)
Consequently, the plug-in error equals E[D(V )] −D(µ) = ∑m−1
j=1 δj
(E[(V −kj)+] −(µ −kj)+
),
and |E[D(V )] −D(µ)| ≤∑m−1
j=1 |δj| Ej where Ej := E[(V −kj)+] −(µ −kj)+ ≥0 (Lean 4 T1,
T2, T7a, T7b).
2. Convex-order monotonicity: If V1, V2 have equal mean and satisfy E[(V1−kj)+] ≤E[(V2−
kj)+] at every interior knot, and D is convex (δj ≥0), then E[D(V1)] ≤E[D(V2)] (Lean 4
T3).
3. Sharp Edmundson–Madansky support bound: If V ∈[l, h] with l < h and k ∈[l, h],
then
(µ −k)+ ≤E
[(V −k)+
] ≤µ −l
h −l(h −k),
(2)
2


with both sides strictly sharp (attained by the point mass at µ and the 2-point law on {l, h};
Lean 4 T2, T4).
4. Sharp Scarf–Gallego–Moon second-moment bound: For every knot k ∈R, the hinge
Jensen excess Ek = E[(V −k)+] −(µ −k)+ ≥0 satisﬁes the polynomial inequality
4E2
k + 4|µ −k|Ek ≤σ2 ⇐⇒0 ≤Ek ≤
√
σ2 + (µ −k)2 −|µ −k|
2
,
(3)
which in particular implies Ek ≤σ/2. For every (µ, σ2) with d :=
√
σ2 + (µ −k)2 > 0, exact
equality in (3) (over unconstrained support R) is attained by the general asymmetric 2-point
law placing masses 1
2
(1 −µ−k
d
) at k −d and 1
2
(1 + µ−k
d
) at k + d (reducing to symmetric 1
2, 1
2
mass when µ = k; mechanized over exact integer-weighted distributions with arbitrary signed
oﬀset δ ∈[−d, d] in Lean 4 T0, T5, T6).
Proof. Part (1) holds pointwise because both sides agree at k0 and share identical slopes s0+∑
kj<v δj
between consecutive knots; taking expectations yields (1). Part (2) follows by summing δj ≥0 times
the knotwise stop-loss inequalities. Part (3) follows from (h −l)(v −k)+ ≤(h −k)(v −l) on [l, h]
(since (h −k)(v −l) −(h −l)(v −k) = (h −v)(k −l) ≥0 for v ≥k).
For part (4), using
2(v−k)+ = (v−k)+|v−k| gives 2Ek +|µ−k| = E[|V −k|]; squaring and applying Cauchy–Schwarz
yields (2Ek +|µ−k|)2 ≤E[(V −k)2] = σ2+(µ−k)2, which simpliﬁes algebraically to (3) (formalized
over exact integer-weighted discrete measures in Lean 4 T0, T5, T6).
Remark 1 (Multi-Knot Cancellation vs. Convexity). Summing |δj|Ej across all knots yields a closed-
form variance-only error bound that is sharp for single-hinge or purely convex/concave D, but
conservative when adjacent knots have alternating curvature signs (δj positive then negative), as
occurs on FL 1500_70 minus GE 1.5sle (where ±374 kW exceeds the support-only hull). Capturing
cancellation across alternating knots requires coupling all knots simultaneously via the continuum
quadratic moment dual of Theorem 2(4).
Theorem 2 (Richter–Rogosinski Envelopes, Knot-Aligned Reﬁnement, and Continuum Quadratic
Moment Duality). Let a K-bin partition assign weights wg > 0 (∑K
g=1 wg = 1), bin supports [ag, bg],
means µg, and second moments m2,g = µ2
g + σ2
g.
1. Sharp support-only Richter–Rogosinski hull & iﬀimmunity: On each bin g, let
Vg := {ag, bg, µg} ∪({kj} ∩(ag, bg)). The exact sharp range of E[D(V )] over all Borel laws
matching (wg, [ag, bg], µg) is [∆hull, ∆hull] =
[∑
g wg ˇDg(µg), ∑
g wg ˆDg(µg)
], where ˇDg(µg) and
ˆDg(µg) are the minimum and maximum over the 1-point candidate D(µg) together with all
strict 2-point chords (h−µg)D(l)+(µg−l)D(h)
h−l
for l < µg < h in Vg, attained by ≤2-point atomic
measures per bin.
Strict positivity (E[D(V )] > 0) is certiﬁed across the ambiguity set iﬀ
∆hull > 0, and a downward reversal is achievable iﬀ∆hull < 0 (discrete 2-point expectation
realizability and interval sign-immunity logic are mechanized in Lean 4 T9–T10).
2. Reﬁnement contraction and curvature-sign one-sidedness: Splitting any parent bin
[a, b] at c ∈[a, b] places every mixture of sub-bin laws inside the parent ambiguity set (P(Π′) ⊆
P(Π)), so the aggregate reﬁned envelope contracts monotonically inside the parent bounds
(∆hull(Π) ≤∆hull(Π′) ≤∆hull(Π′) ≤∆hull(Π); discrete mixture-inclusion contraction is proved
in Lean 4 T12). If D has constant curvature sign on bin g, then ˇDg(µg) = D(µg) when convex
(δj ≥0) and ˆDg(µg) = D(µg) when concave (δj ≤0), eliminating one-sided reversals (Lean 4
T11).
3. Exact zero-error knot-aligned partition: If no interior knot kj lies in the open interior
(ag, bg) of any bin g, then D is aﬃne on every bin and ∑
g wgD(µg) = E[D(V )] with identically
zero error and zero ranking reversals for every wind distribution (Lean 4 T8).
4. Continuum Borel-measure quadratic moment duality: Suppose for each bin g there
exist (λ+
0,g, λ+
1,g, λ+
2,g) ∈Q3 such that q+
g (v) := λ+
0,g + λ+
1,gv + λ+
2,gv2 ≥D(v) for all v ∈
3


[ag, bg], and similarly q−
g (v) ≤D(v).
Then for every Borel probability measure matching
(wg, [ag, bg], µg, m2,g),
K
∑
g=1
wg
(λ−
0,g + λ−
1,gµg + λ−
2,gm2,g
) ≤E[D(V )] ≤
K
∑
g=1
wg
(λ+
0,g + λ+
1,gµg + λ+
2,gm2,g
).
(4)
On each aﬃne segment [u0, u1] of D, f(v) := Av2 + Bv + C ≥0 holds on the entire real
interval [u0, u1] iﬀf(u0) ≥0, f(u1) ≥0, and—whenever A > 0 and u0 < −B/(2A) < u1—
the discriminant satisﬁes 4AC −B2 ≥0 (all three algebraic dominance cases—A > 0 interior
vertex, A ≤0 concave, and A > 0 exterior vertex—plus discrete moment-duality soundness
are mechanized in Lean 4 T13a–T13c, T14).
Proof. Parts (1)–(3) follow from Theorem 1 and Carathéodory’s theorem on the piecewise-linear
graph {(v, D(v)) : v ∈[ag, bg]} (with the discrete algebraic core mechanized in Lean 4 T8–T12).
For part (4), integrating q−
g (V ) ≤D(V ) ≤q+
g (V ) against any Borel probability measure on [ag, bg]
gives (4) (discrete counterpart in Lean 4 T14). Continuum nonnegativity of f(v) = Av2 + Bv + C
on [u0, u1] follows algebraically from 4Af(v) = (2Av + B)2 + (4AC −B2) ≥0 when A > 0 and
4AC −B2 ≥0 (Lean 4 T13a), from (u1 −u0)f(v) = (u1 −v)f(u0) + (v −u0)f(u1) + (−A)(u1 −
u0)(v −u0)(u1 −v) ≥0 when A ≤0 (Lean 4 T13b), and from the exterior-vertex monotonicity
identities f(v)−f(u0) = (v −u0)(A(v −u0)+2Au0 +B) ≥0 (for 2Au0 +B ≥0) and f(v)−f(u1) =
(u1 −v)(A(u1 −v) −(2Au1 + B)) ≥0 (for 2Au1 + B ≤0) when A > 0 (Lean 4 T13c).
3
Theorem 3: Exact-Q 37-Site U.S. Census and Continuum Dual
Veriﬁcation
We apply Theorems 1–2 to the pinned NREL SAM turbine library (Wind_Turbines.csv, 1–5 MW
turbines) and all 37 oﬃcial 80 m U.S. wind resource ﬁles at SAM commit 784177b6 [3] (archived
in sam_us_sites_80m.json, 37 × 8,760 = 324,120 hourly wind speeds). Following v1, the baseline
4-bin rule assigns each hour to the nearest of {2.99, 3.18, 6.25, 10.12} m/s (ties to ﬁrst), evaluates
each curve at the realized bin means, and counts a ranking reversal whenever exact and binned gaps
have strictly opposite signs with both margins exceeding 10−7 kW.
Theorem 3 (Complete Exact-Q Empirical Census and Continuum Dual Audit). Veriﬁed exclusively
in exact rational arithmetic by verify_wind_v2.py (ZERO_FLOAT_AST_CLEAN):
1. Exact hinge recovery and knot-aligned zero error: For Fuhrlander FL 1500_70 minus
GE 1.5sle (45 nonzero interior slope jumps), the exact hourly gap is −13.357211 kW on North
Dakota (4-mean plug-in +16.970586 kW; 19/395 reversals) and −13.240799 kW on Minnesota
(4-mean plug-in +15.046625 kW; 17/445 reversals; Lean 4 T15). Both (1) and knot-aligned
binning (97 non-empty bins on ND, 79 on MN) recover the hourly gap with exact rational
error 0 kW.
2. Continuum quadratic moment duality falsiﬁes the 4-mean plug-in while proving
persistent sign ambiguity (Table 1, Figure 1):
• On North Dakota, the support-only Richter–Rogosinski hull is [−48.9859, +19.6240] kW
(width 68.6100 kW). Adding exact within-bin variances shrinks the certiﬁed continuum
Borel-measure interval by 35.09% to [−31.4895, +13.0462] kW (width 44.5357 kW),
bracketed by exact-Q 3-point primal measures at −31.4890 kW (duality gap 0.0005 kW)
and +13.0370 kW (gap 0.0092 kW).
• On Minnesota, the support-only hull [−47.2954, +18.2943] kW (width 65.5897 kW)
shrinks by 38.32% to the continuum dual [−30.2279, +10.2307] kW (width 40.4586 kW),
bracketed by 3-point primal witnesses at −30.2279 kW (duality gap 0.000040 kW) and
+10.2226 kW (gap 0.0081 kW).
4


Table 1: Exact-Q identiﬁcation intervals (kW) for Fuhrlander FL 1500_70 minus GE 1.5sle on
North Dakota and Minnesota, comparing support-only Richter–Rogosinski hulls against continuum
Borel-measure quadratic duals and 3-point primal witnesses.
Site
Exact
4-Mean
Support Hull
Var. Dual
3-Pt Primal
Shrink
Falsiﬁed?
ND Flat −13.3572 +16.9706 [−48.9859, +19.6240] [−31.4895, +13.0462] [−31.4890, +13.0370] 35.09% Yes (−3.92)
MN Flat −13.2408 +15.0466 [−47.2954, +18.2943] [−30.2279, +10.2307] [−30.2279, +10.2226] 38.32% Yes (−4.82)
Table 2: Representative slice of the complete 37-site U.S. NREL SAM 80 m exact-Q census (324,120
hourly speeds; 37/37 sites reverse; 779/15,788 = 4.93% overall; FL 1500_70 vs. GE 1.5sle reverses
on 29/37 = 78.38% sites).
NREL SAM 80 m Site
Mean (m/s)
Curves
Pairs
Reversals (Rate)
FL vs. GE?
WY Southern-Flat Lands (max count)
10.1809
107
432
31 (7.18%)
Yes
MI Western-Lake (max rate)
8.5161
103
395
29 (7.34%)
Yes
OR Northwestern-Ocean
8.5668
103
395
28 (7.09%)
Yes
MA Southeastern-Ocean
9.0732
103
395
27 (6.84%)
Yes
MT Northwestern-Flat Lands
7.8504
107
432
27 (6.25%)
Yes
ND Northern-Flat Lands (v1 screen)
8.4010
103
395
19 (4.81%)
Yes
MN Southwestern-Flat Lands (v1 check)
8.3933
108
445
17 (3.82%)
Yes
TX Southeastern-Flat Lands
7.3761
110
462
14 (3.03%)
No
ME Northern-Flat Lands
6.7519
110
462
10 (2.16%)
No
FL Southern-Flat Lands (min)
5.6597
108
445
6 (1.35%)
No
All 37 U.S. Sites Combined
5.66–10.18
103–110 15,788
779 (4.93%)
29/37 (78.38%)
On both sites, the continuum upper bound lies strictly below the 4-mean plug-in estimate (by
3.9244 kW on ND and 4.8159 kW on MN), proving over all Borel probability measures that
the plug-in estimate is mathematically impossible given bin variances—yet 0 ∈(∆prim, ∆prim)
proves constructively that mean, variance, and support still cannot certify the winning turbine
(Lean 4 T16–T18).
3. Nationwide 37-site U.S. census (Table 2, Figure 2(a)): Every single one of the 37
oﬃcial NREL SAM 80 m U.S. sites exhibits 4-mean reversals (37/37 sites): 779/15,788 =
4.93% of equal-rating pairwise comparisons reverse (Lean 4 T19), ranging from 1.35% (6/445,
southern Florida, ¯v = 5.66 m/s) to 7.34% (29/395, western Lake Michigan, ¯v = 8.52 m/s)
and 7.18% (31/432, southern Wyoming, ¯v = 10.18 m/s). The focal 1.5 MW pair FL 1500_70
vs. GE 1.5sle is eligible on all 37 sites and reverses on 29/37 sites (78.38%): all 8 agreeing
sites have annual mean ¯v ≤7.38 m/s (necessary within this 37-site set, alongside 5 lower-
mean reversing sites in [6.78, 7.38] m/s). Exact rational tie-breaking also catches a ﬂoat64
rounding ﬂip in naive NumPy evaluation at v = 8.185 m/s on TX South-Ocean (779 exact
reversals vs. 780 in ﬂoat64).
4. K-bin equal-size quantile phase transition (Table 3, Figure 2(b)): Replacing the
Winnipeg 4-center clustering with K equal-size rank quantile bins immediately restores the
correct sign for FL 1500_70 vs. GE 1.5sle at K = 4 (ND: −18.24 kW; MN: −16.99 kW).
Across all equal-rating pairs, Minnesota reaches 0/445 (0.00%) reversals for all K ≥12,
whereas North Dakota retains 6/395 (1.52%) reversals even at K = 32 due to high-speed
cut-out cliﬀs inside the top quantile bin—contrasting sharply with the exact 0 kW error of
knot-aligned binning (Theorem 2(3)).
4
Formal Veriﬁcation, Zero-Float Audit, and Reproducibility
Every theorem and empirical certiﬁcate is independently veriﬁed across three deterministic layers
with an explicit trust boundary:
1. Standalone
Lean
4.36.0
Formalization
(23
Public
Theorems):
The module
5


0
5
10
15
20
80 m wind speed v (m/s)
−100
−50
0
50
100
Differential power D(v) (kW)
(a) Differential Power Curve & Bin 3 Continuum Duals
D(v) = PFL 1500_70(v) −PGE 1.5sle(v)
Bin 3 continuum upper dual q +
3 (v) ≥D(v)
Bin 3 continuum lower dual q −
3 (v) ≤D(v)
−50
−40
−30
−20
−10
0
10
20
Mean power gap [PFL −PGE] (kW)
North Dakota
(ND Flat Lands)
Minnesota
(MN Flat Lands)
Plug-in (+16.97 kW)
outside variance dual
(UB = +13.05 kW!)
(b) Exact Identification Intervals & Plug-In Falsification
Support-only Richter–Rogosinski hull
Continuum 2nd-moment dual (−35%/−38% width)
Exact hourly gap (favors GE 1.5sle)
4-mean plug-in (FALSIFIED by variance dual!)
Figure 1:
(a) Diﬀerential power curve D(v) = PFL 1500_70(v) −PGE 1.5sle(v) (displayed on
[0, 24.5] m/s; D(v) = 0 identically for v ≥17.75 m/s) with the four ND bins shaded (black
dots at bin means) and the certiﬁed continuum quadratic upper and lower dual polynomials
q+
3 (v) ≥D(v) ≥q−
3 (v) certiﬁed across the full Bin 3 support [8.187, 28.365] m/s. (b) Comparison
of support-only Richter–Rogosinski hulls, continuum 2nd-moment duals (35.09%/38.32% narrower),
exact hourly gaps, and 4-mean plug-in estimates strictly falsiﬁed by the continuum variance duals.
Table 3: Exact-Q K-bin equal-size quantile phase transition on ND (395 pairs) and MN (445 pairs)
vs. Winnipeg 4-center clustering and knot-aligned partitioning.
Metric
Win-4
K = 1
K = 2
K = 4
K = 6
K = 8
K = 12
K = 16
K = 24
K = 32
ND reversals (/395)
19
18
24
15
5
8
6
5
6
6
ND FL−GE (kW; exact −13.36)
+16.97
−73.37
+21.68
−18.24
−9.69
−13.45
−14.84
−13.67
−13.10
−13.48
MN reversals (/445)
17
23
21
10
1
6
0
0
0
0
MN FL−GE (kW; exact −13.24)
+15.05
−73.15
+21.80
−16.99
−9.75
−14.31
−14.75
−13.31
−13.24
−13.04
WindTurbineReversalV2.lean compiles without Mathlib under -DwarningAsError=true
with 0 sorry, 0 native_decide, and 0 custom axioms (audited by AuditAxioms.lean,
Table 4).
Five theorems depend on zero axioms and eighteen use only standard core
axioms (propext, Classical.choice, Quot.sound). Theorems T0–T14 formalize weighted
Cauchy–Schwarz, hinge-basis recovery, convex-order monotonicity, Edmundson–Madansky
and Scarf–Gallego–Moon bounds (with general asymmetric 2-point attainment), knot-aligned
zero error, discrete 2-point expectation realizability, interval sign-immunity logic, one-sided
curvature-sign Jensen, aggregate discrete mixture-inclusion reﬁnement contraction, and all
three quadratic dominance cases (T13a: interior-vertex A > 0; T13b: concave A ≤0; T13c:
exterior-vertex A > 0, exhausting all 410/410 dual segments) over integer-weighted discrete
measures. Python-to-Lean trust boundary: raw SAM CSV/SRW/JSON parsing, 37-site pair-
wise enumeration, all 410 segment-by-segment quadratic dominance checks (10 interior-vertex
A > 0, 165 exterior-vertex A > 0, 235 concave A ≤0), and 3-point Vandermonde primal
veriﬁcation are executed by the AST-audited zero-ﬂoat Python veriﬁer, which exports 16
exact rational summaries (Q literals); Lean theorems T15–T19 then machine-check all derived
brackets, plug-in falsiﬁcation gaps, shrinkage bounds, and census proportions with zero
axioms via decide.
2. AST-Audited Stdlib Zero-Float Veriﬁer and 24/24 Red-Team Battery: The veriﬁer
verify_wind_v2.py passes its own AST audit (ZERO_FLOAT_AST_CLEAN, 0 violations: no
float literals, no ast.Div, no negative-exponent ast.Pow, no pow()/float()/round(), and
no external numerical libraries). Pinning all ﬁve data ﬁles by SHA-256, it veriﬁes all 324,120
6


6
7
8
9
10
Site annual mean 80 m wind speed (m/s)
1
2
3
4
5
6
7
8
Equal-rating pairwise reversal rate (%)
FL Flat (1.35%)
MI Lake (7.34%)
ND (4.81%)
WY Flat
(7.18%)
(a) 37-Site U.S. SAM Census (324,120 Hours, 779/15,788)
FL 1500_70 vs GE 1.5sle reverses (29/37 sites, 78.4%)
FL 1500_70 vs GE 1.5sle agrees (8/37 sites, 21.6%)
1
4
8
12
16
24
32
Number of wind-speed bins K
0
1
2
3
4
5
6
Equal-rating pairwise reversal rate (%)
(b) K-Bin Quantile Phase Transition vs. Knot Alignment
ND equal-size quantile bins (1.52% persists at K = 32)
MN equal-size quantile bins (0.00% for K ≥12)
Knot-aligned partition (Theorem 2(3): 0.00% exact!)
Winnipeg 4-center clustering on ND (4.81%, 19/395)
Figure 2: (a) Complete 37-site U.S. NREL SAM 80 m census (324,120 hourly wind speeds, 15,788
equal-rating pairs): every site exhibits reversals (1.35%–7.34%), and FL 1500_70 vs. GE 1.5sle
reverses on 29/37 sites (78.38%, red circles) across moderate-to-high wind regimes.
(b) K-bin
equal-size quantile reversal phase transition: MN reaches 0.00% at K ≥12, whereas ND retains
1.52% even at K = 32, compared against exact 0.00% knot-aligned partitioning.
hourly speeds, all 15,788 equal-rating pairs, exact 0 kW hinge recovery and knot-aligned error,
all 16 continuum quadratic dual polynomials across all 410 aﬃne segments of D, all 16 exact-
Q 3-point primal witnesses, all K-bin sweeps, and rejects 24/24 live adversarial attacks
(hash tampering, dual polynomial shift/curvature corruption, primal moment/support/weight
tampering, claim-gate falsiﬁcation, and AST ﬂoat smuggling).
3. Automated
Test
Suite
and
Cryptographic
Manifest:
Running pytest -v on
test_wind_v2.py passes 4/4 tests. All 8 core artifacts are cryptographically bound (Table 5)
to:
master_sha256 = 15ac1dadf19667e1599546c412bfdca6ee6d145598f33cfe720edca0a04a317d
5
Discussion, Scope Boundaries, and Licensing
Two operational insights follow directly for wind-resource assessment and turbine screening: (i)
reporting within-bin wind variances alongside means is valuable—it cuts worst-case distributional
uncertainty by 35%–38% and immediately falsiﬁes impossible plug-in scores—yet still fails to certify
rankings whenever diﬀerential curvature changes sign inside broad bins; and (ii) aligning bins to
curve knots (or publishing the ﬁnite vector of knot excesses E[(V −kj)+]) eliminates ranking reversals
completely with exact zero discretization error.
We retain three strict epistemic boundaries: (i) all comparisons evaluate single-turbine common-
inﬂow predictions from manufacturer power tables rather than measured generation, wakes, air-
density corrections, availability, or farm layouts; (ii) the 37 SAM ﬁles are representative U.S. mod-
eling years rather than a probabilistic sample of global wind sites; and (iii) turbine procurement
depends on hub-height feasibility, capital/O&M costs, and curve uncertainty beyond mean predicted
power.
AI-Assistance Disclosure and Licensing. Mathematical formulation, moment-duality optimiza-
tion, exact-Q archival veriﬁcation, Lean 4 formalization, plotting, and manuscript drafting were
assisted by Google Antigravity AI agents, with every theorem and empirical quantity veriﬁed by
7


Table 4: Catalog of all 23 machine-checked public theorems in WindTurbineReversalV2.lean
(Lean 4.36.0, -DwarningAsError=true, audited by AuditAxioms.lean).
Ref Lean 4 Identiﬁer
Certiﬁed Mathematical Content
T0 weighted_cauchy_schwarz
Weighted
discrete
Cauchy–Schwarz
(∑
wixi)2
≤
W ∑
wix2
i
T1 hinge_expectation_recovery
Exact hinge-basis / stop-loss expectation recovery identity
T2 hinge_jensen_lower
Exact Jensen lower bound (E[V ] −k)+ ≤E[(V −k)+]
T3 convex_order_monotonicity
Stop-loss / convex-order monotonicity for convex D
T4 edmundson_madansky_hinge_upper
Sharp Edmundson–Madansky support-only call-option up-
per bound
T5 scarf_second_moment_hinge_bound
Exact Scarf–Gallego–Moon inequality 4E2
k +4|µ−k|Ek ≤σ2
T6 scarf_bound_sharp_attained
General asymmetric 2-point attainment on {k −d, k + d}
(δ ∈[−d, d])
T7a plugin_error_hinge_decomposition
Exact signed curvature-weighted hinge error decomposition
T7b plugin_error_abs_curvature_bound
Absolute plug-in error bounded by ∑
|δj|Ej
T8 knot_aligned_bin_zero_error
Identically zero plug-in error when no interior knot splits bin
T9 two_point_chord_exact
Exact 2-point discrete expectation & chord realizability on
wSum
T10 reversal_immunity_iff
Necessary & suﬃcient interval sign-immunity logic
T11 curvature_sign_one_sided_jensen
One-sided Jensen bounds for purely convex or concave bins
T12 partition_refinement_envelope_contraction Aggregate discrete mixture-inclusion contraction P(Π′) ⊆
P(Π)
T13a quad_nonneg_via_discriminant
Continuum nonnegativity for A > 0 via 4AC −B2 ≥0
T13b quad_nonneg_concave_on_interval
Continuum nonnegativity on [u0, u1] for A ≤0 via endpoints
T13c quad_nonneg_convex_exterior_vertex
Continuum nonnegativity on [u0, u1] for A > 0 exterior ver-
tex
T14 quadratic_moment_duality_sound
Soundness
of
upper/lower
quadratic
dual
bounds
on
(W, M, M2)
T15 sam_nd_mn_exact_reversal_brackets
Exact 2-decimal brackets for ND & MN sign reversals (0
axioms)
T16 sam_richter_rogosinski_hulls
Exact ND & MN support-only hull brackets containing 0 (0
axioms)
T17 sam_continuum_variance_falsifies_plugin
Continuum duals falsify plug-in (> 3.92, > 4.81 kW) & gap
< 0.01 kW
T18 sam_variance_envelope_shrinkage
Certiﬁed envelope shrinkage > 35% (ND) and > 38% (MN)
(0 axioms)
T19 sam_37site_census_proportions
324,120 h, 779/15,788 ∈(4.93, 4.94)%, 29/37 > 78.3% (0
axioms)
deterministic machine checkers (Lean 4.36.0 and AST-audited zero-ﬂoat Python). This manuscript
is released under CC-BY-4.0, metadata and derived JSON certiﬁcates/archives under CC0-1.0, and
Lean 4 / Python code under the MIT License (AIRR-FOUNDER-1.0). Raw NREL SAM ﬁles retain
their upstream open-source terms.
References
[1] M. S. H. Lipu et al., Practices and Considerations in Wind Data Processing for Accurate and
Eﬃcient Wind Farm Energy Calculation, Energies 18, 3402 (2025), doi:10.3390/en18133402.
[2] M. LoCascio et al., FLOWERS AEP: An Analytical Model for Wind Farm Layout Optimization,
Wind Energy 25, 1299–1317 (2022), doi:10.1002/we.2954.
[3] National Renewable Energy Laboratory, System Advisor Model (SAM) Turbine Library and
Hourly Wind Resources, GitHub commit 784177b6, https://github.com/NatLabRockies/
SAM/tree/784177b634fa1475fda6672b70595e087a238aea/deploy.
[4] A. Zaidi, A surrogate-assisted reinforcement learning framework for layout optimization and
economic assessment of dense urban vertical-axis wind turbine arrays, Wind Engineering (2026),
doi:10.1177/0309524X261506803.
[5] H. Scarf, A min-max solution of an inventory problem, in Studies in the Mathematical Theory
of Inventory and Production, Stanford Univ. Press (1958), pp. 201–209.
8


Table 5:
Cryptographic SHA-256 manifest of all 8 veriﬁed artifacts in https://github.com/
lluiseriksson/wind-turbine-reversal-bounds-v2.
Artifact Path
SHA-256 Digest
lean/WindTurbineReversalV2.lean
83d610d53d168f52b1d1af5a1cecf4a958de3bb7556598e0f667f63824958412
lean/AuditAxioms.lean
07a8db76c0ef5de06a7a370e2b6f54f994b90aecdbb49071579408967866a8e0
scripts/verify_wind_v2.py
bdfe648c6fcdbdf588ad71ee374769134a4426b7210ad78b3614223879ed3880
data/Wind_Turbines.csv
dcfbf9149a82dce3eaa1de07002ede19c73e4eea31456109eceacaf27fc0b2c1
data/ND_Northern-Flat_Lands.srw
60c816a70089a5d20e4a50cd380f74b5e701630babb4e73132a5ccb829b57819
data/MN_Southwestern-Flat_Lands.srw
d5c0cefc5942f6c3a5d83986d6410d9b37b56d4be0cc2d078b66bd69b0382ce0
data/sam_us_sites_80m.json
9a2fd3c8a72209307d8b291043bf0bf6120593d99b4c29aa6a4f66c69e087067
data/quadratic_moment_certificates.json
dfcfcec340514aaaa5dd20d952c7b53ddbaa31e990f9e8cb65dbbb52df49cfbb
[6] G. Gallego and I. Moon, The distribution free newsboy problem: review and extensions, Journal
of the Operational Research Society 44(8), 825–834 (1993).
[7] H. P. Edmundson, Bounds on the Expectation of a Convex Function of a Random Variable,
RAND Paper P-982 (1956); A. Madansky, Bounds on the expectation of a convex function of a
multivariate random variable, Annals of Mathematical Statistics 30(3), 743–746 (1959); W. W.
Rogosinski, Moments of non-negative mass, Proc. R. Soc. Lond. A 245, 1–27 (1958).
[8] L.
Eriksson,
When
four
mean
wind
speeds
reverse
a
turbine
choice,
AIRR
Work-
ing
Paper
ARR-2026-76FTWW50T38K2RSY
v1
(2026),
https://airr.science/papers/
ARR-2026-76FTWW50T38K2RSY/versions/v1/.
9
