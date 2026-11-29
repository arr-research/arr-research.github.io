# Sharp Thresholds for Weighted Union-Closed Set Systems: The Exact L-Level Scaling Law, Dynamic-Range Barriers, and Power-Mean Phase Transition

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-21G0J109ZB9CASZE v1 [Mathematics] 29 Nov 2026
Sharp Thresholds for Weighted Union-Closed Set
Systems:
The Exact L-Level Scaling Law, Dynamic-Range
Barriers,
and Power-Mean Phase Transition
Lluis Eriksson∗
November 29, 2026
Abstract
Frankl’s union-closed sets conjecture (1979) asks whether every finite union-closed family
F ⊆ 2V \ {∅} contains an element appearing in at least half of its sets; following Gilmer’s
(2022) entropy breakthrough, the universal constant cUC := inf F maxx∈V px(F) is known
to satisfy 3−
√
5
2 ≤ cUC ≤ 1 2 (and cUC ≥ 0.382885 via Costa–Sadhu 2026). Gowers (2016)
asked whether a natural weighted generalization holds for every admissible weight w : 2V →
R≥0 satisfying w(∅) = 0 and w(A ∪ B) ≥ min{w(A), w(B)}, recently refuted by Yimeng
Wang (September 2026, arXiv:2609.25101), who showed inf w δ(w) = 0 where δ(w) :=
maxx∈V px(w).
In this paper we determine the exact quantitative thresholds governing when the weighted
union-set property fails and when it survives, establishing four unified theorems. First, for ev-
ery integer L ≥ 1, let Ψ(L) := inf{δ(w) : w admissible with at most L distinct positive values}.
Combining Choquet superlevel decomposition with a universal cloned-gate lifting construc-
tion, we prove the exact scaling law
Ψ(L) = cUC
L (∀ L ≥ 1),
yielding an exact equivalence with Frankl’s conjecture at every level L, an elementary con-
structive disproof of Gowers’s conjecture as L → ∞, and explicit L = 2 finite witnesses
violating 1 2 on n = 15 elements (δ(w) = 2386/4885 ≈ 0.4884) and violating the Boppana
threshold 3−
√
5
2 on n = 190 elements (δ(w) ≈ 0.3810). Second, for any admissible weight
with L ≥ 2 positive levels and dynamic range R = wmax/wmin ≥ 1, we prove the unified
(L, R) AM–GM barrier δ(w) ≥ cUC/
(
L − (L − 1)R−1/(L−1)) and the level-free Choquet
barrier δ(w) ≥ cUC/(1 + ln R). Third, via Shannon entropy and Boppana’s binary-entropy
inequality, we prove the large-support barrier δ(w) ≥ 3−
√
5
2 − log2 R φ(log2 | supp(w)|−log2 R) for all
| supp(w)| > R, showing that every counterexample with δ(w) < 3−
√
5
2 requires both expo-
nential dynamic range in 1/δ(w) and polynomial dynamic range in | supp(w)|. Fourth, replac-
ing min by the general power mean Mr (r ∈ [−∞, +∞]) reveals a discontinuous three-regime
phase transition: inf δ(w) = 0 solely at r = −∞; every r ∈ (−∞, 0] collapses structurally to
monotone weights on a union-closed support and unconditionally obeys δ(w) ≥ 3−
√
5
2 via KL
divergence; and every r > 0 collapses to globally monotone weights satisfying px(w) ≥ 1 2 for
every coordinate x ∈ V . All abstract set-system, Choquet, cloned-gate, power-mean collapse,
and finite-witness theorems are formalized in standalone strictly constructive Lean 4.36.0
(23/23 public theorems, zero Classical.choice, zero sorry) alongside a zero-float exact
rational Python verification suite.
∗AIRR.SCIENCE Founder & Principal Investigator; editor@airr.science. Prepared under protocol
AIRR-FOUNDER-1.0 with computational and formalization assistance from Google Antigravity.
1
```

---

## Page 2

```text
1 Introduction
Let V be a finite nonempty ground set of cardinality n = |V |. A family F ⊆ 2V \ {∅} is
union-closed if A, B ∈ F =⇒ A ∪ B ∈ F . Frankl’s celebrated union-closed sets conjecture
(1979; see the survey by Bruhn and Schaudt [3]) asserts that every nonempty finite union-
closed family F contains an element x ∈ V belonging to at least half of its sets. Writing
px(F) := |{A ∈ F : x ∈ A}|/|F | and δ(F) := maxx∈V px(F), let
cUC := inf
{
δ(F) : V finite, ∅ ̸= F ⊆ 2V \ {∅} union-closed } (1)
denote the exact universal Frankl constant. After four decades of partial combinatorial progress,
Justin Gilmer [7] introduced an information-theoretic entropy method establishing cUC ≥ 0.01.
Rapid refinements by Alweiss, Huang, and Sellke [1], Chase and Lovett [4], Sawin [9], and
Boppana [2] sharpened this bound to the exact golden-ratio threshold
cBop := 1 − 1 φ = 3 −
√
5
2 ≈ 0.381966, φ := 1 +
√
5
2 , (2)
and subsequent optimization of coupling distributions has pushed the best unconditional bound
to cUC ≥ 0.382885 (Costa and Sadhu [5]), while 2[n] \ {∅} gives cUC ≤ 1 2 .
In 2016, Timothy Gowers posed a natural weighted generalization (see [10]): call a weight
function w : 2V → R≥0 admissible if w(∅) = 0, W (w) := ∑ A⊆V w(A) > 0, and
w(A ∪ B) ≥ min
{
w(A), w(B)
}
∀ A, B ⊆ V. (3)
Defining the weighted coordinate frequency px(w) := 1 W (w) ∑ A⊆V :x∈A w(A) and δ(w) := maxx∈V px(w),
the weighted union-set conjecture asked whether inf w δ(w) > 0 over all finite ground sets V and
admissible weights w. In September 2026, Yimeng Wang [10] disproved this conjecture by
constructing admissible weights with arbitrarily small δ(w).
Wang’s refutation immediately raises four sharp quantitative and structural questions:
1. Level complexity L(w): How does inf δ(w) scale when w takes at most L distinct positive
values (L = 1 being unweighted union-closed families)?
2. Dynamic-range complexity R(w): How large must the weight ratio R(w) := wmax/wmin
be to force δ(w) ≤ ε, both independently of support size and relative to | supp(w)|?
3. Power-mean stability: What happens when min{w(A), w(B)} in (3) is replaced by a
general power mean Mr(w(A), w(B)) (r ∈ [−∞, +∞]), such as the harmonic mean (r = −1),
geometric mean (r = 0), or arithmetic mean (r = 1)?
4. Minimal finite violations: What are the exact small-n optima Θ(n) := inf |V |=n δ(w),
and how small can a concrete finite L = 2 witness be that beats 1 2 or 3−
√
5
2 ?
1.1 Summary of Main Results
We resolve all four questions completely:
1. Exact L-Level Scaling Law (Theorems 2.2 and 2.4). Letting L(w) := |w(2V ) \ {0}|
and Ψ(L) := inf{δ(w) : w admissible, L(w) ≤ L}, we prove unconditionally that
Ψ(L) = cUC
L for every integer L ≥ 1. (4)
The lower bound follows from Choquet superlevel decomposition; the matching upper bound
is proved via a general cloned-gate lifting construction that accepts an arbitrary finite union-
closed base family G and realizes δ(w) ≤ δ(G)/L + ε for every ε > 0. Consequently,
2
```

---

## Page 3

```text
Ψ(L) = 1 2L for any (equivalently all) L ≥ 1 if and only if Frankl’s conjecture holds, and
sending L → ∞ gives an elementary constructive disproof of Gowers’s conjecture. At L = 2,
explicit finite rational witnesses beat 1 2 on n = 15 elements (δ(w) = 2386/4885 ≈ 0.488434,
verified exhaustively across all 8,600,878 unordered set pairs) and beat 3−
√
5
2 on n = 190
elements (δ(w) ≈ 0.381021).
2. Unified (L, R) AM–GM Barrier and Universal Choquet Barrier (Theorem 2.2).
For every admissible weight w with L ≥ 2 positive values and dynamic range R = wmax/wmin ≥
1,
δ(w) ≥ cUC
L − (L − 1)R−1/(L−1) ≥ cUC 1 + ln R . (5)
In particular, pushing δ(w) ≤ ε requires R(w) ≥ exp(cUC/ε − 1) unconditionally.
3. Large-Support Entropy–Boppana Barrier (Theorem 3.2). Whenever | supp(w)| >
R(w), Shannon entropy and Boppana’s inequality imply
δ(w) ≥ 3 −
√
5
2 − log2 R φ ( log2 | supp(w)| − log2 R ) . (6)
Thus any counterexample with δ(w) ≤ ε < 3−
√
5
2 must satisfy R(w) ≥ | supp(w)|γ(ε) with
γ(ε) = φ(cBop−ε) 1+φ(cBop−ε) > 0 (hitting ρ∗ = 3− √ 5 2 as ε ↓ 0).
4. Exact Power-Mean Phase Transition Across r ∈ [−∞, +∞] (Theorem 4.1). Under
w(A ∪ B) ≥ Mr(w(A), w(B)), inf δ(w) = 0 holds exclusively at r = −∞. For every r ∈
(−∞, 0], admissibility collapses structurally to monotonicity on a union-closed support F =
supp(w), which implies H(X ∪ Y ) ≤ H(X) via Gibbs’s KL-divergence inequality and hence
δ(w) ≥ 3−
√
5
2 unconditionally (extending quantitatively to relaxed geometric-mean weights
w(A ∪ B) ≥ γ
√
w(A)w(B)). For every r ∈ (0, +∞], admissibility collapses to global
monotonicity on 2V , forcing px(w) ≥ 1 2 for every x ∈ V .
5. Constructive Lean 4.36.0 Core and Zero-Float Certification (Sections 5–6). All
abstract join-semilattice, Choquet, cloned-gate union-closure, power-mean collapse, global-
monotone pairing, and finite-witness theorems are verified in standalone Mathlib-free Lean 4.36.0
(WeightedUnionClosedCore.lean, 23/23 public theorems using [propext, Quot.sound]
only, zero Classical.choice, zero sorry), accompanied by exact rational Python certi-
fication of Θ(1) = 1, Θ(2) = 2/3, Θ(3) = 4/7, the n = 15 and n = 190 witnesses, and
multi-level chains for L = 2 . . . 10.
2 Choquet Decomposition, (L, R) Barriers, and the Exact L-
Level Scaling Law
Proposition 2.1 (Choquet Superlevel Equivalence). Let V be a finite nonempty set and let
w : 2V → R≥0 satisfy w(∅) = 0 and W (w) > 0. Let 0 =: t0 < t1 < t2 < · · · < tL be the distinct
positive values of w (so L = L(w) ≥ 1 and R = R(w) = tL/t1 ≥ 1), and define the superlevel
families Fj := {A ⊆ V : w(A) ≥ tj } (1 ≤ j ≤ L). Then:
1. w is admissible (3) if and only if every Fj ⊆ 2V \{∅} (1 ≤ j ≤ L) is a nonempty union-closed
family, forming a strictly nested chain FL ⊊ FL−1 ⊊ · · · ⊊ F1.
2. Pointwise on 2V , w(A) = ∑L j=1(tj − tj−1) 1A∈Fj , and W (w) = ∑L j=1(tj − tj−1)fj , where
fj := |Fj |.
3
```

---

## Page 4

```text
Proof. If w is admissible and A, B ∈ Fj , then w(A∪B) ≥ min{w(A), w(B)} ≥ tj , so A∪B ∈ Fj ;
since w(∅) = 0 < tj , ∅ /∈ Fj . Conversely, if every Fj is union-closed and A, B ⊆ V , set
t := min{w(A), w(B)}. If t = 0, then w(A ∪ B) ≥ 0 = t trivially; if t > 0, then t = tj for
some j, so A, B ∈ Fj =⇒ A ∪ B ∈ Fj =⇒ w(A ∪ B) ≥ tj = t. Item (2) is the telescoping
identity ∑k j=1(tj − tj−1) = tk for w(A) = tk (both items are formalized constructively in Lean 4
as admissible_iff_superlevels_union_closed and layerSum_exact).
Theorem 2.2 (Unified (L, R) AM–GM Barrier and Universal Choquet Barrier). Let w : 2V →
R≥0 be any admissible weight with L = L(w) ≥ 1 distinct positive values and dynamic range
R = R(w) = tL/t1 ≥ 1. Then:
1. Pure L-level lower bound: δ(w) ≥ cUC/L (with strict inequality whenever L ≥ 2).
2. Unified (L, R) AM–GM lower bound (L ≥ 2):
δ(w) ≥ cUC
L − (L − 1)R−1/(L−1) . (7)
In particular, for L = 2, δ(w) ≥ R 2R−1 cUC.
3. Universal level-free Choquet barrier (L ≥ 1):
δ(w) ≥ cUC
1 + ln R . (8)
Proof. By Proposition 2.1, each Fj (1 ≤ j ≤ L) is a nonempty finite union-closed family in
2V \ {∅}. By definition of cUC, there exists xj ∈ V belonging to at least cUCfj sets of Fj .
Because every set A ∈ Fj has weight w(A) ≥ tj ,
W (w) δ(w) ≥
∑
A∋xj
w(A) ≥
∑
A∈Fj :xj ∈A
w(A) ≥ cUC tj fj (∀ 1 ≤ j ≤ L). (9)
Setting M := max1≤j≤L tj fj > 0, we obtain both W (w) δ(w) ≥ cUCM and fj ≤ M/tj for
every j = 1, . . . , L. Substituting fj ≤ M/tj into W (w) = t1f1 + ∑L j=2(tj − tj−1)fj (noting
tj − tj−1 > 0) yields
W (w) ≤ M

1 +
L∑
j=2
tj − tj−1
tj

 = M

L −
L∑
j=2
tj−1
tj

 . (10)
Since tj−1/tj > 0 for every j ≥ 2, (10) immediately gives W (w) ≤ LM (strict for L ≥ 2),
proving (1) (Lean 4: l_level_lower_bound). For L ≥ 2, the L − 1 positive ratios rj :=
tj−1/tj ∈ (0, 1) have telescoping product ∏L j=2 rj = t1/tL = R−1. By the AM–GM inequality
[8], ∑L j=2 rj ≥ (L − 1)R−1/(L−1), so W (w) ≤ M ( L − (L − 1)R−1/(L−1)) , proving (2) (with
L = 2 formalized directly as two_level_exact_range_bound in Lean 4). Finally, applying the
elementary inequality 1 − u ≤ − ln u (u > 0) to u = tj−1/tj in (10) yields
1 +
L∑
j=2
(
1 − tj−1
tj
)
≤ 1 +
L∑
j=2
ln tj
tj−1
= 1 + ln tL
t1
= 1 + ln R,
proving (3) for every L ≥ 1.
We now construct the exact matching upper bound proving Ψ(L) = cUC/L for every L ≥ 1.
4
```

---

## Page 5

```text
Lemma 2.3 (Universal Cloned-Gate Extension). Let A ⊆ 2U \ {∅} be a finite nonempty union-
closed family on a ground set U (|U | = N ≥ 1) such that every A ∈ A satisfies |A| ≥ M . Let
G ⊆ 2E \ {∅} be any finite union-closed family with |G| ≥ 2, E = ⋃ T ∈G T , and α := δ(G), and
let r ≥ 1 be an integer. Set H := G×r on E′ := E × [r] (so Gr := |H| = |G|r ≥ 2r, ∅ /∈ H, and
E′ max := E × [r] ∈ H). On the enlarged ground set V ′ := U ⊔ (U × E′), define the gated product
family
P :=
{
(S, (Tu)u∈U ) : S ⊆ U, ∀ u ∈ U, Tu ∈ H and (u ∈ S ⇒ Tu = E′ max) } , (11)
and the union-closure extension B := A ∪ P ∪ {A ∪ P : A ∈ A, P ∈ P} (identifying A ∈ A with
(A, ∅)). Then:
1. Both P and B are union-closed families in 2V ′ \ {∅}, with A ⊊ B and |P| = (Gr + 1)N .
2. Defining the exact leakage ratio η(r, M ) := |A| (Gr +1)N +|A| ( Gr Gr +1 )M , every old element u ∈ U
and every new gate element y ∈ V ′ \ U satisfy
pu(B) ≤ 1 Gr + 1 + η(r, M ), py(B) ≤ αGr + 1 Gr + 1 + η(r, M ), (12)
while py(A) = 0.
Proof. Since ∅ /∈ H and U ̸= ∅, every (S, T ) ∈ P is nonempty, so ∅ /∈ P and ∅ /∈ B. For
(S(1), T (1)), (S(2), T (2)) ∈ P, each coordinate satisfies T (1) u ∪ T (2) u ∈ H because H = G×r is union-
closed; if u ∈ S(1) ∪ S(2), say u ∈ S(1), then T (1) u = E′ max forces T (1) u ∪ T (2) u = E′ max. Hence
P is union-closed (Lean 4: gated_family_union_closed). For any two union-closed families
A, P, the six pairwise union cases show immediately that B = A ∪ P ∪ (A ∨ P) is union-closed
(Lean 4: union_ext_is_union_closed); since P is disjoint from A (every P ∈ P meets V ′ \ U )
and nonempty, A ⊊ B.
The N = |U | coordinates in (11) vary independently: for each u ∈ U , either u /∈ S (Gr
choices of Tu ∈ H) or u ∈ S (1 choice Tu = E′ max). Thus |P| = (Gr +1)N , pu(P) = 1/(Gr +1) for
every u ∈ U , and for every gate element y = (u, (e, s)) ∈ U ×(E×[r]), y appears in pe(G)Gr states
with u /∈ S plus the single state (u ∈ S, Tu = E′ max), giving py(P) = (pe(G)Gr + 1)/(Gr + 1) ≤
(αGr + 1)/(Gr + 1).
Finally, fix any A ∈ A. For P = (S, T ) ∈ P, the union A ∪ P = (A ∪ S, T ) fixes (A ∪ S)u = 1
on every u ∈ A (leaving only Gr choices for Tu ∈ H, rather than Gr + 1), while coordinates
u /∈ A retain Gr + 1 choices. Therefore
⏐⏐{A ∪ P : P ∈ P} ⏐⏐ = G|A| r (Gr + 1)N −|A| = |P| ( Gr Gr + 1 )|A| ≤ |P| ( Gr Gr + 1 )M .
Summing over all A ∈ A gives |B \ P| ≤ |A| + |A| |P| (Gr/(Gr + 1))M = η(r, M )|P|. Since
|B| ≥ |P|, for every z ∈ V ′ we have
pz (B) = |{B ∈ B : z ∈ B}| |B| ≤ |{P ∈ P : z ∈ P }| + |B \ P| |P| ≤ pz (P) + η(r, M ),
establishing (12).
Theorem 2.4 (Exact L-Level Scaling Law). For every integer L ≥ 1, let Ψ(L) := inf{δ(w) :
w admissible on finite V, L(w) ≤ L}. Then
Ψ(L) = cUC
L . (13)
In particular:
5
```

---

## Page 6

```text
1. Unconditionally, 0.382885 L ≤ cUC L = Ψ(L) ≤ 1 2L for every L ≥ 1 (using [5]; and 3− √ 5 2L ≤
Ψ(L) ≤ 1 2L via [1, 2]).
2. Ψ(L) = 1 2L for some (equivalently every) L ≥ 1 if and only if Frankl’s union-closed sets
conjecture (cUC = 1 2 ) is true.
3. Sending L → ∞ gives an elementary constructive disproof of Gowers’s weighted union-set
conjecture (inf w δ(w) = 0, recovering and sharpening Wang [10]).
Proof. The lower bound Ψ(L) ≥ cUC/L is Theorem 2.2(1). For the matching upper bound, fix
L ≥ 1, any ε > 0, and any finite union-closed family G ⊆ 2E \ {∅} with |G| ≥ 2, E = ⋃ T ∈G T ,
and α := δ(G) (note that |G| = 1 gives δ(G) = 1 > 1 2 ≥ cUC, so cUC = inf |G|≥2 δ(G)). Set
τ := ε/2 > 0.
We construct by induction on j = 1, . . . , L a finite ground set Vj = B1 ⊔ · · · ⊔ Bj and a
strictly increasing chain of union-closed families A1 ⊊ · · · ⊊ Aj ⊆ 2Vj \ {∅} such that for every
1 ≤ i ≤ j and x ∈ Bi: (a) px(As) = 0 for s < i; (b) px(Ai) ≤ α + τ ; and (c) px(As) ≤ τ for
i < s ≤ j.
For j = 1, set V1 := B1 := E and A1 := G. For the inductive step from j − 1 to j, first
choose r ≥ 1 large enough that 1/(Gr + 1) ≤ τ /2 (possible since Gr = |G|r ≥ 2r). Next,
perform an M -fold simultaneous element cloning of (Vj−1; A1, . . . , Aj−1) onto U := Vj−1 × [M ],
replacing each set S ∈ As with S × [M ] (and each block Bi with Bi × [M ]). Cloning preserves
union-closure (Lean 4: cloned_family_union_closed), preserves strict inclusion, leaves |As|
and all coordinate frequencies px(As) completely unchanged, and ensures |S × [M ]| ≥ M for
every S ∈ Aj−1. By Bernoulli’s inequality (Lean 4: bernoulli_decay_nat),
( Gr
Gr +1
)M ≤ Gr Gr +M ,
and (Gr + 1)−|U | ≤ (Gr + 1)−M ; since r and |Aj−1| are fixed, choosing M suﬀiciently large forces
η(r, M ) ≤ τ /2. Applying Lemma 2.3 to the cloned Aj−1 on U produces Vj := U ⊔ Bj (with
Bj := U × E′) and Aj := B ⊋ Aj−1 satisfying pu(Aj ) ≤ 1 Gr +1 + η(r, M ) ≤ τ for all u ∈ U and
py(Aj ) ≤ αGr +1 Gr +1 + η(r, M ) ≤ α + τ for all y ∈ Bj (with py(As) = 0 for s < j).
At j = L, define the admissible weight w(A) := ∑L s=1 cs1A∈As with equal layer masses
cs := 1 L|As| > 0. By Proposition 2.1, w is admissible with L(w) = L distinct positive values and
total weight W (w) = ∑L s=1 cs|As| = 1. For any x ∈ Bi (1 ≤ i ≤ L),
px(w) =
L∑
s=1
1
L px(As) ≤ α + τ L + L − i L τ ≤ α L + τ < α L + ε.
Letting ε ↓ 0 and then α = δ(G) ↓ cUC gives Ψ(L) ≤ cUC/L, completing the proof.
2.1 Explicit Finite L = 2 Witnesses Beating 1 2 and 3−
√
5
2
To demonstrate that violations occur already at L = 2 with tiny explicit sets, consider the
streamlined singleton-seed specialization of Lemma 2.3 with B1 = [k], B2 = [k]×[r] (n = k(r+1)
elements), F2 := {B1}, and
F1 :=
{
(S, T ) ̸= (∅, ∅) : ∀ i ∈ S, {i} × [r] ⊆ T
}
∪
{
(B1, T ) : T ⊆ B2
}
.
Counting independent block states (each block i ∈ [k] has 2r + 1 gated states: 2r − 1 states with
Ti ̸= [r], Si = 0 and 2 states with Ti = [r], Si ∈ {0, 1}) plus the 2kr − 1 extra sets (B1, T ) with
T ̸= B2 yields exact closed-form integers:
|F1| = (2r +1)k +2kr −2, cx = (2r +1)k−1 +2kr −1, cy = (2r−1 +1)(2r +1)k−1 +2kr−1 −1, (14)
where cx (resp. cy) counts sets of F1 containing any fixed x ∈ B1 (resp. y ∈ B2). Setting
w(B1) := 1 + (cy − cx) and w(A) := 1 for A ∈ F1 \ {B1} (when cy > cx) equalizes every element
of V to the exact rational frequency δ(w) = cy/(|F1| + cy − cx).
6
```

---

## Page 7

```text
Figure 1: (a) Exact L-level scaling law Ψ(L) = cUC/L (Theorem 2.4), showing the uncon-
ditional band [ 3−
√
5
2L , 1 2L ] and exact rational cloned-gate upper bounds (k0 = 7) read directly
from data/verification_summary.json. (b) Concrete finite L = 2 singleton-seed witnesses
showing strict violation of Frankl’s 1 2 at n = 15 (δ(w) = 2386/4885) and of Boppana’s 3−
√
5
2 at
n = 190 (δ(w) ≈ 0.3810).
• Beating Frankl’s 1 2 at n = 15 (k = 5, r = 2): Here |F1| = 4,147, cx = 1,648, cy =
2,386, w(B1) = 739, W (w) = 4,885, and every one of the 15 elements has exact frequency
pz (w) = 2386 4885 ≈ 0.488434 < 1 2 (verified exhaustively across all 8,600,878 unordered set pairs
in Python and in Lean 4 as witness_n15_L2_beats_half).
• Beating Boppana’s 3−
√
5
2 at n = 190 (k = 38, r = 4): For r = 3, the asymptotic limit as
k → ∞ is 5 13 ≈ 0.384615 > cBop, whereas for r = 4 the limit drops to 9 25 = 0.3600 < cBop,
crossing below cBop for the first time at k = 38 (n = 190), where δ(w) ≈ 0.381021 <
3−
√
5
2 (certified via exact cleared quadratic inequality (3W − 2cy)2 > 5W 2 in Lean 4 as
witness_n190_L2_beats_boppana).
3 Large-Support Entropy–Boppana Barrier
Theorem 2.2(3) shows that achieving δ(w) ≤ ε forces R(w) ≥ exp(cUC/ε − 1) independently of
| supp(w)|. When | supp(w)| is large, Shannon entropy enforces a second, independent barrier
showing that R(w) must also grow polynomially in | supp(w)|.
Lemma 3.1 (Two-Variable Binary Entropy Chain-Rule Lower Bound [1, 9, 4, 2]). Let h(t) :=
−t log2 t − (1 − t) log2(1 − t) denote binary Shannon entropy, and let φ = 1+
√
5
2 . For all
x, y ∈ [0, 1],
h(xy) ≥ φ 2 ( x h(y) + y h(x) ) . (15)
Consequently, for any probability distribution P on 2V (not necessarily uniform) and i.i.d.
random subsets X, Y ∼ P , writing pi := Pr[i ∈ X] and δ(P ) := maxi∈V pi,
H(X ∪ Y ) ≥ φ
(
1 − δ(P )
)
H(X). (16)
Proof. Inequality (15) is established in [1, 9, 4, 2]. Identifying X, Y with indicator vectors in
{0, 1}n and setting x = 1 − pa, y = 1 − pb (so a + b − ab = 1 − xy and h(1 − xy) = h(xy)), the
7
```

---

## Page 8

```text
chain rule and conditioning-reduces-entropy [6] give
H(X ∪ Y ) =
n∑
i=1
H
(
(X ∪ Y )i | (X ∪ Y )<i
)
≥
n∑
i=1
H
(
(X ∪ Y )i | X<i, Y<i
)
=
n∑
i=1
Ea,b
[
h
(
(1 − pa)(1 − pb)
)]
≥
n∑
i=1
φ
2 · 2 Ea[1 − pa] Eb[h(pb)]
= φ
n∑
i=1
(1 − pi) H(Xi | X<i) ≥ φ
(
1 − δ(P )
)
H(X),
where pa := Pr[Xi = 1 | X<i = a] and we used independence of X<i and Y<i.
Theorem 3.2 (Large-Support Entropy–Boppana Barrier). Let w : 2V → R≥0 be any admissible
weight with support F := supp(w) and dynamic range R = wmax/wmin ≥ 1. If |F | > R, then
δ(w) ≥ 3 −
√
5
2 − log2 R φ ( log2 |F | − log2 R ) . (17)
Equivalently, setting ρ := log2 R/ log2 |F | ∈ [0, 1), we have δ(w) ≥ cBop − ρ φ(1−ρ) , which remains
strictly positive for all ρ < ρ∗ := cBopφ 1+cBopφ = 3− √ 5 2 ≈ 0.381966.
Proof. Let P (A) := w(A)/W (w) on F and let X, Y ∼ P be i.i.d. Since W (w) = ∑ B∈F w(B) ≥
|F |wmin and w(A) ≤ Rwmin for every A ∈ F , we have P (A) ≤ R/|F | for all A ∈ F . Therefore
H(X) =
∑
A∈F
P (A) log2
1
P (A) ≥ log2 |F | − log2 R > 0.
On the other hand, because w is admissible, F = supp(w) is union-closed (Proposition 2.1), so
supp(X ∪ Y ) ⊆ F , whence H(X ∪ Y ) ≤ log2 |F | ≤ H(X) + log2 R [6]. Combining this upper
bound with Lemma 3.1 gives
φ
(
1 − δ(w)
)
H(X) ≤ H(X ∪ Y ) ≤ H(X) + log2 R.
Dividing by φH(X) > 0 and using 1 − φ−1 = 3−
√
5
2 and H(X) ≥ log2 |F | − log2 R yields (17).
The identity ρ∗ = cBopφ 1+cBopφ = φ−1 φ = 3− √ 5 2 follows from φ2 = φ + 1.
Corollary 3.3 (Three Simultaneous Necessary Conditions for Counterexamples). Any admis-
sible weight w achieving δ(w) ≤ ε < 3−
√
5
2 must simultaneously satisfy:
1. L(w) ≥ ⌈cUC/ε⌉ (at least linear level complexity);
2. R(w) ≥ exp(cUC/ε − 1) (at least exponential dynamic range in 1/ε);
3. R(w) ≥ | supp(w)|γ(ε), where γ(ε) := φ(cBop−ε) 1+φ(cBop−ε) > 0 (polynomial dynamic range in
| supp(w)|).
4 Exact Power-Mean Phase Transition Across r ∈ [−∞, +∞]
Gowers’s admissibility inequality (3) uses the r = −∞ endpoint of the classical one-parameter
power-mean hierarchy [8]. For r ∈ [−∞, +∞] and u, v ≥ 0, define
Mr(u, v) :=



min{u, v}, r = −∞,( 1
2 (ur + vr) )1/r, r ∈ (−∞, 0) and u, v > 0 (0 if uv = 0),√uv, r = 0,( 1
2 (ur + vr) )1/r, r ∈ (0, +∞),
max{u, v}, r = +∞.
(18)
8
```

---

## Page 9

```text
Figure 2: (a) Unified (L, R) AM–GM barrier cUC/(L − (L − 1)R−1/(L−1)) for L = 2, 3, 5, 10 con-
verging monotonically to the level-free Choquet barrier cUC/(1+ln R) (Theorem 2.2). (b) Large-
support Entropy–Boppana barrier (Theorem 3.2) as a function of ρ = log2 R/ log2 | supp(w)|,
hitting zero at the exact golden exponent ρ∗ = 3−
√
5
2 .
Call a nonzero weight w : 2V → R≥0 with w(∅) = 0 r-admissible if w(A ∪ B) ≥ Mr(w(A), w(B))
for all A, B ⊆ V .
Theorem 4.1 (Complete Power-Mean Trichotomy and Discontinuous Jump at r = −∞).
Across all r ∈ [−∞, +∞], the class of r-admissible weights exhibits a sharp three-regime phase
transition:
1. Regime I (r = −∞, minimum): inf{δ(w) : w is (−∞)-admissible} = 0, achieved at
exact level rate Ψ(L) = cUC/L (Theorem 2.4; Wang [10]).
2. Regime II (r ∈ (−∞, 0], including harmonic r = −1 and geometric r = 0):
• Exact structural collapse: w is r-admissible if and only if F := supp(w) is union-closed
and w is monotone non-decreasing on F (A ⊆ B in F =⇒ w(A) ≤ w(B)), equivalently
w(A ∪ B) ≥ max{w(A), w(B)} for all A, B ∈ F .
• Unconditional entropy floor: Every r-admissible weight (r ∈ (−∞, 0]) satisfies H(X ∪
Y ) ≤ H(X) and hence unconditionally
δ(w) ≥ 3 −
√
5
2 ≈ 0.381966. (19)
3. Regime III (r ∈ (0, +∞], including arithmetic r = 1 and maximum r = +∞):
• Exact global monotonicity collapse: w is r-admissible if and only if w is globally mono-
tone non-decreasing on 2V (A ⊆ B ⊆ V =⇒ w(A) ≤ w(B)).
• Universal coordinate bound: Every r-admissible weight (r > 0) satisfies px(w) ≥ 1 2 for
every x ∈ V (strictly > 1 2 whenever w({x}) > 0).
Proof. Regime I is Theorem 2.4. For Regime II (r ∈ (−∞, 0]), note the strict betweenness
property of Mr: for all u, v > 0 with u ̸= v, min{u, v} < Mr(u, v) < max{u, v}, while Mr(u, v) =
0 if uv = 0 and Mr(u, v) > 0 if u, v > 0. If w is r-admissible, then A, B ∈ F =⇒ w(A), w(B) >
0 =⇒ w(A ∪ B) ≥ Mr(w(A), w(B)) > 0 =⇒ A ∪ B ∈ F , so F is union-closed. Moreover, if
A ⊆ B with A, B ∈ F , then A ∪ B = B, so w(B) ≥ Mr(w(A), w(B)); if w(B) < w(A) held,
strict betweenness would give Mr(w(A), w(B)) > w(B), a contradiction. Hence w(A) ≤ w(B).
Conversely, if F is union-closed and w is monotone on F, then A, B ∈ F =⇒ w(A ∪ B) ≥
9
```

---

## Page 10

```text
max{w(A), w(B)} ≥ Mr(w(A), w(B)), while if A /∈ F or B /∈ F then Mr(w(A), w(B)) = 0 ≤
w(A ∪ B) (Lean 4: regime_II_power_mean_collapse).
To prove (19), let P (A) := w(A)/W (w) on F and let X, Y ∼ P be i.i.d. with Q := Law(X ∪
Y ). If |F | = 1, then w is supported on a single nonempty set A, so δ(w) = 1 > 3−
√
5
2 .
Assume |F | ≥ 2, so H(X) > 0. Because F is union-closed, supp(Q) ⊆ F = supp(P ), so the
Kullback–Leibler divergence DKL(Q∥P ) ≥ 0 is finite [6]. Since w(A∪B) ≥ max{w(A), w(B)} ≥√
w(A)w(B) for all A, B ∈ F , we have P (A ∪ B) ≥
√
P (A)P (B) on F × F , whence
H(X ∪ Y ) = H(Q) ≤ H(Q) + DKL(Q∥P )
= EX,Y ∼P
[
log2
1
P (X ∪ Y )
]
≤ 1 2 H(X) + 1 2 H(Y ) = H(X). (20)
Combining H(X ∪ Y ) ≤ H(X) with Lemma 3.1 gives φ(1 − δ(w))H(X) ≤ H(X); dividing by
φH(X) > 0 yields δ(w) ≥ 1 − φ−1 = 3−
√
5
2 .
For Regime III (r ∈ (0, +∞]), observe that u > 0 =⇒ Mr(u, 0) = 2−1/ru > 0 (with
2−1/∞ := 1). Hence for any A ⊆ B ⊆ V with w(A) > 0, we have w(B) = w(A ∪ B) ≥
Mr(w(A), w(B)) > 0, so B ∈ F , and strict betweenness (or M∞ = max) forces w(A) ≤ w(B)
(Lean 4: regime_III_global_monotonicity). Conversely, global monotonicity implies w(A ∪
B) ≥ max{w(A), w(B)} ≥ Mr(w(A), w(B)). Finally, for any x ∈ V , partitioning 2V into the
2n−1 pairs (A, A ∪ {x}) with x /∈ A gives w(A) ≤ w(A ∪ {x}) termwise, whence 2 ∑ B∋x w(B) ≥
W (w), i.e. px(w) ≥ 1 2 (strict if w({x}) > 0 = w(∅); Lean 4: global_monotone_half_bound and
global_monotone_strict_half_bound).
Proposition 4.2 (Relaxed Geometric-Mean Weights Without Monotonicity Collapse). Let
γ ∈ (0, 1] and suppose w : 2V → R≥0 satisfies w(∅) = 0, W (w) > 0, and the γ-relaxed
geometric-mean inequality w(A ∪ B) ≥ γ
√
w(A)w(B) for all A, B ⊆ V . Unlike Theorem 4.1(2),
when γ < 1 this condition does not force monotonicity on supp(w) (since A ⊊ B allows
w(B) = γ2w(A) < w(A)). Nevertheless, (20) yields H(X ∪ Y ) ≤ H(X) + log2(1/γ), and hence
whenever H(X) > 0,
δ(w) ≥ 3 −
√
5
2 − log2(1/γ) φ H(X) . (21)
Proof. On supp(w)×supp(w), P (A∪B) ≥ γ
√
P (A)P (B) gives log2(1/P (A∪B)) ≤ 1 2 log2(1/P (A))+ 1
2 log2(1/P (B)) + log2(1/γ). Taking expectations in (20) yields H(X ∪ Y ) ≤ H(X) + log2(1/γ);
applying Lemma 3.1 and dividing by φH(X) > 0 gives (21).
5 Zero-Float Exact Rational Verification Suite
The pure standard-library Python script verify_weighted_union_closed.py (zero floating-
point arithmetic; all checks in fractions.Fraction and arbitrary-precision integers) certifies
every quantitative claim and writes data/verification_summary.json:
• Exact small ground-set optima Θ(1), Θ(2), Θ(3): Exhaustively enumerating all nonempty
union-closed families on n ∈ {1, 2, 3} (1, 6, and 60 families, respectively) and solving the
exact rational minimax linear program over all 3,058 nested chains of lengths 2 and 3 on
n = 3 (suﬀicient by Carathéodory’s theorem on the 3-coordinate minimax simplex) certifies
Θ(1) = 1, Θ(2) = 2 3 , and Θ(3) = 4 7 identically (every admissible weight on n ≤ 3 still
exceeds 1 2 ).
• Brute-force audit of the n = 15, L = 2 witness: Explicitly builds all 4,147 bitmask sets
of F1 (k = 5, r = 2), checks all 8,600,878 unordered pairwise unions A∪B ∈ F1 exhaustively,
and verifies that with w(B1) = 739 and w(A) = 1 on F1 \{B1}, every one of the 15 elements
achieves exact weighted frequency 2386 4885 < 1 2 .
10
```

---

## Page 11

```text
Figure 3: (a) Complete power-mean phase transition across r ∈ [−∞, +∞] (Theorem 4.1):
discontinuous jump from 0 at r = −∞ to ≥ 3−
√
5
2 throughout Regime II (r ∈ (−∞, 0]), and
universal px(w) ≥ 1 2 for all x ∈ V throughout Regime III (r > 0). (b) KL–Boppana lower bound
(21) for non-monotone γ-relaxed geometric-mean weights (Proposition 4.2).
Table 1: Zero-float certified L-level cloned-gate bounds (k0 = 7, α = 64/127, τ =
1/(200L)) versus the unconditional Boppana floor 3−
√
5
2L and Frankl-conditional target 1 2L (from
data/verification_summary.json; decimals are rounded down for lower bounds and up for
upper bounds so every printed decimal bound is strictly conservative).
Levels L Gate r Gr = 127r LB cBop/L (↓) Frankl 1/(2L) Exact UB UB (↑)
2 2 16,129 0.190983 0.250000 12927/50800 0.254469
3 2 16,129 0.127322 0.166667 4309/25400 0.169646
4 2 16,129 0.095491 0.125000 12927/101600 0.127235
5 2 16,129 0.076393 0.100000 12927/127000 0.101788
6 2 16,129 0.063661 0.083333 4309/50800 0.084823
7 2 16,129 0.054566 0.071429 12927/177800 0.072706
8 2 16,129 0.047745 0.062500 12927/203200 0.063618
9 2 16,129 0.042440 0.055556 4309/76200 0.056549
10 2 16,129 0.038196 0.050000 12927/254000 0.050894
• Concrete L = 2 witnesses and multi-level cloned-gate parameter audit (L =
2 . . . 10): Certifies the n = 190 (k = 38, r = 4) witness beating 3−
√
5
2 via exact quadratic
arithmetic (3W − 2cy)2 > 5W 2, verifies the exact rational gate sizes Gr = 127r and certified
upper bounds 64 127L + 1 200L < 1 2L + 1 100L for every L ∈ {2, . . . , 10} (Table 1; checking gate
parameters and exact Theorem 2.4 bounds without materializing the doubly-exponential
cloning factors Mj ), certifies the unified (L, R) denominator L − (L − 1)R−1/(L−1) < 1 +
ln R at exact rational power points via exact series lower bounds for ln R, and checks 25
Regime III monotone weights on 2[4].
6 Constructive Lean 4.36.0 Formalization and Axiom Audit
The standalone module WeightedUnionClosedCore.lean (581 lines, 28,423 bytes, SHA-256
prefix 4d223a6ffa3b) compiles cleanly under Lean 4.36.0 with -DwarningAsError=true and
lake build (2.2 s, zero Mathlib dependencies). The Lean module formalizes the abstract join-
semilattice and set-system definitions directly (JoinSemilattice, IsUnionClosed, IsAdmissible,
ClonedFamily, GatedFamily, UnionExt, and PowerMeanRel) together with all 23 public theo-
rems summarized in Table 2. An exhaustive #print axioms audit over all 23/23 public theo-
11
```

---

## Page 12

```text
Table 2: Selected kernel-verified theorems in WeightedUnionClosedCore.lean (Lean 4.36.0,
-DwarningAsError=true). All 23/23 public theorems depend solely on [propext,
Quot.sound] (zero Classical.choice, zero sorry).
Lean Theorem Identifier Mathematical Content Axioms
admissible_iff_superlevels_union_closed Admissibility ⇐⇒ all positive superlevels union-closed propext, Quot.sound
admissible_comp_monotone, layerSum_exact Monotone stability & pointwise Choquet layer-cake sum propext, Quot.sound
l_level_lower_bound Constructive L-level lower bound pW ≤ Lq · hitmax propext, Quot.sound
two_level_exact_range_bound Sharp L = 2 bound t2pW ≤ (2t2 − t1)q · hitmax propext, Quot.sound
cloned_family_union_closed M -fold element cloning preserves union-closure propext, Quot.sound
gated_family_union_closed Universal gated product P is union-closed Quot.sound
union_ext_is_union_closed A ∪ P ∪ (A ∨ P) is union-closed none
bernoulli_decay_nat Cleared Bernoulli decay (G + M )GM ≤ G(G + 1)M propext, Quot.sound
witness_n15_L2_beats_half Exact n = 15, L = 2 witness: 2 · 2386 < 4885 none
witness_n190_L2_beats_boppana Exact n = 190, L = 2 witness: 5W 2 < (3W − 2cy)2 none
regime_II_power_mean_collapse r ∈ (−∞, 0] ⇐⇒ union-closed support + monotone none
regime_III_global_monotonicity r > 0 =⇒ globally monotone on 2V none
global_monotone_half_bound, ..._strict_... Regime III universal px(w) ≥ 1/2 (strict if w({x}) > 0) propext, Quot.sound
rems confirms strictly constructive dependence on [propext, Quot.sound] only (9 theorems
use zero axioms at all; zero Classical.choice, zero sorry). Real-analytic Shannon entropy,
KL divergence, continuous AM–GM steps (Theorems 2.2(2)–(3) for general L ≥ 3, Theorem 3.2,
and (20)), the cardinality/frequency counting bounds of Lemma 2.3(2), and the combinatorial
derivation of (14) for n = 190 are proved in prose in Sections 2–4 (while Lean verifies the exact
closed-form integer witness inequalities of (14) directly).
7 Discussion and Open Problems
Our results map out the exact quantitative boundary between the failure of Gowers’s weighted
union-set conjecture at r = −∞ and its survival under bounded level complexity, bounded
dynamic range, or any finite power-mean strengthening r > −∞. Three sharp open problems
emerge naturally:
1. Monotone-on-support Frankl constant cmon (Regime II): Theorem 4.1(2) proves
3−
√
5
2 ≤ cmon ≤ cUC ≤ 1 2 , where cmon is the infimum of δ(w) over monotone non-decreasing
weights supported on union-closed families. Does cmon = cUC hold, or can a non-uniform
monotone weight on a union-closed family achieve δ(w) < 1 2 ?
2. Exact dynamic-range function Φ(R): Theorem 2.2(3) establishes Φ(R) ≥ cUC/(1+ln R),
while our cloned-gate construction requires doubly exponential R(L) as L → ∞. What is
the true asymptotic decay rate of Φ(R) as R → ∞?
3. Minimal ground-set violation n∗: We proved Θ(3) = 4 7 > 1 2 and exhibited an explicit
L = 2 violation on n = 15 elements (δ(w) = 2386/4885 < 1 2 ). Determining the exact
minimum n∗ ∈ {4, . . . , 15} for which Θ(n∗) < 1 2 remains an attractive finite extremal
problem.
References
[1] Ryan Alweiss, Brice Huang, and Mark Sellke. Improved lower bound for the union-closed
sets conjecture. arXiv preprint arXiv:2211.11731 [math.CO], 2022.
[2] Ravi B. Boppana. A useful inequality for the binary entropy function. arXiv preprint
arXiv:2301.09664 [math.CO], 2023.
[3] Henning Bruhn and Oliver Schaudt. The journey of the union-closed sets conjecture. Graphs
and Combinatorics, 31(6):2043–2074, 2015. doi:10.1007/s00373-014-1515-0.
12
```

---

## Page 13

```text
[4] Zachary Chase and Shachar Lovett. Approximate union closed conjecture. arXiv preprint
arXiv:2211.11689 [math.CO], 2022.
[5] Simone Costa and Ankan Sadhu. Beyond Liu’s 0.382709 threshold for the union-closed
sets conjecture. arXiv preprint arXiv:2610.02295 [math.CO], 2026.
[6] Thomas M. Cover and Joy A. Thomas. Elements of Information Theory. Wiley-Interscience,
2nd edition, 2006.
[7] Justin Gilmer. A constant lower bound for the union-closed sets conjecture. arXiv preprint
arXiv:2211.09055 [math.CO], 2022.
[8] G. H. Hardy, J. E. Littlewood, and G. Pólya. Inequalities. Cambridge University Press,
1934.
[9] Will Sawin. An improved lower bound for the union-closed set conjecture. arXiv preprint
arXiv:2211.11504 [math.CO], 2022.
[10] Yimeng Wang. The weighted union-set conjecture is false. arXiv preprint arXiv:2609.25101
[math.CO], 2026.
13
```
