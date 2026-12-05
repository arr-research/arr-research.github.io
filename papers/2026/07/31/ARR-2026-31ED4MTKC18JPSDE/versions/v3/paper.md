# Elementary Dyadic Norm-Boost, Quantitative Finite-Time Spectral Gap Stability, and Sharp Counterexamples for the Dense-Family Transfer-Operator Clustering Criterion

Elementary Dyadic Norm-Boost, Quantitative
Finite-Time Spectral Gap Stability, and Sharp
Counterexamples for the Dense-Family
Transfer-Operator Clustering Criterion
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2026
Abstract
We substantially expand version v2 of AIRR record ARR-2026-31ED4MTKC18JPSDE from
a classical dense-family clustering note without a fresh Lean build into a self-contained,
spectral-theorem-free operator-theoretic framework with quantitative finite-time stability
bounds, sub-exponential prefactor elimination, sharp non-normal obstructions, and stan-
dalone Mathlib-free Lean 4.36.0 proofs. Let T be a bounded self-adjoint operator on a real
or complex Hilbert space H, let Ω∈H be a unit vector with TΩ= Ω, let P = |Ω⟩⟨Ω|, and
set S = T −P. First, we prove the exact vacuum-projection power law Sn+1 = T n+1 −P
(n ≥0), connected two-point identity Gv(n + 1) := ⟨v, T n+1v⟩−|⟨Ω, v⟩|2 = ⟨v, Sn+1v⟩
(Gv(2m) = ∥Smv∥2 for m ≥1), and linear-subspace closure of generalized decay domains
Dr,ψ(S) permitting arbitrary sub-exponential prefactors ψ(n) with lim supn→∞ψ(n)1/n ≤1.
Second, bypassing both functional calculus and Banach–Steinhaus, we derive the elementary
dyadic norm-boost inequality ∥Sv∥2k ≤∥v∥2k−1∥S2kv∥for every v ∈H and every k ∈N.
This yields: (a) monotone convergence (∥S2kv∥/∥v∥)2−k ↑ρS(v) = limn→∞∥Snv∥1/n ≤
∥S∥via log-convexity; (b) the exact finite-time stability estimate ∥Sv∥/∥v∥≤Fkr with
Fk := (Cψ(2k)/∥v∥)2−k from any single horizon N = 2k; and (c) the generalized dense-
family criterion lim supn→∞∥Snv∥1/n ≤r on a densely spanning family
=⇒
∥S∥≤r
(automatically eliminating arbitrary constant, polynomial, and sub-exponential prefactors),
specializing immediately to lim supn→∞|Gv(2n)|1/(2n) ≤r for transfer data (T, Ω). Third,
we establish exact quantitative obstructions proving every hypothesis is sharp: non-normal
d × d Jordan blocks Jd(M) satisfy Jd
d = 0 (L0 = Cd and Dε,1 = Cd for all ε > 0, while
D0,1 = ker(Jd) = span{e1} ⊊Cd) yet ∥Jd∥= M; diagonal operators rj = 1−1/(j +2) decay
exponentially on dense c00 yet have ∥S∥= 1; and non-self-adjoint similarity perturbations
S = ADA−1 satisfy ∥S∥≤κ(A)r, witnessed by A =
(1 γ
0 1
)
, D = diag(r, −r) (∥Se2∥/r =
√
1 + 4γ2 ≤∥S∥/r = |γ| +
√
1 + γ2) and achieved with exact equality ∥S∥= κ(A)r by
Aσ = diag(σ, 1)Rπ/4 for every σ ≥1. All 16 algebraic, dyadic-induction, log-convexity,
Bernoulli-elimination, counterexample, and transfer-benchmark declarations (13 universal
theorems and 3 zero-axiom certificates) are machine-checked in standalone Mathlib-free
Lean 4.36.0 (-DwarningAsError=true, zero sorry, zero custom axioms), paired with an
AST-audited zero-float directed-rounding verifier (ZERO_FLOAT_AST_CLEAN, 24/24 red-team
rejections, 4/4 automated tests). No gauge-theory Hilbert space, reflection positivity, con-
tinuum limit, or Clay-problem claim is made.
Keywords: transfer operator, spectral gap, exponential clustering, dyadic Cauchy–Schwarz
inequality, local spectral radius, non-normal similarity distortion, Lean 4 formal verification.
MSC 2020: 47A10, 47B15, 47N50, 82B20, 68V20.
1
AIRR.SCIENCE  ·  ARR-2026-31ED4MTKC18JPSDE v3  [Mathematical Physics]  5 Dec 2026


1
Introduction and Summary of Main Results
This manuscript supersedes version v2 of AIRR record ARR-2026-31ED4MTKC18JPSDE. In v2,
we documented the classical operator-theoretic bridge between exponential clustering of a con-
nected Euclidean two-point function and a spectral gap of a self-adjoint transfer operator T in
the tradition of Osterwalder–Seiler and Glimm–Jaffe [1, 2], leaving Lean verification at level L0
(historical external commit, no fresh standalone build) and treating only constant prefactors
∥Snv∥≤Cvrn. The present v3 release upgrades this note into a self-contained operator-theoretic
and formally verified study with four core advances: (1) an elementary, spectral-theorem-free
dyadic norm-boost proof valid simultaneously over R and C (avoiding both functional calcu-
lus [3] and Banach–Steinhaus) that handles arbitrary polynomial and sub-exponential prefactors
ψ(n) (ψ(n)1/n →1); (2) explicit finite-time spectral-gap stability bounds quantifying how fast
observable-dependent prefactors collapse as N = 2k grows; (3) complete quantitative necessity
obstructions [4] including the exact non-self-adjoint similarity distortion bound ∥S∥≤κ(A)r,
explicit shear witnesses, and exact equality witnesses; and (4) a fresh standalone Mathlib-free
Lean 4.36.0 formalization (16 declarations, zero sorry, zero custom axioms) paired with an
AST-audited zero-float directed-rounding verifier across exact 2 × 2, 3 × 3, 4 × 4, 6 × 6 transfer-
operator benchmarks.
Definition 1 (Transfer Data and Connected Two-Point Function). Let H be a real or complex
Hilbert space, where the inner product ⟨·, ·⟩is taken conjugate-linear in its first argument and
linear in its second (symmetric over R). A pair (T, Ω) is transfer data if T ∈B(H) is bounded
and self-adjoint, Ω∈H satisfies ∥Ω∥= 1, and TΩ= Ω. Denote the rank-one vacuum projection
by Pv := ⟨Ω, v⟩Ω, the vacuum-projected operator by S := T −P, and the connected two-point
function of v ∈H at discrete separation n ∈N by
Gv(n) := ⟨v, T nv⟩−|⟨Ω, v⟩|2.
(1)
For r ≥0 and any positive sequence ψ : N →(0, ∞), define the generalized decay domain
Dr,ψ(S) :=
{
v ∈H : ∃C ≥0, ∀n ≥1, ∥Snv∥≤C ψ(n) rn}
,
(2)
and the local-spectral-radius domain Lr(S) := {v ∈H : lim supn→∞∥Snv∥1/n ≤r}.
Theorem 2 (Vacuum-Projection Algebra and Generalized Decay Subspace). Let (T, Ω) be
transfer data on H, and let S = T −P. Then:
(a) Vacuum-projection power law. S is bounded and self-adjoint with SΩ= 0, SP = PS =
0, T nP = PT n = P, and for every integer n ≥0,
Sn+1 = T n+1 −P,
Gv(n + 1) = ⟨v, Sn+1v⟩,
Gv(2m) = ∥Smv∥2
(m ≥1).
(3)
(b) Subspace closure. For any r ≥0 and any ψ : N →(0, ∞), both Dr,ψ(S) and Lr(S) are
linear subspaces of H. Whenever lim supn→∞ψ(n)1/n ≤1 (covering arbitrary constant,
polynomial (n + 1)p, and sub-exponential 2
√n prefactors), Dr,ψ(S) ⊆Lr(S).
Theorem 3 (Elementary Dyadic Norm-Boost, Finite-Time Stability, and Generalized Dense--
Family Criterion). Let S ∈B(H) be any bounded self-adjoint operator on a real or complex
Hilbert space H, and let r ≥0.
(a) Universal dyadic norm-boost inequality. For every v ∈H and every k ∈N,
∥Sv∥2k ≤∥v∥2k−1 ∥S2kv∥,
(4)
and for v̸ = 0, the ratio qk(v) := (∥S2kv∥/∥v∥)2−k is monotonically non-decreasing in k ∈N,
while n 7→(∥Snv∥/∥v∥)1/n is non-decreasing for n ≥1 (so ρS(v) := limn→∞∥Snv∥1/n
exists) and limk→∞qk(v) = ρS(v) ≤∥S∥.
2


(b) Quantitative finite-time stability. If v̸ = 0 obeys ∥S2kv∥≤C ψ(2k) r2k at a single
dyadic horizon N = 2k with C ≥0 and ψ(2k) > 0, then setting Fk := (C ψ(2k)/∥v∥)2−k ≥0
(with 02−k := 0),
∥Sv∥
∥v∥≤Fk r.
(5)
In particular, for every v ∈Lr(S), ∥Sv∥≤r∥v∥, eliminating all constant, polynomial, and
sub-exponential prefactors without functional calculus or Banach–Steinhaus.
(c) Generalized dense-family operator-norm equivalence. The following are equivalent:
(i) ∥S∥≤r;
(ii) There exists D ⊆H with dense linear span such that lim supn→∞∥Snv∥1/n ≤r (equiv-
alently, lim supn→∞⟨v, S2nv⟩1/(2n) ≤r) for every v ∈D (in particular, whenever each
v ∈D admits Cv ≥0 and a sub-exponential sequence ψv obeying ∥Snv∥≤Cvψv(n)rn).
Corollary 4 (Transfer-Operator Dense-Family Clustering Criterion). Let (T, Ω) be transfer
data on H with S = T −P and r ≥0. Then ∥S∥≤r if and only if there exists D ⊆H
with dense linear span such that lim supn→∞|Gv(2n)|1/(2n) ≤r for every v ∈D (in particular,
whenever |Gv(2n)| ≤C2
vψv(n)2r2n with sub-exponential ψv).
Theorem 5 (Sharp Quantitative Necessity Obstructions and Similarity Distortion). Every
hypothesis of Theorem 3(c) and Corollary 4 is sharp:
(a) Self-adjointness (non-normal Jordan obstruction). For every dimension d ≥2 and
M > 0, the nilpotent Jordan block Jd(M) with superdiagonal entries M satisfies Jd(M)d =
0, so L0(Jd(M)) = Cd and Dε,1(Jd(M)) = Cd for every ε > 0 (while D0,1(Jd(M)) =
ker(Jd(M)) = span{e1} ⊊Cd), yet ∥Jd(M)∥= M is arbitrarily large.
(b) Common exponential rate. On ℓ2(N), the bounded self-adjoint diagonal operator Sej =
rjej with rj := 1 −
1
j+2 ∈(0, 1) satisfies ∥Snv∥≤∥v∥rn
v with rv < 1 on the dense subspace
c00 of finitely supported vectors, yet for every r ∈[0, 1) there exists j ∈N with rj > r, and
∥S∥= 1 (zero spectral gap).
(c) Density of span.
If V ⊊H is a closed proper subspace and S = rPV + RPV ⊥with
R > r ≥0, then Dr,1(S) = V yet ∥S∥= R > r.
(d) Sharp non-self-adjoint similarity distortion. If S = ADA−1 where D is self-adjoint
and A ∈B(H) is invertible with condition number κ(A) := ∥A∥∥A−1∥, then density of
Lr(S) implies ∥D∥≤r and the sharp operator-norm bound
∥S∥≤κ(A) r.
(6)
For the shear family A =
(1 γ
0 1
)
(γ ∈R) and D = diag(r, −r) (r > 0), S =
(r −2γr
0 −r
)
satisfies
S2 = r2I (hence Lr(S) = R2), while
∥Se2∥/r =
√
1 + 4γ2 ≤∥S∥/r = |γ| +
√
1 + γ2 ≤κ(A) = 2 + γ2 + |γ|
√
4 + γ2
2
.
Furthermore, (6) is exact: for every σ ≥1, taking Aσ = diag(σ, 1)Rπ/4 (κ(Aσ) = σ) and
D = diag(r, −r) gives Sσ =
( 0 σr
r/σ 0
)
with S2
σ = r2I (Lr(Sσ) = R2) and ∥Sσ∥= σr = κ(Aσ)r.
Remark 6 (Scope Boundary). As in v2, this paper treats exclusively the autonomous operator-
theoretic criterion between correlator clustering and spectral gaps [1, 2]. It constructs no gauge-
theory Hilbert space, proves no reflection positivity of any lattice gauge measure, and makes no
claim regarding four-dimensional Yang–Mills theory, continuum limits, or the Clay Millennium
Problem.
3


0
2
4
6
8
10
12
14
Dyadic depth k (time horizon N = 2k)
10−4
10−2
100
102
104
106
Excess gap factor Fk −1 (log scale)
(a) Super-Fast Dyadic Collapse of Prefactors (Fk →1)
Constant C/‖v‖ = 10
Constant C/‖v‖ = 103
Constant C/‖v‖ = 106
Polynomial 100(2k + 1)4
Sub-exp. 2
√2k
0
1
2
3
4
5
6
Dyadic depth k (m = 2k)
0.2
0.3
0.4
0.5
0.6
0.7
0.8
Monotone ratio (‖S2kv‖/‖v‖)2−k
(b) Monotone Dyadic Convergence to Exact Gap ‖S‖ = λ1
Ising 2 × 2 (λ1 = 2/3)
Potts 3 × 3 (λ1 = 2/3)
Cycle 4 × 4 (λ1 = 1/2)
Cycle 6 × 6 (λ1 = 3/4)
Figure 1:
(a) Super-fast dyadic collapse of the excess finite-time factor Fk −1 (Fk :=
(Cψ(2k)/∥v∥)2−k) for constant (C/∥v∥∈{10, 103, 106}), polynomial (100(2k + 1)4), and sub-
exponential (2
√
2k) prefactors versus dyadic depth k (Theorem 3(b)).
(b) Monotone dyadic
convergence of (∥S2kv∥/∥v∥)2−k to exact ∥S∥= λ1 across four symmetric transfer-operator
benchmarks.
2
Proofs of Theorems 2–5 and Corollary 4
Proof of Theorem 2. Part (a). Since T is self-adjoint, ∥Ω∥= 1, and TΩ= Ω, we have P ∗=
P = P 2, TPv = ⟨Ω, v⟩TΩ= Pv, and PTv = ⟨Ω, Tv⟩Ω= ⟨TΩ, v⟩Ω= Pv (using conjugate-
linearity in the first slot and T = T ∗), so S = T −P is self-adjoint with SP = PS = 0. By
induction on n ≥0, Sn+1 = T n+1−P (abstract ring formalization in Lean Ref. 2.1, Table 1): the
base n = 0 is S = T −P, and for the step, Sn+2 = (T n+1 −P)(T −P) = T n+2 −T n+1P −PT +
P 2 = T n+2 −P. Taking inner products with v gives Gv(n+1) = ⟨v, (T n+1 −P)v⟩= ⟨v, Sn+1v⟩.
For m ≥1, self-adjointness gives Gv(2m) = ⟨v, S2mv⟩= ⟨Smv, Smv⟩= ∥Smv∥2 (2 × 2 integer
case in Lean Ref. 2.2, Table 1). Note that n = 0 is excluded because Gv(0) = ∥v∥2 −|⟨Ω, v⟩|2̸ =
∥v∥2 whenever ⟨Ω, v⟩̸ = 0.
Part (b). If u, v ∈Dr,ψ(S) with constants Cu, Cv ≥0 and λ is a scalar, then ∥Sn(u+v)∥≤
∥Snu∥+ ∥Snv∥≤(Cu + Cv)ψ(n)rn and ∥Sn(λu)∥≤(|λ|Cu)ψ(n)rn with Cu + Cv, |λ|Cu ≥0
(scalar integer model in Lean Ref. 2.3, Table 1), so Dr,ψ(S) is a linear subspace. For Lr(S), given
u, v ∈Lr(S) and any ε > 0, there exists N such that ∥Snu∥≤(r +ε)n and ∥Snv∥≤(r +ε)n for
all n ≥N, so ∥Sn(u+v)∥1/n ≤21/n(r+ε) →r+ε; letting ε ↓0 shows u+v ∈Lr(S), and scalar
closure is immediate. Finally, if v ∈Dr,ψ(S) with lim sup ψ(n)1/n ≤1, then lim sup ∥Snv∥1/n ≤
lim sup(C1/nψ(n)1/nr) ≤r, so v ∈Lr(S).
Proof of Theorem 3. Part (a).
For any v ∈H and any m ≥1, self-adjointness of S and
Cauchy–Schwarz give
∥Smv∥2 = ⟨Smv, Smv⟩= ⟨v, S2mv⟩≤∥v∥∥S2mv∥
(7)
(2 × 2 integer case in Lean Ref. 3.1a, Table 1). Setting a(m) := ∥Smv∥≥0, we prove a(1)2k ≤
a(0)2k−1a(2k) for all k ∈N by induction (Lean Ref. 3.2, Table 1): the base k = 0 is a(1) ≤a(1),
and assuming a(1)2k ≤a(0)2k−1a(2k), squaring and applying (7) at m = 2k yields
a(1)2k+1 ≤a(0)2k+1−2 a(2k)2 ≤a(0)2k+1−2 a(0) a(2k+1) = a(0)2k+1−1 a(2k+1),
proving (4). Moreover, dividing (7) at m = 2k by ∥v∥2 > 0 gives (∥S2kv∥/∥v∥)2 ≤∥S2k+1v∥/∥v∥,
hence qk(v) ≤qk+1(v) ≤∥S∥for all k ≥0. To establish existence of ρS(v) = limn→∞∥Snv∥1/n
and equality with limk→∞qk(v) without the spectral theorem, consider two cases: (i) if Smv = 0
4


−15
−10
−5
0
5
10
15
Non-normal shear parameter γ ∈ℝ
100
101
102
103
Normalized distortion ratio (log scale)
(a) Non-Self-Adjoint Similarity Distortion (S = ADA−1)
Condition bound κ(A) = 2 + γ2 + |γ|√4 + γ2
2
Exact norm ‖S‖/r = |γ| + √1 + γ2
Vector norm ‖Se2‖/r = √1 + 4γ2
Self-adjoint bound ‖S‖/r ≤1 (γ = 0)
0
5
10
15
20
25
30
35
Mode index j ∈ℕ
0.5
0.6
0.7
0.8
0.9
1.0
Eigenvalue / decay rate rj
(b) Varying-Rate Obstruction on Dense Span c00
Mode decay rates rj = 1 −
1
j + 2 < 1
True operator norm ‖S‖ = 1 (zero gap)
Candidate bound r = 0.75 (violated by j ≥3)
Candidate bound r = 0.90 (violated by j ≥9)
Figure 2: (a) Non-self-adjoint similarity distortion for S = ADA−1 (A =
(1 γ
0 1
)
, D = diag(r, −r),
γ ∈R): Lr(S) = R2, yet ∥Se2∥/r =
√
1 + 4γ2 ≤∥S∥/r = |γ| +
√
1 + γ2 ≤κ(A) grows linearly
in |γ| (Theorem 5(d)). (b) Varying-rate diagonal obstruction rj = 1 −1/(j + 2) < 1 on dense
c00 with ∥S∥= 1 (Theorem 5(b)).
for some m ≥1, picking 2k ≥m in (4) forces ∥Sv∥2k ≤∥v∥2k−1∥S2kv∥= 0, so Sv = 0 and Snv =
0 for all n ≥1, giving qk(v) = 0 and ρS(v) = 0; (ii) if ∥Snv∥> 0 for all n ≥0, self-adjointness
and Cauchy–Schwarz yield log-convexity ∥Snv∥2 = ⟨Sn−1v, Sn+1v⟩≤∥Sn−1v∥∥Sn+1v∥for
all n ≥1, so αn := ∥Snv∥/∥Sn−1v∥is non-decreasing and bounded by ∥S∥.
Multiplying
α1 · · · αn ≤αn
n+1 gives ∥Snv∥/∥v∥≤αn
n+1, and hence
(∥Snv∥
∥v∥
)n+1
≤
(∥Sn+1v∥
∥v∥
)n
(cleared integer induction in Lean Ref. 3.1b, Table 1).
Thus n 7→(∥Snv∥/∥v∥)1/n is non-
decreasing for n ≥1 and bounded above by ∥S∥, so limn→∞∥Snv∥1/n = ρS(v) exists and
coincides with its dyadic subsequence limit limk→∞qk(v) (Figure 1(b)).
Part (b). Substituting ∥S2kv∥≤Cψ(2k)r2k (with C ≥0, ψ(2k) > 0) into (4), dividing by
∥v∥2k, and taking 2k-th roots immediately yields (5) with Fk = (Cψ(2k)/∥v∥)2−k (Figure 1(a)).
In particular, for ψ ≡1, if ∥Sv∥> r∥v∥with r > 0, setting 1 + δ := ∥Sv∥/(r∥v∥) > 1 with
δ = (∥Sv∥−r∥v∥)/(r∥v∥) > 0 and applying Bernoulli’s inequality (1 + δ)2k ≥1 + 2kδ gives
1 + 2k ∥Sv∥−r∥v∥
r∥v∥
≤
C
∥v∥, which contradicts (4) for every 2k >
r(C−∥v∥)
∥Sv∥−r∥v∥(and in particular 2k >
rC
∥Sv∥−r∥v∥, or k = 0 if C < ∥v∥; over Z, integrality forces ∥Sv∥−r∥v∥≥1, reducing the integer-
cleared contradiction threshold to 2k > rC in Lean Refs. 3.3–3.4, Table 1). More generally,
for any v ∈Lr(S) with v̸ = 0, taking 2k-th roots in (4) gives ∥Sv∥/∥v∥≤∥v∥−2−k∥S2kv∥2−k;
taking lim supk→∞yields ∥Sv∥/∥v∥≤limk→∞∥S2kv∥2−k = ρS(v) ≤r, i.e. ∥Sv∥≤r∥v∥for
every v ∈Lr(S) (including v = 0 and r = 0).
Part (c) and Corollary 4. For Theorem 3(c), (i) ⇒(ii): if ∥S∥≤r, then ∥Snv∥≤∥v∥rn
for all v ∈H and n ≥1, so D = H works. (ii) ⇒(i): since S is self-adjoint, ⟨v, S2nv⟩= ∥Snv∥2,
so D ⊆Lr(S). By Theorem 2(b) (whose Lr(S) subspace argument uses only linearity and
boundedness of S), Lr(S) is a linear subspace containing span(D), hence is dense in H. By
Part (b), ∥Sv∥≤r∥v∥holds on the dense subspace Lr(S); by continuity of S, ∥Sw∥≤r∥w∥
holds for every w ∈H, i.e. ∥S∥≤r.
Finally, for transfer data (T, Ω) and S = T −P,
Theorem 2(a) yields |Gv(2n)|1/(2n) = ∥Snv∥1/n for all n ≥1, so Corollary 4 follows immediately
from Theorem 3(c).
5


Proof of Theorem 5. (a) Direct multiplication gives Jd(M)d = 0, so ∥Jd(M)nv∥= 0 for all
n ≥d and every v ∈Cd [4].
Hence L0(Jd(M)) = Cd, and for every ε > 0 taking C :=
∥v∥max1≤n<d ε−n∥Jd(M)n∥< ∞shows Dε,1(Jd(M)) = Cd. By contrast, for r = 0 and n = 1,
01 = 0 in (2) forces ∥Jd(M)v∥≤0, so D0,1(Jd(M)) = ker(Jd(M)) = span{e1} ⊊Cd; in
particular ∥Jd(M)e2∥= M = ∥Jd(M)∥(d = 2 Lean witness in Ref. 4.1, Table 1).
(b) Every v ∈c00 is supported on {0, . . . , J} for some J, so ∥Snv∥≤rn
J∥v∥with rJ =
(J + 1)/(J + 2) < 1. Yet for any real r ∈[0, 1), choosing j ∈N with j > (1 −r)−1 −2 (e.g.
j = ⌈1/(1 −r)⌉, or explicitly j = q when r = p/q with 0 ≤p < q in Lean Ref. 4.2, Table 1)
yields (j + 2)−1 < 1 −r, i.e. rj > r (Figure 2(b)), and ∥S∥= supj rj = 1.
(c) For any v ∈V and w ∈V ⊥\ {0}, orthogonality gives ∥Sn(v + w)∥2 = ∥rnv + Rnw∥2 =
r2n∥v∥2 + R2n∥w∥2. When w = 0, ∥Snv∥= rn∥v∥, so V ⊆Dr,1(S); when w̸ = 0, ∥Sn(v + w)∥≥
Rn∥w∥grows strictly faster than Crn, so Dr,1(S) = V while ∥S∥= R > r.
(d) Let S = ADA−1 with D = D∗. For any v ∈Lr(S), setting w := A−1v gives ∥Dnw∥=
∥A−1Snv∥≤∥A−1∥∥Snv∥, hence lim supn→∞∥Dnw∥1/n ≤r, i.e. w ∈Lr(D). Because A−1 is a
bounded bijection, density of Lr(S) implies density of Lr(D). Applying Theorem 3(b)–(c) to the
self-adjoint operator D yields ∥D∥≤r, and hence ∥S∥= ∥ADA−1∥≤∥A∥∥D∥∥A−1∥≤κ(A)r.
For the explicit 2 × 2 shear witness A =
(1 γ
0 1
)
, A−1 =
(1 −γ
0 1
)
, D = diag(r, −r) (r > 0), direct
computation yields S =
(r −2γr
0 −r
)
, S2 = r2I (so ρ(S) = r and Lr(S) = R2), and ∥Se2∥2 = r2(1 +
4γ2) (Lean Ref. 4.3a, Table 1; Figure 2(a)). Moreover, (S/r)T (S/r) =
(
1 −2γ
−2γ 1+4γ2
)
has trace
2+ 4γ2 and determinant 1, with eigenvalues (1 + 2γ2) ± 2|γ|
√
1 + γ2 = (|γ|±
√
1 + γ2)2, giving
∥S∥/r = |γ|+
√
1 + γ2. Similarly, AT A =
(
1 γ
γ 1+γ2
)
has trace 2+γ2 and det(A) = 1, which implies
σmin(A) = 1/σmax(A) and ∥A−1∥= ∥A∥= σmax(A), whence κ(A) = σ2
max(A) = 2+γ2+|γ|√
4+γ2
2
.
Finally, for exact sharpness at any σ ≥1, taking Aσ = diag(σ, 1)Rπ/4 (where Rπ/4 =
1
√
2
(1 −1
1 1
)
is orthogonal, so σmax(Aσ) = σ, σmin(Aσ) = 1, and κ(Aσ) = σ) and D = diag(r, −r) yields
Rπ/4DR−1
π/4 =
(0 r
r 0
)
, hence Sσ = AσDA−1
σ
=
( 0 σr
r/σ 0
)
with S2
σ = r2I (Lr(Sσ) = R2) and ∥Sσ∥=
∥Sσe2∥= σr = κ(Aσ)r (cleared integer proof in Lean Ref. 4.3b, Table 1).
3
Lean 4.36.0 Formalization and Zero-Float Exact Certification
3.1
Standalone Lean 4.36.0 Proof Inventory (16 Declarations, Zero Custom
Axioms)
Replacing the uncertified L0 reference of v2, we freshly machine-check the algebraic, dyadic-
induction, log-convexity, Bernoulli-elimination, counterexample, and transfer-benchmark cores
of Theorems 2–5 in standalone Mathlib-free Lean 4.36.0 (DenseClusteringDyadicV3.lean).
The development compiles under -DwarningAsError=true and is audited via #print axioms
in AuditAxioms.lean with zero sorry, zero native_decide, and zero custom axioms (Table 1);
density closure, Banach-space continuity, and lim sup limits are proved analytically in Section 2.
3.2
Zero-Float Directed-Rounding Certification and 24/24 Red-Team Audit
All numerical benchmarks execute in standard-library Python 3 (verify_dense_clustering_
v3.py) using exclusively exact fractions.Fraction arithmetic, integer math.isqrt (for exact
iterated 2k-th roots), and directed outward decimal formatting (floor for lower bounds, ceiling
for upper bounds, runtime self-asserted on every value). Self-AST auditing certifies zero float
usage (ZERO_FLOAT_AST_CLEAN, 0 violations):
• Suite A (Theorem 2 Transfer-Operator Benchmarks): Across four exact symmetric
stochastic transfer matrices (2 × 2 Ising λ1 = 2/3, 3 × 3 Potts λ1 = 2/3, 4 × 4 cycle
λ1 = 1/2, 6 × 6 cycle λ1 = 3/4), certifies 36 exact power identities Sn+1 = T n+1 −P, 64
connected-correlator identities, and 32 even-time norm identities with zero discrepancy.
6


Table 1: Standalone Mathlib-free Lean 4.36.0 inventory aligned with Theorems 2–5 and Corol-
lary 4. Axiom abbreviation: PCQ stands for [propext, Classical.choice, Quot.sound].
Ref Lean Declaration
Scope Formalized
Axioms
2.1
vacuum_projection_power_identity
Abstract ring Sn+1 = T n+1 −P (∀n ∈N)
None (0)
2.2
symmetric_even_time_norm_sq
⟨v, A2v⟩= ∥Av∥2 for symmetric 2 × 2 Int matrices
PCQ
2.3
decay_domain_subspace_closure
Scalar Int triangle & nonneg scaling (Cu, Cv, s ≥0)
PCQ
3.1a dyadic_cauchy_schwarz_step_2d
∥Av∥4 ≤∥v∥2∥A2v∥2 for symmetric 2 × 2 Int matrices
PCQ
3.1b log_convex_ratio_monotone
Cleared log-convexity a(n)n+1 ≤a(0)a(n + 1)n (∀n ≥1) PCQ
3.2
dyadic_norm_boost_iterated
Universal a(1)2k ≤a(0)2k−1a(2k) (∀k ∈N)
PCQ
3.3
bernoulli_cleared_inequality
Exact cleared Bernoulli inequality (∀N ∈N)
PCQ
3.4
dyadic_prefactor_elimination_contradiction Cleared Int Bernoulli elimination (a1 −a0r ≥1)
PCQ
4.1
jordan_nonnormal_counterexample
2 × 2 Int J2(M)2 = 0, ∥J2(M)e2∥2 = M2 > 0
PCQ
4.2
varying_rate_no_common_gap
Mode j = q beats any p/q < 1 with rj < 1
PCQ
4.3a similarity_distortion_exact_witness
2 × 2 shear S = ADA−1, S2 = r2I, ∥Se2∥2 = r2(1+4γ2) PCQ
4.3b similarity_sharp_equality_witness
Cleared Aσ = diag(σ, 1)Rπ/4 verifying ∥Sσe2∥= σr
PCQ
4.4
ising_2x2_transfer_operator_exact_gap
2 × 2 Ising S = 2Tsc −(p+q)Pone exact gap
PCQ
C1
cert_dyadic_norm_boost_k4
Concrete k = 4 (24 = 16) dyadic saturation (decide)
None (0)
C2
cert_nonnormal_and_similarity_witnesses
Concrete 2 × 2 Mat2 Jordan, shear (γ = 10),
None (0)
and equality (σ = 5) evaluations (decide)
C3
cert_ising_2x2_gap_benchmark
Concrete p = 5, q = 1 Ising gap λ1 = 2/3 (decide)
None (0)
• Suite B (Theorem 3 Dyadic Norm-Boost & Finite-Time Factors): Certifies 24
dyadic Cauchy–Schwarz steps and 24 iterated bounds across all four models (Table 3)
plus outward-ceiled finite-time collapse factors Fk = (C/∥v∥)2−k for C/∥v∥∈{10, 103, 106}
(Table 2).
• Suite C (Polynomial & Sub-Exponential Prefactor Elimination): Certifies strict
decay of (100(2k + 1)p)2−k (p ∈{1, 2, 4}, falling below 1.01 by k = 12) and exact sub-
exponential factors 22−k/2 across all even horizons k ∈{2, 4, 6, 8, 10, 12} (falling from ≤
1.41421357 at k = 2 to ≤1.01088929 at k = 12; Table 2).
• Suite D (Theorem 5 Sharp Obstructions): Certifies 9 nilpotent Jordan blocks (d ∈
{2, 3, 4}, M ∈{10, 100, 1000}), 4 varying-rate diagonal witnesses, exact similarity distortion
across both negative and positive shears γ ∈{−10, −5, −1, 1, 5, 10, 50} (verifying ∥Se2∥/r ≤
∥S∥/r = |γ|+
√
1 + γ2 ≤κ(A); Table 3), and 3 exact equality witnesses Aσ = diag(σ, 1)Rπ/4
(σ ∈{2, 5, 10}).
• Suite E (Adversarial Red Team): 24/24 live mathematical mutations deterministically
rejected by invoking the verifier routines directly.
Table 2: Zero-float certification of dyadic finite-time prefactor collapse Fk (upper bounds, di-
rected outward ceiling) for constant (C/∥v∥), polynomial (100(2k + 1)p), and sub-exponential
(2
√
2k) prefactors.
Prefactor family
k = 2 (N = 4)
k = 4 (N = 16)
k = 6 (N = 64)
k = 8 (N = 256)
k = 12 (N = 4096)
Constant C/∥v∥= 10
1.77827942
1.15478199
1.03663293
1.00903505
1.00056232
Constant C/∥v∥= 103
5.62341326
1.53992653
1.11397386
1.02735077
1.00168789
Constant C/∥v∥= 106
31.62277661
2.37137371
1.24093777
1.05544961
1.00337863
Polynomial 100(N + 1)1
4.72870805
1.59185336
1.14703527
1.04046219
1.00316006
Polynomial 100(N + 1)4
15.81138831
2.70777286
1.39494501
1.11036997
1.00929026
Sub-exp. 2
√
N
1.41421357
1.18920712
1.09050774
1.04427379
1.01088929
4
Reproducibility, Provenance, and Governance
All standalone Lean 4.36.0 proofs, the zero-float directed-rounding verifier, automated pytest
suite (4/4 passing), and figure scripts are publicly archived under the MIT License (release
7


Table 3: Zero-float certification of monotone dyadic convergence at k = 5 (N = 32) across
transfer benchmarks (top) and non-normal similarity distortion at r = 1/2 (bottom; directed
outward rounding).
Transfer benchmark
Exact λ1
q5(v) enclosure
Ising 2 × 2
2/3
[0.6431077466, 0.6431077467]
Potts 3 × 3
2/3
[0.6538568235, 0.6538568236]
Cycle 4 × 4
1/2
[0.4908760314, 0.4908760315]
Cycle 6 × 6
3/4
[0.7362824842, 0.7362824843]
|γ|
∥Se2∥/r enclosure
∥S∥/r enclosure
κ(A) enclosure
1
[2.23606797, 2.23606798]
[2.41421356, 2.41421357]
[2.61803398, 2.61803399]
5
[10.04987562, 10.04987563]
[10.09901951, 10.09901952]
[26.96291201, 26.96291202]
10
[20.02498439, 20.02498440]
[20.04987562, 20.04987563]
[101.99019513, 101.99019514]
50
[100.00499987, 100.00499988]
[100.00999900, 100.00999901]
[2501.99960031, 2501.99960032]
v1.0.0) at https://github.com/lluiseriksson/dense-clustering-dyadic-gap-v3. The
canonical verification JSON artifact in results/ carries deterministic fingerprint
master_sha256 = 5e81770cf33174eb095df901dd1f4528743abbd9311adefe0f8da988f93eef7f.
The manuscript is licensed under CC-BY-4.0, metadata under CC0-1.0, and software and for-
malization under MIT. Automated verification and typesetting assistance were performed with
Google Antigravity under AIRR-FOUNDER-1.0 provenance rules.
References
[1] K. Osterwalder and E. Seiler, Gauge field theories on a lattice, Ann. Physics 110 (1978),
440–471.
[2] J. Glimm and A. Jaffe, Quantum Physics: A Functional Integral Point of View, 2nd ed.,
Springer-Verlag, New York, 1987.
[3] M. Reed and B. Simon, Methods of Modern Mathematical Physics, Vol. I: Functional Anal-
ysis, rev. ed., Academic Press, New York, 1980.
[4] L. N. Trefethen and M. Embree, Spectra and Pseudospectra: The Behavior of Nonnormal
Matrices and Operators, Princeton University Press, Princeton, 2005.
8
