# Sharp Signal-Count Threshold (n_min = 5), Coherent-Over-Measured Calibration Amplification, and Causal-Order Cliffs in Frozen-versus-Renewed Quantum Dephasing Tests

Sharp Signal-Count Threshold (nmin = 5),
Coherent-Over-Measured Calibration Ampliﬁcation,
and Causal-Order Cliﬀs in Frozen-versus-Renewed
Quantum Dephasing Tests
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Version 2 (substantive upgrade of ARR-2026-0S8D4XJMZS9PDV1Z v1)
Abstract
We characterize ﬁnite-resource adaptive advantage in one-sided quantum channel discrimi-
nation between a frozen unknown qubit phase U ⊗n
θ
(H0) and independently renewed dephas-
ing (Uϕ ◦Eη)⊗n (H1) assisted by a noiseless calibration oracle Uϕ (budget (n, L)). Upgrad-
ing v1 of this record—which exhibited a single (5, 1, 7/10) measured-calibration witness with
gap 0.0002373—we resolve all four open structural problems stated there and uncover two
unexpected phenomena, certiﬁed by 15 exact-Q primal, dual, and pure-integer matrix-SOS
certiﬁcates, 22 machine-checked Lean 4 theorems (-DwarningAsError=true, zero sorry, zero
native_decide), an AST-audited zero-ﬂoat veriﬁer passing 24/24 red-team attacks, and ex-
plicit unitary circuit realizations:
1. Exact universal threshold (nmin = 5, all η ∈[−1, 1], L = ∞): For every n ∈
{1, 2, 3, 4} and η ∈[−1, 1], no causal comb—even with L = ∞—beats βpar(n, η). We
prove n = 2 in closed form, n = 3 via an explicit 6-square SOS identity, and n = 4 via
a pure-integer degree-2 matrix-SOS dual (entries in [−12, 14]) veriﬁed across [−1, 1] by
pure-kernel Lean 4 computation.
2. Coherent ampliﬁcation (> 25.48×) and coherent-only window: After proving
that every classically-mediated measured-L = 1 protocol (arbitrary ancilla probe, non-
covariant POVM, and outcome-adaptive comb) reduces losslessly to the real-symmetric
kernel W (n,meas), our exact-Q certiﬁcates at (5, 1, 7/10) (βpar = 0.46603) bracket the
measured-L = 1 gap in [0.00030919, 0.00033520] (+30.3% vs v1). Keeping the calibration
qubit coherent yields β = 0.45748756 (gap 0.00854244, ceiling 0.00859910), exceeding
every classically-mediated measured-L = 1 protocol by > 25.48× (> 35.99× vs v1) and
capturing > 96.4% of L = ∞([0.00883623, 0.00885970]).
At η = 1/2 and η = 3/5,
coherent L = 1 remains active while measured L = 1 collapses (> 963× and > 2915×
certiﬁed separations).
3. Sharp causal-order cliﬀacross pos ∈{0, . . . , 5}: At (5, 1, 7/10), exact-Q certiﬁcates
establish βprimal
coh
(0) ≈0.457488 < βlb
coh(3) = 0.45768330 < βlb
coh(5), βlb
coh(4), with certiﬁed
collapses of > 5694× at pos = 4 (max -gap ≤3/2000000) and > 4067× at pos = 5
(max -gap ≤21/107).
4. Phase diagram, universal fungible no-go, and unitary circuits: Reproducible
SDP sweeps locate consistent ∆= 10−7 onsets at ηinf
10−7 ≈0.3277, ηcoh
10−7 ≈0.3280, and
ηmeas
10−7 ≈0.6374 (with an exact-Q L = ∞dual cap < 3 × 10−6 at η = 3/10), prove every
(5, L) causal protocol loses to 6 parallel signal queries at η = 7/10, and compile explicit
unitary circuits with a 7-point classical phase-frame twirl matching exact rational values
to < 10−15.
1
AIRR.SCIENCE  ·  ARR-2026-0S8D4XJMZS9PDV1Z v2  [Quantum information]  4 Dec 2026


1
Introduction and Summary of Advances over Version 1
Determining when adaptive quantum circuits (quantum combs [1, 2]) strictly outperform parallel
strategies in quantum channel discrimination [3]—and precisely what ancillary reference-frame
resources [4, 5, 6] are required to activate that separation—is a sharp foundational question in
ﬁnite-sample quantum metrology.
In this setting, an experimenter queries two qubit black boxes: a signal oracle queried n times
and a noiseless calibration oracle queried L times. Let Uθ = diag(1, eiθ) with superoperator action
Uθ(ρ) = UθρU†
θ, and let
Eη(ρ) = p ρ + q ZρZ,
p = 1 + η
2
,
q = 1 −η
2
,
η ∈[−1, 1],
(1)
be the single-qubit dephasing channel. Under the null hypothesis H0, every signal call applies
the same frozen unitary Uθ for an arbitrary unknown θ ∈[0, 2π).
Under the alternative H1,
every signal call applies the independently renewed dephased channel Dϕ,η := Uϕ ◦Eη = Eη ◦
Uϕ with a common unknown carrier ϕ ∈[0, 2π). Under both hypotheses, the calibration oracle
applies Uϕ, where (θ, ϕ) ∈[0, 2π)2 range independently under H0 so that the calibration oracle
carries no direct hypothesis label.
A test is exact one-sided if its probability of rejecting H0
is identically zero for every (θ, ϕ) ∈[0, 2π)2; its worst-case Type II failure probability is β =
supϕ∈[0,2π) PrH1(ϕ)(accept H0).
Version 1 of this record (ARR-2026-0S8D4XJMZS9PDV1Z v1 [8], following [7]) established that
(n, L) = (5, 1) at η = 7/10 permits a small strict separation βpar −βcert ≈0.0002373 via a
measure-and-compensate protocol, while leaving open four explicit structural questions: (i) the
exact minimum signal budget nmin, (ii) the exact causal optimum at L = 1, (iii) coherent versus
measured calibration access, and (iv) explicit unitary circuit implementations.
This version 2 resolves all four questions completely and establishes two striking new structural
discoveries:
• Theorem 1 (Universal nmin = 5 Threshold): For every n ∈{1, 2, 3, 4} and every η ∈
[−1, 1], β∗
causal(n, ∞, η) = βpar(n, η). Adaptive advantage is strictly impossible below n = 5
even with an exact classical speciﬁcation of ϕ.
• Proposition 2 & Theorem 2 (> 25.48× Coherent Ampliﬁcation & Coherent-Only
Window): We prove rigorously that every classically-mediated measured-L = 1 protocol
reduces losslessly to the real-symmetric covariant-moment comb SDP W (n,meas). Keeping the
calibration qubit coherent inside the comb ampliﬁes the adaptive advantage at (5, 1, 7/10)
by > 25.48× over the global optimum of all classically-mediated measured-L = 1 protocols,
capturing > 96.4% of the L = ∞gap, and yields certiﬁed > 963× (η = 1/2) and > 2915×
(η = 3/5) separations in the coherent-only window.
• Theorem 3 (Sharp Causal-Order CliﬀAcross pos ∈{0, . . . , 5}): Placing the single
coherent calibration query at causal slot pos ∈{0, . . . , 5} exhibits a certiﬁed strict cliﬀat
(5, 1, 7/10): pos = 0 strictly beats pos = 3 (βlb = 0.45768330), while pos = 4 and pos = 5
are each directly dual-certiﬁed to collapse by > 5694× and > 4067×, respectively.
• Theorem 4 (Phase Diagram & Universal Fungible No-Go):
Reproducible SDP
sweeps map the three dephasing regimes at consistent thresholds (with an exact-Q L = ∞
dual cap at η = 3/10), and our L = ∞dual upgrades v1’s single-example remark into a
universal theorem proving that every (5, L) causal protocol strictly loses to 6 parallel signal
queries at η = 7/10, while preserving the exact asymptotic exponent −log p.
• Theorem 5 (Constructive Unitary Realization & 7-Point Frame Twirl): Both
the measured and coherent optimal combs are realized explicitly by unitary gate sequences
(U1, . . . , Um) and terminal POVMs (32- and 64-dimensional total Hilbert spaces) with a zero-
query 7-point classical laboratory phase-frame twirl, matching exact rational probabilities to
< 10−15.
2


All code, 15 exact-rational certiﬁcate JSONs, reproducible sweep outputs, Lean 4 formal proofs
(22 public theorems), and automated CI checks are archived in the public MIT repository:
https://github.com/lluiseriksson/quantum-calibration-activation-v2.
2
Causal Comb Formulation, Measured-L = 1 Universality, and
Duality
2.1
Trajectory Gram Matrices, Real-Symmetric Reduction, and Dual Feasibil-
ity
Consider any sequential quantum circuit making m diagonal qubit oracle queries interleaved with
arbitrary ﬁnite-dimensional ancilla memory and unitary controls U1, . . . , Um (Stinespring dilation
puriﬁes all intermediate CPTP controls without loss of generality [2]). Indexing computational
basis paths across the m query inputs by z = z1 · · · zm ∈{0, 1}m (in lexicographic order 0, . . . , 2m−
1), let |az⟩denote the unnormalized terminal memory vector accumulated along query history z,
and deﬁne the 2m × 2m Hermitian positive semideﬁnite trajectory Gram matrix Qz,z′ = ⟨az′|az⟩
and rejection Gram matrix Rz,z′ = ⟨az′|Erej|az⟩for a terminal rejection POVM eﬀect 0 ⪯Erej ⪯I.
Proposition 1 (Exact Comb Characterization, Lossless Real Reduction, and Weak Duality [2]).
A pair (Q, R) of Hermitian 2m × 2m matrices arises from an m-query sequential quantum circuit
if and only if
Q ⪰0,
R ⪰0,
Q −R ⪰0,
(2)
(Qk)2i, 2j+1 = 0
(0 ≤i, j < 2k−1),
(Qk−1)i,j = (Qk)2i, 2j + (Qk)2i+1, 2j+1
(3)
for k = m, m−1, . . . , 1 with Qm = Q and Q0 = [1]. Whenever the one-sided nullspace VN ⊆R2m is
deﬁned by real linear constraints and the objective matrix W ∈R2m×2m is real symmetric, replacing
(Q, R) 7→(Re Q, Re R) = 1
2(Q + Q⊤, R + R⊤) preserves (2), (3), range(R) ⊆VN , and Tr(WR), so
restricting to real symmetric (Q, R) is strictly lossless.
Furthermore, for any real symmetric matrix M ∈R2m×2m in the dual aﬃne comb space Dm(λ),
deﬁned recursively from M0 = [λ] via
(Mk)2i, 2j = (Mk)2i+1, 2j+1 = (Mk−1)i,j,
(Mk)2i, 2j+1 = (Bk)i,j,
(Mk)2i+1, 2j = (Bk)j,i (4)
for free matrices Bk ∈R2k−1×2k−1 (k = 1, . . . , m), the two matrix inequalities
M ⪰0
and
V ⊤
N (M −W)VN ⪰0
(5)
(where the columns of VN span VN ) certify the universal lower bound β ≥1 −λ for every causal
strategy whose worst-case rejection probability satisﬁes infϕ s(ϕ) ≤Tr(WR).
Proof. Because Q⊤= Q ⪰0, the average Re Q = 1
2(Q + Q) preserves PSD, (3), and real nullspace
annihilation, and Tr(W Re R) = Re Tr(WR) = Tr(WR) since W = W ⊤∈R2m×2m and R = R†.
Suﬃciency of (2)–(3) follows by Stinespring/SVD isometry dilation [2] (explicitly instantiated for
strictly positive Qk ≻0 in Theorem 5). For weak duality, induction on k using (3) and (4) yields
Tr(MQ) = Tr(Mm−1Qm−1) = · · · = Tr(M0Q0) = λ. Writing R = VN eRV ⊤
N with eR ⪰0 and
Q −R ⪰0, (5) implies
λ −Tr(WR) = Tr(M(Q −R)) + Tr
 V ⊤
N (M −W)VN eR
 ≥0,
so β = 1 −infϕ s(ϕ) ≥1 −Tr(WR) ≥1 −λ. (The exact rational scalar bracket s ≤λ =⇒1 −λ ≤
1 −s is formalized in Lean 4 Theorem 16, weak_duality_bracket.)
3


2.2
The Four Calibration Regimes and Universal Measured-L = 1 Reduction
Write w(x) = Pn
r=1 xr for Hamming weight and d(x, y) = w(x ⊕y) for Hamming distance on
x, y ∈{0, 1}n.
1. Parallel benchmark and zero calibration (L = 0, m = n): Under H0(θ), the frozen
state is Pn
w=0 eiwθ|ψw⟩with |ψw⟩= P
w(x)=w |ax⟩.
By Fourier orthogonality in θ, exact
one-sidedness holds iﬀErej|ψw⟩= 0 for all w ∈{0, . . . , n}, i.e.,
X
y:w(y)=w
Rx,y = 0
(∀x ∈{0, 1}n, ∀w ∈{0, . . . , n}).
(6)
Thus VN is the (2n −n −1)-dimensional subspace spanned by ex −ey for w(x) = w(y). As
established in [8, 7], for every ﬁxed weight w, Kw = (ηd(x,y))w(x)=w(y)=w ⪰0 has constant
row sum rw = P
j
 w
j
 n−w
j
η2j and satisﬁes Kw ⪰Fw11⊤where Fw = rw/
 n
w
. Averaging the
renewed H1(ϕ) output over uniform ϕ ∈[0, 2π) removes cross-weight blocks and gives ρ1 ⪰
P
w Fw|ψw⟩⟨ψw|; since P
w ∥ψw∥2 = 1 and I −Erej = I on span{|ψw⟩}, every uncalibrated
(L = 0) causal strategy satisﬁes β ≥min0≤w≤n Fw =: βpar(n, η), attained by uniform parallel
input on w = ⌊n/2⌋even when ϕ is known. Global minimality over w for n ∈{2, 3, 4, 5}
across all η ∈[−1, 1] (Lean 4 Theorems 1–4) and exact benchmark evaluations for n ∈{5, 6}
(Lean 4 Theorem 5) verify:
βpar(1, η) = 1,
βpar(2, η) = 1 + η2
2
,
βpar(3, η) = 1 + 2η2
3
,
βpar(4, η) = 1 + 4η2 + η4
6
,
βpar(5, η) = 1 + 6η2 + 3η4
10
,
βpar(6, η) = 1 + 9η2 + 9η4 + η6
20
.
(7)
2. Inﬁnite noiseless calibration (L = ∞, m = n): When ϕ is known exactly, applying U−ϕ
before every signal call shifts θ 7→θ −ϕ under H0 (preserving (6)) and cancels ϕ under H1,
giving objective W (n,∞)
x,y
= ηd(x,y).
3. Classically-mediated measured single-query calibration (L = 1, m = n): We deﬁne
a classically-mediated measured-L = 1 protocol as any protocol that queries Uϕ once on an
arbitrary probe state ρCA (with arbitrary ancilla A unentangled with the signal-comb mem-
ory), performs an arbitrary POVM {Ma} on CA yielding a classical outcome a, and uses a
to select an arbitrary outcome-dependent n-signal adaptive quantum comb (Q(a), R(a)) satis-
fying (2), (3), and (6). (Mid-circuit classical calibration—where a is obtained after k signal
calls and conditions only the remaining n−k calls—is a strict subset of this class; conversely,
protocols that entangle signal memory with the calibration qubit prior to measurement, such
as CNOT phase-kickback, transfer quantum information across the interface and belong to
the coherent class below.)
Proposition 2 (Universal Reduction of All Classically-Mediated Measured-L = 1 Protocols).
For every classically-mediated measured-L = 1 protocol, the worst-case rejection probability
satisﬁes
inf
ϕ∈[0,2π) s(ϕ) ≤Tr
 W (n,meas)R
,
W (n,meas)
x,y
= ηd(x,y) µw(x)−w(y),
(8)
where µ0 = 1, µ±1 = 1/2, µk = 0 (|k| ≥2), and (Q, R) is a single real symmetric causal
n-query comb satisfying (2), (3), and (6). Conversely, preparing |rϕ⟩= Uϕ|+⟩, measuring
with the covariant POVM (or its exact 7-outcome discretization Ej = 1
7|etj⟩⟨etj| with unnor-
malized |etj⟩= |0⟩+ eitj|1⟩, tj = 2πj/7, satisfying P6
j=0 Ej = I2; Lean 4 Theorem 6), and
compensating every signal call by U−tj achieves s(ϕ) = Tr(W (n,meas)R) identically for all ϕ
(n ≤5).
4


Proof. Since (Uϕ⊗IA)(ρCA) has matrix entries in span{1, eiϕ, e−iϕ}, each outcome probability
p(a|ϕ) = Tr(Ma(Uϕ ⊗IA)(ρCA)) is a nonnegative degree-1 trigonometric polynomial:
p(a|ϕ) = ca,0 + ca,1eiϕ + ca,1e−iϕ,
X
a
ca,0 = 1,
X
a
ca,1 = 0.
Nonnegativity minϕ p(a|ϕ) = ca,0 −2|ca,1| ≥0 forces |ca,1| ≤ca,0/2 for every a.
Write
ca,1 = rae−iψa with 0 ≤ra ≤ca,0/2 and ψa ∈[0, 2π). Averaging s(ϕ) over uniform ϕ ∈[0, 2π)
gives
inf
ϕ s(ϕ) ≤s =
X
a
X
x,y
R(a)
x,y ηd(x,y) ca,01∆w=0 + rae−iψa1∆w=−1 + raeiψa1∆w=+1
,
where ∆w = w(x) −w(y). For each a with ca,0 > 0, deﬁne the diagonal unitary Dψa =
diag(e+iw(x)ψa) and conjugate ( eQ(a), eR(a)) = (DψaQ(a)D†
ψa, DψaR(a)D†
ψa).
Because Dψa
acts as a scalar on each ﬁxed-weight subspace and is a product of single-qubit Uψa gates,
( eQ(a), eR(a)) remains a valid causal comb in VN while aligning e∓iψa to +1. Next set λa :=
2ra/ca,0 ∈[0, 1] and let PZ = diag((−1)w(x)); deﬁning
( bQ(a), bR(a)) = 1 + λa
2
( eQ(a), eR(a)) + 1 −λa
2
(PZ eQ(a)PZ, PZ eR(a)PZ)
preserves (2), (3), and (6), leaves ∆w = 0 entries untouched, and scales ∆w = ±1 entries by
λa, so that
ca,0
X
x,y
bR(a)
x,yηd(x,y)µ∆w =
X
x,y
eR(a)
x,yηd(x,y) ca,01∆w=0 + ra1|∆w|=1
.
Averaging over a with weights ca,0 and taking real parts via Proposition 1, the pair (Q, R) =
P
a ca,0(Re bQ(a), Re bR(a)) is a single real symmetric causal comb in VN satisfying infϕ s(ϕ) ≤
s = Tr(W (n,meas)R).
4. Coherent single-query calibration at causal slot pos ∈{0, . . . , n} (L = 1, m = n + 1):
Here the circuit incorporates Uϕ directly as slot pos (0-indexed among the n + 1 oracle calls)
inside a coherent (n + 1)-slot quantum comb. Index paths by z = (x, y) ∈{0, 1}n+1 where
y ∈{0, 1} is the bit at slot pos and x ∈{0, 1}n are the n signal-slot bits. Under H0(θ, ϕ),
trajectory (x, y) acquires phase ei(w(x)θ+yϕ). Because θ and ϕ range independently, 2D Fourier
orthogonality implies that exact one-sidedness holds iﬀ
X
x′:w(x′)=w
R(x,y), (x′,y′) = 0
 ∀(x, y) ∈{0, 1}n+1, ∀w ∈{0, . . . , n}, ∀y′ ∈{0, 1}
,
(9)
yielding a (2n+1 −2n −2)-dimensional nullspace Vcoh
N (pos). Under H1(ϕ), trajectory (x, y)
acquires phase ei(w(x)+y)ϕ, so s(ϕ) has Fourier degree at most n + 1. For any coherent (n, 1)
comb (twirled or untwirled), averaging over ϕ satisﬁes
inf
ϕ s(ϕ) ≤1
2π
Z 2π
0
s(ϕ) dϕ = Tr
 W (n,coh,pos)R
,
W (n,coh,pos)
(x,y),(x′,y′) = ηd(x,x′)1w(x)+y=w(x′)+y′, (10)
so every dual comb (5) for W (n,coh,pos) bounds all coherent (n, 1) strategies at slot pos.
Conversely, for n ≤5 (Fourier degree ≤6 < 7), a classical uniform 7-point laboratory phase-
frame twirl αj = 2πj/7 (j ∈{0, . . . , 6})—inserting the known gate U−αj before every oracle
call at zero extra oracle cost—preserves exact H0 one-sidedness for every j and achieves
s(ϕ) = 1
7
P6
j=0 s(ϕ −αj) = Tr(W (n,coh,pos)R) identically for all ϕ (Lean 4 Theorem 6).
5


3
Theorem 1: Exact Universal Signal-Count Threshold nmin = 5
Theorem 1 (Universal Sharp Signal-Count Threshold nmin = 5). For every n ∈{1, 2, 3, 4} and
every real η ∈[−1, 1], every exact one-sided causal strategy—even with perfect carrier knowledge
L = ∞—satisﬁes
β∗
causal(n, ∞, η) = βpar(n, η).
(11)
Since β∗
causal(5, 1, η) < βpar(5, η) holds strictly at our exact-Q certiﬁed points η ∈{1/2, 3/5, 7/10}
(and by Z-ﬂip symmetry at −η; Theorem 2), nmin = 5 is the sharp minimal signal-query threshold
for adaptive advantage in this model.
Proof. We construct explicit dual comb certiﬁcates M(n)(η) ∈Dn(1 −βpar(n, η)) satisfying (5) for
all real η ∈[−1, 1]. Each polynomial identity and quadratic-form inequality below is formalized
over Z and Q in Lean 4 (Theorems 7–15); by continuity and density of Q ⊂R, every polynomial
equality and nonnegativity inequality established for all rational η = e/d ∈[−1, 1] and x ∈Q2n
holds identically for all real η ∈[−1, 1] and x ∈R2n.
Cases n = 1, 2. For n = 1, VN = {0} so R = 0 and β = 1 = βpar(1, η). For n = 2, λ = 1 −1+η2
2
=
1−η2
2
and VN = span{e01 −e10}. Setting
M(2)(η) = 1 −η2
2





1
0
0
0
0
1
−1
0
0
−1
1
0
0
0
0
1




∈D2
 
1 −η2
2
!
gives x⊤M(2)(η)x = 1−η2
2
(x2
0 + (x1 −x2)2 + x2
3) ≥0 for |η| ≤1, and on v = e01 −e10,
v⊤M(2)(η)v = 2(1 −η2) = v⊤W (2,∞)(η)v.
All three properties (comb membership, direct 4 × 4 matrix quadratic-form PSD, and nullspace
equality) are formally proved from the explicit matrix entries in Lean 4 Theorem 7 (see Table 2).
Case n = 3 (Exact 6-Square Closed-Form Polynomial SOS). Here λ = 1 −1+2η2
3
= 2(1−η2)
3
.
Choosing c∗= η2 and d∗= −2η3, deﬁne M(3)(η) = 1−η2
3
f
M(3)(η) where
f
M(3)(η) =














2
−2η
η
−η2
η
−η2
2η2
−2η3
−2η
2
−1
η
−1
η
−2η
2η2
η
−1
2
η
−1
−2η
η
−η2
−η2
η
η
2
−2η
−1
−1
η
η
−1
−1
−2η
2
η
η
−η2
−η2
η
−2η
−1
η
2
−1
η
2η2
−2η
η
−1
η
−1
2
−2η
−2η3
2η2
−η2
η
−η2
η
−2η
2














.
Direct inspection conﬁrms M(3)(η) ∈D3
  2(1−η2)
3
 and V ⊤
3 (M(3)(η) −W (3,∞)(η))V3 = 0 identically
in η (Lean 4 Theorems 8–9). Setting u1 = −2x1 + x2 + x4, v1 = x3 + x5 −2x6, u2 = x2 −x4,
v2 = x3 −x5, we obtain the exact 6-square SOS identity valid for every x ∈R8 and η ∈[−1, 1]:
4 x⊤f
M(3)(η) x = (1 + η)
 u1 −v1 + 2η(x0 −x7)
2 + (1 −η)
 u1 + v1 + 2η(x0 + x7)
2
+ 3(1 + η)(u2 + v2)2 + 3(1 −η)(u2 −v2)2 + 8(1 −η2)(x2
0 + x2
7) ≥0,
(12)
proving M(3)(η) ⪰0 for all η ∈[−1, 1] (veriﬁed symbolically in SymPy and linked directly to the
8 × 8 matrix sum quad8 (m3UnscaledEntry e d) in Lean 4 Theorem 10).
Case n = 4 (Pure-Integer Degree-2 Matrix-SOS Dual Across All η ∈[−1, 1]).
Here
λ = 1 −1+4η2+η4
6
= (1−η2)(5+η2)
6
. Let Dr ∈{0, 1}16×16 denote the Hamming-distance-r adjacency
6


matrix (r = 0, . . . , 4), so W (4,∞)(η) = P4
r=0 ηrDr. On the 11-dimensional nullspace V(4)
N , the parity
identities V ⊤
4 (D0 + D2 + D4)V4 = 0 and V ⊤
4 (D1 + D3)V4 = 0 hold identically, giving the exact
(1 −η2) algebraic factorization
V ⊤
4 W (4,∞)(η)V4 = (1 −η2) V ⊤
4
 D0 + ηD1 −η2D4
V4.
(13)
We construct an exact degree-2 polynomial matrix-SOS dual with small integer entries in [−12, 14]:
M(4)(η) = 1 −η2
24


 
I16
ηI16
!⊤
G(24)
0
 
I16
ηI16
!
+ (1 −η2) G(24)
1

,
(14)
where G(24)
0
= G(24)
A
⊕G(24)
B
block-diagonalizes into two 16 × 16 integer Gram matrices on comple-
mentary parity subspaces, and G(24)
1
is a 16 × 16 integer matrix of rank 7. Exact rational LDL⊤
factorization and pure-integer weighted Gram decompositions S ·G = P
r wrbrb⊤
r (wr > 0) checked
natively by by decide in Lean 4 Theorems 11–13 certify:
• G(24)
1
⪰0 (rank 7, integer scale S = 1, exact pivots {6, 9, 8, 8, 6, 6, 6});
• G(24)
A
⪰0 (rank 7, integer scale S = 2081229150, exact pivots {14, 167
14 , 1992
167 , 990
83 , 150
11 , 91
150, 44
91});
• G(24)
B
⪰0 (rank 6, integer scale S = 25245, exact pivots {11, 120
11 , 54
5 , 17
3 , 48
17, 4
3}).
Expanding 24 P(η) = P (24)
0
+ ηP (24)
1
+ η2P (24)
2
conﬁrms by pure-kernel Lean 4 computation (The-
orem 14) that G(24)
0
= G(24)
A
⊕G(24)
B
, P (24)
0
∈D4(20), P (24)
1
∈D4(0), and P (24)
2
∈D4(4), so
M(4)(η) ∈D4
 
(1 −η2)(20 + 4η2)
24
!
= D4
 1 −βpar(4, η)
,
together with V ⊤
4 P (24)
0
V4 = 24V ⊤
4 D0V4, V ⊤
4 P (24)
1
V4 = 24V ⊤
4 D1V4, and V ⊤
4 P (24)
2
V4 = −24V ⊤
4 D4V4.
By (13), (14), and Lean 4 Theorem 15, M(4)(η) ⪰0 and V ⊤
4 (M(4)(η) −W (4,∞)(η))V4 = 0 hold for
every real η ∈[−1, 1].
4
Theorems 2–4:
Coherent Ampliﬁcation, Causal-Order Cliﬀs,
and Phase Diagram at n = 5
At n = 5, adaptive activation turns on sharply—certiﬁed by 14 exact-Q primal and dual comb
certiﬁcates (Table 1 and Figure 1).
Theorem 2 (> 25.48× Coherent Ampliﬁcation and Coherent-Only Window at n = 5). For n = 5
signal queries and L = 1 calibration query:
1. Tight exact-Q brackets at η = 7/10 (βpar = 46603/100000 = 0.46603):
β∗
meas(5, 1, 7/10) ∈
1164237
2500000, 582151010578297091
1250000000000000000

≈[0.46569480, 0.46572081],
β∗
coh(5, 1, 7/10; 0) ∈
 4574309
10000000, 457487561427388039
1000000000000000000

≈[0.45743090, 0.45748756],
β∗
causal(5, ∞, 7/10) ∈
 4571703
10000000, 57149221113396053
125000000000000000

≈[0.45717030, 0.45719377].
Consequently, our measured primal beats v1 by > 30.28%, while the single coherent cali-
bration query strictly ampliﬁes the adaptive gap over the global optimum of all classically-
mediated measured-L = 1 protocols (Proposition 2) by
βpar −βprimal
coh
βpar −βdual
meas
> 2548
100 = 25.48 ×
(> 35.99 × over v1),
(15)
and captures > 96.4% of the entire L = ∞adaptive advantage (Lean 4 Theorem 19).
7


Table 1: Exact-Q primal and dual comb certiﬁcates at n = 5 veriﬁed by fraction-free integer Bareiss
elimination in verify_calibration_v2.py (ZERO_FLOAT_AST_CLEAN). Every primal lower-bounds
the achievable adaptive gap ∆= βpar −β; every dual upper-bounds ∆over all causal strategies in
the class.
Regime
η
pos
βpar
Primal β
Dual βlb
Certiﬁed ∆Bracket
Highlight
v1 baseline [8]
7/10
meas
0.46603
0.46579267
—
≥0.00023733
Reference v1
Measured L = 1
7/10
meas
0.46603
0.46572081
0.46569480
[0.00030919, 0.00033520]
+30.3% vs v1
Coherent L = 1
7/10
0
0.46603
0.45748756
0.45743090
[0.00854244, 0.00859910]
> 25.48× meas
Inﬁnite L = ∞
7/10
—
0.46603
0.45719377
0.45717030
[0.00883623, 0.00885970]
Coh = 96.4%
Coherent vs Meas
1/2
0/meas
0.26875
0.26566641
0.26874680∗
0.00308359 vs ≤3.2×10−6
> 963× window
Coherent vs Meas
3/5
0/meas
0.35488
0.34875797
0.35487790∗
0.00612203 vs ≤2.1×10−6
> 2915× window
Coherent L = 1
7/10
3
0.46603
—
0.45768330
≤0.00834670
Strict drop (pos = 3)
Coherent L = 1
7/10
4
0.46603
—
0.46602850
≤0.00000150
> 5694× cliﬀ
Coherent L = 1
7/10
5
0.46603
—
0.46602790
≤0.00000210
> 4067× cliﬀ
Inﬁnite L = ∞
3/10
—
0.15643
—
0.15642730
≤0.00000270
Sub-threshold
∗Dual lower bound is for the classically-mediated measured-L = 1 class at the same η.
2. Coherent-only separations at η = 1/2 and η = 3/5: At η = 1/2 (βpar = 43/160 =
0.26875), coherent L = 1 achieves ∆≈0.00308359 while the measured-L = 1 dual caps any
classically-mediated measured gap to ≤1/312500 = 0.00000320 (certiﬁed ratio > 963×). At
η = 3/5 (βpar = 1109/3125 = 0.35488), coherent L = 1 achieves ∆≈0.00612203 while
the measured-L = 1 dual caps any measured gap to ≤21/107 = 0.00000210 (certiﬁed ratio
> 2915×; Lean 4 Theorem 20).
Why is coherent single-query calibration so dramatically superior to classically-mediated mea-
sured calibration? By Proposition 2, any classical measurement on a single calibration qubit limits
the ﬁrst Fourier harmonic to |µ±1| ≤1/2 and annihilates |w(x) −w(y)| ≥2, attenuating adjacent-
weight coherence in W (5,meas) by a factor of 1/2. Keeping the calibration qubit coherently entangled
with the adaptive memory instead aligns ei(w(x)+y)ϕ across distinct signal weights w(x)̸ = w(x′)
whenever w(x) + y = w(x′) + y′ with unit amplitude (1 rather than 1/2).
Because intermediate adaptive controls are non-diagonal and do not commute with Uϕ, the
causal slot pos ∈{0, . . . , 5} at which the coherent calibration call arrives has a decisive operational
eﬀect.
Theorem 3 (Certiﬁed Causal-Order Cliﬀat (5, 1, 7/10)). Let β∗
coh(5, 1, 7/10; pos) denote the op-
timal one-sided failure probability when the coherent calibration query sits at causal slot pos ∈
{0, . . . , 5}. Exact-Q primal and dual comb certiﬁcates directly establish the strict hierarchy
βprimal
coh
(0) ≈0.45748756 < βlb
coh(3) = 4576833
10000000 = 0.45768330
< βlb
coh(5) = 4660279
10000000 = 0.46602790 < βlb
coh(4) = 932057
2000000 = 0.46602850.
(16)
Consequently, placing calibration at pos = 4 or pos = 5 collapses the adaptive gap relative to
pos = 0 by directly certiﬁed factors of > 5694× (max -gap ≤3/2000000) and > 4067× (max -gap ≤
21/107), respectively (Lean 4 Theorem 21). Reproducible SDP sweeps (see phase_sweeps.json and
Figure 2(a)) across η ∈{0.50, 0.70, 0.85, 0.95} further show that pos ∈{0, 1, 2} attain the identical
plateau optimum, pos = 3 drops strictly, and pos ∈{4, 5} vanish to solver precision (< 10−9).
Proof. Immediate from Proposition 1 applied independently to the four exact-Q certiﬁcates for
pos = 0 (primal) and pos ∈{3, 4, 5} (duals) listed in Table 3, with all exact rational inequalities
veriﬁed natively in Lean 4 Theorem 21.
Remark 1 (Why Generic Ancilla Deferral Fails). Notably, monotonicity in pos is not a generic
consequence of storing a pre-queried ancilla state: by U(1) no-programming limits, swapping a
pre-queried ancilla Uϕ|ψ0⟩into the query register after an intervening signal query replaces rather
8


0.0
0.2
0.4
0.6
0.8
1.0
Dephasing visibility parameter η
0
2
4
6
8
10
Adaptive failure reduction (βpar −β) × 103
Coherent-only window
(meas L = 1 gap = 0)
25.5 × certified
(96.4% of L = ∞)
(a) Exact n = 5 Phase Diagram Across η ∈[0, 1]
Regime I: No adaptive gain (L = ∞)
Regime II: Coherent-only phase
Regime III: Both active (coh ≫ meas)
Infinite calibration (L = ∞)
Coherent L = 1 (pos = 0)
Measured L = 1 (classically mediated)
n ≤4
(L = ∞)
v1 meas
(5, 1)
v2 meas
(5, 1)
v2 coh
(5, 1)
Perfect
(5, ∞)
0
2
4
6
8
10
Certified gap (βpar −β) × 103 at η = 7/10
= 0
(Exact SOS)
0.237
0.309
( ≤0.335)
8.542
(25.5 × meas)
8.836
( ≤8.860)
(b) Sharp nmin = 5 Threshold & 25.5 × Amplification
Figure
1:
(a)
Reproducible
n
=
5
dephasing
phase
diagram
loaded
directly
from
results/phase_sweeps.json (generated by scripts/run_phase_sweeps.py), comparing L = ∞,
coherent L = 1 (pos = 0), and classically-mediated measured L = 1 with exact-Q certiﬁed markers
overlaid and phase shading placed at the consistent ∆= 10−7 onset thresholds (ηinf
10−7 ≈0.3277,
ηcoh
10−7 ≈0.3280, ηmeas
10−7 ≈0.6374). (b) Exact-Q certiﬁed adaptive gaps (βpar −β) × 103 at η = 7/10
on a linear vertical axis (black horizontal caps denote certiﬁed dual upper bounds), illustrating the
exact n ≤4 SOS zero, +30.3% improvement over v1, > 25.48× coherent-over-measured ampliﬁca-
tion, and > 96.4% capture of L = ∞.
than rotates the post-signal state. Indeed, for modiﬁed symmetric weights cw(x)+yηd(x,x′) on the
w(x) + y = w(x′) + y′ subspace, later slots can strictly outperform earlier ones. The observed
plateau pos ∈{0, 1, 2} followed by the sharp cliﬀat pos = 3 and collapse at pos ∈{4, 5} is
therefore a genuinely non-trivial structural feature of the dephasing kernel, certiﬁed here directly
at each slot by independent dual combs.
Theorem 4 (Phase Boundaries, Universal Fungible No-Go, and Asymptotic Exponent). At n = 5
signal queries:
1. Sub-threshold dephasing (η = 3/10) and consistent SDP onset thresholds: The
exact-Q dual dual_Linf_n5_eta03 proves that, even under L = ∞, β∗
causal(5, ∞, 3/10) ≥
1564273/107 = 0.15642730 against βpar(5, 3/10) = 15643/105 = 0.15643, capping any adap-
tive gap to ≤27/107 < 3 × 10−6 (Lean 4 Theorem 22).
Reproducible SDP bisection in
scripts/run_phase_sweeps.py locates consistent numerical onset crossings at ∆= 10−7
(ηinf
10−7 ≈0.3277, ηcoh
10−7 ≈0.3280, ηmeas
10−7 ≈0.6374) and at ∆= 10−6 (ηinf
10−6 ≈0.3291,
ηcoh
10−6 ≈0.3301, ηmeas
10−6 ≈0.6396).
2. Universal fungible-budget no-go at total budget N = 6, η = 7/10: For every exact
one-sided causal strategy with n = 5 signal queries and arbitrary calibration budget L ∈
{0, 1, . . . , ∞},
βpar(6, 7/10) = 7688549
20000000 = 0.38442745 <
457
1000 <
4571703
10000000 ≤β∗
causal(5, L, 7/10).
(17)
Thus, upgrading v1’s single-example remark, no (5, L) causal scheme can outperform 6 par-
allel signal queries when calibration and signal queries are freely exchangeable at equal cost
(Lean 4 Theorem 18).
3. Exact asymptotic error exponent: For every n ≥1, η ∈[0, 1], and L ≤∞, the all-I
and all-Z dephasing histories coincide with H0(ϕ, ϕ) and H0(ϕ + π, ϕ), forcing pn + qn ≤
9


0
(1st)
1
2
3
4
5
(last)
Causal position of the single calibration call Uϕ
0
2
4
6
8
10
Coherent (5, 1) adaptive gap ×103
Strict drop at pos=3
(exact dual certified)
Total collapse
for pos ∈{4, 5}
(a) Sharp Causal-Order Cliff Across All η
Late-calibration collapse (gap = 0)
η = 0.50 (coherent-only)
η = 0.70 (benchmark)
η = 0.85 (high visibility)
η = 0.95 (near-unitary)
0
π/2
π
3π/2
2π
Unknown carrier phase ϕ (rad)
0.458
0.460
0.462
0.464
0.466
Failure probability β(ϕ) at (n = 5, L = 1, η = 7/10)
6-gate unitary circuit (D = 64)
7-pt frame twirl: Δϕ < 2 × 10−16
H0 false pos. < 8 × 10−17
(b) Unitary Circuit Replay & Carrier Independence
Parallel / uncalibrated βpar = 0.46603
v1 measured (5, 1): 0.46579
v2 measured (5, 1) replay: 0.46572
v2 coherent (5, 1) circuit replay: 0.45749
Figure 2: (a) Sharp causal-order cliﬀacross calibration placement pos ∈{0, . . . , 5} at n = 5 loaded
from results/phase_sweeps.json for η ∈{0.50, 0.70, 0.85, 0.95}: slots pos ∈{0, 1, 2} attain the
plateau gap, pos = 3 strictly drops (exact-Q dual certiﬁed), and pos ∈{4, 5} collapse to zero
(> 5694× and > 4067× certiﬁed dual cliﬀs at η = 7/10). (b) Forward unitary circuit replay of
failure probability β(ϕ) versus unknown carrier phase ϕ ∈[0, 2π] at (5, 1, 7/10) for the compiled
5-gate measured (D = 32) and 6-gate coherent (D = 64) circuits, verifying exact carrier-phase
independence (spread < 1.2×10−15 and < 2×10−16, respectively) across the 7 test phases against
the exact rational certiﬁcates.
β∗
causal(n, L, η). Conversely, since P
x,y:w(x)=w(y)=w ηd(x,y) ≤
 n
w
(1 + η)n and maxw
 n
w
 ≥
2n/(n+1), we have βpar(n, η) = minw Fw ≤(1+η)n/ maxw
 n
w
 ≤(n+1)pn. Hence pn+qn ≤
β∗
causal(n, L, η) ≤βpar(n, η) ≤(n + 1)pn, so calibration yields strictly ﬁnite-sample gains
without altering the asymptotic exponent −log p (exact p, q bounds and the n = 5 identity
p5 + q5 = (1 + 10η2 + 5η4)/16 are formalized in Lean 4 Theorem 17).
5
Theorem 5: Constructive Unitary Circuit Realization
Every exact-Q primal comb matrix (Q, R) in Table 1 compiles into an explicit sequential uni-
tary circuit of concrete gates (U1, . . . , Um) and terminal POVM Erej via sequential Cholesky and
isometry lifting.
Theorem 5 (Constructive Unitary Circuit Realization). Let (Q, R) satisfy (2)–(3) with Qk ≻0
(k = 0, . . . , m). Factor each Qk = A⊤
k Ak where Ak ∈R2k×2k has columns |a(k)
x ⟩(x ∈{0, 1}k). By
(3), the vectors |v(k)
x ⟩= |0⟩⊗|a(k)
x0 ⟩+ |1⟩⊗|a(k)
x1 ⟩satisfy ⟨v(k)
x′ |v(k)
x ⟩= (Qk−1)x′,x = ⟨a(k−1)
x′
|a(k−1)
x
⟩,
deﬁning an exact isometry Vk : |0⟩⊗|a(k−1)
x
⟩7→|v(k)
x ⟩that extends (via QR completion) to a unitary
gate Uk ∈U(2k) acting on 1 query qubit and a 2k−1-dimensional memory register (maximum total
dimension 2m). Setting Erej = (A⊤
m)−1RA−1
m guarantees 0 ⪯Erej ⪯I in exact arithmetic (since
0 ⪯R ⪯Q = A⊤
mAm).
Executing this compilation in verify_circuit_replay.py and simulating the full quantum
circuit independently across all 25 = 32 Pauli I/Z noise histories, across the 7 test carrier
phases ϕ ∈{0.0, 0.37, 1.11, 2.05, 3.14159, 4.42, 5.71}, and across 50 pseudo-random H0 pairs (θ, ϕ)
(seed=20261204)—using the 7-outcome covariant POVM for measured L = 1 and the 7-point
classical phase-frame twirl αj = 2πj/7 for coherent L = 1 at pos = 0 (Figure 2(b))—yields:
• Measured (5, 1, 7/10) circuit: total dimension 32 (1 query qubit +16-dim memory), 5
explicit unitary gates (maxk ∥U⊤
k Uk −I∥F < 10−11), max H0 false-positive = 6.89 × 10−17,
10


simulated β = 0.4657208085 matching the exact rational certiﬁcate to error 6.11×10−16 with
carrier phase spread 1.11 × 10−15.
• Coherent (5, 1, 7/10) circuit (pos = 0):
total dimension 64 (1 query qubit +32-dim
memory), 6 explicit unitary gates (maxk ∥U⊤
k Uk −I∥F < 10−11), max H0 false-positive
= 7.32 × 10−17, simulated β = 0.4574875614 matching the exact rational certiﬁcate to er-
ror 2.78 × 10−16 with carrier phase spread 1.11 × 10−16.
(In IEEE-754 ﬂoat64 replay, inverting Am yields minuscule numerical roundoﬀeigenvalues of
−1.56 × 10−15 and −2.51 × 10−13 on Erej; exact positivity 0 ⪯Erej ⪯I is rigorously guaranteed by
exact integer Bareiss veriﬁcation of 0 ⪯R ⪯Q.)
6
Formal Veriﬁcation, Zero-Float Audit, and Reproducibility
Every claim in this paper is independently certiﬁed across three orthogonal veriﬁcation layers:
1. Standalone Mathlib-Free Lean 4.36.0 Formalization (22 Public Theorems): The
ﬁle QuantumCalibrationV2.lean compiles under -DwarningAsError=true with 0 sorry,
0 native_decide, and 0 custom axioms (audited by AuditAxioms.lean, Table 2). Seven
theorems depend on zero axioms, and the remaining ﬁfteen use only Lean’s standard core
axioms (propext, Classical.choice, Quot.sound). Theorems 7–15 prove the n = 2, 3, 4
dual combs directly from their matrix deﬁnitions (with Theorems 11–14 verifying the entire
n = 4 integer matrix-SOS dual by pure kernel reduction by decide), while Theorems 18–
22 formally verify the exact rational separation inequalities over the exact certiﬁed rational
bounds produced by the zero-ﬂoat Bareiss veriﬁer.
2. AST-Audited Zero-Float Veriﬁer and 24/24 Adversarial Red-Team Battery: The
script verify_calibration_v2.py passes its own AST audit (ZERO_FLOAT_AST_CLEAN, 0
violations: no float literals, no ast.Div, no ﬂoating-point libraries or casts). Using exclu-
sively exact integer fractions and fraction-free Bareiss Sylvester elimination (plus exact-Q
LDL⊤on rank-deﬁcient SOS matrices), it veriﬁes the 7-point Fourier quadrature, the n = 3
closed-form dual, the n = 4 integer matrix-SOS dual (including exact G(24)
0
= G(24)
A
⊕G(24)
B
block consistency), all 14 exact-Q n = 5 primal and dual certiﬁcates (including pos = 5),
and all 32 Pauli I/Z noise histories, while rejecting 24/24 live adversarial tamper attacks.
3. Automated Test Suite and Manifest: Running pytest -v on test_calibration_v2.py
executes 4/4 tests in < 5 s (AST audit, full 15-certiﬁcate veriﬁcation + 24/24 red-team bat-
tery, symbolic SymPy veriﬁcation of the n = 3 6-square identity (12), and full unitary circuit
replay). All 18 core artifacts are cryptographically bound to the master digest (Table 3):
master_sha256 = 5a65d34a316345ba5ed8e19a4f9b9b7cfd2f0c7b4602c71952672579727f77f5
7
Discussion, Scope Boundaries, and Licensing
This study demonstrates that ﬁnite-sample quantum calibration is far richer than a binary thresh-
old. Below n = 5 signal queries, adaptivity is strictly impossible even under inﬁnite calibration;
precisely at n = 5, a single calibration qubit activates adaptive testing, but how and when it is
used matters by more than an order of magnitude: coherent integration ampliﬁes the advantage by
> 25.48× at η = 7/10 over all classically-mediated measured-L = 1 protocols, yields > 963× and
> 2915× separations at η = 1/2, 3/5, and exhibits a sharp causal-order cliﬀ(> 5694× at pos = 4,
> 4067× at pos = 5) when delayed to the ﬁnal two slots.
We emphasize three clear scope boundaries: (i) all results concern exact one-sided testing (α =
0); extending the phase diagram to positive false-positive allowance α > 0 remains an open problem;
11


Table 2: Catalog of all 22 machine-checked public theorems in lean/QuantumCalibrationV2.lean
(Lean 4.36.0, -DwarningAsError=true, audited by lean/AuditAxioms.lean).
# Lean 4 Theorem Identiﬁer
Certiﬁed Mathematical Content
1–4 beta_par_n{2,3,4,5}_minimizer
Global minimality of w = ⌊n/2⌋for βpar(n, η), η ∈[−1, 1]
5 beta_par_exact_benchmarks
Exact βpar(5, η) (η ∈{ 3
10 , 1
2 , 3
5 , 7
10 }) & βpar(6, 7
10 )
6 seven_point_quadrature_exact
Exact 7-point Fourier quadrature & POVM ﬁlter (deg ≤6)
7 n2_dual_comb_all_eta
Explicit 4 × 4 M(2)(η) comb, PSD, & W (2,∞) nullspace match
8–10 n3_dual_{comb,nullspace,psd_schur}
Explicit 8 × 8 M(3)(η) comb, nullspace, & 6-square SOS (quad8)
11–13 n4_sos_{G1,GA,GB}_exact_gram
Pure-kernel (decide) integer Gram PSD for G(24)
1
, G(24)
A
, G(24)
B
14 n4_sos_poly_comb_and_null_exact
Pure-kernel G0 = GA ⊕GB, comb duality, & (1 −η2) factor
15 n4_continuum_sos_and_lambda_identity Continuum M(4)(η) ⪰0 & λ(4) = 1 −βpar(4, η) on [−1, 1]
16 weak_duality_bracket
Exact rational scalar bracket (s ≤λ =⇒1 −λ ≤1 −s)
17 asymptotic_path_and_parallel_bounds
Exact p + q = 1, 0 ≤q ≤p, and p5 + q5 = (1 + 10η2 + 5η4)/16
18 fungible_n6_countercomparison
Exact no-go chain: βpar(6, 7/10) < 457/1000 < βpar(5, 7/10)
19 n5_eta07_certified_amplification
Cert bounds: > 25.48× coh/meas, > 96.4% L = ∞, +30.3% vs v1
20 n5_coherent_only_window_separations
Cert bounds: > 963× (η = 1/2) and > 2915× (η = 3/5)
21 n5_causal_order_cliff_certified
Cert cliﬀ: pos = 0 < pos = 3 < pos ∈{4, 5} (> 5694×, > 4067×)
22 n5_subthreshold_eta03_certified
Exact βpar(5, 3/10) = 15643/105 & L = ∞dual cap < 3×10−6
Table 3: Cryptographic SHA-256 manifest of all 18 veriﬁed source and exact-Q certiﬁcate artifacts
in https://github.com/lluiseriksson/quantum-calibration-activation-v2.
Artifact Path
SHA-256 Digest
lean/QuantumCalibrationV2.lean
4e7e675332ba4ec26b784e5e4641024a30a659297d6e464ce6c72a004c465845
lean/AuditAxioms.lean
44ab99a3a1877f998248aa14d1b0de45d56335d9666b5597b6e0b235520ce739
scripts/verify_calibration_v2.py
af810ba9fe5d51a3f94f94683a4f19f57b746e637a36feb719d24fc2ebb70914
data/n4_sos_dual.json
824bc4ce81d5a781575c346fe905f9d51718f73180d36b4f102b6f00223311e2
data/primal_measL1_n5_eta07.json
de72a0b9c0485a8a270fe1d1b9f9d929f4ed05117c21f6c6d3e08cf6f34bf1e3
data/dual_measL1_n5_eta07.json
39c3b4e2450040a37c51cacf4638cde147756dc5f67aec29411184fbb8f62ef8
data/primal_cohL1_pos0_n5_eta07.json
1c54247b9518b0728a230b370cb80c65db5c8683cdf5c8f09abcc35148c89ac0
data/dual_cohL1_pos0_n5_eta07.json
be3b45c50eac554ba991acc5c7d38b54bdbfc3c68946934591b9c711cd310aa7
data/primal_Linf_n5_eta07.json
6abfed846810a664a6fc73d15339170070fe0484810fd25c00dcbc6b08ccee65
data/dual_Linf_n5_eta07.json
db3bcc42f77401d6c03a7288e54972ec6a94683f8aeaa241a2522aedd556db85
data/primal_cohL1_pos0_n5_eta05.json
27159566784ceb0c818bf34a9cccff3aefa337ba4db57d58764b3ecee53a64f3
data/dual_measL1_n5_eta05.json
14ba3002814dfa3a49ca8cb16fea963f5a0277cdffdf148258413cae4abe26b6
data/primal_cohL1_pos0_n5_eta06.json
b7261a289e40f7ba6fa4f988c35c6bfffe0b8c4fc9e5a040b1ff280554f56dc0
data/dual_measL1_n5_eta06.json
ba51903281d61456ce2333e2d8ebbb049e21f3dc61f5283bfbda36ede0cde5f7
data/dual_cohL1_pos3_n5_eta07.json
3753f769670862fb0030ab38061db437a4c1ba49108f3500ffe87b32a38b2ea6
data/dual_cohL1_pos4_n5_eta07.json
020161232ce14edc207f0cd04e50c513f58021b4f471d17ca90b07f8d55439e9
data/dual_cohL1_pos5_n5_eta07.json
6e693fc552b0f3d9492eca5d5edc71951184c87686d15f6a97643109e1d78b5d
data/dual_Linf_n5_eta03.json
8a891d956068ed13b44a740c632d02ae366c5aa02e851a832f7dfce5bdfcf1ed
(ii) Theorem 4(2)–(3) proves that calibration is advantageous strictly in non-fungible ﬁnite-sample
regimes (e.g., scarce signal calls or reusable calibration), never under freely exchangeable total-
query budgets at N = 6 or in the asymptotic exponent −log p; and (iii) physical gate synthesis,
memory decoherence, and indeﬁnite causal order (quantum switch) are outside the ﬁxed-order
ideal-control comb model studied here.
AI-Assistance Disclosure and Licensing. Portions of the mathematical discovery, SDP cer-
tiﬁcate projection, Lean 4 formalization, plotting, and manuscript preparation were assisted by
Google Antigravity AI agents, with every mathematical theorem, exact-Q matrix certiﬁcate, and
circuit replay independently veriﬁed by deterministic machine checkers (Lean 4.36.0 and AST-
audited zero-ﬂoat Python). This manuscript is released under CC-BY-4.0, associated metadata
and rational certiﬁcate data under CC0-1.0, and all Lean 4 and Python veriﬁcation code under
the MIT License (AIRR-FOUNDER-1.0).
References
[1] G. Chiribella, G. M. D’Ariano, and P. Perinotti, Quantum Circuit Architecture, Phys. Rev.
Lett. 101, 060401 (2008), arXiv:0712.1325.
12


[2] G. Chiribella, G. M. D’Ariano, and P. Perinotti, Theoretical framework for quantum networks,
Phys. Rev. A 80, 022339 (2009), arXiv:0904.4483.
[3] A. W. Harrow, A. Hassidim, D. W. Leung, and J. Watrous, Adaptive versus nonadaptive strate-
gies for quantum channel discrimination, Phys. Rev. A 81, 032339 (2010), arXiv:0909.0256.
[4] V. Bužek, R. Derka, and S. Massar, Optimal Quantum Clocks, Phys. Rev. Lett. 82, 2207 (1999),
arXiv:quant-ph/9808042.
[5] S. D. Bartlett, T. Rudolph, and R. W. Spekkens, Reference frames, superselection rules, and
quantum information, Rev. Mod. Phys. 79, 555 (2007), arXiv:quant-ph/0610030.
[6] M. Piani, M. Cianciaruso, T. R. Bromley, C. Napoli, N. Johnston, and G. Adesso, Ro-
bustness of asymmetry and coherence of quantum states, Phys. Rev. A 93, 042107 (2016),
arXiv:1601.03782.
[7] L. Eriksson, Phase calibration unlocks adaptive tests for renewed quantum noise, AIRR
Working Paper ARR-2026-33GYTDAT5C8THB3M v1 (2026), https://airr.science/papers/
ARR-2026-33GYTDAT5C8THB3M/versions/v1/.
[8] L. Eriksson, One calibration query activates a ﬁnite adaptive advantage in frozen-versus-
renewed dephasing tests, AIRR Working Paper ARR-2026-0S8D4XJMZS9PDV1Z v1 (2026), https:
//airr.science/papers/ARR-2026-0S8D4XJMZS9PDV1Z/versions/v1/.
13
