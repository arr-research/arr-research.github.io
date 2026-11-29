# Non-Asymptotic Loewner Sensitivity of Discrete Lyapunov Equations, Concavity-Certified Riccati Contraction, Global Quadratic Kleinman--Hewer Policy Iteration, and Deadbeat Gramian DARE Ceilings

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical Source of Truth:** `paper.pdf` (8 pages)

**Verification Repository:** https://github.com/lluiseriksson/lqr-riccati-loewner-geometry (`v1.0.0`)

---

Non-Asymptotic Loewner Sensitivity of Discrete
Lyapunov Equations, Concavity-Certified Riccati
Contraction, Global Quadratic Kleinman–Hewer
Policy Iteration, and Deadbeat Gramian DARE
Ceilings
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
November 29, 2026
Abstract
We establish four explicit, non-asymptotic matrix-inequality theorems governing stability
sensitivity, Riccati value iteration, policy iteration, and controllability bounds for discrete-
time linear-quadratic systems xk+1 = Axk + Buk with Q ≻0 and R ≻0.
First, for
any Schur-stable A with Lyapunov solution A⊤PA −P = −Q and contraction factor
γ := 1−λmin(P −1/2QP −1/2) ∈[0, 1), we prove a sharp P-metric perturbation stability radius
∥P 1/2∆A P −1/2∥2 < 1−√γ together with an explicit two-sided Loewner sensitivity sandwich
1
1+ηE P ⪯eP ⪯
1
1−ηE P for the perturbed solution eP, where ηE := (2√γ∥E∥2+∥E∥2
2)/(1−γ) <
1. Second, exploiting an exact completing-the-square suboptimality deficit and Loewner
concavity of the discrete Riccati operator R, we prove an a priori computable geometric
contraction bound 0 ⪯P ∗−Pt ⪯(1 −α)tP ∗⪯(1 −α)tPK0 for zero-initialized Riccati
iteration (P0 = 0) alongside a computable two-sided Loewner bracket Pt ⪯P ∗⪯P t. Third,
from an exact algebraic gain-error identity Kj+1−K∗= (R+B⊤XjB)−1B⊤(Xj−P ∗)A∗
cl and
a uniform Lyapunov-operator domination Tj+1(Q) ⪯Xj, we prove an explicit, global, zero-
local-neighborhood quadratic contraction inequality 0 ⪯Xj+1 −P ∗⪯∥A∗
cl∥2
2∥BR−1B⊤∥2
λmin(Q)
∥Xj −
P ∗∥2
2 Xj valid from iteration j = 0 of discrete Kleinman–Hewer policy iteration. Fourth,
pairing minimum-energy controllability-Gramian steering with a deadbeat finite-horizon
certificate, we derive an explicit closed-form Loewner upper ceiling on P ∗requiring no prior
stabilizing feedback gain and attaining sharpness at N = 1. All identities and Loewner
bounds are verified across 99 deterministic numerical checks.
1
Introduction and Relation to Prior Work
Discrete-time Lyapunov equations and discrete algebraic Riccati equations (DAREs) form the
analytical core of linear-quadratic optimal control, robust stability certification, and modern
reinforcement learning for linear-quadratic regulators (LQR) [4, 1]. Classical control theory
establishes existence, uniqueness, and asymptotic convergence of Riccati value iteration and
Kleinman–Hewer policy iteration [3, 4], while recent learning-based LQR analyses demand
explicit, non-asymptotic perturbation bounds and quantitative convergence rates in the Loewner
semidefinite order [2, 5].
Here we develop four completely self-contained, elementary, non-asymptotic matrix-inequality
theorems requiring no complex-analytic Riccati subspace theory or local implicit-function
neighborhoods: (i) exact two-sided Lyapunov energy envelopes, the P-metric Schur stability
radius ∥E∥2 < 1 −√γ, and a two-sided Loewner sensitivity sandwich for perturbed Lyapunov
1


solutions (Theorem 2.1); (ii) exact completing-the-square LQR suboptimality, Loewner concavity
of R, and an explicit three-line a priori geometric convergence rate for zero-initialized Riccati
iteration paired with a computable two-sided bracket Pt ⪯P ∗⪯P t (Theorem 3.1); (iii) an
exact algebraic gain-error identity for Kleinman–Hewer policy iteration yielding an explicit,
global quadratic Loewner contraction bound valid from j = 0 (Theorem 4.1); and (iv) exact
minimum-energy controllability-Gramian steering yielding a gain-free, closed-form Loewner
upper ceiling on P ∗(Theorem 5.1).
Throughout, Sd
+ and Sd
++ denote symmetric positive semidefinite and positive definite d × d
real matrices, ⪯denotes the Loewner order (X ⪯Y ⇐⇒Y −X ∈Sd
+), ∥M∥2 is the spectral
norm, and ρ(A) is the spectral radius.
2
Discrete Lyapunov Energy Envelopes and Loewner Perturba-
tion Sensitivity
Theorem 2.1 (Lyapunov Contraction Sandwich, P-Metric Stability Radius, and Loewner
Sensitivity). Let A ∈Rd×d (d ≥1) and Q ∈Sd
++.
(a) (Existence, Uniqueness, and Two-Sided Energy Envelope.) The discrete Lyapunov equation
A⊤PA −P = −Q admits a solution P ∈Sd
++ if and only if ρ(A) < 1, in which case the
solution is unique and given by the absolutely convergent series P = P∞
k=0(A⊤)kQAk ⪰Q.
Setting
γ := 1 −λmin(P −1/2QP −1/2) ∈[0, 1),
γ+ := 1 −λmax(P −1/2QP −1/2) ∈[0, γ],
(1)
every trajectory xk+1 = Axk (k ≥0) obeys ρ(A)2 ≤γ, P∞
k=N x⊤
k Qxk = x⊤
NPxN, and
γk
+(x⊤
0 Px0) ≤x⊤
k Pxk ≤γk(x⊤
0 Px0)
(∀k ≥0).
(2)
(b) (Explicit P-Metric Stability Radius and Two-Sided Loewner Sensitivity Sandwich.) Suppose
ρ(A) < 1, let P ∈Sd
++ solve A⊤PA −P = −Q, and for any ∆A ∈Rd×d define E :=
P 1/2∆A P −1/2. Whenever ∥E∥2 < 1 −√γ, the perturbed matrix A + ∆A is strictly Schur-
stable with ρ(A + ∆A) ≤√γ + ∥E∥2 < 1. Moreover, setting
ηE := 2√γ ∥E∥2 + ∥E∥2
2
1 −γ
∈[0, 1),
(3)
the unique perturbed Lyapunov solution eP ∈Sd
++ of (A + ∆A)⊤eP(A + ∆A) −eP = −Q
satisfies the explicit two-sided Loewner sandwich
1
1 + ηE
P ⪯eP ⪯
1
1 −ηE
P,
P −1/2( eP −P)P −1/2
2 ≤
ηE
1 −ηE
.
(4)
Proof. Part (a).
If A⊤PA −P = −Q with P, Q ≻0 and Av = λv (v ∈Cd \ {0}), then
(|λ|2 −1)v∗Pv = −v∗Qv < 0, forcing |λ| < 1 and ρ(A) < 1. Conversely, if ρ(A) < 1, Gelfand’s
formula gives ∥Ak∥2 ≤Crk for some r ∈(ρ(A), 1), so P := P∞
k=0(A⊤)kQAk converges absolutely,
satisfies P ⪰Q ≻0, and telescopes to A⊤PA−P = −Q. If P1, P2 both solve the equation, ∆:=
P1 −P2 obeys ∆= (A⊤)k∆Ak →0 as k →∞, proving uniqueness. Setting M := P 1/2AP −1/2,
conjugating A⊤PA = P −Q yields M⊤M = I −P −1/2QP −1/2. Because 0 ≺Q ⪯P, the
eigenvalues of P −1/2QP −1/2 lie in (0, 1], so γ+I ⪯M⊤M ⪯γI with 0 ≤γ+ ≤γ < 1,
giving ∥M∥2 = √γ and ρ(A) = ρ(M) ≤√γ. For xk+1 = Axk, writing yk := P 1/2xk gives
∥yk+1∥2
2 = y⊤
k M⊤Myk ∈[γ+∥yk∥2
2, γ∥yk∥2
2], yielding (2) by induction, while telescoping x⊤
k Qxk =
x⊤
k Pxk −x⊤
k+1Pxk+1 from k = N to ∞gives P∞
k=N x⊤
k Qxk = x⊤
NPxN.
2


Part (b). Using M = P 1/2AP −1/2 and E = P 1/2∆A P −1/2, similarity gives ρ(A + ∆A) =
ρ(M + E) ≤∥M + E∥2 ≤∥M∥2 + ∥E∥2 = √γ + ∥E∥2 < 1, so eP ≻0 exists uniquely by
Part (a). Note that ∥E∥2 < 1 −√γ
⇐⇒
2√γ∥E∥2 + ∥E∥2
2 < 1 −γ
⇐⇒
ηE ∈[0, 1).
Define ∆Q := (A + ∆A)⊤P(A + ∆A) −A⊤PA = P 1/2(M⊤E + E⊤M + E⊤E)P 1/2. Then
∥P −1/2∆Q P −1/2∥2 ≤2∥M∥2∥E∥2 + ∥E∥2
2 = δE := ηE(1 −γ), so −δEP ⪯∆Q ⪯δEP. Because
P −1/2QP −1/2 ⪰(1 −γ)I, we have P ⪯(1 −γ)−1Q, hence −ηEQ ⪯∆Q ⪯ηEQ and
(1 −ηE)Q ⪯Q −∆Q ⪯(1 + ηE)Q.
Observe that (A + ∆A)⊤P(A + ∆A)−P = −(Q−∆Q), while (A + ∆A)⊤eP(A + ∆A)−eP = −Q.
Applying the Loewner-monotone linear Lyapunov operator eT (Y ) := P∞
k=0((A + ∆A)⊤)kY (A +
∆A)k (which satisfies eT (Q) = eP and eT (Q −∆Q) = P) yields (1 −ηE) eP ⪯P ⪯(1 + ηE) eP,
proving the left sandwich in (4). Subtracting P and conjugating by P −1/2 yields −
ηE
1+ηE I ⪯
P −1/2( eP −P)P −1/2 ⪯
ηE
1−ηE I, giving the spectral-norm bound.
3
LQR Suboptimality Deficit, Loewner Concavity, and Riccati
Contraction
Consider xk+1 = Axk + Buk (A ∈Rd×d, B ∈Rd×m, d, m ≥1) with cost weights Q ∈Sd
++,
R ∈Sm
++. For P ∈Sd
+ and K ∈Rm×d, define the affine Bellman operator, optimal gain,
closed-loop matrix, and Riccati operator by
LK(P) := Q + K⊤RK + (A −BK)⊤P(A −BK),
K(P) := (R + B⊤PB)−1B⊤PA,
Acl(P) := A −BK(P),
R(P) := Q + A⊤PA −A⊤PB(R + B⊤PB)−1B⊤PA.
Theorem 3.1 (Completing-the-Square Deficit, Two-Sided DARE Bracket, and A Priori Concavity Rate). (a
(Exact Suboptimality Deficit, Loewner Monotonicity, and Concavity.) For every P ∈Sd
+
and K ∈Rm×d,
LK(P) = R(P) +
 K −K(P)
⊤(R + B⊤PB)
 K −K(P)
.
(5)
Consequently, R(P) = LK(P)(P) = minK LK(P) in the Loewner order, R is both Loewner-
monotone (0 ⪯P1 ⪯P2 =⇒R(P1) ⪯R(P2)) and Loewner-concave on Sd
+, and for the
finite-horizon cost JN(x0; u) := PN−1
k=0 (x⊤
k Qxk + u⊤
k Ruk) with P0 = 0, Pt+1 = R(Pt),
JN(x0; u) = x⊤
0 PNx0 +
N−1
X
k=0
 uk + K(PN−1−k)xk
⊤(R + B⊤PN−1−kB)
 uk + K(PN−1−k)xk
.
(6)
(b) (Two-Sided DARE Bracket and A Priori Concavity Contraction Rate.) Suppose (A, B) is
stabilizable via K0 ∈Rm×d (ρ(A−BK0) < 1), and let PK0 ∈Sd
++ solve (A−BK0)⊤PK0(A−
BK0) −PK0 = −(Q + K⊤
0 RK0). Define the lower sequence P0 := 0, Pt+1 := R(Pt) and
upper sequence P 0 := PK0, P t+1 := R(P t). Then R admits a unique fixed point P ∗∈Sd
+,
satisfying P ∗⪰Q ≻0 and ρ(A∗
cl) < 1 (A∗
cl := A −BK∗, K∗:= K(P ∗)), and for every
integer t ≥0:
0 ⪯Pt ⪯Pt+1 ⪯P ∗⪯P t+1 ⪯P t ⪯PK0,
(7)
 (A∗
cl)t⊤P ∗(A∗
cl)t ⪯P ∗−Pt ⪯(1 −α)tP ∗⪯(1 −α)tPK0,
(8)
0 ⪯P t −P ∗⪯
 (A∗
cl)t⊤(PK0 −P ∗)(A∗
cl)t ⪯γt
∗chi P ∗,
(9)
where α := λmin((P ∗)−1/2Q(P ∗)−1/2) ≥α := λmin(P −1/2
K0
QP −1/2
K0
) ∈(0, 1], γ∗:= 1 −
λmin((P ∗)−1/2(Q+(K∗)⊤RK∗)(P ∗)−1/2) ∈[0, 1), and chi := λmax((P ∗)−1/2(PK0−P ∗)(P ∗)−1/2) ≥
0.
3


Proof. Part (a).
Set S := R + B⊤PB ≻0 and KP := K(P) = S−1B⊤PA.
Expanding
LK(P) = Q + A⊤PA + K⊤SK −K⊤B⊤PA −A⊤PBK and substituting B⊤PA = SKP
directly yields LK(P) = Q + A⊤PA −K⊤
P SKP + (K −KP )⊤S(K −KP ), which is (5). For
0 ⪯P1 ⪯P2, (5) gives R(P1) ⪯LK(P2)(P1) ⪯LK(P2)(P2) = R(P2).
For θ ∈[0, 1] and
Pθ := θP1 + (1 −θ)P2, affineness of LK in P gives R(Pθ) = LK(Pθ)(Pθ) = θLK(Pθ)(P1) +
(1 −θ)LK(Pθ)(P2) ⪰θR(P1) + (1 −θ)R(P2), proving Loewner concavity.
Completing the
square on each stage x⊤
k Qxk + u⊤
k Ruk + (Axk + Buk)⊤PN−1−k(Axk + Buk) = x⊤
k PN−kxk +
(uk + K(PN−1−k)xk)⊤(R + B⊤PN−1−kB)(uk + K(PN−1−k)xk) and telescoping k = 0, . . . , N −1
yields (6).
Part (b). Because P0 = 0 ⪯P1 = Q and R(PK0) ⪯LK0(PK0) = PK0, Loewner monotonicity
of R gives by induction 0 ⪯Pt ⪯Pt+1 ⪯P t+1 ⪯P t ⪯PK0 for all t ≥0. Every monotone
bounded sequence in Sd
+ converges, so P ∗:= limt→∞Pt ∈Sd
++ exists with Q ⪯P ∗⪯PK0
and satisfies P ∗= R(P ∗) by continuity of R on Sd
+ [4]. By (5), (A∗
cl)⊤P ∗A∗
cl −P ∗= −(Q +
(K∗)⊤RK∗) ⪯−Q ≺0, so Theorem 2.1(a) immediately implies ρ(A∗
cl) < 1.
If eP ∈Sd
+
is any fixed point of R, then 0 ⪯eP
=⇒
Pt = Rt(0) ⪯eP
=⇒
P ∗⪯eP; conversely,
eP = Rt( eP) ⪯Lt
K∗( eP) →P ∗as t →∞(since ρ(A∗
cl) < 1 makes the affine map LK∗converge to
its unique fixed point P ∗), forcing eP = P ∗. Monotonicity from P ∗= R(P ∗) gives (7).
For the left side of (8), P ∗−P0 = P ∗and P ∗−Pt+1 = LK∗(P ∗) −R(Pt) ⪰LK∗(P ∗) −
LK∗(Pt) = (A∗
cl)⊤(P ∗−Pt)A∗
cl, yielding ((A∗
cl)t)⊤P ∗(A∗
cl)t ⪯P ∗−Pt by induction. For the
concavity upper bound in (8), note R(0) = Q ⪰αP ∗(α ∈(0, 1]). Induct on t that Pt ⪰
(1 −(1 −α)t)P ∗: base t = 0 holds since P0 = 0; for the step, letting βt := (1 −α)t ∈[0, 1],
monotonicity and Loewner concavity of R give
Pt+1 = R(Pt) ⪰R
 (1−βt)P ∗+βt·0
 ⪰(1−βt)R(P ∗)+βtR(0) = (1−βt)P ∗+βtQ ⪰
 1−(1−α)βt
P ∗.
Rearranging gives P ∗−Pt ⪯(1 −α)tP ∗. Because P ∗⪯PK0, Q−1/2P ∗Q−1/2 ⪯Q−1/2PK0Q−1/2,
so α−1 = λmax(Q−1/2P ∗Q−1/2) ≤λmax(Q−1/2PK0Q−1/2) = α−1, giving α ≤α and (1−α)tP ∗⪯
(1−α)tPK0. Finally, P t+1−P ∗= R(P t)−LK∗(P ∗) ⪯LK∗(P t)−LK∗(P ∗) = (A∗
cl)⊤(P t−P ∗)A∗
cl;
induction gives the middle inequality in (9), and combining PK0−P ∗⪯chiP ∗with (A∗
cl)⊤P ∗A∗
cl ⪯
γ∗P ∗(Theorem 2.1(a)) yields the rightmost bound.
4
Global Explicit-Constant Quadratic Kleinman–Hewer Policy
Iteration
Starting from any stabilizing gain K0 ∈Rm×d (ρ(A −BK0) < 1), discrete Kleinman–Hewer
policy iteration [3] generates (Xj, Kj+1)j≥0 via:
A⊤
j XjAj −Xj = −(Q + K⊤
j RKj),
Kj+1 := (R + B⊤XjB)−1B⊤XjA,
(10)
where Aj := A −BKj.
Theorem 4.1 (Exact Algebraic Gain-Error Identity and Global Quadratic Contraction). Under
Q ∈Sd
++, R ∈Sm
++, and ρ(A −BK0) < 1, set Sj := R + B⊤XjB and ∆Kj := Kj −Kj+1. For
every integer j ≥0:
(a) (Stability Preservation, Monotonicity, and Exact Error Identities.) The improved closed-loop
matrix Aj+1 = A −BKj+1 is strictly Schur-stable (ρ(Aj+1) < 1), P ∗⪯Xj+1 ⪯Xj, and
the following three exact identities hold:
A⊤
j+1(Xj −Xj+1)Aj+1 −(Xj −Xj+1) = −∆K⊤
j Sj∆Kj,
(11)
Kj+1 −K∗= (R + B⊤XjB)−1B⊤(Xj −P ∗)A∗
cl,
(12)
A⊤
j+1(Xj+1 −P ∗)Aj+1 −(Xj+1 −P ∗) = −(Kj+1 −K∗)⊤(R + B⊤P ∗B)(Kj+1 −K∗). (13)
4


(b) (Explicit Global Non-Asymptotic Quadratic Contraction from j = 0.) For every j ≥0
(without any local-neighborhood hypothesis),
0 ⪯Xj+1 −P ∗⪯∥A∗
cl∥2
2 ∥BR−1B⊤∥2
λmin(Q)
∥Xj −P ∗∥2
2 Xj,
(14)
and in spectral norm, ∥Xj+1 −P ∗∥2 ≤λmax(X0) ∥A∗
cl∥2
2 ∥BR−1B⊤∥2
λmin(Q)
∥Xj −P ∗∥2
2.
Proof. Part (a). We verify stability and Xj ≻0 inductively. Given ρ(Aj) < 1, Theorem 2.1(a)
yields a unique Xj ≻0 satisfying LKj(Xj) = Xj. Because Kj+1 = K(Xj), (5) gives
Xj = LKj(Xj) = LKj+1(Xj) + ∆K⊤
j Sj∆Kj = Q + K⊤
j+1RKj+1 + A⊤
j+1XjAj+1 + ∆K⊤
j Sj∆Kj.
Rearranging gives
A⊤
j+1XjAj+1 −Xj = −
 Q + K⊤
j+1RKj+1 + ∆K⊤
j Sj∆Kj
 ⪯−Q ≺0,
(15)
so Theorem 2.1(a) proves ρ(Aj+1) < 1 and existence of Xj+1 ≻0 solving A⊤
j+1Xj+1Aj+1−Xj+1 =
−(Q + K⊤
j+1RKj+1). Subtracting this from (15) yields (11), whose Lyapunov series immediately
proves Xj −Xj+1 ⪰0. Next, applying (5) at (P ∗, Kj+1) gives Q+K⊤
j+1RKj+1 +A⊤
j+1P ∗Aj+1 =
P ∗+ (Kj+1 −K∗)⊤(R + B⊤P ∗B)(Kj+1 −K∗); subtracting the defining Lyapunov equation for
Xj+1 proves (13), whose Lyapunov series immediately proves Xj+1 −P ∗⪰0 (and at j = 0,
X0 = PK0 ⪰P ∗by Theorem 3.1(b)). For (12), using SjKj+1 = B⊤XjA and (R+B⊤P ∗B)K∗=
B⊤P ∗A,
Sj(Kj+1−K∗) = B⊤XjA−(R+B⊤XjB)K∗= B⊤(Xj−P ∗)A−B⊤(Xj−P ∗)BK∗= B⊤(Xj−P ∗)A∗
cl,
and multiplying by S−1
j
establishes (12).
Part (b). Let Tj+1(Y ) := P∞
k=0(A⊤
j+1)kY Ak
j+1 be the Loewner-monotone Lyapunov operator
of Aj+1.
Applying Tj+1 to (15) yields Tj+1(Q) ⪯Xj.
Setting Yj := (Kj+1 −K∗)⊤(R +
B⊤P ∗B)(Kj+1 −K∗) ⪰0, since P ∗⪯Xj implies R + B⊤P ∗B ⪯Sj, substituting (12) gives
Yj ⪯(Kj+1 −K∗)⊤Sj(Kj+1 −K∗) = (A∗
cl)⊤(Xj −P ∗)BS−1
j B⊤(Xj −P ∗)A∗
cl.
Because Sj = R + B⊤XjB ⪰R ≻0 implies S−1
j
⪯R−1 and BS−1
j B⊤⪯BR−1B⊤, we obtain
∥Yj∥2 ≤∥A∗
cl∥2
2∥BR−1B⊤∥2∥Xj −P ∗∥2
2, whence Yj ⪯
∥Yj∥2
λmin(Q)Q. Applying Tj+1 to (13) gives
0 ⪯Xj+1 −P ∗= Tj+1(Yj) ⪯
∥Yj∥2
λmin(Q)Tj+1(Q) ⪯
∥Yj∥2
λmin(Q)Xj, proving (14). Since Xj ⪯X0, taking
spectral norms gives the scalar bound.
5
Controllability Gramian Steering and Gain-Free Deadbeat
DARE Ceiling
For any integer N ≥1, define the N-step controllability matrix CN := [AN−1B, . . . , AB, B] ∈
Rd×Nm and controllability Gramian WN := CNC⊤
N = PN−1
j=0 AjBB⊤(A⊤)j ∈Sd
+.
Theorem 5.1 (Minimum-Energy Gramian Steering and Gain-Free Closed-Form DARE Ceiling).
Suppose (A, B) is N-step controllable (WN ∈Sd
++) for some integer N ≥1, and let Q ∈Sd
++,
R ∈Sm
++.
(a) (Exact Minimum-Energy Steering Identity.) For every x0, xf ∈Rd, the unique control
sequence u⋆= (u⋆
0, . . . , u⋆
N−1) minimizing PN−1
k=0 ∥uk∥2
2 subject to xN = xf is
u⋆
k = B⊤(A⊤)N−1−kW −1
N (xf−ANx0)
(0 ≤k ≤N−1),
N−1
X
k=0
∥u⋆
k∥2
2 = (xf−ANx0)⊤W −1
N (xf−ANx0).
(16)
5


(b) (Gain-Free Closed-Form Deadbeat Loewner Ceiling on P ∗.) Without requiring any prior
stabilizing feedback gain K0, the unique DARE solution P ∗∈Sd
++ satisfies
P ∗⪯Q + 2
N−1
X
k=1
(Ak)⊤QAk +
 
λmax(R) + 2λmax(Q)
N−1
X
k=1
λmax(Wk)
!
(AN)⊤W −1
N AN, (17)
where empty sums vanish at N = 1 (yielding P ∗⪯Q + λmax(R)A⊤(BB⊤)−1A, attained
when B is square invertible, R = rI, and A⊤P ∗A ≫Q in the r →0+ deadbeat limit, and
exact at A = 0 where P ∗= Q).
Proof. Part (a). Stacking u = (u⊤
0 , . . . , u⊤
N−1)⊤∈RNm, the terminal constraint xN = xf is
CNu = δ := xf −ANx0. The vector u⋆:= C⊤
NW −1
N δ satisfies CNu⋆= WNW −1
N δ = δ and ∥u⋆∥2
2 =
δ⊤W −1
N δ. For any other feasible u, write w := u−u⋆∈ker(CN); then (u⋆)⊤w = δ⊤W −1
N CNw = 0,
so ∥u∥2
2 = ∥u⋆∥2
2 + ∥w∥2
2 ≥∥u⋆∥2
2, with equality iff w = 0.
Part (b). Fix any x0 ∈Rd and steer to xf = 0 in N steps via (16), then set u⋆
k := 0 (hence
xk = 0) for all k ≥N. First bound JN(x0; u⋆): the control cost obeys PN−1
k=0 (u⋆
k)⊤Ru⋆
k ≤
λmax(R)∥u⋆∥2
2 = λmax(R) x⊤
0 (AN)⊤W −1
N ANx0. At k = 0, the state cost is x⊤
0 Qx0. For each 1 ≤
k ≤N−1, xk = Akx0+vk where vk := Cku⋆
0:k−1 obeys ∥vk∥2
2 ≤∥Ck∥2
2∥u⋆
0:k−1∥2
2 ≤λmax(Wk)∥u⋆∥2
2.
Since (a + b)⊤Q(a + b) ≤2a⊤Qa + 2b⊤Qb (their difference is (a −b)⊤Q(a −b) ≥0),
x⊤
k Qxk ≤2x⊤
0 (Ak)⊤QAkx0 + 2λmax(Q)λmax(Wk)∥u⋆∥2
2.
Summing k = 0, . . . , N −1 and adding the control cost yields JN(x0; u⋆) ≤x⊤
0 CNx0, where
CN ∈Sd
++ denotes the right-hand side of (17). For every horizon M ≥N, Theorem 3.1(a) gives
x⊤
0 PMx0 ≤JM(x0; u⋆) = JN(x0; u⋆) ≤x⊤
0 CNx0 for all x0 ∈Rd, hence 0 ⪯PM ⪯PM+1 ⪯CN.
Therefore the monotone bounded sequence {PM} converges to a fixed point P ∗= R(P ∗) ∈Sd
++
satisfying Q ⪯P ∗⪯CN; by (5) and Theorem 2.1(a), ρ(A∗
cl) < 1 (certifying stabilizability directly
without any prior gain K0), and uniqueness of P ∗∈Sd
+ follows identically to Theorem 3.1(b).
6
Computational Verification and Numerical Illustrations
All four theorems were verified deterministically in IEEE-754 float64 arithmetic via the
MIT-licensed companion repository lluiseriksson/lqr-riccati-loewner-geometry. Across 99
structured checks (plus 4 randomized multi-dimension pytest suites across d ∈{2, 3, 4, 5},
seeds 20261129–20261202)—covering 25 perturbation magnitudes up to 85% of the P-metric
radius 1 −√γ, 25 iterations of lower/upper Riccati brackets on an open-loop unstable 3-state
system (ρ(A) = 1.08, ∥P ∗∥2 = 21.95), 6 Kleinman–Hewer policy iterations converging from
∥X0 −P ∗∥2 = 11.83 to 4.86 × 10−14 in 4 steps, and gain-free deadbeat Gramian ceilings across
N ∈{3, . . . , 8}—Table 1 and Figures 1–2 confirm zero violations.
Table 1: Deterministic verification across 99 benchmark checks (pytest -q: 4/4 passed in 1.13 s).
All matrix identities hold to machine precision (10−16–10−14) and all Loewner inequalities hold
with zero violations.
Theorem
Checks
Max Identity / Exactness Error
Tightest Observed Metric / Convergence
Thm. 2.1 (Lyapunov Sensitivity)
25
0 Loewner violations up to
0.85(1−√γ)
max(obs. err/(ηE/(1−ηE))) = 0.0303 < 1
Thm. 3.1 (Riccati Concavity)
50
0 violations in Pt ⪯P ∗⪯P t
∥P ∗−P24∥2 = 1.06×10−4,
∥P 24−P ∗∥2 = 5.97×10−5
Thm. 4.1 (Kleinman–Hewer)
18
5.18×10−16 (gain id.),
3.93×10−14 (Lyap.)
∥X0−P ∗∥2 = 11.83 →∥X4−P ∗∥2 =
4.86×10−14
Thm. 5.1 (Gramian Ceiling)
6
0 Loewner violations
(3 ≤N ≤8)
min λmin(CN −P ∗) = 2.723 > 0
(∥P ∗∥2 = 21.95)
6


0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
Normalized perturbation ‖E‖2/(1 −√γ)
10−2
10−1
100
Relative Loewner error (log scale)
(a) Non-asymptotic Lyapunov Loewner sensitivity (d = 4)
Thm. 2.1(b) ceiling ηE/(1 −ηE)
Exact ‖P−1/2(
̃P −P)P−1/2‖2
0
5
10
15
20
25
Riccati iteration t
10−4
10−3
10−2
10−1
100
101
Spectral-norm error (log scale)
(b) Two-sided Riccati bracket & concavity rate
Thm. 3.1(b) a priori (1 −α)t‖PK0‖2
Thm. 3.1(b) concavity (1 −α)t‖P * ‖2
Lower Riccati ‖P * −Pt‖2
Upper Riccati ‖Pt −P * ‖2
Figure 1: (a) Non-asymptotic Lyapunov Loewner sensitivity bound ηE/(1 −ηE) (4) versus
observed relative error across ∥E∥2/(1 −√γ) ∈[0.05, 0.85]. (b) Lower and upper Riccati
iterates bracketing P ∗alongside the concavity contraction rates (1 −α)t∥P ∗∥2 and a priori
(1 −α)t∥PK0∥2 (8).
0
1
2
3
4
Policy iteration j
10−14
10−11
10−8
10−5
10−2
101
104
Error ‖Xj −P * ‖2 (log scale)
(a) Global quadratic Kleinman–Hewer convergence
Kleinman–Hewer ‖Xj −P * ‖2
Thm. 4.1(b) one-step global ceiling
Upper Riccati ‖Pj −P * ‖2
3
4
5
6
7
8
Controllability horizon N
102
103
104
Spectral norm (log scale)
(b) Gain-free deadbeat Gramian ceiling on P *
Thm. 5.1(b) closed-form Gramian ceiling
Exact DARE norm ‖P * ‖2 = 21.95
Stabilizing cost ‖PK0‖2 = 33.62
Figure 2: (a) Global quadratic Kleinman–Hewer convergence (14) reaching 4.86 × 10−14 in 4
iterations versus upper Riccati value iteration. (b) Closed-form gain-free deadbeat Gramian
ceilings (17) across horizons N ∈{3, . . . , 8} strictly enclosing ∥P ∗∥2 = 21.95.
7


7
Scope and Limitations
Three structural boundaries merit explicit note:
1. Strict positive definiteness of Q. Theorems 2.1–5.1 assume Q ≻0, which directly furnishes
α > 0 and λmin(Q) > 0; extending to detectable pairs (A, Q1/2) with singular Q ⪰0 requires
replacing single-step Q by an N-step observability Gramian PN−1
k=0 (Ak)⊤QAk ≻0.
2. Conservatism of worst-case operator norms. The perturbation ceiling ηE/(1 −ηE) in (4)
and the deadbeat Gramian ceiling (17) (which grows with ∥AN∥2
2 on unstable modes)
trade tightness for complete closed-form generality; structured perturbations or optimal
finite-horizon steering achieve sharper constants.
3. Exact system matrices and deterministic dynamics.
The bounds treat noiseless linear
dynamics with exact (A, B, Q, R); sample-complexity analyses for unknown systems combine
Theorems 2.1 and 4.1 with finite-sample system identification error bounds [5].
References
[1] D. P. Bertsekas, Dynamic Programming and Optimal Control, Vol. I, 4th ed., Athena Scientific,
Belmont, MA, 2017.
[2] M. Fazel, R. Ge, S. M. Kakade, and M. Mesbahi, Global convergence of policy gradient methods for
the linear quadratic regulator, Proc. ICML 80 (2018), 1467–1476.
[3] G. A. Hewer, An iterative technique for the computation of the steady state gains for the discrete
optimal regulator, IEEE Trans. Automat. Control 16 (1971), 382–384.
[4] P. Lancaster and L. Rodman, Algebraic Riccati Equations, Oxford University Press, Oxford, 1995.
[5] H. Mania, S. Tu, and B. Recht, Certainty equivalence is efficient for linear quadratic control, Adv.
Neural Inf. Process. Syst. 32 (2019), 10154–10164.
8
