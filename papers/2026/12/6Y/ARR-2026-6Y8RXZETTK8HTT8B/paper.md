# Parity-Refined Spectral-Radius Floors, Four-Class Mod-4 Duality Between {+-1} and {+-i} Connections, and the Complex Rescue of Bilu-Linial

- **AIRR ID:** `ARR-2026-6Y8RXZETTK8HTT8B` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Following Zhiqiang Xu's September 2026 disproof of the general real Bilu-Linial signing conjecture on a 3-regular non-bipartite graph, we establish the extremal spectral-radius landscape of Hermitian adjacency matrices A(G, omega) across real signed ({+-1}), purely imaginary ({+-i}), complex magnetic (S(C)), and quaternionic (S(H)) unit-modulus connections. First, we prove sharp parity-refined universal spectral-radius floors across R, C, and H: rho(A(G, omega)) >= sqrt(d_bar) for even n = 2r and rho(A(G, omega)) >= sqrt(((2r+1)/(2r))*d_bar) for odd n = 2r + 1, together with exact complete-graph gauge rigidity on K_{2r+1} across R, C, H. Second, we prove a complete four-class mod-4 duality between {+-1} and {+-i} on K_n: for n == 0, 3 (mod 4), real {+-1} signings are unconditionally blocked (via Belevitch's mod-4 obstruction and Handshaking+Rigidity) while {+-i} saturates skew-conference subfamilies (n = 2^t, q+1 and 2^t-1, q), giving infinite strict rho_R > rho_C separation; conversely, for n == 1, 2 (mod 4) (n >= 5), {+-i} is unconditionally blocked (via Hadamard 4-divisibility and a new Rigidity-to-Bordered-Hadamard theorem mapping extremal S on K_{4k+1} to a forbidden H_{4k+2}) while {+-1} saturates Paley symmetric conference orders (n = q, q+1), giving infinite reverse separation rho_{+-i} > rho_{+-1}, certified exhaustively on K_3-K_6 (rho_{+-i}(K_5) = rho_{+-i}(K_6) = sqrt(7) > sqrt(5) = rho_{+-1}). Third, attributing the upper orientation bound to Greaves, Mohar, and O (2019), we connect {+-i} directly to Xu's counterexample with a self-contained exposition and Delta-regular twin-doubling corollary. Core algebraic lemmas are formalized in standalone constructive Lean 4.36.0 (8 theorems, zero Classical.choice, zero sorry) and an AST-audited zero-float, zero-tolerance Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Parity-Refined Spectral-Radius Floors, Four-Class
Mod-4 Duality Between {±1} and {±i} Connections,
and the Complex Rescue of Bilu–Linial
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-6Y8RXZETTK8HTT8B (v1)
MSC 2020: 05C50, 05C22, 05C20, 15A42, 05B20
Abstract
The Bilu–Linial signing conjecture (2006) asserted that every finite d-regular graph
G admits a real signing σ : E(G) → {±1} whose signed adjacency matrix satisfies the
two-sided Ramanujan bound ρ(A(G, σ)) ≤ 2
√
d − 1. While Marcus, Spielman, and Srivas-
tava (2015) proved the one-sided bound λ1 ≤ 2
√
d − 1 (settling bipartite regular graphs),
Zhiqiang Xu (arXiv:2609.15591, September 2026) recently constructed a connected sim-
ple 3-regular non-bipartite counterexample disproving the general real conjecture, and Zejun
Huang (arXiv:2609.17551) proved a real
√
2-approximation.
Here we establish the extremal spectral-radius landscape of Hermitian adjacency matrices
A(G, ω) across real signed ({±1} ⊂ R), purely imaginary ({±i} ⊂ C), full complex magnetic
(S(C)), and quaternionic (S(H)) unit-modulus connections. First, we prove sharp parity-
refined universal spectral-radius lower floors valid across all three division algebras R, C, H:
ρ(A(G, ω)) ≥
√ ¯d for even n = 2r (equality iff G is d-regular and A2 = dIn) and ρ(A(G, ω)) ≥√
2r+1
2r
¯d for odd n = 2r + 1 (equality iff spec(A) = {+
√
2r+1
2r
¯d
(r)
, 0(1), − √ 2r+1 2r ¯d (r) }), to-
gether with an exact complete-graph rigidity characterization on K2r+1 across R, C, H. Sec-
ond, we prove a complete four-class mod-4 duality governing ρ{±1}(Kn) versus ρ{±i}(Kn)
for all n ≥ 4: for n ≡ 0, 3 (mod 4), real {±1} signings are unconditionally blocked from
the universal floor (via Belevitch’s mod-4 parity obstruction and our Handshaking-plus-
Rigidity obstruction), whereas {±i} saturates the floor on infinite skew-conference subfam-
ilies (n = 2t, q + 1 and n = 2t − 1, q for prime powers q ≡ 3 (mod 4)), yielding infi-
nite strict ρR(Kn) > ρC(Kn) separation; conversely, for n ≡ 1, 2 (mod 4) (n ≥ 5), purely
imaginary {±i} connections are unconditionally blocked (directly via Hadamard 4 ∤ n for
n ≡ 2, and via a new Rigidity-to-Bordered-Hadamard theorem mapping any extremal S
on K4k+1 to a forbidden Hadamard matrix H4k+2), whereas {±1} saturates the floor on
all symmetric Paley orders (n = q, q + 1 for prime powers q ≡ 1 (mod 4)), yielding infi-
nite reverse separation ρ{±i}(Kn) > ρ{±1}(Kn) = ρC(Kn). Third, attributing the upper
orientation theorem to Greaves, Mohar, and O (Linear Algebra Appl. 564, 2019), we show
how purely imaginary {±i} weights unconditionally rescue the exact two-sided Bilu–Linial
bound ρ(A(G, iS)) ≤ ρ(µG) ≤ 2
√
∆ − 1 for every finite simple graph (including Xu’s cu-
bic counterexample) and record a short self-contained exposition with a ∆-regular twin-
doubling corollary. Core algebraic and parity mechanisms are formalized in standalone
constructive Lean 4.36.0 (8 theorems, zero Classical.choice, zero sorry) and verified by
a zero-tolerance, AST-audited zero-float Python suite.
1
AIRR.SCIENCE  ·  ARR-2026-6Y8RXZETTK8HTT8B v1  [math.CO]  1 Dec 2026

--- PAGE ---

1 Introduction and Main Results
Let G = (V, E) be a simple undirected graph on n = |V | ≥ 2 vertices with e(G) = |E|
edges, average degree ¯d = 2e(G)/n, and maximum degree ∆. For a real associative normed
division algebra F ∈ {R, C, H}, let A(G, ω) ∈ Fn×n denote the Hermitian adjacency matrix
of a signed (F = R [16]), complex magnetic (F = C [7]), or quaternionic (F = H [17]) unit-
modulus connection ω : E(G) → S(F) := {z ∈ F : |z| = 1} with ω(v, u) = ω(u, v). Writing
λ1(A) ≥ λ2(A) ≥ · · · ≥ λn(A) for the real right-eigenvalues of A = A(G, ω) [17], define the
spectral radius, its division-algebra infimum, and the purely imaginary orientation minimum by
ρ(A) := max
1≤j≤n
|λj (A)|, ρF(G) := inf ω:E(G)→S(F) ρ
(
A(G, ω)
)
, ρ{±i}(G) := min ST =−S ρ
(
A(G, iS)
)
,
(1)
where S ∈ {0, ±1}n×n ranges over all skew-symmetric orientations of G. Note that ρH(G) ≤
ρC(G) ≤ min{ρR(G), ρ{±i}(G)}, since both {±1} and {±i} sit inside S(C) ⊂ S(H).
In 2006, Bilu and Linial [2] conjectured that every finite d-regular graph G admits a
real signing σ : E(G) → {±1} satisfying the two-sided Alon–Boppana Ramanujan bound
ρ(A(G, σ)) ≤ 2
√
d − 1. Marcus, Spielman, and Srivastava [11, 12] introduced interlacing fami-
lies of polynomials to prove the one-sided bound λ1(A(G, σ)) ≤ 2
√
d − 1, settling the two-sided
conjecture for all bipartite d-regular graphs (see also Hall, Puder, and Sawin [8] for one-sided
r-coverings). For non-bipartite regular graphs, however, Zhiqiang Xu [15] (September 2026)
recently constructed a connected simple 3-regular counterexample F for which every real sign-
ing satisfies ρ(A(F, σ)) > 2
√
2, disproving the general real Bilu–Linial conjecture, while Zejun
Huang [10] proved a real
√
2-approximation.
This sharp real obstruction motivates two dual questions:
1. Upper Ramanujan threshold: Does replacing {±1} by the equally tiny two-element purely
imaginary alphabet {±i} ⊂ S(C) unconditionally restore ρ ≤ 2
√
d − 1 for all graphs,
including Xu’s counterexample? By a theorem of Greaves, Mohar, and O [6], the answer
is yes for every finite graph of maximum degree ∆.
2. Lower universal floors and alphabet duality: On the opposite end of the spectrum, what
is the sharp universal lower floor on ρ(A(G, ω)) across R, C, H, and does {±i} always
beat {±1}? Surprisingly, we prove that {±1} and {±i} exhibit a perfect four-class mod-
4 duality on Kn: {±i} beats {±1} on n ≡ 0, 3 (mod 4), whereas {±1} beats {±i} on
n ≡ 1, 2 (mod 4)!
Our first main theorem determines the sharp parity-refined universal spectral-radius floors
and complete-graph rigidity across all three division algebras R, C, H.
Theorem 1.1 (Parity-Refined Universal Spectral-Radius Floors and Complete-Graph Rigidity).
Let F ∈ {R, C, H}, let G = (V, E) be any simple graph on n ≥ 2 vertices with average degree
¯d = 2e(G)/n > 0, and let ω : E(G) → S(F) be any unit-modulus connection.
(a) (Even order n = 2r.) We have ρ(A(G, ω)) ≥
√ ¯d, with equality if and only if G is d-regular
(d = ¯d) and A(G, ω)2 = dIn, equivalently spec(A(G, ω)) = {+ √ d (r) , − √ d (r) }.
(b) (Odd order n = 2r + 1.) We have the strictly stronger parity-refined floor
ρ
(
A(G, ω)
)
≥
√
2r + 1
2r
¯d, (2)
with equality if and only if spec(A(G, ω)) =
{
+
√
2r+1
2r
¯d
(r)
, 0(1), −
√
2r+1
2r
¯d
(r)}
.
2

--- PAGE ---

(c) (Odd complete-graph rigidity across R, C, H.) On K2r+1 ( ¯d = 2r, floor √2r + 1), equality
ρ(A(K2r+1, ω)) = √2r + 1 holds if and only if A(K2r+1, ω) is gauge-equivalent over F (via
a diagonal unitary D with |Djj | = 1) to a unit-modulus Hermitian matrix ~A = D∗AD
satisfying ~A1 = 0 and ~A2 = (2r + 1)I2r+1 − J2r+1.
Combining Theorem 1.1 with classical conference-matrix theory [1, 5, 13, 14], the Hand-
shaking Lemma, and a new Rigidity-to-Bordered-Hadamard obstruction yields our second main
theorem: a complete four-class mod-4 duality between {±1} and {±i} on Kn.
Theorem 1.2 (Complete Four-Class Mod-4 Duality Between {±1} and {±i} on Kn). For every
integer n ≥ 4 (and n = 3 in part (b)), the attainment of the universal floor of Theorem 1.1 by
real signed ({±1}) versus purely imaginary ({±i}) connections partitions completely by n mod 4:
(a) (Class n = 4k, k ≥ 1: {±1} blocked, {±i} saturates ⇒ infinite R > C separation.) For
every k ≥ 1, no real signed K± 4k satisfies A2 = (4k − 1)I4k [1, 14], so ρR(K4k) > √ 4k − 1
strictly for all k ≥ 1. Conversely, over {±i}, recursive skew-conference doubling S2m =( Sm Sm+Im
Sm−Im −Sm
)
(n = 2t, t ≥ 2) and bordered Paley skew-conference lifts [5, 13] (n = q + 1
for odd prime powers q ≡ 3 (mod 4)) attain ρ{±i}(Kn) = ρC(Kn) = √n − 1 < ρR(Kn).
(b) (Class n = 4k + 3, k ≥ 0: {±1} blocked, {±i} saturates ⇒ infinite R > C separation.)
For every k ≥ 0, Theorem 1.1(c) and the Handshaking Lemma forbid any (2k + 1)-
regular +1-subgraph on 4k + 3 vertices, forcing ρR(K4k+3) >
√
4k + 3 strictly for all
k ≥ 0. Conversely, over {±i}, normalized vertex deletion from S2t (n = 2t − 1, t ≥ 2)
and Paley skew-conference matrices (n = q for prime powers q ≡ 3 (mod 4)) attain
ρ{±i}(Kn) = ρC(Kn) = √n < ρR(Kn).
(c) (Class n = 4k + 2, k ≥ 1: {±i} blocked, {±1} saturates ⇒ infinite reverse {±i} > {±1}
separation.) For every k ≥ 1, no purely imaginary A = iS on K4k+2 attains
√
4k + 1
(since S2 = −(4k + 1)I4k+2 makes H = I4k+2 + S a real Hadamard matrix of order
4k + 2 ≥ 6, impossible as 4 ∤ (4k + 2)), so ρ{±i}(K4k+2) >
√
4k + 1 strictly for all k ≥ 1.
Conversely, over {±1}, every bordered Paley symmetric conference matrix [1, 13] (n = q+1
for prime powers q ≡ 1 (mod 4)) attains ρR(Kn) = ρC(Kn) = √n − 1 < ρ{±i}(Kn).
(d) (Class n = 4k + 1, k ≥ 1: {±i} blocked via Rigidity-to-Bordered-Hadamard, {±1} satu-
rates ⇒ infinite reverse {±i} > {±1} separation.) For every k ≥ 1, no purely imaginary
A = iS on K4k+1 attains
√
4k + 1: by Theorem 1.1(c), equality forces (iS)2 = (4k + 1)I −
uu∗ ∈ Rn×n, hence real gauge switching yields ~S1 = 0 and ~S2 = J4k+1 − (4k + 1)I4k+1,
whose bordering T :=
(
0 1T
−1 ~S
)
satisfies T 2 = −(4k + 1)I4k+2 and produces a forbidden
real Hadamard matrix H = I4k+2 + T of order 4k + 2 ≥ 6. Thus ρ{±i}(K4k+1) >
√
4k + 1
strictly for all k ≥ 1. Conversely, over {±1}, every Paley symmetric conference matrix
(n = q for prime powers q ≡ 1 (mod 4)) attains ρR(Kn) = ρC(Kn) = √n < ρ{±i}(Kn).
(e) (Exact finite bidirectional benchmarks on K3–K6.) Exhaustive zero-tolerance Sturm audits
over all switching classes of both {±1} and {±i} certify all four residue classes directly:
ρ{±1}(K3) = 2 >
√
3 = ρ{±i}(K3), ρ{±1}(K4) =
√
5 >
√
3 = ρ{±i}(K4),
ρ{±1}(K5) =
√
5 <
√
7 = ρ{±i}(K5), ρ{±1}(K6) =
√
5 <
√
7 = ρ{±i}(K6).
On the upper side of the spectral-radius spectrum, we connect the orientation theorem of
Greaves, Mohar, and O [6] directly to Xu’s September 2026 disproof of the real Bilu–Linial
conjecture [15] and give a short self-contained exposition via rank-1 complex Hermitian PSD
decompositions and ∆-regular twin-doubling.
3

--- PAGE ---

Table 1: Complete four-class mod-4 duality on Kn (n ≥ 4, plus K3) and the Bilu–Linial upper
threshold.
Graph / Class Floor ρC,H Real ρ{±1} Imag. ρ{±i} Separation Direction & Mechanism
n ≡ 0 (mod 4) √n − 1 > √n − 1 (∀ n) = √n − 1 (2t, q + 1) ρ{±1} > ρ{±i} (Belevitch mod-4)
n ≡ 3 (mod 4) √n > √n (∀ n) = √n (2t − 1, q) ρ{±1} > ρ{±i} (Handshaking + Thm 1.1c)
n ≡ 2 (mod 4) √n − 1 = √n − 1 (q + 1) > √n − 1 (∀ n ≥ 6) ρ{±i} > ρ{±1} (Hadamard 4 ∤ n)
n ≡ 1 (mod 4) √n = √n (q) > √n (∀ n ≥ 5) ρ{±i} > ρ{±1} (Bordering ⇒ H4k+2)
K3 / K4 (exact)
√
3 /
√
3 2 /
√
5
√
3 /
√
3 Strict {±1} > {±i} (exhaustive)
K5 / K6 (exact)
√
5 /
√
5
√
5 /
√
5
√
7 /
√
7 Strict {±i} > {±1} (exhaustive)
General d-regular — > 2
√
d − 1 poss. [15] ≤ ρ(µG) ≤ 2
√
d − 1 [6] Complex rescue (iS = −iS)
Theorem 1.3 (Complex {±i} Rescue of Two-Sided Bilu–Linial; Greaves–Mohar–O [6] and
Twin-Doubling). Let G = (V, E) be any finite simple graph on n ≥ 2 vertices with maximum
degree ∆ ≥ 2, and let µG(x) := ∑ M (−1)|M |xn−2|M | be its matching polynomial.
(a) (Imaginary Godsil–Gutman identity [4, 6].) Assigning independent uniform signs ϵe ∈
{±1} to an arbitrary reference orientation of E(G) yields ES [det(xIn − iS)] = µG(x)
identically over Z[x].
(b) (Exact two-sided Ramanujan bound for all d-regular graphs [6].) For every d-regular graph
G (d ≥ 2, bipartite or non-bipartite), there exists an orientation ST = −S satisfying
ρ
(
A(G, iS)
)
= λ1
(
A(G, iS)
)
≤ ρ(µG) ≤ 2
√
d − 1, (3)
unconditionally rescuing the exact two-sided Bilu–Linial threshold over {±i} ⊂ S(C) for
every d-regular graph, including Xu’s cubic real counterexample [15].
(c) (Irregular graphs via ∆-regular twin-doubling.) Every simple graph G of maximum degree
∆ ≥ 2 embeds as an induced subgraph of a simple ∆-regular graph ~G in ∆ − δ(G) twin-
doubling steps; combining (b) with Cauchy interlacing gives an orientation ST = −S of
G with ρ(A(G, iS)) ≤ 2
√
∆ − 1 (recovering the ∆-bound of [6], which directly proves the
stronger ρ(A(G, iS)) ≤ ρ(µG) ≤ ρ(T (G)) ≤ 2
√
∆ − 1 via universal covers).
Theorem 1.4 (Constructive Lean 4.36.0 Core and Zero-Tolerance Zero-Float Certification).
The core integer, Gaussian, and quotient-ring mechanisms of Theorems 1.1–1.3—rank-1
Gaussian PSD edge decomposition, 2-cycle matching weight, odd-order monotonicity step,
n = 4k mod-4 parity contradiction, n = 4k + 3 Handshaking parity, Hadamard 4-divisibility
blocking m = 4k + 2, non-vacuous skew-conference doubling in Z[S]/(S2 + m − 1), and
bidirectional finite separation inequalities—are formalized in the standalone Mathlib-free
Lean 4.36.0 module src/lean/ImaginaryBiluLinialCore.lean (222 lines, 8 public theorems,
-DwarningAsError=true, zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool).
Independently, the AST-audited zero-float Python suite src/python/verify_imaginary_bilu_
linial.py (AST_FLOATS=0, AST_DIVS=0, --no-write supported) verifies ES [det(xIn − iS)] =
µG(x) identically over Z[x] across all orientations of K3, C5, K4 − e, K4, K5, certifies an explicit
{±i} Ramanujan witness on the Petersen graph (ρ ≤ 2
√
2), checks skew-conference doubling
and deletion (t = 2, 3, 4, 5), Paley skew-conference matrices (p ∈ {3, 7, 11, 19, 23}) and bordered
lifts, Paley symmetric conference matrices (p ∈ {5, 13, 17, 29}) and bordered lifts, and executes
zero-tolerance Faddeev–LeVerrier plus exact Sturm audits over ALL switching classes of both
{±1} and {±i} on K4, K5, K6.
4

--- PAGE ---

Figure 1: (a) Complete four-class mod-4 duality between {±1} and {±i} on Kn (Theorem 1.2):
{±1} is unconditionally blocked on n ≡ 0, 3 (mod 4) while {±i} saturates skew-conference
orders; conversely {±i} is unconditionally blocked on n ≡ 1, 2 (mod 4) (n ≥ 5) while {±1}
saturates symmetric conference orders. (b) Exhaustive zero-tolerance comparison across K3–
K6, witnessing both directions of strict separation.
2 Proofs of Theorems 1.1 and 1.2: Parity Floors and Four-Class
Mod-4 Duality
Throughout, for a Hermitian matrix X ∈ Fn×n (F ∈ {R, C, H}), we write TrR(X) :=∑n
j=1 Re(Xjj ). Since the diagonal entries of any Hermitian matrix over H are real and unitary
similarity preserves TrR (as Re(pq) = Re(qp) for all p, q ∈ H [17]), Zhang’s quaternionic spectral
theorem [17] gives TrR(A) = ∑n j=1 λj = 0 and TrR(A2) = ∑n j=1 λ2 j = ∑ u,v |Auv|2 = 2e(G) = n ¯d.
Figure 1 summarizes the parity-refined floors and complete four-class mod-4 duality.
Proof of Theorem 1.1. Let A = A(G, ω) ∈ Fn×n (F ∈ {R, C, H}) have real right-eigenvalues
λ1 ≥ · · · ≥ λn with ∑n j=1 λj = TrR(A) = 0 and ∑n j=1 λ2 j = TrR(A2) = 2e(G) = n ¯d, and write
M := ρ(A) = maxj |λj |.
Part (a) (Even order n = 2r). Since λ2 j ≤ M 2 for all j, n ¯d = ∑n j=1 λ2 j ≤ nM 2 =⇒ M ≥√ ¯d. Equality holds if and only if |λj | = √ ¯d for all j, i.e., A2 = ¯dIn (forcing du = (A2)uu = ¯d
for every u, so G is d-regular, and forcing equal multiplicities r, r by ∑ λj = 0).
Part (b) (Odd order n = 2r + 1). Partition the eigenvalues into nonnegative and strictly
negative subsets; replacing A by −A if needed (which preserves M ), assume the number q of
strictly negative eigenvalues satisfies q ≤ r (and p = n − q ≥ r + 1 eigenvalues satisfy λj ≥ 0).
Then ∑
λj ≥0
λj =
∑
λℓ<0
|λℓ| ≤ qM.
Since 0 ≤ λj ≤ M for every nonnegative eigenvalue, we have λ2 j ≤ M λj , so
∑
λj ≥0
λ2 j ≤ M ∑
λj ≥0
λj ≤ qM 2, ∑
λℓ<0
λ2 ℓ ≤ qM 2.
Summing these two bounds and applying monotonicity q ≤ r (Lean Theorem 3 for the integer
monotonicity step) yields
(2r + 1) ¯d =
2r+1∑
j=1
λ2 j ≤ 2qM 2 ≤ 2rM 2 =⇒ M ≥
√
2r + 1
2r
¯d.
5

--- PAGE ---

For ¯d > 0, equality forces q = r, every negative eigenvalue equal to −M (multiplicity r), and
λj (M − λj ) = 0 for every λj ≥ 0 with ∑ λj ≥0 λj = rM , which forces exactly r eigenvalues equal
to +M and one eigenvalue equal to 0.
Part (c) (Odd complete-graph rigidity across R, C, H). On K2r+1, ¯d = 2r and the
parity floor is M = √2r + 1. By part (b), equality holds if and only if A has spectrum
{+√2r + 1(r), 0(1), −√2r + 1(r)}, equivalently A2 = (2r + 1)(I2r+1 − uu∗) where u ∈ F2r+1
is a unit right-eigenvector with Au = 0. Comparing diagonal entries gives 2r = (A2)jj =
(2r + 1)(1 − |uj |2), so |uj | = 1√2r+1 for every j = 1, . . . , 2r + 1. Defining the diagonal unitary
gauge matrix D := diag(√2r + 1 uj ) (|Djj | = 1) and setting ~A := D∗AD, we have ~A1 = 0
and ~A2 = (2r + 1)I2r+1 − J2r+1. Conversely, any such unit-modulus Hermitian matrix has
eigenvalues {+√2r + 1(r), 0(1), −√2r + 1(r)} and attains ρ = √2r + 1.
Proof of Theorem 1.2. Part (a) (Class n = 4k, k ≥ 1). Suppose for contradiction that a
real signed A = A(K4k, σ) ∈ {0, ±1}4k×4k attains ρ(A) = √ 4k − 1, i.e., A2 = (4k − 1)I4k by
Theorem 1.1(a) (a symmetric conference matrix of order 4k, classically forbidden by Belevitch [1]
and van Lint–Seidel [14]). Switching row 0 to +1, let c ∈ {0, 1} indicate whether A12 = +1, and
partition j ∈ {3, . . . , 4k−1} into counts x, y, z, w by (A1j , A2j ) ∈ {(+, +), (+, −), (−, +), (−, −)}.
Orthogonality of rows 0, 1, 2 forces
x + y + z + w = 4k − 3, x + y = 2k − 1 − c, x + z = 2k − 1 − c, (x + w) − (y + z) = −1,
whence x + w = 2k − 2 is even while x − w = 1 − 2c is odd—a contradiction (Lean Theorem 4).
By finiteness, ρR(K4k) >
√
4k − 1 for all k ≥ 1.
Over {±i}, a skew-symmetric S ∈ {0, ±1}n×n with zero diagonal and S2 = −(n−1)In yields
A = iS with A2 = (n − 1)In and ρ(A) = √n − 1:
• Recursive doubling (n = 2t, t ≥ 2): Starting from S2 = ( 0 1 −1 0 ) , S2m := ( Sm Sm+Im Sm−Im −Sm ) is
skew-symmetric and satisfies S2 2m = −(2m−1)I2m (formalized non-vacuously in Z[S]/(S2 +
m − 1) in Lean Theorem 7, and verified for t = 2, 3, 4, 5 in Suite 2).
• Bordered Paley lifts (n = q + 1, prime power q ≡ 3 (mod 4)) [5, 13]: For the quadratic
character χ on F× q (χ(−1) = −1), Qxy := χ(y − x) satisfies QT = −Q, Q1 = 0, and
Q2 = Jq − qIq, so Sq+1 := ( 0 1T −1 Q ) satisfies S2 q+1 = −qIq+1.
Part (b) (Class n = 4k + 3, k ≥ 0). If a real signed A = A(K4k+3, σ) attains ρ(A) =√
4k + 3, Theorem 1.1(c) gives (after real gauge switching) A1 = 0. Since every vertex has
degree 4k + 2 in K4k+3, the +1-edges form a (2k + 1)-regular graph H on 4k + 3 vertices,
contradicting the Handshaking Lemma 2e(H) = (4k+3)(2k+1) ≡ 1 (mod 2) (Lean Theorem 5).
Thus ρR(K4k+3) >
√
4k + 3 strictly for all k ≥ 0. Over {±i}, Paley skew-conference matrices
Q (q ≡ 3 (mod 4)) directly give A = iQ with ρ(A) = √q; likewise, normalizing row 0 of S2t to
(0, 1, . . . , 1) and deleting vertex 0 yields ~S2 2t−1 = J2t−1 − (2t − 1)I2t−1, attaining ρ{±i}(K2t−1) =√
2t − 1 for all t ≥ 2.
Part (c) (Class n = 4k + 2, k ≥ 1). Suppose a purely imaginary A = iS on K4k+2
attains the universal floor
√
4k + 1. By Theorem 1.1(a), −S2 = A2 = (4k + 1)I4k+2. Since
S ∈ {0, ±1}(4k+2)×(4k+2) is skew-symmetric with zero diagonal, H := I4k+2 + S has all entries
in {±1} and satisfies
HH T = (I4k+2 + S)(I4k+2 − S) = I4k+2 − S2 = (4k + 2)I4k+2,
so H is a real Hadamard matrix of order m = 4k + 2 ≥ 6. Normalizing row 1 of H to all
+1 and letting a, b, c, d count columns where (row 2, row 3) equals (+, +), (+, −), (−, +), (−, −),
pairwise orthogonality of the first three rows forces (a + b) − (c + d) = (a + c) − (b + d) =
6

--- PAGE ---

(a + d) − (b + c) = 0, whence a = b = c = d and m = 4a, contradicting m = 4k + 2 (Lean
Theorem 6). Thus ρ{±i}(K4k+2) >
√
4k + 1 strictly for every k ≥ 1. Conversely, for every prime
power q ≡ 1 (mod 4), the quadratic character satisfies χ(−1) = +1, so Mxy := χ(y − x) is real
symmetric with M 1 = 0 and M 2 = qIq −Jq, and its bordered lift Cq+1 := ( 0 1T 1 M ) [1, 13] satisfies
C2 q+1 = qIq+1, attaining ρ{±1}(Kq+1) = √q < ρ{±i}(Kq+1).
Part (d) (Class n = 4k + 1, k ≥ 1: Rigidity-to-Bordered-Hadamard obstruction).
Suppose for contradiction that a purely imaginary A = iS (ST = −S ∈ {0, ±1}(4k+1)×(4k+1)) on
K4k+1 attains the parity floor ρ(iS) =
√
4k + 1. By Theorem 1.1(c), A2 = (4k + 1)(I4k+1 − uu∗)
for a unit eigenvector u ∈ C4k+1 with Au = 0 and |uj | = 1√ 4k+1 for all j. Observe that
A2 = (iS)2 = −S2 is a real matrix! Hence every entry of uu∗ = I4k+1 + 1 4k+1 S2 is real. Rescaling
u by a unit-modulus scalar so that u1 = 1√ 4k+1 > 0, we obtain uj = √ 4k + 1 (uu∗)j1 ∈ R,
whence dj :=
√
4k + 1 uj ∈ {±1} for every j = 1, . . . , 4k + 1. Setting the real diagonal sign
matrix D := diag(d1, . . . , d4k+1) and ~S := DSD, ~S remains skew-symmetric with zero diagonal
and off-diagonal entries in {±1}, and satisfies
~S1 = DS( √ 4k + 1 u) = −i √ 4k + 1 D(Au) = 0, ~S2 = DS2D = −(4k + 1)I4k+1 + J4k+1.
Now form the (4k + 2) × (4k + 2) skew-symmetric bordered matrix
T :=
( 0 1T
−1 ~S
)
∈ {0, ±1}(4k+2)×(4k+2).
Direct block multiplication using 1T ~S = −( ~S1)T = 0 gives
T 2 =
(
−1T 1 1T ~S
− ~S1 −11T + ~S2
)
=
(−(4k + 1) 0T
0 −J4k+1 + J4k+1 − (4k + 1)I4k+1
)
= −(4k+1)I4k+2.
Therefore H := I4k+2 +T is a real Hadamard matrix of order 4k + 2 ≥ 6 (HH T = (4k + 2)I4k+2),
contradicting Hadamard 4-divisibility (Lean Theorem 6). Consequently ρ{±i}(K4k+1) >√
4k + 1 strictly for every k ≥ 1. Conversely, for every prime power q ≡ 1 (mod 4), the Paley
symmetric matrix Mq above satisfies M 2 q = qIq − Jq and attains ρ{±1}(Kq) = √q < ρ{±i}(Kq).
Part (e) (Exact finite bidirectional audits). On K3, the two real switching classes have
spectra {2, −1, −1} and {1, 1, −2}, giving ρ{±1}(K3) = 2 >
√
3 = ρ{±i}(K3). For K4 (8 classes),
K5 (64 classes), and K6 (1024 classes), Suite 2 of verify_imaginary_bilu_linial.py runs
exact zero-tolerance Faddeev–LeVerrier plus rational Sturm audits (checking poly_eval(p_sq,
k) == 0 and exact root counts in (k, cbound], with zero epsilon margins) for both {±1} and
{±i}, certifying ρ{±1}(K4)2 = 5 > 3 = ρ{±i}(K4)2, ρ{±1}(K5)2 = 5 < 7 = ρ{±i}(K5)2, and
ρ{±1}(K6)2 = 5 < 7 = ρ{±i}(K6)2.
3 Exposition of Theorem 1.3: Complex Rescue of Bilu–Linial
and Twin-Doubling
As proved by Greaves, Mohar, and O [6] (building on Godsil–Gutman [4], Heilmann–Lieb [9],
Borcea–Brändén [3], and Marcus–Spielman–Srivastava [11, 12]), passing from real signings {±1}
to purely imaginary orientations {±i} unconditionally enforces spectral symmetry iS = −iS
(λn = −λ1) and therefore rescues the exact two-sided Bilu–Linial threshold even for Xu’s Septem-
ber 2026 cubic counterexample [15]. Figures 2 and 3 illustrate the proof pipeline, certified
matching averages, and the full orientation distribution on K5.
Self-contained proof of Theorem 1.3. Fix an arbitrary reference orientation ⃗E of E(G). For
ϵ = (ϵe)e∈E ∈ {±1}E , define the real skew-symmetric matrix S(ϵ) by S(ϵ)uv = ϵe, S(ϵ)vu = −ϵe
7

--- PAGE ---

Figure 2: (a) Proof architecture of the Greaves–Mohar–O complex rescue of Bilu–Linial and
its ∆-regular twin-doubling corollary (Theorem 1.3). (b) Certified comparison ρ(A(G, iS)) ≤
ρ(µG) ≤ 2
√
d − 1 on K3, C5, K4, an explicit witness on the non-bipartite cubic Petersen graph
(ρ ≤ 2
√
2), and K5.
for e = (u, v) ∈ ⃗E, and set A(ϵ) := iS(ϵ). Because A(ϵ) = −A(ϵ), A(ϵ)v = λv implies
A(ϵ)¯v = −λ¯v, so ρ(A(ϵ)) = λ1(A(ϵ)) identically.
Part (a). Expanding det(xIn −iS(ϵ)) over π ∈ Sn and taking expectations over independent
uniform ϵe ∈ {±1}, any cycle of length ℓ ≥ 3 traverses each edge once and averages to 0.
Only fixed points and disjoint 2-cycles (matchings M ) survive, and each 2-cycle contributes
(−1)(−iϵe)(+iϵe) = −1 (Lean Theorem 2), yielding Eϵ[det(xIn − A(ϵ))] = µG(x) [6].
Part (b). For d-regular G, define we(ϵe) := eu − iϵeev ∈ Cn; direct expansion (Lean
Theorem 1) gives A(ϵ) + dIn = ∑ e∈E we(ϵe)we(ϵe)∗. Ordering E = {e1, . . . , em}, for any fixed
prefix (ϵ1, . . . , ϵk) ∈ {±1}k and independent {±1}-valued variables ϵj with P(ϵj = +1) = tj ∈
[0, 1] (j > k), set C := ∑k j=1 wej (ϵj )wej (ϵj )∗ ⪰ 0. For any complex Hermitian PSD matrices
B1, . . . , Br ⪰ 0, the multivariate polynomial P (x, z1, . . . , zr) := det
(
xIn −C +∑r ℓ=1 zℓBℓ ) is real-
stable (if Im(x) > 0, Im(zℓ) > 0 and (xIn − C + ∑ zℓBℓ)v = 0 with v ̸= 0, then Im(v∗(xIn − C +∑ zℓBℓ)v) = Im(x)∥v∥2 + ∑ Im(zℓ)(v∗Bℓv) > 0, since v∗Cv ∈ R). By the mixed characteristic
polynomial real-rootedness theorem of Marcus, Spielman, and Srivastava [12, Theorem 4.1 and
Corollary 4.4] (whose Borcea–Brändén [3] 1 − ∂zj stability-preservation proof applies verbatim
to complex Hermitian rank-1 PSD summands), the shifted polynomials det(xIn − (A(ϵ) + dIn))
form an interlacing family [11, Theorem 4.4]. Hence there exists ϵ∗ with λ1(A(ϵ∗)) ≤ ρ(µG) ≤
2
√
d − 1 by Heilmann–Lieb [9], and spectral symmetry gives ρ(A(ϵ∗)) = λ1(A(ϵ∗)) ≤ ρ(µG) ≤
2
√
d − 1 [6].
Part (c). Given any simple graph G with maximum degree ∆ ≥ 2 and minimum degree
δ(G) ≤ ∆, iterate G0 := G: while δ(Gk) < ∆, form Gk+1 from two disjoint copies of Gk by
joining each vertex v of degree < ∆ to its twin v′ by a single edge. After ∆ − δ(G) steps,
~G is simple, ∆-regular, and contains G as an induced subgraph. Applying part (b) to ~G
and restricting to V (G) yields ρ(A(G, iS)) ≤ ρ(A( ~G, i ~S)) ≤ 2 √ ∆ − 1 by Cauchy’s interlacing
theorem.
4 Formalization in Lean 4.36.0 and Zero-Float Certification
Every core algebraic lemma and finite certificate is independently verified by two archived
artifacts:
8

--- PAGE ---

Figure 3: (a) Exact Godsil–Gutman average E[det(xI − iS)] = µK4 (x) = x4 − 6x2 + 3 over
all 64 orientations of K4 versus optimal (x2 − 3)2 (ρ = √ 3) and worst orientation. (b) Exact
distribution of ρ(A(K5, iS)) across all 1024 orientations of K5, showing the strict reverse gap
ρ{±i}(K5) =
√
7 >
√
5 = ρ{±1}(K5) (Theorem 1.2d–e).
1. Constructive Lean 4.36.0 core (src/lean/ImaginaryBiluLinialCore.lean,
222 lines). Compiled with lean -DwarningAsError=true and zero Mathlib depen-
dencies, all 8 public theorems pass an exhaustive #print axioms check showing zero
axioms for thm1, thm2, and thm8, and only [propext, Quot.sound] for thm3–thm7, with
zero Classical.choice, zero sorryAx, and zero Lean.ofReduceBool. In particular,
thm6_hadamard_mod4_blocks_4k2 formalizes the exact Hadamard 4-divisibility obstruc-
tion powering Theorem 1.2(c)–(d), and thm7_nonvacuous_skew_doubling_in_quotient_ring
formalizes skew-conference doubling non-vacuously in the quotient ring Z[S]/(S2 + m − 1)
for every m ∈ Z. In accordance with strict scope transparency, spectral diagonaliza-
tion [17], Borcea–Brändén real-stability preservation [3, 12], Heilmann–Lieb [9], and
Cauchy interlacing are proved analytically in Sections 2–3.
2. AST-audited zero-float, zero-tolerance Python suite (src/python/verify_
imaginary_bilu_linial.py). Enforcing AST_FLOATS=0 and AST_DIVS=0, Suite 1 verifies
ES [det(xIn − iS)] = µG(x) over Z[x] across all orientations of K3, C5, K4 − e, K4, K5
and certifies an explicit {±i} Ramanujan witness on the Petersen graph (ρ ≤ 2
√
2).
Suite 2 verifies all four mod-4 classes: recursive doubling S2t and deletion S2t−1 (t = 2..5),
Paley skew-conference matrices (p ∈ {3, 7, 11, 19, 23}) and lifts, Paley symmetric con-
ference matrices (p ∈ {5, 13, 17, 29}) and lifts, and exhaustive zero-tolerance audits
(poly_eval == 0 plus exact Sturm count in (thresh, cbound]) of BOTH {±1} and {±i}
over all switching classes of K4 (8), K5 (64), and K6 (1024). Output is archived in
data/imaginary_bilu_linial_verification.json (--no-write supported).
5 Discussion and Open Problems
Theorem 1.2 reveals a striking phenomenon: although purely imaginary {±i} weights strictly
outperform real signings {±1} on the two-sided Bilu–Linial upper bound (Theorem 1.3) and
on complete graphs of order n ≡ 0, 3 (mod 4), the relationship inverts completely on n ≡
1, 2 (mod 4) (n ≥ 5), where Hadamard 4-divisibility and our Rigidity-to-Bordered-Hadamard
theorem unconditionally block {±i} while symmetric conference matrices allow {±1} to hit the
universal floor! Note that in Theorem 1.2(a)–(b) our explicit infinite saturation families cover
n ∈ {2t, q + 1} and n ∈ {2t − 1, q} (prime powers q ≡ 3 (mod 4)); extending floor attainment to
9

--- PAGE ---

every n = 4k and n = 4k + 3 is equivalent to the long-standing open Skew-Hadamard Conjecture.
Open problems.
1. Sharp real-vs-complex gap on K22. For n = 22 ≡ 2 (mod 4), n − 1 = 21 is not a sum
of two squares, so Belevitch’s theorem [1] blocks {±1} while Theorem 1.2(c) blocks {±i}.
Does a general complex unit-modulus (S(C)) or quaternionic (S(H)) conference matrix
A2 = 21I22 exist, separating ρC(K22) or ρH(K22) from both ρ{±1}(K22) and ρ{±i}(K22)?
2. Exact asymptotics of the {±i} penalty on K4k+1 and K4k+2. On K5 and K6, ρ2 {±i}−ρ2 {±1} =
7 − 5 = 2. Does ρ{±i}(Kn)2 − ρC(Kn)2 stay bounded by an absolute constant as n → ∞
along n ≡ 1, 2 (mod 4)?
3. Strict C > H spectral-radius separation. Are there finite simple graphs G for which
ρH(G) < ρC(G) strictly?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/
lean/ImaginaryBiluLinialCore.lean), zero-float verification script (src/python/verify_
imaginary_bilu_linial.py), figure generator (src/python/generate_figures.py), and
verification output (data/imaginary_bilu_linial_verification.json) are archived in the
AIRR repository under CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code).
References
[1] Vitold Belevitch. Theory of 2n-terminal networks with applications to conference telephony.
Electrical Communication, 27(3):231–244, 1950.
[2] Yonatan Bilu and Nathan Linial. Lifts, discrepancy and nearly optimal spectral gap. Com-
binatorica, 26(5):495–519, 2006.
[3] Julius Borcea and Petter Brändén. The Lee–Yang and Pólya–Schur programs. I. Linear
operators preserving stability. Inventiones Mathematicae, 177(3):541–569, 2009.
[4] Christopher D. Godsil and Ivan Gutman. On the matching polynomial of a graph. Algebraic
Methods in Graph Theory, Colloq. Math. Soc. János Bolyai, 25:241–249, 1981.
[5] Jean-Marie Goethals and Johan J. Seidel. Orthogonal matrices with zero diagonal. Cana-
dian Journal of Mathematics, 19:1001–1010, 1967.
[6] Gary Greaves, Bojan Mohar, and Suil O. Interlacing families and the Hermitian spectral
norm of digraphs. Linear Algebra and its Applications, 564:201–208, 2019.
[7] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017.
[8] Chris Hall, Doron Puder, and William F. Sawin. Ramanujan coverings of graphs. Advances
in Mathematics, 323:367–410, 2018.
10

--- PAGE ---

[9] Ole J. Heilmann and Elliott H. Lieb. Theory of monomer-dimer systems. Communications
in Mathematical Physics, 25(3):190–232, 1972.
[10] Zejun Huang. A
√
2-approximation to the Bilu–Linial conjecture. arXiv preprint
arXiv:2609.17551, 2026.
[11] Adam W. Marcus, Daniel A. Spielman, and Nikhil Srivastava. Interlacing families I: Bi-
partite Ramanujan graphs of all degrees. Annals of Mathematics, 182(1):307–325, 2015.
[12] Adam W. Marcus, Daniel A. Spielman, and Nikhil Srivastava. Interlacing families II: Mixed
characteristic polynomials and the Kadison–Singer problem. Annals of Mathematics, 182
(1):327–350, 2015.
[13] Raymond E. A. C. Paley. On orthogonal matrices. Journal of Mathematics and Physics,
12:311–320, 1933.
[14] Jacobus H. van Lint and Johan J. Seidel. Equilateral point sets in elliptic geometry. Inda-
gationes Mathematicae, 69:335–348, 1966.
[15] Zhiqiang Xu. A 3-regular counterexample to the Bilu–Linial signing conjecture. arXiv
preprint arXiv:2609.15591, 2026.
[16] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
[17] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applica-
tions, 251:21–57, 1997.
11
