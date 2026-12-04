# Exact Timestamp-Offset Sensitivity, Clock-Calendar Aliasing, Manski Partial-Identification Bounds, and Full May 2025 Verification for the Phoenix AI-Cluster Grid-Peak Trial

Exact Timestamp-Oﬀset Sensitivity, Clock-Calendar
Aliasing, Manski Partial-Identiﬁcation Bounds, and
Full May 2025 Veriﬁcation for the Phoenix AI-Cluster
Grid-Peak Trial
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Version 2 (substantive upgrade of ARR-2026-719P30AK2R9AGVKP v1)
Abstract
Evaluating whether a grid-interactive AI data center curtailed load during a regional grid
peak requires aligning sub-hourly cluster telemetry to an external balancing-authority clock.
Version 1 of this record documented that the pinned repository for the May 2025 Phoenix 256-
GPU ﬁeld trial exports identical 400-minute power sequences on two calendars separated by
exactly 86,400 seconds (3 May vs. 4 May 2025, both at UTC−07:00), shifting the Salt River
Project (SRP) EIA-930 peak-hour coincidence ratio from 75.83% to 98.98% of an early refer-
ence. This version 2 upgrades v1 from a two-date empirical note into a complete mathematical,
archival, and machine-checked framework backed by 24 standalone Mathlib-free Lean 4.36.0
declarations (-DwarningAsError=true, zero sorry, zero native_decide, zero custom axioms)
and an AST-audited zero-ﬂoat stdlib veriﬁer (ZERO_FLOAT_AST_CLEAN, 24/24 red-team rejec-
tions):
1. Sharp universal timestamp-shift & curtailment-masking laws (Theorem 1): For
any discrete trace p0, . . . , pN−1 ∈[Pmin, Pmax] and window length W ≥1, we prove exact
1-step and k-step telescoping identities, sharp endpoint (| ¯Pend−¯Pstart| ≤(Pmax−Pmin)/W)
and k-shift (≤
k
W (Pmax−Pmin)) bounds with explicit step-trace sharpness witnesses, local-
diﬀerence and total-variation bounds, plus an exact zero-distortion plateau (D ≥W +2R)
vs. complete edge-masking law.
2. Signed clock-calendar aliasing & observational-equivalence impossibility (The-
orem 2): We prove an exact signed-integer group identity equating a ∆h-hour calendar
peak shift to a ∆h-hour UTC/DST oﬀset (e.g., Arizona MST vs. MDT), and formally
prove on an explicit telemetry model carrying both conﬂicting exported dates that no
grid-matching residual can identify the physical cluster date without an external cross-
boundary anchor.
3. Sharp Manski partial-identiﬁcation bounds & critical clock-tolerance radii
(Theorem 3): We establish sharp identiﬁcation intervals for causal avoided peak load un-
der counterfactual tolerance (ε−, ε+) (relative tolerance η−= ε−/ ¯Pref) and discrete clock
radius ∆, proving that positive avoided load is certiﬁable iﬀ¯Pmax(∆) < ¯Pref −ε−. On the
Phoenix trace (η−= 2%), certiﬁcation around May 3’s EIA peak (HE 17) fails beyond
∆crit = 47 min < 1 h (collapsing at 48 min), whereas centered peaks HE 18 and HE 19
survive full ±1 h uncertainty (∆crit = 107 min and ∆crit ≥140 min, trace-boundary
censored, certifying > 22.16% and > 19.65% avoided load).
4. Complete May 2025 SRP archival veriﬁcation & raw XML binary64 foren-
sics (Theorem 4): Archiving all 744 hourly SRP EIA-930 rows for May 2025 (31
unique daily peaks) reveals a 32.35 percentage-point full-month identiﬁcation envelope
[66.63%, 98.98%] (mode HE 18: 11/31 days; HE 19: 10/31 days). Pure zero-ﬂoat XML
1
AIRR.SCIENCE  ·  ARR-2026-719P30AK2R9AGVKP v2  [Electrical Engineering]  4 Dec 2026


parsing of Fig2_data.xlsx uncovers 358/400 sub-ULP IEEE-754 binary64 decimal se-
rialization diﬀerences (≤7 × 10−12 < 2−37) invisible to ﬂoat-converting readers, while
conﬁrming 400/400 bit-exact binary64 identity.
1
Introduction and Summary of Advances over Version 1
Grid-interactive AI compute clusters are increasingly proposed as ﬂexible capacity assets capable
of reducing regional peak demand [1, 2]. Because capacity accreditation and demand-response
settlement hinge on coincident draw during speciﬁc regional peak hours, modest clock-provenance
discrepancies—a one-day calendar shift, a Daylight Saving Time (DST) misconﬁguration, or an
adjacent-hour discrepancy between utility and balancing-authority series—can overturn opera-
tional inferences even when the underlying sub-hourly power modulation is undisputed.
Version 1 of this record (ARR-2026-719P30AK2R9AGVKP v1 [8]) audited the May 2025 Phoenix
256-GPU ﬁeld-trial repository [4] alongside conﬂicting dates in the preprint (3 May 2025 [2]) and
coauthor presentation (4 May 2025 [3]), showing that joining the 400-minute trace to Salt River
Project (SRP) EIA-930 daily peaks [5] yields 75.83% (3 May, HE 17) vs. 98.98% (4 May, HE 16)
of a 20-minute early reference. However, v1 was strictly a three-page two-date note: it lacked
general sensitivity theorems, partial-identiﬁcation bounds for causal avoided peak load, visual
trace overlays, an oﬄine archival SRP mirror (relying on a mutable 47.5 MB live EIA URL), and
formal machine-checked proofs or adversarial veriﬁcation.
This version 2 resolves every one of those gaps and establishes four general and empirical
theorems, supported by a complete oﬄine archival mirror of all 744 May 2025 SRP EIA-930
rows, 24 standalone Mathlib-free Lean 4.36.0 theorems/lemmas, an AST-audited zero-ﬂoat stdlib
Python veriﬁer rejecting 24/24 red-team attacks, and full automated CI archived in the public
MIT repository:
https://github.com/lluiseriksson/phoenix-peak-clock-sensitivity-v2.
2
General Mathematical Theory of Coincident-Peak Clock Sensi-
tivity
Let p : N →R denote a discrete one-minute meter power trace with values pi ∈[Pmin, Pmax], and
for window length W ≥1 and start index t ∈N, deﬁne the window sum and mean
SW (p, t) :=
W−1
∑
j=0
pt+j,
¯PW (p, t) := 1
W SW (p, t),
(1)
together with the local path total variation TV(p; t, L) := ∑L−1
i=0 |pt+i+1 −pt+i|. Under the start-
inclusive convention [t, t + W) the window mean is ¯Pstart(t) = ¯PW (p, t); under the end-inclusive
convention (t, t + W] it is ¯Pend(t) = ¯PW (p, t + 1).
Theorem 1 (Sharp Endpoint, k-Shift, Total-Variation, and Curtailment-Masking Laws). For
every discrete trace p bounded in [Pmin, Pmax], every t ∈N, W ≥1, and shift k ∈N:
1. Exact telescoping identities:
SW (p, t+1)−SW (p, t) = pt+W −pt,
SW (p, t+k)−SW (p, t) = Sk(p, t+W)−Sk(p, t). (2)
2. Sharp endpoint, k-shift, local-diﬀerence, and TV bounds:
| ¯Pend(t) −¯Pstart(t)| = |pt+W −pt|
W
≤min
{Pmax −Pmin
W
, TV(p; t, W)
W
}
,
(3)
| ¯PW (p, t + k) −¯PW (p, t)| ≤min



k
W (Pmax −Pmin),
1
W
W−1
∑
j=0
|pt+j+k −pt+j|


.
(4)
2


Both the endpoint ceiling (Pmax −Pmin)/W and the k-shift ceiling
k
W (Pmax −Pmin) (for
k ≤W) are strictly sharp, attained by explicit step transitions between Pmin and Pmax.
3. Zero-distortion plateau vs. complete edge masking: If pi = Pbase −∆P across a
curtailment interval [a, a + D) of duration D ≥W + 2R, then for any interior anchor
t0 ∈[a + R, a + D −W −R] and every discrete clock shift δ ∈Z ∩[−R, +R], ¯PW (p, t0 + δ) =
Pbase −∆P identically (zero distortion). Conversely, for any tedge ≥W, if pi = Pbase on
[tedge −W, tedge) and pi = Pbase −∆P on [tedge, tedge + W), shifting a W-minute window by
−W across tedge masks 100% of the curtailment depth: ¯PW (p, tedge−W)−¯PW (p, tedge) = ∆P.
Proof. Part (1) follows by induction on W and k (Lean 4 T1–T2). Applying Pmin ≤pi ≤Pmax and
|pt+W −pt| ≤TV(p; t, W) to (2) yields (3) (Lean 4 T3a, T6, and Lemma L in Table 3). Iterating the
1-step bound k times via the triangle inequality gives | ¯PW (p, t + k) −¯PW (p, t)| ≤
k
W (Pmax −Pmin),
while termwise pairing inside (1) gives the local-diﬀerence bound in (4) (Lean 4 T4a, T5). Strict
sharpness for both ceilings is proved constructively by the step trace pi = Pmin for i < t + W
and pi = Pmax for i ≥t + W (Lean 4 T3b, T4b). Part (3) follows by direct summation over
[t0 + δ, t0 + δ + W) ⊆[a, a + D) and over the adjacent pre-curtailment and curtailment windows
(Lean 4 T7–T8).
Theorem 2 (Signed Clock-Calendar Aliasing and Observational-Equivalence Impossibility). Let
p : Z →R denote a signed-minute power trace relative to trace-start minute tref ∈Z (on Phoenix,
tref = 880 min, i.e., 14:40 MST). Let h∗(d, G) ∈{1, . . . , 24} denote the unique daily peak end-
ing hour of balancing-authority series G on calendar date d, with minute start index π(d, G) =
60(h∗(d, G)−1)−tref ∈Z. Deﬁne the joined coincident-peak window sum under signed clock oﬀset
τ ∈Z by OW (p, τ, d, G) := ∑W−1
j=0 pπ(d,G)+τ+j.
1. Exact signed aliasing law:
Whenever π(d1, G1) + τ1 = π(d2, G2) + τ2 (equivalently
π(d2, G2) −π(d1, G1) = τ1 −τ2),
OW (p, τ1, d1, G1) = OW (p, τ2, d2, G2),
(5)
and composing a calendar peak shift ∆∈Z with an opposite clock oﬀset −∆acts as the
identity. In particular, shifting a calendar peak by ∆h hours is mathematically identical to
a ∆h-hour UTC/DST oﬀset (e.g., −60 min for Phoenix MST UTC−07:00 vs. Mountain
Daylight Time UTC−06:00).
2. Impossibility of grid-only dating under conﬂicting exports:
Consider a teleme-
try world w = (p, dCSV, dXLSX, Gauth, GEIA, dphys, τ) whose exported package without a
cross-boundary meter-clock anchor is E(w) = (p, dCSV, dXLSX, Gauth, GEIA)—explicitly re-
taining both conﬂicting exported calendar dates (dCSV, dXLSX).
For any grid-discrepancy
functional Φ(Gauth, GEIA) and any candidate date d2 satisfying OW (p, τ, d2, GEIA)̸
=
OW (p, τ, dphys, GEIA), there exists an alternative world w′ with w′.dphys = d2, E(w′) = E(w),
and Φ(w′) = Φ(w) whose true physical coincident-peak draw strictly disagrees with that of w.
Proof. Part (1) follows directly from signed-integer translation invariance of OW (Lean 4 T9). For
part (2), replacing dphys by d2 in w′ leaves every exported observable (p, dCSV, dXLSX, Gauth, GEIA)—
including both conﬂicting ﬁle dates and every functional Φ of grid-series agreement, such as the
24-hour MAE between SRP_0503.csv and EIA-930—strictly unchanged, while changing OW by
hypothesis (formalized on the explicit TrialWorld/ExportedPackage structures in Lean 4 T10).
Remark 1 (Telemetry Anchors Required to Break Observational Equivalence). Theorem 2(2) for-
malizes why close agreement between an authors’ grid CSV and EIA-930 on 3 May dates only
the grid series, never the physical cluster meter—even when both conﬂicting exported dates are
observed. Breaking observational equivalence requires a cross-boundary physical or cryptographic
anchor linking the cluster trace to absolute time: e.g., a signed utility revenue-meter timestamp, a
3


timestamped demand-response dispatch acknowledgement referencing the trace digest, or concur-
rent sub-hourly grid-frequency/voltage correlation.
We next replace v1’s qualitative remark that “causal avoided load is unresolved” with exact
sharp Manski-style partial-identiﬁcation bounds [7] coupling counterfactual uncertainty and dis-
crete clock uncertainty on a ﬁnite trace p0, . . . , pN−1.
Theorem 3 (Sharp Manski Partial-Identiﬁcation Bounds and Critical Clock Radius). Fix a ﬁnite
discrete trace p0, . . . , pN−1 (N ≥W ≥1), a nominal window start index t0 ∈{0, . . . , N −W}, and
maximum in-trace symmetric clock radius ∆max(t0) := min(t0, N −W −t0). Suppose the unob-
served counterfactual peak mean ¯Pcf lies in [ ¯Pref −ε−, ¯Pref +ε+] with absolute tolerances ε−, ε+ ≥0
(corresponding to dimensionless relative lower tolerance η−:= ε−/ ¯Pref when ¯Pref > 0), and dis-
crete clock uncertainty δ ∈Z ∩[−∆, +∆] (∆∈{0, 1, . . . , ∆max(t0)}) induces the window envelope
[ ¯Pmin(∆), ¯Pmax(∆)] where ¯Pmin(∆) := min|δ|≤∆¯PW (p, t0 + δ) and ¯Pmax(∆) := max|δ|≤∆¯PW (p, t0 +
δ). Then:
1. Sharp identiﬁcation set: The causal avoided peak load ∆Lavoid := ¯Pcf −¯PW (p, t0 + δtrue)
lies in the exact closed interval
∆Lavoid ∈
[ ¯Pref −ε−−¯Pmax(∆),
¯Pref + ε+ −¯Pmin(∆)
]
,
(6)
and both endpoints are attained by actual pairs ( ¯Pcf, δ) in the maintained set (Lean 4 L1–L2,
T11).
2. Necessary and suﬃcient certiﬁcation criterion and critical clock radius: Strictly
positive avoided peak load (∆Lavoid > 0) is certiﬁed across the entire identiﬁcation set if and
only if
¯Pmax(∆) < ¯Pref −ε−
(7)
(Lean 4 T12). The lower bound ¯Pref −ε−−¯Pmax(∆) is monotonically non-increasing in ∆
(Lean 4 L3, T13). Whenever initial certiﬁcation holds at ∆= 0 ( ¯PW (p, t0) < ¯Pref −ε−), the
ﬁnite-domain critical clock-tolerance radius
∆crit(t0, ε−) := max
{∆∈{0, . . . , ∆max(t0)} : ¯Pmax(∆) < ¯Pref −ε−
}
(8)
is well-deﬁned and unique; if ∆crit = ∆max(t0), the true unconstrained radius is right-censored
at the trace boundary (∆crit ≥∆max(t0)).
3
Theorem 4: Exact-Q Phoenix Audit and May 2025 SRP Veriﬁ-
cation
We apply Theorems 1–3 to the pinned Emerald AI repository (commit 34403aef [4], cluster teleme-
try in Watts [W]) and an oﬄine archival mirror of all 744 hourly SRP observations for May 2025
extracted from the SHA-256-veriﬁed EIA-930 January–June 2025 balance ﬁle (fac4bb99... [5]).
Theorem 4 (Complete Exact-Q Empirical Audit of the Phoenix Trial and May 2025 SRP). Veri-
ﬁed exclusively in exact rational arithmetic by verify_phoenix_v2.py (ZERO_FLOAT_AST_CLEAN):
1. Exact 400-row pairing and raw XML binary64 forensics: Across all 400 consecu-
tive one-minute rows (14:40–21:19, UTC−07:00), every timestamp in SRP_total_power.csv
falls exactly 86,400 s after the SRP_granular sheet of Fig2_data.xlsx. Pure zero-ﬂoat XML
parsing reveals that 42/400 raw XML strings match the CSV decimals literally, while 358/400
diﬀer by sub-ULP binary64 serialization amounts: on the 227 rows with pi ≥216 = 65,536 W
the max diﬀerence is 7×10−12 W < 2−37 ≈7.28×10−12 (strictly below half an ULP), and on
the 173 rows in [215, 216) the max diﬀerence is 4 × 10−12 W < 2−37 (strictly below one ULP;
Lean 4 T14). All 400/400 pairs map bit-for-bit to identical IEEE-754 binary64 ﬂoats (inde-
pendently conﬁrmed in test_phoenix_v2.py), explaining v1’s ﬂoat64 equality while keeping
exact rational window diﬀerences < 10−11 W.
4


Table 1: Exact-Q hourly Phoenix coincidence summary (HE 16–21, MST; power in Watts) along-
side the full 31-day May 2025 SRP EIA-930 daily peak census and Theorem 1 k-shift veriﬁcation.
Local Hour (MST)
Start Mean (W)
Start ρ
End ρ
|∆ρep|
May 2025
Calendar / Aliasing Role
HE 16 (15:00–16:00)
93,104.47
0.989849
0.989661
0.000188
2d (6.5%)
4 May EIA peak (−1 h vs HE 17)
HE 17 (16:00–17:00)
71,326.80
0.758318
0.753410
0.004907
6d (19.4%)
3 May EIA peak (ramp-down edge)
HE 18 (17:00–18:00)
64,659.31
0.687432
0.687440
0.000008
11d (35.5%)
May mode & SRP_0503.csv peak
HE 19 (18:00–19:00)
62,674.63
0.666331
0.666159
0.000172
10d (32.3%)
May 2nd mode (near global min)
HE 20 (19:00–20:00)
73,694.51
0.783490
0.788163
0.004672
0d (0.0%)
Ramp-up rebound edge
HE 21 (20:00–21:00)
89,826.32
0.954997
0.954908
0.000089
2d (6.5%)
Late-evening peak (post-event)
Theorem 1 k-shift audit (all 341 windows, max obs. vs.
k
60 span, in W): k = 1: 474.96 vs. 801.97; k = 5: 2,343.34 vs.
4,009.87; k = 15: 6,997.78 vs. 12,029.62; k = 30: 13,860.41 vs. 24,059.24; k = 60: 26,223.15 vs. 48,118.48 (all ≤59.3% of
sharp ceiling; max 59.22% at k = 1).
2. Trace extrema, sliding coincidence, and Theorem 1 bounds (Figure 1): With
early reference mean ¯Pref = 94,059.248868 W (14:40–14:59, 20 readings), the trace spans
[Pmin, Pmax] = [46,564.4321, 94,682.9165] W (span = 48,118.4844 W), total variation TV =
375,125.9960 W, and max 1-minute ramp 14,147.5439 W (at 19:35). Across all 341 sliding
60-minute windows, the ratio ρ(τ) = ¯P60(τ)/ ¯Pref attains global minimum 0.666159 (starting
18:01) and maximum 0.994306 (starting 14:40). Every adjacent window satisﬁes (3) with
max observed endpoint jump 474.9645 W < 801.9747 W = span/60 (59.22% of the sharp
ceiling; Lean 4 T17), and every k ∈{1, 5, 15, 30, 60} satisﬁes (4) (Table 1).
3. Full 31-day May 2025 SRP census, lag MAEs, and UTC/DST aliasing (Ta-
ble 1, Figure 2(a)): All 744 May 2025 SRP hourly rows span exactly 2025-05-01 through
2025-05-31, pass the exact +7 h UTC hour-ending check, and yield 31 unique (untied) daily
peaks: HE 16 (2 days, incl. 4 May), HE 17 (6 days, incl. 3 May), HE 18 (11 days, modal
35.5%, also the peak of SRP_0503.csv), HE 19 (10 days, 32.3%), and HE 21 (2 days).
Thus 21/31 = 67.7% of May 2025 days peak in HE 18–19, and the full-month calendar
envelope spans [0.666331, 0.989849] (32.35 percentage points; Lean 4 T16).
On 3 May
(HE 17, 0.758318), a −1 h MST-vs-MDT shift aliases identically to 4 May (HE 16, 0.989849,
+23.15 pp), whereas a +1 h shift aliases identically to SRP_0503.csv (HE 18, 0.687432,
−7.09 pp). The direct May 3/May 4 ratio is 0.766094 (start) and 0.761281 (end; Lean 4
T15). Comparing SRP_0503.csv to 3 May EIA gives lag MAEs of 218.4783 MW (−1 h, 23
overlapping hours), 48.2917 MW (0 h, 24 hours), and 133.0870 MW (+1 h, 23 overlapping
hours), versus 478.0833 MW (0 h) against 4 May EIA—conﬁrming 0 h alignment of the grid
series to 3 May despite the HE 17 vs. HE 18 peak shift.
4. Sharp Manski bifurcation under ±1 h clock uncertainty (Table 2, Figure 2(b)):
At relative baseline tolerance η−= 2% (ε−= 0.02 ¯Pref), the critical clock-tolerance radius
around HE 17 (May 3 EIA peak) is ∆crit = 47 min—so any ±1 h clock uncertainty drives the
Manski avoided-load lower bound strictly negative (−0.9849%), breaking positive certiﬁcation.
By contrast, centered curtailment windows HE 18 and HE 19 achieve ∆crit = 107 min and
∆crit ≥140 min (trace-boundary censored), certifying strictly positive avoided peak load of
22.1682% (> 22.16%, < 22.17%) and 19.6510% (> 19.65%, < 19.66%) even under full
±60 min clock uncertainty (Lean 4 T18).
4
Formal Veriﬁcation, Zero-Float Audit, and Reproducibility
Every theorem and empirical quantity is independently certiﬁed across three deterministic layers
with an explicit trust boundary:
1. Standalone Lean 4.36.0 Formalization (24 Public Declarations): The Lean mod-
ule PhoenixPeakSensitivityV2.lean compiles without Mathlib under the strict ﬂag
5


15:00
16:00
17:00
18:00
19:00
20:00
21:00
Local clock time (MST, UTC−07:00)
50
60
70
80
90
100
Cluster power draw (kW)
(a) 400-Minute Phoenix Trace & Candidate Peak Windows
Early ref (14:40–14:59)
HE 16: May 4 EIA (98.98%)
HE 17: May 3 EIA (75.83%)
HE 18: Author/Mode (68.74%)
HE 19: 2nd Mode (66.63%)
15:00
16:00
17:00
18:00
19:00
20:00
60-minute window start time (MST)
0.6
0.7
0.8
0.9
1.0
Coincident power / early reference ρ(τ)
HE 16
(May 4)
HE 17
(May 3)
HE 18
(Author/Mode)
HE 19
(Near min)
HE 21
(b) All 341 Sliding 60-Minute Coincidence Ratios
Sliding 60-min ratio ρ(τ) =̄ P([τ, τ + 60))/̄Pref
Figure 1: (a) Full 400-minute Phoenix 256-GPU cluster power trace (14:40–21:19 MST, plotted in
kW = 10−3 W) with the 20-minute early reference and candidate peak windows HE 16–19 shaded,
exposing why HE 17 sits on the steep curtailment ramp-down edge while HE 18–19 sit inside the
ﬂat plateau. (b) Complete 341-window sliding 60-minute coincidence curve ρ(τ) = ¯P60(τ)/ ¯Pref
with exact May 2025 peak-hour markers overlaid.
-DwarningAsError=true with 0 sorry, 0 native_decide, and 0 custom axioms (audited
by AuditAxioms.lean, Table 3). Six declarations depend on zero axioms and eighteen use
only Lean’s standard core axioms (propext, Classical.choice, Quot.sound).
Declara-
tions T1–T13 (plus Lemmas L, L1–L3) prove all general sensitivity, sharpness attainment,
curtailment-masking, signed aliasing, conﬂicting-export non-identiﬁability, and trace-coupled
Manski radius theorems over integer-valued discrete window sums (which lift directly to
rational means via common-denominator scaling and division by W ≥1). Python-to-Lean
trust boundary:
raw CSV/XLSX/JSON parsing and window aggregation are performed
by the AST-audited zero-ﬂoat Python veriﬁer, which exports 15 exact integer-fraction
summaries (Q literals); Lean theorems T14–T18 then machine-check all derived rational
brackets and bifurcation inequalities with zero axioms via decide.
2. AST-Audited Stdlib Zero-Float Veriﬁer and 24/24 Red-Team Battery: The ver-
iﬁer verify_phoenix_v2.py passes its own AST audit (ZERO_FLOAT_AST_CLEAN, 0 viola-
tions: no float literals, no ast.Div, no negative-exponent ast.Pow, no external numeri-
cal/spreadsheet libraries). Parsing all four SHA-256-pinned data ﬁles (CSV, XLSX via stdlib
zipfile and ElementTree, author grid CSV, and eia930_srp_may2025.json) in exact in-
teger fractions, it veriﬁes all 400 trace pairs (< 2−37 W), all 341 sliding windows, all 744
May 2025 SRP rows spanning 2025-05-01–2025-05-31, all lag MAEs, all Manski radii, and
rejects 24/24 live adversarial tamper attacks (including claim-gate validation and genuine
duplicate-hour injection).
3. Automated Test Suite and Manifest: Running pytest -v on test_phoenix_v2.py
executes 4/4 tests in < 1 s (AST audit, full 400/744-row + 24/24 red-team check, 400/400
IEEE-754 binary64 bit-exactness cross-check via struct.pack("d",...), and Manski ±1 h
bifurcation check). All 7 core artifacts are cryptographically bound (Table 4) to:
master_sha256 = f2ccb5ae0f829fec396c618474d04ba3d393a06a027fa529080795d0b6b7a427
6


Table 2: Exact Manski partial-identiﬁcation certiﬁcation radii ∆crit (minutes) and avoided-peak-
load lower bounds (∆Lavoid/ ¯Pref) under symmetric clock uncertainty ∆and relative baseline tol-
erance η−= ε−/ ¯Pref.
Nominal Peak
Tol. η−
∆crit (m)
LB (∆= 0)
LB (15 m)
LB (30 m)
LB (60 m)
±1 h Cert.?
HE 17 (3 May EIA)
2%
47
+22.17%
+14.86%
+7.46%
−0.98%
No
HE 17 (3 May EIA)
5%
39
+19.17%
+11.86%
+4.46%
−3.98%
No
HE 17 (3 May EIA)
10%
28
+14.17%
+6.86%
−0.54%
−8.98%
No
HE 18 (Author/Mode)
2%
107
+29.26%
+29.16%
+28.98%
+22.17%
Yes
HE 18 (Author/Mode)
5%
99
+26.26%
+26.16%
+25.98%
+19.17%
Yes
HE 18 (Author/Mode)
10%
88
+21.26%
+21.16%
+20.98%
+14.17%
Yes
HE 19 (May 2nd Mode)
2%
≥140∗
+31.37%
+29.92%
+29.92%
+19.65%
Yes
HE 19 (May 2nd Mode)
5%
96
+28.37%
+26.92%
+26.92%
+16.65%
Yes
HE 19 (May 2nd Mode)
10%
84
+23.37%
+21.92%
+21.92%
+11.65%
Yes
∗Right-censored at the full in-trace symmetric radius ∆max = 140 min around 18:00 inside the 341-window domain (exact LB
at ∆= 140 m is +2.46% > 0). Displayed percentages are rounded to 2 decimals; exact 6-decimal values at
∆= 60 m, η−= 2% are −0.9849% (HE 17), +22.1682% (HE 18), and +19.6510% (HE 19).
5
Discussion, Scope Boundaries, and Licensing
This work turns an isolated two-date discrepancy into a general, machine-checked theory of
coincident-peak clock sensitivity and partial identiﬁcation.
Two operational lessons follow di-
rectly for grid-interactive AI capacity accreditation: (i) curtailment centering (Theorem 1(3),
D ≥W + 2R) creates an exact zero-distortion buﬀer against clock uncertainty, explaining why
HE 18 and HE 19 remain certiﬁed across ±1 h while edge-aligned HE 17 fails at ∆= 48 min; and
(ii) veriﬁable absolute clock provenance (Remark 1) is indispensable because grid alignment alone
cannot break clock-calendar observational equivalence (Theorem 2(2)).
We retain three strict epistemic boundaries: (i) the physical calendar date of the Phoenix
GPU meter remains unresolved by the public exports examined; (ii) the early 20-minute reference
describes the trace rather than a utility settlement baseline (which enters Theorem 3 explicitly
through ε−, ε+); and (iii) May 2025 coincidence does not establish summer system-record capacity
(e.g., SRP’s August peak [6]).
AI-Assistance Disclosure and Licensing.
Mathematical formulation, archival veriﬁcation,
Lean 4 formalization, plotting, and manuscript drafting were assisted by Google Antigravity AI
agents, with every theorem and empirical quantity veriﬁed by deterministic machine checkers
(Lean 4.36.0 and AST-audited zero-ﬂoat Python). This manuscript is released under CC-BY-4.0,
metadata and derived archival JSON data under CC0-1.0, and Lean 4 / Python veriﬁcation code
under the MIT License (AIRR-FOUNDER-1.0). Raw third-party datasets remain under their original
publishers’ terms.
References
[1] P. Colangelo et al., AI data centres as grid-interactive assets, Nature Energy 11, 254–261
(2026), doi:10.1038/s41560-025-01927-1.
[2] P.
Colangelo
et
al.,
Phoenix
ﬁeld
demonstration,
preprint
v1
(2025),
Section
2.2,
arXiv:2507.00909v1.
[3] A. Coskun, The Potential for Data Center Load Flexibility, MassCEC Future Grid event ma-
terials, May 2025, slide 26.
[4] Emerald AI, Phoenix experiment data and Figure 2 workbook, GitHub repository (commit
34403aef, 2025), https://github.com/ai-emerald/emerald-ai-demo-may-2025.
7


HE 16
HE 17
HE 18
HE 19
HE 20
HE 21
SRP daily peak hour-ending (MST, May 2025)
0
2
4
6
8
10
12
14
Number of days in May 2025 (out of 31)
2d
6d
11d
10d
2d
−1h DST/date shift:
HE 17 → HE 16 (+23.15 pp)
(a) Full May 2025 SRP Peak Census & Aliasing
May 2025 SRP peak days (total = 31)
Cluster coincidence ratio ρ(HE)
0
20
40
60
80
100
120
Symmetric clock-uncertainty radius Δ (minutes)
−5
0
5
10
15
20
25
30
35
Manski avoided-load lower bound (% of ref)
±1h MST/MDT
clock error
HE 17 loses certification
at Δ = 48 min (< 1h!)
(b) Manski Certification vs. Clock Uncertainty (η −= 2%)
HE 17 (May 3 EIA peak, Δcrit = 47 min)
HE 18 (Author/May mode, Δcrit = 107 min)
HE 19 (May 2nd mode, Δcrit ≥140 min * )
0.6
0.7
0.8
0.9
1.0
Cluster power / reference ρ(HE)
Figure 2: (a) Complete 31-day May 2025 SRP daily peak-hour census (bars, left axis) overlaid
with the induced cluster coincidence ratio ρ(HE) (line, right axis), highlighting the exact −1 h
DST/calendar aliasing jump from HE 17 to HE 16 (+23.15 pp). (b) Manski avoided-peak-load
lower bound versus symmetric clock-uncertainty radius ∆at η−= 2%: HE 17 (plotted to its
trace boundary ∆max = 80 min) loses positive certiﬁcation at ∆= 48 min (strictly below a ±1 h
MST/MDT error), whereas HE 18 (∆crit = 107 min) and HE 19 (∆crit ≥140 min, trace-boundary
censored) remain certiﬁed across ±1 h.
[5] U.S. Energy Information Administration, EIA-930 Balancing Authority Data (January–June
2025), EIA930_BALANCE_2025_Jan_Jun.csv (SHA-256 fac4bb99...).
[6] Salt River Project, Fiscal 2026 Second-Quarter Report, August–October 2025.
[7] C. F. Manski, Nonparametric Bounds on Treatment Eﬀects, American Economic Review 80(2),
319–323 (1990).
[8] L. Eriksson, How much power did an AI cluster draw at the grid peak? A two-date reconstruc-
tion of the Phoenix ﬁeld trial, AIRR Working Paper ARR-2026-719P30AK2R9AGVKP v1 (2026),
https://airr.science/papers/ARR-2026-719P30AK2R9AGVKP/versions/v1/.
8


Table
3:
Catalog
of
all
24
machine-checked
public
declarations
in
PhoenixPeakSensitivityV2.lean
(Lean
4.36.0,
-DwarningAsError=true,
audited
by
AuditAxioms.lean).
Ref Lean 4 Identiﬁer
Certiﬁed Mathematical Content
T1 window_sum_shift_one_telescope
Exact 1-step window-sum telescoping identity
T2 window_sum_shift_k_telescope
Exact general k-step window-sum telescoping identity
T3a endpoint_convention_upper_bound
Upper bound |SW (t + 1) −SW (t)| ≤Pmax −Pmin
T3b endpoint_convention_sharp_attained
Explicit step-trace witness attaining equality in T3a (W ≥
1)
T4a k_shift_span_upper_bound
Upper bound |SW (t + k) −SW (t)| ≤k(Pmax −Pmin)
T4b k_shift_span_sharp_attained
Explicit step-trace witness attaining equality in T4a (k ≤
W)
T5 window_sum_shift_local_diff_bound
Exact local window-diﬀerence shift bound
L pointwise_diff_le_pathTV
Pointwise variation bounded by path total variation
T6 endpoint_le_pathTV
Exact total-variation endpoint shift bound
T7 curtailment_zero_distortion_plateau
Centered zero-distortion plateau (D ≥W + 2R)
T8 curtailment_edge_complete_masking
Complete 100% edge-masking shift theorem (tedge ≥W)
T9 clock_calendar_aliasing_exact
Signed-integer aliasing law & inverse shift cancellation on
Z
T10 grid_matching_non_identifiability
TrialWorld impossibility retaining conﬂicting CSV/XLSX
dates
L1 window_envelope_contains
Every shifted window in [t0 −∆, t0 + ∆] lies in envelope
L2 window_envelope_attained
Envelope extrema attained at actual indices in [t0 −∆, t0 +
∆]
L3 windowMaxOverRadius_mono
Monotonicity of recursive max window sum in clock radius
∆
T11 manski_avoided_load_sharp_bounds
Trace-coupled sharp Manski identiﬁcation interval (both
endpoints)
T12 manski_positive_certification_iff
Trace-coupled iﬀcertiﬁcation criterion on discrete radius
∆
T13 manski_monotonicity_in_radius
Monotonicity of Manski lower bound in discrete radius
∆1 ≤∆2
T14 phoenix_csv_xlsx_sub_ulp
Sub-ULP bounds: 7/1012 < 2−37 (≥216) & 4/1012 <
2−37 (< 216)
T15 phoenix_may3_may4_author_brackets
Exact 4-decimal brackets (May 3, May 4, Author, direct
ratios)
T16 phoenix_may2025_envelope_and_histogram
Exact 31-day partition (21/31 > 67%) & > 32.35 pp enve-
lope
T17 phoenix_endpoint_below_sharp_ceiling
Observed
max
endpoint
jump
(474.96 W)
<
ceiling
(801.97 W)
T18 phoenix_manski_he17_vs_he18_certification ±1 h brackets: HE 17 < 0, HE 18 ∈(22.16, 22.17)%, HE 19
∈(19.65, 19.66)%
Table 4: Cryptographic SHA-256 manifest of all 7 veriﬁed artifacts in https://github.com/
lluiseriksson/phoenix-peak-clock-sensitivity-v2.
Artifact Path
SHA-256 Digest
lean/PhoenixPeakSensitivityV2.lean
434601a84a1baecb8afd6c57335b50086e2f2dde20546006465e0448af6814bf
lean/AuditAxioms.lean
99e2b2eba1bd315d2e4027bb3bbc1d6fd33e1ffec4e4f8f325bc693c3bd99176
scripts/verify_phoenix_v2.py
a1ee5a8d40d1f5a042147a2a12df5d8afae2c7e6d7424be9411eb0d87e38a531
data/SRP_total_power.csv
75f54ebb443898768e585fc970cd51739d1da0fa6cc80d849ff94b744e120fef
data/Fig2_data.xlsx
9be3b6cd9074bac295e32a49ce1d7ff7f69957e0c0d5562233acecc461e99ec6
data/SRP_0503.csv
8a4155b54876ac2f530907f03422fcc26004e5f6301b75a584f258e0805aa71a
data/eia930_srp_may2025.json
74d5b13de73d9a1134335223865f0c4073e425a5b30ee5e937027fa286f6026b
9
