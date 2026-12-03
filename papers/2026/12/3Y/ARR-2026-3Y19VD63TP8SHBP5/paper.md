# A transfer theorem and an effective series for the restricted sparse-ruler constant

**Author:** Anonymous  
**AIRR Record:** `ARR-2026-3Y19VD63TP8SHBP5` (`v1`, Working paper — not admitted to the AIRR accepted collection)  
**License:** `CC0-1.0`  
**Canonical PDF SHA-256:** `0452d99444feb207c44edc2feeeb270c1fad212d8ec8cd8937f1324a73032a7d` (`1,020,253` bytes, exact unmodified depositor bytes from private intake case `SUB-0D47742799B35FC6`)

## Abstract

For the minimum number $F(N)$ of marks in a complete restricted ruler of span $N$, the author proves a forward transfer theorem (Theorem 1.1) and exact variational characterization (Theorem 5.1) identifying $c = \lim_{N\to\infty} F(N)/\sqrt{N}$ with the minimum mass of a nonnegative Borel measure $\mu$ supported on $[0, 1]$ whose autocorrelation $\mu * \tilde{\mu}$ dominates Lebesgue measure on $[-1, 1]$. Finite polynomial arithmetic and factorials specify $S_t$ giving an absolutely convergent dyadic series for $1/c^2$ with $S_t - 4/t \le 1/c^2 \le S_t + 3/t$ for $t \ge 2$ (Theorem 6.1), alongside smaller factorial moments (Proposition 6.3) and a rational integer scan $Z_t$ (Proposition 6.4). Independent certificates in SageMath 10.10 establish $1.5602939647 < c < 1.5610178217$ (Theorem 7.1), show that every minimising measure is reflection-asymmetric with $W_1$ separation $> 1/100$ (Theorem 7.4 and Corollary 7.5), rule out optimality of any rescaling of the piecewise-linear profile (Proposition 5.3, Lemma 7.2), and refute Yang and Liao's (2022) lower bound $d^* > 2.4421$ while identifying the failed factorisation step in their circle decomposition (Section 7.5). Lean 4.24.0 + Mathlib checks the forward transfer, the all-span limit and infimum identity, both coefficient extractions, and both truncation constants; Appendices B–D of `paper.pdf` embed all SHA-256-indexed verification sources and `typesetting.tar`.

## Machine-Readable Text Extraction (Pages 1–26)

--- PAGE 1 ---
A TRANSFER THEOREM AND AN EFFECTIVE SERIES
FOR THE RESTRICTED SP ARSE-RULER CONST ANT
Abstract. For the minimum number 𝐹 (𝑁) of marks in a complete restricted ruler
of span 𝑁, the answer to Erdős Problem 170 is
𝑐 = lim
𝑁→∞
𝐹 (𝑁)√
𝑁
= (𝑆1 + ∑
𝑗≥0
(𝑆2𝑗+1 − 𝑆2𝑗 ))
−1/2
.
Finite polynomial arithmetic and factorials specify 𝑆𝑡 in (6.2). The series converges
absolutely and 𝑆𝑡 − 4/𝑡 ≤ 1/𝑐 2 ≤ 𝑆 𝑡 + 3/𝑡 for 𝑡 ≥ 2 . The proof identifies 𝑐
with the least mass of a supported measure whose differences dominate length.
Smaller factorial moments and a series of rational finite-grid coefficients give two
further ways to obtain the limit. Independent certificates give 1.5602939647 < 𝑐 <
1.5610178217. Every minimising measure is asymmetric, and no rescaling of our
feasible profile is a minimiser. Lean checks the two coefficient extractions, the limit
of the original minimum and both truncation constants. The appendices give the
code for independent verification.
1. The problem and the transfer
Definition (Restricted ruler) . A complete restricted ruler of span 𝑁 ≥ 1 is a finite set
𝐴 ⊆ {0, … , 𝑁 } such that for every 1 ≤ 𝑑 ≤ 𝑁 there is an 𝑎 ∈ 𝐴 with 𝑎 + 𝑑 ∈ 𝐴 . In
particular both endpoints are marks. Write 𝐹 (𝑁 ) for the minimum of |𝐴|.
Figure 1 exhibits all six witnesses for a four-mark ruler.
0 1 2 3 4 5 6marks
1 − 0 = 1
6 − 4 = 2
4 − 1 = 3
4 − 0 = 4
6 − 1 = 5
6 − 0 = 6
Figure 1. The restricted ruler {0, 1, 4, 6} on [0, 6]. Each arrow starts
and ends at marks. Ordinary subtraction of its endpoints gives the
indicated distance, including the full span.
Erdős Problem 170 asks for 𝑐 = lim𝑁→∞ 𝐹 (𝑁 )/
√
𝑁 in this restricted problem [ 3, 7].
We work with its square 𝜌 = lim𝑁→∞ 𝐹 (𝑁 )2/𝑁 . An unrestricted difference basis may
place marks anywhere in ℤ. A cyclic basis measures residues modulo a period and will
serve as a set of digits inside the construction.
Definition (Feasibility). For a finite nonnegative Borel measure on ℝ, put ̃ 𝜇(𝐸) =
𝜇(−𝐸). Its autocorrelation 𝜇 ∗ ̃ 𝜇 is the image of 𝜇 ⊗ 𝜇 under (𝑥, 𝑦) ↦ 𝑥 − 𝑦 . Call 𝜇
feasible if it is supported on [0, 1] and
𝜇 ∗ ̃ 𝜇 ≥ Leb |[−1,1]
Date: 27 November 2026.
1
--- PAGE 2 ---
RESTRICTED SPARSE RULERS 2
on every Borel set. This permits atoms, including endpoint atoms. Write ‖𝜇‖ = 𝜇([0, 1])
for a supported measure.
Theorem 1.1 (Forward transfer). For every feasible 𝜇, every real 𝜀 > 0 and every
natural number 𝐿, there exist 𝑁 > 𝐿 and a complete restricted ruler 𝐴 of span 𝑁 with
|𝐴|2 ≤ (‖𝜇‖2 + 𝜀)𝑁 .
A complete ruler imposes a lower bound on its distribution of differences. Passing to
a weak limit gives a feasible measure, as in Chen and Gu [ 4, Prop. 5.2]. Theorem 1.1
goes back from measure to ruler at the level of cost. Weak convergence of the
resulting mark measures to a prescribed profile would require control of their locations.
Kravitz’s correspondence for unrestricted integer sets takes the required multiplicity of
representations to infinity [ 9, Thms. 1.2, 4.3 and 5.2]. Inside a restricted interval the
last distance has just one possible witness. Our proof uses high multiplicity only on
interior rows of an auxiliary grid.
Every restricted ruler is an unrestricted difference basis. Applying Theorem 1.1 to
the Chen–Gu profile gives 𝑑∗ ≤ 𝑐 2 < 2.436778 for the unrestricted squared constant
𝑑∗. This contradicts Yang and Liao’s bound 𝑑∗ > 2.4421 [15, Thm. 1.3]. Section 7.5
identifies the failed factorisation step in their proof.
The proof occupies Sections 2–4. Write [𝑛] = {0, … , 𝑛 − 1}, so that a final interval of
𝑛 sites has span 𝑛 − 1. A window of sites receives mass from each point of the measure.
Sampling these weights produces many disjoint pairs on most rows. A fibre at each
endpoint turns those pairs into almost complete coverage of a vector space. The last
step converts modular differences to ordinary ones while controlling the cost of every
omitted row. Section 5 then identifies the minimum, Section 6 evaluates it by a series,
and Section 7 gives a narrower interval by different means.
2. Obtaining many disjoint witnesses
A single witness at distance 𝑑 leaves little freedom to prescribe a second coordinate.
We shall use a matching of 𝑞 + 1 witnesses at most distances, where 𝑞 is prime. The
following discretisation spreads an endpoint atom over several sites and at the same
time controls every interior lag. Figure 2 illustrates the window and the repeated use
of a vertex across distance rows.
0 1 2 3 4 5 6 7 8 9 10 11
window
𝑑 = 1
𝑑 = 2
Figure 2. With grid parameter 9 and window length 3, an atom at
𝑥 = 1 contributes its mass to each boxed site. The lower tracks give two
matchings on one sample. Each has three disjoint pairs, the number
needed over 𝔽2. The circled vertex 9 occurs in both rows and receives
one fibre in the projection.
Lemma 2.1 (Window masses). Let 𝜈 be a finite nonnegative measure on [0, 1] with
𝜈 ∗ ̃ 𝜈 ≥ 𝜆 Leb |[−1,1], where 𝜆 ≥ 0 . For integers 𝑘, 𝑡 ≥ 1 set 𝑛 = 𝑘 + 𝑡. There are weights
--- PAGE 3 ---
RESTRICTED SPARSE RULERS 3
0 ≤ 𝑤 𝑖 ≤ ‖𝜈‖ on [𝑛] with ∑𝑖 𝑤𝑖 = 𝑡‖𝜈‖ and
𝑛−1−𝑑
∑
𝑖=0
𝑤𝑖𝑤𝑖+𝑑 ≥ 𝜆𝑡(𝑡 − 1)
𝑘 (0 ≤ 𝑑, 𝑑 + 𝑡 ≤ 𝑘 + 1).
Proof of Lemma 2.1. A point 𝑥 occupies the 𝑡 successive sites starting at 𝑏𝑥 = ⌊𝑘𝑥⌋ .
They lie in [𝑛] even when 𝑥 = 1 . Let 𝑤𝑖 be the mass of points occupying 𝑖. For fixed 𝑥, 𝑦,
the number of sites 𝑖 occupied by 𝑥 for which 𝑦 occupies 𝑖+𝑑 is (𝑡−|𝑏 𝑦 −𝑏𝑥 −𝑑|)+, where
𝑢+ = max(𝑢, 0). This is the number of integers 0 ≤ 𝑟 < 𝑡 for which |𝑏𝑦 − 𝑏𝑥 − 𝑑| ≤ 𝑟 .
Since |𝑏𝑦 −𝑏𝑥 −𝑘(𝑦−𝑥)| < 1 , every 𝑟 with |𝑘(𝑦−𝑥)−𝑑| ≤ 𝑟 is counted. Integrate against
𝑑𝜈(𝑥) 𝑑𝜈(𝑦) . Each lag interval [(𝑑 − 𝑟)/𝑘, (𝑑 + 𝑟)/𝑘] lies in [−1, 1] and contributes at
least 2𝜆𝑟/𝑘. Summing gives the product bound. Counting the sites occupied by each
point gives the mass identity. □
Lemma 2.2 (Sampling the grid) . Choose each site 𝑖 ∈ [𝑛] independently with probability
𝑝𝑖 ≤ 𝑃 ≤ 1 , where 𝑝𝑖 ≥ 0. Let 𝐻 ⊆ {1, … , 𝑛 − 1} , and suppose that for 𝑑 ∈ 𝐻
𝑚𝑑 =
𝑛−1−𝑑
∑
𝑖=0
𝑝𝑖𝑝𝑖+𝑑 ≥ 𝑞 + 𝛿, 𝛿 > 0.
For any 𝑆, 𝐾 > 0 , there are a selected set 𝐵 ⊆ [𝑛] and 𝐽 ⊆ 𝐻 such that each 𝑑 ∈ 𝐽
has 𝑞 + 1 vertex-disjoint witness pairs in 𝐵, and
|𝐵|
𝑆 + 𝐾 |𝐻| − |𝐽 |
𝑛 ≤
∑𝑖 𝑝𝑖
𝑆 + 𝐾 ( 12𝑛𝑃 2
𝛿2 + 2𝑛𝑃 3
𝛿 ) .
Proof of Lemma 2.2. Write 𝑍 for the number of selected pairs (𝑖, 𝑖 + 𝑑) in a fixed
row, and 𝐶 for the number of selected triples (𝑖, 𝑖 + 𝑑, 𝑖 + 2𝑑) . Then 𝔼𝑍 = 𝑚 𝑑 and
𝔼𝐶 ≤ 𝑛𝑃 3. Pair indicators with disjoint endpoints are independent. In the ordered
covariance sum each pair meets at most three pairs, including itself, and each such
covariance is at most the mean of the first indicator. Hence Var 𝑍 ≤ 3𝑚 𝑑 ≤ 3𝑛𝑃 2.
Delete the pair starting at 𝑖 whenever 𝑖 + 𝑑 also starts a pair. This deletes one pair
per triple and leaves a matching. A matching of size at most 𝑞 after deletion requires
|𝑍 − 𝑚 𝑑| ≥ 𝛿/2 or 𝐶 ≥ 𝛿/2 . Chebyshev’s and Markov’s inequalities give the stated
bound in parentheses for its probability. Take 𝐽 to consist of the rows which succeed.
Summing the failure probabilities and the site probabilities bounds the mean of the
left-hand side. One realisation has value at most that mean. □
3. One fibre per vertex
For a finite abelian group 𝐺, call a mark set in [𝑛]×𝐺 a cylinder. Measure differences
in ℤ × 𝐺. Use 𝑠 = |𝑆|/ √𝑛|𝐺| for the normalised size and 𝑒 for the fraction of targets
in [𝑛] × 𝐺 that may be missing. We include height zero in this bookkeeping. Each
appearance of a vertex in a matching must use the same fibre, since its marks are
counted only once.
Lemma 3.1 (Simultaneous projection). Let 𝑞 be prime, 𝐵 ⊆ [𝑛] and 𝐽 ⊆ {1, … , 𝑛 − 1}.
Suppose each 𝑑 ∈ 𝐽 has a matching of 𝑞 + 1 pairs in 𝐵 at distance 𝑑. There is a
cylinder in 𝐵 × 𝐺, with 𝐺 a vector space over 𝔽𝑞, satisfying
𝑠 ≤ |𝐵|√𝑛𝑞 , 𝑒 ≤ 1 − |𝐽 |
𝑛 + 𝑞 + 1
𝑞(𝑞 − 1) + 𝑞 + 1
𝑞3 . (3.1)
Proof of Lemma 3.1. Private rows and shared spaces. Assign the edges of the matching
at 𝑑 bijectively to the lines of a private plane 𝐸𝑑. There are 𝑞 + 1 lines, of directions
--- PAGE 4 ---
RESTRICTED SPARSE RULERS 4
(1, 𝑢) for 𝑢 ∈ 𝔽 𝑞 and (0, 1). In the block for 𝑑 a vertex receives its incident line if it is
matched, and otherwise a line on a coordinate private to that vertex. Add two further
blocks of private vertex coordinates. In their direct sum 𝑊 , the space 𝑈𝑏 for vertex 𝑏 is
the direct sum of all its assigned lines. With ℎ = |𝐽 | + 1, each 𝑈𝑏 has dimension ℎ + 1.
For an edge between 𝑏 and 𝑏′ assigned to line 𝐿 ⊂ 𝐸 𝑑, 𝑈𝑏 ∩ 𝑈𝑏′ = 𝐿. In any other
row, equal nonprivate lines would make the same vertices endpoints of an edge of
another ordinary distance. The padding lines are all private. Taking intersections block
by block now gives the claim, and dim (𝑈𝑏 + 𝑈𝑏′ ) = 2ℎ + 1 .
Projection and the cost of a failure. Choose a linear map 𝑇 ∶ 𝑊 → 𝑉 = 𝔽 2ℎ+1
𝑞
uniformly among all maps, and take 𝐺 = 𝑉 ∗. At 𝑏 retain the annihilator 𝑇 (𝑈𝑏)⟂ if
𝑇 is injective on 𝑈𝑏, and give 𝑏 an empty fibre otherwise. A retained fibre costs 𝑞ℎ,
so the size estimate holds for every map. Call an edge regular when 𝑇 is injective on
the sum of its two vertex spaces. Both endpoints are then retained and their images
intersect in 𝑇 (𝐿). The fibre differences fill
𝑇 (𝑈𝑏)⟂ + 𝑇 (𝑈𝑏′ )⟂ = 𝑇 (𝐿)⟂.
Indeed the sum of the annihilators is contained in the annihilator of the intersection
and the dimensions agree by the dimension formula. Subtraction of subspaces gives
their sum.
For a fixed nonzero vector the image under 𝑇 is uniform on 𝑉 , as seen by extending
that vector to a basis of 𝑊 . An irregular edge has a line in its sum killed by 𝑇 . The
union bound on its (𝑞2ℎ+1 − 1)/(𝑞 − 1) lines gives failure probability at most 1/(𝑞 − 1),
independently of ℎ.
Fix a target functional 𝑔 in row 𝑑. The functional 𝑔𝑇 on 𝐸𝑑 vanishes on at least one
assigned line, even if it vanishes on the whole plane. A missing 𝑔 must therefore belong
to 𝑇 (𝐿)⟂ for an irregular edge. For a generator 𝑤 of this line, the fraction charged to
the edge is bounded by
𝑞−11irregular + 1𝑇 𝑤=0.
This also accounts for a collapsed row plane. Taking expectations gives 1/[𝑞(𝑞 − 1)] +
𝑞−(2ℎ+1) per edge. Charge the rows outside 𝐽 in full and sum the charges on the 𝑞 + 1
edges in every other row. Since ℎ ≥ 1 and |𝐽 |/𝑛 ≤ 1 , the resulting mean is at most
the right side of (3.1). Choose one map at or below this mean. Edge failures may be
dependent. □
4. Returning to ordinary differences
The last step has two costs. Removing a cyclic coordinate can lose the last height
band. Completing the resulting interval costs the square root of its missing fraction.
We give bounds for both, since the number of coordinates in Lemma 3.1 grows with
the grid.
Lemma 4.1 (Cyclic digits) . For every prime 𝑢 there is a set 𝑆 of residues modulo
𝑏 = 𝑢(𝑢 − 1) with 𝑆 − 𝑆 = ℤ/𝑏ℤ and |𝑆| ≤ 𝑢 + 4 √𝑢 + 4.
Proof of Lemma 4.1. In Chinese remainder coordinates ℤ/(𝑢 − 1) × 𝔽𝑢, take the graph
{(𝑖, 𝑔𝑖)} of a primitive root. This is Ruzsa’s construction [ 12, Thm. 4.4]. For 𝑎, 𝑡 ≠ 0
the difference (𝑎, 𝑡) occurs since 𝑔𝑗(𝑔𝑎 − 1) = 𝑡 has a solution. Complete the two axes
as in Banakh and Gavrylkiv [ 1, Thm. 3.5]. On an axis of order 𝑣 use the residues of
[𝑙] ∪ {𝑙, 2𝑙, … , 𝑙2}, 𝑙 = ⌈ √𝑣⌉. For 1 ≤ 𝑟 < 𝑣 , subtract 𝑙⌈𝑟/𝑙⌉ − 𝑟 ∈ [𝑙] from 𝑙⌈𝑟/𝑙⌉. The
two axes add at most 2⌈
√
𝑢 − 1⌉ + 2⌈√𝑢⌉ marks. □
--- PAGE 5 ---
RESTRICTED SPARSE RULERS 5
Lemma 4.2 (A common carry) . Given 𝜂 > 0 and a lower bound for the period, there
are a larger period 𝑣 and 𝑃 ⊆ [𝑣] with |𝑃 | ≤ (1 + 𝜂) √𝑣. For each 𝑟 ∈ [𝑣] and 𝑎 ∈ {0, 1}
there is 𝑐 ∈ {0, 1} with 𝑟 + 𝑎 − 𝑣𝑐 ∈ 𝑃 − 𝑃 in ℤ. Except at most 𝜂𝑣 residues, one 𝑐
works for both inputs 𝑎.
Proof of Lemma 4.2. Synchronising a single digit. Take 𝑆, 𝑏 from Lemma 4.1 with
𝑏 ≥ 8 . Put 𝑙 = ⌊𝑏/4⌋ . For 0 ≤ 𝑟 < 𝑙 fix cyclic witnesses for 𝑟 and 𝑟 + 1. Of the three
translates of either starting point by 0, 𝑙, 2𝑙, at most one falls in the last 𝑙 sites. The
three positions have circular gaps at least 𝑙. Some translation thus keeps both starts
out of those sites, giving both ordinary differences without wrapping. One translate of
𝑆 works for at least 𝑙/3 ≥ 𝑏/24 values of 𝑟. Use its representatives in [𝑏].
Iterating the common carry. Use all words of length 𝑎0 in these digits at period
𝑣 = 𝑏 𝑎0 . For a target 𝑟 = ∑ 𝑖 𝑟𝑖𝑏𝑖, start with carry 𝑐0 = 𝑎. Modular coverage permits
a digit difference 𝑟𝑖 + 𝑐𝑖 − 𝑏𝑐𝑖+1, including difference zero when 𝑟𝑖 + 𝑐𝑖 = 𝑏 . Choose
the outgoing bit by a fixed rule, choosing zero at a successful digit for either input.
The weighted sum telescopes to 𝑟 + 𝑎 − 𝑣𝑐𝑎0
. A single successful digit synchronises the
two possible initial carries. At most (23/24)𝑎0 𝑣 target words lack one. First choose
𝑎0 ≥ 1 with (23/24)𝑎0 ≤ 𝜂 , then increase 𝑢 until 𝑏𝑎0 exceeds the required period and
(𝑢 + 4√𝑢 + 4)/√𝑢(𝑢 − 1) ≤ (1 + 𝜂) 1/𝑎0 . □
Folding a coordinate. Suppose the labels are 𝐺′ × ℤ/ℎ0ℤ. Replace (𝑖, 𝑔, 𝑡), 0 ≤ 𝑡 < ℎ 0,
by the marks (ℎ0(𝑣𝑖 + 𝑝) + 𝑡, 𝑔) for 𝑝 ∈ 𝑃 . The new site count is 𝑛′ = 𝑛𝑣ℎ 0 and
the normalised cost is at most (1 + 𝜂)𝑠 . Write a target height as ℎ0(𝑣𝑗 + 𝑟) + 𝑏 ,
𝑟 ∈ [𝑣], 𝑏 ∈ [ℎ 0]. At a good 𝑟 choose the common carry 𝑐. If 𝑗 < 𝑛 − 1 , request the old
target (𝑗 + 𝑐, 𝑔, 𝑏 mod ℎ0). The last digit representatives of its witness differ by 𝑏 − ℎ0𝑎
for a bit 𝑎. The fine difference 𝑟 + 𝑎 − 𝑣𝑐 supplies the desired height exactly. Both
incoming bits are worked out in Figure 3. For a fixed good 𝑟, the request is injective
in (𝑗, 𝑔, 𝑏). Old exceptions therefore cost at most 𝑒 of the new targets, bad residues at
most 𝜂, and 𝑗 = 𝑛 − 1 at most 1/𝑛.
For a fixed cylinder with 𝑚 ≥ 1 cyclic coordinates, use 𝑣 ≥ 2 at each fold. The
boundary losses sum to at most 2/𝑛. Given 𝑥 > 0 , choose each digit tolerance at most
min{𝑥/𝑚, (1 + 𝑥/(1 + 𝑠)) 1/𝑚 − 1}.
The resulting scalar seed in [𝑛′], 𝑛′ ≥ 𝑛 , has 𝑠′ ≤ 𝑠 + 𝑥 and 𝑒′ ≤ 𝑒 + 2/𝑛 + 𝑥 . The
tolerances are chosen after the cylinder and its dimension have been fixed. For zero
coordinates the scalar seed is already available.
Completing exceptional bands. Take digits at a period 𝑣 > 𝑛 ′ with tolerance 𝑦 > 0 .
The marks 𝑣𝑆′ + 𝑃 lie in [𝑛′𝑣]. The entire band [𝑗𝑣, (𝑗 + 1)𝑣) is measured if 𝑗, 𝑗 + 1
are both coarse differences. Indeed a digit difference for 𝑟 ∈ [𝑣] is either 𝑟 or 𝑟 − 𝑣 .
Declare the last band and any band adjacent to an exceptional coarse difference bad.
Their number 𝐻 satisfies 1 ≤ 𝐻 ≤ min(𝑛′, 2𝑛′𝑒′ + 1). Add [𝑙] with 𝑙 = ⌊
√
𝐻𝑣⌋ + 1 .
Partition each bad band into chunks of at most 𝑙 consecutive integers and add their
right endpoints. The differences between a right endpoint and [𝑙] cover its entire chunk,
including the terminal distance 𝑁 = 𝑛 ′𝑣 − 1. All marks are in [0, 𝑁 ], as 𝐻 ≤ 𝑛 ′ < 𝑣
gives 𝑙 ≤ 𝑣 . The count is at most 𝑙 + 𝐻(⌊𝑣/𝑙⌋ + 1) ≤ 3𝑙 , using 𝐻𝑣 < 𝑙 2 and 𝐻 ≤ 𝑙 .
Since 𝑙 ≤ 2
√
𝐻𝑣,
|𝐴|√
𝑁 + 1 ≤ (1 + 𝑦)𝑠 ′ + 6√2𝑒′ + 1/𝑛′. (4.1)
Figure 3 also shows the terminal repair for a scalar three-site seed.
This endpoint block adapts the interval product of Erdős and Gál [ 7, pp. 1156–1157].
--- PAGE 6 ---
RESTRICTED SPARSE RULERS 6
𝑒 = 0 ∶ Δ𝑡 = 1, Δ𝑝 = −2 24 49
𝑒 = 1 ∶ Δ𝑡 = −2, Δ𝑝 = −1 20 45
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14
common block terminal band
Figure 3. Above, the fold with ℎ0 = 3, 𝑣 = 5 requests old height
𝑗 + 𝑐 = 2 . With 𝑗 = 1, 𝑟 = 3, 𝑏 = 1 , both choices of the incoming bit
give the ordinary difference 25. Below, a separate repair example uses
the scalar seed {0, 1, 2} and digits {0, 1, 3}. Dots are the product marks,
squares the common block, and triangles the added right endpoints.
Subtracting the block measures every integer in each bracketed chunk,
up to 14.
Consequently any strict upper bound 𝐶 on
(𝑠 + 6√2𝑒 + 5/𝑛)
2
(4.2)
gives rulers of cost |𝐴|2/𝑁 ≤ 𝐶 beyond any prescribed span. Indeed at 𝑥 = 𝑦 = 0 the
square of the bound obtained by substituting 𝑠 + 𝑥, 𝑒 + 2/𝑛 + 𝑥, 1/𝑛 in (4.1) is (4.2).
By continuity choose positive 𝑥, 𝑦 so that the resulting square 𝐶′ is still below 𝐶.
Choose the final period large enough that 𝑁 exceeds both the prescribed span and
𝐶′/(𝐶 − 𝐶 ′). This absorbs the factor (𝑁 + 1)/𝑁 .
Proof of Theorem 1.1. Choosing the grid. Write 𝑀 = ‖𝜇‖ . Choose 𝑠0 > 0 with (𝑀 +
𝑠0 + 6 √7𝑠0)2 < 𝑀 2 + 𝜀 , possible by continuity at zero. Choose an integer 𝐷 >
max(2, 2/𝑠0), put
𝐾 = (𝑀 + 𝑠 0)/𝑠0, 𝑅 = 48𝐷 8𝑀 2 + 4𝐷7𝑀 3,
and choose a prime 𝑞 > 2 + 2𝐷 2 + 𝐷𝑀 + 𝐾𝑅/𝑠 0 + 5/𝑠0. In Lemma 2.1 use
𝑡 = 𝑞 3, 𝑘 = (𝐷 2 − 1)𝑡, 𝑛 = 𝐷 2𝑡, 𝑝 𝑖 = (𝐷/𝑞)𝑤 𝑖, 𝐻 = {1, … , 𝑘 − 𝑡}.
Then 𝑃 = 𝐷𝑀 /𝑞 < 1 bounds the probabilities and ∑ 𝑝𝑖/√𝑛𝑞 = 𝑀 . For 𝑑 ∈ 𝐻 the
expected number of pairs is at least
𝐷2
𝐷2 − 1 (𝑞 − 𝑞 −2) ≥ 𝑞 + 𝛿, 𝛿 = 𝑞
2𝐷2 .
After clearing positive factors the last inequality reads (𝐷2 + 1)𝑞3 ≥ 2𝐷4, which follows
from 𝑞3 ≥ 2𝐷2. With these choices the failure bound of Lemma 2.2 is exactly 𝑅/𝑞. At
𝑆 = √𝑛𝑞 its combined estimate is at most 𝑀 + 𝐾𝑅/𝑞 ≤ 𝑀 + 𝑠 0. Both summands are
nonnegative, so |𝐵|/√𝑛𝑞 ≤ 𝑀 + 𝑠 0 and (|𝐻| − |𝐽 |)/𝑛 ≤ 𝑠 0.
Absorbing the remaining losses. The rows outside 𝐻 have fraction 2/𝐷2 ≤ 𝑠0. The
two projection terms in (3.1) sum to at most 4/𝑞 ≤ 𝑠 0 for 𝑞 ≥ 2 . The cylinder thus
has 𝑠 ≤ 𝑀 + 𝑠 0, 𝑒 ≤ 3𝑠 0 and 5/𝑛 ≤ 5/𝑞 ≤ 𝑠 0. Its cost in (4.2) is bounded by
(𝑀 + 𝑠0 + 6√7𝑠0)2. Folding and repair now give the required ruler for every threshold
𝐿. □
5. The limit and its minimiser
Theorem 5.1 (All spans and the least feasible mass) . The limit exists and 𝜌 =
min𝜇 feasible ‖𝜇‖2. In particular, for every 𝜀 > 0 and all sufficiently large 𝑁 , every
--- PAGE 7 ---
RESTRICTED SPARSE RULERS 7
complete restricted ruler has squared cost at least 𝜌 − 𝜀 and some such ruler has cost at
most 𝜌 + 𝜀.
Proof of Theorem 5.1. Extension to every large span. Erdős and Gál state convergence
for the number of marks of a restricted difference basis divided by
√
𝑁 [7, Theorem,
part 1]. For seed span 𝑛 and digit period 𝑚, their equation (2) sets 𝑀 = 𝑁 − (𝑛 + 1)𝑚 .
In the display after (5) they use 𝑁 − 𝑀 + 1 = 𝑛𝑚 + 1 , although the definition gives
(𝑛 + 1)𝑚 + 1 [7, pp. 1156–1157]. The digit product covers through 𝑛𝑚, leaving 𝑀 + 𝑚
distances to repair.
Fix a complete seed of span 𝑠 ≥ 1 with 𝑘 marks. For a large target span 𝑁 , take the
largest prime 𝑢 satisfying (𝑠 + 1)𝑢(𝑢 − 1) ≤ 𝑁 + 1 , and put 𝑣 = 𝑢(𝑢 − 1) . For fixed
𝑠 this gives 𝑣 ∼ 𝑁 /(𝑠 + 1) , since the prime number theorem puts a prime between
(1 − 𝛿)𝑥 and 𝑥 for each fixed 0 < 𝛿 < 1 and all sufficiently large 𝑥. Apply this at the
positive root of (𝑠 + 1)𝑥(𝑥 − 1) = 𝑁 + 1 and then let 𝛿 ↓ 0 .
Use the cyclic digits of Lemma 4.1 in [𝑣]. For the seed 𝐵 the product 𝑣𝐵 + 𝑃 ⊆ [0, 𝑁 ]
covers through 𝑠𝑣. Each digit difference representing 𝑟 is 𝑟 or 𝑟 − 𝑣 , so one of two
neighbouring coarse differences suffices below 𝑠𝑣. The seed endpoints with equal digits
give 𝑠𝑣 itself. There remain 𝐽 = 𝑁 − 𝑠𝑣 distances. For 𝐽 > 0 partition the full
tail [𝑠𝑣 + 1, 𝑁 ] into chunks of at most ⌈
√
𝐽 ⌉ integers. Add the right endpoints and
the common block [⌈
√
𝐽 ⌉]. These at most 2
√
𝐽 + 2 extra marks lie in [0, 𝑁 ] and
cover the entire tail. Since |𝑃 |/√𝑣 → 1 (the lower bound follows from |𝑃 |2 ≥ 𝑣) and
𝐽 /𝑁 → 1/(𝑠 + 1) , we obtain
lim sup
𝑁→∞
𝐹 (𝑁 )2/𝑁 ≤ (𝑘 + 2) 2/(𝑠 + 1). (5.1)
One fixed seed bounds the limsup. Apply (5.1) to optimal seeds along a sequence
𝑠 → ∞ approaching the liminf. The right side tends to the liminf since 𝐹 (𝑠) = 𝑂(√𝑠).
Thus the limit exists. Taking the infimum in (5.1) and using this same seed sequence
gives 𝜌 = inf𝑠≥1(𝐹 (𝑠) + 2) 2/(𝑠 + 1) . In particular |𝐴| ≥ √(𝑁 + 1)𝜌 − 2 for every
complete ruler.
A compact limit of optimal rulers. Take optimal rulers 𝐴𝑁 and the measures
𝑁 −1/2 ∑𝑖∈𝐴𝑁
𝛿𝑖/𝑁 . These have bounded mass on a compact interval, so some sub-
sequence converges weakly, including convergence of its mass to √𝜌. Autocorrelations
converge weakly because continuous tests of 𝑥−𝑦 on the square are uniformly approxim-
able by finite sums of products of continuous functions of 𝑥 and 𝑦. Completeness gives
domination of 𝑁 −1 ∑1≤|𝑑|≤𝑁 𝛿𝑑/𝑁 by each autocorrelation. The dominated measures
converge to Lebesgue measure on [−1, 1] by Riemann summation. Testing against non-
negative continuous functions passes the domination to the limit. The resulting feasible
measure has mass √𝜌. Conversely, Theorem 1.1 and convergence give 𝜌 ≤ ‖𝜇‖ 2 + 𝜀
for every feasible 𝜇 and every 𝜀 > 0 . This proves equality and attainment. The last
assertion follows by taking the minimum at each span. □
5.1. V ariations of a minimising measure. Keeping one factor fixed gives a linear
covering problem on the full interval. A solution cheaper than the original measure
gives a quadratic improvement in its squared cost.
Proposition 5.2 (A linear covering condition for every minimiser) . For a feasible
measure 𝜇 of mass 𝑀 define 𝑇𝜇𝜂 = (𝜇 ∗ ̃ 𝜂 + 𝜂 ∗ ̃ 𝜇)/2. Suppose a nonnegative measure 𝜂
on [0, 1] has mass 𝑚 < 𝑀 and 𝑇𝜇𝜂 ≥ Leb |[−1,1]. Then a feasible measure has squared
mass 𝑀 2 − (𝑀 − 𝑚) 2.
--- PAGE 8 ---
RESTRICTED SPARSE RULERS 8
In particular, every minimiser 𝜇 solves this linear covering problem with minimum
mass 𝑐. For even nonnegative continuous 𝑓 on [−1, 1] with ∫1
−1 𝑓 = 1 , put 𝑈𝑓 (𝑥) =
∫ 𝑓(𝑥 − 𝑦) 𝑑𝜇(𝑦) . Every minimiser satisfies
inf
𝑓
max
0≤𝑥≤1
𝑈𝑓 (𝑥) = 1/𝑐.
Along any sequence 𝑓𝑗 approaching this infimum, 𝑈𝑓𝑗
→ 1/𝑐 in 𝐿1(𝜇) and ∫ 𝑓𝑗 𝑑(𝜇 ∗
̃ 𝜇 −Leb |[−1,1]) → 0 .
Proof of Proposition 5.2. The covering inequality implies 𝑚 > 0 . For 𝑠 ≥ 0 the
measure (𝜇 + 𝑠𝜂)/√1 + 2𝑠 is feasible by expanding its autocorrelation and dropping the
nonnegative quadratic term in 𝑠. At 𝑠 = (𝑀 − 𝑚)/𝑚 its squared mass is 𝑚(2𝑀 − 𝑚) .
A minimiser must therefore solve the linear problem, and 𝜂 = 𝜇 attains its cost.
Finding the dual test functions. Suppose 𝜇 minimises and fix 𝛽 > 1/𝑐 . No probability
𝜈 on [0, 1] has 𝑇𝜇𝜈 ≥ 𝛽 Leb |[−1,1], since 𝜈/𝛽 would cover with mass below 𝑐. Domination
of these symmetric measures is equivalent to ∫ 𝑈𝑓 𝑑𝜈 ≥ 𝛽 for every test 𝑓 above,
by integration against continuous nonnegative functions and symmetrisation. Each
inequality is closed on the compact space of probabilities. A finite collection 𝑓1, … , 𝑓𝑟
therefore already has no common solution.
The set of vectors (∫ 𝑈𝑓𝑖
𝑑𝜈)𝑖 is compact, convex and disjoint from [𝛽, ∞)𝑟. Strict
separation gives a linear functional smaller on this set than on the orthant. Its
coefficients are nonnegative since the orthant is unbounded in every positive coordinate.
Normalise their sum to one. The resulting convex combination 𝑓 of the 𝑓𝑖 has
max𝑥 𝑈𝑓 (𝑥) < 𝛽 , by testing each point mass. Conversely feasibility gives 1 ≤ ∫ 𝑈𝑓 𝑑𝜇 ≤
𝑐 max𝑥 𝑈𝑓 (𝑥) for every 𝑓. This proves equality. For a minimising sequence, both bounds
on the integral tend to one. Also ∫(max 𝑈𝑓𝑗
− 𝑈𝑓𝑗
) 𝑑𝜇 → 0 . These two limits give the
claimed convergence and residual integral. □
An endpoint atom can repair a small loss of density at many lags at once. Applying
that repair to a variation of an optimal measure restricts the set of lags at which
equality holds.
Proposition 5.3 (Endpoint mass and active partners) . For every feasible 𝜇 and
0 < ℎ < 1 ,
𝜇([0, ℎ])𝜇([1 − ℎ, 1]) − 𝜇({0})𝜇({1}) ≥ ℎ.
If neither endpoint is an atom, both one-sided average densities 𝜇([0, ℎ])/ℎ and 𝜇([1 −
ℎ, 1])/ℎ tend to infinity.
Now let 𝜇 be a minimiser of mass 𝑐 having an endpoint atom of mass 𝑎 > 0 . Write
𝑔 for the density of the absolutely continuous part of 𝜇 ∗ ̃ 𝜇 on (0, 1). There is a Borel
representative 𝐸 of {𝑡 ∶ 𝑔(𝑡) = 1} up to Lebesgue-null sets such that
𝜇{𝑦 ∶ |𝑥 − 𝑦| ∈ 𝐸} ≥ 𝑎 for 𝜇-almost every 𝑥. In particular |𝐸| ≥ 𝑎𝑐/2.
Proof of Proposition 5.3. Pairs at positive lag in [1 − ℎ, 1) have their lower mark in
[0, ℎ] and their upper mark in [1 − ℎ, 1]. They omit the pair (0, 1). Their mass is at
least ℎ, which proves the first inequality. If both endpoint masses vanish, continuity
from above sends the mass of either endpoint interval to zero. Dividing the product
bound by the opposite interval mass proves the divergence.
Removing a submeasure. Reflect if necessary to put the chosen atom at zero. Remove
from 𝐸 a symmetric null carrier of the singular part of 𝜇 ∗ ̃ 𝜇. For any 0 ≤ 𝜈 ≤ 𝜇 , let
𝐻 be the positive-lag density of the absolutely continuous part of 𝜇 ∗ ̃ 𝜈 + 𝜈 ∗ ̃ 𝜇. This
mixed measure is bounded by 2𝜇 ∗ ̃ 𝜇, so its singular part also misses 𝐸. For 0 < 𝑒 < 1 ,
--- PAGE 9 ---
RESTRICTED SPARSE RULERS 9
the autocorrelation of 𝜇 − 𝑒𝜈 has nonnegative singular part and absolutely continuous
density at least 𝑔 − 𝑒𝐻 . The remaining atom at zero has mass at least (1 − 𝑒)𝑎.
Repairing the infinitesimal deficit. Add on (0, 1) the density
𝑓𝑒(𝑡) = [1 − 𝑔(𝑡) + 𝑒𝐻(𝑡)] +
(1 − 𝑒)𝑎 .
Its cross term with the remaining atom supplies every positive-lag density deficit.
Reflection handles the negative lags. The repaired measure is feasible, so minimality
gives 𝑒‖𝜈‖ ≤ ∫ 𝑓𝑒. Since 𝑔 ≥ 1 almost everywhere, [1 − 𝑔 + 𝑒𝐻] +/𝑒 ≤ 𝐻 and this
quotient tends almost everywhere to 1𝐸 𝐻. Dominated convergence and then Fubini’s
theorem yield
𝑎‖𝜈‖ ≤ ∫
𝐸
𝐻(𝑡) 𝑑𝑡 = ∫ 𝜇{𝑦 ∶ |𝑥 − 𝑦| ∈ 𝐸} 𝑑𝜈(𝑥).
Use restrictions of 𝜇 to obtain the almost-everywhere assertion, and take 𝜈 = 𝜇 to
obtain 𝑎𝑐 ≤ 2|𝐸| . □
The proposition applies to an endpoint-atomic minimiser without any smoothness
assumption on its other mass. A profile of this kind with only isolated active lags
can therefore be improved. The construction in the proof gives the improvement by
shrinking the measure and repairing just the resulting deficit. The existence of an
endpoint atom in every minimiser remains open.
6. An effective factorial series
We specify finite numbers without an optimisation input. For an integer 𝑡 ≥ 1 , set
𝑚 = 2𝑡 3, 𝑘 = 𝑚 − 2𝑡 + 1, 𝐿 = (𝑚𝑡) 2. In formal variables 𝑋0, … , 𝑋𝑚−1 define
𝑄𝑑 =
𝑚−1−𝑑
∑
𝑖=0
𝑋𝑖𝑋𝑖+𝑑 (0 ≤ 𝑑 ≤ 𝑘), 𝑅 = ( ∑
𝑖
𝑋𝑖)
2
−
𝑘
∑
𝑑=0
𝑄𝑑, 𝐸 ℎ(𝑦) =
𝐿
∑
𝑗=ℎ
𝑦𝑗/𝑗!.
Here each 𝑄𝑑 counts ordered pairs of signed difference 𝑑. Thus 𝑅 counts the remaining
ordered pairs and has nonnegative coefficients. With [𝑧𝐿] denoting coefficient extraction,
put
𝐻 = 𝐿! [𝑧 𝐿]𝐸0(𝑧𝑅)
⌊𝐿/(𝑘+1)⌋
∑
ℎ=1
𝑘
∏
𝑑=0
𝐸ℎ(𝑧𝑄𝑑), (6.1)
𝑆𝑡 = 𝑚
𝐿 ( (𝑚 − 1)!
(2𝐿2 + 𝑚 − 1)! ∑
|𝛽|=2𝐿2
𝛽! [𝑋𝛽]𝐻𝐿)
1/𝐿
. (6.2)
The multi-index has 𝑚 nonnegative components, 𝛽! = ∏ 𝑖 𝛽𝑖!. We take the positive
real root.
Theorem 6.1 (The exact series in the original normalisation) . In the normalisation
of Erdős Problem 170,
𝑐 = (𝑆 1 +
∞
∑
𝑗=0
(𝑆2𝑗+1 − 𝑆2𝑗 ))
−1/2
, 𝜌 = 𝑐 2.
The series is absolutely convergent. For 𝑡 ≥ 2 ,
𝑆𝑡 − 4/𝑡 ≤ 1/𝜌 ≤ 𝑆 𝑡 + 3/𝑡.
In particular |𝜌 − 1/𝑆𝑡| ≤ 128/𝑡 for every 𝑡 ≥ 32 .
--- PAGE 10 ---
RESTRICTED SPARSE RULERS 10
Proof of Theorem 6.1. Approximating arbitrary measures. Let 𝛼 be the greatest level of
autocorrelation domination on [−1, 1] by a probability measure on [0, 1]. By Theorem 5.1
and scaling, 𝛼 = 1/𝜌 and it is attained. Total mass gives 𝛼 ≤ 1/2 . The probability
(𝛿0 + Leb |[0,1])/2 gives 𝛼 ≥ 1/4 from its atom–interval cross terms. For 𝑡 ≥ 2 set
𝑀𝑡 = 𝑚 max𝑝 min0≤𝑑≤𝑘 𝑄𝑑(𝑝), with 𝑝 in the probability simplex. Existence follows by
compactness. At the uniform probability every class has positive mass. At positive
lags ∑𝑘
𝑑=1 𝑄𝑑(𝑝) ≤ 1/2 , whence 0 < 𝑀 𝑡 ≤ 𝑚/(2𝑘) ≤ 1 .
Apply Lemma 2.1 to an attaining probability with 𝑚−𝑡 in place of its grid parameter
𝑘, and window length 𝑡. The grid has exactly 𝑚 sites. The probability vector 𝑝𝑖 = 𝑤𝑖/𝑡
satisfies 𝑚𝑄𝑑(𝑝) ≥ 𝛼 𝑚(1 − 1/𝑡)/(𝑚 − 𝑡) through 𝑑 = 𝑘 = 𝑚 − 2𝑡 + 1 . In particular
𝑀𝑡 ≥ 𝛼 − 1/𝑡 , including when the original probability has atoms.
In the other direction choose a maximising 𝑝. The density 𝑚𝑝𝑖 on [𝑖/𝑚, (𝑖+1)/𝑚) has
autocorrelation 𝑚𝑄𝑑(𝑝) at lag 𝑑/𝑚. The overlap lengths interpolate linearly between
knots. At (𝑑 + 𝑢)/𝑚, 0 ≤ 𝑢 ≤ 1 , the density of differences is 𝑚((1 − 𝑢)𝑄𝑑 + 𝑢𝑄𝑑+1),
with the same pair sums extended up to 𝑑 = 𝑚 by the empty sum at 𝑚. It is at
least 𝑀𝑡 through 𝑘/𝑚. Write 𝑏 = 1 − 𝑘/𝑚 = (2𝑡 − 1)/𝑚 < 1/𝑡 2. Add √𝑀𝑡𝑏 𝛿0 +
√𝑀𝑡/𝑏 Leb |[1−𝑏,1]. The cross terms between the two additions fill the two outer bands
at density 𝑀𝑡. Renormalising gives
𝛼 ≥ 𝑀𝑡
(1 + 2√𝑀𝑡𝑏)2 ≥ 𝑀𝑡 − 4𝑀 3/2
𝑡
√
𝑏 ≥ 𝑀 𝑡 − 4/𝑡,
using (1 + 𝑥)−2 ≥ 1 − 2𝑥 for 𝑥 ≥ 0 .
Counting signed difference classes. At a simplex point 𝑝, draw 𝐿 independent ordered
pairs with both letters sampled independently from 𝑝. If 𝐶𝑑 is the count in signed
class 𝑑, the multinomial expansion gives
𝐻(𝑝) = ∑
ℎ≥1
Pr(𝐶𝑑 ≥ ℎ for all 0 ≤ 𝑑 ≤ 𝑘) = 𝔼 min
𝑑
𝐶𝑑.
Indeed (6.1) gives the untracked class its unrestricted count and each tracked class
count at least ℎ, with the multinomial factor 𝐿!/ ∏ 𝑗!. The polynomial is homogeneous
of degree 2𝐿 with nonnegative coefficients. For all 𝑡 ≥ 1 , 𝑘 ≤ 𝑚 − 1 and 𝑘 + 1 ≤ 𝐿 . At
any interior simplex point every class can therefore occur in the same draw of 𝐿 pairs.
This gives 𝐻 > 0 there and proves the positivity required in (6.2).
The expected minimum of 𝐶𝑑/𝐿 is at most min 𝑄𝑑(𝑝). The difference is bounded
by the expected maximum coordinate error, which by Cauchy–Schwarz is at most
(𝔼 ∑
𝑑
(𝐶𝑑/𝐿 − 𝑄𝑑(𝑝))2)
1/2
= (𝐿−1 ∑
𝑑
𝑄𝑑(𝑝)(1 − 𝑄𝑑(𝑝)))
1/2
≤ 𝐿−1/2.
Thus 𝑉𝑡 = max𝑝(𝑚/𝐿)𝐻(𝑝) satisfies 𝑉𝑡 ≤ 𝑀𝑡 ≤ 𝑉𝑡 + 1/𝑡.
From a simplex moment to a maximum. For a homogeneous polynomial 𝑃 of degree
𝐷, integration against uniform probability on the simplex gives
𝐼(𝑃 ) = (𝑚 − 1)!
(𝐷 + 𝑚 − 1)! ∑
|𝛽|=𝐷
𝛽! [𝑋𝛽]𝑃 .
Indeed integrate first on the slice 𝑝0 = 𝑥 , scaling its other coordinates by 1 − 𝑥. Its
marginal density is (𝑚 − 1)(1 − 𝑥) 𝑚−2. Induction on 𝑚, with ∫1
0 𝑥𝑎(1 − 𝑥) 𝑏 𝑑𝑥 =
𝑎!𝑏!/(𝑎 + 𝑏 + 1)!, gives the displayed monomial integral. For nonnegative coefficients the
multinomial inequality (𝐷!/𝛽!)𝑝𝛽 ≤ (∑𝑖 𝑝𝑖)𝐷 = 1 yields 𝑃 (𝑝) ≤ ( 𝐷+𝑚−1
𝑚−1 )𝐼(𝑃 ). Apply
this and 𝐼(𝑃 ) ≤ max 𝑃 to 𝑃 = ((𝑚/𝐿)𝐻) 𝐿, for which 𝐼(𝑃 ) = 𝑆 𝐿
𝑡 and 𝐷 = 2𝐿 2 = 32𝑡16.
--- PAGE 11 ---
RESTRICTED SPARSE RULERS 11
With 𝐵 = ( 𝐷+𝑚−1
𝑚−1 ), this gives 𝑉𝑡𝐵−1/𝐿 ≤ 𝑆 𝑡 ≤ 𝑉 𝑡. For 𝑡 ≥ 2 , 𝑉𝑡 ≤ 1 . Counting the
possible exponents gives 𝐵 ≤ (𝐷 + 1) 𝑚. Hence
𝑉𝑡 − 𝑆𝑡 ≤ (log 𝐵)/𝐿 ≤ log 33 + 16 log 𝑡
2𝑡5 ≤ 1/𝑡,
where log 33 < 4 , log 𝑡 ≤ 𝑡 − 1 , and 16𝑡 ≤ 2𝑡 4.
Recovering the limit. Together the estimates give 𝑆𝑡 ≤ 𝑀𝑡 ≤ 𝑆𝑡 +2/𝑡 and 𝑀𝑡 −4/𝑡 ≤
𝛼 ≤ 𝑀 𝑡 +1/𝑡. Thus |𝑆𝑡 −𝛼| ≤ 4/𝑡 , and |𝑆2𝑡 −𝑆𝑡| ≤ 6/𝑡 for 𝑡 ≥ 2 . The dyadic differences
are absolutely summable. The partial sum ending at 2𝑗 is 𝑆2𝑗 , which tends to 𝛼. Finally
𝑆𝑡 ≥ 𝛼 − 3/𝑡 ≥ 1/8 for 𝑡 ≥ 32 , so |1/𝑆𝑡 − 1/𝛼| ≤ (4/𝑡)/(𝛼𝑆 𝑡) ≤ 128/𝑡 . □
The formal proof in Appendix C uses the finite word sum (6.4). It also gives an
elementary bound on the moment loss without logarithms. Write 𝑥 = 𝑚𝑡 ≥ 32 , so
𝐿 = 𝑥 2. For 𝑥 ≥ 32 , 3𝑥4 ≤ 2 𝑥 by induction. The induction step uses 8(𝑥 + 1) ≤ 9𝑥
and 94 ≤ 2 ⋅ 8 4. Consequently 𝐷 + 𝑚 − 1 ≤ 3𝑥 4 ≤ 2 𝑥. From (𝐷+𝑚−1
𝑚−1 ) ≤ (2 𝑥)𝑚 and
(1 + 1/𝑡)𝑡 ≥ 2, we obtain 𝐵 ≤ (1 + 1/𝑡) 𝐿. In particular 𝑉𝑡 ≤ (1 + 1/𝑡)𝑆 𝑡 for all 𝑡 ≥ 2 .
Corollary 6.2 (A coefficient-wise error test for the mark coefficient) . For 𝑡 ≥ 2 ,
set 𝑏 = 1 − 𝑘/𝑚 , 𝐵 = ( 2𝐿2+𝑚−1
𝑚−1 ), and 𝐴𝑡 = √2𝑚 log(𝑘 + 1)/𝐿. In the original
normalisation,
√(1 − 1/𝑡)/(1 − 𝑡/𝑚)
√𝑆𝑡𝐵1/𝐿 + 𝐴𝑡
≤ 𝑐 ≤ 1
√𝑆𝑡
+ 2
√
𝑏.
Proof of Corollary 6.2. At a point maximising 𝑀𝑡 put 𝑞∗ = min𝑑 𝑄𝑑(𝑝) > 0 . For every
𝑢 > 0 , Jensen’s inequality and the individual binomial generating functions give
𝔼 min
𝑑
𝐶𝑑 ≥ − 1
𝑢 log ∑
𝑑
𝔼𝑒−𝑢𝐶𝑑 ≥ 𝐿𝑞∗
1 − 𝑒−𝑢
𝑢 − log(𝑘 + 1)
𝑢 .
Use 1 − 𝑒−𝑢 ≥ 𝑢 − 𝑢2/2 and set 𝑢 = √2 log(𝑘 + 1)/(𝐿𝑞∗). Then 𝑀𝑡 ≤ 𝑉𝑡 + 𝐴𝑡√𝑀𝑡 ≤
𝑆𝑡𝐵1/𝐿 + 𝐴𝑡. The unsimplified window estimate 𝑀𝑡 ≥ 𝛼(1 − 1/𝑡)/(1 − 𝑡/𝑚) yields
the left side. For the right side choose a point maximising 𝐻. Every tracked class
has 𝑚𝑄𝑑(𝑝) ≥ (𝑚/𝐿)𝐻(𝑝) ≥ 𝑆 𝑡. Divide its histogram density by √𝑆𝑡 and add√
𝑏 𝛿0 + 𝑏−1/2 Leb |[1−𝑏,1]. The cross terms fill the final band, giving the claimed feasible
mass. □
We have evaluated only the first factorial coefficient. It satisfies
𝑆4
1 = 27426452
3114293325 .
An independent derivation checks the sign convention and both factorial normalisations.
Put 𝑎 = 𝑝 2 + (1 − 𝑝)2, 𝑏 = 𝑝(1 − 𝑝) for the two tracked class probabilities. The event
that both counts are positive has probability 1 − (1 − 𝑎) 4 − (1 − 𝑏) 4 + 𝑏4; the event
that both are at least two has probability 6𝑎2𝑏2. Hence 𝑆4
1 = ∫1
0 (𝐻(𝑝)/2)4 𝑑𝑝 with 𝐻
the sum of these probabilities. The checker also uses coefficient extraction and direct
enumeration of the four binary pairs. Already at 𝑡 = 2 , 𝐻𝐿 has degree 2,097,152 in
sixteen variables. Section 7 uses shorter certificates for the decimal enclosure.
6.1. Occupancy probabilities and smaller factorial moments. Two parameters
play different roles in the coefficient. The number of independent pairs controls the
error in estimating the smallest lag probability. The outer moment controls the error in
averaging over the simplex. Write 𝐻𝑛 for (6.1) with sample count 𝑛 throughout, and
--- PAGE 12 ---
RESTRICTED SPARSE RULERS 12
put 𝑊 = (∑ 𝑖 𝑋𝑖)2, 𝒟 = {0, … , 𝑘} . For integers ℎ ≥ 1 the lower regularised gamma
function satisfies
𝑃 (ℎ, 𝑦) = 𝛾(ℎ, 𝑦)
Γ(ℎ) = 1 − 𝑒 −𝑦
ℎ−1
∑
𝑟=0
𝑦𝑟
𝑟! .
This integer-shape identity also follows by integrating by parts [ 5, §8.4.7]. Terms of
degree greater than 𝑛 in 𝑧 have no effect on its 𝑛th coefficient. Since 𝑅 + ∑𝑑 𝑄𝑑 = 𝑊 ,
𝐻𝑛 = 𝑛![𝑧 𝑛] 𝑒𝑧𝑊
⌊𝑛/(𝑘+1)⌋
∑
ℎ=1
∏
𝑑∈𝒟
𝑃 (ℎ, 𝑧𝑄𝑑).
On the simplex 𝑊 = 1 . Keeping 𝑊 for formal variables preserves homogeneity. Sum-
ming the following expression over the displayed range of ℎ gives the same polynomial
𝐻𝑛 without extraction in 𝑧.
∑
𝐴⊆𝒟
(−1)|𝐴| ∑
0≤𝑟𝑑<ℎ (𝑑∈𝐴)
𝑠=∑𝑑∈𝐴 𝑟𝑑≤𝑛
𝑛!
(𝑛 − 𝑠)! (𝑊 − ∑
𝑑∈𝐴
𝑄𝑑)
𝑛−𝑠
∏
𝑑∈𝐴
𝑄𝑟𝑑
𝑑
𝑟𝑑! . (6.3)
Indeed, expanding the product selects the set 𝐴 of truncated exponentials. The
remaining exponential supplies exactly the power 𝑛 − 𝑠. Equivalently this is inclusion–
exclusion on the events 𝐶𝑑 < ℎ. For 𝐴 = ∅ the summand is 𝑊 𝑛.
For 𝑗 ≥ 1 define
𝐴𝑛,𝑗 = 𝑚
𝑛 [ (𝑚 − 1)!
(2𝑛𝑗 + 𝑚 − 1)! ∑
|𝛽|=2𝑛𝑗
𝛽! [𝑋𝛽]𝐻𝑗
𝑛]
1/𝑗
.
Thus 𝑆𝑡 = 𝐴 𝐿,𝐿. The following positive sum eliminates both coefficient extractions,
including the one in the simplex moment. A word 𝑤 is an ordered list of 𝑛 ordered
pairs of sites. Write ℓ(𝑤) for its least count among signed classes 0, … , 𝑘. For a batch
𝑣 = (𝑤 1, … , 𝑤𝑗), let 𝑒𝑖(𝑣) count appearances of site 𝑖 in either position of every pair.
Then
𝐴 𝑗
𝑛,𝑗 = ( 𝑚
𝑛 )
𝑗 (𝑚 − 1)!
(2𝑛𝑗 + 𝑚 − 1)! ∑
𝑣
𝑗
∏
𝑟=1
ℓ(𝑤𝑟)
𝑚−1
∏
𝑖=0
𝑒𝑖(𝑣)!. (6.4)
Indeed the term of one word in 𝐻𝑛 is its monomial of site counts multiplied by ℓ(𝑤). In
𝐻𝑗
𝑛 the coefficients multiply over the chosen words and the exponents add. Integrating
each resulting monomial gives (6.4). This form retains the original 𝑆𝑡 at every 𝑡.
One can also evaluate the sum by a recurrence with nonnegative terms. Put
𝑎(𝑒) = ∑ 𝑤∶𝑒(𝑤)=𝑒 ℓ(𝑤) for a single word and 𝑥𝑟 = 𝑥(𝑥 + 1) ⋯ (𝑥 + 𝑟 − 1) , with empty
product one. Starting from 𝐷0(𝑢) = 1 for every integer vector 𝑢 ≥ 0 , set
𝐷𝑠+1(𝑢) = ∑
|𝑒|=2𝑛
𝑎(𝑒)
∏𝑖(𝑢𝑖 + 1)𝑒𝑖
(𝑚 + |𝑢|)2𝑛 𝐷𝑠(𝑢 + 𝑒).
Then 𝐴𝑗
𝑛,𝑗 = (𝑚/𝑛)𝑗𝐷𝑗(0). Along any path of the recursion, successive factorial ratios
cancel, leaving exactly the ratio in (6.4). States with the same count vector share one
evaluation. The checker reproduces 𝑆4
1 with this recurrence.
There is a second recurrence for the inner extraction. Give each class 𝑖 a threshold
𝑏𝑖, including threshold zero for the untracked class, and write 𝑞𝑖 for its pair polynomial.
In the product 𝐺𝑏(𝑧) = ∏ 𝑖 ∑𝑠≥𝑏𝑖
(𝑧𝑞𝑖)𝑠/𝑠!, differentiation gives 𝐺′
𝑏 = ∑𝑖 𝑞𝑖𝐺𝑏(𝑖) , where
𝑏(𝑖) lowers 𝑏𝑖 by one down to a minimum of zero. Prefixing one pair to a word satisfies
exactly this recurrence for 𝑛![𝑧𝑛]𝐺𝑏. Both initial values are one if all thresholds vanish
--- PAGE 13 ---
RESTRICTED SPARSE RULERS 13
and zero otherwise. The formal proof uses these identities to equate the generating
polynomial and the word formula for arbitrary real site weights.
Keeping 𝑛 = 𝐿 permits a shorter outer moment. Put 𝑎 = ⌈ log(2𝑡)⌉ and 𝐽 = 32𝑡 4𝑎.
Then 𝑇𝑡 = 𝐴 𝐿,𝐽 satisfies 𝑇𝑡 − 4/𝑡 ≤ 𝛼 ≤ 𝑇 𝑡 + 3/𝑡 for 𝑡 ≥ 2 . To see this, write
𝐷 = 2𝐿𝐽 = 256𝑡 12𝑎. Since 𝑡 ≤ 𝑒 𝑎/2, one has 𝐷 + 1 ≤ 𝑒 12𝑎(𝑎/16 + 𝑒−12𝑎) ≤ 𝑒 16𝑎, using
𝑎/16 + 1 ≤ 1 + 4𝑎 ≤ 𝑒 4𝑎. The simplex moment estimate in Theorem 6.1 therefore
has log (𝐷+𝑚−1
𝑚−1 )/𝐽 ≤ 𝑚 log(𝐷 + 1)/𝐽 ≤ 1/𝑡 . The sampling and window bounds are
unchanged. This choice has 𝐽 = 𝐿 at 𝑡 = 2 . The next result reduces both parameters.
Proposition 6.3 (Factorial coefficients from smaller samples and moments) . For 𝑡 ≥ 2
keep 𝑚 = 2𝑡 3, 𝑘 = 𝑚 − 2𝑡 + 1 . Put 𝑑 = 𝑚 − 1 , 𝐶 = 𝑚/(2𝑘) , 𝑏 = 1 − 1/(𝐶𝑡) , and
define the integers
𝑛 = ⌈2𝐶𝑚𝑡 2
𝑘
∑
𝑖=1
1
𝑖 ⌉ , 𝑗 = min{𝑢 ≥ 1 ∶ 𝑑 𝑑(2𝑢)2𝑢 ≥ 𝑏𝑢(2𝑢 + 𝑑)2𝑢+𝑑}.
Set 𝐴𝑡 = 𝐴𝑛,𝑗 and 𝐴1 = 𝑇1 = 𝑆1. For 𝐵𝑡 = 𝐴𝑡 or 𝑇𝑡,
𝐵𝑡 − 4
𝑡 ≤ 1
𝑐2 ≤ 𝐵𝑡 + 3
𝑡 , 𝑐 = (𝐵 1 + ∑
ℓ≥0
(𝐵2ℓ+1 − 𝐵2ℓ ))
−1/2
.
Both series converge absolutely. For 𝐴𝑡 the degree 2𝑛𝑗 of the integrand is 𝑂(𝑡9(log 𝑡)2).
At 𝑡 = 2 the parameters are 𝑛 = 251, 𝑗 = 19 , giving degree 9,538.
Proof of Proposition 6.3. Write 𝑞(𝑝) = 𝑚 min𝑑 𝑄𝑑(𝑝) and 𝑣(𝑝) = (𝑚/𝑛)𝐻 𝑛(𝑝). The
binomial generating-function estimate of Corollary 6.2, with 𝑛 draws, gives pointwise
𝑞(𝑝) − √2𝑚𝑞(𝑝) log(𝑘 + 1)/𝑛 ≤ 𝑣(𝑝) ≤ 𝑞(𝑝).
The case 𝑞(𝑝) = 0 follows directly. The sum over positive lags gives 𝑞(𝑝) ≤ 𝐶 , and
log(𝑘 + 1) ≤ ∑ 𝑘
𝑖=1 1/𝑖. Thus 𝑞(𝑝) − 1/𝑡 ≤ 𝑣(𝑝) . Also 𝑛 ≥ 𝑘 + 1 , so that every tracked
class can occur and the moment is positive.
How much of the simplex lies near the maximum. Choose 𝑝∗ maximising 𝑞, and put
𝑀 = 𝑞(𝑝 ∗). For every simplex point 𝑢 and 0 < 𝛿 < 1 , coordinatewise comparison gives
𝑞((1 − 𝛿)𝑝 ∗ + 𝛿𝑢) ≥ (1 − 𝛿) 2𝑀 .
These points occupy a fraction 𝛿𝑑 of the simplex by affine scaling, even for 𝑝∗ on its
boundary. Since 𝐴𝑛,𝑗 = 𝐼(𝑣 𝑗)1/𝑗, restricting the integral to this region gives
𝐴𝑛,𝑗 ≥ 𝛿 𝑑/𝑗[(1 − 𝛿)2𝑀 − 1/𝑡] + ≥ 𝛿 𝑑/𝑗(1 − 𝛿)2𝑀 − 1/𝑡.
The maximum of 𝛿𝑑(1 − 𝛿)2𝑗 occurs at 𝛿 = 𝑑/(𝑑 + 2𝑗) . The integer test is precisely the
condition that its 𝑗th root is at least 𝑏. It follows that 𝑀 − 2/𝑡 ≤ 𝐴 𝑛,𝑗 ≤ 𝑀 , as 𝑀 ≤ 𝐶 .
The window and end-band inequalities of Theorem 6.1 now give the asserted bounds.
They also give absolute convergence and the sum by the same dyadic estimate.
Size of the finite calculation. Here 0 < 𝑏 < 1 . Taking 𝛿 = 1/(4𝐶𝑡) gives (1 − 𝛿)2 ≥
1 − 1/(2𝐶𝑡) . If 𝑢 ≥ 2𝐶𝑡𝑑 log(4𝐶𝑡), then 𝛿𝑑/𝑢 ≥ 1 − 1/(2𝐶𝑡) as well. Their product
is at least 𝑏, so the finite search stops by the ceiling of this bound. Consequently
𝑗 = 𝑂(𝑡 4 log 𝑡) and 𝑛 = 𝑂(𝑡 5 log 𝑡). For 𝑡 = 2 the harmonic sum and all nineteen
integer comparisons are checked in Appendix B. The degree refers to a polynomial in
sixteen variables in this example. Evaluating its factorial moment remains a separate
computation. □
--- PAGE 14 ---
RESTRICTED SPARSE RULERS 14
6.2. An alternative using rational coefficients. The same window argument gives
another effective expression with rational terms. It dispenses with multinomial sampling
and integration of a high power. Its finite calculation is a scan over weighted site
counts, and each statistic in the scan is an integer.
For 𝑡 ≥ 2 put 𝑚 = 𝑡 3, 𝐾 = 𝑡 4, 𝑘 = 𝑚 − 2𝑡 + 1 . Visit the weak compositions
𝑎 = (𝑎 0, … , 𝑎𝑚−1) of 𝐾 in lexicographic order. Starting at 𝑏 = 0 , perform the update
ℎ(𝑎) = min
1≤𝑑≤𝑘
𝑚−1−𝑑
∑
𝑖=0
𝑎𝑖𝑎𝑖+𝑑, 𝑏 ← 1
2 (𝑏 + ℎ(𝑎) + |𝑏 − ℎ(𝑎)|).
Define 𝑍𝑡 = 𝑚𝑏/𝐾 2 after the last update. This finite recipe uses only integers and
a final division. It involves neither an unknown ruler minimum nor a continuous
optimisation. The minimum of a list of integers can likewise be evaluated by pairwise
subtraction of absolute differences. Including 𝑑 = 0 gives precisely the same integer.
Indeed ∑𝑖 𝑎𝑖𝑎𝑖+𝑑 ≤ 1
2 ∑𝑖(𝑎2
𝑖 + 𝑎2
𝑖+𝑑) ≤ ∑ 𝑚−1
𝑖=0 𝑎2
𝑖 , with the first two sums over the valid
lag pairs. The formal proof uses this convention.
Proposition 6.4 (An integer scan and a two-sided error test) . With 𝑠 = (2𝑡 − 1)/𝑡 3
one has
1 − 1/𝑡
√(1 + 1/𝑡)𝑍𝑡
≤ 𝑐 ≤ 1
√𝑍𝑡
+ 2√𝑠. (6.5)
In particular 𝑐 = (𝑍 2 + ∑𝑗≥1(𝑍2𝑗+1 − 𝑍2𝑗 ))
−1/2
, with absolute convergence.
Proof of Proposition 6.4. Rounding an arbitrary measure. Take an attaining probabil-
ity of level 𝛼 = 1/𝑐 2. Apply Lemma 2.1 with grid parameter 𝑚 − 𝑡 and window length
𝑡. Its normalised window masses form a simplex point 𝑝 satisfying
𝑚𝑄𝑑(𝑝) ≥ 𝛼 1 − 1/𝑡
1 − 𝑡/𝑚 = 𝛼
1 + 1/𝑡 (0 ≤ 𝑑 ≤ 𝑘).
Round each (𝐾 − 𝑚)𝑝 𝑖 upwards. The resulting nonnegative integers sum to at most
𝐾. Assign the remaining units to any coordinate. Then 𝑎𝑖/𝐾 ≥ (1 − 1/𝑡)𝑝 𝑖 at every
site. Products preserve this lower bound with the factor squared. Since the update
keeps the larger of its two inputs, 𝑍𝑡 ≥ 𝛼(1 − 1/𝑡) 2/(1 + 1/𝑡). This gives the left side
of (6.5).
Recovering a feasible measure. Uniform counts give 𝑍𝑡 > 0. The sum over positive
lags gives 𝑍𝑡 ≤ 𝑚/(2𝑘) ≤ 1 . Use the histogram of a best composition, with site
probabilities 𝑎𝑖/𝐾. The zero-lag sum is at least each positive-lag sum by 2𝑥𝑦 ≤ 𝑥 2 + 𝑦2.
The linear interpolation and end-band construction from Theorem 6.1 therefore give
a feasible measure of mass 𝑍−1/2
𝑡 + 2 √𝑠. This gives the other side of (6.5) and
the inequality 𝛼 ≥ 𝑍 𝑡/(1 + 2 √𝑠𝑍𝑡)2 ≥ 𝑍 𝑡 − 4√𝑠. In the first direction, 𝛼 − 𝑍 𝑡 ≤
𝛼(1 − (1 − 1/𝑡)2/(1 + 1/𝑡)) ≤ 3/(2𝑡) . Thus |𝑍𝑡 − 𝛼| ≤ 4
√
2/𝑡, which implies the stated
dyadic convergence and identifies the sum. □
At 𝑡 = 2 the 245,157 weak compositions of 16 on eight sites give 𝑏 = 18 , attained
by 30 compositions, including (0, 0, 3, 2, 2, 1, 2, 6). Hence 𝑍2 = 9/16 , independently
checked in Appendix B. This is a different coefficient from 𝑆2. The scan has (𝐾+𝑚−1
𝑚−1 )
entries, so the explicit error rule still comes with substantial computational growth. In
Lean, IntegerSeries.ruler_minimum_series identifies the limit of the reference’s
minimum with the inverse square root of this series, including absolute summability of
the dyadic differences.
--- PAGE 15 ---
RESTRICTED SPARSE RULERS 15
Example (Exact elimination on four sites) . A small continuous grid problem admits
a radical answer and shows what a symmetry restriction can cost. For nonnegative
weights 𝑎, 𝑏, 𝑐′, 𝑑 summing to one on four consecutive sites,
max min(𝑎𝑏 + 𝑏𝑐′ + 𝑐′𝑑, 𝑎𝑐 ′ + 𝑏𝑑, 𝑎𝑑) = 𝑟 ∗ ∶= 14 −
√
7
98 .
Reflection-symmetric weights give at most 1/9 < 𝑟 ∗. This example uses all three
positive lags.
Here is an elimination proof. Put 𝑋 = 𝑎 + 𝑑, 𝑌 = 𝑏 + 𝑐 ′, 𝑢 = 𝑎 − 𝑑 ≥ 0 after a
possible reflection, and 𝑣 = 𝑐 ′ − 𝑏. Boundary cases with 𝑋𝑌 = 0 have minimum zero.
Four times the three lag sums are
2𝑋𝑌 − 2𝑢𝑣 + 𝑌 2 − 𝑣2, 2𝑋𝑌 + 2𝑢𝑣, 𝑋 2 − 𝑢2.
For fixed 𝑋, 𝑌 , 𝑢, negative 𝑣 cannot improve on zero. For 0 ≤ 𝑣 ≤ 𝑌 , the first two
expressions meet at 𝑣 =
√
4𝑢2 + 𝑌 2 − 2𝑢, which maximises their minimum. Write
𝑠 = (𝑣/𝑌 ) 2 ∈ (0, 1] , 𝑝 = 𝑢/𝑌 = (1 − 𝑠)/(4 √𝑠) and 𝑦 = 𝑋/𝑌 ≥ 𝑝 . The remaining
objective, multiplied by four, is
min(𝑦2 − 𝑝2, 2𝑦 + (1 − 𝑠)/2)
(1 + 𝑦)2 .
The first ratio is increasing, and the second decreases for 𝑦 > 1 . Their positive crossing
is 𝑦 = 1 + ℎ , where ℎ2 = (1 + 22𝑠 − 7𝑠 2)/(16𝑠) and ℎ ≥ 1 . It gives the maximum at
this 𝑠.
To bound the crossing value put 𝐺(𝑦) = 4𝑟 ∗(1 + 𝑦) 2 − 2𝑦 − (1 − 𝑠)/2 . The other
root 1 − ℎ satisfies 𝐺(1 − ℎ) > 0 , since ℎ2 − (1 + (1 − 𝑠)/4) 2 = (1 − 𝑠) 3/(16𝑠). Direct
multiplication gives
(16𝑠)2𝐺(1 + ℎ)𝐺(1 − ℎ) = 4(7 + 4
√
7 − 63𝑠)2
194481 (𝐴 + 𝐵𝑠 + 𝐶𝑠 2),
where 𝐴 = 891 − 324
√
7, 𝐵 = 1162 − 376
√
7, 𝐶 = 203 + 28
√
7 are positive. Thus
𝐺(1 + ℎ) ≥ 0 , with equality at 𝑠 = (7 + 4
√
7)/63. This value reconstructs nonnegative
weights since 1 + ℎ > 𝑝 and 𝑣 ≤ 𝑌 . If the weights are symmetric, 𝑎 = 𝑑, 𝑏 = 𝑐 ′, the
minimum is min(𝑎2, 2𝑎𝑏) with 𝑎 + 𝑏 = 1/2 , maximised at 𝑎 = 1/3 . Exact elimination
in Wolfram Engine 15.0 suggested the radical. The displayed product identity is also
checked over ℚ(
√
7) in Appendix B.
7. A numerical enclosure
A feasible measure gives an upper bound on the mark coefficient. For the oppos-
ite inequality we test entire transforms of arbitrary supported measures. The two
certificates use different data from the factorial series.
Theorem 7.1 (Certified bounds for the mark coefficient) . Let 𝜃 ∈ (𝜋, 3𝜋/2) solve
tan 𝜃 = 𝜃 , put 𝐾0 = 2 − 2 cos 𝜃, and define
𝑈lin = 2568270001610887325336267108143588809
1053962008691472935506114638975672320 . (7.1)
Then √𝐾0 + 1/20000 < 𝑐 < √𝑈lin. In outward decimals,
1.5602939647 < 𝑐 < 1.5610178217.
--- PAGE 16 ---
RESTRICTED SPARSE RULERS 16
7.1. The Chen–Gu profile. We use Chen and Gu’s atom and polynomial density [ 4,
Table 1, Lemmas 2.1 and 3.1, Prop. 5.2]. All terminating decimals specifying the profile
are exact. Set
𝑎 = 0.626600210121, 𝑏 = 0.160189995012, 𝑐 0 = 1 − 𝑏, 𝑤 = 𝑐 0 − 𝑏.
For the Chebyshev polynomials 𝑇0 = 1, 𝑇 1(𝑧) = 𝑧, 𝑇 𝑗+1 = 2𝑧𝑇 𝑗 − 𝑇𝑗−1, put
𝑃 (𝑠) = 2𝑠 − 𝑠 2 + 𝑠(1 − 𝑠)2
7
∑
𝑗=0
𝑞𝑗𝑇𝑗(2𝑠 − 1).
The integers 1012𝑞𝑗 are as follows.
𝑗 10 12𝑞𝑗 𝑗 10 12𝑞𝑗
0 −423577846263 4 203543244
1 290387575223 5 666727048
2 11765259840 6 240602158
3 −5796017613 7 112563884
Define 𝜙(𝑥) = 𝑃 ((𝑥−𝑏)/𝑤) for 𝑏 ≤ 𝑥 ≤ 𝑐 0, 𝜙(𝑥) = 1 for 𝑐0 < 𝑥 ≤ 1 , and zero elsewhere.
For 𝜇0 = 𝑎𝛿0 + (𝜙/𝑎) 𝑑𝑥, the unnormalised mass is
𝑀0 = 𝑎 +
𝑤 ∫1
0 𝑃 (𝑠) 𝑑𝑠 + 𝑏
𝑎 .
The profile is nonnegative since 𝑃 (0) = 0 , 𝑃 (1) = 1 , and the exact certificate below
proves 𝑃 ′(𝑠)/(1 − 𝑠) > 0 after polynomial division. At positive lag the absolutely
continuous part of the autocorrelation has density
𝑔(𝑡) = 𝜙(𝑡) + 𝑎 −2 ∫ 𝜙(𝑥)𝜙(𝑥 + 𝑡) 𝑑𝑥. (7.2)
Reflection gives the opposite lags, and there is also an atom 𝑎2𝛿0. This follows by
multiplying the two terms in the measure and using Fubini’s theorem.
Here is the finite test for the refined floor 𝛾′ = 9999999984699/10 13. Take each
ordered pair of bulk pieces 𝐴(𝑥), 𝐵(𝑥) on [𝑙1, 𝑟1], [𝑙2, 𝑟2]. Its overlap integral runs from
max(𝑙1, 𝑙2 − 𝑡) to min(𝑟1, 𝑟2 − 𝑡) when the lower endpoint is below the upper. The
ordering of these affine bounds can change only at a difference of endpoints. Together
with the atom term this gives the four intervals with endpoints 0, 𝑏, 𝑤, 𝑐0, 1. On each
open interval the midpoint fixes the ordering throughout. Integrating 𝐴(𝑥)𝐵(𝑥 + 𝑡)
in 𝑥 gives the corresponding exact polynomial in 𝑡, of degree 21, 21, 11, 0 on the four
successive intervals. For each polynomial minus 𝛾′, both endpoint values are positive
and the Sturm variation counts there are equal. The same test applies to 𝑃 ′/(1 − 𝑠)
on [0, 1]. The checker in Appendix B performs these rational divisions and endpoint
tests. Thus 𝜇0/√𝛾′ is feasible with squared mass 𝑈CG = 𝑀 2
0 /𝛾′ = 2.436777913345 ….
Chen and Gu certified the floor 𝛾 = 0.99999999 for the same profile. Even at its true
floor 𝑞, no multiple of this profile is optimal. The constant final piece gives 𝑞 ≤ 1 , and
the three positive-degree polynomials attain 𝑞 at only finitely many points. The level
set therefore has length at most 𝑏, whereas Proposition 5.3 at the least feasible scaling
would require length at least 𝑎𝑀0/(2𝑞) ≥ 𝑎 2/2 > 𝑏 .
Theorem 1.1 gives arbitrarily large restricted rulers at cost at most 𝑈CG + 𝜂 for every
𝜂 > 0 . In particular HasSquaredCost(𝑈CG + 𝜂) holds for every positive rational 𝜂. The
limit in Theorem 5.1 gives 𝜌 ≤ 𝑈 CG, and hence a ruler at cost at most 𝑈CG + 𝜂 for
each sufficiently large span. All these finite-span conclusions use the positive tolerance.
--- PAGE 17 ---
RESTRICTED SPARSE RULERS 17
7.2. A piecewise-linear feasible measure. The Chen–Gu correlation leaves little
slack over most of the positive lags. To search for a flatter profile, fix an endpoint atom
of mass 𝑎, write the bulk density as 𝑣/𝑎, and update 𝑣(𝑡) towards the positive part of
1 − 𝑎−2 ∫ 𝑣(𝑥)𝑣(𝑥 + 𝑡) 𝑑𝑥. We use a finite number of rounded updates to specify one
function. A separate check of that function gives the following unconditional upper
bound.
Lemma 7.2 (Piecewise-linear upper bound) . There is a feasible measure on [0, 1] of
squared mass 𝑈lin as specified in (7.1). Every scalar multiple of this profile has strictly
greater mass than 𝑐 whenever it is feasible. Consequently 𝑐 < √𝑈lin < 1.5610178217 .
Proof of Lemma 7.2. Take 𝑛 = 32768 , 𝑆 = 10 14 and 𝑎 = 6266031/10 7. The integer
ordinates in check-linear-profile.sage, divided by 𝑆, define 𝑣 by linear interpola-
tion at 𝑖/𝑛, 0 ≤ 𝑖 ≤ 𝑛 . Use zero outside the interval. For general ordinates 𝑢0, … , 𝑢𝑚
write 𝑄𝑗(𝑢) = ∑ 𝑚−𝑗
𝑖=0 𝑢𝑖𝑢𝑖+𝑗 and Δ𝑢𝑖 = 𝑢 𝑖+1 − 𝑢𝑖. The overlap of the interpolant at
lag 𝑗/𝑚, multiplied by 6𝑚, is
6𝑄𝑗(𝑢) − 3(𝑢0𝑢𝑗 + 𝑢𝑚𝑢𝑚−𝑗) − 𝑄𝑗(Δ𝑢),
with an empty sum at the terminal lag in the last term. On each cell the integral of a
product of affine functions equals the trapezoidal sum minus the product of their two
increments divided by 6𝑚. Adding the cells gives the identity.
For the measure 𝑎𝛿0 +(𝑣/𝑎) 𝑑𝑥 the positive-lag density is 𝑔(𝑡) = 𝑣(𝑡)+𝑎 −2 ∫ 𝑣(𝑥)𝑣(𝑥+
𝑡) 𝑑𝑥. On each lag cell it is a polynomial of degree at most three: the ordering of the
two sets of knots is fixed, and the integration boundaries move affinely. Refine the
grid by three without changing the interpolant. The formula above gives the four
values 𝑦0, 𝑦1, 𝑦2, 𝑦3 at the equally spaced points of each original cell. Its cubic Bernstein
coefficients are 𝑦0, 𝑦3 at the ends and
(54𝑦1 − 27𝑦2 − 15𝑦0 + 6𝑦3)/18, (54𝑦 2 − 27𝑦1 + 6𝑦0 − 15𝑦3)/18
in the interior. The Bernstein basis on the cell is nonnegative and sums to one, so the
least coefficient over all cells is a density floor. Exact integer convolutions give this
floor and the raw mass as
𝛾 = 25731494352819163464504751928117
25731494374906920960000000000000 , 𝑀 = 534194097227141601
342208839680000000 .
The ordinates are nonnegative. By reflection and the nonnegative autocorrelation atom,
scaling by 1/√𝛾 gives a feasible measure with squared mass 𝑀 2/𝛾 = 𝑈 lin. Theorem 5.1
transfers this bound to the original ruler constant.
Testing optimality along this profile. Let 𝑞 > 0 be the true essential infimum of its
raw density of differences. Its left limit at one gives
𝑞 ≤ 𝑔(1) = 49999999999999
50000000000000 .
The least feasible multiple scales the raw measure by 𝑞−1/2. If it were a minimiser,
Proposition 5.3 would give the set {𝑔 = 𝑞} length at least 𝑎𝑀 /(2𝑞). A cubic at four
equally spaced points takes one value throughout its cell exactly when all four values
coincide. There are exactly 5249 constant cells among the 32768 cells. The level sets
on the others are finite. Thus |{𝑔 = 𝑞}| ≤ 5249/32768 < 𝑎𝑀 /(2𝑔(1)) by the same
rational checker. This excludes every feasible multiple, including the one scaled by the
exact floor. □
Figure 4 displays the checked measure and its positive lags at the certified normal-
isation.
--- PAGE 18 ---
RESTRICTED SPARSE RULERS 18
0 𝑏 𝑝 1
0
0.8
1.6
Bulk density at position 𝑥
Atom at 𝑥 = 0 , mass ≃ 0.62660
0 𝑏 𝑝 1
1
1.1
1.2
1.3
required floor
Difference density at lag 𝑡
Atom at 𝑡 = 0 , mass ≃ 0.39263
Figure 4. A feasible upper-bound construction from Lemma 7.2, scaled
to a certified floor of one. The zero-density segment ends at 𝑏 =
5249/32768, and the plateau begins at 𝑝 = 27519/32768 . The plotted
ordinates are samples of the checked profile and its autocorrelation. The
proof checks every lag cell. Reflection supplies the negative lags.
7.3. The F ourier budget and an elementary margin. Madrid and Ramos proved
a strict improvement over the Fourier threshold for nonnegative integrable functions
with a prescribed integrable majorant outside a compact interval. They also obtained
measure attainment for the associated interval-average problem [ 11, Thm. 1.7 and
Cor. 1.8]. Here the prescribed support lets us certify an explicit margin for all finite
measures, including those with endpoint atoms. In a related weighted-average problem,
de Dios Pont and Madrid obtained a symmetric decreasing extremiser for symmetric
decreasing integrable weights and the normalisation ‖𝑓‖1‖𝑓‖2 [6, Thm. 1]. Our minimum
over lags has a different symmetry conclusion, proved below from the factorisation of
an entire function.
For a feasible 𝜇, put 𝑀 = ‖𝜇‖ , 𝜎 = 𝜇 ∗ ̃ 𝜇 − Leb |[−1,1] and 𝑅 = 𝑀 2 − 2. The residual
is a positive symmetric measure of mass 𝑅 on [−1, 1]. Write ̂ 𝜇(𝑠) =∫ 𝑒𝑖𝑠𝑥 𝑑𝜇(𝑥). Since
sin 𝜃/𝜃 = cos 𝜃, taking real parts gives
| ̂ 𝜇(𝜃)|2 + ∫(1 − cos(𝜃𝑦)) 𝑑𝜎(𝑦) = 𝑀 2 − 𝐾0 =∶ Δ. (7.3)
This gives Leech’s bound Δ ≥ 0 [10]. Bernshteyn and Tait proved a strict improvement
for unrestricted bases [2]. Here the support restriction allows an explicit margin.
Proposition 7.3 (An elementary concentration bound). Every feasible measure satisfies
𝑀 2 > 𝐾0 + 10−8.
Proof of Proposition 7.3. Finding a heavy interval. Suppose Δ ≤ 10 −8. Concavity
of sine on [0, 𝜃/2] gives 1 − cos(𝜃𝑦) ≥ (1 − cos 𝜃)𝑦2 for |𝑦| ≤ 1 . Put ℎ = 10 −3 and
𝑇 = 10 −8/((1 − cos 𝜃)ℎ2). The residual mass at |𝑦| ≥ ℎ is at most 𝑇 , and at |𝑦| ≥ 6ℎ
at most 𝑇 /36. The mass of pairs at distance at most ℎ is therefore at least 𝑅 + 2ℎ − 𝑇.
A verage𝜇([𝑥 − ℎ, 𝑥 + ℎ]) against 𝑑𝜇(𝑥)/𝑀 . Some 𝐼 = [𝑥 0 − ℎ, 𝑥0 + ℎ] has mass at least
𝑎0 = (𝑅 + 2ℎ − 𝑇 )/𝑀 .
For |𝑥 − 𝑥0| > 8ℎ , differences between [𝑥 − ℎ, 𝑥 + ℎ] and 𝐼 lie in an interval of length
4ℎ at distance at least 6ℎ from zero. Hence 𝜇([𝑥 − ℎ, 𝑥 + ℎ]) ≤ (4ℎ + 𝑇 /36)/𝑎 0. The
mass of such base points 𝑥 is at most 𝑀 − 𝑎 0. For the other base points all pairs at
distance at most ℎ belong to 𝐽 2, 𝐽 = [𝑥 0 − 9ℎ, 𝑥0 + 9ℎ]. With 𝑣 = 𝜇(𝐽 ) this gives
𝑣2 ≥ 𝑅 + 2ℎ − 𝑇 − (𝑀 − 𝑎 0)(4ℎ + 𝑇 /36)/𝑎0.
--- PAGE 19 ---
RESTRICTED SPARSE RULERS 19
In particular 𝑎0 > 0.2744, 𝑣 > 0.639 and 1.5602 < 𝑀 < 1.5604 . There is mass outside
𝐽 since a measure supported there cannot supply lags above 18ℎ.
Three cosine moments. For 𝑗 = 1, 2, 3 , let 𝑢𝑗 be the expectation of cos(𝑗𝜃(𝑥 − 𝑥0))
under the normalised restriction to the complement of 𝐽 . Set
𝐵1 = 10−4, 𝐵 𝑗 = √𝑅 + 2 sin(𝑗𝜃)/(𝑗𝜃) (𝑗 = 2, 3), 𝑙 𝑗 = 1 − (9ℎ𝑗𝜃) 2/2.
Equation (7.3) gives the first amplitude bound. At the other frequencies ℜ ̂ 𝜎 ≤ 𝑅
gives | ̂ 𝜇(𝑗𝜃)| ≤ 𝐵 𝑗. On 𝐽 the rotated cosine is at least 𝑙𝑗. Consequently 𝑢𝑗 ≤
(𝐵𝑗 − 𝑣𝑙𝑗)/(𝑀 − 𝑣) . The right side decreases with 𝑣 because 𝐵𝑗 < 𝑀 𝑙𝑗. Substituting
𝑣 = 0.639 gives
𝑢1 < −0.692, 𝑢 2 < 0.099, 𝑢 3 < 0.119.
The checker starts from the bracket
4.493409457908 < 𝜃 < 4.493409457910.
The signs of 𝑥 cos 𝑥 − sin 𝑥 certify the endpoints. Its derivative −𝑥 sin 𝑥 is positive on
(𝜋, 3𝜋/2). The checker bisects the bracket using outward-rounded intervals and uses
the whole range 0 ≤ Δ ≤ 10 −8.
Finally let 𝑋 = cos(𝜃(𝑥 − 𝑥0)) under the same probability. Cauchy–Schwarz with
weight 1 + 𝑋 and functions 1, 2𝑋 − 1 gives
(𝑢1 + 𝑢2)2 ≤ (1 + 𝑢 1)(1 + 𝑢3),
since (1 + 𝑋)(2𝑋 − 1) = 𝑋 + (2𝑋 2 − 1) and (1 + 𝑋)(2𝑋 − 1) 2 = 1 + 4𝑋 3 − 3𝑋. The
left side exceeds 0.5932, whereas the right side is at most 0.308 ⋅ 1.119. Their difference
in these bounds is 6997/106 > 0. This contradicts the hypothesised mass. □
7.4. Simple zeros and asymmetry . Compact support gives more information than
the values of a Fourier transform on the real axis. The transform extends to the
complex plane, where a simple zero of an autocorrelation has to belong to just one of
its two factors. Figure 5 illustrates the pair of disks used to test symmetry.
ℜ𝑧
ℑ𝑧
217/20
3/2
−3/2
one zero of 𝐹 (𝑧)𝐹 (−𝑧)
its conjugate
Figure 5. The two disks of radius 2/5 are interchanged by conjugation.
Crosses show their centres. Below the symmetric mass threshold, each
contains one simple autocorrelation zero. Assigning the upper zero to
one factor assigns its conjugate to the other. A reflection-symmetric
measure would have a square transform and even multiplicities.
--- PAGE 20 ---
RESTRICTED SPARSE RULERS 20
Theorem 7.4 (A global lower bound and asymmetric minimisers) . Every feasible
measure has squared mass greater than 𝐾0 +1/20000. Every feasible measure symmetric
about a point has squared mass greater than 𝐾0 + 1/100. In particular
𝑐 > √𝐾0 + 1/20000 > 1.5602939647,
and no minimising measure is reflection symmetric.
Proof of Theorem 7.4. An entire function fixed by the differences. Let 𝑀 = ‖𝜇‖ , and
let 𝜈 be the probability obtained by centring 𝜇/𝑀 on [−1/2, 1/2]. Its transform
𝐹 (𝑧) = ∫ 𝑒𝑖𝑧𝑥 𝑑𝜈(𝑥) is entire by uniform convergence of the exponential series on
compact sets. Put 𝜅 = − cos 𝜃, so 𝐾0 = 2 + 2𝜅 , and let 𝜎 be the positive difference
residual from (7.3). Suppose that 𝑀 2 ≤ 𝐾0 + 𝛿. Then 0 ≤ Δ = 𝑀 2 − 𝐾0 ≤ 𝛿 , and
∫(1 − cos 𝜃𝑡) 𝑑𝜎(𝑡) ≤ 𝛿, |𝐹 (𝜃)| ≤ √𝛿/𝐾0.
Transforming the measure identity at a complex argument gives
ℎ(𝑧) = 1
2 𝑧𝑀 2𝐹 (𝑧)𝐹 (−𝑧) = sin 𝑧 + 1
2 𝑧 ∫ cos(𝑧𝑡) 𝑑𝜎(𝑡),
ℎ0(𝑧) = sin 𝑧 + 𝜅𝑧.
The residual is symmetric and has total mass 2𝜅 + Δ. These identities also hold at
zero by continuity.
A disk that traps one zero. Take 𝑤 = 𝑎 + 𝑖𝑏 , 𝑎, 𝑏 > 𝑟 > 0 , and consider |𝑧 − 𝑤| ≤ 𝑟 .
Put 𝐴 = 𝑎 + 𝑟 , 𝐵 = 𝑏 + 𝑟 , 𝑠 = 1/4 , 𝐷 = sin2(𝜃𝑠/2). For 0 < |𝑡| ≤ 1 one has
|1 − cos(𝑧𝑡)|
1 − cos(𝜃𝑡) ≤ 𝐻 ∶= max { (𝐴𝑠/2)2 + sinh2(𝐵𝑠/2)
𝐷 , cosh2(𝐵/2)
𝐷 } .
Indeed the numerator divided by two is sin2(ℜ(𝑧)𝑡/2) + sinh2(ℑ(𝑧)𝑡/2). On [0, 𝑠],
use | sin 𝑢| ≤ |𝑢| , convexity of sinh and concavity of sine on [0, 𝜃𝑠/2]. These give
a common factor (𝑡/𝑠)2 in the numerator bound and the denominator bound. On
[𝑠, 1] the denominator divided by two is at least 𝐷, since sin2(𝜃/2) > 𝐷 . Evenness
handles negative 𝑡, and the undivided inequality holds at zero. Thus |ℎ(𝑧) − ℎ0(𝑧)| ≤
(|𝑤| + 𝑟)𝛿(1 + 𝐻)/2 . The second derivative of ℎ0 is bounded on the disk in modulus
by cosh 𝐵. On its boundary compare ℎ(𝑧) to (cos 𝑤 + 𝜅)(𝑧 − 𝑤). By Rouché’s theorem
the disk contains exactly one zero counted with multiplicity whenever
| sin 𝑤 + 𝜅𝑤| + 1
2 𝑟2 cosh 𝐵 + 1
2 (|𝑤| + 𝑟)𝛿(1 + 𝐻) < 𝑟| cos 𝑤 + 𝜅|. (7.4)
For 𝑤 = 217/20 + 3𝑖/2 , 𝑟 = 2/5 , the interval certificate in Appendix B verifies (7.4)
with 𝛿 = 1/100 . A feasible measure has both endpoints in its support, since it supplies
positive mass in every terminal band of lags. Symmetry would therefore be about 1/2
and would give 𝐹 (−𝑧) = 𝐹 (𝑧). All zeros of 𝑧𝐹 (𝑧)2 in this disk have even multiplicity,
a contradiction. Lemma 7.2 gives 𝑈lin < 2.437 < 𝐾 0 + 1/100.
Allowing either factor at each zero. Now set 𝛿 = 1/20000 . The checker gives twelve
rational disks with positive real and imaginary parts satisfying (7.4). In each, one of
𝐹 (𝑧), 𝐹 (−𝑧) vanishes. Since 𝐹 (−𝑧) = 𝐹 ( ̄ 𝑧), the upper disk or its conjugate contains a
zero of 𝐹 . Reflection of the measure interchanges all the choices, so the first orientation
can be fixed to the upper disk. All choices in the other disks must still be considered.
If a zero lies within 𝑟 of 𝑎 + 𝑖𝑏 ′, where 𝑏′ = 𝑏 or −𝑏, integration along the line
segment to that zero gives
|𝐹 (𝑎 + 𝑖𝑏′)| ≤ ∫ 𝑒(𝑥) 𝑑𝜈(𝑥), 𝑒(𝑥) = 𝑟|𝑥| exp(−𝑏′𝑥 + 𝑟|𝑥|).
--- PAGE 21 ---
RESTRICTED SPARSE RULERS 21
The two real tests 𝑓(𝑥) = 𝑒 −𝑏′𝑥 cos(𝑎𝑥), 𝑒 −𝑏′𝑥 sin(𝑎𝑥) therefore each satisfy | ∫ 𝑓 𝑑𝜈| ≤
∫ 𝑒 𝑑𝜈. The initial tests cos(𝜃𝑥), sin(𝜃𝑥) have the constant allowance 𝑒 = √𝛿/𝐾0. For
each sign prefix in the certificate the printed integers 𝑢𝑗 satisfy
∑
𝑗
(𝑢𝑗𝑓𝑗(𝑥) − |𝑢𝑗|𝑒𝑗(𝑥)) > 0 (−1/2 ≤ 𝑥 ≤ 1/2). (7.5)
Integrating against the positive probability contradicts the allowances.
For completeness, the check on the continuous interval uses the following error bound.
On either side of zero, the contribution of a cosine–sine pair with coefficients 𝑝, 𝑞 has
second derivative of modulus at most
(|𝑝| + |𝑞|) ((𝑎2 + 𝑏2)𝑒|𝑏|/2 + 𝑟𝑒(|𝑏|+𝑟)/2(2(|𝑏| + 𝑟) + (|𝑏| + 𝑟) 2/2)) .
Differentiate the complex exponential for the first term and |𝑥|𝑒−𝑏′𝑥+𝑟|𝑥| separately on
each half for the second. Add (|𝑢1| + |𝑢2|)𝜃2 for the initial pair. If the sum of these
bounds is 𝐶, the secant error on an interval of length 𝑙 is at most 𝐶𝑙2/8. The checker
bisects until both endpoint lower bounds exceed that error. It verifies (7.5) and checks
that every sign word beginning with the chosen orientation has a certified prefix. This
excludes the entire mass range in the first assertion. Apply the result to the attaining
measure in Theorem 5.1 to obtain the strict bound on 𝑐. □
Corollary 7.5 (Separation from the reflected law) . Suppose 𝜇 is feasible with 𝑀 2 ≤
𝐾0 + 0.0024, a range containing all minimisers. Normalise it to a probability on [0, 1].
For every coupling of that probability with its reflection in 1/2, the mean displacement
𝔼|𝑋 − 𝑌 | exceeds 1/100.
Proof of Corollary 7.5. Use the first, larger disk in the proof of Theorem 7.4 at 𝛿 =
0.0024. Let 𝑔 > 0 be the right side minus the left side of (7.4), and set 𝑅 = |𝑤| + 𝑟 .
On the boundary |𝐹 (𝑧)𝐹 (−𝑧)| ≥ 2𝑔/(𝑅(𝐾 0 + 𝛿)). Write 𝐺 = (𝐹 (𝑧) + 𝐹 (−𝑧))/2 and
𝐸 = (𝐹 (𝑧) − 𝐹 (−𝑧))/2 . Since 𝐺2 − 𝐹 (𝑧)𝐹 (−𝑧) = 𝐸 2, there is a boundary point with
|𝐸|2 ≥ |𝐹 (𝑧)𝐹 (−𝑧)|. Otherwise Rouché’s theorem would give the square 𝐺2 one zero
counted with multiplicity. On the centred interval 𝑥 ↦ 𝑒 𝑖𝑧𝑥 has Lipschitz constant at
most 𝑅 exp((𝑏 + 𝑟)/2). Integrating its increments over the centred coupling gives
𝔼|𝑋 − 𝑌 | ≥ √8𝑔/(𝑅(𝐾0 + 𝛿))
𝑅 exp((𝑏 + 𝑟)/2) > 1/100.
The same disk certificate verifies the last strict inequality. □
Proof of Theorem 7.1. By Theorem 5.1 there is a feasible measure of mass 𝑐. Applying
Theorem 7.4 to this minimiser gives 𝑐2 > 𝐾 0 + 1/20000. Lemma 7.2 constructs a
feasible measure of squared mass 𝑈lin and proves that every feasible scaling of its profile
has mass strictly greater than 𝑐. Thus 𝑐2 < 𝑈lin. The checkers round the square roots
of both endpoints outwards. □
7.5. The circle decomposition of Y ang and Liao. Yang and Liao assert 𝑑∗ > 2.4421
for the unrestricted squared constant in Theorem 1.3 and deduce the same lower bound
for the restricted constant in (5.2) [ 15]. A positive residual in an autocorrelation need
not have a positive convolution factor dominated by the original measure. We test
the inference from their (4.3) to (4.4) with the very background and parameter range
in that argument. This particular test of their decomposition was proposed in the
follow-up review [17].
Map the line to the circle by 𝜋𝜃(𝑥) = 𝑒 𝑖𝜃𝑥. Use Chen and Gu’s published normal-
isation 𝜇0/√𝛾. Write 𝑚 for its image, 𝑀 = 𝑀 0/√𝛾 for its mass, and 𝐴 = 𝑎/ √𝛾 for
--- PAGE 22 ---
RESTRICTED SPARSE RULERS 22
its unique atom, at angle zero. The remaining mass is absolutely continuous on the
arc [𝜃𝑏, 𝜃]. A group homomorphism takes convolution to convolution and reflection to
inversion. Feasibility therefore gives
𝜎 = 𝑚 ∗ ̃ 𝑚 − (𝜋𝜃)∗(Leb |[−1,1]) ≥ 0, 𝑧 =
√
𝑀 2 − 2 > 0.
Set 𝜈 = (𝜋 𝜃)∗(Leb |[−1,1]/2), 𝜁 = 𝜎/𝑧 2, 𝛽 = 𝑧/𝑀 . These are the prescribed background,
residual probability and weight in their decomposition (4.3),
(𝑚/𝑀 ) ∗ ̃(𝑚/𝑀 ) = (1 − 𝛽 2)𝜈 + 𝛽 2𝜁.
Indeed 𝛼 = 𝑀 2 − 2 − 0.0077 is in (0.426768, 0.434468) and 0.422451 < 𝛽 < 0.425506 ,
as in (4.1)–(4.2).
In (4.4) the proposed mixture has the form 𝑚/𝑀 = (1 − 𝛽)𝜂 + 𝛽𝜅 , with 𝜂, 𝜅 positive
probabilities and 𝜅 ∗ ̃ 𝜅 = 𝜁 as used in (4.5). It would give 𝜆 = 𝑀 𝛽𝜅 ≤ 𝑚 of mass 𝑧
with 𝜆 ∗ ̃𝜆 = 𝜎 . The background is atomless because the inverse image of a circle point
in [−1, 1] is finite. Convolution with an atomless factor is atomless by Fubini’s theorem.
Only the atom paired with itself contributes to the residual atom at the identity. Thus
𝜎({1}) = 𝐴 2, and, since 𝜆 ≤ 𝑚 , the mass of 𝜆 at the identity must be exactly 𝐴. The
rest, of mass 𝑧 − 𝐴, lies on the same separated arc. The two cross terms force
∫(1 − cos 𝑦) 𝑑𝜎(𝑦) ≥ 2𝐴(𝑧 − 𝐴)(1 − cos(𝜃𝑏)) > 0.010.
Here the minimum on the arc is at an endpoint, and the checker compares both
endpoints. But the first Fourier coefficient of the background of mass two is 2 sin 𝜃/𝜃,
giving the upper bound 𝑀 2 − 𝐾0 − |̂ 𝑚(1)|2 ≤ 𝑀 2 − 𝐾0 < 0.0024 for that same integral.
Appendix B checks both strict comparisons.
Thus the measure identity and the specified background do not imply the proposed
factorisation. Using any additional property of discrete weak limits in this step would
require a separate proof. For the numerical theorem the contradiction follows from
Theorem 1.1 and the certified profile. Every restricted ruler is an unrestricted basis, so
𝑑∗ ≤ 𝜌 ≤ 𝑈 CG < 2.4421.
Consequence for Wichmann rulers. Wichmann’s complete family [ 14, 13] gives 𝑐 ≤
√
3.
For the standard family with integer parameters 𝑟, 𝑠 ≥ 0 the number of marks is
𝑘 = 4𝑟 + 𝑠 + 3 and the span is 𝑁 = 4𝑟(𝑟 + 𝑠 + 2) + 3(𝑠 + 1) . Thus 𝑘2 + 𝑘 − 2 − 3𝑁 =
(2𝑟 − 𝑠 + 1)2, with asymptotic squared cost three at 𝑠 = 2𝑟 + 1 . Theorem 7.1 rules out
𝑐 =
√
3. For example, choose a fixed 𝐶 between 𝑈lin and three. At arbitrarily large
𝑁 the constructed ruler has 𝑘2 ≤ 𝐶𝑁 , where 𝑘 → ∞ since (𝑘
2) ≥ 𝑁 . Its span exceeds
(𝑘2 + 𝑘 − 2)/3 for all large 𝑘, so a longest ruler with that many marks cannot always
belong to the standard Wichmann family. An independent construction already gives
|𝐴|2/𝑁 ≤ 374/125 < 3 beyond every span threshold [ 16]. Its Lean proof, including the
fixed numerical margin, is reproduced in the appendices.
References
[1] T. Banakh and V. Gavrylkiv. Difference bases in cyclic groups. J. Algebra Appl. 18 (2019),
1950081.
[2] A. Bernshteyn and M. Tait. Improved lower bound for difference bases. J. Number Theory 205
(2019), 50–58.
[3] T. F. Bloom (ed.). Erdős Problem 170, the sparse ruler problem. Erdős Problems, accessed 27
November 2026.
[4] S. Chen and E. Gu. An improved lower bound for the minimum-autocorrelation constant.
arXiv:2610.18888v1 (2026).
--- PAGE 23 ---
RESTRICTED SPARSE RULERS 23
[5] NIST Digital Library of Mathematical Functions. Incomplete gamma functions at positive integer
shape, Eq. 8.4.7.
[6] J. de Dios Pont and J. Madrid. On classical inequalities for autocorrelations and autoconvolutions.
arXiv:2106.13873 (2021).
[7] P. Erdős and I. S. Gál. On the representation of 1, 2, … , 𝑁 by differences. Proc. Kon. Ned. Akad.
Wetensch. 51 (1948), 1155–1158.
[8] The Formal Conjectures Authors. Erdős Problem 170. Formal Conjectures, revision d8d031d4,
Apache 2.0.
[9] N. Kravitz. Generalized difference sets and autocorrelation integrals. Acta Arith. 199 (2021),
199–219.
[10] J. Leech. On the representation of 1, 2, … , 𝑛 by differences. J. London Math. Soc. 31 (1956),
160–169.
[11] J. Madrid and J. P. G. Ramos. On optimal autocorrelation inequalities on the real line.
arXiv:2003.06962v2 (2020).
[12] I. Z. Ruzsa. Solving a linear equation in a set of integers I. Acta Arith. 65 (1993), 259–282.
[13] A. Saarela and A. Vanhatalo. A connection between unbordered partial words and sparse rulers.
Electron. J. Combin. 33 (2026), P1.40.
[14] B. A. Wichmann. A note on restricted difference bases. J. London Math. Soc. 38 (1963), 465–466.
[15] S. Yang and Q. Liao. The lower bound for difference bases (in Chinese). Sci. Sin. Math. 52 (2022),
1237–1254.
[16] A strict upper bound for restricted sparse rulers. Earlier manuscript and Lean development, 18
November 2026.
[17] Review of the transfer theorem, series and numerical bounds. Project issue 1, follow-up comment,
21 November 2026.
Appendix A. Proof and verification guide
The Lean predicate SparseRulers.IsRuler N A bounds every mark by 𝑁 and
requires 𝑎, 𝑎 + 𝑑 ∈ 𝐴 for each positive 𝑑 ≤ 𝑁 . The project uses natural-number marks
and ordinary integer height differences in the intermediate cylinders. The pinned
Formal Conjectures statement [ 8] admits sets in the powerset of {0, … , 𝑁 } and also
asks for distance zero. At positive spans the predicates agree. A positive natural
subtraction witness is an ordinary difference witness, and every ruler of positive span
has a mark for zero. At span zero the local predicate also admits the empty set, whereas
the reference admits just {0}. The local proof in Bridge.lean checks these statements
directly. The upstream answer and limit placeholders are outside the Lean imports.
Result and proof Evidence and scope
Feasible measure to complete
ruler, Theorem 1.1 (Sections 2–4)
feasible_to_rulers and hasSquaredCost_of_feasible
in the namespace SparseRulers. Lean proves the full
forward direction, including the threshold and the cost
tolerance.
All spans, converse and
minimum, Theorem 5.1
Lean proves Reference.tendsto_ruler_minimum and
Reference.rulerConstant_eq_inf for the upstream
minimum and the full feasible class. The text proves
attainment by weak compactness.
Series and error, Theorem 6.1 Lean proves PolynomialFormula.ruler_minimum_exact
and PolynomialFormula.truncation for both literal
coefficient extractions. It proves their equivalence to (6.4)
and the signed errors 4/𝑡 and 3/𝑡. Sage recovers 𝑆4
1 by
extraction, direct integration and the positive recurrence.
--- PAGE 24 ---
RESTRICTED SPARSE RULERS 24
Result and proof Evidence and scope
Short factorial moments,
Proposition 6.3
The two-parameter bounds and absolute convergence are
proved in the text. Sage checks the symbolic occupancy
identity on a three-class example and the exact reduced
degrees at 𝑡 = 2, 3 .
Rational coefficients and a bound
in units of 𝑐, Proposition 6.4
Lean proves IntegerSeries.ruler_minimum_series,
from the reference minimum to the finite scan and its
dyadic sum. An exact count on eight sites gives 𝑍2 = 9/16.
Numerical enclosure,
Theorem 7.1
The upper witness has rational ordinates and a cubic
Bernstein certificate. The lower bound uses twelve complex
disks and interval certificates for all factor orientations.
The text supplies the measure arguments connecting both
tests to 𝑐.
Asymmetry of every minimiser,
Theorem 7.4
A single certified simple zero excludes a square difference
transform. The same disk bounds the mean displacement
under reflection in Corollary 7.5.
Minimiser conditions,
Propositions 5.2 and 5.3
Variation, separation and endpoint repair in the text. An
integer count of constant cubic pieces excludes every
rescaling of the piecewise-linear witness. The extremiser
itself remains unknown.
Circle decomposition, Section 7.5 The same checker bounds the two incompatible moments
in the measure argument.
Fixed discrete margin
374/125 [16]
Independent Lean theorem
restricted_rulers_fixed_margin, for every threshold.
Appendix D supplies the additional sources for this
numerical result.
Numerical output. The linear-profile checker gives the fraction in (7.1) and an upper
coefficient beginning 1.561017821620 …. The zero test verifies 15 sign prefixes on
3,204 real intervals and gives a lower endpoint beginning 1.560293964746 …. The
Chen–Gu checker reports degrees 21, 21, 11, 0. Its circle test gives a forced moment
above 0.0106602 and an available moment below 0.0023107. The series checker gives
𝑆4
1 = 27426452
3114293325 . The projection example uses two matchings over 𝔽5 and exhausts the
156 kernels of surjections from dimension four to dimension three. In 39,000 row–label
cases the designated pairs miss a fraction 24/125. Lemma 3.1 and its Lean proof give
the general estimate over all linear maps. Local searches suggested the profile and
separating weights. The stated bounds use the printed independent checks of the
resulting witnesses.
An elementary route to all spans. The formal proof replaces the prime number
theorem in Section 5 by dense products of explicit cyclic bases. Here are the ingredients.
Arbitrarily large integers 𝑗 admit two primes 𝑝, 𝑞 in [𝑗8, (𝑗 + 1)8) separated by at least
𝑗6. Otherwise each sufficiently late block contains at most 𝑗6 primes and contributes
at most 𝑗−2 to the sum of prime reciprocals, contradicting its divergence.
Put 𝑏 = (𝑝 − 1)𝑝, 𝑑 = (𝑞 − 1)𝑞, 𝑚 = 16𝑗 2. Then 𝑑/𝑏 → 1 along these blocks. For
large 𝑗, 𝑝 ≤ 2𝑗 8, so 𝑑/𝑏 ≥ 𝑞/𝑝 ≥ 1+1/(2𝑗 2) and (𝑑/𝑏)𝑚 ≥ 9. For every sufficiently large
𝑋, Bertrand’s postulate applied at ⌊√⌊𝑋/𝑏𝑚⌋/2⌋ supplies a prime 𝑟 ≥ 𝑗 8 such that,
with 𝑣 = (𝑟 − 1)𝑟 , 𝑣𝑏𝑚 ≤ 𝑋 ≤ 8𝑣𝑏 𝑚. Indeed 𝑟 ≤ √𝑋/𝑏𝑚 and ⌊√⌊𝑋/𝑏𝑚⌋⌋ + 1 ≤ 2𝑟 .
Thus 𝑣𝑏𝑚−𝑖𝑑𝑖 for 0 ≤ 𝑖 ≤ 𝑚 bracket 𝑋 and successive terms have ratio 𝑑/𝑏.
--- PAGE 25 ---
RESTRICTED SPARSE RULERS 25
For each prime factor period, Lemma 4.1 gives a digit count divided by the square
root of the period of at most 1 + 16/𝑗4. Two cyclic bases with periods 𝐵, 𝐷 give one of
period 𝐵𝐷 by taking digits 𝑥 + 𝐵𝑦. Once a low-digit difference represents the residue
modulo 𝐵, its carry fixes a single residue for the high digits modulo 𝐷. The costs
therefore multiply. The product of 𝑚+1 normalised costs is at most (1+16/𝑗 4)𝑚+1 → 1.
This proves CyclicBasis.dense_periods.
For a seed of span 𝑠 and 𝑘 marks, use a period close below 𝑁 /(𝑠 + 1) and repair
all 𝑁 − 𝑠𝐵 final distances. The bound in AllSpans.lean is 𝐹 (𝑁 )/
√
𝑁 ≤ (𝑘 + 7)/ √𝑠
eventually for each fixed seed. The infimum of these seed costs is at most (𝐹 (𝑁 )+7)/
√
𝑁
at each span, and hence equals the limit. For the converse, smooth a ruler’s marks
into 𝑁 + 1 adjacent cells. The interpolation of its lag counts gives level one after
normalisation on the interior. An atom and a final strip repair the remaining band,
exactly as in Theorem 6.1. The resulting feasible mass is at most (𝐹 (𝑁 ) + 2)/
√
𝑁 + 1 .
Letting 𝑁 grow and applying the formal forward transfer gives the stated infimum
identity.
Reconstruction and execution. The listings reproduce the project inputs. Use
Lean 4.24.0 with Lake 5.0.0, mathlib v4.24.0 and SageMath 10.10. The printed Lake
manifest pins all nine packages, including mathlib at revision
f897ebcf72cd16f89ab4577d0c826cd14afaafc7.
For extraction use Poppler’s pdftotext (tested with 26.11.0), a POSIX shell, awk and
sha256sum. For a first Lean installation, Git, Elan and access to the pinned standard
packages and their cache are required.
Recovering the files from these pages. In an empty directory, set pdf to the path of this
PDF. The four digits in each source gutter are the line number. A plus sign continues
that logical line. The following commands read the printed rows, join continuations
and check the bytes against each file’s printed SHA-256 digest.
pdftotext -enc UTF-8 -raw -nopgbrk "$pdf" paper.txt
mkdir -p exact-constant SparseRulers
awk '$1=="FILE" {take=($2=="exact-constant/recover.awk")}
take && /^[0-9][0-9][0-9][0-9]\|/ {print substr($0,6)}' \
paper.txt > recover.awk
awk -f recover.awk paper.txt
sha256sum -c proof.sha256
The first awk command copies the recovery program in Appendix B, whose lines fit on
single rows. With the recovered files in place, run
lake exe cache get
lake build
sage exact-constant/check-enclosure.sage
sage exact-constant/check-series.sage
sage exact-constant/check-projection.sage
sage exact-constant/check-linear-profile.sage
sage exact-constant/check-zero-disks.sage
sage exact-constant/check-examples.sage
sage exact-constant/check-integer-grid.sage
With the pinned dependencies in .lake/packages, begin with lake build . To select
the end-to-end factorial theorem, run lake build PolynomialFormula . Its imports
include the rational series, both polynomial identities, the all-span infimum identity
and the forward transfer. The axiom reports for these theorems and the independent
fixed-margin theorem list propext, Classical.choice and Quot.sound.
--- PAGE 26 ---
RESTRICTED SPARSE RULERS 26
Rebuilding the illustrated PDF. The attached archive contains the typesetting and
vector figure sources. With the printed verification files recovered, use Poppler, GNU
tar and coreutils, TeX Live 2026, LuaLaTeX, latexmk, Latin Modern and JuliaMono.
From the reconstruction directory run
pdfdetach -savefile typesetting.tar -o typesetting.tar "$pdf"
tar -xf typesetting.tar -C exact-constant
sh exact-constant/build-paper.sh
cmp "$pdf" exact-constant/constant.pdf

## Appendices B–D (Pages 27–164 of `paper.pdf`)

Appendices B–D in `paper.pdf` contain the complete SHA-256-indexed recovery script (`exact-constant/recover.awk`), all seven SageMath 10.10 numerical certificate checkers, and all Lean 4.24.0 + Mathlib formalization modules (plus the embedded `typesetting.tar` source archive). See `paper.txt` for the complete verbatim text extraction of all 164 pages.
