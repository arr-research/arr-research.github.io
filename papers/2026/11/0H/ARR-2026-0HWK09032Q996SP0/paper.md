# Symmetric Renyi Entropic Uncertainty for Complex Hadamard Matrices: Hermite-l1 Concentration Envelopes, Mobius Symmetrization, and the Anomalous First-Order Phase Transition at alpha_c(N)

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-0HWK09032Q996SP0 v1 [Mathematics] 28 Nov 2026
Symmetric Rényi Entropic Uncertainty for Complex
Hadamard Matrices:
Hermite–ℓ1 Concentration Envelopes, Möbius
Symmetrization,
and the Anomalous First-Order Phase Transition at
αc(N )
Lluis Eriksson∗
28 November 2026
Abstract
We establish a quantitative theory for the equal-index (symmetric) Rényi entropic un-
certainty
Uα(U ) := inf ‖v‖2 =1
(
Hα(|v|2) + Hα(|Uv|2) )
across every N × N complex Hadamard matrix U ∈ HN (equivalently, every pair of mu-
tually unbiased orthonormal bases in CN , including the discrete Fourier transform on any
ﬁnite abelian group of order N , Walsh–Hadamard transforms H ⊗k 2 , and non-group com-
plex Hadamard families). Unlike the Maassen–Uﬃnk regime of Hölder-conjugate indices
α−1 +β−1 = 2 where uncertainty grows as log N , the symmetric functional Hα +Hα collapses
to a dimension-independent ceiling for every α > 1, driven by the universal spike-plus-ﬂat
bisector states vj,k ∝ ej + ei arg(Ukj )U ∗ek. Four main theorems govern this phenomenon:
1. Exact Universal Hermite–ℓ1 Concentration Envelope (Theorem 2.2): For every
α> 1, a Rolle-certiﬁed Hermite quadratic majorant u2α ≤ Qα,M,b(u) on [0,M ] (factor-
ing explicitly as (u − b)2(M − u)(M + u + 2b) ≥ 0 at α = 2) coupled with ‖Uv‖∞ ≤
‖v‖1/
√
N yields the closed-form two-point rational envelope ‖v‖2α 2α ≤ Ψα(N,x,y) with
universal tail ceiling b1 ≤ y/
√
N and exact Cauchy–Schwarz ellipse boundary 2(
√
Nx −
y)2/(N − 2) + y2 ≤ 1.
2. Möbius Symmetrization and Factor-of-Two Barrier Breaking (Theorem 3.3):
Holding u = xy ﬁxed and setting w = x2 + y2 turns the leading product into a Möbius
function of w with exact negative determinant −(
√
Nu − 1)2(N − 2 √ Nu + 1) < 0,
forcing maximization on the diagonal x = y = √u. Together with the exact endpoint
factorization 4
√
N Q(umax) = (
√
N − 1)2[(α − 2) √ N − 2], this yields an explicit ﬁnite-N
lower bound for all α> 1, proves the exact asymptotic limit
lim
N →∞
inf
U ∈HN
Uα(U ) = 2α α − 1 log 2 (∀ α ≥ 2),
strictly doubling both Deutsch’s min-entropy barrier (2 log 2) and the Larsen–Ballester–
Wehner traceless-Pythagoras barrier (2 log 2) at collision entropy α = 2 (4 log 2 vs.
2 log 2), and gives the dimension-independent lower bound 2 log(αα/(α−1)/(α − 1)) for
α ∈ (1, 2).
∗Independent researcher, AIRR.SCIENCE. Correspondence: editor@airr.science. Authored with AI as-
sistance (Google Antigravity) for proof exploration, Lean 4.36.0 formalization, computational veriﬁcation, and
manuscript drafting; evaluated by two distinct isolated frontier models under AIRR-FOUNDER-1.0.
1
```

---

## Page 2

```text
3. Exact Finite-N Sharpness and Rank-1 Necessity (Theorem 4.1): We prove
exact sharpness for N = 2 (‖v‖4 4‖Uv‖4 4 ≤ (9 − cos2 4θ)/16 ≤ 9/16), for min-entropy
α = ∞ across arbitrary unitary overlap c = maxj,k |Ujk|, and for collision entropy
α = 2 on the entire two-dimensional Landau–Pollak subspace family span{ej ,U ∗ek} for
every N ≥ 2 via a four-term strictly positive Bernstein polynomial identity. In sharp
contrast, additive purity obeys ‖v‖4 4 + ‖Uv‖4 4 ≤ 1 + 1/N via traceless Hilbert–Schmidt
orthogonality, which is attained even by non-positive trace-one Hermitian operators,
proving that no rank-free 2-design argument can surpass 2 log 2.
4. Exact First-Order Phase Transition and Anomalous 1/(log N )2 Scaling (The-
orem 5.1): The critical threshold αc(N ) > 1 deﬁned by 2Hαc (N )(v+(N )) = log N
decreases strictly from the qubit point αc(2) = 1.4313558812 ... to 1+ and obeys the
even-power hyperbolic expansion
αc(N ) = 1 + 8 log 2 (log N )2 + 64(log 2)3 3(log N )4 + O ( 1 (log N )6 ) (N → ∞),
driven by exact double-root cancellation cosh( 1 2 ε log N ) = 2ε(1 + O(N −1/2)) at α → 1+.
Finally, we formulate Conjecture 6.1 on exact ﬁnite-N ﬁrst-order sharpness across all α> 1,
supported by global optimization across DFTN , Walsh–Hadamard, and non-group F4(θ)
matrices (discrepancy ≤ 1.73 × 10−13) and an explicit degree-2 rational single-vector de-
coupling weight WN (p). The exact algebraic core (25 declarations: 15 public theorems, 5
public deﬁnitions, 5 private helpers) is machine-checked in standalone Lean 4.36.0 (0 sorry,
0 grind, 0 custom axioms).
1 Introduction
Let N ≥ 2 be an integer, and let U ∈ U (N ) be an N ×N unitary matrix relating two orthonormal
bases {ej }N j=1 and {uk = U ∗ek}N k=1 of CN . A unit vector v ∈ CN (‖v‖2 = 1) induces two
probability distributions p = (|v1|2,..., |vN |2) and q = (|(Uv)1|2,..., |(Uv)N |2) on {1,...,N }.
For any Rényi order α ∈ [0, ∞], the Rényi entropy (in nats) is
Hα(p) := 1 1 − α log


N∑
j=1
pα j

 (α /∈ {0, 1, ∞}),
extended by continuity to H1(p) = − ∑ j pj log pj (Shannon entropy), H2(p) = − log ‖v‖4 4 (col-
lision entropy), H∞(p) = − log maxj pj (min-entropy), and H0(p) = log | supp(p)|. We call
U ∈ U (N ) a complex Hadamard matrix (written U ∈ HN ) if |Ujk| = N −1/2 for all 1 ≤ j,k ≤ N ;
equivalently, {ej } and {U ∗ek} form a pair of mutually unbiased bases (MUBs) in CN [10, 11].
Canonical examples include the discrete Fourier transform FG on any ﬁnite abelian group G
of order N , Walsh–Hadamard matrices H ⊗k 2 (N = 2k), and continuous non-group complex
Hadamard families such as F4(θ) [10].
1.1 The conjugate-index regime versus the symmetric regime
The Maassen–Uﬃnk theorem [7] (extended to Rényi indices by Bialynicki-Birula [2] via Riesz–
Thorin interpolation) establishes
Hα(|v|2) + Hβ (|Uv|2) ≥ log N whenever U ∈ HN , 1 α + 1 β = 2. (1)
At the Shannon point α = β = 1, (1) gives H1(|v|2) + H1(|Uv|2) ≥ log N , attained by every
basis vector ej , every dual basis vector U ∗ek, and (for U = FG) every normalized subgroup or
coset indicator |H|−1/21g+H . By monotonicity of α ↦→ Hα, the exact same lower bound log N
holds for all symmetric indices α ∈ [0, 1].
2
```

---

## Page 3

```text
For α> 1, however, the Hölder conjugacy condition α−1 + β−1 = 2 forces β = α 2α−1 < 1, so
(1) never bounds the equal-index (symmetric) uncertainty
Uα(U ) := inf ‖v‖2=1
(
Hα(|v|2) + Hα(|Uv|2) ) . (2)
In fact, Uα(U ) behaves completely diﬀerently from log N for every α> 1. Consider any of the
N 2 bisector states
vj,k := ej + ei arg(Ukj )U ∗ek√
2(1 + N −1/2) (1 ≤ j,k ≤ N ), (3)
which bisect the angle θ0 = arccos(N −1/2) between ej and U ∗ek. Both |vj,k|2 and |Uvj,k|2 have
the exact same two-level spike-plus-ﬂat distribution
p0(N ) =
√
N + 1
2
√
N
, p1(N ) = 1 2 √ N ( √ N + 1) (multiplicity N − 1), (4)
with ℓ2α-moment Sα(v+(N )) := p0(N )α + (N − 1)p1(N )α. At collision entropy α = 2, an exact
factorization (veriﬁed in Lean 4.36.0 as vplus_collision_identity) yields
S2(v+(N )) = N + 3
√
N + 4
4
√
N (
√
N + 1)
, 2H2(v+(N )) = 2 log
(
4
√
N (
√
N + 1)
N + 3
√
N + 4
)
. (5)
As N → ∞, p0(N ) → 1/2 while (N − 1)p1(N )α = O(N 1−α) → 0 for every α> 1, so
Uα(U ) ≤ 2Hα(v+(N )) −→ 2α α − 1 log 2 < ∞ (N → ∞). (6)
Thus, in stark contrast to the logarithmic divergence log N → ∞ at α ≤ 1, symmetric Rényi
uncertainty is universally bounded by a ﬁnite dimension-independent ceiling for every α> 1.
1.2 Why existing bounds stall at 2 log 2 and what this paper proves
For the qubit (N = 2), Zozor, Bosyk, and Portesi [12] characterized Uα(H2) across all (α,β)
and identiﬁed a critical transition at αc(2) ≈ 1.4314. In general dimension N ≥ 3, however,
existing general-purpose uncertainty relations stall far short of the ceiling (6):
• Deutsch’s min-entropy bound [3]: Since Hα ≥ H∞, Deutsch’s bound gives Uα(U ) ≥
2 log
( 2 √ N√
N +1
)
→ 2 log 2 ≈ 1.3863 for every α > 1—missing the true collision-entropy ceiling
4 log 2 ≈ 2.7726 by a factor of 2 (a factor of 4 in collision probability).
• Traceless-Pythagoras / 2-design bounds [6, 5, 1]: For any U ∈ HN , Hilbert–Schmidt
orthogonality of traceless measurement projections gives ‖v‖4 4 + ‖Uv‖4 4 ≤ 1 + 1/N . Applying
AM–GM yields ‖v‖4 4‖Uv‖4 4 ≤ 1 4 (1 + 1/N )2, hence H2 + H2 ≥ 2 log ( 2N N +1 ) → 2 log 2—stalling
at the exact same 2 log 2 wall.
• Direct-sum majorization [4, 8, 9]: Bounding only the top coordinate p0 +q0 ≤ 1+N −1/2
allows a 2-point distribution (p0, 1 − p0, 0,..., 0) whose collision sum is p2 0 + (1 − p0)2 → 1/2,
again stalling at 2 log 2 as N → ∞.
The reason all three methods stall at 2 log 2 is geometric: a 2-sparse vector (2−1/2, 2−1/2, 0,..., 0)
achieves large ‖v‖4 4 = 1/2, yet its ℓ1 norm is only √ 2. This forces ‖Uv‖∞ ≤ ‖v‖1/ √ N = √ 2/N
and crushes ‖Uv‖4 4 ≤ 2/N . To achieve O(1) mass in both bases simultaneously, the tail mass
1 − ‖v‖2 ∞ must spread across Θ(N ) coordinates to sustain ‖v‖1 = Θ( √ N ), which drives the
tail’s ℓ2α contribution to O(N 1−α).
In this paper we turn that ℓ1–ℓ∞ coupling into an exact analytical machine:
3
```

---

## Page 4

```text
1. Section 2 derives the exact Hermite quadratic certiﬁcate (Lemma 2.1) and the closed-form
two-point rational envelope Ψα(N,x,y) plus Cauchy–Schwarz ellipse envelope Φα(N,x,y)
(Theorem 2.2).
2. Section 3 proves the exact Möbius-in-w symmetrization identity (Lemma 3.1), the diagonal
endpoint threshold α ≥ 2 + 2/
√
N (Lemma 3.2), and our main universal ﬁnite-N and ex-
act asymptotic uncertainty theorem (Theorem 3.3), establishing limN →∞ inf U ∈HN Uα(U ) = 2α
α−1 log 2 for every α ≥ 2 and breaking the 2 log 2 wall by an exact factor of 2 at α = 2.
3. Section 4 proves exact ﬁnite-N sharpness at N = 2, at α = ∞ for arbitrary overlap c,
and on the entire two-dimensional Landau–Pollak subspace family span{ej ,U ∗ek} for every
N ≥ 2 via a four-term strictly positive Bernstein polynomial identity, and proves why rank-1
positivity is strictly necessary to beat 2 log 2 (Theorem 4.1).
4. Section 5 analyzes the ﬁrst-order phase transition curve αc(N ), proving strict monotonicity
and the anomalous even-power scaling αc(N ) = 1+8(log 2)/(log N )2+64(log 2)3/(3(log N )4)+
O((log N )−6) (Theorem 5.1).
5. Section 6 formulates Conjecture 6.1, documents the single-vector rational decoupling weight
WN (p), summarizes numerical veriﬁcation across 44 global optimization runs, and records
the machine-checked Lean 4.36.0 artifact manifest.
2 Exact Universal Hermite–ℓ1 Concentration Envelopes
Throughout, we write s :=
√
N ≥
√
2. For any unit vector v ∈ CN and any U ∈ HN , set
w := Uv, x := ‖v‖∞ ∈ [s−1, 1], and y := ‖w‖∞ ∈ [s−1, 1]. Since |Ujk| = s−1 for every j,k, the
triangle inequality gives
‖v‖1 ≥ sy, ‖w‖1 ≥ sx. (7)
Equivalently, setting uj := |vj | ∈ [0,x] (with u1 = x after permuting coordinates), the vector
u = (u1,...,uN ) satisﬁes ∑N j=1 u2 j = 1 and ∑N j=1 uj ≥ sy. By Cauchy–Schwarz on the N − 1
tail entries u2,...,uN ,
sy − x ≤
N∑
j=2
uj ≤
√
(N − 1)(1 − x2) ⇐⇒ y ≤ ymax(x) := x +
√
(N − 1)(1 − x2)√
N
. (8)
We denote by DN := {(x,y) ∈ [s−1, 1]2 : y ≤ ymax(x)} the symmetric Landau–Pollak feasible
domain. Setting x = cos θ, y = cos ψ with θ,ψ ∈ [0,θ0] and θ0 := arccos(s−1) ∈ [π/4,π/2),
(8) is equivalently θ + ψ ≥ θ0, and squaring (sy − x)2 ≤ (N − 1)(1 − x2) gives the symmetric
quadratic form
(x,y) ∈ DN ⇐⇒ x,y ∈ [s−1, 1] and x2 + y2 − 2xy s ≤ 1 − 1 N. (9)
In particular, xy ≤ cos2(θ0/2) = s+1 2s on DN (Deutsch’s bound), and consequently
x2 + y2 ≤ 1 + 2xy − s−1
s ≤ 1 + 1 s ∀ (x,y) ∈ DN . (10)
Lemma 2.1 (Exact Hermite Quadratic Certiﬁcate). Let α > 1, M > 0, and b ∈ [0,M ).
There exists a unique quadratic polynomial Qα,M,b(u) = Au2 + Bu + C satisfying the Hermite
interpolation conditions
Qα,M,b(b) = b2α, Q′ α,M,b(b) = 2αb2α−1, Qα,M,b(M ) = M 2α.
For every u ∈ [0,M ],
u2α ≤ Qα,M,b(u), (11)
4
```

---

## Page 5

```text
with strict inequality for every u ∈ [0,M ] \ {b,M }. At α = 2, Q2,M,b takes the explicit form
Q2,M,b(u) = (M 2 + 2bM + 3b2)u2 − 2b(M + b)2u + b2M (M + 2b), (12)
with exact algebraic deﬁcit factorization
Q2,M,b(u) − u4 = (u − b)2(M − u)(M + u + 2b) ≥ 0 ∀ u ∈ [0,M ]. (13)
Proof. Uniqueness of the Hermite quadratic Qα,M,b is immediate from Taylor’s formula around
b:
Qα,M,b(u) = b2α + 2αb2α−1(u − b) + M 2α − b2α − 2αb2α−1(M − b) (M − b)2 (u − b)2.
When b = 0, Qα,M,0(u) = M 2α−2u2 ≥ u2α directly on [0,M ], with strict inequality on (0,M ).
Assume now b ∈ (0,M ), and let ∆(u) := Qα,M,b(u) − u2α on [0,M ]. Since α> 1, 2α> 2, so ∆
is C2 on [0,M ] and C∞ on (0,M ] with third derivative
∆′′′(u) = −2α(2α − 1)(2α − 2)u2α−3 < 0 ∀ u> 0.
Hence ∆′′ is strictly decreasing on (0,M ]. Because ∆(b) = ∆(M ) = 0, Rolle’s theorem
gives c1 ∈ (b,M ) with ∆′(c1) = 0. Since also ∆′(b) = 0, Rolle’s theorem gives c2 ∈ (b,c1)
with ∆′′(c2) = 0. Strict monotonicity of ∆′′ implies ∆′′ > 0 on (0,c2) and ∆′′ < 0 on
(c2,M ]. Therefore ∆′ is strictly increasing on [0,c2] and strictly decreasing on [c2,M ]. Be-
cause ∆′(b) = 0 = ∆′(c1) with b < c2 < c1, it follows that ∆′ < 0 on (0,b), ∆′ > 0 on (b,c1),
and ∆′ < 0 on (c1,M ]. Consequently ∆ strictly decreases from ∆(0) > 0 to ∆(b) = 0 on
[0,b], strictly increases on [b,c1], and strictly decreases from ∆(c1) > 0 to ∆(M ) = 0 on [c1,M ].
Thus ∆(u) > 0 for all u ∈ [0,M ] \ {b,M }. At α = 2, expanding (13) directly yields (12)
(machine-checked in Lean 4.36.0 as hermite_quartic_identity, hermite_quartic_nonneg,
and hermite_quartic_exact_nodes).
Theorem 2.2 (Universal Two-Point Rational Envelope and Cauchy–Schwarz Ellipse Envelope).
Let N ≥ 2, s =
√
N , α > 1, and let v ∈ CN be any unit vector with x = ‖v‖∞ ∈ [s−1, 1] and
y ∈ [s−1,ymax(x)] satisfying ‖v‖1 ≥ sy.
(a) Two-Point Rational Envelope (Ψα): Whenever sxy > 1, set
b1(x,y) := sxy − 1 s(sx − y) . (14)
Then 0 <b1(x,y) ≤ y s ≤ 1 s ≤ x (with strict inequality b1(x,y) <x whenever sxy > 1, since
Nx2 − 2sxy + 1 = (sx − y)2 + (1 − y2) vanishes only at (x,y) = (s−1, 1), where sxy = 1),
and
‖v‖2α 2α ≤ Ψα(N,x,y) := N (1 − y2) x2α Nx2 − 2sxy + 1/bracehtipupleft /bracehtipdownright/bracehtipdownleft /bracehtipupright
Aα(x,y)
+ N (sx − y)2 b1(x,y)2α
Nx2 − 2sxy + 1/bracehtipupleft /bracehtipdownright/bracehtipdownleft /bracehtipupright
Btailα (x,y)
. (15)
Moreover, the two pieces satisfy the universal elementary bounds
Aα(x,y) ≤ x2(α−1), Btail α (x,y) ≤ y2α N α−1 ≤ N 1−α. (16)
(b) Exact Cauchy–Schwarz Tail Envelope (Φα): For N ≥ 3, let R := 1 − x2 and T :=
max(0,sy − x). Whenever T ≥
√
R, every tail coordinate uj (j ≥ 2) satisﬁes the exact
Cauchy–Schwarz ceiling
uj ≤ MCS(x,y) :=
T +
√
(N − 2)
(
(N − 1)R − T 2)
N − 1 . (17)
5
```

---

## Page 6

```text
For any (x,y) ∈ DN with T ≥ 0, the algebraic inequality x ≤ MCS(x,y) holds if and only
if (x,y) lies in the exact ellipse
2(sx − y)2
N − 2 + y2 ≤ 1, (18)
which automatically implies x ≤ 1/
√
2. Whenever x ≥ MCS(x,y) and T >
√
R (in partic-
ular for all x ≥ 1/
√
2 with T >
√
R), applying Lemma 2.1 on the N − 1 tail entries with
M = MCS and b0 := (T − MCS)/(N − 2) ≥ 0 gives the exact sharp envelope
‖v‖2α 2α ≤ ΦCS α (N,x,y) := x2α + M 2α CS + (N − 2) b2α 0 , (19)
attained with equality by (x,MCS,b0,...,b0). On the Landau–Pollak boundary y = ymax(x)
(where T =
√
(N − 1)R >
√
R), both envelopes coincide identically with Bα(x) := x2α +
(N − 1)1−α(1 − x2)α.
Proof. Part (a). Since sxy > 1 and y ≤ 1, we have sx>y−1 ≥ 1 ≥ y, so sx − y > 0 and b1 > 0.
Cross-multiplying gives:
b1 ≤ y s ⇐⇒ sxy − 1 ≤ sxy − y2 ⇐⇒ y2 ≤ 1,
b1 ≤ 1 s ⇐⇒ sxy − 1 ≤ sx − y ⇐⇒ (1 − y)(sx + 1) ≥ 0,
b1 <x ⇐⇒ sxy − 1 <Nx2 − sxy ⇐⇒ Nx2 − 2sxy + 1 = (sx − y)2 + (1 − y2) > 0,
which holds for every (x,y) ∈ DN with sxy > 1 (machine-checked in tail_height_bounds).
Now apply Lemma 2.1 with M = x and b = b1 ∈ (0,x) to each uj = |vj | ∈ [0,x]. Deﬁne the
unique weights λ ∈ [0, 1] and 1 − λ of the two-point probability measure supported on {b1,x}
having mean y/s and second moment 1/N :
λ := 1 − y2
Nx2 − 2sxy + 1 , 1 − λ = (sx − y)2 Nx2 − 2sxy + 1 . (20)
Direct algebra veriﬁes both moment identities:
λx + (1 − λ)b1 = (1 − y2)x + (sx − y)(sxy − 1)/s Nx2 − 2sxy + 1 = y(Nx2 − 2sxy + 1) s(Nx2 − 2sxy + 1) = y s,
and λx2 + (1 − λ)b2 1 = 1/N . To replace ∑N j=1 uj by its lower bound sy, we verify that the
linear coeﬃcient B = Q′ α,x,b1 (0) of Qα,x,b1 (u) = Au2 + Bu + C is strictly negative. Writing
Qα,x,b1 (u) = b2α 1 + 2αb2α−1 1 (u − b1) + K(u − b1)2 with K = x2α−b2α 1 −2αb2α−1 1 (x−b1) (x−b1)2 > 0, we compute
B = Q′(0) = 2αb2α−1 1 − 2Kb1 = 2b1 (x − b1)2 [ αb2α−2 1 (x − b1)2 − ( x2α − b2α 1 − 2αb2α−1 1 (x − b1) )] .
Simplifying the bracket gives
αb2α−2 1 (x2 − b2 1) − (x2α − b2α 1 ) = b2α 1
[
α(r2 − 1) − (r2α − 1) ] ( r := x b1 > 1 ) .
Let ϕ(t) := tα − 1 − α(t − 1) for t = r2 > 1. Since α> 1, ϕ(1) = 0 and ϕ′(t) = α(tα−1 − 1) > 0
on (1, ∞), so ϕ(r2) > 0, hence B < 0 strictly. Therefore, summing u2α j ≤ Au2 j + Buj + C over
j = 1,...,N and using ∑u2 j = 1, ∑uj ≥ sy, and B < 0 gives
N∑
j=1
u2α j ≤ A + B(sy) + NC = N [ λQα,x,b1 (x) + (1 − λ) Qα,x,b1 (b1) ] = N [ λx2α + (1 − λ)b2α 1 ] ,
6
```

---

## Page 7

```text
which is identically (15).
For (16), the ﬁrst inequality follows directly from the algebraic identity (leading_term_
deficit_sq in Lean)
(Nx2 − 2sxy + 1) − N (1 − y2)x2 = (sxy − 1)2 ≥ 0,
giving N (1 − y2)x2α/(Nx2 − 2sxy + 1) ≤ x2(α−1). The second inequality follows from 1 − λ ≤ 1
and b1 ≤ y/s ≤ 1/s:
Btail α (x,y) = N (1 − λ) b2α 1 ≤ N (y/s)2α = y2α N α−1 ≤ N 1−α.
Part (b). Assume T ≥
√
R and ﬁx any tail index j ≥ 2. Because uj ≤
√
R ≤ T , we
have ∑ m≥2, m⁄=j um ≥ T − uj ≥ 0. Applying Cauchy–Schwarz to these N − 2 remaining tail
coordinates and squaring yields (T − uj )2 ≤ (N − 2)(R − u2 j ), i.e., (N − 1)u2 j − 2Tuj + T 2 −
(N − 2)R ≤ 0, whose larger root is MCS(x,y) in (17). Since T = sy − x and R = 1 − x2,
for any (x,y) ∈ DN with T ≥ 0 we have (N − 1)x ≥ T (because sy ≤ Nx), so the inequality
x ≤ MCS(x,y) is equivalent to (N −1)x2 −2Tx+T 2 −(N −2)R ≤ 0. Expanding and completing
the square (Lean: xcap_ellipse_identity):
2Nx2 + Ny2 − 4sxy = 2(sx − y)2 + (N − 2)y2 ≤ N − 2,
which is (18). By Cauchy–Schwarz on sx = (sx − y) + y,
Nx2 ≤
(N − 2
2 + 1
)( 2(sx − y)2
N − 2 + y2
)
≤ N 2 ,
so x ≤ 1/
√
2 throughout the ellipse (18). Conversely, when x ≥ MCS and T >
√
R, we have
b0 = (T − MCS)/(N − 2) ∈ (0,MCS) satisfying MCS + (N − 2)b0 = T and M 2 CS + (N − 2)b2 0 = R.
Applying Lemma 2.1 with (M,b) = (MCS,b0) to the N − 1 tail entries u2,...,uN ∈ [0,MCS]
(again with linear coeﬃcient B < 0) yields (19). On y = ymax(x), (N − 1)R = T 2, so MCS =
b0 = b1 =
√
R/(N − 1) and both envelopes equal Bα(x).
3 Möbius Symmetrization and Breaking the 2 log 2 Barrier
Applying Theorem 2.2(a) simultaneously to v and w = Uv bounds the product ‖v‖2α 2α‖Uv‖2α 2α
by Ψα(N,x,y)Ψα(N,y,x). Remarkably, the leading product Aα(x,y)Aα(y,x) admits an exact
one-step symmetrization to the diagonal x = y via a Möbius transformation in w = x2 + y2.
Lemma 3.1 (Exact Möbius-in-w Symmetrization). For any N ≥ 2 (s =
√
N ), α > 1, and
(x,y) ∈ DN with u := xy ∈ (s−1, s+1 2s ], set w := x2 + y2 ∈ [2u, 1 − N −1 + 2u/s]. Then
Aα(x,y) Aα(y,x) = s4(1 + u2 − w) C(u) − D(u) wu2α, (21)
where C(u) := s4u2 + 4s2u2 − 4su + 1 and D(u) := s2(2su − 1) > 0. Its Möbius determinant
satisﬁes the exact identity
D(u)(1 + u2) − C(u) = −(su − 1)2( s2 − 2su + 1 ) < 0. (22)
Consequently, for ﬁxed u ∈ (s−1, s+1 2s ], w ↦→ Aα(x,y)Aα(y,x) is strictly decreasing on [2u, 1 −
N −1 + 2u/s], attaining its unique maximum at the diagonal w = 2u (x = y = √u):
Aα(x,y) Aα(y,x) ≤ gα(N,u)2, gα(N,u) := N (1 − u) uα
(N − 2
√
N ) u + 1
. (23)
7
```

---

## Page 8

```text
Proof. Multiplying the numerators of Aα(x,y) and Aα(y,x) gives s4(1 − x2)(1 − y2)(xy)2α =
s4(1 + u2 − w)u2α. Multiplying the denominators gives
(s2x2 − 2su + 1)(s2y2 − 2su + 1) = s4u2 + s2(1 − 2su)(x2 + y2) + (2su − 1)2
= (s4u2 + 4s2u2 − 4su + 1) − s2(2su − 1)w
= C(u) − D(u)w,
establishing (21). Note C(u)−D(u)w> 0 since both factors (s2x2 −2su+1) and (s2y2 −2su+1)
are strictly positive. Diﬀerentiating the Möbius ratio in w gives
∂
∂w
(
1 + u2 − w
C(u) − D(u)w
)
= D(u)(1 + u2) − C(u) (
C(u) − D(u)w
)2 .
Setting t := su − 1 > 0 (so u = (t + 1)/s), we compute
D(u)(1 + u2) − C(u) = (2t + 1) ( s2 + (t + 1)2) − ( s2(t + 1)2 + 4(t + 1)2 − 4(t + 1) + 1 )
= −t2s2 + 2t3 + t2 = −t2(s2 − 1 − 2t) = −(su − 1)2(s2 − 2su + 1).
Because su> 1 and 2su ≤ s + 1, we have s2 − 2su + 1 ≥ s2 − s> 0, proving (22) (veriﬁed in ho-
mogenized form in Lean 4.36.0 as mobius_determinant_identity and mobius_determinant_neg).
Evaluating (21) at w = 2u gives C(u) − 2uD(u) =
(
(s2 − 2s)u + 1 )2 and 1 + u2 − 2u = (1 − u)2,
yielding (23).
Lemma 3.2 (Exact Diagonal Monotonicity Threshold α ≥ 2 + 2/
√
N ). Let N ≥ 2, s =
√
N ,
α> 1, and umax := s+1 2s . On (0,umax],
d
du log gα(N,u) = QN,α(u) u(1 − u) ( (s2 − 2s)u + 1 ), (24)
where the numerator is the quadratic polynomial
QN,α(u) := −α(s2 − 2s)u2 + [ (α − 1)(s2 − 2s) − (α + 1) ] u + α. (25)
It satisﬁes the exact endpoint identities
QN,α(0) = α> 0, QN,α(umax) = (s − 1)2 4s [ (α − 2)s − 2 ] ,
Q′ N,α(umax) = −(s − 1)(α + s − 1) < 0.
(26)
Consequently:
(a) Whenever α ≥ 2 + 2/
√
N , u ↦→ gα(N,u) is strictly increasing on [s−1,umax], so
gmax α (N ) := max u∈[s−1,umax] gα(N,u) = gα(N,umax) =
( √
N + 1
2
√
N
)α
.
(b) For every ﬁxed α ∈ (1, ∞) as N → ∞,
lim
N →∞
gmax α (N ) =



2−α if α ≥ 2,
(α − 1)α−1
αα if 1 <α< 2.
(27)
8
```

---

## Page 9

```text
Proof. Note ﬁrst that (s2 − 2s)u + 1 > 0 on [0,umax]: for s ≥ 2 this is immediate, while for
s ∈ [
√
2, 2) it decreases to (s2 − 2s)umax + 1 = 1 2 s(s − 1) > 0. Diﬀerentiating log gα(N,u) yields
d
du log gα(N,u) = α u − 1 1 − u − s2 − 2s (s2 − 2s)u + 1 ,
whose numerator over u(1 − u)((s2 − 2s)u + 1) simpliﬁes (with the ±(s2 − 2s)u2 terms canceling
identically) to (25). Evaluating QN,α(umax) using (s2 − 2s)umax + 1 = 1 2 s(s − 1) and 1 −
umax = s−1 2s gives the exact factorization in (26) (Lean: endpoint_log_deriv_factorization).
Diﬀerentiating (25) at umax gives
Q′ N,α(umax) = −α(s − 2)(s + 1) + (α − 1)(s2 − 2s) − (α + 1) = −(s − 1)(α + s − 1) < 0.
For part (a), assume α ≥ 2 + 2/s, so QN,α(umax) ≥ 0. If s ≥ 2, then −α(s2 − 2s) ≤ 0, so QN,α
is concave on [0,umax] and nonnegative at both endpoints 0 and umax, hence strictly positive
on (0,umax). If s ∈ [
√
2, 2), then QN,α is convex on [0,umax], so Q′ N,α(u) ≤ Q′ N,α(umax) < 0
on [0,umax]; hence QN,α is strictly decreasing on [0,umax] and therefore strictly positive on
[0,umax). In all cases gα(N, ·) is strictly increasing on [s−1,umax], and gα(N,umax) = uα max since
N (1 − umax) = 1 2 s(s − 1) = (s2 − 2s)umax + 1.
For part (b), as s → ∞ we have gα(N,u) = (1 − u)uα−1(1 + O(s−1)) uniformly on any
compact subinterval of (0, 1), and near u = s−1 we have gα(N,u) ≤ Nuα = O(s2−α) → 0 when
α > 2 (and at u ≤ δ, gα(N,u) ≤ N uα (N −2s)u ≤ 2uα−1 ≤ 2δα−1 for all s ≥ 4 and all α > 1).
Since u ↦→ (1 − u)uα−1 on [0, 1/2] attains its unique maximum at u∗ = min ( 1 2 , α−1 α ) , evaluating
(1 − u∗)uα−1 ∗ yields (27).
Theorem 3.3 (Universal Finite-N Uncertainty Bound and Exact Asymptotic Limit). For every
N ≥ 2, every complex Hadamard matrix U ∈ HN , every α> 1, and every unit vector v ∈ CN ,
‖v‖2α 2α ‖Uv‖2α 2α ≤ max ( N 1−α, gmax α (N )2 + ( 1 + N −(2α−1)/2) N 1−α + N 2−2α ) , (28)
where gmax α (N ) = maxu∈[N −1/2,umax] gα(N,u) is computable in closed form from the quadratic
(25) (and equals
( √ N +1
2
√
N
)α whenever α ≥ 2 + 2/ √ N ). Consequently:
(a) Exact Asymptotic Uncertainty for all α ≥ 2:
lim
N →∞
inf
U ∈HN
Uα(U ) = 2α α − 1 log 2 (∀ α ≥ 2). (29)
In particular, at collision entropy α = 2, limN →∞ inf U ∈HN U2(U ) = 4 log 2, strictly doubling
both Deutsch’s min-entropy barrier (2 log 2) and the traceless-Pythagoras barrier (2 log 2).
(b) Universal Dimension-Independent Lower Bound for α ∈ (1, 2):
lim inf
N →∞
inf
U ∈HN
Uα(U ) ≥ 2 log
(
αα/(α−1)
α − 1
)
(∀ α ∈ (1, 2)), (30)
which diverges as 2 + 2 log 1 α−1 as α → 1+ and strictly exceeds 2 log 2 for every α ∈ (1, 2).
Proof. Let x = ‖v‖∞, y = ‖Uv‖∞, and u = xy. If su ≤ 1, then ‖v‖2α 2α ≤ x2(α−1) and
‖Uv‖2α 2α ≤ y2(α−1) give ‖v‖2α 2α‖Uv‖2α 2α ≤ u2(α−1) ≤ N 1−α. If su> 1, Theorem 2.2(a) applied to v
and Uv yields
‖v‖2α 2α ≤ Aα(x,y) + y2αN 1−α, ‖Uv‖2α 2α ≤ Aα(y,x) + x2αN 1−α.
9
```

---

## Page 10

```text
Figure 1: Breaking the 2 log 2 collision-entropy barrier. (a) Joint collision entropy
H2(|v|2) + H2(|Uv|2) versus dimension N : the exact bisector curve 2H2(v+(N )) → 4 log 2
(solid blue, matched to 10−13 by global optimization on DFTN , Walsh–Hadamard H ⊗k 2 , and
F4(θ)) and our closed-form lower bound from Theorem 3.3 (dashed green) both converge to
4 log 2 ≈ 2.773, doubling both Deutsch’s min-entropy bound and the traceless-Pythagoras bound
(2 log 2 ≈ 1.386). (b) Asymptotic uncertainty limN →∞ Uα(HN ) versus α > 1, locking in with
zero gap for all α ≥ 2.
Multiplying these two inequalities, applying Lemma 3.1 to Aα(x,y)Aα(y,x), and using (16)
(Aα(x,y) ≤ x2(α−1) and Aα(y,x) ≤ y2(α−1)) on the cross terms yields
‖v‖2α 2α‖Uv‖2α 2α ≤ gmax α (N )2 + ( x4α−2 + y4α−2) N 1−α + (xy)2αN 2−2α.
By (10), the pair (p,q) := (x2,y2) lies in the compact convex polygon {(p,q) ∈ [0, 1]2 : p + q ≤
1 +s−1}. Since α> 1, the function t ↦→ t2α−1 is strictly convex on [0, 1], so p2α−1 +q2α−1 attains
its maximum at an extreme point (1,s−1) or (s−1, 1), giving x4α−2 + y4α−2 ≤ 1 + s−(2α−1) =
1 + N −(2α−1)/2. Bounding (xy)2α ≤ 1 proves (28).
Taking − 1 α−1 log(·) of (28) and letting N → ∞ (using N 1−α → 0 and Lemma 3.2(b)) yields
lim inf
N →∞
inf
U ∈HN
Uα(U ) ≥



2α
α − 1 log 2 (α ≥ 2),
2 log
(
αα/(α−1)
α − 1
)
(1 <α< 2).
For α ≥ 2, the matching upper bound lim supN →∞ supU ∈HN Uα(U ) ≤ limN →∞ 2Hα(v+(N )) =
2α
α−1 log 2 from (6) establishes (29). For α ∈ (1, 2), note that d dα ( α α−1 log α − log(α − 1) ) =
− log α
(α−1)2 < 0 for all α > 1, so the bound (30) decreases strictly on (1, 2) down to its value
4 log 2 > 2 log 2 at α = 2.
4 Exact Finite-N Sharpness and the Additive-vs-Multiplicative
Dichotomy
We now prove exact ﬁnite-N sharpness in three fundamental regimes—the qubit N = 2, min-
entropy α = ∞ for arbitrary unitary overlap c, and the entire two-dimensional Landau–Pollak
subspace family for every N ≥ 2 at α = 2—and rigorously establish the structural gap between
additive purity and multiplicative collision entropy.
10
```

---

## Page 11

```text
Theorem 4.1 (Exact Finite-N Sharpness and Rank-1 Necessity). Let N ≥ 2 (s =
√
N ) and
U ∈ U (N ) with maximum entry overlap c := maxj,k |Ujk| ∈ [s−1, 1).
(a) Exact Qubit Collision Uncertainty (N = 2): For every U ∈ H2 and every unit vector
v ∈ C2,
‖v‖4 4 ‖Uv‖4 4 ≤ 9 16 , H2(|v|2) + H2(|Uv|2) ≥ log 16 9 ,
with equality if and only if v is (up to global phase) one of the four bisectors vj,k.
(b) Exact Min-Entropy Rigidity (α = ∞, Arbitrary Overlap c): For every U ∈ U (N )
with overlap c< 1 and every unit vector v ∈ CN ,
H∞(|v|2) + H∞(|Uv|2) ≥ 2 log 2 1 + c,
with equality if and only if v is (up to global phase) a bisector
(
ej +ei arg(Ukj )U ∗ek ) / √ 2(1 + c)
for a maximal-overlap pair satisfying |Ukj | = c.
(c) Exact Universal Bernstein Identity on the 2D Landau–Pollak Subspace Family
(All N ≥ 2): Let U ∈ HN and let v ∈ span{ej ,U ∗ek} be any unit vector (1 ≤ j,k ≤ N ).
Then
‖v‖4 4 ‖Uv‖4 4 ≤ S2(v+(N ))2 =
(
N + 3
√
N + 4
4
√
N (
√
N + 1)
)2
. (31)
For every N ≥ 3, equality holds if and only if v = eiγ vj,k (while for N = 2, span{ej ,U ∗ek} =
C2 and equality holds for all four bisectors as in part (a)). Speciﬁcally, writing x = cos( θ0 2 +
ϕ), y = cos( θ0 2 − ϕ) with ϕ ∈ [0, θ0 2 ] and u := s s−1 (1 − cos 2ϕ) ∈ [0, 1], the deﬁcit satisﬁes
the exact four-term positive Bernstein identity
16s4(s2 − 1)2
[
S2(v+(N ))2 − B2(x)B2(y) ] = us2(s − 1)3 3 3∑ r=0 ( 3 r ) ~Br(s) ur(1 − u)3−r, (32)
where ~B0(s) = 12s3 +60s2 +48s−24, ~B1(s) = 6s3 +42s2 +40s−8, ~B2(s) = 4s3 +28s2 +32s,
and ~B3(s) = 3s3 + 21s2 + 24s are all strictly positive for every s ≥ 1.
(d) Additive-vs-Multiplicative Dichotomy and Rank-1 Necessity: For every U ∈ HN
and every unit vector v ∈ CN , the additive collision probability obeys the sharp bound
‖v‖4 4 + ‖Uv‖4 4 ≤ 1 + 1 N, (33)
attained at every basis vector ej and U ∗ek (and for N = 2 by every unit vector in the phase-
aligned real 2-plane spanR{ej ,ei arg(Ukj )U ∗ek}). Moreover, let Π1(ρ) := ∑ j ⟨ej ,ρej ⟩|ej ⟩⟨ej |
and Π2(ρ) := ∑ k⟨uk,ρuk⟩|uk⟩⟨uk| be the dephasing projections on Hermitian matrices.
Over the relaxed aﬃne sphere {ρ = ρ∗ : Tr(ρ) = 1, Tr(ρ2) = 1} (dropping positive semideﬁ-
niteness ρ ≽ 0), (33) still holds, yet
max
ρ=ρ∗, Tr ρ=1
Tr(ρ2)=1
Tr
(
Π1(ρ)2) Tr ( Π2(ρ)2) = 1 4 ( 1 + 1 N )2 −→ 1 4 > 1 16 . (34)
Hence no purely Hilbert–Schmidt or rank-unconstrained 2-design argument can improve
H2 + H2 ≥ 2 log 2N N +1 → 2 log 2.
11
```

---

## Page 12

```text
Proof. Part (a). For N = 2 and U ∈ H2, write x = ‖v‖∞ = cos θ and y = ‖Uv‖∞ = cos ψ with
θ,ψ ∈ [0,π/4]. By (8), θ + ψ ≥ π/4, so ψ ≥ π/4 − θ. Since t ↦→ cos4 t + sin4 t = 3+cos(4t) 4 is
strictly decreasing on [0,π/4],
‖v‖4 4 ‖Uv‖4 4 = 3 + cos(4θ) 4 · 3 + cos(4ψ) 4 ≤ 3 + cos(4θ) 4 · 3 − cos(4θ) 4 = 9 − cos2(4θ) 16 ≤ 9 16 ,
with equality iﬀ θ + ψ = π/4 and cos(4θ) = 0, i.e., θ = ψ = π/8 and v = eiγ vj,k (Lean:
exact_small_N_collision_values).
Part (b). Pick j,k with |vj | = ‖v‖∞ =: cos θ and |(Uv)k| = ‖Uv‖∞ =: cos ψ (θ,ψ ∈ [0,π/2]).
The spherical triangle inequality on projective space CPN −1 gives θ+ψ ≥ arccos |Ukj | ≥ arccos c.
Since cos θ cos ψ = 1 2 [cos(θ − ψ) + cos(θ + ψ)] ≤ 1 2 (1 + c), we obtain ‖v‖2 ∞‖Uv‖2 ∞ ≤ ( 1+c 2 )2,
with equality iﬀ θ = ψ = 1 2 arccos c, |Ukj | = c, and v lies on the geodesic midpoint be-
tween ej and ei arg(Ukj )U ∗ek (whose j-th entry is ei arg(Ukj )Ukj = |Ukj | = c), i.e., v = eiγ (ej +
ei arg(Ukj )U ∗ek)/ √ 2(1 + c).
Part (c). Replacing U by diagonal-phase-conjugated ~U with ~Ukj = s−1 and permuting
coordinates, we may assume j = k = 1 and U ∗e1 = s−1(1, 1,..., 1)T . Any unit vector v ∈
span{e1,U ∗e1} has the form v = eiγ ( cos θe1 + eiδ sin θ ˜w ) where ˜w = (0, 1,..., 1)T / √ N − 1 and
θ ∈ [0,π/2]. Its coordinate probabilities are |v1|2 = cos2 θ and |vm|2 = sin2 θ N −1 (m ≥ 2), giving
‖v‖4 4 = B2(cos θ) independent of δ. On the Fourier side, |(Uv)1|2 = 1 N | cos θ + eiδ √ N − 1 sin θ|2
and |(Uv)m|2 = 1 N | cos θ − eiδ sin θ/ √ N − 1|2 (m ≥ 2). Direct expansion yields
‖Uv‖4 4 = 1 N 2
[⏐⏐cos θ + eiδ √ N − 1 sin θ ⏐⏐4 + (N − 1) ⏐⏐cos θ − eiδ sin θ√ N − 1 ⏐⏐4 ] .
Writing cδ := cos δ ∈ [−1, 1], expanding the modulus-squared terms shows that ‖Uv‖4 4 is a
polynomial in cδ of degree 2 with strictly positive quadratic and linear coeﬃcients for θ ∈
(0,π/2): speciﬁcally, setting a1 := cos2 θ + (N − 1) sin2 θ, b1 := 2 √ N − 1 sin θ cos θ, a2 :=
cos2 θ + sin2 θ N −1 , and b2 := 2√N −1 sin θ cos θ,
N 2‖Uv‖4 4 = (a1 + b1cδ )2 + (N − 1)(a2 − b2cδ )2
=
[
a2 1 + (N − 1)a2 2 ] + 2 ( a1b1 − (N − 1)a2b2 ) cδ + ( b2 1 + (N − 1)b2 2 ) c2 δ .
Here a1b1 −(N −1)a2b2 = 2
√
N − 1 sin θ cos θ (a1 −a2) = 2
√
N − 1 sin3 θ cos θ (N −1− 1 N −1 ) ≥ 0
(strictly positive for N ≥ 3, θ ∈ (0,π/2)) and b2 1 + (N − 1)b2 2 > 0. Thus for ﬁxed θ ∈ [0,π/2],
‖Uv‖4 4 is maximized at cδ = 1 (uniquely for N ≥ 3 and θ ∈ (0,π/2), whereas at N = 2
both cδ = ±1 attain the maximum, recovering part (a)), where |(Uv)1| = | cos(θ0 − θ)| and
‖Uv‖4 4 = B2(cos(θ0 − θ)). Writing B2(cos θ) = 1 N + N N −1 (cos2 θ − 1 N )2, for any N ≥ 3 and
θ = θ0 + η ∈ (θ0,π/2] (η > 0), reﬂecting to ˜θ := 2θ0 − θ = θ0 − η ∈ (0,θ0) leaves cos(θ0 − ˜θ) =
cos(θ0 − θ) unchanged while strictly increasing (cos2 ˜θ − 1 N ) − ( 1 N − cos2 θ) = 2(1 − 2 N ) sin2 η > 0,
hence strictly increasing B2(cos ˜θ) > B2(cos θ). By symmetry under θ ↔ θ0 − θ, it therefore
suﬃces to take θ ∈ [0,θ0].
Write θ = θ0 2 + ϕ and θ0 − θ = θ0 2 − ϕ with ϕ ∈ [0, θ0 2 ], and set A := cos(2ϕ) ∈ [s−1, 1]. Using
cos θ0 = s−1 and sin θ0 = √ 1 − s−2, elementary angle-addition gives
x2 + y2 = 1 + A s, x2 − y2 = − √ 1 − s−2 √ 1 − A2,
whence 4x2y2 = (1 + A/s)2 − (1 − s−2)(1 − A2) = (A + s−1)2, i.e., xy = sA+1 2s . Since B2(x) =
(s2x4 − 2x2 + 1)/(s2 − 1), substituting A = 1 − s−1 s u (u ∈ [0, 1]) into 16s4(s2 − 1)2[S2(v+(N ))2 −
B2(x)B2(y)] cancels all constant terms and factors out us2(s−1)3, yielding the cubic polynomial
(
4s3 + 20s2 + 16s − 8 ) + ( −6s3 − 18s2 − 8s + 16 ) u + ( 4s3 + 4s2 − 8 ) u2 + ( −s3 + s2) u3.
12
```

---

## Page 13

```text
Converting to the cubic Bernstein basis on [0, 1] gives (32) (machine-checked in Lean 4.36.0
as landau_pollak_bernstein_identity and landau_pollak_bernstein_pos, and indepen-
dently veriﬁed numerically to 1.55 × 10−15). Because every ~Br(s) > 0 for all s ≥ 1, the
right-hand side is strictly positive for every u ∈ (0, 1] and vanishes iﬀ u = 0, i.e., ϕ = 0; com-
bined with the phase and reﬂection strictness above, for N ≥ 3 equality holds iﬀ v = eiγ vj,k
(and for N = 2 part (a) gives all four bisectors).
Part (d). Let ρ = |v⟩⟨v| and decompose ρ = I N + ρ0 with Tr(ρ0) = 0 and ‖ρ0‖2 F =
Tr(ρ2) − 1 N = 1 − 1 N . Because |Ukj |2 = 1 N for all j,k, the traceless projections Π1(ρ0) and Π2(ρ0)
are Hilbert–Schmidt orthogonal:
⟨Π1(ρ0), Π2(ρ0)⟩HS =
N∑
j,k=1
(ρ0)jj (Uρ0U ∗)kk |Ukj |2 = 1 N Tr(ρ0) Tr(Uρ0U ∗) = 0.
Hence ‖Π1(ρ0)‖2 F +‖Π2(ρ0)‖2 F ≤ ‖ρ0‖2 F = 1− 1 N . Adding the orthogonal trace parts ‖Π1(I/N )‖2 F =
‖Π2(I/N )‖2 F = 1 N yields (33) [6, 5, 1]. Crucially, the exact same calculation holds for any Hermi-
tian ρ with Tr ρ = 1 and Tr(ρ2) = 1, giving Tr(Π1(ρ)2) Tr(Π2(ρ)2) ≤ 1 4 (1 + 1/N )2 by AM–GM.
To prove attainment of (34), choose any two real unit-Frobenius-norm traceless diagonal ma-
trices D1,D2 and deﬁne ρ := I N + √ N −1 2N (D1 + U ∗D2U ). Because D1 ⊥HS U ∗D2U and both
are real traceless, ρ = ρ∗, Tr(ρ) = 1, Tr(ρ2) = 1 N + N −1 N = 1, and Tr(Π1(ρ)2) = Tr(Π2(ρ)2) =
1
N + N −1 2N = 1+1/N 2 , achieving (34).
5 The First-Order Phase Transition and Anomalous 1/(log N )2
Scaling
Comparing the basis/subgroup uncertainty log N with the bisector uncertainty 2Hα(v+(N ))
deﬁnes the exact phase boundary αc(N ) in the (N,α) plane.
Theorem 5.1 (Critical Curve αc(N ) and Anomalous Even-Power Scaling). For every integer
N ≥ 2, the equation
2Hα(v+(N )) = log N ⇐⇒ FN (α) := p0(N )α + (N − 1)p1(N )α − N (1−α)/2 = 0 (35)
admits a unique solution αc(N ) ∈ (1, ∞) with the following properties:
(a) Phase Separation: 2Hα(v+(N )) > log N for all α ∈ (1,αc(N )), and 2Hα(v+(N )) <
log N for all α>αc(N ). At N = 2, αc(2) = 1.4313558812 ... recovers the qubit transition
of Zozor–Bosyk–Portesi [12].
(b) Strict Monotonicity: The critical curve N ↦→ αc(N ) decreases strictly on [2, ∞) with
limN →∞ αc(N ) = 1.
(c) Exact Anomalous Even-Power Asymptotic Expansion: Writing L := log N and
ε(N ) := αc(N ) − 1, equation (35) reduces to the hyperbolic law
cosh
(εL
2
)
= 2ε( 1 + O(N −1/2) ) , (36)
whose unique positive solution obeys the even-power asymptotic expansion (with vanishing
L−1 and L−3 terms)
αc(N ) = 1 + 8 log 2 (log N )2 + 64(log 2)3 3(log N )4 + O ( 1 (log N )6 ) (N → ∞). (37)
13
```

---

## Page 14

```text
Proof. Part (a). Deﬁne gN (α) := log
(
pα 0 + (N − 1)pα 1 ) + α−1 2 log N on [1, ∞), so FN (α) = 0 ⇐⇒
gN (α) = 0. Since p0 > p1 > 0, Hölder’s inequality implies that α ↦→ log(pα 0 + (N − 1)pα 1 ) is
strictly convex on [1, ∞), and hence so is gN (α). At α = 1, gN (1) = log(p0 + (N − 1)p1) = 0,
and its right derivative is
g′ N (1) = p0 log p0 + (N − 1)p1 log p1 + 1 2 log N = 1 2 ( log N − 2H1(v+(N )) ) .
By Maassen–Uﬃnk (1), 2H1(v+(N )) > log N (strict inequality because v+(N ) has full support
N and is non-uniform for all N ≥ 2, whereas equality in (1) at α = β = 1 requires |v|2
to be uniform on its support), so g′ N (1) < 0. On the other hand, as α → ∞, gN (α)/α →
log p0 + 1 2 log N = log
√
N +1
2 > 0, so gN (α) → +∞. By strict convexity, gN has a unique zero
αc(N ) ∈ (1, ∞), with gN < 0 on (1,αc(N )) and gN > 0 on (αc(N ), ∞). Since 1 − α < 0,
gN (α) > 0 ⇐⇒ 2Hα(v+(N )) < log N .
Part (b). Treat N = s2 ≥ 2 as a continuous real variable with s ≥ √ 2, p0(s) = s+1 2s , and
(s2 − 1)p1(s) = s−1 2s . Deﬁne
Ψ(s,α) := 2αsα−1( p0(s)α + (s2 − 1)p1(s)α) = s + 1 s X + s − 1 s X −1,
where X := (s + 1)α−1 > 1, so that (35) reads Ψ(s,α) = 2α (equivalently cosh η + s−1 sinh η =
2α−1 with η := (α − 1) log(s + 1) > 0). By Part (a), for ﬁxed s ≥ √ 2 the map α ↦→
log(Ψ(s,α)/2α) = gs2 (α) is strictly convex with gs2 (1) = 0 and unique zero αc(s2) > 1, hence
∂
∂α
[
Ψ(s,α) − 2α]⏐⏐ α=αc > 0. Diﬀerentiating Ψ(s,α) with respect to s at ﬁxed α> 1 gives
∂Ψ
∂s = (α − 1)s − 1 s2 X + 1 − (α − 1) s(s−1) s+1 s2 X −1,
and multiplying by s2X > 0 yields the exact identity
s2X∂Ψ ∂s = ( (α − 1)s − 1 ) (X 2 − 1) + 2(α − 1)s s + 1 . (38)
Writing ε := α − 1 > 0, t := s + 1 ≥ 1 +
√
2, and Y := 2εX = (2t)ε, the deﬁning equation
(s + 1)X 2 + (s − 1) = 2sY gives (s + 1)(X 2 − 1) = 2s(Y − 1), transforming (38) identically at
α = αc(s2) into
(s + 1) s2X∂Ψ ∂s = 2s [ (εs − 1)(Y − 1) + ε ] . (39)
We ﬁrst prove purely analytically that Y < 2 for every s > 1 (t > 2). Testing εhi := log 2 log(2t)
(where Y = 2) gives Ψ(s, 1 + εhi) > 21+εhi ⇐⇒ tX 2 > 3t − 2 ⇐⇒ 2az a+z > log(3 − 2e−z ) with
a := log 2 and z := log t > a. Set f (z) := 2az a+z − log(3 − 2e−z ); then f (a) = 0 and, writing
w := z − a> 0 (so ez = 2ew),
f ′(z) = 2a2
(a + z)2 − 2 3ez − 2 > 0 ⇐⇒ 6a2ew > 6a2 + 4aw + w2,
which holds for all w> 0 because ew > 1 + w + w2 2 and a = log 2 > 2 3 (so 6a2 > 4a and 3a2 > 1).
Thus f (z) > 0 for all z >a, forcing εc(s) <εhi and hence 1 <Y < 2 on all of s> 1.
Now for every s ≥ 5 (N ≥ 25), testing ε1 := s−1 and η1 := s−1 log(s + 1) > 0 via cosh u ≤
eu2/2, log(1 + v) <v, and tanh u<u yields
log
(
cosh η1 + sinh η1 s ) = log cosh η1 + log ( 1 + tanh η1 s )
< η2 1
2 + η1 s = log2(s + 1) + 2 log(s + 1) 2s2 .
14
```

---

## Page 15

```text
Set h(s) := log2(s+1)+2 log(s+1) 2s . For all s ≥ 5, log(s + 1) ≥ log 6 > 1.79 > √ 2, so
2s2h′(s) = 2s(log(s + 1) + 1) s + 1 − ( log2(s + 1) + 2 log(s + 1) ) < 2 − log2(s + 1) < 0.
Hence h(s) ≤ h(5) = log2 6+2 log 6 10 < 0.680 < log 2, so gs2 (1 + s−1) < 0, forcing (αc(s2) − 1)s> 1
and hence ∂Ψ ∂s > 0 in (38)–(39) for all s ≥ 5 (N ≥ 25). On the compact complement s ∈
[
√
2, 5] (t = s + 1 ∈ [1 +
√
2, 6]), since 0 < Y − 1 < 1, any εc(s) > t−1 immediately forces
(εcs − 1)(Y − 1) + εc > min(εc, εc(s + 1) − 1) > 0 in (39). The condition εc(s) > t−1 is
equivalent to t log g(t) < log 2, where g(t) := cosh(u(t)) + sinh(u(t)) t−1 and u(t) := log t t . Because
u(t) is strictly increasing on [1 +
√
2,e] and strictly decreasing on [e, 6], while (t − 1)−1 is
strictly decreasing throughout, partitioning [1 +
√
2,e] and [e, 6] into 300 explicit monotonic
subintervals [ak,bk] certiﬁes supt∈[ak ,bk ] t log g(t) ≤ bk log
(
cosh umax,k + sinh umax,k ak −1 ) < log 2 − 10−4
in 50-digit arithmetic (alongside disjoint 50-digit root brackets for all integers N ∈ {2,..., 25}
in verify_hadamard_renyi.py). By the implicit function theorem, d ds αc(s2) < 0 on the entire
real interval s ∈ [
√
2, ∞) (N ∈ [2, ∞)). Finally, for any ﬁxed α> 1, 2Hα(v+(N )) → 2α α−1 log 2 <
log N for large N , forcing αc(N ) <α eventually and thus limN →∞ αc(N ) = 1.
Part (c). Setting ε = αc(N ) − 1 > 0 and L = log N , observe that p0(N ) = 1 2 (1 + s−1),
(N − 1)p1(N ) = 1 2 (1 − s−1), and p1(N ) = 1 2N (1 + s−1)−1. Substituting into p1+ε 0 + (N − 1)p1+ε 1 =
N −ε/2 and multiplying by 21+εN ε/2 gives
(
1 + s−1)1+εeεL/2 + ( 1 − s−1)( 1 + s−1)−εe−εL/2 = 2 · 2ε.
Writing (1 ± s−1)±ε = 1 + O(s−1) and s−1 = e−L/2, this simpliﬁes to (36):
cosh
(εL
2
)
= 2ε + O ( e−L/2( eεL/2 + 1 )) .
Set y := εL 2 > 0 and δ := 2 log 2 L > 0, so ε = 2y L and 2ε = eδy. Testing ε = 4/L (y = 2) in (36)
gives cosh 2 > 3.76 > 24/L(1+O(s−1)) for all suﬃciently large N , which forces y < 2 by Part (a).
Since cosh y ≥ 1 + y2/2 and eδy = 1 + δy + O(δ2y2) for bounded y, (36) forces y = O(δ) → 0 as
L → ∞, while e−L/2 = O(L−m) for every m ≥ 1. Expanding cosh y = 1 + y2 2 + y4 24 + O(y6) and
eδy = 1 + δy + δ2y2 2 + δ3y3 6 + O(δ4y4) and dividing by y > 0 gives the double-root balance (Lean:
double_root_cancellation)
y
2 + y3 24 + O(y5) = δ + δ2 2 y + δ3 6 y2 + O(δ4y3).
Bootstrapping gives y = 2δ + O(δ3); substituting y = 2δ + cδ3 + O(δ5) yields c 2 δ3 + 8 24 δ3 =
δ2
2 (2δ) + O(δ5) = δ3 + O(δ5). Hence c 2 + 1 3 = 1, i.e., c = 4 3 , and y = 2δ + 4 3 δ3 + O(δ5). Returning
to ε = 2y L with δ = 2 log 2 L yields (37):
ε(N ) = 4δ L + 8δ3 3L + O(L−6) = 8 log 2 L2 + 64(log 2)3 3L4 + O(L−6).
6 Conjecture, Single-Vector Rational Decoupling, and Veriﬁca-
tion
6.1 Exact ﬁnite-N ﬁrst-order sharpness conjecture
All numerical experiments across DFTN (N = 2,..., 9), Walsh–Hadamard matrices H ⊗k 2 (N =
4, 8, 16), and the non-group complex Hadamard family F4(θ), together with Theorems 3.3–5.1,
point to a remarkably clean global picture: there is no intermediate minimizing branch anywhere
in the (N,α) plane.
15
```

---

## Page 16

```text
Figure 2: Symmetric Rényi uncertainty phase diagram and anomalous 1/(log N )2
scaling. (a) The exact critical curve αc(N ) (solid blue) separates the basis/subgroup phase
(Uα = log N ) from the bisector ceiling phase (Uα ≤ 2Hα(v+)), with the exact Möbius-monotone
zone α ≥ 2 + 2/
√
N shaded in green. (b) Normalized excess (αc(N ) − 1)(log N )2/(8 log 2)
versus log2 N , conﬁrming convergence to the double-root limit 1 and the ﬁnite-N crossover
near N ≈ 222 where the negative O(N −1/2) term yields to the positive +64(log 2)3/(3(log N )4)
correction.
Conjecture 6.1 (Exact Finite-N First-Order Sharpness). For every integer N ≥ 2, every
complex Hadamard matrix U ∈ HN , and every α> 1,
Uα(U ) = min
(
log N, 2Hα(v+(N ))
)
.
Equivalently, the minimizing state jumps discontinuously at α = αc(N ) from the basis/subgroup
phase (Uα = log N ) directly to the N 2 bisector states vj,k.
6.2 The single-vector rational decoupling mechanism
To bridge the remaining ﬁnite-N gap between Theorem 3.3 and Conjecture 6.1 at α = 2, observe
that for any strictly positive nondecreasing weight function W : [N −1, 1] → (0, ∞), the coupling
(7) yields the exact decoupling identity
‖v‖4 4 ‖Uv‖4 4 =
[
‖v‖4 4 W (‖Uv‖2 ∞) W (‖v‖2∞) ][ ‖Uv‖4 4 W (‖v‖2 ∞) W (‖Uv‖2∞) ]
≤
[
‖v‖4 4 W (‖v‖2 1/N ) W (‖v‖2∞) ][ ‖Uv‖4 4 W (‖Uv‖2 1/N ) W (‖Uv‖2∞) ] ,
reducing the coupled two-basis matrix problem for every U ∈ HN to a purely single-vector norm
inequality on RN ≥0 with no mention of U . Setting p0 :=
√
N +1
2
√
N and demanding exact stationarity
at v+(N ) uniquely ﬁxes the logarithmic slope W ′(p0)/W (p0) = 2aN , where aN :=
√
N (
√
N +2)
N +3
√
N +4 ∈
(0, 1). Introducing the degree-2 rational weight
WN (p) := 1 + aN (p − p0) + bN (p − p0)2 1 − aN (p − p0) + bN (p − p0)2 , bN := { 2 (3 ≤ N ≤ 17), 0 (N ≥ 18), (40)
we note that WN is strictly positive and strictly increasing on [N −1, 1] for every N ≥ 3: for
3 ≤ N ≤ 17 (bN = 2), positivity holds globally on R because 8(1 − aN t + 2t2) = (4t − aN )2 +
(8 − a2 N ) > 0 for all aN ∈ (0, 1) (machine-checked in Lean 4.36.0 as rational_weight_denom_pos),
16
```

---

## Page 17

```text
Figure 3: Geometric proof mechanisms. (a) Exact quartic Hermite certiﬁcate Q2,M,b(u) ≥
u4 (Lemma 2.1) at N = 4, showing double tangency at u = b∗ and exact contact at the spike
node u = x∗. (b) Feasible domain D16 showing the Landau–Pollak boundary ymax(x) (solid
black), the exact XCAP ellipse 2(4x−y)2 14 + y2 = 1 (dashed red), constant-u Möbius hyperbolas
(dotted white) ﬂowing strictly toward the diagonal x = y (dot-dashed gold), and contours of the
single-vector rational decoupling ratio Φ2(x,y)W16(y2)/(S2(v+)W16(x2)) ≤ 1 peaking uniquely
at v+(16).
and monotonicity follows from 1 − 2(p − p0)2 ≥ 1 − 2 max(p0 − N −1, 1 − p0)2 > 0; for N ≥ 18
(bN = 0), |aN (p − p0)| < max(p0 − N −1, 1 − p0) < 1 on [N −1, 1], so both numerator and
denominator remain strictly positive on [N −1, 1] with W ′ N (p) = 2aN /(1 − aN (p − p0))2 > 0.
Deﬁne the exact piecewise single-vector collision envelope Φ2(N,x,y) on DN (N ≥ 3, R := 1−x2,
T := max(0,sy − x), MCS from (17)) by combining Theorem 2.2(a)–(b) with the elementary
tail bounds ∑ j≥2 u4 j ≤ R min(x2,R) and ‖v‖4 4 ≤ x2:
Φ2(N,x,y) :=



ΦCS 2 (N,x,y) if x ≥ MCS(x,y) and T > √ R,
x4 + R min(x2,R) if x ≥ MCS(x,y) and T ≤ √ R,
Ψ2(N,x,y) if x<MCS(x,y) and sxy > 1,
x2 if x<MCS(x,y) and sxy ≤ 1,
(41)
so that ‖v‖4 4 ≤ Φ2(N,x,y) holds rigorously everywhere on DN . Across every tested dimension
N ∈ {3, 4, 5, 6, 8, 12, 16, 25, 64, 256, 1024}, the exact single-vector envelope ratio
max
(x,y)∈DN
Φ2(N,x,y) WN (y2)
S2(v+(N )) WN (x2) = 1.0000000000
is attained uniquely at (x∗,x∗) (Figure 3(b); full numerical log in data/verification_summary.json),
showing that Conjecture 6.1 at α = 2 reduces completely to an explicit bivariate algebraic in-
equality in (x,y).
6.3 Computational veriﬁcation tables
Table 1 compares our rigorous closed-form ﬁnite-N bound from Theorem 3.3 against the exact bi-
sector entropy 2H2(v+(N )), Deutsch’s min-entropy bound, and the traceless-Pythagoras bound,
alongside the critical transition αc(N ) and its two-term even-power expansion (37). Across all 44
independent multi-start Riemannian gradient optimization runs on DFTN (N = 2, 3, 4, 5, 6, 8, 9),
Walsh–Hadamard (N = 4, 8, 16), and F4(0.7) at α ∈ {1.2, 1.5, 2.0, 3.0}, the maximum absolute
discrepancy from min(log N, 2Hα(v+(N ))) is 1.728 × 10−13.
17
```

---

## Page 18

```text
Table 1: Quantitative comparison of exact bisector collision entropy 2H2(v+(N )), rigorous Theo-
rem 3.3 lower bound, Deutsch min-entropy bound, traceless-Pythagoras bound, and critical tran-
sition αc(N ) with two-term hyperbolic expansion (37) (from data/verification_summary.json).
N 2H2(v+) Thm. 3.3 (α = 2) Deutsch Pythag.+AM–GM αc(N ) 2-term rel. err.
2 0.575364 —† 0.316694 0.575364 1.43135588 —
4 1.077993 0.363964 0.575364 0.940007 1.36813866 —
8 1.497525 0.978584 0.780828 1.150728 1.31187054 —
16 1.832581 1.469069 0.940007 1.265045 1.26310681 —
64 2.282344 2.133868 1.150728 1.355286 1.18693295 8.42 × 10−1
256 2.523993 2.475513 1.265045 1.378497 1.13417409 4.00 × 10−1
1024 2.647778 2.633962 1.324751 1.384342 1.09814422 2.07 × 10−1
16384 2.741342 2.740394 1.370730 1.386172 — —
216 2.756964 2.756724∗ 1.378497 1.386264 1.04407354 3.36 × 10−2
226 2.772100 2.772100∗ 1.386050 1.386294 1.01711337 1.59 × 10−3
240 2.772585 2.772585∗ 1.386292 1.386294 1.00722539 1.53 × 10−5
∞ 4 log 2 4 log 2 2 log 2 2 log 2 1 0
†At N = 2, Theorem 4.1(a) gives the exact bound log(16/9) ≈ 0.575364 directly. At α = 3 and α = 4,
Theorem 3.3 matches 2Hα(v+(N )) to within 2.5 × 10−5 and 6 × 10−8 already at N = 1024. ∗Evaluated directly
from (28); for N ≥ 226 the gap from 2H2(v+(N )) is below 10−6.
6.4 Formal Lean 4.36.0 veriﬁcation and reproducibility
All core polynomial and denominator-cleared algebraic identities underlying Lemmas 2.1, 3.1,
3.2 and Theorems 2.2, 4.1, 5.1 are formally veriﬁed in standalone Lean 4.36.0 (25 total declara-
tions: 15 public theorems, 5 public deﬁnitions, 5 private helpers; zero Mathlib, zero sorry, zero
grind, zero custom axioms, compiled with -DwarningAsError=true and lake build). The 15
certiﬁed public theorems cover:
• Hermite quartic certiﬁcate:
hermite_quartic_identity, hermite_quartic_nonneg, hermite_quartic_exact_nodes;
• Rational envelope & XCAP ellipse:
leading_term_deficit_sq, tail_height_bounds, xcap_ellipse_identity;
• Möbius symmetrization & endpoint threshold:
mobius_determinant_identity, mobius_determinant_neg, endpoint_log_deriv_factorization;
• Finite-N Bernstein sharpness:
vplus_collision_identity, exact_small_N_collision_values,
landau_pollak_bernstein_identity, landau_pollak_bernstein_pos;
• Scaling & decoupling:
double_root_cancellation, rational_weight_denom_pos.
All archived artifacts are publicly available in the AIRR repository (https://github.com/
arr-research/arr-research.github.io) under CC-BY-4.0 (manuscript) and MIT (code and
data):
• src/lean/HadamardRenyiCore.lean (28,238 bytes)
SHA-256: a2ed18cb306dae795661056857728ffd3c777951f3ac2f182edc5fe43db54969
• src/python/verify_hadamard_renyi.py (30,584 bytes)
SHA-256: 4392ce2583b5d49cb3df09990c0a65ba277c948da7f036c25fd9266b23fb38a5
• data/verification_summary.json (20,682 bytes)
SHA-256: ef77245574dfc473e66c2668e6f144a9181c3f5a11398c0712011beb28affb79
18
```

---

## Page 19

```text
References
[1] Manuel A. Ballester and Stephanie Wehner. Entropic uncertainty relations and locking:
Tight bounds for mutually unbiased bases. Physical Review A, 75(2):022319, 2007.
[2] Iwo Bialynicki-Birula. Formulation of the uncertainty relations in terms of the Rényi
entropies. Physical Review A, 74(5):052101, 2006.
[3] David Deutsch. Uncertainty in quantum measurements. Physical Review Letters, 50(9):631–
633, 1983.
[4] Shmuel Friedland, Vlad Gheorghiu, and Gilad Gour. Universal uncertainty relations. Phys-
ical Review Letters, 111(23):230401, 2013.
[5] I. D. Ivanovic. An inequality for the sum of entropies of unbiased quantum measurements.
Journal of Physics A: Mathematical and General, 25(7):L363–L364, 1992.
[6] Ulf Larsen. Superspace formulation of the complementarity principle. Journal of Physics
A: Mathematical and General, 23(7):1041–1051, 1990.
[7] Hans Maassen and J. B. M. Uﬃnk. Generalized entropic uncertainty relations. Physical
Review Letters, 60(12):1103–1106, 1988.
[8] Zbigniew Puchała, Łukasz Rudnicki, and Karol Życzkowski. Majorization entropic un-
certainty relations. Journal of Physics A: Mathematical and Theoretical, 46(27):272002,
2013.
[9] Łukasz Rudnicki, Zbigniew Puchała, and Karol Życzkowski. Strong majorization entropic
uncertainty relations. Physical Review A, 89(5):052115, 2014.
[10] Wojciech Tadej and Karol Życzkowski. A concise guide to complex Hadamard matrices.
Open Systems & Information Dynamics, 13(2):133–177, 2006.
[11] Stephanie Wehner and Andreas Winter. Entropic uncertainty relations—a survey. New
Journal of Physics, 12(2):025009, 2010.
[12] Steeve Zozor, Gustavo Martín Bosyk, and Mariela Portesi. On a generalized entropic
uncertainty relation in the case of the qubit. Journal of Physics A: Mathematical and
Theoretical, 46(46):465301, 2013.
19
```
