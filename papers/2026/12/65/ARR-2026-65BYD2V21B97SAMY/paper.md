# Bellman-Lyapunov Potentials for the Fourier Entropy-Influence Conjecture: Near-Tight Read-Once Formula and Decision-Tree Bounds, Golden-Ratio Obstruction, and Product-Measure Extensions

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-65BYD2V21B97SAMY` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/fei-bellman-lyapunov (`v1.0.2`)  
**Canonical PDF SHA-256:** `a444247de42231e94f5af40c1fcd799945077e60047269c4049d855d3e9d4927`

## Abstract

The thirty-year-old Fourier Entropy-Influence (FEI) Conjecture of Friedgut and Kalai (1996) asserts that H[f_hat^2] <= C * I[f] for every Boolean function f:{0,1}^n -> {-1,1} and a universal constant C. Despite landmark proofs for read-once decision trees (RODT, O'Donnell-Wright-Zhou 2011, Thm. 3: C_RODT* <= 4.88; Wan-Wright-Wu 2014: H[f_hat^2] <= 9k*I[f] for read-k trees) and read-once formulas (ROF over {AND_2, OR_2, NOT}, O'Donnell-Tan 2013: C_ROF* >= 6.278944 and upper bounds >= 10; Shmalo Nov. 2026: coordinate-splitting constant 5 + ln 4 nats ~ 9.2135 bits), wide constant gaps remained against Rani Hod's (2017, arXiv:1711.00762) read-once lower bound C_ROF* > 6.454784 and the elementary AND_k lower bound C_RODT* >= 4. We introduce a unified Bellman-Lyapunov potential method on the bias parameter p = Pr[F=1] in (0,1) that collapses arbitrary heterogeneous read-once composition trees into a single low-dimensional functional inequality. Combining closed-form elementary potentials W(p) = omega_0 + a*(h_2(p)/(4p(1-p)) - 1) + v(1-v)*P(v) (v = 4p(1-p)), an exact global psi-singularity cancellation identity for AND_2, non-asymptotic zero-O(.) corner/tail bounds, a self-contained AST-pure zero-float 64-bit outward-rounded exact integer interval certifier covering 100% of (0,1)^2 and [0,1]^2 with zero unresolved boxes, and a standalone Lean 4.36.0 formalization of the discrete algebraic, structural, and combinatorial core (21 public theorems, 0 sorry, 0 warnings, 0 Classical.choice; green CI run #46670579089), we establish five main results: (1) Near-tight read-once formula bounds (190x gap reduction): W_0(p) = 809/125 + (814/125)*(g(p)-1) proves H[f_hat^2] <= 6.472*I[f], and a C^inf four-term polynomial refinement certifies C_ROF* <= 6469/1000 = 6.469 (within 0.22% of Hod's 6.454784); (2) Near-tight read-once decision tree bounds (50x gap reduction) and explicit witnesses > 4: our RODT Lyapunov potentials improve O'Donnell-Wright-Zhou's 15-year record 4.88 by 12.8% to C_RODT* <= 2139/500 = 4.278 (two-term) and C_RODT* <= 4257/1000 = 4.257 (C^inf deg-4), while explicit finite RODT witnesses (including a hand-checkable 2-node exact-integer recurrence yielding 4.159265 > 4, a 3-node recurrence yielding 4.231942, and a depth-37 dyadic witness at p = 4/256 yielding 4.23946887) paired with self-contained {AND_2, OR_2} ROF witnesses (ratio 6.302233) and Hod's read-once construction (6.454784) narrow both brackets and sharpen the known RODT/ROF separation to 4.239468 < C_RODT* <= 4.257 < 6.302233 < 6.454784 < C_ROF* <= 6.469 (> 2.19 bits gap); (3) Subtractive surplus and heterogeneous product-measure FEI: H^(p)[f_hat^2] <= sum_i W(p_i) Inf_i^(p)[f] - V_F*(W(p_F) - h_2(V_F)/V_F) with O(log_2(1/p_i)) bias scaling (and exact subtraction -1.7539 for balanced RODTs and -6.469 for mu_p-balanced ROFs); (4) Exact Golden-Ratio bottleneck W(phi) >= H_c(phi,phi)/(sqrt(5)-2) in [6.5759537915, 6.5759537916]; and (5) Exhaustive 14-class NPN symmetry partition of all 256 three-bit Boolean gates with global proofs for 5 classes under C=6.50, a=6.90 and exact compact-interior certification for XOR_2 ([1/64, 63/64]^2) and the 5 irreducible 3-bit classes ([1/8, 7/8]^3). Public MIT verification repository: https://github.com/lluiseriksson/fei-bellman-lyapunov (v1.0.2).

## Full Extracted Text

--- Page 1 ---
Bellman–Lyapunov Potentials for the Fourier
Entropy–Influence Conjecture: Near-Tight Read-Once
Formula and Decision-Tree Bounds, Golden-Ratio
Obstruction, and Product-Measure Extensions
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
Abstract
The thirty-year-old Fourier Entropy–Influence (FEI) Conjecture of Friedgut and Kalai (1996)
asserts thatH[ ˆf2] ≤C·I [f]for every Boolean functionf : {0,1}n →{−1,1}and a universal
constant C. Despite landmark proofs for read-once decision trees (RODT, O’Donnell–Wright–
Zhou 2011, Thm. 3:C∗
RODT ≤4.88; Wan–Wright–Wu 2014:H[ ˆf2] ≤9kI[f]for read-ktrees) and
read-once formulas (ROF over {AND2,OR 2,NOT}, O’Donnell–Tan 2013:C∗
ROF ≥6.278944and
upper bounds≥10; Shmalo Nov. 2026: coordinate-splitting constant5+ln 4nats ≈9.2135bits),
wide constant gaps remained against Rani Hod’s (2017) read-once lower boundC∗
ROF >6.454784
and the elementaryANDk lower boundC∗
RODT ≥4.
We introduce a unifiedBellman–Lyapunov potential methodon the bias parameter p =
P[F = 1] ∈(0,1)that collapses arbitrary heterogeneous read-once composition trees into a
single low-dimensional functional inequality. Combining closed-form elementary potentials
W(p) = ω0 + a
(h2(p)
4p(1−p) −1
)
+ v(1 −v)P(v)( v = 4p(1 −p)), hand-verifiable non-asymptotic
corner and tail bounds, a self-contained AST-pure zero-float 64-bit outward-rounded exact
integer interval certifier covering100%of(0 ,1)2 and[0 ,1]2, and a standalone Lean 4.36.0
formalization of the discrete algebraic, structural, and combinatorial core (21 theorems, zero
sorry, zeroClassical.choice), we establish five main results:
1. Near-tight read-once formula bounds (190×gap reduction):The two-term ele-
mentary potentialW0(p) = 809
125 + 814
125
(h2(p)
4p(1−p) −1
)
proves H[ ˆF2] ≤6.472 I[F]for every
read-once formulaF over {AND2,OR 2,NOT}; a C∞ four-term polynomial refinement
certifies C∗
ROF ≤6469
1000 = 6.469, pinning6 .454784 <C ∗
ROF ≤6.469(within0 .22%of Hod’s
lower bound).
2. Near-tight read-once decision tree bounds (50×gap reduction) and explicit
witnesses >4:Our RODT Lyapunov potentials improve the 15-year O’Donnell–Wright–
Zhou constant from4.88to C∗
RODT ≤2139
500 = 4.278(two-term) and C∗
RODT ≤4257
1000 = 4.257
(C∞degree-4, a12 .8%reduction), while explicit finiteRODT witnesses (including a hand-
checkable 2-node exact-integer recurrence achieving4.159265 > 4, a 3-node recurrence
achieving4 .231942, and a depth-37dyadic witness atp = 4/256achieving4 .23946887)
strictly beat the elementaryANDk limit4 .0. Paired with self-contained{AND2,OR 2}
read-once formulas (ratio6.302233) and Hod’s read-once construction (6.454784), these
narrow both brackets and sharpen the knownRODT/ROFseparation to
4.239468<C ∗
RODT ≤4.257<6.302233<6.454784<C ∗
ROF ≤6.469 (>2.19bits gap).
3. Subtractive surplus and heterogeneous product-measure FEI:Under any heteroge-
neous product measureµp = ⨂n
i=1 Bern(pi), every read-once formula satisfiesH(p)[ ˆF2] ≤∑n
i=1 W(pi) Inf(p)
i [F] −VF
(
W(pF) −h2(VF)/VF
)
with logarithmic O(log2(1/pi))bias
scaling (matching the single-gateΩ(log2(1/pi))lower bound for biased ANDk). Under
1
AIRR.SCIENCE  ·  ARR-2026-65BYD2V21B97SAMY v1  [Mathematics]  1 Dec 2026

--- Page 2 ---
µ1/2, this yieldsH[ ˆF2] ≤6.469 I[F] −VF
(
Wpoly(pF) −h2(VF)/VF
)
for everyn≥ 1(and
exact subtractive boundsH[ ˆT2] ≤4.257 I[T] −1.7539for every balanced RODT, and
H(p)[ ˆF2]≤ ∑
iWpoly(pi) Inf(p)
i [F]−6.469for everyµ p-balancedROF).
4. Exact Golden-Ratio bottleneck forAND2 potentials:Every symmetric potential
W satisfying∆ AND2 ≥0pointwise on(0 ,1)2 must obeyW(ϕ) ≥Hc(ϕ,ϕ)√
5−2 = 6.57595379 ...
atϕ= (
√
5−1)/2, identifying the exact analytic barrier at(ϕ,ϕ)whereW 0 pinches.
5. 14-class NPN partition and compact-interior certification for 3-bit gates:
Full NPN invariance partitions all 256 three-bit Boolean functions into 14 classes (5
trivial/AND2-reducible proved globally on(0,1)3 at C = 6.50,a = 6.90; 4 reduced to
XOR2 certified on[ 1
64 ,63
64 ]2; and 5 irreducible classes—EXACT1, MAJ3, EQAND, class 25,
and MUX—certified on the compact interior[1
8 ,7
8 ]3 via a division-free multilinear octree
identity; boundary strips outside[1
8 ,7
8 ]3 are explicitly scoped as future work).
1 Introduction
For a Boolean function f : {0,1}n → {−1,1} with Walsh–Fourier expansion f(x) =∑
S⊆[n] ˆf(S)χS(x)under the uniform measure µ1/2, Parseval’s identity ∑
S ˆf(S)2 = 1makes
{ˆf(S)2}S⊆[n] a discrete probability distribution on2[n]. Its Shannon entropy (in bits) and mean
degree (total influence) are
H[ ˆf2] :=
∑
S⊆[n]
ˆf(S) 2 log2
1
ˆf(S) 2 , I[f] :=
∑
S⊆[n]
|S|ˆf(S) 2 =
n∑
i=1
Px
[
f(x)̸=f(x ⊕i)
]
.
Friedgut and Kalai [2] conjectured in 1996 that there exists a universal constantC >0such that
H[ ˆf2]≤C·I[f]for everyn≥1and everyf:{0,1} n →{−1,1}.(1)
Despite intense study (see [5, 1, 4]), (1) remains wide open in general. Two of the most celebrated
structural classes where FEI is known to hold unconditionally are:
• Read-once decision trees (RODT):O’Donnell, Wright, and Zhou [7] (Theorem 3) proved
C∗
RODT ≤4.88(and C≤ 12.04for symmetric functions), and Wan, Wright, and Wu [9]
introduced randomized protocol compression to proveH[ ˆf2] ≤9kI[f]for read-k decision
trees (9.0at k= 1). On the lower side,ANDk achieves H[ \ANDk
2
]/I[ANDk] →4, leaving the
0.88-bit gap[4.0,4.88]open for fifteen years.
• Read-once formulas (ROF) over{AND2,OR 2,NOT}:O’Donnell and Tan [6] proved a
general composition theorem yielding FEI for read-once formulas over any bounded-arity
gate set, and constructed a recursive read-once witness provingC∗
ROF >6.278944(already
strictly exceeding4.88from [7]). Rani Hod [3] sharpened the lower bound toC∗
ROF >6.454784.
On the upper side, O’Donnell–Tan gave constants≥10, and recently Shmalo [8] proved
a coordinate-splitting drop bound of5 + ln 4nats ( ≈9.2135bits), leaving a2 .76-bit gap
[6.454784,9.2135].
Origin of the idea (Bellman dynamic programming meets biased Fourier analysis).
Why did prior upper bounds for read-once structures stall around9–12bits while lower bounds
hovered near6 .455? Existing inductive proofs bounded thefullentropy H[ ˆF2]directly or via
communication-complexity proxies, losing sharp track of how conditional non-constant Fourier
entropy Hν(F)trades off against normalized total influence γ(F) = I[F]/(4p(1 −p))as the
acceptance biasp=P[F= 1]evolves across internal gates.
If instead one linearizes the read-once composition recursion into the surplus Uλ(p) =
supP[F]=p
(
Hν(F) −λγ(F)
)
, the entire infinite-dimensional space of heterogeneous read-once trees
2

--- Page 3 ---
Figure 1:(a)Substantial reduction of the published FEI constant gaps across the two globally
certified classes—Read-Once Decision Trees (RODT, prior record4.88[ 7]) and Read-Once Formulas
(ROF, prior bound9.2135[ 8])—narrowing both brackets by50×and190 ×respectively and widening
the separation to>2.19bits.(b)Certified Lyapunov potentials W0(p)( C = 6.472), Wpoly(p)( C =
6.469), andWDT(p)( C = 4.257) sitting strictly above the boundary floorh2(4p(1 −p))/(4p(1 −p))
and tangent near the golden-ratio floorW(ϕ)≥6.57595atϕ= (
√
5−1)/2.
collapses into a one-dimensional Bellman inequality onp∈ (0,1). Passing to the dual Lyapunov
potential W(p) = −Uλ(p) ≥0, the exact condition for a universal FEI boundH[ ˆF2] ≤C·I [F]
becomes a single elementary two-variable inequality∆( p1,p2) ≥ 0on(0 ,1)2 paired with a
one-variable boundary floor W(p) ≥h 2(4p(1 −p ))/(4p(1 −p )). Remarkably, the two-term
elementary function
W0(p) =C+a
( h2(p)
4p(1−p) −1
)
captures the exact logarithmic corner singularities atp→ 0,1simultaneously for AND2, OR2,
MUX, XOR2, and all three-bit gates, immediately collapsing both decade-old gaps by more than
two orders of magnitude (Figure 1).
Transparent scope and verification architecture.To maintain complete mathematical
transparency, we separate our verification into three explicit, complementary layers:
1. Analytical proofs (Sections 2–8):All structural induction meta-theorems, biased Fourier
composition identities, exact monotonicity ofg(p) = h2(p)/(4p(1 −p)), the exact global
ψ-singularity cancellation identity forAND2, analytical derivatives of conditional gate en-
tropies, exact golden-ratio bottleneck lower bound, andnon-asymptotic, zero-O(·)closed-form
corner/tail inequalities covering all corners and boundary tails of(0,1)2 (for bothROF and
RODT) are proved analytically in closed form.
2. AST-purezero-floatexactintegerintervalarithmetic( python/verify_fei_lyapunov.py):
All compact interiors AND all connecting boundary strips (covering100%of(0,1)2 for AND2
and[0 ,1]2 for RODT with zero asymptotic gaps, plus[1
64 ,63
64 ]2 for XOR2 and[ 1
8 ,7
8 ]3 for the 5
irreducible 3-bit gates via our division-free multilinearVout∆g identity), the explicit finite
RODT witness atp= 4/256, and direct2n integer Walsh–Hadamard cross-checks run strictly
in exact 64-bit outward-rounded integer dyadic intervals[a/264,b/264]with zero floating-point
literals, zerofloat()calls, and zeromath,numpy, orscipyimports.
3. Standalone Lean 4.36.0 algebraic/structural core (lean/FEILyapunovCore.lean):
21 public theorems compiled withlean -DwarningAsError=true (0 sorry, 0 warnings,
0 Classical.choice, 0 Lean.ofReduceBool) formally verify the discrete algebraic and
3

--- Page 4 ---
structural steps—induction meta-steps (ROF, RODT, balanced subtractive FEI, product-
measure FEI), exact biased Parseval and influence-expansion polynomial identities,Z[
√
5]
golden-ratio algebra, exact integer solution of the 2-nodeRODT recurrence, corner parameter
checks, direct integer FWHT checks, and the exhaustive 256-function 3-bit NPN classification.
Real transcendental inequalities (log2, h2,∆ G > 0) are NOT formalized in Lean 4; they
are proved by the analytic lemmas (Sections 2–3) together with the audited zero-float exact
interval certifier (Section 4).
2 Biased Composition Identities and Bellman–Lyapunov Induction
Let F : {0,1}n → {0,1} be a Boolean function evaluated under a product measure µp =⨂n
i=1 Bern(pi)with pi ∈(0,1), and let ˜F = 1 −2F∈{− 1,1}. Write pF = Pµp[F = 1]and
VF = Varµp( ˜F) = 4 pF(1 −pF). Under the orthonormalp-biased Fourier basis ϕp(S)(x) =
∏
i∈S
xi−pi√
pi(1−pi) , Parseval givesˆ˜Fp(∅)2 + ∑
S̸=∅
ˆ˜Fp(S)2 = 1, where ˆ˜Fp(∅)2 = (1 −2pF)2 = 1 −VF.
WheneverpF ∈(0,1), define the normalized non-constant spectral distributionνF(S) := ˆ˜Fp(S)2/VF
(S̸=∅), theconditional non-constant entropy
Hν(F) :=
∑
S̸=∅
νF(S) log2
1
νF(S) ,
thenormalized coordinate influenceβi(F) := Inf(p)
i [ ˜F]/VF = ∑
S∋iνF(S), and thenormalized total
influenceγ(F) := ∑n
i=1 βi(F) =I (p)[ ˜F]/VF.
Lemma 2.1(Exact variance–entropy decomposition and heterogeneous gate composition).Let
h2(u) :=−ulog 2 u−(1−u) log 2(1−u)denote binary entropy.
(a)Full spectral entropy identity:For every non-constantFwithV F = 4pF(1−p F)>0,
H(p)[ ˆ˜F
2
] =h 2(VF) +VF Hν(F) =V F
(h2(VF)
VF
+Hν(F)
)
.(2)
(b) Heterogeneous gate composition:Let G : {0,1}d →{0,1}be any non-constantd-ary
gate, and letF1,...,F d be non-constant functions on pairwise disjoint variable blocks with
acceptance probabilitiesp1,...,p d ∈(0,1). Let F = G(F1,...,F d)(so VF = 4pF(1 −pF) >0
since pj ∈(0,1)and G is non-constant), and letH(p1,...,pd)
c [G]and βj = βj(G; p1,...,p d)
denote the conditional entropy and normalized coordinate influences ofGunder ⨂d
j=1 Bern(pj).
Then
Hν(F) =H (p1,...,pd)
c [G] +
d∑
j=1
βj Hν(Fj), γ(F) =
d∑
j=1
βj γ(Fj),(3)
and for every coordinateiinside blockj,β i(F) =β j ·βi(Fj).
Proof.For (a), writing ˆ˜Fp(S)2 =VFνF(S)forS̸=∅and ˆ˜Fp(∅)2 = 1−V F gives
H(p)[ ˆ˜F
2
] =−(1−V F) log2(1−V F)−
∑
S̸=∅
VFνF(S)
(
log2 VF + log2 νF(S)
)
=h2(VF) +VFHν(F).
For (b), becauseF1,...,F d depend on disjoint variable blocks and˜Fj = 1 −2Fj, substituting the
zero-mean unit-variance variablesϕpj (Fj) = (Fj −pj)/
√
pj(1−p j) = −V−1/2
Fj
∑
Sj̸=∅
ˆ˜Fj(Sj)ϕp(Sj)
into the product-basis expansion˜G= (1 −2pF) + V1/2
F
∑
T̸=∅αT
∏
j∈T ϕpj (Fj)(with α2
T = νG(T))
yields mutually orthogonal blocks indexed by nonemptyT⊆ [d]. Within each blockT, the squared
Fourier weights form the product distributionα2
T
∏
j∈T νFj (Sj)with total mass α2
T, conditional
entropy log2(1/α2
T) + ∑
j∈T Hν(Fj), and mean degree∑
j∈T γ(Fj). Summing over T̸ = ∅and
swapping sums using∑
T∋j α2
T =βj yields (3).
4

--- Page 5 ---
Lemma 2.2(Strict monotonicity of the canonical entropy kernelg(p)).The symmetric kernel
g(p) := h2(p)
4p(1−p) on(0,1)has derivative
g′(p) = (1−p) 2 log2(1−p)−p 2 log2 p
4p2(1−p) 2 ,(4)
satisfies g′(p) < 0for all p∈ (0,1
2 )and g′(p) > 0for all p∈ (1
2 ,1), attains its unique global
minimumg( 1
2 ) = 1, and obeys for everyδ∈(0, 1
2 )and everyp∈(0,δ]the exact sandwich
1
4 log2
1
p + 1
4 ln 2 ≤g(p)≤ 1
4(1−δ)
(
log2
1
p + 1
ln 2
)
.(5)
Proof. Differentiating h2(p)/(4p(1 −p))gives numerator p(1 −p)(log2(1 −p) −log 2 p) + (1 −
2p)(plog 2 p+ (1 −p) log2(1 −p)) = (1 −p)2 log2(1 −p) −p2 log2 p, proving(4). Put f(p) := (1 −
p)2 ln(1−p)−p2 lnp. Thenf(0+) = f(1
2 ) = 0and f′(p) = −2
(
plnp +(1−p) ln(1−p)
)
−1 = 2he(p)−1,
where he(p) = (ln 2)h2(p)is strictly increasing on[0 ,1
2 ]from0to ln 2 > 1
2 . Hence f′changes sign
exactly once on(0 ,1
2 )from negative to positive, forcing f(p) < 0throughout(0 ,1
2 )and hence
g′(p) <0. Finally, writingg(p) = 1
4(1−p) log2
1
p + 1
4p log2
1
1−p and applyingp≤−ln (1 −p) ≤ p
1−p
yields (5).
Theorem 2.3(Unified Bellman–Lyapunov Induction).Let Gbe a family of Boolean gates closed
under negation, and let W : (0 ,1) →R be a symmetric function (W(1 −p) = W(p)) with
C:=W( 1
2 )>0satisfying:
(i) Gate contraction:For every G∈ G of arity d and every( p1,...,p d) ∈ (0,1)d with
pout =P µp[G= 1]∈(0,1),
∆G(p1,...,p d) :=
d∑
j=1
βj(G;p1,...,p d)W(pj)−W(p out)−H (p1,...,pd)
c [G]≥0.(6)
(ii)Boundary floor:W(p)≥ h2(4p(1−p))
4p(1−p) for allp∈(0,1).
Then for every non-constant read-once formulaFoverGonn≥1variables:
(a)Heterogeneous product-measure weighted FEI:For everyp= (p1,...,p n)∈(0,1) n,
Hν(F) +W(p F)≤
n∑
i=1
W(pi)βi(F)andH (p)[ ˆ˜F
2
]≤
n∑
i=1
W(pi) Inf(p)
i [ ˜F].
(b)Uniform-measure FEI:Underµ 1/2,H[ ˆ˜F
2
]≤C·I[ ˜F].
(c) Subtractive surplus and balanced FEI:For every non-constantF and everyp ∈(0,1)n,
H(p)[ ˆ˜F
2
]≤
n∑
i=1
W(pi) Inf(p)
i [ ˜F]−V F
(
W(pF)− h2(VF)
VF
)
.
In particular, whenever F is balanced underµp (pF = 1
2 , so VF = 1and h2(VF) = 0),
H(p)[ ˆ˜F
2
] ≤∑n
i=1 W(pi) Inf(p)
i [ ˜F] −C (and underµ1/2 for any balancedF, H[ ˆ˜F
2
] ≤C (I[ ˜F] −
1)).
Proof. We proveHν(F) + W(pF) ≤∑n
i=1 W(pi)βi(F)by structural induction on F (formally
verified in Lean 4 asro_and2_step_induction and product_measure_weighted_fei_step). For
a leaf F = xi (or ¬xi), Hν(F) = 0, βi(F) = 1, and W(pF) = W(pi), so equality holds. For
5

--- Page 6 ---
F = G(F1,...,F d)on disjoint blocks, Lemma 2.1(b) and the induction hypothesesHν(Fj)+W(pj) ≤
Sj := ∑
i∈Bj W(pi)βi(Fj)give
Hν(F) +W(p F) =Hc[G] +
d∑
j=1
βjHν(Fj) +W(pout)
≤Hc[G] +
d∑
j=1
βj
(
Sj −W(p j)
)
+W(p out)
=
d∑
j=1
βjSj −∆ G(p1,...,p d)≤
n∑
i=1
W(pi)βi(F).
Multiplying byVF >0and substituting H(p)[ ˆ˜F
2
] = VF(Hν(F) + h2(VF)/VF)from Lemma 2.1(a)
yields H(p)[ ˆ˜F
2
] ≤∑
iW(pi) Inf(p)
i [ ˜F] −VF(W(pF) −h2(VF)/VF), proving (c); applying (ii) drops
the non-negative deficit to give (a), and settingpi = 1
2 yields (b).
3 Exact Derivatives and Analytic Boundary-Strip Proofs forAND2
ForG= AND2(x1,x2)with inputs( p1,p2) ∈(0,1)2, pout = p1p2 and Vout = 4p1p2(1−p1p2). Direct
computation in the(p1,p2)-biased basis yields the exact non-constant normalized weights (verified
algebraically in Lean 4 asand2_biased_parsevalandand2_beta_expansion_excess):
w10 = p2(1−p 1)
1−p 1p2
, w 01 = p1(1−p 2)
1−p 1p2
, w 11 = (1−p 1)(1−p 2)
1−p 1p2
,(7)
β1 =w10 +w11 = 1−p 1
1−p 1p2
, β 2 =w01 +w11 = 1−p 2
1−p 1p2
, β 1 +β2 −1 =w 11 >0.
Lemma 3.1(One-line exact gradient ofH(AND2)
c ).For all(p 1,p2)∈(0,1) 2,
∂H(AND2)
c
∂p1
= 1−p 2
(1−p 1p2)2
(
log2
1−p 1
p1(1−p 2) −h2(p2)
)
,(8)
and symmetrically for∂H(AND2)
c /∂p2.
Proof. Since w10 + w01 + w11 = 1, the constantlog2 e cancels upon differentiating−∑ wlog 2 w:
∂1Hc = −(∂1w10) log2 w10 −(∂1w01) log2 w01 −(∂1w11) log2 w11. Substituting ∂1w10 = −p2(1−p2)
(1−p1p2)2 ,
∂1w01 = 1−p2
(1−p1p2)2 , and ∂1w11 = −(1−p2)2
(1−p1p2)2 gives 1−p2
(1−p1p2)2 log2
wp2
10 w1−p2
11
w01
. The factor(1 −p1p2)
cancels completely inside the logarithm, leaving 1−p1
p1(1−p2) ·pp2
2 (1 −p2)1−p2, whose base-2 logarithm
is (8).
Lemma 3.2(Exact ψ-singularity cancellation and entropy splitting forAND2).Define ψ(x) :=
−log 2(1−x)
x on(0 ,1)with ψ(0) := 1
ln 2, which isC∞ and strictly increasing on[0,1). For EVERY
(p1,p2)∈(0,1) 2 (withq j := 1−p j andD:= 1−p 1p2 =q1 +q2 −q1q2),
β1g(p1) +β2g(p2)−g(p 1p2) = 1
4
(
β1ψ(p1) +β2ψ(p2)−ψ(p 1p2)
)
,(9)
and the conditional gate entropy splits identically as
H(AND2)
c (p1,p2) =h 2(β2) +β2 h2(q1).(10)
6

--- Page 7 ---
Proof. Splitting g(p) = log2(1/p)
4(1−p) + 1
4 ψ(p)and substituting β1 = 1−p1
1−p1p2
, β2 = 1−p2
1−p1p2
cancels(1 −p1)
and(1−p 2)identically:
β1
log2(1/p1)
4(1−p 1) +β2
log2(1/p2)
4(1−p 2) −log2(1/(p1p2))
4(1−p 1p2) =
log2
1
p1
+ log2
1
p2
−log 2
1
p1p2
4(1−p 1p2) ≡0,
proving (9). For (10), observe w10 = q1(1−q2)
D = 1 −β2, w01 = β2(1 −q1), and w11 = β2q1, so
η(w10) +η(w01) +η(w11) =η(1−β 2) +η(β2) +β2h2(q1) =h2(β2) +β2h2(q1).
Crucially, Lemma 3.2 removesalllog2(1/p1)and log2(1/p2)singularities at p1 = 0and p2 = 0:
for anyW(p) =C+a(g(p)−1) +r(p)(r(p) :=v(1−v)P(v)),
∆AND2(p1,p2) = (C−a)w 11 + a
4
(
β1ψ(p1) +β2ψ(p2)−ψ(p 1p2)
)
+
(
β1r(p1) +β2r(p2)−r(p 1p2)
)
−Hc(p1,p2)
extends smoothly to[0 ,1)2, allowing direct exact integer interval certification all the way to
p1 = 0,p2 = 0. Only the single top edgeq2 = 1 −p2 →0+ remains singular, where it diverges to
+∞under the three algebraic corner dominance conditions:
a>4, a≤2C−4, a
4 ln 2 >a−C.(11)
Proposition 3.3(Non-asymptotic, zero-O(·)boundary and corner bounds).Let W(p) = w0 +
a(g(p) −1) + r(p)with r(p) = v(1 −v)P(v), a> 4, anda≥w 0. WriteMP(δ) := supv∈[0,4δ] |P(v)|,
Mr(δ) := 4δMP(δ), andLr(δ) := supp∈(0,δ] |r′(p)|. Then, with NO hidden asymptotic constants:
(a) 1D boundary floor tail (p∈ (0,δ]):Because −ln (1 −V ) ≤ V
1−V gives 1−V
V log2
1
1−V ≤ 1
ln 2
for allV∈(0,1), everyp∈(0,δ]satisfies
W(p)− h2(4p(1−p))
4p(1−p) ≥
(a
4 −1
)
log2
1
δ + (w0 −a) + 2 + a/4−1
ln 2 − δ
(1−δ) ln 2 −Mr(δ).
(b)AND 2 Corner A (0<q2 ≤q1 ≤δ1 ≤ 1
2e, ω0 = C):Because D= q1 +q2 −q1q2 ≤2δ1 ≤1/e,
we havelog2(1/D) ≥1/ln 2(absorbing the −w11/ln 2term from η(1−β2) ≤η(β1)+w11/ln 2),
q1 log2(1/q1)is increasing on(0 ,δ1], and rewritingβ1r(1 −q1) + β2r(1 −q2) −r(1 −D) =
β2r(1 −q2) −(β2 −w11)r(1 −q1) +
(
r(1 −q1) −r(1 −D)
)
(using β1 −1 = w11 −β2 and
|r(1 −q1) −r(1 −D)|≤ (D−q 1)Lr(2δ1) ≤2δ1β2Lr(2δ1)by MVT on[1 −2δ1,1]) bounds the
polynomial remainder per unitβ2 by(1 + δ1)Mr(δ1) + 2δ1Lr(2δ1). Setting umax := (2 −δ1)−1,
Lemma 3.2 and D
1−D − q2
1
D(1−q1) ≤β2
D+q1
1−D ≤β2
3q1
1−2δ1
give, uniformly on0<q 2 ≤q1 ≤δ1,
∆AND2(1−q 1,1−q 2)
β2
≥
(a
4 −1
)h2(umax)
umax
−h2(δ1)− a
4
3δ1
1−2δ 1
log2
1
δ1
−(a−C)δ 1 −
(
(1 +δ1)Mr(δ1) + 2δ1Lr(2δ1)
)
.
Atδ1 = 2−6 < 1
2e, this explicit lower bound exceeds+0.6567forW0 and+0.7041forW poly.
(c)AND 2 Top Tail (q1 ∈ [δ1,1],0 < q2 ≤δ 2, w0 = C):Since ψ is strictly increasing
and(1 −β1)ψ(p1) = β2 log2(1/q1), Lemma 3.2 and(1−β2) log2
1
1−β2
≤ β2
ln 2 yield for every
(q1,q2)∈[δ 1,1]×(0,δ 2](withξ∈[p 1(1−δ 2),p1]by the Mean Value Theorem),
∆AND2(1−q 1,1−q 2)
β2
≥
(a
4 −1
)
log2
1
δ2
−a
4 log2
1
q1
+ log2
1
q1 +δ2
− 1
ln 2
−h2(q1)−(a−C)q 1 −p1r(p1) +r(1−q 2) +p1Dr′(ξ).
At δ1 = 2−6,δ2 = 2−12, exact 64-slice 1D interval evaluation certifies this bound>+1.1246
forW 0 and>+3.2539forW poly.
7

--- Page 8 ---
(d)RODT Corner 1 (0≤p1 ≤p2 ≤δ0 ≤ 1
10 ):Putting s= p1 + p2, t= p1/s∈ [0,1
2 ], wmax :=
δ0
1−δ0
≤ 1
9 , and ϵ := wmax
4 , exact log cancellationβ1
log2(1/p1)
4(1−p1) + β2
log2(1/p2)
4(1−p2) −log2(1/pout)
4(1−pout) =
h2(t)−1
4(1−pout) , the bound0 ≤˜t−t≤ϵ , and subadditivityh2(˜t) ≤h 2(t) + h2(ϵ)on[0 ,1
2 ]yield,
uniformly on0≤p 1 ≤p2 ≤δ0,
∆RODT(p1,p2)≥
(C
2 −a
4 −1
)
−a
4wmax
(
1 + 2
ln 2
)
−h2(wmax)−h 2(ϵ)−8δ 0MP(δ0).
At δ0 = 2−10 < 1
10 , this explicit lower bound exceeds+0.1006for WDT,0 (C = 4.278) and
+0.0596forW DT (C= 4.257).
4 Exact 64-Bit Outward-Rounded Dyadic Interval Methodology
To make our computer-assisted interior and boundary-strip certifications completely auditable from
the manuscript alone, we specify every primitive, transcendental enclosure, derivative bound, and
geometric domain partition used inpython/verify_fei_lyapunov.py.
1. AST-pure zero-float dyadic arithmetic.Every real number x is enclosed in an integer
dyadic interval[xlo/264, xhi/264]with xlo,xhi ∈Z (S := 264). Basic operations use exact Python
arbitrary-precision integer arithmetic with strict outward rounding:
mul_lo(a,b) =⌊ab/S⌋,mul_hi(a,b) =⌈ab/S⌉,div_lo(a,b) =⌊aS/b⌋,div_hi(a,b) =⌈aS/b⌉,
and sqrt_lo(a) = ⌊
√
aS⌋, sqrt_hi(a) = ⌈
√
aS⌉via exact integer square root (math is never imported;
ast_purity_auditverifies0float literals,0float()calls, and0banned imports).
2. Exact transcendental enclosures (ln 2,log2,h 2,η,g,g ′,ψ).
• Constants ln 2and e:Computed at96-bit internal precision before outward-rounding to64
bits. Using ln 2 = 2 ∑∞
j=0
1
(2j+1)32j+1 , summing30terms ( j = 0,..., 29) and adding the strict
geometric tail upper bound3−61 <2−96 encloses ln 2to64-bit precision ([LN2_LO,LN2_HI ]).
Similarly,e= ∑27
k=0
1
k! + R27 uses28terms ( k= 0,..., 27) with strict remainder upper bound
R27 < 2
27! .
• Natural and binary logarithm (exact_log2_pt):For any x> 0, exact binary shifting
writes x= 2kmwith m∈ [2
3 ,4
3 ]. Settingt:= m−1
m+1 ∈[−1
5 ,1
7 ], we evaluatelnm = 2 ∑8
j=0
t2j+1
2j+1 +
R9 (9odd terms) with strict geometric remainder bound|R9|≤ 2|t|19 ≤2 ·5−19 <2−43 added
outward to the upper partial sum, followed bylog2(x) = k+ (lnm)/ln 2via outward-rounded
interval division.
• Monotone/unimodal envelopes:Since η(u) = −ulog 2 uincreases on[0,1/e]and decreases
on[1 /e,1]with maximum 1
eln 2 , η([a,b])is enclosed strictly from endpoints and (if1/e∈ [a,b])
the upper constantηmax. Similarlyh2([a,b])uses symmetry around1
2 , g([a,b])uses Lemma 2.2
(strictly decreasing on(0,1
2 ]), g′([a,b])uses (4), andψ(x) = −log 2(1−x)/x(strictly increasing
on[0 ,1)) usesψ(0) = 1/ln 2and the exact sandwich(1 + x/2)/ln 2 ≤ψ(x) ≤1/((1 −x) ln 2)
forx≤2 −12.
3. First-order centered mean-value enclosures and smooth-F edge reduction.On any
box B = [a1,b1] ×[a2,b2]with midpoint m= (m1,m2)and half-widths rj = (bj −aj)/2, the Mean
Value Theorem gives
inf
B
∆≥∆ lo(m1,m2)−r 1 max
B
⏐⏐∂1∆
⏐⏐−r2 max
B
⏐⏐∂2∆
⏐⏐.
8

--- Page 9 ---
ForAND2, ∂j∆AND2 is enclosed directly via Lemma 3.1 andW′(p) = ag′(p) + 4(1−2p) d
dv[v(1 −
v)P(v)]. ForRODT, settingV = 4pout(1 −pout)and ∂jV = 2(1 −2pout), the quotient rule gives
exact interval enclosures for
∂1w0 = −2(p2 −p1)V−(p 2 −p1)2∂1V
V2 , ∂ 2w0 = 2(p2 −p1)V−(p 2 −p1)2∂2V
V2 ,
∂1w1a = (1−2p1)V−p1(1−p1)∂1V
V2 , ∂1w2a = −p2(1−p2)∂1V
V2 , and symmetrically for∂2, yielding∂j∆RODT
(verified independently against exact finite differences intest_fei_lyapunov.py). Along the
singular edge stripp1 ∈[0,2−11], p2 ∈[2−10,1 −2−10], multiplying∆RODT by Vout and observing
that for alla>4andp 1 ∈[0, 1
4 ],
a
2h2(p1)−2η
(
p1(1−p 1)
)
≥
(a
2 −2
)
p1 log2
1
p1
+ p1
ln 2
(a
2 −
(a
2 + 2
)
p1
)
≥0,
gives Vout∆RODT(p1,p2) ≥F (p1,p2), where F is C∞ down to p1 = 0and satisfies F(0,p2) =
Vout(0,p2)∆RODT(0,p2), allowing centered enclosureF(p1,p2) ≥F (0,m2) −r2|∂2F(0,·)|−b 1|∂1F|
all the way top1 = 0.
4. Complete gap-free domain partitions.By symmetry p1 ≤p 2,(0 ,1)2 for AND2 is
partitioned with zero gaps into: (i) interior[1
64 ,63
64 ]2 (centered), (ii) left strip[0, 1
64 ] ×[0,63
64 ]and
top-left corner[0 , 1
64 ] ×[63
64 ,1 −2−12](singularity-free ψ-cancellation boxes), (iii) top-middle strip
[ 1
64 ,63
64 ] ×[63
64 ,1 −2−12](centered across 6 dyadic bandsk= 6,..., 11), (iv) Corner A0<q2 ≤q1 ≤
2−6 (Proposition 3.3(b)), and (v) Top Tailq1 ∈[2−6,1],0 <q2 ≤2−12 (Proposition 3.3(c), 64-slice
1D intervals). Likewise, by symmetries(p1,p2) ↦→(p2,p1)and(1 −p2,1 −p1), the fundamental
RODT triangle {0 ≤p 1 ≤p 2 ≤1, p1 + p2 ≤1}is partitioned with zero gaps into: (i) Corner 1
[0,2 −10]2 (Proposition 3.3(d)), (ii) edge strip[0,2−11]×[2 −10,1−2 −10](smooth-Fcentered), (iii)
connecting strip[2−11,2−6] ×[2−10,1 −2−10](centered), (iv) interior[2 −6,1 −2−6]2 (centered), and
(v) Corner 2[0,2 −10]×[1−2 −10,1](single division-free box,∆>2.4).
5 Closing the Read-Once Formula Gap
Applying Theorem 2.3, Lemma 3.1, Proposition 3.3, and our AST-pure 64-bit outward-rounded exact
integer interval certifier (verify_fei_lyapunov.py, employing centered mean-value enclosures
with dominant-coordinate bisection on[ 1
64 ,63
64 ]2) gives our first main theorem.
Theorem 5.1(Sharp Bellman–Lyapunov FEI bounds for Read-Once Formulas).Every read-once
formulaFover{AND 2,OR 2,NOT}onn≥1variables obeys:
(a) Two-term elementary bound (C = 809
125 = 6.472):With W0(p) = 809
125 + 814
125
(h2(p)
4p(1−p) −1
)
,
∆AND2(p1,p2) >0on ALL of(0 ,1)2 (certified with zero asymptotic gaps via4,043interior
boxes +3 ,959boundary-strip boxes,0unresolved, plus Proposition 3.3(a)–(c) for Corner A
>+0.6567, Top Tail>+1.1246, and 1D boundary floor tail>+6.61). Consequently,
H[ ˆ˜F
2
]≤ 809
125 I[ ˜F] = 6.472I[ ˜F].
(b)C ∞ four-term polynomial refinement (C=6469
1000 = 6.469):Withv= 4p(1−p)and
Wpoly(p) = 6469
1000 + 7839
1000
(h2(p)
v −1
)
+v(1−v)
(
−2238
1000 + 2044
1000 v
)
,
∆AND2(p1,p2) > 0on ALL of(0 ,1)2 (8,947interior boxes +4 ,200boundary-strip boxes,
0unresolved, Corner A > +0.7041, Top Tail> +3.2539). Consequently, combining with
Hod’s [3] read-once lower bound (see Section 6 for membership verification and our self-
contained6.302233witness),
6.454784< C ∗
ROF ≤ 6469
1000 = 6.469 (relative width<0.22%).
9

--- Page 10 ---
(c) Subtractive surplus and product-measure consequences:Under any product measure
µp, every read-once formula satisfiesH(p)[ ˆ˜F
2
] ≤∑n
i=1 Wpoly(pi) Inf(p)
i [ ˜F] −VF
(
Wpoly(pF) −
h2(VF)/VF
)
. In particular, underµ1/2, H[ ˆ˜F
2
] ≤6.469 I[ ˜F]−VF
(
Wpoly(pF)−h2(VF)/VF
)
for
every n≥ 1(note that every {AND2,OR 2,NOT} read-once formula onn≥ 2variables has
an odd number of satisfying assignments sopF ̸= 1
2 under µ1/2, whereas the deficit approaches
6.469bits along near-balanced sequencespF →1
2 and achieves exact subtraction−6.469for
µp-balanced formulas).
Remark 5.2(Uncertified heuristic 16-knot LP exploration).As an uncertified numerical exploration
(not a theorem), solving a linear program over a 16-knot piecewise-linear-plus-entropy basis gives
a heuristic objectiveCLP ≈6.4562. All rigorous upper bounds claimed in this paper are theC∞
rational potentialsW0 (C = 6.472) andWpoly (C = 6.469) certified with0unresolved boxes in
exact zero-float arithmetic.
6 Read-Once Decision Trees, Explicit Witnesses, and Class Sepa-
ration
A read-once decision tree (RODT) is a rooted binary tree whose leaves carry constants{0,1}and
whose internal nodes evaluateT = MUX(x0,T1,T2)where x0 ∼Bern (1
2 )and T1,T2 are RODTs on
disjoint variable sets with biasesp1,p2 ∈[0,1]. Settingpout = p1+p2
2 and Vout = (p1 +p2)(2−p1 −p2),
direct expansion in the uniform Walsh basis˜T(x0,x1,x2) = 1+χ0
2
˜T1(x1) + 1−χ0
2
˜T2(x2)yields for
every non-constant node (verified in Lean 4 asmux_half_parseval):
w0 = (p2 −p1)2
Vout
, w 1a = p1(1−p 1)
Vout
, w 2a = p2(1−p 2)
Vout
, w 0 + 2w1a + 2w2a = 1,
β0 =w0 +w1a +w2a, β 1 = 2w1a, β 2 = 2w2a,
H(RODT)
c (p1,p2) =η(w0) + 2η(w1a) + 2η(w2a), η(u) :=−ulog 2 u.
Direct Fourier verification at constant leaves (p1 = 0or p2 = 1).When T1 ≡0is a constant
leaf (˜T1 ≡1, p1 = 0) andT2 is non-constant (p2 ∈(0,1)), we donotinvoke Lemma 2.1(b) on a
constant child; instead,˜T = 1+χ0
2 + 1−χ0
2
(
(1 −2p2) + ∑
S̸=∅
ˆ˜T2(S)χS
)
directly has non-constant
Fourier coefficientsˆ˜T({0}) = p2 and ˆ˜T(S) = −ˆ˜T(S∪{ 0}) = 1
2
ˆ˜T2(S)( S̸= ∅). Dividing squared
weights by Vout = p2(2 −p2)gives w0 = p2
2−p2
(mass on {0}) and two equal copies of weight
w2a = 1−p2
2−p2
(on{S}and{S∪{0}}), yielding the exact recurrence
Hν(T) =η(w 0) + 2η(w2a) + 2w2aHν(T2), γ(T) = (w 0 +w2a) + 2w2aγ(T2),
with β0 = 1
2−p2
, β2 = 2(1−p2)
2−p2
, and∂2Hc = 2
(2−p2)2 log2
1−p2
p2
(and symmetrically atp2 = 1). When
both leaves are constants (p1 = 0,p2 = 1), T = x0 is a single variable withHν = 0,γ = 1, and
WDT(1
2 ) =ω0 ≤Ccloses the base case.
Crucially, because the root query bitx0 is always uniform, the inductive potentialWDT(p)
requires onlyWDT(1
2 ) =ω0 ≤Cand
∆RODT(p1,p2) :=β 0C+β 1WDT(p1) +β2WDT(p2)−W DT
(
p1+p2
2
)
−H(RODT)
c (p1,p2)≥0(12)
for all( p1,p2) ∈ (0,1)2, together with the constant-leaf edge inequalityβ0C + β2WDT(p2) −
WDT(p2/2) −(η(w0) + 2η(w2a)) ≥0for p2 ∈(0,1)(and symmetrically at p2 = 1), formally verified
in Lean 4 asrodt_mux_step_induction. Note that for every balancedRODT (pT = 1
2 , which exists
for everyn≥ 1), the inductive boundHν(T) + ω0 ≤CI [ ˜T]directly gives the exact subtractive
boundH[ ˆ˜T
2
]≤CI[ ˜T]−ω 0.
10

--- Page 11 ---
Figure 2:(a) log10 ∆AND2(p1,p2)for the two-term potential W0 (C = 6 .472), showing strict
positivity across(0 ,1)2 with global interior pinch at the golden-ratio fixed point(ϕ,ϕ).(b)
log10 ∆RODT(p1,p2)for the C∞ degree-4 RODT potential WDT (C = 4 .257), strictly positive
everywhere with dual valleys flanking the diagonalp1 =p2.
Theorem 6.1(Near-Tight RODT FEI Bounds, Explicit Witnesses>4, and Sharpened Separation).
LetC ∗
RODT := supT∈RODT H[ ˆ˜T
2
]/I[ ˜T].
(a) Two-term RODT bound (C≤ 2139
500 = 4.278):With WDT,0(p) = 1853
1000 + 102
25 (g(p) −1)and
C = 2139
500 ,∆ RODT >0is certified on ALL of[0,1]2 with zero asymptotic gaps (8,737interior
boxes +5 ,611boundary-strip boxes +79edge intervals,0unresolved; Corner 1 >+0.1006;
global 1D floorWDT,0(p) > h2(V)/V certified down to2 −18 plus non-asymptotic tail on
(0,2 −18]), provingC∗
RODT ≤4.278.
(b)C ∞ degree-4RODTbound (C≤ 4257
1000 = 4.257):Withv= 4p(1−p)and
WDT(p) = 17539
10000 + 41772
10000(g(p)−1) +v(1−v)
(
−7649
10000 + 30569
10000v− 45000
10000v2 + 22473
10000v3
)
,
∆RODT >0is certified on ALL of[0,1]2 with zero asymptotic gaps (13,633interior boxes +
6,520boundary-strip boxes +123edge intervals,0unresolved; Corner 1 >+0.0596; global
1D floor certified down to2−10 plus non-asymptotic tail on(0,2−10]), improving O’Donnell–
Wright–Zhou’s4 .88[ 7] by12 .8%to C∗
RODT ≤4.257(and yielding H[ˆ˜T
2
] ≤4.257 I[ ˜T] −1.7539
for every balancedRODT).
(c)Explicit, independently checkable finiteRODTwitnesses (C ∗
RODT >4.239468):
• Hand-checkable 2-node exact-integerRODT (>4.159265 >4):Define finite trees A0 =
B0 = x1, and fort≥ 0, At+1 = MUX(x,0,Bt)and Bt+1 = MUX(x,At,¬Bt)on disjoint
variables. Their biases converge exponentially topA = 1
5 ,pB = 2
5 . At the fixed point,A
has( w0,w2a) = ( 1
4 ,3
8 ), β0 = 5
8 ,β2 = 3
4 ,Hc(A) = 11
4 −3
4 log2 3; B has( w0,w1a,w2a) =
(1
6 ,1
6 ,1
4 ), β0 = 7
12 ,β1 = 1
3 ,β2 = 1
2 ,Hc(B) = 3
2 + 1
2 log2 3. Solving the2 ×2linear system
cancelslog2 3identically (verified in Lean 4 asrodt_2node_exact_integer_solution),
yielding the exact integersγ(A) = 3, Hν(A) = 10(and γ(B) = 19
6 ,Hν(B) = 29
3 + log2 3).
Composing5top conjunctions MUX(x,0,·)onto A45 gives a finiteRODT with certified
ratio in[4.15926522,4.15926523](limit4.15929632>4).
• Compact 3-node RODT (> 4.231942):Unrolling At+1 = MUX(x,0,Bt), Bt+1 =
MUX(x,At,Ct), Ct+1 = MUX(x,Bt,¬Ct)(fixed-point biases 1
7 ,2
7 ,3
7 ) for60rounds plus
3top conjunctions gives a finiteRODT with certified ratio in[4.23194245,4.23194246]
(limit4.23285102).
11

--- Page 12 ---
•Dyadic256-grid finiteRODT(>4.239468):Round-indexed dynamic programming over
exact dyadic probabilitiesk/256builds an explicit acyclic finiteRODTT ∗ of depth37
with P[T∗= 1] = 4/256 = 1/64whose exact 64-bit integer interval FEI ratio is certified
in[4.23946887,4.23946888].
(d) Self-contained strict separation of RODT and ROF:Applying Lemma 2.1(b) di-
rectly to two explicit {AND2,OR 2}read-once formulas establishes strict separation with
zero external citation dependence: (i) the204-variable Tribes formula OR68(AND3)has
certified ratio in[5.03479871,5.03479872] > 4.257; and (ii) starting fromF0 = x1 and ap-
plying24balanced self-compositions Ft+1 = Gt(Ft,F′
t)along the explicit 24-gate sequence
OAAOAOOAAOAOOAOAAOOAAOOA (A=AND2, O=OR2) gives a finite{AND2,OR 2}read-once for-
mula with certified ratio in[6.30223324,6.30223325]. Moreover, Hod’s [3] lower bound6.454784
is achieved by iterating read-once{AND2,OR 2,NOT} gates over independent disjoint copies
of a read-once lexicographic leaf formulaLp (every dyadic lexk/2m is a depth-m read-once
{AND2,OR 2}formula via lexp/2 = x1 ∧lex p and lex(1+p)/2 = x1 ∨lex p; asinglelexico-
graphic function is anRODT and obeys Theorem 6.1(b), e.g.lex(3/8)has certified ratio
[1.77353374,1.77353375] ≤4.257, whereas composing disjoint copies throughAND2/OR2
leavesRODTand stays inROF). Together,
4.239468< C ∗
RODT ≤4.257<6.302233<6.454784< C ∗
ROF ≤6.469.(13)
7 The Golden-Ratio Bottleneck
Why does the two-term slack surface∆AND2(p1,p2)in Figure 2(a) pinch right at( ϕ,ϕ)where
ϕ=
√
5−1
2 ≈0.61803399? The Bellman inequality provides an exact algebraic answer.
Theorem 7.1(Golden-Ratio Bottleneck Floor).Let W : (0,1) →R beanysymmetric Lyapunov
potential (W(1 −p) = W(p)) satisfying∆ AND2(p1,p2) ≥0on(0 ,1)2. Then at the golden ratio
ϕ= (
√
5−1)/2,
W(ϕ) =W(1−ϕ)≥ H(AND2)
c (ϕ,ϕ)√
5−2 = 2η(ϕ2) +η(ϕ3)√
5−2 ∈[6.5759537915,6.5759537916].(14)
Proof. Since ϕ2 = 1 −ϕ, setting p1 = p2 = ϕ in (7) gives pout = 1 −ϕ,1 −p1p2 = ϕ, β1 =
β2 = 1−ϕ
ϕ = ϕ, w10 = w01 = 1 −ϕ = ϕ2, and w11 = ϕ3 (formally verified inZ[
√
5]/2in Lean 4
as golden_ratio_fixed_point and golden_ratio_weight_sum). Thus∆ AND2(ϕ,ϕ) ≥0reads
2ϕW(ϕ) −W (1 −ϕ) ≥Hc(ϕ,ϕ). By symmetryW(1 −ϕ) = W(ϕ), so(2 ϕ−1)W(ϕ) ≥Hc(ϕ,ϕ).
Since2ϕ−1 =
√
5−2>0, dividing gives (14).
Notice thatW0(ϕ) = 6.472 + 6.512(g(ϕ) −1) ≈6.57646sits within0 .00051of the exact golden-
ratio floor6 .5759538! This also explains why a uniform-measure read-once formula achieves only
≈6.455instead of6 .576: iterating NAND2 at its fixed pointϕ requires generating leaf biasϕ from
uniform bits, incurring the Harper–Takagi edge-isoperimetric penaltyγ(Lϕ) >1(e.g. a lexicographic
leafL ϕ gives(6.5759538 +H ν(Lϕ))/γ(Lϕ) = 6.4138455, matching Hod’s second construction).
8 14-Class NPN Partition and Compact-Interior Certification for
3-Bit Gates
BecauseW(1−p) = W(p), the contraction inequality(6)is invariant under fullNPN symmetry: arbi-
trary input negations (pj ↦→1 −pj), input permutations (S3), and output complementation (pout ↦→
1 −pout). Exhaustive classification (formally proved in Lean 4 asnpn_3bit_exhaustive_256)
partitions all256three-bit Boolean functions into exactly14 NPN classes(Table 1):
12

--- Page 13 ---
Mask Canonical Gate Size Domain & Certification Status (C= 6.50,a= 6.90)
0, 15 Constant, Dictator 8 Global(0,1) 3: trivial (∆≡0)
1, 3, 7AND 3,AND 2,x 2 ∧(x0 ∨x1)88 Global(0,1) 3: certified atC= 6.50,a= 6.90(0unres.)
60, 105, 6, 30XOR 2,XOR 3,¬x 2 ∧XOR 2,x 2 ⊕OR 2 56 Interior[ 1
64 ,63
64 ]2 viaXOR 2 (1,250boxes,0unres.)
22EXACT 1 (|x|= 1) 16 Interior[ 1
8 ,7
8 ]3:241cubes,0unresolved
23MAJ 3 (3-bit majority) 8 Interior[ 1
8 ,7
8 ]3:11,567cubes,0unresolved
24EQAND(x 0 =x1 ̸=x2) 8 Interior[ 1
8 ,7
8 ]3:1,936cubes,0unresolved
25 Class 25 (0b00011001) 48 Interior[ 1
8 ,7
8 ]3:3,410cubes,0unresolved
27 General biasedMUX(x 2,x1,x0)24 Interior[ 1
8 ,7
8 ]3:23,426cubes,0unresolved
Total 14 NPN classes 256 Global for 5 classes; compact-interior for 9 (Rem. 8.1)
Table 1: Complete 14-class NPN partition of all 256 three-bit Boolean gates under the two-term
potential W(p) = 13
2 + 69
10 (g(p) −1). Only the first 5 classes (96 functions) are proved globally
on(0 ,1)3; the remaining 9 classes (4XOR2-reducible and 5 irreducible) are certified strictly on
compact interiors ([1
64 ,63
64 ]2 and[ 1
8 ,7
8 ]3, respectively), so this table doesnotclaim a global(0,1)3
FEI theorem for arbitrary 3-bit gate formulas (Remark 8.1).
• 5 trivial /AND2-reducible classes(96 functions total): constant (0), dictator (15), AND2
(3), AND3 (1), andx2 ∧(x0 ∨x1)( 7). All 5 are certified globally on all of(0,1)3 under the
exact sameC= 6.50,a= 6.90potential inverify_fei_lyapunov.py(0unresolved interior
and boundary-strip boxes, plus Proposition 3.3).
• 4 XOR2-reducible classes(56 functions total):XOR2 (60), XOR3 (105), ¬x2 ∧(x0 ⊕x1)
(6), and x2 ⊕(x0 ∨x1)( 30). Under( p1,p2), XOR2 obeys vout = 1 −(1 −v1)(1 −v2)
with normalized weights w10 = v1(1−v2)
vout , w01 = (1−v1)v2
vout , w11 = v1v2
vout , and βj = vj/vout
(Lean 4 xor2_biased_parseval). Our exact integer certifier certifies∆ XOR2 > 0on the
compact interior[ 1
64 ,63
64 ]2 in1 ,250boxes (0unresolved, minimum lower bound >0.00278) at
C= 6.50,a= 6.90.
• 5 irreducible 3-bit classes(104 functions total): EXACT1 (22), MAJ3 (23), EQAND
(24), class 25 (25), and general biasedMUX(x2,x1,x0)( 27). To certify these on the compact
interior[ 1
8 ,7
8 ]3 in exact 64-bit integer intervals without1/Vout wrapping or square roots,
multiplying∆ G byVout >0underW(p) =C+a(g(p)−1)yields thedivision-free identity
Vout∆G =
2∑
j=0
Pj
(
(C−a)v j+ah2(pj)
)
−
(
(C−a)V out +ah2(pout)
)
+η(Vout)−
∑
S̸=∅
η
(ˆ˜G(S)2)
,
where every discrete partial derivativeDS(p¯S)and pivot probability Pj(p−j) = P[G(xj→1) ̸=
G(xj→0)]is strictly multilinear and therefore attains its exact box extrema at the vertices of
each 3D subcube.
Remark 8.1(Explicit scope boundary forXOR2 and irreducible 3-bit gates).Unlike Theorems 5.1
and 6.1—where our analytic boundary bounds and zero-gap interval strips prove∆>0on ALL
of(0 ,1)2 and[0 ,1]2—the certifications forXOR2 ([ 1
64 ,63
64 ]2) and the 5 irreducible 3-bit classes
([1
8 ,7
8 ]3) are restricted to compact interiors. Because Theorem 2.3(i) requires∆G ≥0on the
entire open cube(0 ,1)d, Table 1 provides strong exact interior evidence (with dense sampling
down topi ∈{0.002,0.998}giving slack≥+0.0101) rather than a completed global FEI theorem
for arbitrary 3-bit gate formulas; extending the analytic 3D corner strips to(0,1)3 \[1
8 ,7
8 ]3 and
(0,1) 2 \[ 1
64 ,63
64 ]2 forXOR 2 remains an explicit follow-up task.
9 Formal Verification, Reproducibility, and Open Problems
All formal and computational artifacts are publicly released under the MIT license athttps:
//github.com/lluiseriksson/fei-bellman-lyapunov:
13

--- Page 14 ---
•lean/FEILyapunovCore.lean : 21 standalone Lean 4.36.0 theorems covering the discrete
algebraic, structural induction, golden-ratioZ[
√
5], 2-node exact-integerRODT, FWHT, and
256-function 3-bit NPN classification core (0 sorry, 0 warnings, 0 Classical.choice, 0
Lean.ofReduceBool), verified automatically by GitHub Actions CI (Run#46670579089; full
axiom audit indata/lean_axioms_audit.txt).
•python/verify_fei_lyapunov.py : AST-audited ( 0 float literals, 0 float() calls, 0
math/numpy/scipy imports) exact 64-bit outward-rounded integer interval verifier certify-
ing Theorems 5.1–7.1 and Table 1 (data/verification_summary.json, master_sha256:
8abaa790bfaf061bf9d5bca0a8e5506c6f12750d2f9d7ad279ae0c34210632f7), plus exact integer FWHT
cross-checks onAND2(OR2)( γ = 32/21), lex(3/8)( γ = 4/3), and a 7-bitRODT (γ = 49/32).
•python/test_fei_lyapunov.py : 8-test adversarial pytest suite including falsification checks
(confirming C = 6.40violates∆ AND2 at( ϕ,ϕ)) and exact central-difference audits of all analyt-
ical interval gradient enclosures (and2_grad_iv, mux_half_grad_iv, _rodt_edge_grad_iv).
We conclude with three concrete open problems suggested directly by our Bellman–Lyapunov
framework:
Open Problem 9.1(Exact value of C∗
ROF and C∗
RODT).Close the remaining0 .014-bit gap
6.454784 < C∗
ROF ≤6.469(and4 .239468 < C∗
RODT ≤4.257): is Hod’s constant6.454784 ... the
exact supremum of all read-once formulas, or does an asymmetric heterogeneous read-once tree
strictly exceed6.454784?
Open Problem 9.2(Higher-arity gates and the general FEI conjecture).Does our two-term
elementary potential W0(p) = C + a(g(p) −1)(or a finite-parameter refinement) satisfy the
heterogeneous product-measure contraction inequality(6) globally on(0 ,1)d for all3-bit and4-bit
Boolean gates, or does there exist ad-bit non-read-once gateG that violatesW0 at C = 6.472and
thereby improves upon Hod’s best known lower boundC >6.454784for general Boolean functions?
Open Problem 9.3(Bellman–Lyapunov potentials for read-k decision trees and quantum FEI).
Can the randomized-protocol boundH[ ˆf2] ≤9kI[f]of Wan–Wright–Wu [9] for read-k decision
trees be sharpened to(4 .257 + o(1))k or sublinear ink via correlated-bias Bellman potentials,
and does a non-commutative Lyapunov potential govern the quantum Fourier Entropy–Influence
conjecture for unitary circuits?
AI Assistance and Governance Disclosure
Authored by Lluis Eriksson with AI-assisted mathematical synthesis, formal Lean 4.36.0 proving,
exact zero-float integer interval verification, and manuscript drafting using Google Antigravity.
All formal proofs and exact integer interval certificates are independently reproducible from the
companion repository under the MIT license; manuscript licensed under CC-BY-4.0.
References
[1] Sourav Chakraborty, Raghav Kulkarni, Satyanarayana V. Lokam, and Nitin Saurabh. Upper
bounds on Fourier entropy.Theoretical Computer Science, 654:92–112, 2016.
[2] Ehud Friedgut and Gil Kalai. Every monotone graph property has a sharp threshold.Proceedings
of the American Mathematical Society, 124(10):2993–3002, 1996.
[3] Rani Hod. Improved lower bounds for the Fourier entropy/influence conjecture via lexicographic
functions, 2017. arXiv:1711.00762 [math.CO].
[4] Esty Kelman, Guy Kindler, Noam Lifshitz, Dor Minzer, and Muli Safra. Towards a proof of the
Fourier–entropy conjecture?Geometric and Functional Analysis, 30:1097–1138, 2020.
14

--- Page 15 ---
[5] Ryan O’Donnell.Analysis of Boolean Functions. Cambridge University Press, 2014.
[6] Ryan O’Donnell and Li-Yang Tan. A composition theorem for the Fourier entropy–influence
conjecture. InProceedings of the 40th International Colloquium on Automata, Languages and
Programming (ICALP), pages 780–791, 2013.
[7] Ryan O’Donnell, John Wright, and Yuan Zhou. The Fourier entropy–influence conjecture for
certain classes of Boolean functions. InProceedings of the 38th International Colloquium on
Automata, Languages and Programming (ICALP), pages 330–341, 2011.
[8] Yitzchak Shmalo. Read-once formulas and a question of Han on the Fourier entropy–influence
conjecture, 2026. Preprint, November 2026 (proving coordinate-splitting drop<5 + ln 4nats
≈9.2135bits).
[9] Andrew Wan, John Wright, and Chenggang Wu. Decision trees, protocols and the entropy–
influence conjecture. InProceedings of the 5th Conference on Innovations in Theoretical
Computer Science (ITCS), pages 67–80, 2014.
15
