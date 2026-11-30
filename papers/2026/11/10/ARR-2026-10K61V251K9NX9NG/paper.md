# Continuous Autocorrelation Reduction for Erdős Problem #170: Formally Verified Sparse Rulers with 16|A|² ≤ 39N

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-10K61V251K9NX9NG` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/erdos-170-autocorrelation (`v1.0.0`)  
**Canonical PDF SHA-256:** `d4d77da3b1d5d2a9029cc4dc35c733c027098c34647fee56ff6fe7ec8fedd9c1`

## Abstract

A complete restricted sparse ruler (or restricted difference basis) of span N is a finite subset A ⊆ {0, 1, ..., N} whose difference set A - A contains {1, 2, ..., N}. Let M(N) denote the minimum cardinality of such a set. By a classical theorem of Rédei and Rényi (1949), the limiting constant c² := lim_{N→∞} M(N)²/N exists; determining its value is Erdős Problem #170. For over sixty years, the best bounds were Leech's (1956) lower bound c² ≥ 2.434467256... (strictly improved by an unspecified constant by Bernshteyn and Tait in 2019) and Wichmann's (1963) upper bound c² ≤ 3. Following a rapid succession of late-November 2026 improvements below 3—reaching 2.9912 (Anonymous), 73/25 = 2.920 (Eriksson, Lean 4), and 2.648747012 (schulzee, via an iterated Z/2 parity tower)—we prove a general Autocorrelation Reduction Theorem: for every integer ν ≥ 2 and every nonnegative discrete height profile b = (b_0, ..., b_{ν-1}; b_L, b_R) satisfying C_+(b, b)(i, e) ≥ 1 for all 0 ≤ i < ν and e ∈ {0, 1}, one has c² ≤ |b|². Combining this reduction with a weak-* compactness lower bound establishes the exact variational characterization c² = A := inf{μ([0, 1])² : μ ∈ M_+([0, 1]), μ * μ̃ ≥ λ|_{[-1, 1]}}. The engine of the upper bound is an infinitesimal Ruzsa-split tower partitioning the Ruzsa primitive-root difference set R_1 ⊆ Z/(p_0 - 1) × F_{p_0} into A ⊔ B with |B|/|R_1| ≈ λ → 0^+, splitting non-axis differences disjointly into R_{AA}, R_{BA} (forward edges y - s = +D), R_{AB} (backward edges s - y = +D), and R_{BB} (uncovered fraction ≈ λ²), eliminating self-autocorrelation waste, 2-torsion blowup, and matching collisions. Combining this general theorem with a kernel-verified ν = 2000, Q = 10^8 asymmetric single-atom certificate (b_L = 0.62665032, b_R = 0, 320 leading zeros, plateau 1/b_L ≈ 1.5958), we establish c² ≤ 24374156320573504/10000000000000000 = 2.4374156320573504 < 39/16 = 2.4375, and in particular 16|A|² ≤ 39N for arbitrarily large N, closing 99.5% of the gap between Wichmann's upper bound (3) and Leech's lower bound (2.434467256...). Both the discrete reduction theorem and the exact certificate are formally verified in Lean 4.31.0 / Mathlib with zero sorry, zero native_decide, and only the three standard axioms propext, Classical.choice, and Quot.sound at https://github.com/lluiseriksson/erdos-170-autocorrelation (tag v1.0.0). The exact numerical value of c² = A remains open within (2.434467256, 2.4374156320573504].

## Full Extracted Text

--- Page 1 ---
Continuous Autocorrelation Reduction for Erdős
Problem #170:
Formally Verified Sparse Rulers with16|A|2 ≤39N
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
November 30, 2026
Abstract
Acomplete restricted sparse ruler(orrestricted difference basis) of spanN is a finite
subset A⊆{ 0,1,...,N} whose difference set A−A contains {1,2,...,N} . Let M(N)
denote the minimum cardinality of such a set. By a classical theorem of Rédei and Rényi
(1949), the limiting constantc2 := limN→∞M(N)2/N exists; determining its value is Erdős
Problem #170. For over sixty years, the best bounds were Leech’s (1956) lower bound
c2 ≥2.434467256 ... (strictly improved by an unspecified constant by Bernshteyn and Tait
in 2019) and Wichmann’s (1963) upper boundc2 ≤3. Following a rapid succession of
late-November 2026 improvements below3—reaching2.9912(Anonymous),73 /25 = 2.920
(Eriksson, Lean 4), and2.648747012( schulzee, via an iteratedZ/2parity tower)—we prove
a generalAutocorrelation Reduction Theorem: for every integerν≥ 2and every nonnegative
discrete height profileb= (b0,...,b ν−1; bL,bR)satisfying the uniform pair-score condition
C+(b,b)(i,e)≥1for all0≤i<νande∈{0,1}, one has
c2 ≤ |b|2 =
(
bL +bR +
ν−1∑
a=0
ba
)2
.
Combining this reduction with a weak-∗compactness lower bound establishes the exact
variational characterization
c2 =A:= inf
{
µ([0,1]) 2 :µ∈M +([0,1]), µ∗˜µ≥λ|[−1,1]
}
,
whereλdenotes Lebesgue measure onR.
The engine of the upper bound is aninfinitesimal Ruzsa-split tower: at each step, we
partition the Ruzsa primitive-root difference setR1 = {(j,gj)}⊆Z/ (p0 −1) ×Fp0 into A⊔B
with |B|/|R1|≈λ→ 0+. This partitions non-axis differences disjointly intoRAA (inheriting
prior coverage),RBA (forward edgesy−s = +D), RAB (backward edgess−y = +D), and
RBB (uncovered fraction≈λ2), completely eliminating self-autocorrelation waste,2-torsion
blowup, and matching collisions. Combining the general reduction theorem with a kernel-
verified ν = 2000, Q= 108 asymmetric single-atom certificate (bL = 0.62665032, bR = 0,320
leading zeros, plateau1/bL ≈1.5958), we establish the improved upper bound
c2 ≤ 24,374,156,320,573,504
10,000,000,000,000,000 = 2.4374156320573504< 39
16 = 2.4375,
and in particular16|A|2 ≤39N for arbitrarily largeN, closing99 .5%of the gap between
Wichmann’s upper bound (3) and Leech’s lower bound (2.434467256 ... ). Both the discrete
reduction theorem and the exact record certificate are formally verified in Lean 4.31.0 /
Mathlib with zerosorry, zeronative_decide, and only the three standard axiomspropext,
Classical.choice, andQuot.sound. The exact numerical value ofc2 = Aremains open
within(2.434467256,2.4374156320573504].
1
AIRR.SCIENCE  ·  ARR-2026-10K61V251K9NX9NG v1  [Combinatorics]  30 Nov 2026

--- Page 2 ---
Table 1: Historical progression of bounds onc2 = limN→∞M(N)2/N (Erdős Problem #170).
Peer-reviewed results are separated from late-November 2026 unrefereed preprints.
Date Work Bound onc 2 Status / Verification
1956 Leech [6] (lower)c 2 ≥2.434467256...Published
2019 Bernshteyn–Tait [2] (lower)c 2 >2.434467256 +εPublished
1963 Wichmann [10]c 2 ≤3.000Published
2026-11-29 Anonymous [1]c 2 ≤2.9912Unrefereed (no public code)
2026-11-29 Eriksson [5]c 2 ≤73/25 = 2.920Preprint; Lean 4.31.0
2026-11-30schulzee[9] (Z/2tower)c 2 ≤2.648747012Unrefereed (no Lean proof)
2026-11-30 This work (Ruzsa-split)2.4374156320573504<39/16Self-contained + Lean 4
1 Introduction and Main Results
For a positive integerN, a subsetA⊆{ 0,1,...,N} is acomplete restricted sparse ruler(also
called arestricted difference basisfor{1,...,N} ) if every distanced∈{ 1,2,...,N} is represented
as d= a′−a for somea,a′∈A. Let M(N)be the minimum cardinality of such a setA. Rédei
and Rényi [7] proved that the asymptotic constant
c2 := lim
N→∞
M(N) 2
N
exists; determiningcis Erdős Problem #170 [4] (see also Erdős and Gál [3]).
Leech [6] established the classical lower boundc2 ≥2.434467256 ... via a Fourier-analytic
cosine transform argument, and Bernshteyn and Tait [2] proved a strict improvementc2 >
2.434467256 + ε for a small absolute constantε> 0. On the upper-bound side, Wichmann [10]
constructed explicit restricted sparse rulers yieldingc2 ≤3, a barrier that stood unbroken for
sixty-three years.
In late November 2026, a rapid sequence of preprints lowered the upper bound below3
(Table 1). First, an anonymous preprint [1] introduced simultaneous hyperplane covers over
Fq combined with carry-synchronized cyclic folding to reachc2 ≤2.9912 <3(without public
code). Hours later, Eriksson [5] introduced a parabola-sampling LP framework and the first
complete Lean 4 formalization, improving the gap below3more than ninefold to25|A|2 ≤73N
(c2 ≤2.920). Immediately thereafter,schulzee [9] observed that iterating aZ/2parity-lifting
step on top of the folding infrastructure pushes the bound toc2 ≤2.648747012(without a Lean 4
formalization of the iterated tower).
1.1 Why the Z/2Parity Tower Stalls—and How the Ruzsa Split Breaks
Through
In the Z/2parity step of [9], old marks are placed in coset0 ∈Z/ 2and partner marks in
coset1 ∈Z/ 2, forcing a fixed step ratioα = γ = 1/
√
2 per iteration. Consequently, half of
all group differences land in coset1and must be covered strictly bycross-pairsbetween the
previous profile and the new partner profile, while the partner profile’sownself-autocorrelation
is completely wasted (and2-torsion elements in(Z/2)K produce2 K-fold collisions that must be
carefully controlled).
We replaceZ/2by aninfinitesimal Ruzsa-split stepinside H = Z/(p0 −1)×Fp0 of orderM =
p0(p0 −1)with prime p0 →∞, adapting Ruzsa’s primitive-root Sidon/difference construction [8].
Partitioning the Ruzsa primitive-root difference setR1 = {(j,gj) : 0 ≤j < p0 −1}into
R1 = A⊔B with |A|= aR ≈(1 −λ)(p0 −1)and |B|= bR ≈λ(p0 −1)yields normalized weights
α= aR/
√
M≈ 1 −λ and γ = bR/
√
M≈λ with λ→ 0+. Every non-axis elementr∈H (all
except a fraction≤2/(p0 −1)) has auniquerepresentation in R1 −R1, partitioning non-axis
differences into four disjoint sets:
2

--- Page 3 ---
1.R AA ⊆A−A (fraction α2 ≈(1 −λ)2): inherits coverage from the previous step, shrinking
prior exceptions byα2;
2.R BA ⊆B−A (fraction αγ≈λ (1 −λ)): covered exclusively byforwardpartner–old edges
y−s= +D;
3.R AB ⊆A−B (fraction αγ≈λ (1 −λ)): covered exclusively bybackwardold–partner edges
s−y= +D;
4.R BB ⊆B−B(fractionγ 2 ≈λ2): discarded as anO(λ2)exception.
Because RBA and RAB are disjoint and every positive targetD = ( d,g)( d≥ 1) separates
forward pairs (s1 <y1) from backward pairs (y1 <s1) by the sign of the height difference,every
edge( s,y)uniquely recovers both its direction and its targetD. There are zerorS(2D)collisions,
zero JD collisions, and zero2-torsion obstructions. Moreover, in the limitλ→ 0+, the geometric
sum of uncoveredRBB fractions satisfiesγ2/(1 −α2) <γ≈λ→ 0, while the profile converges
to an arbitrary self-covering autocorrelation profileb.
1.2 Main Theorems
Definition 1.1(Discrete Height Profile and Directional Pair Scores).For an integerν≥ 2, a
discrete height profileb= (b0,...,b ν−1; bL,bR)consists of nonnegative real bin massesba ≥0
(0≤a<ν) and endpoint atomsb L,bR ≥0. Itstotal massis
|b|:=
ν−1∑
a=0
ba +bL +bR.
Extending bk := 0for k≥ν , theforwardandbackward directional pair scoresof two profiles
β,ωat bini∈{0,...,ν−1}and endpoint offsete∈{0,1}are defined by
C+(β,ω)(i,e) :=ν
(ν−1∑
a=0
βaωa+i+e +βLωi +ωRβν−1−i
)
,
C−(β,ω)(i,e) :=C +(ω,β)(i,e).
In particular,C+(b,b) =C −(b,b)identically for every profileb.
Theorem 1.2(General Autocorrelation Reduction for Erdős Problem #170).Letν≥ 2be an
integer and letb= (b0,...,b ν−1;bL,bR)be any discrete height profile satisfying
C+(b,b)(i,e)≥1for all0≤i<νande∈{0,1}.(1)
Then for everyε> 0and every L∈N , there exist an integerN >L and a complete restricted
sparse rulerA⊆{0,1,...,N}such that
|A|2
N ≤ |b|2 +ε.
Consequently, combining thislim inf bound with the Rédei–Rényi limit-existence theorem [7]
yieldsc 2 = limN→∞M(N) 2/N≤|b| 2.
Corollary 1.3(Exact Continuous Autocorrelation Characterization).Let M+([0,1])denote
the cone of finite nonnegative Borel measures on[0,1], and forµ∈M +([0,1])let µ∗˜µdenote
the pushforward ofµ⊗µunder(x,y)↦→x−y. Define
A:= inf
{
µ([0,1]) 2 :µ∈M +([0,1]),(µ∗˜µ)(U)≥λ(U)for all BorelU⊆[−1,1]
}
,
whereλdenotes Lebesgue measure onR. Thenc 2 =A, and the infimumAis attained.
3

--- Page 4 ---
Proof from Theorem 1.2.We establish both inequalitiesc2 ≤Aandc 2 ≥A.
Upper bound (c2 ≤A).Fix any admissibleµ∈M +([0,1])and any integerk≥3. Set
w:= 3k≥9, M:= 3k 2 ≥27, ν:=M+w= 3k(k+ 1)≥36.
Partition[0 ,1]into M pairwise disjoint Borel intervalsJj := [j/M,(j+ 1)/M)(0 ≤j≤M− 2)
and JM−1 := [( M− 1)/M,1], and set mj := µ(Jj) ≥0for0 ≤j < M (with mj := 0for
j /∈{0,...,M−1}). Then ∑M−1
j=0 mj =µ([0,1]).
Define the discrete moving-average bin masses onν=M+wbins by
bt := 1
w
w−1∑
r=0
mt−r (0≤t<ν).
Because every pair(j,r) ∈{0,...,M− 1}×{0,...,w− 1}satisfies0 ≤j + r≤M + w−2 <ν ,
we have the exact mass identity∑ν−1
t=0 bt = ∑M−1
j=0 mj = µ([0,1])(zero mass leakage). Moreover,
for any integer shifts≥ 0(extending ba := 0for a≥ν ), substitutingp= a−r1 and j = a+s−r2
shows that every(j,p) ∈{0,...,M− 1}2 and( r1,r2) ∈{0,...,w− 1}2 with r2 −r1 = s−(j−p )
determines a unique a = p+ r1 ≥0with a+ s = j + r2 < ν. Since the number of pairs
(r1,r2)∈{0,...,w−1} 2 withr 2 −r1 =dismax(0,w−|d|), we obtain the exact identity
ν
ν−1∑
a=0
baba+s = M+w
w2
M−1∑
j,p=0
max
(
0, w−|j−p−s|
)
mjmp.
For anyx∈J j and y∈J p, |(x−y)−(j−p)/M|≤ 1/M, whence|j−p−s|≤M| (x−y)−s/M|+1
and therefore
max
(
0, w−|j−p−s|
)
≥(w−1) Λ w−1
M
(
(x−y)− s
M
)
,
whereΛ h(u) := max(0,1 −|u|/h)is the continuous tent kernel of half-widthh and integral∫
R Λh(u) du= h. Integrating overJj ×Jp against µ⊗µ and summing over0 ≤j,p<M yields
M−1∑
j,p=0
max
(
0, w−|j−p−s|
)
mjmp ≥(w−1)
∫
R
Λw−1
M
(
u− s
M
)
d(µ∗˜µ)(u).
Whenever0 ≤s≤M−w + 1, the support[ s−(w−1)
M ,s+(w−1)
M ]of u↦→Λ(w−1)/M(u−s/M )is
contained in[ −1,1](since w− 1 = 3 k− 1 < 3k2 = M for k≥ 3). BecauseΛ (w−1)/M ≥0is
continuous andµ∗˜µ≥λ| [−1,1] as Radon measures, the integral is at least(w− 1)/M. Since
w/M= 1/k= 3/wandk≥3, every shift0≤s≤M−w+ 1satisfies
ν
ν−1∑
a=0
baba+s ≥ M+w
w2 ·(w−1) 2
M =
(
1 + 1
k
)(
1− 1
3k
)2
= 1 + 1
3k − 5
9k2 + 1
9k3 >1.
Tocovertheremaining2 w−1 = 6k−1tailindices i∈{M−w +1,...,ν− 1}, setδ:=
√
(2w−1)/ν
and define the augmented profileb′of resolutionν byb′
L := δ, b′
R := 0, b′
t := bt for0 ≤t≤M−w ,
andb ′
t :=bt + 1/(νδ)forM−w+ 1≤t<ν. Then:
• for0 ≤i≤M−w and e∈{ 0,1}, we haves := i+ e≤M−w + 1, so C+(b′,b′)(i,e) ≥
ν∑ν−1
a=0 baba+s >1;
•forM−w+ 1≤i<νande∈{0,1},C +(b′,b′)(i,e)≥νb ′
Lb′
i ≥ν·δ· 1
νδ = 1.
Applying Theorem 1.2 tob′gives
c2 ≤ |b′|2 =
(
µ([0,1]) +δ+ 2w−1
νδ
)2
=
(
µ([0,1]) + 2
√
6k−1
3k(k+ 1)
)2
.
Letting k→∞ gives c2 ≤µ([0,1])2, and taking the infimum over all admissibleµproves c2 ≤A.
4

--- Page 5 ---
Lower bound (c2 ≥A) and attainment.For each N≥ 1, let AN ⊆{0,1,...,N} be a
minimum-cardinality complete restricted sparse ruler (|AN|= M(N)), and define the discrete
Radon measureµN := N−1/2 ∑
a∈AN δa/N ∈M+([0,1]). Then µN([0,1]) = M(N)/
√
N→c as
N→∞ by [7]. Because AN is complete, every integerd∈{−N,...,N} appears at least once
inA N −AN, so for every continuous nonnegative test functionφ∈C([−1,1])(φ≥0),
∫
[−1,1]
φ(u)d(µN ∗˜µN)(u) = 1
N
∑
a,a′∈AN
φ
(a−a ′
N
)
≥ 1
N
N∑
d=−N
φ
(d
N
) N→∞−−−−→
∫1
−1
φ(u)du.
Since supN µN([0,1]) <∞, Banach–Alaoglu compactness of bounded sets inM+([0,1]) ⊆
C([0,1])∗ yields a subsequenceµNj
w∗
− − →µ∈M+([0,1]). Testing against1 ∈C ([0,1])gives
µ([0,1]) = c. Moreover,µNj ⊗µNj
w∗
− − →µ⊗µon[0 ,1]2, so testing against(x,y) ↦→φ(x−y ) ∈
C([0,1]2)gives
∫
[−1,1] φd(µ∗˜µ) ≥
∫1
−1 φdλ for every nonnegativeφ∈C ([−1,1]). By monotone
convergence on open sets (approximating1U from below by continuous0 ≤φ n ↑1U) and
outer regularity of Radon measures,(µ∗˜µ)(U) ≥λ(U)for every Borel U⊆ [−1,1]. Thusµ is
admissible forA, givingA≤µ ([0,1])2 = c2. Combined withc2 ≤A, this provesc2 = Aand
shows thatµattains the infimum.
Instantiating Theorem 1.2 with our exactν = 2000, Q = 10 8 asymmetric single-atom
certificate yields our headline numerical records.
Theorem 1.4(Exact Record Upper Bound for Erdős Problem #170).For everyε> 0and every
L∈N , there exist an integerN >L and a complete restricted sparse rulerA⊆{ 0,1,...,N}
such that
|A|2
N ≤ 24,374,156,320,573,504
10,000,000,000,000,000 +ε= 2.4374156320573504 +ε.
Hencec2 ≤2.4374156320573504.
Theorem 1.5(Clean Rational Bound16|A|2 ≤39N).For everyL∈N, there exist an integer
N >Land a complete restricted sparse rulerA⊆{0,1,...,N}satisfying
16|A|2 ≤39N
(
i.e., |A|2
N ≤ 39
16 = 2.4375
)
.
Theorems 1.2, 1.4, and 1.5 are completely formalized and kernel-verified in Lean 4.31.0 /
Mathlib (see Section 6 for verbatim declarations and axiom audit); Corollary 1.3 is proved directly
from Theorem 1.2 above (and is not separately formalized in Lean). Every ingredient used in the
proof of Theorem 1.2—including the simultaneous hyperplane cover lemma, carry-synchronized
cyclic folding, and Erdős–Gál patching—is proved in full in Sections 2–4, making the entire
manuscript self-contained.
2 The Ruzsa-Split Difference Partition
For any primep0 ≥5, define the finite abelian group
H(p0) :=Z/(p 0 −1)Z×F p0, M:=|H(p 0)|=p 0(p0 −1).
Call an element(a,t)∈H(p 0)anaxis elementifa= 0ort= 0, andnon-axisotherwise.
Lemma 2.1(Ruzsa Difference-Set Partition).Let p0 ≥5be a prime and letaR,bR ∈N satisfy
aR + bR = p0 −1. Then there exist disjoint subsetsA,B⊆H (p0)with |A|= aR, |B|= bR, and
subsetsAxes,R AA,RBA,RAB,RBB ⊆H(p 0)such that:
(i)H(p 0) = Axes∪R AA ∪RBA ∪RAB ∪RBB, withRBA ∩RAB =∅;
5

--- Page 6 ---
Non-axis elements ofH(p0) =Z/(p0 −1)×F p0
Unique splitR1 =A⊔B,α=a R/
√
M≈1−λ,γ=b R/
√
M≈λ
RAA ⊆A−A
fractionα 2
Ps1 ⊕Ps2 =W
inherits oldS
RBA ⊆B−A
fractionαγ
Forward:y−s= +D
s1 <y1,R y ⊕Ps
RAB ⊆A−B
fractionαγ
Backward:s−y= +D
y1 <s1,P s⊕Ry
RBB ⊆B−B
fractionγ 2 ≈λ2
discarded toE′
sums toO(λ)
Figure 1: Architecture of a single Ruzsa-split step. Every positive targetD = (d,g)( d≥ 1)
assigns forward edges (s1 <y1) strictly toRBA and backward edges (y1 <s1) strictly toRAB,
eliminating all rS(2D), JD, and2-torsion collisions. The uncovered RBB fraction γ2 ≈λ 2
telescopes toγ2/(1−α 2)<γ≈λ→0.
(ii)|Axes|≤2p 0,|R AA|≤a 2
R,|R BA|≤a RbR,|R AB|≤a RbR, and|RBB|≤b 2
R;
(iii) everyr∈R AA admitsx 1,x2 ∈Awithx 1 ̸=x2 andx 1 −x2 =r;
(iv) everyr∈R BA admitsx∈A,z∈Bwithz−x=r;
(v) everyr∈R AB admitsx∈A,z∈Bwithx−z=r.
Proof. Since F×
p0 is cyclic of orderp0 −1, pick a primitive rootg∈F ×
p0 and define pt(i) :=
(imod (p0 −1), gi)∈H(p 0)for0≤i<p 0 −1. Clearlyptis injective on{0,...,p 0 −2}. Let
A:={pt(i) : 0≤i<a R}, B:={pt(i) :a R ≤i<p 0 −1}.
ThenA∩B=∅,|A|=a R, and|B|=b R.
We first verify uniqueness of representations for non-axis elements. Supposept(i1) −pt (j1) =
pt(i2) −pt (j2) = ( a,t)with i1 ̸= j1. Then a = i1 −j1 ≡i 2 −j2 ̸≡0 ( modp 0 −1). Letting
av ∈{1,...,p 0 −2}be the canonical representative ofa, we havegi1 = gj1gav and gi2 = gj2gav
in F×
p0. Because g has orderp0 −1and0 <av <p0 −1, gav −1 ̸= 0in Fp0. Comparing second
coordinates gives
gj1(gav −1) =t=g j2(gav −1),
sog j1 =gj2, hencej1 =j2 and thereforei1 =i2.
Conversely, for any non-axis element(a,t) ∈H (p0)( a̸= 0, t̸= 0), since gav −1 ̸= 0,
the element t(gav −1)−1 ∈F ×
p0 equals gj for a unique0 ≤j < p0 −1. Letting i := ( j +
av) mod (p0 −1), we havei̸= j and pt(i) −pt (j) = (a,t). Thus every non-axis element lies in
RAA ∪RBA ∪RAB ∪RBB, where we define
RAA :={x1 −x2 :x1,x2 ∈A, x1 ̸=x2}, R BB :={z1 −z2 :z1,z2 ∈B, z1 ̸=z2},
RBA :={z−x:z∈B, x∈A}, R AB :={x−z:x∈A, z∈B}
(so(0 ,0)lies exclusively in Axes). Uniqueness forces all four setsRAA,RBA,RAB,RBB to be
pairwise disjoint (in particularRBA ∩RAB = ∅). Finally,Axes := {(a,t) ∈H (p0) : a= 0 ort =
0}has cardinalityp0 + (p0 −1) −1 <2p0, and the four cardinality bounds follow immediately
from|A|=a R and|B|=b R.
3 Deterministic Domination and the Single Ruzsa-Split Step
For a finite abelian groupG and a labeled mark setS⊆{ 0,...,n− 1}×G , writeSj := {g∈
G: (j,g) ∈S} for the height-j fibre ofS. A target(d,g) ∈{0,...,n− 1}×G ismeasuredby S
(written IsMeasured(S,d,g )) if there exist(x1,g1),(x2,g2) ∈S with x2 + d= x1 and g1 −g2 = g.
6

--- Page 7 ---
Definition 3.1(Deterministic Profile Domination).Let ν≥ 2,1 ≤ℓ≤m , n := νm, and
U :=
√
n|G|. We say thatS⊆ [n] ×G dominatesa profile β = (β0,...,β ν−1; βL,βR)at scale
(m,ℓ,U)—writtenDominates(S,β,m,ℓ,U)—if:
(i) (Bin floor) for every0≤a<νand everyj∈[am,(a+ 1)m),|S j|≥β aU/m;
(ii) (Left atom excess)∑ℓ−1
j=0
(
|Sj|−β 0U/m
)
≥βLU;
(iii) (Right atom excess)∑n−1
j=n−ℓ
(
|Sj|−β ν−1U/m
)
≥βRU.
Call a distanced∈ [n]regular(for( ν,m,ℓ )) if1 ≤d≤n−ℓ and dmodm<m−ℓ . Counting
the non-regular values (d= 0, n−ℓ<d<n , andℓ residues in each of theν blocks of lengthm)
gives at most1 +ℓ+νℓ≤2νℓnon-regular heights (forν≥2,ℓ≥1), a fraction at most2ℓ/m.
3.1 Exact Forward and Backward Mean Lower Bounds
Given a partner profileω and primeq, define the real partner target fibre size at heightj∈ [n]
by
τ(j) :=ω ⌊j/m⌋
Uq
m +1 j<ℓ ωL
Uq
ℓ +1 j≥n−ℓ ωR
Uq
ℓ , κ(j) :=⌈τ(j)⌉.
Summing τ(j)over j∈ [n]yields ∑n−1
j=0 τ(j) = |ω|Uq , so∑n−1
j=0 κ(j) ≤|ω|Uq + n. Moreover,
sinceℓ≤m,τ(j)≤|ω|Uq/ℓfor allj, soκ(j)≤|G|holds whenever|ω|Uq/ℓ+ 1≤|G|.
For each targetD= (d,g)and heighty∈[n], define the shifted target fibres
T+(D,y) :=1 d≤y(Sy−d +g), T −(D,y) :=1 y+d<n(Sy+d −g).
Lemma 3.2(Exact Directional Mean Lower Bounds).Suppose Dominates(S,β,m,ℓ,U )holds,
ε> 0, andC+(β,ω)(i,e) ≥1 + ε (resp. C−(β,ω)(i,e) ≥1 + ε) for all0 ≤i<ν and e∈{ 0,1}.
Then for every regular distanced∈[n]and everyg∈G,
n−1∑
y=0
κ(y)
|G| |T+(D,y)| ≥(1 +ε)qand
n−1∑
y=0
κ(y)
|G| |T−(D,y)| ≥(1 +ε)q.
Proof. Write d = im+ r with0 ≤i < νand0 ≤r < m−ℓ, and noteU2 = νm|G|. For the
forward sum, substitutingκ(y)≥τ(y)and reindexings=y−d∈[0,n−d)gives
n−1∑
y=0
κ(y)
|G||T+(D,y)| ≥ 1
|G|
n−d−1∑
s=0
(
ω⌊(s+d)/m⌋
Uq
m +1 s+d≥n−ℓωR
Uq
ℓ
)
|Ss|.
We bound the two contributions separately:
• Right atom ofω:For s∈ [n−ℓ−d, n−d )(an interval of lengthℓsince d≤n−ℓ ), r<m−ℓ
implies( ν− 1 −i)m < n−ℓ−d≤s < (ν−i )m, so every suchs lies in binν− 1 −i. By
Definition 3.1(i),|Ss|≥β ν−1−iU/m, giving at least 1
|G|·ℓ· ωRUq
ℓ ·βν−1−iU
m = (νωRβν−1−i)q.
• Left atom of β and bulk:For s < ℓ, write |Ss| = β0U/m + (|Ss|−β 0U/m); since s+
r < ℓ+ (m−ℓ ) = m, we have⌊(s+ d)/m⌋= i, so the excess sum contributes at least
1
|G|
ωiUq
m (βLU) = (νβLωi) q by Definition 3.1(ii). For the remaining floor termsβ⌊s/m⌋U/m,
splitting each bins= am+ u (0 ≤u<m ) intou<m−r (where ⌊(s+ d)/m⌋= a+ i) and
m−r≤u<m(where⌊(s+d)/m⌋=a+i+ 1) yields the exact identity
1
|G|
n−d−1∑
s=0
ω⌊(s+d)/m⌋
Uq
m β⌊s/m⌋
U
m =q
(m−r
m ν
ν−1∑
a=0
βaωa+i + r
mν
ν−1∑
a=0
βaωa+i+1
)
.
Adding all three terms gives the exact convex combination
q
(m−r
m C+(β,ω)(i,0) + r
mC+(β,ω)(i,1)
)
≥(1 +ε)q.
The backward bound is completely symmetric: reindexing directly iny∈ [0,n−d )uses ωL on
y < ℓ(where ⌊(y+ d)/m⌋= i), the right-atom excess ofS on y∈ [n−ℓ−d,n−d )(where
⌊y/m⌋= ν− 1 −i), and the identical bulk bin-splitting identity to yieldq
(m−r
m C−(β,ω)(i,0) +
r
mC−(β,ω)(i,1)
)
≥(1 +ε)q.
7

--- Page 8 ---
3.2 Finite-Sum Hypergeometric Concentration and Hyperplane Covers
To keep the formal proof completely elementary (without measure theory), we prove hypergeo-
metric concentration directly via exact finite sums over the product spaceΩ :=∏n−1
j=0
(G
κ(j)
)
.
Lemma 3.3(Product-Space Hypergeometric Chebyshev Bound).Let0 ≤κ(j) ≤|G| for each
j∈ [n], letTj ⊆G be arbitrary subsets, and letZ(Y) := ∑n−1
j=0 |Yj ∩Tj|for Y∈ Ω = ∏n−1
j=0
(G
κ(j)
)
.
Ifµ:= ∑n−1
j=0
κ(j)
|G||Tj|≥(1 +ε)qwith0<ε≤1andq >0, then
|{Y∈Ω :Z(Y)≤q}|
|Ω| ≤ 4
ε2q.
Proof. For a single coordinateA∈
(G
k
)
, double-counting yieldsE[|A∩T| ] = k
|G||T|=: µj. If
|G|≤ 1, then k∈{ 0,1}forces |A∩T| to be constant on
(G
k
)
, so Var(|A∩T| ) = 0 ≤µ j. If
|G|≥2, then
E[|A∩T|(|A∩T|−1)] = k(k−1)
|G|(|G|−1) |T|(|T|−1)≤
(k
|G||T|
)2
=µ 2
j,
because k(k− 1)/(|G|(|G|−1)) ≤(k/|G|)2 for0 ≤k≤|G| (negative covariance of sampling
without replacement); henceVar(|A∩T| ) ≤µ j in all cases. By factorization over the finite
productΩ, cross-terms of distinct centered coordinates sum to zero, soE[Z] = µ and Var(Z) =∑
j Var(|Yj ∩Tj|) ≤µ. WheneverZ(Y) ≤q and µ≥ (1 + ε)q with ε≤ 1, we haveµ−Z (Y) ≥
µ−q≥ ε
1+εµ≥ ε
2 µ, so(µ−Z(Y)) 2 ≥ε2
4 µ2. Markov’s inequality overΩyields
|{Y∈Ω :Z(Y)≤q}|
|Ω| ≤ Var(Z)
(ε2/4)µ2 ≤ 4
ε2µ ≤ 4
ε2q.
We combine Lemma 3.3 with the simultaneous hyperplane cover lemma overFq (first used
in [1] and formalized in [5]), for which we provide a complete, self-contained dual-annihilator
proof requiring no size restriction on|B|or|Y|:
Lemma 3.4(Simultaneous Hyperplane Cover overFq).Let q be a prime, letB,Y,D be finite
sets withD̸= ∅, and let{Md}d∈D be pairwise edge-disjoint matchingsMd ⊆B×Y , each of
cardinality q+ 1. Then there exist an integerh≥ 1and Fq-subspaces Pb ≤F 2h
q (dimPb = h,
b∈B) andR y ≤F 2h
q (dimRy =h−1,y∈Y) such that:
(i)P b +Pb′ =F 2h
q for allb̸=b ′ inB;
(ii) for everyd∈Dand everyv∈F 2h
q , there exists(b,y)∈M d such thatv∈P b +Ry.
Proof. Set F := Fq, choose the extension degreer:= max(2,|B| + q+ 3), and letE := Fqr be
the degree-r finite field extension ofF. Since qr >r≥|B| + q+ 3 >q, we have|E|>|B| + q+ 2
and there existsθ∈E\F. Defineq+ 1nonzero pairs(w o,zo)∈E 2 indexed byo∈{∞}∪F:
(w∞,z∞) := (1,0),(w t,zt) := (θ+t,1) (t∈F).
Because θ /∈F, wo ̸= 0for all o, and theq+ 1slopes µo := zo/wo ∈E (0and( θ+ t)−1) are
pairwise distinct. Since|E|>|B| +q+2, pick a reserved slopeλres ∈E\{µ o : o∈{∞}∪F} . For
eachd∈D , fix a bijectioned : Md
∼− →{∞}∪F. Because|E\({λres}∪{µo})|= |E|−(q+2) >|B|
and Md is a matching, we can define an injective slope mapλd : B→E\{λ res}satisfying
λd(b) =µed(b,y) whenever(b,y)∈M d.
Define the finite-dimensionalF-vector spaces
U:=E×E B, X:=U D, W:=X×X, V:=W ∗= HomF(W,F).
8

--- Page 9 ---
Writingh:= dimF(X) = |D|(|B|+ 1)r≥ 1(since D̸= ∅), we havedimF(W) = dimF(V) = 2h,
soV ∼= F2h
q . Note thathgrows with|B|and|D|, so no size constraint on|B|or|Y|is needed.
For eachb∈B, define the injectiveF-linear mapg b :X→Wby
gb(x) :=
(
x,(λ d(b)·x d)d∈D
)
,
where λd(b) ∈E acts by componentwiseE-multiplication onxd = (xd,∗,(xd,i)i∈B) ∈U . Let
Db := im(gb) ≤W (dimF Db = h). Forb̸= b′, λd(b) ̸= λd(b′)in every blockd, forcingDb∩Db′ =
{0}. SettingPb := D⊥
b ≤V gives dimF Pb = 2h−h = hand Pb+Pb′ = (Db∩Db′)⊥= {0}⊥= V,
proving (i).
Next, for eachy∈Y and d∈D , define anF-linear operatorTy,d : U→U and a nonzero
vectoruy,d ∈Uas follows:
• If y is matched to a (unique)b= b(y,d) ∈B in Md, put( w,z0) := (wed(b,y),zed(b,y)), pick an
F-linear functionalf : E→F with f(w) = 1(possible since w̸= 0), setuy,d := (0, web) ∈
E×EB (wheree b is theb-th standard basis vector), and defineTy,d(x∗,(xi)i∈B) := (x′
∗,(x′
i)i∈B)
by
x′
∗:=λd(b)x∗+
∑
i∈B
(xi −x∗), x ′
i :=λd(i)xi +
{
x∗−f(x ∗)wifi=b,
(λd(b)−λ d(i))x∗ ifi̸=b.
•Ifyis unmatched inM d, setTy,d(u) :=λres uandu y,d := (1,0)̸= 0.
Define g′
y : X×F→W by g′
y(x,c) :=
(
x, (Ty,d(xd) + cuy,d)d∈D
)
. Since D̸= ∅and uy,d ̸= 0for
everyd∈D , g′
y is injective; henceD′
y := im(g′
y) ≤W hasdimF D′
y = h+1, andRy := (D′
y)⊥≤V
hasdim F Ry = 2h−(h+ 1) =h−1.
For any d∈D and w,z∈E , let constd(w,z) ∈W be the vector supported purely in
block d whose firstX-component has every entry equal tow and whose secondX-component
has every entry equal to z. We claim that for every d∈D and every( b,y) ∈M d with
(w,z0) := (wed(b,y),zed(b,y)),
Db ∩D′
y ⊆F·const d(w,z0).
Indeed, let( x,z) ∈Db∩D′
y; then there existsc∈F such thatTy,d′(xd′) + cuy,d′ = λd′(b) xd′ for
everyd′∈D.
1. Block d′= d:Here b(y,d) = b and λd(b)w= z0. Coordinate b of Ty,d(xd) + cuy,d = λd(b)xd
simplifies toxd,∗−f (xd,∗)w+ cw = 0. Applying f (using f(w) = 1) forces c = 0, whence
xd,∗= αw with α:= f(xd,∗) ∈F . For everyi̸= b, coordinatei gives( λd(b) −λd(i))(xd,∗−
xd,i) = 0, so xd,i = xd,∗ by injectivity of λd. The central coordinate then reduces to∑
i∈B(xd,i −xd,∗) = xd,b −xd,∗= 0, soxd,b = xd,∗. Thus every entry ofxd is αw, and every
entry ofλd(b)xd isαλ d(b)w=αz 0.
2. Blocks d′̸= d (now withc= 0):If y is unmatched inMd′, then( λres −λd′(b))xd′ = 0implies
xd′ = 0since λd′(b) ̸= λres. If y is matched tob′∈B in Md′, then pairwise edge-disjointness
of Md and Md′ forces b′̸= b; coordinatebgives( λd′(b′) −λd′(b))xd′,∗= 0 =⇒x d′,∗= 0; each
coordinate i̸= bthen gives(λd′(i) −λd′(b))xd′,i = 0 =⇒x d′,i = 0; and the central coordinate
givesxd′,b = 0. Thusxd′ = 0for alld ′̸=d.
Hence(x,z) =α·const d(w,z0), establishing the claim.
Finally, to prove (ii), fixd∈D and ϕ∈V = W∗. Define theF-linear mapLd : F2 →W
by Ld(u,v) := constd(u+ θv, v). Because dimF(F2) = 2 > 1 = dimF(F), the composite
ϕ◦L d : F2 →F has a nonzero kernel vector( u,v) ̸= (0 ,0). If v = 0, then u̸= 0and
Ld(u,0) = u·const d(w∞,z∞), so ϕ(constd(w∞,z∞)) = 0. If v̸ = 0, then Ld(u,v) = v·
constd(θ+ uv−1,1) = v·const d(wt,zt)with t:= uv−1 ∈F , soϕ(constd(wt,zt)) = 0. In either
case, letting( b,y) := e−1
d (o) ∈M d for that index o∈{∞}∪F , we see thatϕ annihilates
F·const d(wo,zo)⊇D b ∩D′
y, whenceϕ∈(D b ∩D′
y)⊥=D⊥
b + (D′
y)⊥=Pb +Ry.
9

--- Page 10 ---
3.3 The Single Ruzsa-Split Inductive Step
Theorem 3.5(Ruzsa-Split Inductive Step).Let G be a finite abelian group,ν≥ 2,1 ≤ℓ ,
2ℓ≤m , n := νm, and U :=
√
n|G|. Suppose S,E⊆ [n] ×G satisfy IsMeasured(S,d,g )for
all( d,g) ∈([n] ×G) \E, andDominates(S,β,m,ℓ,U ). Let p0 ≥5be a prime, let aR,bR ∈N
satisfy aR + bR = p0 −1, M := p0(p0 −1), α:= aR/
√
M, γ := bR/
√
M, letq be a prime, and
let0<ε≤1. Suppose a partner profileωsatisfies:
(a)C +(β,ω)(i,e)≥1 +εandC −(β,ω)(i,e)≥1 +εfor all0≤i<ν,e∈{0,1};
(b)|ω|Uq/ℓ+ 1≤|G|;
(c)2ℓ/m+ 8/(ε 2q)<1.
Then there exist h≥ 1and subsets S′,E′ ⊆ [n] ×G′, where G′ := G×H (p0) ×F 2h
q and
U′:=
√
n|G′|, such that:
(i) every(d,g ′)∈([n]×G ′)\E ′ satisfiesIsMeasured(S ′,d,g ′);
(ii)Dominates(S ′, αβ+γω, m,ℓ,U ′);
(iii) |S′|
U′ ≤α |S|
U +γ
(
|ω|+ n
Uq
)
;
(iv) |E′|
n|G′| ≤α 2 |E|
n|G|+γ2 + 2
p0 −1 + 1
n + 2αγ
(2ℓ
m + 8
ε2q
)
.
Proof. Apply Lemma 2.1 to obtain the Ruzsa partitionA⊔B⊆H (p0)with |A|= aR and
|B|= bR. By (b),κ(j) ≤|G| for allj∈ [n]. For each regular targetD = (d,g), Lemmas 3.2
and 3.3 give that a uniformly randomY∈ Ω = ∏
j
(G
κ(j)
)
fails ∑
y|Yy ∩T+(D,y)|≥q + 1or
∑
y|Yy ∩T−(D,y)|≥q + 1with probability at most4 /(ε2q) + 4/(ε2q) = 8/(ε2q). Averaging
over Y∈ Ωyields a deterministic sampleY0 ∈Ωwhose failed regular setEfail has size at most
8
ε2q n|G|. LettingDgood be the remaining regular targets, assumption (c) ensuresDgood ̸=∅.
Form the bipartite graph betweenS and Yset := {(j,g) : g∈Y 0
j }. For each index(D,dir ) ∈
Dgood ×{+,−}, trim the set of forward edges{(s,y) : y−s = D}(for dir = +) or backward
edges {(s,y) : s−y = D}(for dir = −) to a subsetM(D,dir) of exact sizeq+ 1. EachM(D,dir) is
clearly a matching (fixingD and one endpoint uniquely determines the other). Crucially, the
matchings arepairwise edge-disjoint across all(D,dir ): every D= (d,g) ∈Dgood has d≥ 1, so
(s,y) ∈M(D,+) implies s1 <y1, whereas( s,y) ∈M(D,−) implies y1 <s1. Thus( s,y)determines
dirby comparings 1 withy 1, and then uniquely determinesD.
Applying Lemma 3.4 givesh≥ 1, Ps ≤W := F2h
q (dimh, |Ps|= qh), andRy ≤W (dimh−1,
|Ry|=q h−1). Define
Sold :={(s 1,(s2,x,v)) :s∈S, x∈A, v∈P s},
Snew :={(y 1,(y2,z,v)) :y∈Y set, z∈B, v∈R y},
and S′:= Sold ∪Snew. Since A∩B = ∅, Sold and Snew are disjoint, so every height fibre has
exact cardinality
|S′
j|=|S j|aRqh +κ(j)b Rqh−1.
Since U′ = U
√
Mqh, we haveαU′ = UaRqh and γU′ = (Uq)bRqh−1. Combining these iden-
tities with Dominates(S,β,m,ℓ,U )and κ(j) ≥τ (j)directly verifies all three conditions of
Dominates(S′,αβ+γω,m,ℓ,U ′)(clause (ii)): for everyj∈ [am,(a+1)m), |S′
j|≥ (βaU/m)aRqh+
(ωaUq/m)bRqh−1 = (αβa + γωa)U′/m; and on the left (resp. right) window of lengthℓ (note
ℓ < msince2 ℓ≤m , so the two windows lie in bins0and ν− 1respectively), subtracting
(αβ0 + γω0)U′/m from |S′
j|leaves at least(|Sj|−β 0U/m)aRqh + (ωLUq/ℓ)bRqh−1, which sums
over0 ≤j < ℓto at least( αβL + γωL)U′ (and identically on[ n−ℓ,n )for the right atom).
Summing|S ′
j|overj∈[n]using ∑
j κ(j)≤|ω|Uq+nyields clause (iii).
Finally, defineE′:=Eaxes ∪Ezero ∪EBB ∪EAA ∪Ecross where:
•E axes :={d<n, r∈Axes}(fraction≤2p 0/M= 2/(p 0 −1));
•E zero :={d= 0}(fraction1/n);
10

--- Page 11 ---
•E BB :={d<n, r∈R BB}(fraction≤b 2
R/M=γ 2);
•E AA :={(d,g)∈E, r∈R AA}(fraction≤α 2|E|/(n|G|));
•E cross := {(d,g) ∈(NonReg×G ) ∪Efail, r∈R BA ∪RAB}(fraction ≤2αγ(2ℓ/m+ 8/(ε2q))).
This yields the union bound (iv). For any(d,(g,r,v )) /∈E′ with d < n, we haved≥ 1and
r∈R AA ∪RBA ∪RAB:
• If r∈R AA, then( d,g) /∈Eyields s1,s2 ∈S with s1 −s2 = (d,g); sinced≥ 1, s1 ̸= s2, so
Ps1 + Ps2 = W writes v = v1 −(−v2)with v1 ∈P s1,−v2 ∈P s2, and Lemma 2.1(iii) gives
x1 −x2 =rwithx 1,x2 ∈A, measuring(d,(g,r,v))inS old −Sold.
• If r∈R BA, thenD= (d,g) ∈Dgood and z−x = r for somex∈A,z∈B . Lemma 3.4(ii) on
((D,+),−v)gives( s,y) ∈M(D,+) and vp ∈Ps,vr ∈Ry with vp+ vr = −v, so( −vr) −vp = v,
measuring(d,(g,r,v))inS new −Sold.
• If r∈R AB, thenD = (d,g) ∈Dgood and x−z = r for somex∈A,z∈B . Lemma 3.4(ii)
on(( D,−),v)gives( s,y) ∈M(D,−) and vp ∈Ps,vr ∈Ry with vp+ vr = v, sovp−(−vr) = v,
measuring(d,(g,r,v))inS old −Snew.
4 Universal Seed, Tower Iteration, Folding, and Proof of Theo-
rem 1.2
4.1 Universal Double-Fibre Parabola Seed
Lemma 4.1(Double-Fibre Parabola Seed).For every ν≥ 2, every primeP≥max (5,2ν), and
every1≤ℓ≤m:=⌊(3P+ν−1)/ν⌋withn:=νmandU 0 :=
√
nP, the set
S0 := ({0}×Z/PZ)∪({n−1}×Z/PZ)∪ {(j, j 2 modP) :P≤j <n} ⊆[n]×Z/PZ
satisfies:
(i) every(d,g)∈[n]×Z/PZwithP∤dsatisfiesIsMeasured(S 0,d,g);
(ii)|S 0|≤3U 0;
(iii)Dominates (S0,β0,m,ℓ,U 0), whereβ0 is the seed profile with zero bin masses and equal
endpoint atoms(β0)L = (β0)R = 1/3.
Proof. For1 ≤d < n with P∤d , consider d≤P : since n≥ 3P, for everyg∈Z/PZ the
equation( x+ d)2 −x2 = 2dx+ d2 ≡g (modP )has a unique solutionx∈{P,..., 2P− 1}(as
2d∈ (Z/PZ)×), andx+d< 3P≤n , measuring(d,g)on the parabola branch. IfP <d<n , then
d∈ [P,n)and( d,d2 modP ) ∈S0, while(0,d2 −g) ∈{0}×Z/PZ⊆S 0, measuring(d,g)directly.
Moreover,|S0|≤P +P+(n−P ) = n+P; since3P≤n = ν⌊(3P+ν−1)/ν⌋≤ 3P+ν−1 <4P
(as P≥ 2ν >ν− 1),( n+ P)2 ≤(5P)2 = 25P2 ≤27P2 ≤9nP = (3U0)2. Finally,|(S0)0|= P
and |(S0)n−1|= P, while U0 =
√
nP≤ 2P < 3P, so P≥ 1
3 U0 at both j = 0 ∈[0,ℓ)and
j=n−1∈[n−ℓ,n).
4.2 Carry-Synchronized Cyclic Folding and Erdős–Gál Patching
To make the manuscript completely self-contained—matching our Lean 4 modulesCarryFolding,
FoldingAndPatching, Patching, andTower—we give complete proofs of the three folding and
patching lemmas used to convert the final labeled tower state into a complete restricted sparse
ruler.
Lemma 4.2(Carry-Synchronized Cyclic Difference Basis).For every η >0and every V0 ∈N ,
there exist an integerv >V0, a setP⊆{ 0,...,v− 1}with |P|≤ (1 + η)√v, a carry function
c: {0,...,v− 1}×{0,1}→{ 0,1}, and a setGood⊆{ 0,...,v− 1}with v−|Good|≤ηv such
that:
(i) for everyr∈{ 0,...,v− 1}and everye∈{ 0,1}, there existx,y∈P satisfying x−y =
r+e−c(r,e)v;
11

--- Page 12 ---
(ii)c(r,0) =c(r,1)for everyr∈Good.
Proof.We buildPin four elementary steps:
1. Ruzsa cyclic difference basis:For any integerh≥ 1, puttings:= ⌊
√
h⌋+ 1gives a difference
basis {qs : 0 ≤q < s}∪{−r : 0 ≤r < s}⊆Z/hZ of size at most2( ⌊
√
h⌋+ 1). Now
let u≥ 100be a prime and set b := u(u− 1). By the Chinese Remainder Theorem,
Z/bZ ∼= Z/(u− 1)Z×F u. Taking the primitive-root set{(i,gi) : 0 ≤i < u−1}(which
represents every non-axis difference as in Lemma 2.1) together with axis difference bases on
Z/(u−1)Z×{0}and {0}×F u, and lifting to{0,...,b− 1}, yieldsS⊆{ 0,...,b− 1}of size
|S|≤u+ 4(⌊ √u⌋+ 1)whose differences cover every residue modb.
2. Three-translation averaging:Since b≥ 24, setk0 := ⌊b/4⌋≥ 2and consider the three cyclic
translates Tt := {(x+ tk0) modb : x∈S} for t∈{ 0,1,2}, each of size|S|and covering all
residues modb. For anyy∈ [0,b), at most onet∈{ 0,1,2}satisfies( y+ tk0) modb≥b−k 0
(since advancingtadds k0 or2 k0 mod b, moving any point of[b−k0,b)into[0 ,2k0) ⊆[0,b−k 0)
because3 k0 ≤b). Moreover, whenever(x−y ) modb = r<k 0 and( y+ tk0) modb<b−k 0,
the translated difference does not wrap aroundb, i.e.,((x+tk0) modb)−((y+tk0) modb) = r
in Z. For eachr∈{ 0,...,k 0 −2}, choosing representations ofr and r+ 1mod b in S−S
excludes at most two of the three shiftst∈{ 0,1,2}, leaving at least onet for which bothr
and r+ 1lie in Tt −Tt as exact integer differences. By pigeonhole overt∈{ 0,1,2}, some
translate T = Tt admits a setG⊆{ 0,...,k 0 −2}with24 |G|≥ 8(k0 −1) ≥b (for b≥ 24)
such that everyr∈Gsatisfiesr,r+ 1∈T−TinZ.
3. Base-b carry propagation:For any digitd < band incoming carrye∈{ 0,1}, we choose a
next carrystep(d,e) ∈{0,1}and x,y∈T with x−y = d+ e−bstep (d,e): if d∈G , set
step(d,e) := 0forboth e∈{ 0,1}(using d,d + 1 ∈T−T ); if d /∈Gand d+ e = b, take
x= y∈T and step(d,e) := 1; ifd /∈Gand d+e<b , pickx,y∈T with( x−y) modb = d+e,
so x−y equals eitherd+ e (step = 0) ord+ e−b (step = 1). Now fixa≥ 1, setv := ba,
and let P := {∑a−1
i=0 xibi : xi ∈T} ⊆ {0,...,v− 1}. Writing any r < vin base b as
r = ∑a−1
i=0 dibi and propagating the carry from least to most significant digit telescopes
directly tox−y = r+ e−c (r,e) v for somex,y∈P . Crucially, ifanydigit di belongs toG,
thenstep(d i,·)≡0resets the carry chain at positioni, forcingc(r,0) =c(r,1)!
4. Parameter choice:Choose a≥ 1large enough that(23 /24)a ≤η. Let Good⊆{ 0,...,v− 1}
be the residues containing at least one base-b digit in G; then v−|Good| = (b−|G| )a ≤
(23
24 b)a ≤ηv . Next chooseδ >0with(1 + δ)a ≤1 + η (e.g., δ:= min(1,η)/(2a)), and pick a
prime u≥max (100, V0 + 2,⌈(10/δ)2⌉+ 4). Thenv = ba ≥b = u(u−1) >V0,
√
b≥u− 1,
and |T|/
√
b≤ (u+ 4√u+ 4)/(u−1) ≤1 + 10/√u≤ 1 +δ, giving|P|≤|T| a ≤(1 +δ)a√v≤
(1 +η) √v.
Lemma 4.3(Cyclic Coordinate Folding and Inductive Foldability).Call a finite abelian group
G foldableif for every n≥ 2, every labeled(S,E)in[ n] ×G covering([ n] ×G) \E, and every
ξ >0, there existn′≥nand unlabeledS ′,E′⊆[n′]covering[n ′]\E ′ such that
|S′|√
n′ ≤(1 +ξ) |S|√
n|G|, |E′|
n′ ≤ |E|
n|G|+ξ+ 2
n.
Then:
(a) (Single cyclic step) For every finite abelian groupG′, every n,h≥ 2, every( S,E)in
[n] ×(G′×Z/hZ )covering([ n] ×(G′×Z/hZ )) \E, and everyη >0, there existn′≥2n
and( S′,E′)in[ n′] ×G′ covering([ n′] ×G′) \E′ with |S′|/
√
n′|G′|≤ (1 + η)|S|/
√
n|G′|h
and|E ′|/(n′|G′|)≤|E|/(n|G ′|h) +η+ 1/n.
(b) (Inductive closure) Every finite product of cyclic groups∏m
j=1 Z/rjZ (m≥ 1, rj ≥2) is
foldable.
Proof. For (a), apply Lemma 4.2 withη and V0 = 0to obtain( v,P,Good,c )with v≥ 1,
|P|≤ (1 + η)√v, andv−|Good|≤ηv . Set n′:= nvh≥ 2n, identify eacht∈Z/hZ with its
12

--- Page 13 ---
canonical representative¯t∈{0,...,h−1}, and define
S′ :=
{(
h(vi+u) + ¯t, g
)
: (i,(g,t))∈S, u∈P
}
⊆[n ′]×G ′.
Clearly |S′|≤|S||P|≤ (1 + η)|S|√v, so dividing by
√
n′|G′|=
√
nh|G′|√v gives the claimed
size bound. Decompose each target heightd′∈[n′]uniquely as d′= h(vj+ r) + s (0 ≤j <n,
0≤r<v,0≤s<h), and defineE ′:=E1 ∪E2 ∪E3 ⊆[n′]×G ′where
•E 1 :={(d′,g) :j=n−1}(|E 1|≤vh|G ′|= 1
n n′|G′|);
•E 2 :={(d′,g) :r /∈Good}(|E2|≤n(v−|Good|)h|G ′|≤ηn ′|G′|);
•E 3 := {(d′,g) : j < n−1, r∈Good, (j+ c(r,0),(g,smodh )) ∈E} (the map( d′,g) ↦→
(r,(j+ c(r,0),(g,smodh )))is injective onE3 into Good×E , so|E3|≤v|E| = |E|
nh|G′|n′|G′|).
Thus |E′|/(n′|G′|) ≤|E|/ (nh|G′|) + η+ 1/n. For any(d′,g) /∈E′, we havej <n−1, r∈Good ,
and( j+ c(r,0),(g,smodh )) /∈E, yielding(i1,(g1,t1)),(i2,(g2,t2)) ∈S with i1 −i2 = j+ c(r,0),
g1 −g2 = g, andt1 −t2 = smodh . Setting e:=1 ¯t1<¯t2 ∈{0,1}, we have¯t1 −¯t2 = s−he in Z.
Lemma 4.2 yieldsu1,u2 ∈P with u1 −u2 = r+ e−c (r,e)v, and sincer∈Good , c(r,e) = c(r,0).
Therefore
(
h(vi1 +u1) + ¯t1
)
−
(
h(vi2 +u2) + ¯t2
)
=h
(
v(j+c(r,0)) +r+e−c(r,0)v
)
+ (s−he) =d ′,
measuring(d ′,g)inS ′−S′.
For (b),Z/rZ (r≥ 2) is foldable by applying (a) withG′= {0}(and1 /n≤ 2/n). For the
inductive step, supposeGis foldable andr≥ 2. Given anyξ >0and( S,E)in[ n] ×(G×Z/rZ ),
set η := min(ξ/4,1/4). Apply (a) to peel offZ/rZ with parameter η, obtaining( S1,E1)in
[n1] ×G with n1 ≥2n, size factor1 + η, and exception incrementη+ 1/n. Then apply the
foldability of G at scale n1 with the same parameterη to obtain unlabeled( S′,E′)in[ n′]
(n′≥n1 ≥n). The combined size factor satisfies(1 +η)2 = 1 + 2η+ η2 ≤1 + 9
4 η <1 + ξ, and
becausen 1 ≥2n, the combined exception increment satisfies
(
η+ 1
n
)
+
(
η+ 2
n1
)
≤2η+ 1
n + 2
2n = 2η+ 2
n < ξ+ 2
n.
Thus G×Z/rZ is foldable. By induction on the finite number of cyclic factorsm, every finite
product ∏m
j=1 Z/rjZis foldable.
Lemma 4.4(Erdős–Gál Exceptional-Band Patching).Let n′ ≥2, let S′,E′ ⊆[n′]satisfy
[n′] \E ′ ⊆S ′−S ′, and let L∈N and γ > 0. Then there exist an integer N > L(with
n′≤N+ 1) and a complete restricted sparse rulerA⊆{0,1,...,N}such that
|A|√
N+ 1 ≤(1 +γ) |S′|√
n′+ 6
√
2|E′|
n′ + 1
n′.
Proof. Invoke Lemma 4.2 withη:= γ and V0 := max(n′,L)to obtain v >max(n′,L), P⊆ [v]
with |P|≤ (1 + γ)√v, and a carry mapc such that everyr<v has u1,u2 ∈P with u1 −u2 =
r−c (r,0)v. Set N := n′v−1(so N + 1 = n′v and N≥ 2v−1 >L) and form the coarse–fine
product
A0 :={vx+u:x∈S ′, u∈P} ⊆ {0,...,N}.
Define the set ofbad coarse bands
B:={t∈[n ′] :t=n ′−1ort∈E ′ort+ 1∈E ′}, J:=|B|.
Clearly1 ≤J≤min (n′, 2|E′|+ 1). Every distanced= tv+ r∈{ 1,...,N} with t /∈Bsatisfies
t<n ′−1and t,t + 1 /∈E′; pickingu1 −u2 = r−c (r,0)v in P−P and x1 −x2 = t+ c(r,0)in
S′−S′gives(vx 1 +u1)−(vx 2 +u2) =d∈A 0 −A0.
13

--- Page 14 ---
To cover all bad bandst∈B simultaneously, sets0 := ⌊
√
Jv⌋+ 1(so Jv < s2
0, and since
J≤n ′< v, we haveJ≤s 0 ≤v≤N ), define the single common blockB0 := {0,...,s 0 −1}
and spaced right endpoints
B1 :=
{
min
(
N, tv+ (j+ 1)s0 −1
)
:t∈B,0≤j≤⌊v/s 0⌋
}
,
and setA:= A0 ∪B0 ∪B1 ⊆{0,...,N} . For anyd= tv+ r∈{ 1,...,N} with t∈B , letting
j := ⌊r/s0⌋≤⌊v/s 0⌋and e:= min(N, tv+(j+1)s0 −1) ∈B1, we haved≤e (since r< (j+1)s0
and d≤N ) ande−d≤ (j+ 1)s0 −1 −r < s0, soe−d∈B 0 and d = e−(e−d ) ∈A−A .
HenceAis a complete restricted sparse ruler of spanN.
Finally,J⌊v/s 0⌋·s 0 ≤Jv <s2
0 impliesJ⌊v/s 0⌋<s 0, and sinceJ≤s 0,
|B0|+|B 1| ≤s0 +J(⌊v/s 0⌋+ 1)<3s 0 ≤6
√
Jv≤6
√
(2|E′|+ 1)v
(using s0 ≤
√
Jv + 1 ≤2
√
Jv as Jv≥ 1). Dividing |A|≤|S ′||P|+ 3s0 ≤(1 + γ)|S′|√v+
6
√
(2|E′|+ 1)vby
√
N+ 1 =
√
n′√vyields the desired inequality.
4.3 One-Step Bootstrap, Steady-State Tower, and Folding
We now prove Theorem 1.2 with a completely acyclic parameter schedule.
Proof of Theorem 1.2.Fixν≥2, a profilebsatisfying (1),ε>0, andL∈N. Set
δR := min
(
1, ε
8(|b|+ 1)
)
, δ tar := min
( 1
100,
(δR
48
)2)
, η σ := δR
8 , ε b := min
(
1, ησ
4(|b|+ 1)
)
.
Choose parameters in the following strictly acyclic order:
1. Ruzsa split primep0:Set λ:= min(δtar/20,1/8)and choose a primep0 ≥100large enough
that bR := ⌈λ(p0 −1)⌉<p 0 −1satisfies bR ≥max (2/εb, 40/δtar)and1 /(p0 −1) ≤δtar/20. Set
aR := (p0−1)−bR, M := p0(p0−1), α:= aR/
√
M, andγ := bR/
√
M. Sincep0−1 <
√
M <p0,
we immediately obtain:
α+γ <1, α+γ(1 +ε b) = p0 −1 +b Rεb√
M
≥p0 + 1√
M
>1,
together withγ≤λ+ 1/(p 0 −1)≤δ tar/10and 2
(p0−1)γ ≤ 4
bR
≤δtar/10.
2. Tower depthK:Let σ1 := 11 + |b|. Since0 ≤α< 1, chooseK∈N so thatαKσ1 ≤ησ/4and
(α2)K ≤αK ≤δtar/10.
3.Hyperplane primeq:Choose a primeq≥10with8/(ε 2
bq)≤δ tar/10and2/q≤η σ/4.
4.Atom windowℓ:SetW max := max(6 +|b|/γ,(1 +ε b)|b|)andℓ:=⌈4(W max + 1)q⌉+ 2.
5. Seed primeP:Choose a prime P≥max (10,2ν)so large that m:= ⌊(3P + ν− 1)/ν⌋and
n:=νm∈[3P,4P]satisfy2ℓ≤m,2ℓ/m≤δ tar/10,1/(nγ)≤δ tar/10, and2/n≤δ tar/10.
Bootstrap step (k= 0 →1).Start from( S0,E0)in[ n] ×Z/PZ via Lemma 4.1, dominating
β0 with(β 0)L = (β0)R = 1/3. Set the bootstrap partner profile
ω0 := flat ν(6) + 1
γ b,
where flatν(6)places mass6 /ν in every bin and zero atoms. By monotonicity and the endpoint
atoms1 /3of β0, every(i,e)satisfies C+(β0,ω0)(i,e) ≥(β0)L·6 = 2 = 1+1and C−(β0,ω0)(i,e) ≥
(β0)R·6 = 2 = 1+1. Since U0 =
√
nP≤ 2P, our choice ofℓensures |ω0|U0q/ℓ+1 ≤P/ 2+1 ≤P .
Applying Theorem 3.5 with ε = 1produces( S1,E1)in[ n] ×G 1 (|G1| ≥P) dominating
β1 = αβ0 +γω0 ≥γ ( 1
γb) = bcoordinatewise, with|S1|/U1 ≤3α+γ(6 +|b|/γ+ 2) ≤11 +|b|= σ1.
FilteringE 1 to[n]×G 1 ensures|E 1|/(n|G1|)≤1.
14

--- Page 15 ---
Steady-state tower (K iterations from( S1,E1)).Set the constant partner profile ω:=
(1 + εb) b. We verify by induction onk = 0,1,...,K that there exists a state(S(k),E(k))in
[n]×G (k) with|G (k)|≥P,β (k) ≥bcoordinatewise,
|S(k)|
U(k) ≤α kσ1 + (1 +εb)|b|+ 2
q, |E(k)|
n|G(k)| ≤(α 2)k + Estep
1−α 2 ,
where Estep := γ2 + 2
p0−1 + 1
n+ 2αγ(2ℓ
m+ 8
ε2
bq). The base casek= 0is( S1,E1). At stepk→k + 1:
• Because β(k) ≥b and C+(b,b) = C−(b,b) ≥1, bothC+(β(k),ω)and C−(β(k),ω)are at least
1 +εb.
• Because |G(k)|≥P and n≤ 4P, we haven/2 ≤U (k) ≤2|G(k)|, giving both theκ-feasibility
bound|ω|U (k)q/ℓ+ 1≤|G (k)|and the rounding boundn/(U(k)q)≤2/q.
• Applying Theorem 3.5 givesβ(k+1) = αβ(k) +γ(1+ εb)b≥ (α+γ(1+ εb))b≥b ; usingα+γ <1
advances the size bound, and usingα2 ·Estep
1−α2 +Estep = Estep
1−α2 advances the exception bound.
At k= K, usingγ <1 −α< 1 −α2 and2 αγ/(1 −α2) ≤2α(1 −α)/(1 −α2) ≤1, each term of
Estep/(1−α 2)is bounded cleanly by our parameter schedule, yielding
|S(K)|
U(K) ≤ |b|+3
4ησ, |E(K)|
n|G(K)| ≤ 6
10 δtar.
Inductive cyclic folding and Erdős–Gál patching.Every group G(k) in the tower is
isomorphic to a finite product of cyclic groups of ordersP,p0 −1,p0,q≥ 2, hence is foldable by
Lemma 4.3(b). Folding(S(K),E(K))with ξfold := min(δtar/10, ησ/(4(|b|+ 2)))yields unlabeled
(S′,E′)in[n ′](n ′≥n) with
|S′|√
n′ ≤(1 +ξ fold)
(
|b|+ 3
4ησ
)
≤ |b|+ησ =|b|+ δR
8 ≤ |b|+δR
4
and (usingξfold ≤δtar/10and2/n≤δ tar/10)
|E′|
n′ ≤ 6
10δtar +ξfold + 2
n ≤ 8
10δtar.
Finally, applying Lemma 4.4 with target spanLbig := max(L,⌈4(|b|+ 1)2/ε⌉+ 2)and γpatch :=
min(1,δR/(4(|b|+ 1)))produces N > Lbig ≥L and a complete restricted sparse rulerA⊆
{0,...,N} with (noting2 |E′|/n′+ 1/n′ ≤ 16
10 δtar + 1
20 δtar < 4δtar, so6
√
2|E′|/n′+ 1/n′ ≤
12√δtar ≤δR/4, andγpatch(|b|+δ R/4)≤δ R/4sinceδ R ≤1)
|A|√
N+ 1 ≤(1 +γ patch) |S′|√
n′+ 6
√
2|E′|
n′ + 1
n′ ≤ |b|+δR
4 + δR
4 + δR
4 ≤ |b|+δR.
Squaring and dividing byNgives
|A|2
N ≤ N+ 1
N (|b|+δ R)2 = (|b|+δ R)2 + (|b|+δ R)2
N ≤ |b|2 + ε
2 + ε
2 =|b| 2 +ε.
5 The Asymmetric Single-Atom Certificate (ν= 2000)
5.1 Why an Asymmetric Single-Atom Measure Approaches Leech’s Bound
Recall how Leech’s (1956) lower bound arises directly from the continuous autocorrelation
constraint: for any nonnegative Borel measureµon[0 ,1]with µ∗˜µ≥λ [−1,1] (Lebesgue measure
15

--- Page 16 ---
x∈[0,1]
densityg(x) =νb ⌊νx⌋
0 0.16 0.50 0.84 1.0
0.627
1.0
1.596
Left atombLδ0
bL = 0.62665032
g≡0
Flat plateau
g= 1/bL ≈1.5958
∫1
0 g(x)dx= 0.93457216
Figure 2: The kernel-verifiedν = 2000asymmetric single-atom height profile (mass = bL +∑
aba = 1.56122248,|b|2 = 2.4374156320573504<39/16 = 2.4375).
on[ −1,1]), writeµ∗˜µ= λ[−1,1] + ν, whereν≥ 0is a nonnegative Borel measure on[−1,1]of
total massν([−1,1]) = (
∫1
0 dµ)2 −2. For everyt>0,
0≤
⏐⏐⏐
∫1
0
eitxdµ(x)
⏐⏐⏐
2
=
∫1
−1
cos(tx)d(µ∗˜µ)(x)
= 2 sint
t +
∫1
−1
cos(tx)dν(x)≤ 2 sint
t +
(∫1
0
dµ
)2
−2,
since cos(tx) ≤1. Rearranging and maximizing overt> 0at the first positive roott∗≈4.493409
oftant=tyields Leech’s lower bound
(∫1
0
dµ
)2
≥max
t>0
(
2− 2 sint
t
)
= 2− 2 sint∗
t∗ = 2.434467256....
Observe that the inequality
∫1
−1 cos(tx) dν(x) ≤ν ([−1,1])is tight precisely when the excess
autocorrelation massν is concentrated atx= 0(where cos(0) = 1). A purely smooth density
on[0 ,1]cannot produce a point mass at0, while placingequalatoms at both endpoints0and
1creates excess mass atx= ±1(where cos(t∗) <0). The optimal continuous measure forA
is therefore stronglyasymmetric: a single Dirac atombLδ0 at x= 0( bR = 0, contributing the
exact excess atomb2
Lδ0 atx= 0) paired with a continuous densityg(x)that:
1. vanishes identically on an initial gap[0,x0]withx 0 ≈0.160;
2. rises monotonically from0to1 /bL across[ x0,1 −x0](with a slight initial inflection nearx0
before bending concavely toward the plateau);
3. locks onto the exact flat plateau g(x) = 1 /bL ≈ 1.5958on[1 −x0,1], where the bulk
autocorrelation vanishes (x+ t >1for t > x0) and coverage of distancest∈ [1 −x0,1]is
supplied purely bybLg(t) = 1.
Figure 2 plots our certifiedν = 2000profile, and Table 2 records the resolution convergence
across five discrete resolutions (with an informal empirical extrapolation toν→∞).
5.2 Exact Integer Certificate and Proof of Theorems 1.4 and 1.5
To verify(1) purely in exact natural-number arithmetic inside Lean 4’s kernel, we fixν = 2000
and denominatorQ= 108, settingba = Ba/Q (0 ≤a< 2000), bL = Lint/Q, andbR = 0, where:
Lint = 62,665,032, B a = 0for0≤a<320,
1999∑
a=320
Ba = 93,457,216.
16

--- Page 17 ---
Table 2: Convergence of asymmetric single-atom discrete profiles with resolutionν (gap relative
to Leech’s lower bound2.434467256...).
ResolutionνUpper bound|b| 2 Gap above Leech Notes
140 2.44550 0.01103Numerical optimum
280 2.44113 0.00666Numerical optimum
560 2.43895 0.00448Numerical optimum
1120 2.43786 0.00339Numerical optimum
2000(exact)2.4374156320573504 0.002948Kernel-verified in Lean 4 (<39/16)
∞(empirical)≈2.43678≈0.00231InformalO(1/ν)fit (not a proved bound)
Then (1) is algebraically equivalent to the4,000exact integer inequalities
2000
(1999−(i+e)∑
a=0
BaBa+i+e +L int Bi
)
≥10 16 (0≤i<2000, e∈{0,1}).(2)
For the tail indices1680 ≤i < 2000, the constant valueBi = 79,790satisfies2000 Lint Bi =
10,000,085,806,560,000 ≥ 1016 from the atom term alone. The complete list of all1 ,360
nontrivial interior weightsB320,...,B 1679 is printed verbatim in Appendix A, allowing standalone
verification of all4,000integer inequalities (2) directly from this manuscript. Across all indices
0≤i<2000ande∈{0,1}, the minimum left-hand side of (2) is
min
0≤i<2000,e∈{0,1}
LHS(i,e) = 10,000,012,978,316,000>10 16 (margin+ 12,978,316,000).
The total integer mass isLint + ∑1999
a=0 Ba = 156,122,248, giving
|b|2 =
(156,122,248
100,000,000
)2
= 24,374,156,320,573,504
10,000,000,000,000,000 = 2.4374156320573504< 39
16 = 2.4375.
Applying Theorem 1.2 immediately gives Theorem 1.4; settingε:= 39
16 −|b|2 = 843,679,426,496
1016 >0
yields|A|2/N≤39/16, i.e.,16|A| 2 ≤39N, proving Theorem 1.5.
6 Formal Verification in Lean 4
The complete proof of Theorems 1.2, 1.4, and 1.5 is formalized in Lean 4 (v4.31.0) with Mathlib
in the public MIT-licensed repository:
https://github.com/lluiseriksson/erdos-170-autocorrelation
Every proof step—from the Ruzsa primitive-root partition, finite-sum hypergeometric Chebyshev
concentration, simultaneous hyperplane covers, inductive cyclic coordinate folding, and Erdős–
Gál patching down to all4,000exact integer inequalities (2)—is verified directly by the Lean 4
kernel, withzerosorry,zeroadmit, andzeronative_decide.
6.1 Verbatim Definitions and Main Theorem Signatures
For complete transparency of the trusted base, we reproduce the core definitions and the
three headline theorem statements verbatim fromCarryFolding.lean, Profile.lean, and
Main.lean:
def IsCompleteRestrictedRuler (N : Nat) (A : Finset Nat) : Prop :=
(forall a in A, a <= N) /\
forall d : Nat, 1 <= d -> d <= N -> exists a in A, a + d in A
17

--- Page 18 ---
structure HeightProfile (nu : Nat) where
bins : Fin nu -> Real
atomL : Real
atomR : Real
hbins : forall a, 0 <= bins a
hatomL : 0 <= atomL
hatomR : 0 <= atomR
def HeightProfile.mass (b : HeightProfile nu) : Real :=
(sum a : Fin nu, b.bins a) + b.atomL + b.atomR
def CPlus (beta omega : HeightProfile nu) (i : Fin nu) (e : Fin 2) : Real :=
(nu : Real) * ((sum a : Fin nu, beta.bins a * omega.binAt (a.1 + i.1 + e.1)) +
beta.atomL * omega.bins i + omega.atomR * beta.bins <nu - 1 - i.1, by omega>)
theorem erdos_170_autocorrelation_bound
{nu : Nat} (hnu : 2 <= nu) (b : HeightProfile nu)
(hb : forall i : Fin nu, forall e : Fin 2, 1 <= CPlus b b i e)
(eps : Real) (heps : 0 < eps) (L : Nat) :
exists N > L, exists A : Finset Nat,
IsCompleteRestrictedRuler N A /\
((A.card : Real) ^ 2 / (N : Real) <= b.mass ^ 2 + eps)
theorem erdos_170_exact_bound (eps : Real) (heps : 0 < eps) (L : Nat) :
exists N > L, exists A : Finset Nat,
IsCompleteRestrictedRuler N A /\
((A.card : Real) ^ 2 / (N : Real) <=
(24374156320573504 : Real) / 10000000000000000 + eps)
theorem erdos_170_39_16 (L : Nat) :
exists N > L, exists A : Finset Nat,
IsCompleteRestrictedRuler N A /\ 16 * A.card ^ 2 <= 39 * N
(Rendered in ASCII above—translating Unicode quantifiers, sums, inequalities, and angle
brackets—from the exact Lean 4 source files in the repository. Note that the Lean theorems
establish the lim inf statement ∃N > L; deducing c2 = limN→∞M(N)2/N≤|b| 2 uses the
classical limit-existence theorem of Rédei and Rényi [7].)
6.2 Module Architecture and Axiom Audit
Table 3 summarizes the Lean 4 module architecture. Every one of the4,000pairs( i,e) ∈
{0,..., 1999}×{0,1}in (2) is verified directly by the Lean 4 kernel’sdecide tactic without
ever touchingnative_decide: the1 ,680active shifts0 ≤i< 1680(3 ,360inequalities) are parti-
tioned into8workload-balanced contiguous slices [0,109), [109,226), [226,352), [352,493),
[493,652), [652,841), [841,1087), [1087,1680) (Check/Slice0.lean–Slice7.lean), each
checked in roughly20s, and the320tail shifts1680 ≤i< 2000(640inequalities) are verified
by CertData.tail_ok checking2000 Lint Bi ≥1016 via decide; CertVerify.lean combines all
nine kernel certificates intocertProfile_cplus_ge_one.
Runninglake build AutocorrRulers followed bylake env lean CheckAxioms.lean pro-
duces the exact axiom output (verified on clean GitHub Actions CI run#46417359652):
’AutocorrRulers.erdos_170_autocorrelation_bound’ depends on axioms: [propext, Classical.choice, Quot.sound]
’AutocorrRulers.erdos_170_exact_bound’ depends on axioms: [propext, Classical.choice, Quot.sound]
’AutocorrRulers.erdos_170_39_16’ depends on axioms: [propext, Classical.choice, Quot.sound]
An independent arbitrary-precision Python script (scripts/verify_cert_exact.py) also veri-
fies all4,000integer inequalities and confirms the exact reduced fraction
|b|2 = 380,846,192,508,961
156,250,000,000,000 = 2.4374156320573504< 39
16.
18

--- Page 19 ---
Table 3: Lean 4.31.0 module inventory (all modules build with zerosorry, zeronative_decide,
zero warnings).
Module Role in the Formal Proof
RuzsaSplit.leanRuzsa partitionR 1 =A⊔BinZ/(p 0 −1)×F p0 (Lemma 2.1)
Profile.lean HeightProfile,CPlus/CMinus,Dominates, seed (Lemma 4.1)
FiniteHypergeom.leanFinite-sum hypergeometric variance≤mean & Chebyshev (Lemma 3.3)
HyperplaneCover.leanSimultaneous hyperplane covers overF q (Lemma 3.4)
SplitStep.leanSingle Ruzsa-split stepruzsa_split_step(Lemma 3.2, Thm. 3.5)
CarryFolding.leanRuzsa cyclic difference bases and carry-free translation averaging
FoldingAndPatching.leanCarry-synchronized cyclic bases (Lemma 4.2)
Patching.leanCyclic coordinate folding and Erdős–Gál patching (Lemmas 4.3, 4.4)
Tower.lean IsFoldable, bootstrap +K-step tower, Theorem 1.2
CertData.lean,Slice0..7ν= 2000,Q= 10 8 data and8kerneldecideslices
CertVerify.leanBridge from integer slices tocertProfile : HeightProfile 2000
Main.lean,CheckAxioms.leanTheorems 1.2, 1.4, 1.5 and axiom audit
7 Concluding Remarks and Open Questions
Theorem 1.2, Corollary 1.3, and Theorem 1.4 identify the limiting constant of Erdős Problem
#170 with the continuous autocorrelation infimumAand narrow its value to the interval
2.434467256... < c2 =A= lim
N→∞
M(N) 2
N ≤2.4374156320573504< 39
16,
closing99 .5%of the gap between Wichmann’s 1963 upper bound (3.000) and Leech’s 1956 lower
bound (2.434467256 ... ). While Corollary 1.3 resolves the asymptotic equivalencec2 = A, the
exact numerical and analytic determination ofAremains open:
1. Exact value of A= c2:Informal O(1/ν)extrapolation from the discrete LP optima in
Table 2 suggestsA≈ 2.43678(not a proved lower bound), still roughly0.00231above Leech’s
single-frequency lower bound. Can multi-frequency Fourier dual test functions (extending
Leech [6] and Bernshteyn–Tait [2]) raise the lower bound all the way toA?
2. Regularity and uniqueness of the extremal measure:Corollary 1.3 shows that the infimum
Ais attained by a weak-∗limit measure µ∈M +([0,1]). Does every minimizer take the
asymmetric single-atom formbLδ0 + g(x) dx (up to reflectionx↦→1 −x), and doesg satisfy
an explicit nonlinear integral equation on[x0,1−x 0]?
AI Assistance Disclosure.The mathematical proof strategy, numerical profile optimization,
Lean 4 formalization, and manuscript preparation were developed by the author with compu-
tational and formalization assistance from Google Antigravity AI agents. All mathematical
theorems and numerical inequalities were independently machine-checked by the Lean 4.31.0
kernel (withoutsorryornative_decide) and verified by continuous integration.
References
[1] Anonymous,Breaking the3barrier for restricted sparse rulers, preprint, November 2026.
[2] A. Bernshteyn and M. Tait,Improved lower bound for difference bases, Journal of Number
Theory199(2019), 159–173.
[3] P. Erdős and I. S. Gál,On the representation of1,2,...,N by differences, Indagationes
Mathematicae10(1948), 379–382.
[4] T. F. Bloom,Erdős Problem #170, https://www.erdosproblems.com/170, accessed
November 2026.
19

--- Page 20 ---
[5] L. Eriksson,Breaking the3Barrier for Erdős Problem #170: A Formally Verified Sparse
Ruler Bound25|A|2 ≤73N, AIRR.SCIENCE recordARR-2026-2HF5FA61MH8CQVM7, Novem-
ber 29, 2026,https://airr.science/papers/ARR-2026-2HF5FA61MH8CQVM7/.
[6] J. Leech,On the representation of1,2,...,n by differences, Journal of the London Mathe-
matical Society31(1956), 160–169.
[7] L. Rédei and A. Rényi,On the representation of the numbers1,2,...,N by means of
differences, Matematicheskii Sbornik24(66)(1949), 385–389.
[8] I. Z. Ruzsa,Solving a linear equation in a set of integers I, Acta Arithmetica65(1993),
259–282.
[9]schulzee ,An improved upper bound for restricted sparse rulers via iterated parity lifting,
GitHub preprint, November 30, 2026.
[10] B. Wichmann,A note on restricted difference bases, Journal of the London Mathematical
Society38(1963), 465–466.
20

--- Page 21 ---
A Complete Exact Integer Certificate (B320,...,B 1679)
For full standalone reproducibility from this manuscript alone, we print all1,360nontrivial
interior integer weightsB320,...,B 1679 of theν = 2000, Q= 108 certificate (Lint = 62,665,032,
B0 = ··· = B319 = 0, B1680 = ··· = B1999 = 79,790, ∑1999
a=0 Ba = 93,457,216). Each row begins
with its starting indexafollowed by the16consecutive integersB a,...,B a+15:
320: 33, 110, 186, 263, 340, 417, 494, 571, 648, 725, 802, 879, 957, 1034, 1112, 1189
336: 1267, 1344, 1422, 1500, 1578, 1656, 1734, 1812, 1890, 1968, 2046, 2125, 2203, 2281, 2360, 2438
352: 2517, 2595, 2674, 2753, 2832, 2911, 2990, 3069, 3148, 3227, 3306, 3385, 3464, 3544, 3623, 3703
368: 3782, 3862, 3941, 4021, 4101, 4181, 4260, 4340, 4420, 4500, 4580, 4661, 4741, 4821, 4901, 4982
384: 5062, 5142, 5223, 5303, 5384, 5465, 5545, 5626, 5707, 5788, 5869, 5950, 6031, 6112, 6193, 6274
400: 6355, 6437, 6518, 6599, 6681, 6762, 6844, 6925, 7007, 7088, 7170, 7252, 7334, 7415, 7497, 7579
416: 7661, 7743, 7825, 7907, 7989, 8072, 8154, 8236, 8318, 8401, 8483, 8566, 8648, 8731, 8813, 8896
432: 8979, 9061, 9144, 9227, 9310, 9392, 9475, 9558, 9641, 9724, 9807, 9891, 9974, 10057, 10140, 10223
448: 10307, 10390, 10473, 10557, 10640, 10724, 10807, 10891, 10974, 11058, 11142, 11225, 11309, 11393, 11477, 11561
464: 11644, 11728, 11812, 11896, 11980, 12064, 12148, 12233, 12317, 12401, 12485, 12569, 12654, 12738, 12822, 12907
480: 12991, 13075, 13160, 13244, 13329, 13413, 13498, 13583, 13667, 13752, 13837, 13921, 14006, 14091, 14176, 14260
496: 14345, 14430, 14515, 14600, 14685, 14770, 14855, 14940, 15025, 15110, 15195, 15280, 15365, 15451, 15536, 15621
512: 15706, 15792, 15877, 15962, 16047, 16133, 16218, 16304, 16389, 16474, 16560, 16645, 16731, 16816, 16902, 16988
528: 17073, 17159, 17244, 17330, 17416, 17501, 17587, 17673, 17758, 17844, 17930, 18016, 18102, 18187, 18273, 18359
544: 18445, 18531, 18617, 18703, 18788, 18874, 18960, 19046, 19132, 19218, 19304, 19390, 19476, 19562, 19648, 19734
560: 19820, 19907, 19993, 20079, 20165, 20251, 20337, 20423, 20509, 20596, 20682, 20768, 20854, 20940, 21026, 21113
576: 21199, 21285, 21371, 21458, 21544, 21630, 21716, 21803, 21889, 21975, 22062, 22148, 22234, 22320, 22407, 22493
592: 22579, 22666, 22752, 22838, 22925, 23011, 23097, 23184, 23270, 23356, 23443, 23529, 23615, 23702, 23788, 23874
608: 23961, 24047, 24133, 24220, 24306, 24392, 24479, 24565, 24651, 24738, 24824, 24910, 24997, 25083, 25169, 25256
624: 25342, 25428, 25515, 25601, 25687, 25773, 25860, 25946, 26032, 26119, 26205, 26291, 26377, 26464, 26550, 26636
640: 26722, 26809, 26895, 26981, 27067, 27153, 27239, 27326, 27412, 27498, 27584, 27670, 27756, 27842, 27929, 28015
656: 28101, 28187, 28273, 28359, 28445, 28531, 28617, 28703, 28789, 28875, 28961, 29047, 29133, 29219, 29304, 29390
672: 29476, 29562, 29648, 29734, 29819, 29905, 29991, 30077, 30163, 30248, 30334, 30420, 30505, 30591, 30677, 30762
688: 30848, 30933, 31019, 31105, 31190, 31276, 31361, 31446, 31532, 31617, 31703, 31788, 31873, 31959, 32044, 32129
704: 32215, 32300, 32385, 32470, 32556, 32641, 32726, 32811, 32896, 32981, 33066, 33151, 33236, 33321, 33406, 33491
720: 33576, 33661, 33746, 33830, 33915, 34000, 34085, 34169, 34254, 34339, 34423, 34508, 34592, 34677, 34761, 34846
736: 34930, 35015, 35099, 35183, 35268, 35352, 35436, 35521, 35605, 35689, 35773, 35857, 35941, 36025, 36109, 36193
752: 36277, 36361, 36445, 36529, 36613, 36696, 36780, 36864, 36948, 37031, 37115, 37198, 37282, 37365, 37449, 37532
768: 37616, 37699, 37782, 37866, 37949, 38032, 38115, 38198, 38282, 38365, 38448, 38531, 38613, 38696, 38779, 38862
784: 38945, 39028, 39110, 39193, 39276, 39358, 39441, 39523, 39606, 39688, 39770, 39853, 39935, 40017, 40099, 40182
800: 40264, 40346, 40428, 40510, 40592, 40674, 40756, 40837, 40919, 41001, 41082, 41164, 41246, 41327, 41409, 41490
816: 41572, 41653, 41734, 41815, 41897, 41978, 42059, 42140, 42221, 42302, 42383, 42464, 42545, 42625, 42706, 42787
832: 42867, 42948, 43029, 43109, 43189, 43270, 43350, 43430, 43511, 43591, 43671, 43751, 43831, 43911, 43991, 44071
848: 44151, 44230, 44310, 44390, 44469, 44549, 44628, 44708, 44787, 44866, 44946, 45025, 45104, 45183, 45262, 45341
864: 45420, 45499, 45578, 45656, 45735, 45814, 45892, 45971, 46049, 46128, 46206, 46284, 46363, 46441, 46519, 46597
880: 46675, 46753, 46831, 46909, 46987, 47064, 47142, 47219, 47297, 47374, 47452, 47529, 47606, 47684, 47761, 47838
896: 47915, 47992, 48069, 48146, 48223, 48299, 48376, 48452, 48529, 48605, 48682, 48758, 48835, 48911, 48987, 49063
912: 49139, 49215, 49291, 49367, 49442, 49518, 49594, 49669, 49745, 49820, 49895, 49971, 50046, 50121, 50196, 50271
928: 50346, 50421, 50496, 50571, 50645, 50720, 50794, 50869, 50943, 51018, 51092, 51166, 51240, 51314, 51388, 51462
944: 51536, 51610, 51683, 51757, 51831, 51904, 51978, 52051, 52124, 52197, 52270, 52344, 52416, 52489, 52562, 52635
960: 52708, 52780, 52853, 52925, 52998, 53070, 53142, 53214, 53286, 53358, 53430, 53502, 53574, 53646, 53717, 53789
976: 53860, 53932, 54003, 54075, 54146, 54217, 54288, 54359, 54430, 54500, 54571, 54642, 54712, 54783, 54853, 54924
992: 54994, 55064, 55134, 55204, 55274, 55344, 55414, 55483, 55553, 55623, 55692, 55761, 55831, 55900, 55969, 56038
1008: 56107, 56176, 56245, 56313, 56382, 56451, 56519, 56588, 56656, 56724, 56792, 56860, 56928, 56996, 57064, 57132
1024: 57199, 57267, 57334, 57402, 57469, 57536, 57604, 57671, 57738, 57805, 57871, 57938, 58005, 58071, 58138, 58204
1040: 58270, 58337, 58403, 58469, 58535, 58601, 58666, 58732, 58798, 58863, 58929, 58994, 59059, 59125, 59190, 59255
1056: 59320, 59384, 59449, 59514, 59578, 59643, 59707, 59771, 59836, 59900, 59964, 60028, 60092, 60155, 60219, 60283
1072: 60346, 60409, 60473, 60536, 60599, 60662, 60725, 60788, 60851, 60913, 60976, 61039, 61101, 61163, 61225, 61288
1088: 61350, 61412, 61473, 61535, 61597, 61658, 61720, 61781, 61843, 61904, 61965, 62026, 62087, 62148, 62208, 62269
1104: 62330, 62390, 62450, 62511, 62571, 62631, 62691, 62751, 62811, 62870, 62930, 62989, 63049, 63108, 63167, 63227
1120: 63286, 63345, 63403, 63462, 63521, 63579, 63638, 63696, 63754, 63813, 63871, 63929, 63987, 64044, 64102, 64160
1136: 64217, 64274, 64332, 64389, 64446, 64503, 64560, 64617, 64673, 64730, 64787, 64843, 64899, 64956, 65012, 65068
1152: 65124, 65179, 65235, 65291, 65346, 65402, 65457, 65512, 65567, 65622, 65677, 65732, 65787, 65842, 65896, 65951
1168: 66005, 66059, 66113, 66167, 66221, 66275, 66329, 66382, 66436, 66489, 66543, 66596, 66649, 66702, 66755, 66808
1184: 66860, 66913, 66966, 67018, 67070, 67123, 67175, 67227, 67279, 67330, 67382, 67434, 67485, 67536, 67588, 67639
1200: 67690, 67741, 67792, 67843, 67893, 67944, 67994, 68045, 68095, 68145, 68195, 68245, 68295, 68345, 68394, 68444
1216: 68493, 68543, 68592, 68641, 68690, 68739, 68788, 68836, 68885, 68933, 68982, 69030, 69078, 69126, 69174, 69222
1232: 69270, 69317, 69365, 69412, 69460, 69507, 69554, 69601, 69648, 69695, 69741, 69788, 69834, 69881, 69927, 69973
1248: 70019, 70065, 70111, 70157, 70202, 70248, 70293, 70339, 70384, 70429, 70474, 70519, 70564, 70608, 70653, 70697
1264: 70742, 70786, 70830, 70874, 70918, 70962, 71006, 71049, 71093, 71136, 71179, 71222, 71266, 71308, 71351, 71394
1280: 71437, 71479, 71522, 71564, 71606, 71648, 71690, 71732, 71774, 71816, 71857, 71899, 71940, 71981, 72022, 72063
1296: 72104, 72145, 72186, 72226, 72267, 72307, 72347, 72387, 72427, 72467, 72507, 72547, 72587, 72626, 72665, 72705
1312: 72744, 72783, 72822, 72861, 72899, 72938, 72977, 73015, 73053, 73091, 73129, 73167, 73205, 73243, 73281, 73318
1328: 73356, 73393, 73430, 73467, 73504, 73541, 73578, 73615, 73651, 73688, 73724, 73760, 73796, 73832, 73868, 73904
1344: 73940, 73975, 74011, 74046, 74081, 74116, 74151, 74186, 74221, 74256, 74290, 74325, 74359, 74393, 74427, 74461
1360: 74495, 74529, 74563, 74596, 74630, 74663, 74696, 74730, 74763, 74796, 74828, 74861, 74894, 74926, 74959, 74991
1376: 75023, 75055, 75087, 75119, 75151, 75182, 75214, 75245, 75276, 75307, 75339, 75369, 75400, 75431, 75462, 75492
1392: 75523, 75553, 75583, 75613, 75643, 75673, 75703, 75732, 75762, 75791, 75820, 75850, 75879, 75908, 75937, 75965
1408: 75994, 76022, 76051, 76079, 76107, 76136, 76163, 76191, 76219, 76247, 76274, 76302, 76329, 76356, 76383, 76410
1424: 76437, 76464, 76491, 76517, 76544, 76570, 76596, 76622, 76648, 76674, 76700, 76726, 76751, 76777, 76802, 76827
1440: 76852, 76877, 76902, 76927, 76952, 76976, 77001, 77025, 77049, 77074, 77098, 77122, 77145, 77169, 77193, 77216
1456: 77240, 77263, 77286, 77309, 77332, 77355, 77378, 77400, 77423, 77445, 77467, 77489, 77512, 77534, 77555, 77577
1472: 77599, 77620, 77642, 77663, 77684, 77705, 77726, 77747, 77768, 77788, 77809, 77829, 77850, 77870, 77890, 77910
1488: 77930, 77950, 77969, 77989, 78008, 78028, 78047, 78066, 78085, 78104, 78123, 78142, 78160, 78179, 78197, 78215
1504: 78233, 78252, 78269, 78287, 78305, 78323, 78340, 78358, 78375, 78392, 78409, 78426, 78443, 78460, 78476, 78493
1520: 78509, 78526, 78542, 78558, 78574, 78590, 78606, 78621, 78637, 78652, 78668, 78683, 78698, 78713, 78728, 78743
1536: 78758, 78772, 78787, 78801, 78815, 78830, 78844, 78858, 78872, 78885, 78899, 78913, 78926, 78939, 78953, 78966
1552: 78979, 78992, 79004, 79017, 79030, 79042, 79055, 79067, 79079, 79091, 79103, 79115, 79127, 79138, 79150, 79161
1568: 79173, 79184, 79195, 79206, 79217, 79228, 79238, 79249, 79259, 79270, 79280, 79290, 79300, 79310, 79320, 79330
1584: 79340, 79349, 79358, 79368, 79377, 79386, 79395, 79404, 79413, 79422, 79430, 79439, 79447, 79455, 79464, 79472
1600: 79480, 79488, 79495, 79503, 79511, 79518, 79526, 79533, 79540, 79547, 79554, 79561, 79568, 79574, 79581, 79587
1616: 79594, 79600, 79606, 79612, 79618, 79624, 79629, 79635, 79641, 79646, 79651, 79657, 79662, 79667, 79672, 79676
1632: 79681, 79686, 79690, 79695, 79699, 79703, 79707, 79711, 79715, 79719, 79723, 79726, 79730, 79733, 79737, 79740
1648: 79743, 79746, 79749, 79752, 79754, 79757, 79759, 79762, 79764, 79766, 79768, 79770, 79772, 79774, 79776, 79777
1664: 79779, 79780, 79782, 79783, 79784, 79785, 79786, 79787, 79788, 79788, 79789, 79789, 79789, 79790, 79790, 79790
21
