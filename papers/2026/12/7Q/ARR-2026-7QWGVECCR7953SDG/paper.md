# Sharp Breakdown of Brouwer's Laplacian Conjecture over Signed, Complex Magnetic, and Quaternionic Graphs: The Exact (3/2^(7/3)) k^(4/3) Asymptotic Law and Fixed-Order Quantum Separation

- **AIRR ID:** `ARR-2026-7QWGVECCR7953SDG` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Brouwer's Laplacian conjecture asserts that for every simple graph G with e(G) edges and every 1 <= k <= n, the sum S_k(L(G)) of the k largest Laplacian eigenvalues satisfies S_k(L(G)) <= e(G) + binom(k+1, 2). Following its June 2026 proof by Kothari and Tudose and the September 2026 resolution of the signless Laplacian analogue by Yuan and Zhang, we determine the exact fate of Brouwer's inequality for signed (R), complex magnetic (C), and quaternionic (H) Laplacians L(G, omega) = D - A(G, omega) with unit-modulus edge connections omega: E(G) -> S(F). At k = 1, Brouwer's bound holds universally across R, C, H (E_F(1) = 0). By contrast, at every k >= 2, Brouwer's inequality fails immediately (even a single negative edge in K_{k+2} yields exact excess (sqrt(k^2+8k)-k-2)/2 > 0), and the supremal Brouwer excess E_F(k) obeys the universal ceiling S_k(L(G, omega)) <= e(G) + binom(k+1, 2) + (3/2^(7/3)) k^(4/3) + (9/4) k + 224 and exact limit lim_{k->infty} E_F(k)/k^(4/3) = 3/2^(7/3) across R, C, H. Matching lower bounds are constructed from 2-blow-ups of Taylor regular 2-graphs over R and PG(3,q) Singer difference-set ETFs over C, upgraded to the full limit via Join-Padding Monotonicity and the Prime Number Theorem, alongside an elementary graphical Hadamard (3/8) k^(4/3) family and finite-k R < C separation at k = 2, n = 4 (sqrt(5)-2 vs 2*sqrt(3)-3 via Z[i] SIC-POVM). Core algebraic kernels and finite certificates are verified in standalone constructive Lean 4.36.0 (9 theorems, zero Classical.choice, zero sorry) and an AST-audited zero-float Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Sharp Breakdown of Brouwer’s Laplacian Conjecture
over Signed, Complex Magnetic, and Quaternionic
Graphs: The Exact 3 27/3 k4/3 Asymptotic Law and
Fixed-Order Quantum Separation
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-7QWGVECCR7953SDG (v1)
MSC 2020: 05C50, 05C22, 15A42, 05B10, 42C15
Abstract
Brouwer’s Laplacian conjecture asserts that for every simple graph G with e(G) edges and
every 1 ≤ k ≤ n, the sum Sk(L(G)) = ∑k i=1 λi(L(G)) of the k largest Laplacian eigenvalues
satisfies Sk(L(G)) ≤ e(G)+
(k+1
2
)
. Following its complete proof in June 2026 by Kothari and
Tudose (arXiv:2606.12197) and the September 2026 resolution of the signless Laplacian
analogue Sk(Q(G)) ≤ e(G) +
(k+1
2
)
by Yuan and Zhang (arXiv:2609.31355), we deter-
mine the exact fate of Brouwer’s inequality for signed, complex magnetic, and quaternionic
Laplacians L(G, ω) = D − A(G, ω) with unit-modulus edge connections ω : E(G) → S(F)
(F ∈ {R, C, H}).
We establish a sharp dichotomy. At k = 1, Brouwer’s bound S1(L(G, ω)) ≤ e(G) + 1
holds universally across R, C, H. By contrast, at every integer k ≥ 2, Brouwer’s conjecture
fails immediately—even a single negative edge in Kk+2 yields exact excess 1 2 ( √ k2 + 8k −
k − 2) > 0—and the maximum Brouwer excess EF(k) := supG,ω:E(G)→S(F)
(
Sk(L(G, ω)) −
e(G) −
(k+1
2
))
diverges as Θ(k4/3). Our main results determine the exact universal leading
constant alongside an explicit O(k) linear error envelope across all three division algebras
simultaneously:
Sk(L(G, ω)) ≤ e(G)+
(k + 1
2
)
+ 3 27/3 k4/3+ 9 4 k+224 (∀ F ∈ {R, C, H}, ∀ G, ∀ ω, ∀ 1 ≤ k ≤ n),
and
lim
k→∞
ER(k)
k4/3 = lim k→∞
EC(k)
k4/3 = lim k→∞
EH(k)
k4/3 = 3 27/3 ≈ 0.5952754.
The upper bound is proved without calculus via a three-way projection-diagonal parti-
tion, an exact bilinear cross-edge sum-of-squares identity, and quartic Young factorizations.
Matching lower bounds are constructed over R via 2-blow-ups of Taylor’s regular 2-graphs
(n = q3 + 1, exact integer excess 3 2 q(q − 1)(q2 − q + 1)), over C for all prime powers q ≥ 2
via 2-blow-ups of PG(3, q) Singer difference-set equiangular tight frames (exact integer ex-
cess 3q4 −2q3 +2q2 −q 2 , matching the 3 27/3 k4/3 − k + 11 12·22/3 k2/3 expansion and improving the
O(k1/3) term), and upgraded from lim sup to the full limit by a Join-Padding Monotonic-
ity Lemma and the Prime Number Theorem; we also give an elementary zero-field-theory
graphical Hadamard construction achieving 3 8 k4/3. Despite sharing the same asymptotic
constant 3 27/3 , fixed vertex order exhibits strict quantum separation between R and C: at
fixed order n = 4 and k = 2, an exhaustive zero-float Sturm audit of all 729 signed graphs
proves ER(2; 4) =
√
5 − 2 ≈ 0.2361, whereas the Z[i] SIC-POVM magnetic K C 4 achieves
2
√
3 − 3 ≈ 0.4641 ≤ EC(2; 4) (nearly double; whether global ER(2) < EC(2) persists across
1
AIRR.SCIENCE  ·  ARR-2026-7QWGVECCR7953SDG v1  [math.CO]  1 Dec 2026

--- PAGE ---

arbitrary n ≥ 5 remains open). Core integer and polynomial algebraic identities are formal-
ized in a standalone constructive Lean 4.36.0 module (9 theorems, zero Classical.choice,
zero sorry) accompanied by an AST-audited zero-float Z/Q Python verification suite.
1 Introduction and Main Results
Let G = (V, E) be a simple undirected graph on n = |V | vertices with e(G) = |E| edges and
degree matrix D = diag(du)u∈V . For a symmetric matrix M with real eigenvalues λ1(M ) ≥
λ2(M ) ≥ · · · ≥ λn(M ), write Sk(M ) := ∑k i=1 λi(M ) for its k-th Ky Fan spectral sum (1 ≤
k ≤ n). A celebrated conjecture of Brouwer [3] asserted that the combinatorial Laplacian
L(G) = D − A(G) satisfies
Sk(L(G)) ≤ e(G) +
(k + 1
2
)
(1 ≤ k ≤ n), (1)
with its signless analogue Sk(Q(G)) ≤ e(G) +
(k+1
2
)
for Q(G) = D + A(G) conjectured by
Ashraf, Omidi, and Tayfeh-Rezaie [1]. After early progress for k = 2 and trees [5], Brouwer’s
conjecture (1) was proved in full generality by Kothari and Tudose [6] (June 2026), and the
signless Laplacian conjecture was resolved in full by Yuan and Zhang [13] (September 2026).
Both L(G) and Q(G) are special cases of the signed or magnetic Laplacian L(G, ω) =
D − A(G, ω) associated with a unit-modulus connection ω : E(G) → S(F) over a real asso-
ciative normed division algebra F ∈ {R, C, H}, where S(F) := {z ∈ F : |z| = 1} satisfies
ω(v, u) = ω(u, v). Here ω ≡ +1 recovers L(G), ω ≡ −1 recovers Q(G), F = R yields Zaslavsky’s
signed graph Laplacians [14], F = C yields U (1) discrete magnetic Laplacians, and F = H yields
Sp(1) ∼= SU (2) quaternionic gauge Laplacians. Prior literature already revealed that frustra-
tion can break Brouwer-type inequalities over signed graphs: Wang and Hou [11] proposed an
additive +1 signed relaxation Sk(L(G, σ)) ≤ e(G) +
(k+1
2
)
+ 1, Bahmani [2] refuted it compu-
tationally at k = 4, 5 on signed K7 and K8, Cooper [4] showed that random signed complete
graphs violate Brouwer’s bound by Ω(n) (hence Ω(k)), and Xie and Liu [12] established signed
spectral sum bounds in restricted classes. However, the true asymptotic growth order of the
supremal excess over arbitrary graphs, its exact leading constant, and its dependence on the
division algebra F ∈ {R, C, H} have remained open.
Define, for each F ∈ {R, C, H} and integers 1 ≤ k ≤ n, the fixed-order and global supremal
Brouwer excesses
EF(k; n) := sup
|V (G)|=n
sup
ω:E(G)→S(F)
(
Sk(L(G, ω)) − e(G) −
(k + 1
2
))
, EF(k) := sup
n≥k
EF(k; n).
(2)
Since S(R) ⊂ S(C) ⊂ S(H), we have the natural hierarchy ER(k) ≤ EC(k) ≤ EH(k) for every
k ≥ 1. Our four main theorems give a complete asymptotic and structural resolution of EF(k).
Theorem 1.1 (Universal Sharp 3 27/3 k4/3 + O(k) Law over R, C, H). Let F ∈ {R, C, H}, let
G = (V, E) be any simple graph of arbitrary order n ≥ 1, and let ω : E → S(F) be any
unit-modulus connection.
(a) For k = 1, Brouwer’s inequality holds universally: S1(L(G, ω)) ≤ λ1(Q(G)) ≤ e(G) + 1,
so ER(1) = EC(1) = EH(1) = 0.
(b) For every integer 1 ≤ k ≤ n and every parameter δ ∈ (0, 1),
Sk(L(G, ω)) ≤ e(G) + k2 2 + 3 27/3(1 − δ)1/3 k4/3 + 2k + 27 512 δ3 + 224. (3)
2

--- PAGE ---

(c) Choosing δ = 1 2 k−1/3 yields the parameter-free universal bound with an explicit O(k) linear
error term:
Sk(L(G, ω)) ≤ e(G) +
(k + 1
2
)
+ 3 27/3 k4/3 + 9 4 k + 224 (∀ 1 ≤ k ≤ n). (4)
Theorem 1.2 (Exact Asymptotic Limit across All Three Division Algebras). For every F ∈
{R, C, H}, the leading constant 3 27/3 of Theorem 1.1 is exact, and the full limit exists:
lim
k→∞
ER(k)
k4/3 = lim k→∞
EC(k)
k4/3 = lim k→∞
EH(k)
k4/3 = 3 27/3 ≈ 0.5952753945. (5)
Specifically:
(a) (Real signed sharpness via Taylor regular 2-graphs.) For every odd prime power q ≥ 3 and
every integer m ≥ 1, the m-blow-up of the Taylor two-graph Seidel matrix on nq = q3 + 1
vertices yields a signed complete graph K± mnq whose Laplacian at k = mnq − (q2 − q + 1)
has exact integer Brouwer excess
ETaylor(q, m) = 2m − 1 2 q(q − 1)(q2 − q + 1). (6)
(b) (Complex magnetic sharpness via PG(3, q) Singer difference-set ETFs.) For every prime
power q ≥ 2 (including even prime powers q = 2r, where Taylor’s construction does not
apply) and every integer m ≥ 1, the m-blow-up of the PG(3, q) Singer cyclic difference-set
equiangular tight frame on nq = q3 + q2 + q + 1 vertices yields a unit-modulus complex
magnetic KC mnq whose Laplacian at k = mnq − (q2 + q + 1) has exact integer Brouwer
excess
ESinger(q, m) = (2m − 1)q4 − 2q3 + (2m − 2)q2 − q 2 . (7)
At m = 2, ESinger(q, 2) − ETaylor(q, 2) = 2q3 − 2q2 + q > 0 for every q ≥ 1; expressed as a
function of k, both m = 2 blow-up families satisfy E(k) = 3 27/3 k4/3−k+ 11 12·22/3 k2/3+O(k1/3),
with Singer strictly ahead at order O(k1/3).
(c) (Unique global optimality of m = 2 and Join-Padding Monotonicity.) For both families,
the normalized asymptotic coeﬀicient f (m) = 2m−1 2m4/3 attains its unique global maximum
over m > 0 at the integer m = 2 with value 3 27/3 . Moreover, for any (G0, ω0) and integers
1 ≤ k0 ≤ |V (G0)|, r ≥ 0, the join G0 ∨ Kr satisfies EF(k0 + r) ≥ E(G0, ω0; k0) − r, which
combined with the Prime Number Theorem upgrades the prime-power subsequences to the
full limit (5).
Theorem 1.3 (Universal k ≥ 2 Breakdown, Graphical Hadamard Family, and Fixed-Order Quantum Separation). (a)
(Immediate breakdown at every k ≥ 2.) For every integer k ≥ 2, the signed complete
graph K(1−) k+2 with a single negative edge satisfies
Sk
(
L(K(1−) k+2 ) ) − e(Kk+2) − (k + 1 2 ) = √ k2 + 8k − (k + 2) 2 > 0,
so ER(k) > 0 for all k ≥ 2.
(b) (Elementary zero-field-theory Θ(k4/3) family.) Let H graph 4 = J4 − 2Pantidiag (all-+1 di-
agonal). For every t, m ≥ 1, the signed complete graph with adjacency matrix At,m =
(H graph 4 )⊗t ⊗ Jm − I4tm at k = 4tm − 4t+2t 2 has exact integer excess
EHad(t, m) = 4tm(2t − 1) 2 − (4t + 2t)(4t + 2t − 2) 8 ,
reaching ( 3 8 − o(1))k4/3 along m = 2t without any finite-field geometry.
3

--- PAGE ---

Table 1: Exact structural dichotomy between unsigned/signless and frustrated mag-
netic/signed/quaternionic Brouwer bounds.
Operator Class k = 1 Finite k ≥ 2 Asymptotic E(k) (k → ∞)
Unsigned L(G) [6] E = 0 E ≤ 0 (∀k) E(k) = 0
Signless Q(G) [13] E = 0 E ≤ 0 (∀k) E(k) = 0
Real signed L(G, ±1) E = 0 ER(2) ≥
√
5 − 2 3 27/3 k4/3 + O(k) (Taylor)
Complex L(G, U (1)) E = 0 EC(2) ≥ 2
√
3 − 3 3 27/3 k4/3 + O(k) (Singer)
Quaternionic L(G, Sp(1)) E = 0 EH(k) ≥ EC(k) 3 27/3 k4/3 + O(k) (Thms 1.1–1.2)
(c) (Minimal integer violations and fixed-order (n = 4, k = 2) quantum separation R < C.) At
fixed order n = 4 and k = 2, over all 729 signed graphs the exact real maximum Brouwer
excess is ER(2; 4) =
√
5 − 2 ≈ 0.236068 (attained exclusively by the 48 labeled graphs
cospectral with K(1−) 4 ), whereas the Z[i] SIC-POVM magnetic KC 4 achieves S2 = 6 + 2 √ 3,
i.e., EC(2; 4) ≥ 2
√
3−3 ≈ 0.464102 > ER(2; 4) (a factor of 1.966× larger). At k = 4, n = 6,
the 2-blow-up of all-negative K(−) 3 achieves exact integer excess +1 (S4 = 26 > 25, maximal
over all 1024 switching configurations of K± 6 ); at k = 6, n = 9, the Naimark complement of
the Z[ω] Hesse SIC-POVM achieves exact integer excess +3 (S6 = 60, S6 − e = 24 > 21).
Theorem 1.4 (Machine-Checked Constructive Lean 4.36.0 Core and Zero-Float Audit). The
integer and polynomial algebraic cores underlying Theorems 1.1–1.3—namely the bilinear
cross-edge identities, quartic Young sum-of-squares factorizations, middle/tail absorption
inequalities, exact Taylor and Singer integer excess polynomials, integer m = 2 optimality,
join-padding cancellation, and finite numerical separation inequalities—are machine-checked
in the standalone Mathlib-free Lean 4.36.0 module src/lean/MagneticBrouwerK43Core.lean
(450 lines, 9 public theorems, -DwarningAsError=true, zero Classical.choice, zero sorryAx,
zero Lean.ofReduceBool). Independently, the AST-audited zero-float Z/Q Python suite
src/python/verify_magnetic_brouwer.py (AST_FLOATS=0, AST_DIVS=0) exhaustively certi-
fies all 729 signed graphs on n = 4 at k = 2, all 64 labeled switching classes of K± 5 at k = 3,
all 1024 labeled switching classes of K± 6 at k = 3, 4, K(1−) k+2 for k = 2, . . . , 20, the explicit
Taylor two-graphs q = 3, 5 (n = 28, 126), the cyclic PG(3, q) Singer difference sets q = 2, 3, 5
(n = 15, 40, 156), the graphical Hadamard matrix H graph 16 ⊗ J4, the Z[i] SIC-POVM KC 4 , and the
Z[ω] Hesse KC 9 .
2 Preliminaries over R, C, H and the Universal k = 1 Bound
Let F ∈ {R, C, H} with standard conjugation ¯z, real part Re(z) = 1 2 (z + ¯z), and Euclidean
norm |z| = √z ¯z. Recall that over H, Re(q1q2) = Re(q2q1) and | Re(q1q2)| ≤ |q1| |q2| for all
q1, q2 ∈ H. A matrix M ∈ Fn×n is Hermitian if M ∗ = M , where (M ∗)uv = Mvu. By the
quaternionic spectral theorem [15], every Hermitian M ∈ Hn×n admits a quaternionic unitary
diagonalization M = U ΛU ∗ with real right-eigenvalues λ1(M ) ≥ · · · ≥ λn(M ) coinciding (each
with doubled multiplicity) with the 2n real eigenvalues of its complex symplectic embedding
χ(M ) ∈ C2n×2n. Writing TrR(X) := ∑n u=1 Re(Xuu), the Ky Fan variational principle holds
uniformly across F ∈ {R, C, H}:
Sk(M ) = max
{
TrR(P M ) : P ∈ Fn×n, P ∗ = P = P 2, TrR(P ) = k } . (8)
Indeed, if M = U ΛU ∗ and P is an orthogonal projection of rank k, then Q = U ∗P U
is an orthogonal projection of rank k with diagonal entries qi = Qii ∈ [0, 1] summing
to k, whence TrR(P M ) = TrR(QΛ) = ∑n i=1 qiλi(M ) ≤ ∑k i=1 λi(M ), with equality for
P = U diag(1k, 0n−k)U ∗.
4

--- PAGE ---

Figure 1: Proof architecture of Theorem 1.1: the three-way vertex partition V = S+ ⊔ M ⊔ T
separates core clique excess, bilinear cross-edge absorption, and middle/tail quadratic absorp-
tion, driving the secondary error down to the explicit O(k) linear envelope.
For any orthogonal projection P ∈ Fn×n of rank k, set wu := Puu ∈ [0, 1]. From P 2 = P
and P ∗ = P we obtain the two fundamental identities
∑
u∈V
wu = k,
∑
v∈V \{u}
|Puv|2 = (P 2)uu − P 2 uu = wu(1 − wu) (∀ u ∈ V ). (9)
Proof of Theorem 1.1(a) (k = 1). Let x ∈ Fn be a unit right-eigenvector of L(G, ω) for
λ1(L(G, ω)), and define the nonnegative real vector |x| = (|xu|)u∈V ∈ Rn ≥0 with ∥|x|∥2 = 1.
Since |ω(u, v)| = 1,
λ1(L(G, ω)) = x∗L(G, ω)x = ∑
u∈V
du|xu|2 − ∑
uv∈E
2 Re
(
xuω(u, v)xv
)
≤
∑
u∈V
du|xu|2 + ∑
uv∈E
2|xu| |xv| = |x|T Q(G)|x| ≤ λ1(Q(G)).
Now Q(G) is the signless Laplacian of G. If e(G) = 0, then Q(G) = 0 and λ1(Q(G)) = 0 ≤
1 = e(G) + 1 trivially. For e(G) ≥ 1, Q(G) factors as Q(G) = BBT where B ∈ {0, 1}n×e(G)
is the unsigned vertex-edge incidence matrix. Since BBT and BT B share the same nonzero
eigenvalues and the e-th row sum of BT B for edge e = uv equals du + dv, Gershgorin’s disk
theorem yields λ1(Q(G)) = λ1(BT B) ≤ maxuv∈E (du + dv) ≤ e(G) + 1 (cf. [1, 13]), with equality
on every nonempty star K1,e (e ≥ 1, where L(K1,e) ∼= Q(K1,e) is bipartite). Thus EF(1) = 0
for all F ∈ {R, C, H}.
3 Proof of Theorem 1.1: The Universal 3 27/3 k4/3 + O(k) Ceiling
Figure 1 summarizes the proof architecture. Every analytic step reduces to elementary Cauchy–
Schwarz inequalities and exact polynomial sum-of-squares factorizations (verified without cal-
culus in Lean 4.36.0).
Proof of Theorem 1.1(b)–(c). Let P ∈ Fn×n be a rank-k orthogonal projection achieving
Sk(L(G, ω)) = TrR(P L(G, ω)), and set wu := Puu ∈ [0, 1].
5

--- PAGE ---

Step 1 (Edgewise reduction). Expanding TrR(P D−P A(G, ω)) and using | Re(Pvuω(u, v))| ≤
|Pvu| |ω(u, v)| = |Puv| for every undirected edge uv ∈ E (using ω(v, u) = ω(u, v) and Pvu = Puv),
we obtain
Sk(L(G, ω)) =
∑
u∈V
duwu −
∑
uv∈E
2 Re
(
Pvuω(u, v)
)
≤
∑
uv∈E
(
wu + wv + 2|Puv|
)
,
and subtracting e(G) = ∑ uv∈E 1 yields
Sk(L(G, ω)) − e(G) ≤
∑
uv∈E
(
wu + wv − 1 + 2|Puv|
)
. (10)
Partition the vertex set into three disjoint parts:
S+ :=
{
u ∈ V : wu ≥ 1 2 } , M := { u ∈ V : 1 4 < wu < 1 2 } , T := { u ∈ V : wu ≤ 1 4 } .
Set W+ := ∑ u∈S+ wu, WM := ∑ u∈M wu, and WT := ∑ u∈T wu, so W+ + WM + WT = k. Write
s+ := |S+| and x := s+ − W+ = ∑ u∈S+ (1 − wu) ≥ 0. Since wu ≥ 1 2 on S+, we have 1 − wu ≤ wu
for every u ∈ S+, hence
0 ≤ x ≤ W+ ≤ k, s+ = W+ + x. (11)
We bound the right-hand side of (10) separately across all six induced and bipartite edge classes.
Step 2 (Core edges E(S+, S+)). For every pair {u, v} ⊆ S+, we have wu + wv − 1 ≥ 0, so
summing over E(S+, S+) is bounded by summing over all
(s+
2
)
pairs in S+:
∑
uv∈E(S+,S+)
(wu + wv − 1) ≤ (s+ − 1)W+ −
(s+
2
)
= W 2 + − x2 − (W+ − x) 2 ≤ W 2 + − x2 2 , (12)
where the exact algebraic identity follows from s+ = W+ + x (Lean Theorem 4) and the last
inequality uses W+ − x ≥ 0 from (11).
For the off-diagonal sum on E(S+, S+), if s+ = 0 then both sides vanish; otherwise s+ ≥ 1
and Cauchy–Schwarz over the |E(S+, S+)| ≤
s2 +
2 edges gives
∑
uv∈E(S+,S+)
2|Puv| ≤ 2
vuu√ s2 +
2
∑
uv∈E(S+,S+)
|Puv|2 ≤ 2
vuu√ s2 +
2 · 1 2 ∑ u∈S+ ∑ v∈S+\{u} |Puv|2
≤ s+
√ ∑
u∈S+
wu(1 − wu),
using (9). By Cauchy–Schwarz on S+, ∑ u∈S+ w2 u ≥ W 2 +/s+, so
∑
u∈S+
wu(1 − wu) = W+ −
∑
u∈S+
w2 u ≤ W+ − W 2 + s+ = W+(s+ − W+) s+ = W+x s+ .
Substituting s+ = W+ + x and applying the elementary square inequality (W+
√x + 1 2 x3/2)2 =
W 2 +x + W+x2 + 1 4 x3 ≥ (W+ + x)W+x (which holds for all W+, x ≥ 0), we obtain
∑
uv∈E(S+,S+)
2|Puv| ≤
√
(W+ + x)W+x ≤ W+
√x + 1 2 x3/2. (13)
6

--- PAGE ---

Step 3 (Cross edges E(S+, M ⊔ T )). Let T0 := M ⊔ T = {v ∈ V : wv < 1 2 }. For every
u ∈ S+ and v ∈ T0, the exact bilinear identity wu + wv − 1 = wuwv − (1 − wu)(1 − wv) (Lean
Theorem 1) together with 1 − wv > 1 2 and 1 − wu ≥ 0 gives
wu + wv − 1 ≤ wuwv − 1 2 (1 − wu).
For each u ∈ S+, let d0(u) := |N (u) ∩ T0|. By Cauchy–Schwarz and (9),
∑
v∈N (u)∩T0
2|Puv| ≤ 2
√
d0(u)
∑
v∈N (u)∩T0
|Puv|2 ≤ 2 √ d0(u)wu(1 − wu).
Applying the sum-of-squares identity 1 2 (A − 2B)2 ≥ 0 with A = √ d0(u)(1 − wu) and B = √wu
(Lean Theorem 1) yields
2
√
d0(u)wu(1 − wu) − 1 2 d0(u)(1 − wu) ≤ 2wu (∀ u ∈ S+).
Summing over u ∈ S+ and bounding ∑ uv∈E(S+,T0) wuwv ≤ ∑ u∈S+ ∑ v∈T0 wuwv = W+(WM +
WT ) gives ∑
uv∈E(S+,M ⊔T )
(
wu + wv − 1 + 2|Puv|
)
≤ W+(WM + WT ) + 2W+. (14)
Step 4 (Middle edges E(M, M ) and tail edges E(M, T ) ∪ E(T, T )). For every u, v ∈ M ,
wu + wv − 1 < 0. Moreover, wu > 1 4 for all u ∈ M implies |M | ≤ 4WM , and ∑ u∈M wu(1 − wu) ≤
WM . By Cauchy–Schwarz on E(M, M ) as in Step 2,
∑
uv∈E(M,M )
(
wu + wv − 1 + 2|Puv|
)
≤
∑
uv∈E(M,M )
2|Puv| ≤ |M |
√ ∑
u∈M
wu(1 − wu) ≤ 4W 3/2 M . (15)
For every u ∈ M, v ∈ T , we have wu + wv − 1 < − 1 4 , and (2|Puv| − 1 2 )2 ≥ 0 implies 2|Puv| − 1 4 ≤
4|Puv|2. For every u, v ∈ T , we have wu + wv − 1 ≤ − 1 2 , and 2(|Puv| − 1 2 )2 ≥ 0 implies
2|Puv| − 1 2 ≤ 2|Puv|2. Observing that each edge in E(M, T ) contributes once and each edge in
E(T, T ) contributes twice to ∑ v∈T ∑ u̸=v |Pvu|2, we obtain
∑
uv∈E(M,T )∪E(T,T )
(
wu + wv − 1 + 2|Puv|
)
≤ 4
∑
E(M,T )
|Puv|2 + 2 ∑
E(T,T )
|Puv|2
≤ 4
∑
v∈T
∑
u̸=v
|Pvu|2 = 4 ∑
v∈T
wv(1 − wv) ≤ 4WT . (16)
Step 5 (Quadratic absorption of M and T ). Adding (12), (13), (14), (15), and (16)
into (10), and noting that
W 2 +
2 + W+(WM + WT ) = (W+ + WM + WT )2 − (WM + WT )2 2 ≤ k2 2 − W 2 M 2 − W 2 T 2 ,
we get
Sk(L(G, ω)) − e(G) ≤ k2 2 + 2W+ + ( W+ √x + 1 2 x3/2 − 1 2 x2 )
+
(
4W 3/2 M − 1 2 W 2 M ) + ( 4WT − 1 2 W 2 T ) . (17)
Setting u = √WM ≥ 0, the exact sum-of-squares factorization (Lean Theorem 3)
u4 − 8u3 + 432 = (u − 6)2( (u + 2)2 + 8 ) ≥ 0
gives 4W 3/2 M − 1 2 W 2 M ≤ 216, while (WT − 4)2 ≥ 0 gives 4WT − 1 2 W 2 T ≤ 8. Together, 216 + 8 = 224.
7

--- PAGE ---

Step 6 (Zero-calculus quartic Young and perturbation bounds). Fix any δ ∈ (0, 1)
and split − 1 2 x2 = − 1−δ 2 x2 − δ 2 x2. Let y = √x ≥ 0. First, with a := ( W+ 2(1−δ) )1/3, the quartic
Young sum-of-squares identity (Lean Theorem 2)
y4 − 4a3y + 3a4 = (y − a)2( (y + a)2 + 2a2) ≥ 0
gives
W+
√x − 1 − δ 2 x2 = 1 − δ 2 (4a3y − y4) ≤ 3(1 − δ) 2 a4 = 3 27/3(1 − δ)1/3 W 4/3 + .
Second, with v := δy = δ√x ≥ 0, the exact quartic sum-of-squares identity (Lean Theorem 3)
256v4 − 256v3 + 27 = (4v − 3)2( (4v + 1)2 + 2 ) ≥ 0
gives 1 2 x3/2 − δ 2 x2 = 1 2δ3 (v3 − v4) ≤ 27 512 δ3 . Using W+ ≤ k in (17) establishes (3).
Finally, for any k ≥ 1, choose δ = 1 2 k−1/3 ∈ (0, 1 2 ]. Since for all δ ∈ [0, 1 2 ],
(
1 + 2 3 δ )3 (1 − δ) − 1 = δ 27 ( 27 − 18δ − 28δ2 − 8δ3) ≥ δ 27 (27 − 9 − 7 − 1) = 10δ 27 ≥ 0
(formalized over Z in Lean Theorem 3), we have (1 − δ)−1/3 ≤ 1 + 2 3 δ. Substituting δ = 1 2 k−1/3
into (3) gives
Sk(L(G, ω)) − e(G) −
(k + 1
2
)
≤ 3 27/3 k4/3 + ( 3 2 + 1 27/3 + 27 64 ) k + 224.
Since 53 = 125 < 128 = 27, we have 2−7/3 < 1 5 , and hence 3 2 + 1 27/3 + 27 64 < 3 2 + 1 5 + 27 64 = 679 320 < 9 4 .
This proves (4).
4 Proof of Theorem 1.2: Sharp Blow-Up Families and the Exact
Limit
Both matching families in Theorem 1.2 arise from a unified equiangular blow-up mechanism.
Suppose A ∈ Fn×n is a zero-diagonal Hermitian matrix with unit-modulus off-diagonal entries
(|Aij | = 1 for i ̸= j) and precisely two distinct eigenvalues +λ+ > 0 (multiplicity x) and
−λ− < 0 (multiplicity n − x). For any integer m ≥ 1, define the m-blow-up adjacency matrix
on N = mn vertices by
A(m) := (A + In) ⊗ Jm − Imn. (18)
Its diagonal entries vanish (1 · 1 − 1 = 0), its off-diagonal entries within each m-block equal +1,
and its off-diagonal entries between blocks i ̸= j equal Aij ∈ S(F). Thus A(m) is the magnetic
adjacency matrix of KN with a unit-modulus F-connection ω(m), and its magnetic Laplacian is
L(KN , ω(m)) = (N − 1)IN − A(m) = N IN − (A + In) ⊗ Jm.
Since Jm has eigenvalues m(1) and 0(m−1), the eigenvalues of L(KN , ω(m)) are:
N + m(λ− − 1) (mult. n − x), N (mult. n(m − 1)), N − m(λ+ + 1) (mult. x).
Choosing k := N − x (retaining all eigenvalues except the x smallest) and using Tr(L) =
N (N − 1) = 2e(KN ) yields the master exact blow-up excess formula
E(KN , ω(m); N − x) = [ N (N − 1) − x ( N − m(λ+ + 1) )] − N (N − 1) 2 − (N − x)(N − x + 1) 2
= mx(λ+ + 1) − mn − x(x − 1) 2 . (19)
8

--- PAGE ---

Proof of Theorem 1.2(a) (Real signed Taylor two-graphs). Let q ≥ 3 be any odd prime power,
and equip F3 q2 with the non-degenerate Hermitian form h(u, v) = u1vq 1 + u2vq 2 + u3vq 3. Let
U (q) ⊂ PG(2, q2) be the Hermitian unital of nq = q3 + 1 isotropic 1-spaces ⟨ui⟩ (h(ui, ui) = 0,
ui ̸= 0). Since the Witt index of h is 1, h(ui, uj ) ̸= 0 for all i ̸= j. Let χ : F× q2 → {±1}
be the quadratic character χ(z) = z(q2−1)/2. Because q is odd, h(uj , ui) = h(ui, uj )q has
χ(h(uj , ui)) = χ(h(ui, uj ))q = χ(h(ui, uj )), so for a fixed choice of representatives u1, . . . , unq
the zero-diagonal sign matrix Sq ∈ {0, ±1}nq ×nq defined by (Sq)ij = ϵq χ(h(ui, uj )) (i ̸= j, where
ϵq = (−1)(q−1)/2 ∈ {±1}) is symmetric.
By Taylor’s theorem on regular 2-graphs [10] (Theorem 5.1; cf. [3]), Sq satisfies the minimal
quadratic equation S2 q − (q2 − q)Sq = q3Inq with Tr(Sq) = 0. Therefore Sq has exactly two
eigenvalues: λ+ = q2 with multiplicity xq = q2 − q + 1, and −λ− = −q with multiplicity
nq − xq = q3 − q2 + q (indeed xqq2 − (nq − xq)q = 0). Applying the blow-up formula (19) with
n = q3 + 1, x = q2 − q + 1, and λ+ = q2 gives
xq(q2 + 1) − nq = (q2 − q + 1)(q2 + 1) − (q3 + 1) = q(q − 1)(q2 − q + 1) = xq(xq − 1),
whence
ETaylor(q, m) = m q(q − 1)(q2 − q + 1) − 1 2 q(q − 1)(q2 − q + 1) = 2m − 1 2 q(q − 1)(q2 − q + 1),
matching (6) (formalized in Lean Theorem 5).
Proof of Theorem 1.2(b) (PG(3, q) Singer difference-set ETFs). Let q ≥ 2 be any prime power.
By Singer’s theorem [8], the hyperplanes of PG(3, q) form a cyclic difference set D ⊂ Z/nqZ
with parameters
nq = q3 + q2 + q + 1, xq = q2 + q + 1, λq = q + 1,
meaning that every nonzero residue d ∈ (Z/nqZ) \ {0} has exactly λq representations d ≡ a − b
(mod nq) with a, b ∈ D. Let ζ = e2πi/nq and define the rank-xq complex orthogonal projection
Q ∈ Cnq ×nq by Qjℓ := 1 nq ∑ d∈D ζ d(j−ℓ) (the partial Fourier frame projection; cf. [9]). Then
Qjj = xq/nq, while for every j ̸= ℓ, setting r = j − ℓ ̸≡ 0 (mod nq),
⏐⏐⏐ ∑
d∈D
ζ dr
⏐⏐⏐ 2 = ∑
a,b∈D
ζ (a−b)r = xq + λq
nq −1∑
t=1
ζ tr = xq − λq = q2.
Hence every off-diagonal entry of Q has constant modulus |Qjℓ| = q/nq. Define the zero-
diagonal unit-modulus Hermitian matrix Aq := nq q Q − xq q Inq ∈ Cnq ×nq . Its eigenvalues are
λ+ = nq −xq q = q2 (multiplicity xq) and −λ− = − xq q (multiplicity nq − xq = q3). Applying (19)
with xq(q2 + 1) − nq = q4 + q2 and xq(xq − 1) = q4 + 2q3 + 2q2 + q gives
ESinger(q, m) = m(q4 + q2) − q4 + 2q3 + 2q2 + q 2 = (2m − 1)q4 − 2q3 + (2m − 2)q2 − q 2 ,
matching (7). At m = 2, 2
(
ESinger(q, 2) − ETaylor(q, 2)
)
= 4q3 − 4q2 + 2q > 0 for all q ≥ 1
(Lean Theorem 6). Moreover, inverting k = 2q3 ± q2 + q + 1 (with + for Singer and − for
Taylor) yields the Puiseux expansion q = (k/2)1/3 ∓ 1 6 − 5 36 (k/2)−1/3 + O(k−2/3), which upon
substitution into (6)–(7) gives
E(k) = 3 27/3 k4/3 − k + 11 12 · 22/3 k2/3 − c 27 · 21/3 k1/3 + O(1),
with c = 26 for Singer and c = 28 for Taylor, confirming that Singer improves on Taylor at
order O(k1/3).
9

--- PAGE ---

Table 2: Certified exact finite witnesses from our three infinite blow-up families (Theorem 1.2
and Theorem 1.3(b)).
Family Field Parameters N k Exact Excess E E/k4/3 Audit
Taylor 2-graph (m = 1) R q = 3 (n = 28, x = 7) 28 21 +21 0.3625 Exact Z
Taylor 2-graph (m = 2) R q = 3 (n = 28, x = 7) 56 49 +63 0.3514 Exact Z
Taylor 2-graph (m = 1) R q = 5 (n = 126, x = 21) 126 105 +210 0.4239 Exact Z
Taylor 2-graph (m = 2) R q = 5 (n = 126, x = 21) 252 231 +630 0.4445 Exact Z
Singer PG(3, q) (m = 2) C q = 2 (n = 15, x = 7) 30 23 +19 0.2905 Exact Z/15Z
Singer PG(3, q) (m = 2) C q = 3 (n = 40, x = 13) 80 67 +102 0.3748 Exact Z/40Z
Singer PG(3, q) (m = 2) C q = 5 (n = 156, x = 31) 312 281 +835 0.4537 Exact Z/156Z
Hadamard (H graph 4 )⊗2 ⊗ J4 R t = 2, m = 4 64 54 +51 0.2499 Exact Z
Proof of Theorem 1.2(c) (Unique optimality of m = 2, Join-Padding, and full limit). For both
families, k = mq3 + O(q2) and E(q, m) = 2m−1 2 q4 + O(q3), so E(q, m)/k4/3 → f (m) := 2m−1 2m4/3 .
Cubing f (m) ≤ 3 27/3 is equivalent to 16(2m − 1)3 ≤ 27m4, which holds globally via the exact
sum-of-squares factorization (Lean Theorem 7)
27m4 − 16(2m − 1)3 = (m − 2)2(27m2 − 20m + 4) = (m − 2)2( (27m − 10)2 + 8 ) 27 ≥ 0,
with equality if and only if m = 2.
Next, let (G0, ω0) be any F-weighted graph on N0 vertices, k0 ≥ 1, r ≥ 0, and let P0 be
an optimal rank-k0 projection for L(G0, ω0). Form the join G = G0 ∨ Kr on N0 + r vertices,
keeping ω0 inside G0 and assigning +1 to all new edges. In block form on V (G0) ⊔ V (Kr),
L(G, ω) =
(L(G0, ω0) + rIN0 −JN0×r
−Jr×N0 L(Kr) + N0Ir
)
.
Evaluating the Ky Fan variational bound (8) at the block-diagonal rank-(k0 + r) projection
P = P0 ⊕ Ir, the off-diagonal blocks do not contribute to TrR(P L(G, ω)), which yields
Sk0+r(L(G, ω)) ≥ TrR(P L(G, ω)) = Sk0 (L(G0, ω0)) + rk0 + r(r − 1) + rN0.
Since e(G) = e(G0) + rN0 +
(r
2
)
and
(k0+r+1
2
)
=
(k0+1
2
)
+ rk0 +
(r+1
2
)
, subtracting e(G) +
(k0+r+1
2
)
cancels both rN0 and rk0 exactly (Lean Theorem 8):
EF(k0 + r) ≥ Sk0+r(L(G, ω)) − e(G) −
(k0 + r + 1
2
)
≥ E(G0, ω0; k0) − r.
Finally, let η ∈ (0, 1 2 ) be arbitrary. By the Prime Number Theorem, for all suﬀiciently large k
there exists an odd prime q satisfying (1 − η)
( k
2
)1/3 ≤ q ≤ ( k 2 )1/3 − 1. Then kq := 2(q3 + 1) −
(q2 − q + 1) ≤ k and r := k − kq ≤ (1 − (1 − η)3 + o(1))k. Applying Join-Padding to the real
signed Taylor 2-blow-up (K± 2(q3+1), kq) gives
ER(k)
k4/3 ≥ ETaylor(q, 2) − r k4/3 ≥ 3 27/3 (1 − η)4 − o(1).
Sending k → ∞ and then η ↓ 0 yields lim inf k→∞ ER(k)/k4/3 ≥ 3 27/3 . Combined with ER(k) ≤
EC(k) ≤ EH(k) and Theorem 1.1(c), this proves (5).
10

--- PAGE ---

Figure 2: (a) Exact convergence of normalized Brouwer excess E(G, ω; k)/k4/3 to the univer-
sal limit 3/27/3 ≈ 0.5953 for complex Singer PG(3, q) and real Taylor two-graph 2-blow-ups,
contrasted with the elementary graphical Hadamard limit 3/8. (b) Global optimality curve
f (m) = (2m − 1)/(2m4/3) showing the unique integer maximum at m = 2.
5 Proof of Theorem 1.3: Immediate Breakdown, Hadamard
Family, and Finite-k Quantum Separation
Proof of Theorem 1.3. Part (a) (K(1−) k+2 for all k ≥ 2). Let n = k + 2 ≥ 4 and let K(1−) n have a
single negative edge {1, 2} and all other edges positive, so L = L(K(1−) n ) = nIn − Jn + 2(e1eT 2 +
e2eT 1 ). On the (n − 3)-dimensional subspace {v ∈ Rn : v1 = v2 = 0, ∑n j=3 vj = 0}, Lv = nv; on
e1 − e2, L(e1 − e2) = (n − 2)(e1 − e2). On the complementary 2-dimensional subspace spanned
by the orthogonal basis u1 = 1√ 2 (e1 + e2) and u2 = 1√ k ∑n j=3 ej , L acts as the symmetric 2 × 2 matrix ( n − √ 2k
−
√
2k 2
)
=
( k + 2 − √ 2k
−
√
2k 2
)
,
whose eigenvalues are λ± = k+4±
√
k2+8k
2 . For every k ≥ 2, λ+ > k + 2 > k > λ−, so the top k
eigenvalues of L consist of λ+ together with k − 1 copies of k + 2. Summing and subtracting
e(Kk+2) +
(k+1
2
)
= (k+2)(k+1) 2 + k(k+1) 2 = (k + 1)2 yields
Sk(L) − e(Kk+2) −
(k + 1
2
)
= (k − 1)(k + 2) + k + 4 +
√
k2 + 8k
2 − (k + 1)2
=
√
k2 + 8k − (k + 2)
2 .
Because (k2 + 8k) − (k + 2)2 = 4(k − 1) > 0 for all k ≥ 2 (Lean Theorem 8), the excess is strictly
positive for every k ≥ 2.
Part (b) (Graphical Hadamard family). Let H graph 4 = J4 − 2Pantidiag, which is sym-
metric, has all diagonal entries +1, and satisfies (H graph 4 )2 = 4I4 with Tr(H graph 4 ) = 4. For
every t ≥ 1, the t-fold Kronecker power H4t := (H graph 4 )⊗t is symmetric with all-+1 diagonal,
(H4t )2 = 4tI4t , and Tr(H4t ) = 4t. Hence its eigenvalues are +2t with multiplicity xt = 4t+2t 2
and −2t with multiplicity 4t−2t 2 . Setting A = H4t − I4t (zero diagonal, eigenvalues λ+ = 2t − 1
of multiplicity xt and −λ− = −(2t + 1) of multiplicity 4t − xt) in (19) gives, at N = 4tm and
k = 4tm − xt,
EHad(t, m) = mxt2t − 4tm − xt(xt − 1) 2 = 4tm(2t − 1) 2 − (4t + 2t)(4t + 2t − 2) 8 .
11

--- PAGE ---

Setting m = 2t yields k = 8t − O(4t) and EHad(t, 2t) = 3 8 16t − O(8t) = ( 3 8 − o(1))k4/3.
Part (c) (Minimal violations and fixed-order (n = 4, k = 2) quantum separation).
For n = 4, k = 2, Suite 1 of verify_magnetic_brouwer.py computes the exact characteristic
polynomial via Faddeev–LeVerrier and isolates all real roots via rational Sturm chains over
all 36 = 729 signed graphs on 4 vertices. Every graph with characteristic polynomial distinct
from (t − 4)(t − 2)(t2 − 6t + 4) has certified excess strictly below 236/1000 < √ 5 − 2, while
the 48 labeled signed K4’s with 2 odd triangles (all cospectral with K(1−) 4 ) attain exact excess√
5 − 2 ≈ 0.236068.
By contrast, consider the complex magnetic KC 4 arising from the d = 2 symmetric informa-
tionally complete POVM (SIC-POVM [7]) with Gaussian integer signature matrix
A(KC 4 ) =


0 1 1 1
1 0 i −i
1 −i 0 i
1 i −i 0

 , L(KC 4 ) = 3I4 − A(KC 4 ).
Direct multiplication verifies A(KC 4 )2 = 3I4 and Tr(A(KC 4 )) = 0, so L(KC 4 ) has spectrum
{(3 +
√
3)(2), (3 − √ 3)(2)}, giving S2(L(KC 4 )) = 6 + 2 √ 3 and excess 2 √ 3 − 3 ≈ 0.464102. Strictly,
2
√
3 − 3 >
√
5 − 2 ⇐⇒ 2
√
3 − 1 >
√
5 ⇐⇒ 8 > 4
√
3 ⇐⇒ 64 > 48 (Lean Theorem 9).
At k = 4, n = 6, the all-negative triangle K(−) 3 has A + I3 = 2I3 − J3 with eigenvalues
2(2), (−1)(1). Its 2-blow-up K± 6 has L = 6I6 − (2I3 − J3) ⊗ J2 with exact integer spectrum
{8(1), 6(3), 2(2)}, so S4(L) = 26, e(K6) = 15, (5 2 ) = 10, and excess 26 − 15 − 10 = +1. Suite 1
exhaustively certifies that no switching configuration among all 210 = 1024 signed K± 6 exceeds
+1 at k = 4, and identifies 15 exact +1 switching configurations (along with 12 icosahedral K± 6
configurations attaining S3 = 15 + 3
√
5, excess 3
√
5 − 6 ≈ 0.7082, at k = 3).
Finally, at k = 6, n = 9, let ω = e2πi/3 and let v1, . . . , v9 ∈ Z[ω]3 be the nine Hesse SIC-
POVM fiducial vectors (0, 1, −ωb), (−ωb, 0, 1), (1, −ωb, 0) (b ∈ {0, 1, 2}) [7]. Their Gram matrix
Gij = ⟨vi, vj ⟩ has diagonal 2, unit-modulus off-diagonal entries AHesse,ij ∈ {−1, −ω, −ω2} ⊂
S(C), and rank 3 with G2 = 6G, so AHesse = G − 2I9 satisfies A2 Hesse − 2AHesse = 8I9 with
eigenvalues +4(3) and −2(6). Thus L(KC 9 , Hesse) = 8I9 − AHesse has exact integer spectrum
{10(6), 4(3)}, yielding S6 = 60 and exact excess 60 − 36 − 21 = +3.
6 Formalization in Lean 4.36.0 and Zero-Float Verification
To eliminate algebraic slips and floating-point rounding artifacts, every core algebraic mecha-
nism and finite witness is verified by two independent machine-checkable artifacts included in
the deposit:
1. Constructive Lean 4.36.0 core (src/lean/MagneticBrouwerK43Core.lean, 450 lines).
Compiled with lean -DwarningAsError=true without Mathlib or external packages,
all 9 public theorems (thm1_edgewise_cross_identities through thm9_finite_k_
quantum_separation) pass with an exhaustive #print axioms audit showing only
[propext, Quot.sound] (and zero axioms for thm9), with zero Classical.choice, zero
sorryAx, and zero Lean.ofReduceBool. Specifically, thm1–thm4 mechanize the bilinear
cross-edge margin, the quartic Young sum-of-squares, the middle/tail constants 216 and
8, the 27 512 absorption quartic, the cubic perturbation (1 − δ)−1/3 ≤ 1 + 2 3 δ, and the
S+ linear identity; thm5–thm8 mechanize the exact Taylor and Singer integer excess
polynomials, strict Singer secondary dominance, global m = 2 optimality, universal
k ≥ 2 breakdown, and Join-Padding cancellation; and thm9 certifies all finite numerical
witnesses and 3 8 < 3 27/3 via decide.
12

--- PAGE ---

Figure 3: (a) Immediate universal breakdown for k ≥ 2 via K(1−) k+2 alongside minimal real
and complex counterexamples and the fixed-order (n = 4, k = 2) quantum separation. (b)
Exhaustive zero-float Sturm distribution over all 729 signed graphs on n = 4 at k = 2, showing
the 48 real extremals at
√
5 − 2 and the 1.97× complex Z[i] SIC-POVM jump to 2
√
3 − 3.
2. AST-audited zero-float Z/Q Python suite (src/python/verify_magnetic_
brouwer.py). A self-auditing AST check enforces AST_FLOATS=0 and AST_DIVS=0
(no floating-point literals, calls, or true-division / operators anywhere in the script; all
rational arithmetic uses fractions.Fraction and integer arithmetic). Suite 1 executes
exact Faddeev–LeVerrier characteristic polynomials and rational Sturm-sequence root
isolation across all 729 signed graphs on n = 4 (confirming universal k = 1 validity
and isolating all 48 extremals at k = 2), all 64 switching classes of K± 5 , all 1024
switching classes of K± 6 (isolating all 12 icosahedral extremals at k = 3 and all 15
exact +1 extremals at k = 4), and the 8 × 8 real symplectic embedding of L(KC 4 )
satisfying (L8 − 3I8)2 = 3I8. Suite 2 verifies K(1−) k+2 for k = 2, . . . , 20, constructs and
checks entry-by-entry the Taylor two-graphs S3 (28 × 28) and S5 (126 × 126), con-
structs and verifies the cyclic PG(3, q) Singer difference sets for q = 2, 3, 5 (D2 =
{0, 1, 2, 4, 5, 8, 10}, D3 = {0, 1, 2, 8, 16, 18, 23, 25, 28, 29, 34, 37, 38}, and D5 ⊂ Z/156Z),
checks (H graph 16 ⊗ J4)3 = 256(H graph 16 ⊗ J4) giving E = +51 at N = 64, k = 54, and verifies
the exact Eisenstein matrix identity A2 Hesse − 2AHesse = 8I9 over Z[ω] giving E = +3 at
N = 9, k = 6. Results are saved in data/magnetic_brouwer_verification.json (with
--no-write supported for read-only audits).
7 Discussion, Scope Boundaries, and Open Problems
Our results reveal a striking spectral phenomenon: whereas Brouwer’s conjecture holds for all
k ≥ 1 at the two unfrustrated endpoints L(G) and Q(G) [6, 13], introducing even a single
frustrated edge destroys the bound at every k ≥ 2, and full frustration drives an unbounded
3
27/3 k4/3 excess whose leading constant is completely insensitive to the choice of division algebra
F ∈ {R, C, H}. In particular, the exact asymptotic limit 3 27/3 is controlled entirely by the
diagonal-off-diagonal projection trade-off W+
√x− 1 2 x2 on the core set S+, and equiangular tight
frames of aspect ratio n ∼ x3/2—far below the real Gerzon ceiling x(x+1) 2 —already saturate this
trade-off over R via 2-blow-ups of Taylor regular 2-graphs.
13

--- PAGE ---

Scope boundaries. All bounds assume simple loopless graphs with unit-modulus connec-
tions |ω(u, v)| = 1 on E(G). If arbitrary non-unit edge weights |ω(u, v)| ≤ 1 are permit-
ted, the same proof of Theorem 1.1 extends directly when e(G) is replaced by ∑ e |ω(e)|,
D = diag(∑ v∼u |ω(u, v)|), and in Step 3 the unweighted cross-degree d0(u) is replaced by
the weighted cross-degree ∑ v∈N (u)∩T0 |ω(u, v)| (using |ω(u, v)|2 ≤ |ω(u, v)| in Cauchy–Schwarz).
By contrast, simplicity of G is genuinely required against the unscaled baseline e(G) +
(k+1
2
)
:
placing M ≥ 2 parallel positive edges on every pair of Kk+1 gives Sk(L) = M k(k + 1) and
e(G) = M
(k+1
2
)
, producing excess (M − 1)
(k+1
2
)
= Θ(k2) unless the quadratic baseline is also
scaled by M .
Open problems. Three natural questions remain open:
1. Exact secondary O(k) coeﬀicient. Theorem 1.1(c) establishes EF(k) − 3 27/3 k4/3 ≤ 9 4 k + 224,
while both the Taylor and Singer 2-blow-up families achieve −k + 11 12·22/3 k2/3 + O(k1/3).
Does limk→∞(EF(k) − 3 27/3 k4/3)/k exist, and does it equal −1 (or lie strictly between −1
and 9 4 )?
2. Exact finite-k extrema. For k = 2, our exhaustive 729-graph audit at n = 4 points to
ER(2) =
√
5 − 2 and EC(2) = 2
√
3 − 3. Can these exact k = 2 ceilings be proved for
arbitrary graph order n?
3. Finite-k quaternionic separation C < H. Does there exist a finite k ≥ 3 for which
EH(k) > EC(k) strictly (for instance via 6-line quaternionic equiangular tight frames in
H2)?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for symbolic
algebra exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python
verification. All theorem statements, proofs, Lean proof kernels, and exact verification scripts
were independently audited and checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/
lean/MagneticBrouwerK43Core.lean), zero-float verification script (src/python/verify_
magnetic_brouwer.py), figure generator (src/python/generate_figures.py), and verifi-
cation output (data/magnetic_brouwer_verification.json) are archived in the AIRR
repository under CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code).
References
[1] F. Ashraf, G. R. Omidi, and B. Tayfeh-Rezaie. On the sum of signless Laplacian eigenvalues
of a graph. Linear Algebra and its Applications, 438(11):4539–4546, 2013. doi: 10.1016/j.
laa.2013.01.031.
[2] Asghar Bahmani. A counterexample to a conjecture of Wang and Hou on signed graphs.
Linear Algebra and its Applications, 577:240–243, 2019.
[3] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
doi: 10.1007/978-1-4614-1939-6.
[4] Joshua N. Cooper. Constraints on Brouwer’s Laplacian spectrum conjecture. Linear Algebra
and its Applications, 615:11–27, 2021.
14

--- PAGE ---

[5] Willem H. Haemers, Ali Mohammadian, and Behrooz Tayfeh-Rezaie. On the sum of Lapla-
cian eigenvalues of graphs. Linear Algebra and its Applications, 432(9):2214–2221, 2010.
doi: 10.1016/j.laa.2009.03.038.
[6] Pravesh K. Kothari and Stefan Tudose. On Brouwer’s Laplacian conjecture. arXiv preprint
arXiv:2606.12197, 2026.
[7] Joseph M. Renes, Robin Blume-Kohout, Andrew J. Scott, and Carlton M. Caves. Symmet-
ric informationally complete quantum measurements. Journal of Mathematical Physics, 45
(6):2171–2180, 2004. doi: 10.1063/1.1737053.
[8] James Singer. A theorem in finite projective geometry and some applications to number
theory. Transactions of the American Mathematical Society, 43(3):377–385, 1938. doi:
10.1090/S0002-9947-1938-1501951-4.
[9] Thomas Strohmer and Robert W. Heath. Grassmannian frames with applications to coding
and communication. Applied and Computational Harmonic Analysis, 14(3):257–275, 2003.
doi: 10.1016/S1063-5203(03)00023-X.
[10] Donald E. Taylor. Regular 2-graphs. Proceedings of the London Mathematical Society, 35
(2):257–274, 1977. doi: 10.1112/plms/s3-35.2.257.
[11] Di-Jian Wang and Yao-Ping Hou. On the sum of Laplacian eigenvalues of a signed graph.
Linear Algebra and its Applications, 555:39–52, 2018.
[12] Linfeng Xie and Xiaogang Liu. Bounds for the largest eigenvalue and sum of Laplacian
eigenvalues of signed graphs. arXiv preprint arXiv:2512.01736, 2025.
[13] Ruisong Yuan and Xiao-Dong Zhang. On the Brouwer-type conjecture for signless Lapla-
cian eigenvalues of graphs. arXiv preprint arXiv:2609.31355, 2026.
[14] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982. doi:
10.1016/0166-218X(82)90033-6.
[15] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applica-
tions, 251:21–57, 1997. doi: 10.1016/0024-3795(95)00543-9.
15
