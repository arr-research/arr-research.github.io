# Higher-Dimensional Restricted Sparse Rulers: Exact Asymptotic Scaling, Strict Non-Tensorizability, Spectral Barriers, and Unrestricted Difference Bases

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Identifier:** `ARR-2026-4XQ0BJWKA39NQRY9` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (code/Lean 4)  
**Verification Repository:** https://github.com/lluiseriksson/higher-dim-sparse-rulers (`v1.2.3`)  
**Canonical PDF SHA-256:** `cdced8040f9849b915b2f85ecaf429e5d618f65a5fa48aa7714012feed132819`

## Abstract

Building on the 1D continuous transfer framework for Erdos Problem 170 (ARR-2026-3Y19VD63TP8SHBP5 v1), we establish the exact higher-dimensional theory for d-dimensional restricted sparse rulers A subseteq {0,...,N}^d satisfying [-N,N]^d cap Z^d subseteq A - A, with asymptotic constant c_d := lim_{N->infty} F_d(N)/N^(d/2). First, we lift the window-matching-F_q-projection-carry-folding pipeline to Z^d via round-robin cubical carry-folding and a d-dimensional anchor-cube repair lemma (Theorem 2.1). Second, combining a marginal-projection lower bound with an explicit face-corner plus bulk measure mu_d^face, we prove that alpha_d := c_d / 2^(d/2) is monotone non-decreasing and uniformly bounded above by sqrt(2), yielding existence of alpha_infty in [c_1/sqrt(2), sqrt(2)] subset (1.1032939, 1.4142136], the exact exponential base lim_{d->infty} c_d^(1/d) = sqrt(2), closed-form 4D non-tensorizability c_4 <= 4*sqrt(2) < K_0^2 <= c_1^4, and universal exponential non-tensorizability against every fixed block dimension k >= 1 (Theorem 3.1). Third, using AST-audited zero-float integer certificates via 3-prime Number Theoretic Transforms and exact multivariate degree-3 Bernstein positivity (bicubic in 2D, tricubic in 3D, quadcubic in 4D), we prove hierarchical strict non-tensorizability across 2D, 3D, and 4D: 2.20658888 < c_2 < 2.3523544921 < K_0 <= c_1^2, 3.12058792 < c_3 < 3.6707159542 < c_2^ub c_1^ub < c_1^3, and 4.41317776 < c_4 < 5.4571234398 < (c_2^ub)^2 < 4*sqrt(2) < c_1^4 (Theorem 4.1). Unbiased free optimization reveals spontaneous D_4 -> Z_2 symmetry breaking in 2D onto two adjacent corner atoms plus a smooth bulk density with a D-shaped zero-density void, and a 4D topological transition. Fourth, we prove an exact universal Delsarte / Cohn-Elkies spectral barrier via the explicit positive-definite distribution T_d := 2^(d-1)(K_0 - 2) delta_0 + Leb|_{[-1,1]^d} capping all negative-definite Delsarte-Fourier kernels at 2^(d-1) K_0 < 2^(d-1) c_1^2, alongside empirical collapse of DNN, Parrilo K_1, and CP relaxations (Theorem 5.1). Finally, we prove the unrestricted difference-basis transfer theorem d* = 1/A (Theorem 6.1) and a quantitative 1D endpoint-atom exclusion a_0 a_1 < 95/100000 (Theorem 6.2). Twenty algebraic lemmas and a native-kernel 2D certificate (c_2 < 2.42199 < K_0 <= c_1^2) are formally verified in Lean 4.36.0 (0 sorry, 0 warnings, 0 native_decide).

## Full Extracted Text

--- Page 1 ---
Higher-Dimensional Restricted Sparse Rulers:
Exact Asymptotic Scaling, Strict Non-Tensorizability,
Spectral Barriers, and Unrestricted Difference Bases
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
Building on the 1D continuous transfer framework for Erdős Problem 170 (restricted
sparse rulers), we establish a self-contained higher-dimensional theory ford-dimensional
restricted sparse rulersA⊆{ 0,...,N} d satisfying[ −N,N ]d ∩Z d ⊆A−A , with asymp-
totic constant cd := limN→∞Fd(N)/Nd/2. First, we prove the d-dimensional transfer
theorem cd = Md (Theorem 2.4), combining a direct Dirac-comb weak-* compactness
converse with a self-contained five-stageZd forward transfer (proving in full the simultane-
ous Fq-projection, cyclic difference-basis, and iterated common-carry lemmas, followed by
cubical window discretization with atom-safe parameter coupling, round-robin cubical carry-
folding with PNT axis equalization, cyclic-digit expansion, and all-orthantd-dimensional
anchor-cube repair). Second, combining a marginal-projection lower bound with an explicit
face-corner plus bulk measureµface
d , we prove that the normalized sequenceαd := cd/2d/2
is monotone non-decreasing and uniformly bounded above by
√
2, yielding existence of
α∞ := limd→∞cd/2d/2 ∈[c1/
√
2,
√
2] ⊂(1.103283,1.414214], the exact exponential base
limd→∞c1/d
d =
√
2, closed-form 4D non-tensorizabilityc4 ≤4
√
2<K 2
0 ≤c4
1, and universal
exponential non-tensorizability against every fixed block dimensionk≥ 1(Theorem 3.1).
Third, using AST-audited zero-float integer verifiers via 3-prime Number Theoretic Trans-
forms and exact multivariate degree-3 Bernstein positivity (bicubic in 2D, tricubic in 3D,
quadcubic in 4D), we certify hierarchical strict non-tensorizability across 2D, 3D, and 4D:
2.206566<c 2 <2.3523544921<K 0 ≤c2
1,
3.120555<c 3 <3.6707159542<c ub
2 cub
1 <K 3/2
0 ≤c3
1,
4.413132<c 4 <5.4571234398<(c ub
2 )2 <4
√
2<K 2
0 ≤c4
1
(Theorem 4.1); the complete16 ×8half-grid (mirrored across y = 1/2to16 ×16) of a
Lean-verified 2D integer certificate provingc2 <2.421987 <K0 ≤c2
1 is printed verbatim in
Appendix A. Unbiased free optimization reveals spontaneousD4 →Z 2 symmetry breaking
onto two adjacent corner atoms plus a smooth bulk density featuring a D-shaped zero-density
void. Fourth, we prove an exact universal Delsarte / Cohn–Elkies spectral barrier via the
positive-definite measure Td := 2 d−1(K0 −2)δ0 + Leb|[−1,1]d : no Delsarte–Leech kernel
K(t) = c−g (t) ≥0on[ −1,1]d (c >0, g positive-definite) can exceed1
c
∫
[−1,1]d K(t) dt≤
2d−1K0 (Theorem 5.1); moreover, finite-grid doubly-nonnegative (DNN), Parrilo Level-1
copositive (K1), and completely-positive (CP) relaxations collapse empirically to2d−1SDP1.
Finally, we prove thed-dimensional unrestricted difference-basis transfer theoremd∗
d =
A−1
d (Theorem 6.1) and a quantitative 1D endpoint-atom exclusiona0a1 < 95/100000
(Theorem 6.3). Twenty core algebraic lemmas, post-certificate rational inequalities, and the
16 ×162D certificate (M2 <2.42199 <K0 ≤c2
1) are formally kernel-checked in Lean 4.36.0
(0 sorry, 0 native_decide, standard axioms only), while the sharper m = 128(2D),
m= 24(3D), and m= 8(4D) bounds are verified by AST-audited zero-float Python integer
NTT/CRT scripts.
1
AIRR.SCIENCE  ·  ARR-2026-4XQ0BJWKA39NQRY9 v1  [Combinatorics]  4 Dec 2026

--- Page 2 ---
Repository, Release & Verification:github.com/lluiseriksson/higher-dim-sparse-rulers
(tag v1.2.3; MIT license for code/Lean 4, CC-BY-4.0 for manuscript). Prepared with Google
Antigravity AI assistance; all formal proofs, AST-audited zero-float integer verifiers, and CI
builds are independently machine-verified.
1 Introduction
For an integerN≥ 1, arestricted sparse ruler(orrestricted difference basis) of spanN is a
subset A⊆{ 0,1,...,N} such that{0,1,...,N}⊆A−A . EstimatingF1(N) := min|A|and the
limiting constantc1 := limN→∞F1(N)/
√
N (often writtenρ= c2
1) is Erdős Problem 170, rooted
in the classical works of Erdős–Gál [1], Rédei–Rényi [2], Leech [3], and Wichmann [4]. Leech [3]
proved unconditionally thatc2
1 ≥K0 := 2 −2 cosθ = 2.4344672564 ... , whereθ≈ 4.4934094579
is the smallest positive root oftanθ = θ. Recent advances by Kravitz [7], Chen–Gu [9], Saarela–
Vanhatalo [8], and the continuous transfer framework of [10] (ARR-2026-3Y19VD63TP8SHBP5 v1)
give the continuous variational formulation
c1 = min
{
∥µ∥:µ≥0,supp(µ)⊆[0,1], µ∗˜µ≥Leb| [−1,1]
}
∈(1.5602939647,1.5610178217),
(1)
where˜µ(E) :=µ(−E)and∥µ∥:=µ([0,1]).
In higher dimensionsd≥ 2, a d-dimensional restricted sparse rulerof spanN is a finite
set A⊆{ 0,...,N} d whose difference set covers the entire integer cube[−N,N ]d ∩Z d ⊆A−A .
Write
Fd(N) := min
{
|A|:A⊆{0,...,N} d,[−N,N] d ∩Z d ⊆A−A
}
, c d := lim
N→∞
Fd(N)
Nd/2 .
A naive Cartesian productAd
1 of 1D rulers givescd ≤c d
1 (and for Wichmann rulers,c2 ≤3);
Saarela–Vanhatalo [8] linked sparse rulers to unbordered partial words. Until now, however,
neither the exact variational characterization ofcd, nor its high-dimensional asymptotic growth
rate, nor strict non-tensorizabilitycd <cd
1 across d= 2,3,4, nor the exactd-dimensional transfer
theorem for unrestricted difference bases had been established.
Self-containedness and dependency accounting.To ensure complete auditability directly
from this manuscript without unverified external dependencies: (i) Section 2 states and proves in
full the three finite-combinatorics lemmas needed for our discrete forward transfers (Lemmas 2.1,
2.2, and 2.3, adapted from Ruzsa [5], Banakh–Gavrylkiv [6], and [10]), making both Theorems 2.4
and 6.1 100% self-contained; (ii) all headline results in Theorems 3.1, 4.1 (all strict non-
tensorizability inequalities c2 < K0 ≤c 2
1, c3 < K3/2
0 ≤c 3
1, c4 < (cub
2 )2 < 4
√
2< K2
0 ≤c 4
1),
and 5.1 (the universal ceiling2 d−1K0) are completely unconditional via Leech’s published
bound c2
1 ≥K 0 [3]; (iii) only the secondary comparisons that sharpen√K0 ≈1.560278to
1.5602939647(strict separation2 d−1K0 <2d−1c2
1, the refinedc1-based lower column in Table 1,
andc ub
2 cub
1 ≈3.672067) invoke the 1D numerical enclosure (1) from [10].
2 Thed-Dimensional Transfer Theorem
Throughout this section we write[m] := {0,1,...,m− 1}for any positive integerm, reserve
d≥ 1strictly for the ambient dimension, and denote integer lag vectors bym,u,w ∈Z d. Define
thed-dimensional continuous variational constant
Md := inf
{
∥µ∥:µ∈M +([0,1] d), µ∗˜µ≥Leb|[−1,1]d
}
,(2)
where M+([0,1]d)is the cone of finite nonnegative Borel (Radon) measures on[0,1]d. By Banach–
Alaoglu weak-* compactness of norm-bounded subsets ofM+([0,1]d)and weak-* continuity of
µ↦→µ∗˜µ, the infimum in (2) is attained.
2

--- Page 3 ---
Table 1: Certified enclosures forcd = Md, normalized constantsαd = cd/2d/2, and comparisons
with tensor products. Unconditional lower bounds use Leech [3] (2(d−1)/2√K0:2 .206566,
3.120555,4.413132); the sharper bracketed floors use (1) (c1 >1.5602939647).
dLower bound oncd (Leech / (1)) Upper bound oncd αd =cd/2d/2 Comparison vs. tensor products
1 1.560277/1.5602939647 1.5610178217[10](1.103283,1.103807)Baselinec 1
2 2.206566/2.206588882.3523544921(Thm. 4.1)(1.103283,1.176178)<K 0 ≤c21 (−3.37%,−21.59%vs.3)
3 3.120555/3.120587923.6707159542(Thm. 4.1)(1.103283,1.297795)<c ub2 cub1 ≈3.6721<K3/2
0 ≤c31 (−3.36%)
4 4.413132/4.413177765.4571234398(Thm. 4.1)(1.103283,1.364281)<(c ub2 )2 ≈5.5336<4√2<K20 ≤c41 (−7.92%)
≥5 2(d−1)/2√K0
√2·2d/2(µfaced )(1.103283, √2] lim d→∞c1/d
d =√2<c1/k
k ∀k≥1
2.1 Three Self-Contained Finite Combinatorics Lemmas
To keep the proofs of Theorems 2.4 and 6.1 entirely self-contained, we first state and prove the
three discrete primitives used in the forward transfer.
Lemma 2.1(Simultaneous Fq-projection, adapted from [10]).Let q be a prime,B⊆ [n]d a
finite set of lattice sites, andJ⊆{ m ∈Z d \{0}:m >lex 0}a nonempty set of lexicographically
positive shifts. Suppose that for everym∈J there exists a matchingMm of q+ 1vertex-disjoint
unordered edges{b,b+m }⊂B . Put h := |J|+ 1and G := (F2h+1
q )∗ ∼= (Z/qZ)2h+1. Then
there exists a cylinderS⊆B×G with |S|≤|B|q h (hence |S|/
√
nd|G|≤|B|/
√
ndq) such that
the fraction of pairs(m,g)∈J×Gomitted fromS−Sis at most q+1
q(q−1) + q+1
q3 .
Proof. Because every unordered edge{b,b′}⊂B uniquely determines its lexicographically
positive differencem= ±(b′−b), the matchings{Mm}m∈J are pairwise edge-disjoint. For each
m ∈J , introduce a private2-dimensionalFq-plane Em ∼= F2
q and assign theq+ 1edges of Mm
bijectively to theq+ 1lines through the origin inEm. For each vertexb∈B and eachm ∈J ,
assign tobthe line of its incident edge inMm ifbis matched in Mm, and otherwise a line
along a coordinate private to(b,m). Add two further coordinates private to each vertexbso
that every vertexb ∈B receives h+ 1 = |J|+ 2independent lines. In the direct sumW of all
these spaces, letUb ⊂W be the direct sum of theh+ 1lines assigned tob, so dimUb = h+ 1.
For any matched edge{b,b′}∈M m assigned to lineL⊂E m, edge-disjointness guarantees
that no other block shares a nonprivate line betweenbandb ′, so Ub ∩Ub′ = L and hence
dim(Ub +Ub′) = 2(h+ 1)−1 = 2h+ 1.
Now choose a linear mapT : W→V := F2h+1
q uniformly at random. Define the cylinderS⊆
B×V ∗by assigning fibreT(Ub)⊥⊆V ∗tobwhenever T is injective onUb (size q(2h+1)−(h+1) =
qh) and the empty fibre otherwise. Thus|S|≤|B|q h deterministically. Call an edgee= {b,b′}∈
Mm (with lineL= Fqwe)regularif T is injective onUb +Ub′. Then both endpoints are retained,
T(Ub)∩T(Ub′) = T(L), and taking annihilators givesT(Ub)⊥−T(Ub′)⊥= T(Ub)⊥+T(Ub′)⊥=
T(L)⊥, covering every functionalg∈T (L)⊥at shift±m. For a fixed nonzero vector inW, its
image underT is uniform onV, so a union bound over the(q2h+1 −1)/(q−1)lines in Ub + Ub′
givesPr(eirregular)≤ q2h+1−1
(q−1)q2h+1 < 1
q−1 .
For any fixed target(m,g) ∈J×V ∗, the pullback functionalg◦T| Em vanishes on at least
one of theq+ 1lines Le ⊂Em. Hence(m ,g)can be omitted fromS−S only ifg∈T (Le)⊥
for some irregular edgee∈M m. For any fixede∈M m, ifTwe ̸= 0then |T(Le)⊥|/|V∗|= q−1,
while ifTwe = 0(probability q−(2h+1) ≤q −3 since h≥ 2) the fraction is at most1. Thus the
fraction of functionalsg∈V ∗charged toe is at mostq−11eirregular +1 Twe=0, with expectation
at most 1
q(q−1) + q−3. Summing over theq+ 1edges of Mm and averaging overm ∈J shows
that the expected omitted fraction inJ×G is at most q+1
q(q−1) + q+1
q3 ; picking one realization at
or below the mean completes the proof.
Lemma 2.2(Cyclic difference bases of periodu(u−1), Ruzsa [5] & Banakh–Gavrylkiv [6]).For
every primeu≥ 3and b:= u(u−1), there exists a setS⊆ [b]with |S|≤u + 4√u+ 4such that
3

--- Page 4 ---
S−S≡Z/bZ (modb )(equivalently, every residue r∈ [b]satisfies r∈S−S or r−b∈S−S
inZ).
Proof. IdentifyZ/bZ ∼= Z/(u−1)Z×F u via the Chinese Remainder Theorem, fix a primitive root
g∈F ×
u, and letS0 := {(i,gi) : 0 ≤i<u− 1}(|S0|= u−1). For any(a,t)with a̸≡ 0 ( modu− 1)
and t̸= 0, we havega −1 ̸= 0in Fu, sogj(ga −1) = t has a unique solutionj∈Z/ (u−1)Z,
yielding( j+a,gj+a)−(j,gj) = (a,t) ∈S0 −S0. To cover the two coordinate axes (a= 0or t= 0),
observe that for any cyclic groupZ/vZ, takingl := ⌈√v⌉and Av := [l] ∪{l, 2l,...,l 2}modv
(|Av|≤ 2⌈√v⌉) covers every1≤r<v as l⌈r/l⌉−(l⌈r/l⌉−r). Adjoining{0}×Au and Au−1 ×{0}
toS 0 yieldsSof size at most(u−1) + 2⌈ √u⌉+ 2⌈√u−1⌉≤u+ 4 √u+ 4.
Lemma 2.3(Iterated common-carry digits, adapted from [10]).For every η∈ (0,1)and every
threshold V0 ≥1, there exist an integer periodv≥V 0 and a digit setP⊆ [v]with |P|≤ (1+ η)√v
such that: (i) for everyr∈ [v]and a∈{ 0,1}, there existsc∈{ 0,1}with r+ a−vc∈P−P in
Z; and (ii) for all but at mostηv residues r∈ [v], a single common carry bitc= c(r) ∈{0,1}
works simultaneously for botha= 0anda= 1.
Proof. Fix a primeu≥ 5so b:= u(u−1) ≥20, and letS⊆ [b]be given by Lemma 2.2. Put
l := ⌊b/4⌋. For each0 ≤r < l, fix cyclic witnessesx0,y0 ∈S satisfying y0 −x0 ≡r (modb )
and x1,y1 ∈S satisfying y1 −x1 ≡r + 1 (modb ). Consider the three circular translatesS+ jl
(modb )( j∈{ 0,1,2}): since the shifts are separated byl and3 l≤b−l , at most one shift
places x0 + jlmodb in[ b−l,b )and at most one shift placesx1 + jlmodb in[ b−l,b ). Hence
at least onej∈{ 0,1,2}keeps both shifted start pointsx′
0,x′
1 in[0 ,b−l ), soy′
0 = x′
0 + r and
y′
1 = x′
1 + r+ 1lie in[0 ,b)without wrap, giving both r and r+ 1as ordinary differences in
(S+ jlmodb ) −(S+ jlmodb )with carry c= 0. By pigeonhole, one translateS′⊆[b]works
with common carryc= 0for at leastl/3≥b/24residuesr∈[b].
Now choose an integera0 ≥1with(23 /24)a0 ≤η , and then chooseu large enough that
v:= ba0 ≥V0 and( u+ 4√u+ 4)/
√
u(u−1)≤ (1 + η)1/a0 . Let P⊆ [v]be the set of all base-b
integers ∑a0−1
i=0 pibi with pi ∈S ′, so|P|= |S′|a0 ≤(1+ η)√v. For any targetr= ∑a0−1
i=0 ribi ∈[v]
and incoming bita∈{ 0,1}, propagate carries c0 = a,c1,...,c a0 ∈{0,1}digit-by-digit via
ri+ ci−bci+1 ∈S ′−S′(using0 ∈S ′−S′when ri+ ci = bwith ci+1 = 1, and choosingci+1 = 0
whenever ri is one of the≥b/24synchronized digits of S′). The weighted sum telescopes to
r+ a−vc a0 ∈P−P . As soon as at least one digitri is synchronized,ci+1 = 0for both a= 0
and a= 1, forcing identical outgoing carryca0 . At most(1 −1/24)a0 v≤ηv residues r∈ [v]have
no synchronized digit.
2.2 Proof of thed-Dimensional Transfer Theorem
Theorem 2.4( d-Dimensional Transfer Theorem).For every integerd≥ 1, the limitcd :=
limN→∞Fd(N)/Nd/2 exists and equalsMd.
Proof. Part 1: Converse ( lim infN→∞Fd(N)/Nd/2 ≥M d).For each N≥ 1, let AN ⊆
{0,...,N} d be an optimald-dimensional restricted ruler with|AN|= Fd(N)and[ −N,N ]d∩Zd ⊆
AN −AN, and define the finite nonnegative Borel measure on[0,1]d
νN :=N −d/2 ∑
a∈AN
δa/N ∈M+([0,1] d).
Then supp(νN) ⊆[0,1]d and ∥νN∥= Fd(N)/Nd/2, which is uniformly bounded inN (a d-fold
Cartesian product of Wichmann rulers givesFd(N) ≤(2
√
N+ 2)d). Pass to a subsequenceNj →
∞attaining L := lim infN→∞Fd(N)/Nd/2. By Banach–Alaoglu compactness inM+([0,1]d),
passingtoafurthersubsequencewehave νNj ⇀∗µ∈M +([0,1]d), with∥µ∥= limj→∞∥νNj ∥= L.
By Stone–Weierstrass density of finite sums∑
rfr(x)gr(y)in C([0,1]d ×[0,1]d)and uniform
boundedness of∥νNj ∥, the product measures converge weak-* asνNj ⊗νNj ⇀∗µ⊗µ . Testing
4

--- Page 5 ---
against any continuousφ∈C ([−1,1]d)with φ≥ 0, completeness[ −Nj,Nj]d ∩Z d ⊆ANj −ANj
yields
∫
[−1,1]d
φ(t)d(νNj ∗˜νNj )(t) =N −d
j
∑
a,b∈ANj
φ
(
a−b
Nj
)
≥N −d
j
∑
m∈[−Nj,Nj]d∩Zd
φ
(
m
Nj
)
.
Letting j→∞ , the left-hand side tends to
∫
[−1,1]d φd(µ∗˜µ)while the right-hand side is a
Riemann sum converging to
∫
[−1,1]d φ(t) dt. Because this holds for every nonnegative φ∈
C([−1,1]d), regularity of Borel measures givesµ∗˜µ≥Leb| [−1,1]d. Hence µis feasible in(2) and
Md ≤∥µ∥= lim inf N→∞Fd(N)/Nd/2.
Part 2: Forward transfer (lim supN→∞Fd(N)/Nd/2 ≤Md).Fix ε> 0and a feasible measure
µ∈M +([0,1]d)with M := ∥µ∥= Md. Fix a small tolerances0 ∈(0,1)(chosen below in terms
of d,M,ε ) and an integerD >max (2,
√
4d/s0)(in particular D2 > 4d≥d ). We construct
complete restricted rulers for all sufficiently large spansN with |A|/Nd/2 ≤M + εin five stages:
1. Cubical window discretization with atom-safe parameter coupling.Choose a large primeq
(with lower bound specified in Step 2) and set
t:=q 3, k:= (D 2 −1)t, n:=k+t=D 2t.
For each x∈ [0,1]d, put b(x) := ( ⌊kx1⌋,...,⌊kx d⌋) ∈[k + 1]d, so b(x) + [t]d ⊆[n]d
even when xr = 1. Define grid weights wi := µ
(
{x∈ [0,1]d :i −b(x) ∈ [t]d}
)
for
i ∈[n]d. Then0 ≤w i ≤M (even when µ has atoms) and ∑
i∈[n]d wi = tdM. Let
H := {m ∈Z d \{0}: ∥m∥∞≤k−t, m >lex 0}be the lexicographically positive interior
lag set. For everym ∈H , the overlap count betweenb(x) + [t]d and b(y) + [t]d −m
factorizes coordinatewise:
∑
i∈[n]d
wiwi+m =
∫∫
[0,1]d×[0,1]d
d∏
r=1
(
t−|b r(y)−b r(x)−m r|
)
+ dµ(x)dµ(y).
Since |br(y) −br(x) −k(yr−xr)|< 1, for each0 ≤ℓ<t the condition|k(yr−xr) −mr|≤ℓ
implies |br(y) −br(x) −mr|≤ℓ . Because[( mr−ℓ)/k,(mr+ ℓ)/k] ⊆[−1,1]for |mr|≤k−t
and ℓ < t, applyingµ∗˜µ≥Leb| [−1,1]d and summing over0 ≤ℓ < tin each coordinate
gives
∑
i∈[n]d
wiwi+m ≥
(t(t−1)
k
)d
= td(1−q −3)d
(D2 −1) d (∀m∈H).(3)
2. Matching sampling and simultaneousFq-projection.Sample each sitei ∈[n]d independently
with probability
pi := Dd√q
td/2 wi ≤P:=D dMq(1−3d)/2 ≤ DdM
q <1
(requiring q >DdM). Then ∑
i∈[n]d pi =
√
ndq
td ·tdM = M
√
ndq. By (3), for everym ∈H
the expected number of selected pairsZm := ∑
i 1i,i+m∈B satisfies
E[Zm] = ndq
t2d
∑
i∈[n]d
wiwi+m ≥
(
D2
D2 −1
)d
(1−q −3)dq≥q+δ, δ:= d
2D2 q,
providedq3 ≥4D2 (sinceD2 >4dimplies(1+ d
D2 )(1−d
q3 ) ≥1+ d
D2 − d
4D2 (1+ d
D2 ) >1+ d
2D2 ).
Every pair(i,i+m)intersects at most3pairs of the same shiftm(including itself), so
5

--- Page 6 ---
Var(Zm) ≤3E[Zm] ≤3ndP2. Deleting the pair starting atiwheneveri+malso starts a
pair removes at most one pair per tripleCm := ∑
i 1i,i+m,i+2m∈B (with E[Cm] ≤ndP3)
and leaves a vertex-disjoint matching at shiftm. Notice thattd cancels identically in
ndP2 = D4dM2q, whilendP3 = D5dM3q(3−3d)/2. By Chebyshev and Markov, a fixed row
m∈Hfails to yield a matching of sizeq+ 1with probability at most
12ndP2
δ2 + 2ndP3
δ = 48D4d+4M2
d2q + 4D5d+2M3
d q(1−3d)/2 ≤ Rd(D,M)
q .
Setting K := (M + s0)/s0 and choosingq large enough thatKRd(D,M)
q ≤s0, linearity of
expectation applied to |B|√
ndq
+ K|H|−|J|
(2n−1)d (using |H|≤ (2n−1)d) yields a deterministic set
B⊆ [n]d and a subsetJ⊆H such that everym∈J has a matching ofq+1vertex-disjoint
edges inB,|B|/
√
ndq≤M+s 0, and(|H|−|J|)/(2n−1) d ≤s0.
Applying Lemma 2.1 to(B,J)produces a cylinderS⊆B×G⊆ [n]d×G (G∼= (Z/qZ)2h+1,
h= |J|+ 1) of normalized sizes:= |S|/
√
nd|G|≤M + s0. Accounting for boundary lags
outside H (fraction ≤1 −(1 −2/D2)d ≤2d/D2), failed rows inH\J (both ±m), the
zero-lag row{0}×G (fraction(2 n−1)−d ≤1/n), and irregular edges from Lemma 2.1,
the missing fraction of signed targets in[−(n−1),n−1] d ×Gis at most
e≤ 2d
D2 + 2(|H|−|J|)
(2n−1) d + 1
n + q+ 1
q(q−1) + q+ 1
q3 ≤4s 0
(
forq≥8/s 0
)
.
3. Round-robin cubical carry-folding and PNT axis equalization.WriteG∼= (Z/qZ)m with
m := 2h+ 1, and set r := ⌈m/d⌉and ssh := dr−m∈{ 0,...,d− 1}. Choose small
tolerances η1,η2 >0(after m,q,n are fixed). By the Prime Number Theorem, there exists
a thresholdV0 ≥2such that for everyv0 ≥V0 there is a primeu1 with b1 := u1(u1 −1) ∈
[(1 −η2)v0q, v0q]and( u1 + 4√u1 + 4)/√b1 ≤1 + η2. Invoke Lemma 2.3 with(η1,V0)to
obtain a common-carry digit setP0 ⊆[v0]withv 0 ≥V0 and|P 0|≤(1 +η 1)√v0.
Fold them cyclic Z/qZ coordinates sequentially inround-robinorder across axes1 ,...,d :
whenfoldingone Z/qZ factorintoaxis jofcurrentlength Lj, replaceeachmark( x1,...,x d; g′,z)
(z∈ [q]) by the marks withj-th coordinateq(v0xj + p) +z∈ [qv0Lj]for p∈P 0. Each fold
multiplies the normalized size by at most1 +η1. Writing a targetj-th lag asq(v0w+ ˜r) +β
(˜r∈[v0], β∈ [q]), for every synchronized residue˜r(all but at mostη1v0 values) the com-
mon carryc= c(˜r)lets the old target( w+ c,g′,βmodq )supply the exact fine difference
regardless of the wrap bita∈{ 0,1}from∆ z = β−qa , provided w /∈{−Lj,Lj −1}
(fraction ≤2/Lj). After allm folds, d−s sh axes have lengthn1 := n(v0q)r and ssh axes
have lengthn2 :=n(v0q)r−1, with total boundary carry loss bounded geometrically by
d∑
j=1
r−1∑
ℓ=0
2
n(v0q)ℓ ≤ 4d
n
(
sincev 0q≥4
)
.
Now expand each of thessh shorter axes byxj ↦→b1xj + Bb1 , whereBb1 ⊆[b1]is the cyclic
difference basis of Lemma 2.2 with|Bb1 |≤ (1 + η2)√b1, producingS′⊆∏d
j=1[n′
j] ⊆[n1]d
with n′
j = n1 for d−s sh axes andn′
j = b1n2 ∈[(1 −η2)n1,n1]for the remaining ssh axes.
Viewing S′inside[ n1]d preserves or shrinks normalized size because∏d
j=1(n′
j/n1)1/2 ≤1,
so
s′:= |S′|
nd/2
1
≤ |S′|
∏d
j=1(n′
j)1/2 ≤(1 +η 1)m(1 +η2)ssh s.
Because(2 n′
j−1)/(2n1−1) ≥(2(1−η2)n1−1)/(2n1−1) ≥1−2η2, the fraction of coarse lags
in[ −(n1 −1),n1 −1]d lying outside∏d
j=1[−(n′
j−1),n′
j−1]is at most1 −(1−2η2)d ≤2dη2,
6

--- Page 7 ---
and thessh axis expansions add at most2ssh/n2 ≤2d/n boundary wrap losses. Choosing
η1,η2 sufficiently small yields a cubical seedS′⊆[n1]d with
s′≤M+ 2s 0, e ′≤e+ 6d
n +mη1 + 2dη2 ≤6s0.
4. Cyclic-digit product and all-orthantd-dimensional anchor-cube repair.Fix y∈ (0,1)small
and pick a primeu so thatv:= u(u−1) >2n1 and the 1Dcyclicdifference basis P1 ⊆[v]
of Lemma 2.2 satisfies|P1|≤ (1 +y)√v. Set P := Pd
1 ⊆[v]d, so|P|= |P1|d ≤(1 +y)dvd/2
(with leading constant1, not2 d/2), and form the block product
A0 :=vS ′+P⊆[n 1v]d, |A0|
(n1v)d/2 = |S′|
nd/2
1
· |P|
vd/2 ≤(1 +y) ds′.
Put N := n1v−1. Every target lagm∈[−N,N ]d∩Z d writes uniquely via coordinatewise
floor division asm= vu+rwithu ∈[−n1,n1 −1]d andr ∈[v]d. Since P1 −P1 represents
every rj ∈[v]in Z as eitherrj or rj −v, the entire boxB(u) := ∏d
j=1([vuj,vuj + v−1] ∩
[−N,N ])is covered byA0 −A0 whenever all2d cornersu+ ϵ (ϵ∈{ 0,1}d) lie inS′−S′.
Callu ∈[−n1,n1 −1]d badotherwise. Boundary cells (some uj ∈{−n1,n1 −1}) number
at most2 d(2n1)d−1, and each omitted coarse lag in[−(n1 −1),n1 −1]d \(S′−S′)spoils
at most2 d cells, so the numberHof bad coarse cells satisfies
1≤H≤2 de′(2n1)d + 2d(2n1)d−1 =
(
4de′+ d·2 d
n1
)
nd
1.
Set l:= ⌊(Hvd)1/(2d)⌋+ 1; sinceH≤ (2n1)d <vd, we have1 ≤l≤v . Adjoin toA0 the2 d
corner anchor subcubes
Cσ :=
d∏
j=1
(
σj(N+ 1−l) + [l]
)
⊆[n1v]d (σ∈{0,1} d),
of total size2dld. Observe that for anysign-puretarget boxB = ∏d
j=1[aj,bj] ⊆[−N,N ]d
(meaning that for eachj, either0 ≤a j ≤b j ≤N or −N≤a j ≤b j ≤−1), setting
σj :=1 aj<0 ∈{0,1}and adjoining the grid pointsp(q) = (p1(q1),...,p d(qd)) ∈[n1v]d for
0≤q j ≤⌊(bj −aj)/l⌋, where
pj(qj) :=
{
bj −qjl∈[0,N],if0≤a j ≤bj ≤N,
N+a j +qjl∈[0,N],if−N≤a j ≤bj ≤−1,
covers everym ∈B asp(q) −cwithc ∈C σ: coordinatewise division with remainder
(formally verified in Lean 4 asanchor_cube_repair_dd) givesbj −mj = qjl+ wj =⇒
pj(qj) −wj = mj when aj ≥0, and mj −aj = qjl+ wj =⇒p j(qj) −(N−w j) = mj
when bj ≤−1, withwj ∈[l]and N−w j ∈N + 1 −l + [l]. Every bad boxB(u)is already
sign-pure withbj−aj ≤v− 1, so adjoining these grid points across allH bad cells produces
a repair setRof size
|R| ≤2dld +H
(⌊v−1
l
⌋
+ 1
)d
≤(4 d + 2d)
√
Hvd ≤(4 d + 2d)
√
4de′+ d·2 d
n1
(n1v)d/2.
Choosing s0,y, 1/n1 sufficiently small makesA := A0 ∪R⊆{ 0,...,N} d a complete d-
dimensional restricted ruler of arbitrarily large spanN = n1v−1with |A|/(N + 1)d/2 ≤
Md +ε/2.
7

--- Page 8 ---
5. Extension to all sufficiently large spansN via orthant-pure slab repair.Fix any complete
seedAseed ⊆{0,...,s} d ofsize ks := |Aseed|(inparticular, onefromStep4with sarbitrarily
large andks/(s+ 1)d/2 ≤Md+ ε/2). For any large target spanN, choose the largest prime
usuch that(s+ 1)u(u−1) ≤N + 1, putv:= u(u−1), and letP = Pd
1 ⊆[v]d be thed-fold
product of Lemma 2.2. By the Prime Number Theorem,v∼N/ (s+ 1)and |P|/vd/2 →1
as N→∞ . The setvAseed + P⊆{ 0,...,N} d covers[ −sv,sv]d ∩Z d completely (every
mj ∈[−sv,sv−1]writes as vuj+rj with uj,uj+1 ∈[−s,s], whilemj = svuses uj = sand
rj = 0 ∈P1 −P1). The remaining boundary shell[−N,N ]d \[−sv,sv]d is contained in2d
boundary slabs of the form±[sv+1,N]×[−N,N ]d−1 (J := N−sv∼N/ (s+1)). Splitting
each factor[ −N,N ] = [−N,−1] ∪[0,N]across the d−1transverse axes partitions the2 d
slabs into exactly2d·2d−1 = d·2d sign-puresub-slabs, each of dimensionsJ× (N+ 1)d−1
(every coordinate lying entirely in[0,N]or entirely in[ −N,−1]). Applying the sign-
pure anchor-cube repair of Step 4 with shared corner cubesCσ (σ∈{ 0,1}d) of side
l := ⌊(JNd−1)1/(2d)⌋+ 1(satisfying1 ≤l≤J≤N for large N) covers every sub-slab
using at most
2dld +d·2 d
(⌊J
l
⌋
+ 1
)(⌊N
l
⌋
+ 1
)d−1
=Od
(√
JNd−1
)
=Od
( 1√s+ 1
)
Nd/2
extra marks. Consequently,
lim sup
N→∞
Fd(N)
Nd/2 ≤ ks
(s+ 1) d/2 +Cd(s+ 1) −1/2.(4)
TakingslargeenoughfromStep4that Cd(s+1)−1/2 <ε/2yields lim supN→∞Fd(N)/Nd/2 ≤
Md+ ε. Sinceε> 0was arbitrary, combining Parts 1 and 2 proveslimN→∞Fd(N)/Nd/2 =
Md.
3 Monotone Corridor and Exact High-Dimensional Scaling Law
Theorem 3.1(Monotonicity, Exact Scaling Base, and Universal Exponential Non-Tensorizabil-
ity).Define the normalized constantαd :=cd/2d/2 =Md/2d/2 ford≥1. Then:
1.(Marginal Projection Monotonicity)For all integers1≤k≤d,
αk = ck
2k/2 ≤ cd
2d/2 =αd.(5)
In particular,cd ≥2(d−1)/2c1 ≥2(d−1)/2√K0, giving unconditionallyc2 >2.206566, c3 >
3.120555, c4 >4.413132(and via (1), c2 >2.20658888, c3 >3.12058792, c4 >4.41317776).
2.(Universal Face-Corner Ceiling)For everyd≥1, the explicit measure
µface
d := 2−(d−1)/2 ∑
v∈{0,1}d−1
δ(0,v) + 2 (d−1)/2 Leb|[0,1]d (6)
is feasible on[0,1] d with total mass∥µface
d ∥= 2 (d+1)/2 =
√
2·2 d/2, soαd ≤
√
2.
3.(Existence ofα ∞ and Exact Exponential Base)The limit
α∞:= lim
d→∞
cd
2d/2 ∈
[c1√
2,
√
2
]
⊂(1.103283,1.414214]
exists, and consequentlylimd→∞c1/d
d =
√
2.
8

--- Page 9 ---
1 2 3 4 5 6 7 8 9 10 11 12
Dimension d
1.2
1.4
1.6
1.8
2.0
2.2Normalized constant αd = cd/2d/2
Monotone Corridor αd ↑α∞ ∈[c1/√2, √2]
Certified enclosure for αd = cd/2d/2
Face-corner ceiling √2 ≈1.4142
Certified upper bound on αd
Marginal projection floor c1/√2 > 1.10329
1D tensor product (c1/√2)d (diverges!)
2D tensor product (c2/2)d/2 (diverges!)
1 2 3 4 5 6 7 8 9 10 11 12
Dimension d
1.400
1.425
1.450
1.475
1.500
1.525
1.550
1.575
Per-axis constant c1/d
d
d = 2: < 1.5338
d = 3: < 1.5426
d = 4: < 1.5285
Exact Asymptotic Scaling limd→∞
c1/d
d = √2
Certified enclosure for c1/d
d
Upper bound on c1/d
d
Lower bound (c1/√2)1/d√2
Exact limit limd→∞
c1/d
d = √2
1D baseline c1 > 1.56029
Figure 1: Left: Monotone corridor forαd = cd/2d/2 ∈[c1/
√
2,
√
2]versus exponential divergence
of 1D and 2D tensor products. Right: Certified enclosures for the per-axis constantc1/d
d →
√
2.
4.(Closed-Form 4D Non-Tensorizability)Unconditionally via Leech’s constantK0,
c4 ≤4
√
2<5.65685425<5.926630< K 2
0 ≤c 4
1.
5. (Universal Exponential Non-Tensorizability)For every fixed block dimensionk≥ 1,
lim
d→∞
(
cd
cd/k
k
)1/d
=
√
2
c1/k
k
≤α −1/k
1 ≤(1−cosθ) −1/(2k) <1
(with strict inequalityα−1/k
1 <(1−cosθ) −1/(2k) under(1)).
Proof. (1) Letµbe any feasible measure on[0,1]d with µ∗˜µ≥Leb| [−1,1]d, and letπk : [0,1]d →
[0,1]k project onto the firstk coordinates. Setting νk := (πk)∗µ, for every Borel setE⊆ [−1,1]k,
(νk ∗˜νk)(E) = (µ∗˜µ)
(
E×[−1,1] d−k)
≥2 d−k Lebk(E).
Hence2 −(d−k)/2νk is k-dimensional feasible with mass2−(d−k)/2∥µ∥. Taking infima givesMk ≤
2−(d−k)/2Md, which is (5).
(2) For any lagt = ( t1,...,t d) ∈(0,1) ×(−1,1)d−1 with tj ̸= 0for j≥ 2, choose the
unique corner v(t) = (0 ,v2,...,v d) ∈ {0}×{ 0,1}d−1 with vj = 0if tj > 0and vj = 1
if tj < 0. Then v(t) + t∈ (0,1)d (verified formally in Lean 4 asfaceCorner_mem_cube),
so the single corner–bulk cross term contributes Lebesgue density2−(d−1)/2 ·2(d−1)/2 = 1.
Centrosymmetry t↦→−tcovers t1 <0, and the hyperplanes{tj = 0}have measure zero. The
mass is2 d−1 ·2 −(d−1)/2 + 2(d−1)/2 = 2(d+1)/2 =
√
2·2 d/2 (face_measure_mass_sq).
(3) Immediate from (1) and (2):αd is monotone non-decreasing and bounded above by
√
2,
soα ∞= limd→∞αd exists in[α1,
√
2], andc1/d
d =α1/d
d
√
2→
√
2.
(4) Settingd = 4in (2) gives c4 ≤4
√
2 (hence c2
4 ≤32), whereas Leech’s constantK0 =
2 −2 cosθ = 2.4344672564 ... > 24344/10000satisfies K2
0 = 5.92663082 ... > 5.926630and
(c4
1)2 ≥K 4
0 >(24344/10000)4 >32since32 ·100004 <243444 (d4_strictly_beats_c1_pow_4).
(5) By (1),ck ≥2(k−1)/2c1 = α1 ·2k/2, whencec1/k
k ≥α1/k
1
√
2. By Leech’s boundc2
1 ≥K0 =
2(1 −cosθ ), we haveα1 = c1/
√
2≥
√
1−cosθ > 1.103283 > 1. Combining with (3) gives
(cd/cd/k
k )1/d →
√
2/c1/k
k ≤α−1/k
1 ≤(1−cosθ) −1/(2k) <1(exponential_decay_monotone).
9

--- Page 10 ---
4 Zero-Float Certified 2D, 3D, and 4D Non-Tensorizability
To sharpen the universal upper bound in dimensionsd∈{ 2,3,4}, we refineµface
d by replacing
the uniform bulk with a continuous piecewise-multilinear densityf on an md grid of[0 ,1]d
that is reflection-symmetric inx2,...,x d, paired with2d−1 equal face-corner atoms of weight
c=c num/cden at{0}×{0,1} d−1:
µd = cnum
cden
∑
v∈{0,1}d−1
δ(0,v) +f(x)dx.
By symmetry, feasibility on the positive orthant(0,1)d implies feasibility on all2d orthants of
(−1,1) d.
4.1 Exact Bicubic, Tricubic, and Quadcubic Bernstein Certification
On each 1D cellp(x) = a0(1−x)+a1xand q(y) = b0(1−y)+b1y(x,y∈ [0,1]), the autocorrelation
at lag∆ + s (s∈ [0,1]) splits into two exact cubic polynomialsI0(s) =
∫1
s p(x)q(x−s ) dx and
I1(s) =
∫s
0 p(x)q(x+1−s) dx. Expanding in the degree-3 Bernstein basisB3,r(s) =
(3
r
)
sr(1−s)3−r
yields exact integer matrices18M(0)
r ,18M (1)
r ∈Z 2×2
≥0 :
18M(0)
0 =
(
6 3
3 6
)
,18M (0)
1 =
(
3 0
6 3
)
,18M (0)
2 =
(
0 0
6 0
)
,
18M(1)
1 =
(
0 6
0 0
)
,18M (1)
2 =
(
3 6
0 3
)
,18M (1)
3 =
(
6 3
3 6
)
,
with M(0)
3 = M(1)
0 = 0. In dimensiond∈{ 2,3,4}, on every lag cell∏d
j=1[∆j/m,(∆j + 1)/m],
the continuous densitycf + f∗ ˜f is an exact degree-(3,..., 3)multivariate Bernstein polyno-
mial whose4 d Bernstein coefficients are exact integer linear combinations (with denominator
18dcdenmdS2) of nodal valuesU∈Z (m+1)d
≥0 and their exact integer cross-correlations. Since the
Bernstein basis forms a nonnegative partition of unity on[0,1]d (formally verified in Lean 4 as
bernstein3_ge_min), the minimum over all4dmd integer Bernstein coefficients gives a 100%
rigorous lower bound on the continuous essential infimum over[−1,1]d.
Theorem 4.1(Zero-Float Certified Strict Non-Tensorizability in 2D, 3D, and 4D).Using AST-
audited zero-float Python integer verifiers based on exact 3-prime Number Theoretic Transforms
(NTT) and the Chinese Remainder Theorem (CRT), together with Lean 4.36.0 kernel verification
of the self-contained16×162D certificate and all post-certificate rational comparisons:
1. (2D)2 .206566 < c2 <2.3523544921< 2.43446725 < K0 ≤c 2
1 (cert_2d_bicubic_
m128.json, SHA-256413ff5bdea8f3e5b). This beatsc2
1 by >3.37%( >6.63%in squared
mass) and beats the Wichmann product3.0by21 .59%, unconditionally via Leech [3].
Independently, the Lean 4.36.0 kernel directly verifies the compact piecewise-constant
16 ×16witness cert_2d_m16_s100.json (whose full16 ×8half-grid is printed verbatim
in Appendix A) by purerfl/decide, provingc2 <2.421987<2.434467<K 0 ≤c2
1.
2. (3D)3 .120555 < c3 <3.6707159542< 3.798445 < K 3/2
0 ≤c 3
1 uncondi-
tionally via Leech [3] (> 3.36%below c3
1; cert_3d_tricubic_m24.json, SHA-256
af6a5177cad2ce80). Moreover, using cub
1 = 1 .5610178217from (1), we have c3 <
3.6707159542 < 3.672067 ≈c ub
2 cub
1 (already at m = 16, cert_3d_tricubic_m16.json
certifies c3 <3.6718618954 <cub
2 cub
1 ), so our pure 3D 4-face-corner construction outper-
forms even the best certified2D×1Dproduct bound.
10

--- Page 11 ---
0.0 0.2 0.4 0.6 0.8 1.0
x
0.0
0.2
0.4
0.6
0.8
1.0
y
368
1000δ(0, 0)
368
1000δ(0, 1)
D-shaped
void
(f = 0)
2D Bicubic Witness (m = 128, c2 < 2.352355)
0.5
1.0 1.5
2.0
2.5
0.0 0.2 0.4 0.6 0.8 1.0
x
0.0
0.5
1.0
1.5
2.0
2.5
Density f(x, y)
Horizontal Slices (Spontaneous D4 →ℤ2 Symmetry Breaking)
y = 0
y = 0.125
y = 0.25
y = 0.5
Plateau 1/c ≈2.717
0.0
0.5
1.0
1.5
2.0
2.5
Bulk density f(x, y)
Figure 2: Zero-float certified 2D bicubic witness (m= 128, c2 <2.352355). Left: bulk density
f(x,y)on[0 ,1]2 with two corner atoms368
1000 (δ(0,0) + δ(0,1))and the D-shaped zero-density void
near(0 ,1/2). Right: horizontal cross-sections showing the smooth transition from the void to
the boundary plateau1/c≈2.717.
3. (4D)4 .413132 < c4 <5.4571234398< 5.53357166 = ( cub
2 )2 < 4
√
2< 5.65685425 <
5.926630 <K 2
0 ≤c4
1 unconditionally via Leech [3] (cert_4d_quadcubic_m8.json, SHA-
256 b3cd4e693444d2cb, exploiting verifiedS3 symmetry of( x2,x3,x4)to certify all4 4m4
quadcubic Bernstein coefficients via4
(6
3
)
= 80distinct index orbits; per-axis constant
c1/4
4 < 1.528414 < c1/2
2 < 1.533739, Lean 4: d4_quadcubic_beats_c2_sq_and_face4).
Thus pure 4D beats even our sharpest certified2D×2Dtensor product by1 .38%and beats
K2
0 ≤c4
1 by>7.92%.
Remark 4.2(Spontaneous D4 →Z 2 Symmetry Breaking, 4D Topological Transition, and
Approach to
√
2).Unbiased free optimization of an unrestricted nonnegative discrete measure
on {0,..., 19}2 (L-BFGS-B from 6 distinct initializations, including random starts, 4-corner
D4-symmetric starts, and 1D×1D products) converged in all 6 runs to the identical global
optimum (up to90◦rotation): two adjacent corner atoms of weight≈0.369, negligible singular
edge mass, and the D-shaped zero-density void adjacent to(0,1/2)shown in Figure 2. Likewise,
unbiased 3D optimization on{0,..., 9}3 from 4-face-corner, tetrahedral, and2D×1Dproduct
starts all collapsed to the 4-face-corner topology on a single face{0}×{0,1}2.
In d= 4, however, unbiased free optimization on{0,..., 4}4 reveals atopological transition:
both random and2D ×2Dproduct initializations converge to a 4-corner stratified configuration
(c4,disc ≈4.7020) that strictly outperforms the 8-face-corner local basin (c4,disc ≈4.7859, −1.75%),
showing that even our certified 4D bound c4 < 5.457124can be sharpened further using
codimension-2 face-supported measures. Acrossd= 1,2,3,4,5, the upper-bound gap
√
2−α ub
d
shrinks rapidly:0 .3104( d= 1),0 .2380( d= 2),0 .1164( d= 3),0 .0499( d= 4), and0.0233( d= 5,
where a 16-face-corner multilinear nodal probe atm= 6givesc5 ≈7.868<8.0,α 5 ≈1.3909).
Conjecture 4.3(Exact High-Dimensional Limit).We conjecture thatα∞:= limd→∞cd/2d/2 =√
2, with rapid (possibly exponential) decay of the gap
√
2−α d asd→∞.
5 Universal Spectral Barrier and Convexification Collapse
A natural question raised by Theorem 3.1 is whether the marginal projection inequalityα1 ≤α2
is strict (α1 <α2), i.e., whetherc2 >
√
2c1 ≈2.2076. Recall that any continuous Delsarte–Leech
11

--- Page 12 ---
kernelK:R d →Rof the form
K(t) =c−g(t), c>0,
where g : Rd →R is continuous and positive-definite onRd (so by Bochner’s theoremg(t) =∫
Rd eiξ·tdσ(ξ)for a finite nonnegative Borel measureσ on Rd) and K(t) ≥0on[ −1,1]d (in
particular c≥g (0) = σ(Rd)), certifies a rigorous lower bound on M2
d: for every feasible
µ∈M +([0,1] d),
∫
[−1,1]d
K(t)dt≤
∫
[−1,1]d
(c−g(t))d(µ∗˜µ)(t) =c∥µ∥ 2 −
∫
Rd
|ˆµ(ξ)|2 dσ(ξ)≤c∥µ∥ 2,
whence M2
d ≥1
c
∫
[−1,1]d K(t) dt. Remarkably, we prove that this entire classical Delsarte–Leech
Fourier class is provably capped at2d−1K0:
Theorem 5.1(Universal Delsarte / Cohn–Elkies Spectral Barrier in Dimensiond).Define the
nonnegative Borel measure on[−1,1]d
Td := 2d−1(K0 −2)δ 0 + Leb|[−1,1]d ≥Leb| [−1,1]d.(7)
Then Td has total mass Td([−1,1]d) = 2 d−1K0 (Lean 4: delsarte_fake_ruler_mass) and
nonnegative Fourier transform everywhere onRd:
ˆTd(ξ) = 2 d
( d∏
r=1
sinc(ξr)−cosθ
)
≥0∀ξ∈R d.
Consequently, foreverycontinuous Delsarte–Leech test functionK(t) = c−g (t)with c> 0, g
positive-definite onRd, andK(t) ≥0on[ −1,1]d (including all negative-definite cosine kernels
Kσ(t) =c−
∫
cos(ξ·t)dσ(ξ)withc≥σ(R d)),
1
c
∫
[−1,1]d
K(t)dt≤2 d−1K0,
with equality attained on 1D coordinate axesK(t) = 1−cos(θt1)( c= 1, K(0) = 0). In particular,
under the strict separationc2
1 >K0 of (1), no such kernel can even match our marginal floor
2d−1c2
1.
Proof. Since sinc(u) := (sinu)/u∈ [cosθ, 1]for all u∈R (with0 <−cosθ< 1), induction ond
(formally verified in Lean 4 asleech_fourier_prod_step) shows that∏d
r=1 sinc(ξr) ∈[cosθ, 1]
forall ξ∈R d. Since2 d−1(K0−2) = −2dcosθ> 0, weobtainˆTd(ξ) = 2d(∏d
r=1 sinc(ξr)−cosθ) ≥0
on all ofRd, with total massTd([−1,1]d) = 2 d−1(K0 −2) + 2d = 2d−1K0. For any K(t) =
c−g (t) ≥0on[ −1,1]d with Bochner representationg(t) =
∫
Rd eiξ·tdσ(ξ)( σ≥ 0), integrating
againstT d ≥Leb|[−1,1]d and applying Fubini gives
∫
[−1,1]d
K(t)dt≤
∫
[−1,1]d
(c−g(t))dT d(t) =cT d([−1,1] d)−
∫
Rd
ˆTd(ξ)dσ(ξ)≤c·2 d−1K0.
Dividing byc >0gives the claimed barrier. Equality holds forK(t) = 1 −cos (θt1)( c = 1,
σ= 1
2 (δ(θ,0,...,0) + δ(−θ,0,...,0)), supported at exact zeros ofˆTd). Because (1) gives c2
1 >2.434517 >
K0 = 2.434467 ... , the entire Delsarte / Cohn–Elkies Fourier LP hierarchy inRd is capped
strictly below our marginal projection floor2d−1c2
1.
Remark 5.2(Empirical Collapse of DNN, Parrilo K1, and CP Relaxations).Even more
strikingly, on finite grids{0, 1
n−1 ,..., 1}d with trapezoidal Lebesgue weights, solving the full
doubly-nonnegative SDP
SDPd(n) := sup
{∫
K:K≥0, S⪰0, K(x−y) +S(x,y)≤1
}
12

--- Page 13 ---
gives SDP2(n) = 2 SDP1(n)to solver precision (< 10−7) for alln∈{ 3,4,5,6,8,10,12}, and
SDP3(3) = 4 SDP1(3). Upgrading S from PSD to the Parrilo Level-1 copositive coneK1
(n= 3,4in 2D, both pointwise and continuous) produceszeroimprovement (<10−7). Directly
minimizing over rank-R completely-positive mixturesX = ∑R
r=1 µrµT
r (µr ≥0) atn= 4reveals
a sharp rank-1 gap: a single measure (R = 1) requires ∥µ∥2 ≥5.4455, whereas a mixture of
just R = 4nonnegative measures achieves ∑4
r=1 ∥µr∥2 ≈4.7060 →2 SDP1(4) = 4 .7042(a
+15.8%convexification gap). By contrast, asymmetric non-Lebesgue product weights can break
max(W2SDP1(w1),W1SDP1(w2))(e.g., gap+0 .0514at n = 5). Proving α2 > α1 therefore
appears to require genuinely non-quadratic (degree≥4/ rank-1) dual methods beyond the
entire copositive cone.
6 Unrestricted Difference Bases and 1D Endpoint-Atom Exclu-
sion
For any dimensiond≥ 1and integer N≥ 1, define ad-dimensional unrestricted difference basis
of spanN to be a finite setA⊂Z d satisfying[ −N,N ]d ∩Z d ⊆A−A (note that whend= 1,
this is equivalent to{1,...,N}⊆A−A by symmetry ofA−A , formally verified in Lean 4
as unrestricted_signed_coverage; ford≥ 2, the signed cube[−N,N ]d ∩Z d is required so
mixed-sign vectors are covered). Put
kd(N) := min
{
|A|:A⊂Z d,[−N,N] d ∩Z d ⊆A−A
}
, d ∗
d := lim
N→∞
kd(N)2
Nd ,
with d∗:= d∗
1 (Rédei–Rényi [2], Leech [3], Kravitz [7]), and define the unrestricted continuous
constant
A−1
d := inf
{
∥µ∥2 :µ≥0compactly supported onR d, µ∗˜µ≥Leb|[−1,1]d
}
,
withA:=A 1.
Theorem 6.1(d-Dimensional Unrestricted Difference-Basis Transfer).For every integerd≥ 1,
the limitd∗
d exists and equalsA−1
d . In particular, in 1D we haved∗= 1/A.
Proof. Part 1: Converse (kd(N)2/Nd ≥A−1
d for everyN≥ 1).Given any finite A⊂Z d with
[−N,N] d ∩Z d ⊆A−A, define the compactly supported nonnegative density
fA(x) :=N d/2 ∑
a∈A
1a/N+[0,1/N)d(x)∈L 1(Rd).
Because the cubesa/N+ [0,1/N)d (a∈A ) are pairwise disjoint of Lebesgue measureN−d, its
total mass is∥fA∥L1(Rd) = Nd/2 ·|A|·N −d = |A|/Nd/2. For every lagt∈ [−1,1]d, the overlap
of two cubes of side1/N gives N−d∏d
r=1(1 −N|t r −(ar −br)/N|)+, so( Nd/2)2 = Nd cancels
N−d identically:
(fA ∗˜fA)(t) =
∑
a,b∈A
d∏
r=1
(
1−N
⏐⏐⏐⏐tr −ar −br
N
⏐⏐⏐⏐
)
+
≥
d∏
r=1
N∑
mr=−N
(
1−N
⏐⏐⏐⏐tr −mr
N
⏐⏐⏐⏐
)
+
= 1.
(For each coordinater and tr ∈[−1,1], if tr = ±1the term mr = ±N equals1; otherwise
tr ∈[j/N,(j+ 1)/N)for a unique j∈{−N,...,N− 1}and the two termsmr = j,j + 1sum
to(1 −(Ntr −j)) + (1 −(j+ 1 −Nt r)) = 1.) Thus µA := fAdx is feasible forA−1
d , proving
kd(N)2/Nd ≥A−1
d for everyN≥1.
Part 2: Forward transfer (lim supN→∞kd(N)2/Nd ≤A−1
d ).Fix ε >0and a compactly
supported feasible µ∈M +(Rd)with M := ∥µ∥satisfying M2 ≤A−1
d + ε/2. By translation
13

--- Page 14 ---
invariance, choose an integerL≥ 1so that supp(µ) ⊆[0,L]d. Fix small s0 ∈(0,1), integer
D >max (2,
√
4d/s0), and a large primeq; put t := q3, k := (D2 −1)t, and n := D2t, and
define the ambient grid[Ln]d. For eachx∈ [0,L]d, setb(x) := (⌊kx1⌋,...,⌊kx d⌋) ∈[Lk+ 1]d,
so b(x) + [t]d ⊆[Lk+ t]d ⊆[Ln]d. Define wi := µ({x∈ [0,L]d :i −b(x) ∈[t]d}) ∈[0,M]for
i∈[Ln] d, so∑
i∈[Ln]d wi =tdM.
Restrict attention to the target interior lag setH := {m ∈Z d \{0} : ∥m∥∞ ≤k−
t, m >lex 0}(notice every lagm/k lies strictly inside[−1,1]d). By the exact calculation of(3),∑
i∈[Ln]d wiwi+m ≥td(1−q−3)d/(D2 −1)d for everym ∈H . Sample eachi ∈[Ln]d independently
with probability pi := Dd√q
td/2 wi ≤P := DdMq(1−3d)/2 < 1. Then ∑
i∈[Ln]d pi = M
√
ndq
(normalized to thetargetspan n, notLn), E[Zm] ≥q + δ with δ = d
2D2 q, and the pair/triple
bounds scale only by Ld: Var(Zm) ≤ 3(Ln)dP2 = 3 LdD4dM2q and E[Cm] ≤ (Ln)dP3 =
LdD5dM3q(3−3d)/2. Hence each rowm ∈H fails with probability at mostLdRd(D,M)/q.
Choosing qlargeyields B⊆ [Ln]d andJ⊆H with|B|/
√
ndq≤M +s0 and( |H|−|J|)/(2n−1)d ≤
s0.
Applying Lemma 2.1 to(B,J)(viewing B⊆ [Ln]d) gives a cylinderS⊆ [Ln]d ×G (G∼=
(Z/qZ)m, m = 2 |J|+ 3) with |S|/
√
nd|G|≤M + s0 omitting at most ane≤ 4s0 fraction
of target pairs in[−(n−1),n− 1]d ×G. Execute Step 3 of Theorem 2.4 (round-robin carry-
folding via Lemma 2.3 at periodv0 ≥V0 and PNT axis equalization via Lemma 2.2 at period
b1 ∈[(1 −η2)v0q,v0q]): the target scale n expands to n1 = n(v0q)r while the ambient box
expands to[ Ln1]d, yielding a seedS′ ⊆[Ln1]d of normalized sizes′ := |S′|/nd/2
1 ≤M + 2s0
whose difference set omits at most ane′≤6s0 fraction of target lags in[−(n1 −1),n 1 −1] d.
Now apply Step 4 of Theorem 2.4 withv= u(u−1) >2n1 and cyclic digitsP = Pd
1 ⊆[v]d
(|P|≤ (1 + y)dvd/2): A0 := vS′+ P⊆ [Ln1v]d has |A0|/(n1v)d/2 ≤(1 + y)ds′, and the number
of bad coarse target cellsu∈[−n1,n1 −1]d for N0 := n1v−1satisfies H0 ≤(4de′+ d·2d/n1)nd
1.
Adjoining the all-orthant anchor-cube repair setR⊆ [n1v]d ⊆[Ln1v]d of size |R|≤ (4d +
2d)
√
H0vd = Od(
√
e′+ 1/n1)(n1v)d/2 produces a finite setAseed := A0 ∪R⊂ [0,L(s+ 1)]d ∩Z d
(with s:= N0 = n1v−1arbitrarily large) covering[−s,s]d∩Zd with |Aseed|/(s+1)d/2 ≤M +ηfor
any prescribedη >0. Finally, for every sufficiently large target spanN, take the largest primeu
with( s+1)u(u−1) ≤N +1, putv:= u(u−1) ∼N/(s+1), formvAseed +Pd
1 ⊂[0,L(N+1)]d∩Zd
(covering[ −sv,sv]d∩Zd), andrepairthe d·2d sign-pureboundarysub-slabsof[ −N,N ]d\[−sv,sv]d
inside[0 ,N]d using the shared corner cubesCσ of sidel:= ⌊(JNd−1)1/(2d)⌋+ 1( J := N−sv∼
N/(s+ 1)) at exact cost at most2dld + d·2d(⌊J/l⌋+ 1)(⌊N/l⌋+ 1)d−1 ≤Cd(s+ 1)−1/2Nd/2.
Thus
lim sup
N→∞
kd(N)
Nd/2 ≤ |Aseed|
(s+ 1) d/2 +Cd(s+ 1) −1/2 ≤M+η+C d(s+ 1) −1/2.
Letting s→∞ (so Cd(s+ 1)−1/2 →0) and thenη↓ 0gives lim supN→∞kd(N)2/Nd ≤M 2 ≤
A−1
d +ε/2, completing the proof.
Remark 6.2(Numerical Evidence ford∗= ρ).Exact continuous linear programming probes
over[0 ,L]for L∈{ 1.0,1.15,2π/θ≈ 1.39831,1.5,2.0,3.0}consistently drove all mass on(1,L]
to zero, supporting the conjectured∗=ρ=c 2
1.
Theorem 6.3(Quantitative 1D Endpoint-Atom Exclusion).Any 1D feasible measure µ∈
M+([0,1])with∥µ∥≤1.561018and endpoint atomsa 0 :=µ({0}),a 1 :=µ({1})satisfies
2a0a1(1−cosθ)≤∥µ∥ 2 −K0 <0.00231 =⇒a 0a1 < 95
100000 = 0.00095.
Proof. Testing µ∗˜µ≥Leb| [−1,1] against1 −cos (θt) ≥0gives the residual identity
∫1
−1(1 −
cos(θt)) d(µ∗˜µ−Leb )(t) = ∥µ∥2 −K0 −|ˆµ(θ)|2. Since the atom-pair contribution at lag±1is
2a0a1(1 −cosθ )with1 −cosθ = K0/2 >1.21723and ∥µ∥2 −K0 <1.5610182 −2.43446725 <
0.00231, weobtaina0a1 <0.00231/2.43446 <95/100000(Lean4: endpoint_atom_product_exclusion).
14

--- Page 15 ---
7 Formal Verification and Reproducibility
All code, certificates, and Lean 4.36.0 proofs are publicly archived at
github.com/lluiseriksson/higher-dim-sparse-rulers and continuously verified in GitHub
Actions:
•lean/HigherDimSparseRulers.lean : 20 standalone Lean 4.36.0 theorems (0 sorry, 0
warnings, 0 native_decide, standard axioms only), includingbilinear_cell_ge_min,
bernstein3_ge_min, faceCorner_mem_cube, face_measure_mass_sq, d4_strictly_
beats_c1_pow_4, d4_bicubic_c2_sq_beats_face4, d4_quadcubic_beats_c2_sq_and_
face4, exponential_decay_monotone, marginal_sum_domination, anchor_cube_
repair_dd, leech_fourier_prod_step, delsarte_fake_ruler_mass, unrestricted_
signed_coverage, endpoint_atom_product_exclusion, and native kernel reduction of
the16×162D certificate (Appendix A) provingM 2 <2.42199<K 0 ≤c2
1.
•scripts/verify_2d_zero_float.py , verify_2d_bicubic_zero_float.py, verify_3d_
tricubic_zero_float.py, and verify_4d_quadcubic_zero_float.py: AST self-
audited zero-float integer verifiers (rejecting any float literal,float identifier, or true-
division operator /) using exact 3-prime NTT + CRT and integer square-root ceiling
arithmetic, certifying the sharperm= 128(2D), m= 24(3D), and m= 8(4D) bounds in
Theorem 4.1.
A Self-Contained 2D Certificate (cert_2d_m16_s100.json)
To allow complete independent auditing of strict 2D non-tensorizabilityM2 <K0 ≤c2
1 directly
from this PDF without external files, Table 2 lists the full16×8integer half-grid half_F
for the Lean-verified witness atm = 16, S = 100, and corner atom weightc = cnum/cden =
37/100. Mirror each row i∈ {0,..., 15}across y = 1 /2via Fi,15−j := Fi,j (0 ≤j≤ 7)
to form F∈Z 16×16
≥0 , and define the piecewise-constant bulk density f(x,y) := Fi,j/S on
[i/16,(i+ 1)/16)×[j/16,(j+ 1)/16)together withµ= 37
100 (δ(0,0) +δ(0,1)) +fdxdy.
Table 2: Complete integer half-grid half_F (Fi,j for0 ≤i≤ 15,0 ≤j≤ 7; mirrored by
Fi,15−j =Fi,j) ofcert_2d_m16_s100.json(m= 16,S= 100,c= 37/100).
i\j 0 1 2 3 4 5 6 7
0 271 155 89 44 9 0 0 0
1 271 163 101 59 28 1 0 0
2 271 171 113 75 46 22 1 0
3 271 178 125 90 64 43 25 7
4 271 186 137 106 82 64 48 33
5 271 194 150 121 100 85 72 59
6 271 201 162 136 118 105 95 85
7 271 209 174 151 136 125 117 110
8 271 217 186 166 154 145 139 134
9 271 224 198 182 171 165 161 158
10 271 232 210 197 188 184 181 180
11 271 240 222 212 205 202 201 201
12 271 248 234 227 222 220 220 220
13 271 255 247 241 239 238 238 238
14 271 263 259 256 255 255 255 255
15 271 271 271 271 271 271 271 271
Exact integer audit.The grid sum is∑15
i,j=0 Fi,j = 2 ∑15
i=0
∑7
j=0 Fi,j = 43086, so
∥µ∥= 2· 37
100 + 43086
162 ·100 = 6203000
2560000 = 2.423046875.
15

--- Page 16 ---
For0 ≤u1,u2 ≤16, letK[u1,u2] := ∑15−u1
i=0
∑15−u2
j=0 Fi,jFi+u1,j+u2 . Oneachlagcell(∆ 1/16,(∆1+
1)/16) ×(∆2/16,(∆2 + 1)/16)(0 ≤∆1,∆2 ≤15), cf(t1,t2) ≡ 37
10000 F∆1,∆2 is constant while
(f∗ ˜f)(t1,t2)is exact bilinear interpolation of the four knot values 1
162·1002 K[∆1 + ϵ1,∆2 + ϵ2]
(ϵ∈{ 0,1}2). By bilinear_cell_ge_min, the continuous essential infimum ofµ∗˜µon[ −1,1]2
satisfies
Φ≥ 1
256000000 min
0≤∆1,∆2≤15
(
947200F∆1,∆2 + 100 min
ϵ∈{0,1}2
K[∆1 +ϵ1,∆ 2 +ϵ2]
)
= 256224200
256000000 >1,
with the global minimum over all256cells uniquely attained at(∆ 1,∆2) = (13 ,14), where
F13,14 = F13,1 = 255and K[14,15] = F0,0F14,15 + F1,0F15,15 = 2 ·2712 = 146882(947200 ·255 +
100·146882 = 256224200). RescalingµbyΦ −1/2 yields a feasible measure of squared mass
M2
2 ≤ ∥µ∥2
Φ = 961930225
163983488 <(2.4219866) 2 < K2
0 ≤c 4
1,
certifyingM 2 <2.421987<K 0 ≤c2
1 directly from Table 2.
References
[1] P. Erdős and I. S. Gál,On the representation of1,2,...,N by differences, Proc. Kon. Ned.
Akad. Wetensch.51(1948), 1155–1158.
[2] L. Rédei and A. Rényi,On the representation of the numbers1,2,...,N by means of
differences, Mat. Sb. (N.S.)24(66)(1949), 385–389.
[3] J. Leech,On the representation of1,2,...,n by differences, J. London Math. Soc.31(1956),
160–169.
[4] B. Wichmann,A note on restricted difference bases, J. London Math. Soc.38(1963),
465–466.
[5] I. Z. Ruzsa,Solving a linear equation in a set of integers I, Acta Arith.65(1993), 259–282.
[6] T. Banakh and V. Gavrylkiv,Difference bases in cyclic groups, J. Algebra Appl.18(2019),
1950081.
[7] N. Kravitz,Generalized difference sets and autocorrelation integrals, Acta Arith.199(2021),
199–219.
[8] A. Saarela and A. Vanhatalo,A connection between unbordered partial words and sparse
rulers, Electron. J. Combin.33(2026), P1.40.
[9] S. Chen and E. Gu,An improved lower bound for the minimum-autocorrelation constant,
arXiv:2610.18888v1 (2026).
[10] Anonymous,A Transfer Theorem and an Effective Series for the Restricted
Sparse-Ruler Constant(Erdős Problem 170), AIRR.SCIENCE working paper
ARR-2026-3Y19VD63TP8SHBP5 v1 (November 27, 2026),https://airr.science/papers/
ARR-2026-3Y19VD63TP8SHBP5/.
16
