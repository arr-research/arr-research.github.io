# Exact Entropic Stability Exponents, Catalan-Clausen Circular Rearrangement, Paley-Seidel Equiangular Frame Separation, and Grassmannian Plucker-Ptolemy Obstructions for Real Phase Retrieval

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-3FB6PCY6CV8NZ8EV` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/phase-retrieval-stability-exponents (`v1.0.2`)  
**Canonical PDF SHA-256:** `40ea2838f626852e551196006327b2572a8e9cab32cb180b23086603cf426ce6`

## Abstract

Real phase retrieval from N = 2M - 1 measurements a_1,...,a_N in R^M is injective if and only if A in R^{N x M} has full spark, while its quantitative bi-Lipschitz stability is controlled by the minimal M-subset singular value omega_M(A) := min_{|S|=M} sigma_M(A_S) (written omega(A) at N = 2M - 1). While the deterministic Balan-Wang stability conjecture (2015; Randomstrasse101, arXiv:2603.29571, Conjecture 20) remains open, the Gaussian stability exponent of Bandeira's Open Problem 21 was recently established in 2026 by Shmalo (arXiv:2607.06249), Yang-Wen-Shmalo (arXiv:2608.07410), and Haggblom (arXiv:2609.28198). Building on that benchmark, we establish four structural results across harmonic, equiangular, Grassmannian, and random frames: (1) Catalan-Clausen Harmonic Theorem: For unit-row real harmonic tight frames A_harm^{(M,N)} (M >= 2 odd or even), an exact circular-rearrangement sandwich proves that omega_M(A_harm^{(M, floor(alpha M))})^{1/M} converges to exp(-(alpha/pi)[Cl_2(pi/alpha) + Cl_2(pi - pi/alpha)]), specializing at N = 2M - 1 to e^{-4G/pi} = 0.311534991... (G Catalan's constant), strictly beating the Gaussian base for every alpha > 1 (ratio 4 e^{-4G/pi} ~ 1.2461 at alpha = 2, with endpoint limits 1 as alpha -> 1+ and pi/2 as alpha -> infinity). (2) Paley-Seidel Prime vs. Square-Prime-Power Separation: For odd prime powers q = 1 (mod 4) and M = (q+1)/2, the unit-row Paley-Seidel frame (Gram matrix G_q = I_q + q^{-1/2} C_q, 1-erasure of the bordered (q+1)-vector Paley conference ETF) satisfies omega(A_Paley^{(q)})^2 = 1 + q^{-1/2} min_{|S|=M} lambda_min(C_q[S]). Combining the Chebotarev full-spark property for prime q (Alexeev-Cahill-Mixon 2012) with zero-float Sylvester-Bareiss certification over all AGL_1^+(F_q) orbits yields omega(A_Paley^{(5)}) = tan(pi/10), omega(A_Paley^{(13)}) in (0.05406, 0.05408) (~8.00x Harmonic), and omega(A_Paley^{(17)}) in (0.01350, 0.01352) (>17.6x Harmonic). In contrast, for every square prime power q = s^2 = p^{2r}, classical F_s-line cocliques yield explicit (-sqrt(q))-eigenvectors v = 1_{L_alpha*} - 1_{L_beta*} supported on 2s - 2 <= M vertices, forcing omega(A_Paley^{(q)}) = 0 identically (certified for q = 9, 25, 49; odd powers q = p^{2r+1}, r >= 1, remain open). (3) Elementary Min-Index Proof of the Gaussian Entropic Exponent: Giving a short, self-contained, inverse-Wishart-free alternative proof of the Gaussian exponent of Shmalo and Haggblom, a Min-Index Independence Second-Moment Method and four-line Vandermonde-Hockey-Stick bound prove that M^{-2} C(N,M)^{-1} <= omega_M(A) <= M C(N,M)^{-1} with probability 1 - O_alpha(M^{-1/2}), whence omega_M(A)^{1/M} -> (alpha-1)^{alpha-1}/alpha^alpha = 2^{-alpha H_2(1/alpha)} (base 1/4 at N = 2M - 1, 27/256 at alpha = 4). (4) Baseline Bounds & Gr_R(3,5) Plucker-Ptolemy Obstruction: We record the sharp M = 2 optimum 1/sqrt(2), an O(1/M) 2D-projection bound, a max-volume completely-bounded-minor reformulation, and the exact Gr_R(3,5) Plucker-Ptolemy Golden-Ratio Theorem max_W (min|p_S|/max|p_S|) = phi^{-1} = (sqrt(5)-1)/2. Twenty-one standalone auxiliary lemmas are verified in Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Lean.ofReduceBool; CI run #46792521250), paired with an AST-pure zero-float Python verification suite (5/5 pytest, master_sha256 72060233834d4bae1781c5d812fa09c69871b965f983cd170764bed313cb37e1). Repository: https://github.com/lluiseriksson/phase-retrieval-stability-exponents (v1.0.2).

## Full Extracted Text

--- Page 1 ---
Exact Entropic Stability Exponents, Catalan–Clausen
Circular Rearrangement, Paley–Seidel Equiangular
Frame Separation, and Grassmannian
Plücker–Ptolemy Obstructions for Real Phase
Retrieval
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
Real phase retrieval fromN = 2 M− 1measurements a1,...,a N ∈R M is injective
if and only if A∈R N×M has full spark, while its quantitative bi-Lipschitz stability is
controlled by the minimalM-subset singular valueωM(A) := min|S|=M σM(AS)(written
ω(A)at N = 2M− 1). While the deterministic Balan–Wang stability conjecture (2015;
Randomstrasse101Conjecture20)remainsopen, theGaussianstabilityexponentofBandeira’s
Open Problem 21 was recently established in 2026 by Shmalo, Yang–Wen–Shmalo, and
Häggblom. Building on that benchmark, we establish four structural results across harmonic,
equiangular, Grassmannian, and random frames:
1. Catalan–Clausen Harmonic Theorem.For unit-row real harmonic tight frames
A(M,N)
harm (M≥ 2odd or even), an exact circular-rearrangement sandwich proves that
ωM
(
A(M,⌊αM⌋)
harm
)1/M
converges to exp
(
−α
π[Cl2(π/α) + Cl2(π−π/α )]
)
, specializing at
N = 2M− 1to e−4G/π = 0.311534991 ... (G Catalan’s constant), strictly beating the
Gaussian base for everyα>1(ratio4e −4G/π ≈1.2461atα= 2, with endpoint limits1
asα→1 + andπ/2asα→∞).
2. Paley–Seidel Prime vs. Square-Prime-Power Separation.For odd prime powers
q≡ 1 ( mod 4)and M = (q+ 1)/2, the unit-row Paley–Seidel frame (Gq = Iq + q−1/2Cq)
satisfies ω(A(q)
Paley)2 = 1 + q−1/2 min|S|=M λmin(Cq[S]). Combining the Chebotarev full-
sparkpropertyforprime qwithzero-floatSylvester–Bareisscertificationoverall AGL+
1 (Fq)
orbits yieldsω(A(5)
Paley) = tan(π/10), ω(A(13)
Paley) ∈(0.05406,0.05408)( ≈8.00×Harmonic),
and ω(A(17)
Paley) ∈(0.01350,0.01352)( >17.6×Harmonic). In contrast, foreverysquare
prime powerq = s2 = p2r, classicalFs-line cocliques yield explicit(−√q)-eigenvectors
supported on2 s−2 ≤M vertices, forcingω(A(q)
Paley) = 0identically (while odd powers
q=p 2r+1,r≥1, remain open).
3. Elementary Min-Index Proof of the Gaussian Entropic Exponent.Giving a
short, self-contained, inverse-Wishart-free alternative proof of the Gaussian exponent of
Shmalo and Häggblom, aMin-Index Independence Second-Moment Methodand four-line
Vandermonde–Hockey-Stick bound prove thatM−2(N
M
)−1
≤ω M(A) ≤M
(N
M
)−1
with
probability1 −Oα(M−1/2), whenceωM(A)1/M P
− →(α−1)α−1/αα = 2−αH2(1/α) (base
1/4atN= 2M−1,27/256atα= 4).
4. Baseline Bounds & GrR(3,5)Plücker–Ptolemy Obstruction.We record the
sharp M = 2optimum1 /
√
2, an O(1/M)2D-projection bound, a max-volume mi-
nor reformulation, and the exactGrR(3,5)Plücker–Ptolemy Golden-Ratio Theorem
maxW
min|pS|
max|pS|=ϕ−1 =
√
5−1
2 .
1
AIRR.SCIENCE  ·  ARR-2026-3FB6PCY6CV8NZ8EV v1  [Mathematics]  2 Dec 2026

--- Page 2 ---
Twenty-one standalone auxiliary lemmas are verified in Lean 4.36.0 (zero Mathlib, zero
sorry, zeroClassical.choice), paired with an AST-audited zero-float Python verification
suite.
Keywords:real phase retrieval, complement property, minimal subset singular value, Balan–
Wang conjecture, Gaussian random matrices, harmonic tight frames, Clausen function, Catalan’s
constant, Paley conference matrices, Grassmannian Plücker relations, Lean 4 formal verification.
MSC 2020:42C15 (primary); 15B52, 05B20, 14M15, 68V20 (secondary).
1 Introduction
Recovering a real signalx∈R M up to a global sign±x from N phaseless linear measurements
|a1 ·x|,...,|a N ·x| is the canonical problem ofreal phase retrieval[2, 9]. Letting A∈R N×M
denote the measurement matrix with rowsa⊤
1 ,...,a ⊤
N, Balan, Casazza, and Edidin [2] proved that
the mapx↦→|Ax|is injective onRM/{±1}if and only ifAsatisfies thecomplement property: for
every partitionS⊔S c = {1,...,N} , eitherAS or ASc has full rankM. In particular, injectivity
requires N≥ 2M− 1, and at the critical thresholdN = 2M− 1it is equivalent toAhavingfull
spark(everyM×MsubmatrixA S is invertible).
Quantitative stability of real phase retrieval is far subtler than mere injectivity [4, 12, 3, 8].
For anyN≥Mand any matrixA∈R N×M, define theminimalM-subset singular value
ωM(A) := min
S⊂{1,...,N}
|S|=M
σM(AS),(1)
where σM(B)denotes the smallest ( M-th) singular value of B∈R M×M, and abbreviate
ω(A) := ωM(A)at the critical measurement countN = 2M− 1. Balan and Wang [3] proved
that the lower bi-Lipschitz constant of the phaseless mapx↦→|Ax|(with respect to the quotient
metric d(x,y) = min(∥x−y∥2,∥x+ y∥2)) is controlled from above and below by the complement-
property singular valueminS⊂[N] max(σM(AS),σM(ASc)). AtN = 2M− 1, every subsetS of
size M has complement of sizeM− 1 <M , soσM(ASc) = 0identically and the exact stability
constant reduces toω(A).
Despite full spark being generic atN = 2M− 1, Cahill, Casazza, and Daubechies [8] showed
that infinite-dimensional phase retrieval is never uniformly stable, and Balan and Wang [3]
conjectured that even at the critical finite-dimensional thresholdN = 2M− 1, stability must
suffer exponential degradation inM. This conjecture and its probabilistic counterpart were
recorded in theRandomstrasse101: Open Problems of 2025collection (arXiv:2603.29571 [5],
Entry 10):
• Conjecture 20 (Balan–Wang [3, 5]).There exist universal constants C > 0and
0 < β <1such that, for every M > 1and every full-spark A∈R (2M−1)×M, ω(A) ≤
Cmax k∈[N] ∥ak∥2 βM.
• Open Problem 21 (Bandeira [5], verbatim).“What is the value ofω(A)for A with
i.i.d. standard Gaussian entries? Does it satisfy the bound in the conjecture? If so, what is
β?”
Following the March 2026 release of [5], Open Problem 21 received three rapid probabilistic
solutions during July–September 2026: Shmalo [17] established the exact exponential base
2−αH2(1/α) (1/4at N = 2M− 1) for real and complex Gaussian row submatrices at arbitrary
aspect ratioα> 1; Yang, Wen, and Shmalo [21] extended the critical base1/4to bounded-density
subgaussian entries; and Häggblom [15] pinned the sharp critical-threshold scaleM−1/2(2M−1
M
)−1
via overlapping-minor second moments and inverse-Wishart concentration. Against this random
baseline, a central question remains open:how much stability can structured deterministic
2

--- Page 3 ---
frames—harmonic tight frames and equiangular conference frames—recover above the Gaussian
1/4threshold, and what geometric obstructions govern universal stability?
1.1 Cross-Domain Origin and Summary of Main Results
A central obstacle in analyzingωM(A)is that it couplescombinatorial subset selectionover
(N
M
)
choices withspectral conditioningof M×M submatrices. Our results emerge by combining
four distinct structures: (i) a combinatorialmin-index conditioningtrick for second moments
of Gaussian normals, (ii) circular rearrangement of trigonometric Lagrange polynomials via
Clausen’s integralCl2, (iii) finite-field character sums and Seidel spectra of Paley conference
matrices, and (iv) three-term Grassmann–Plücker (Ptolemy) cluster relations onGrR(3,5).
1. Theorem 2.4 (Elementary Min-Index Proof of the Gaussian Entropic Exponent).
Providing a short, completely self-contained, inverse-Wishart-free alternative proof of the
Gaussian stability exponent established in [17, 15], we prove that for i.i.d.N(0,1)matrices
A∈R N×M withN=⌊αM⌋(α>1),
P
(
1
M2(N
M
)≤ω M(A)≤ M
(N
M
)
)
≥1−O α(M−1/2),
and hence ωM(A)1/M P− →βGaussian(α) := (α−1)α−1
αα = 2 −αH2(1/α) (1/4at N = 2 M− 1,
where for each fixedβ >1/4and fixed M the boundω(A)/max k∥ak∥2 ≤β M holds with
probability1 −O(M−1/2)). While Häggblom [15] achieves a sharperM−1/2 polynomial
scale at N = 2M− 1using inverse-Wishart concentration, ourMin-Index Independence
Second-Moment Method(Lemma 2.2) renders all pairs with min(S) ̸= min(S′)strictly
independentand collapses colliding-minimum pairs to a four-line Vandermonde–Hockey-Stick
identity via Wallis’s integral recurrence.
2. Theorem 3.3 (Catalan–Clausen Circular Rearrangement for Real Harmonic
Frames).For the unit-row real harmonic tight frameA(M,N)
harm ∈R N×M (both odd and
even M≥ 2, any N≥M + 1), we prove an exact non-asymptotic two-sided sandwich
(Proposition 3.2) and the exact asymptotic base
lim
M→∞
ωM
(
A(M,⌊αM⌋)
harm
)1/M =β harm(α) := exp
(
−α
π
[
Cl2
(π
α
)
+ Cl2
(
π− π
α
)])
,
specializing atN = 2M−1to e−4G/π = 0.311534991 ... (G= Cl2(π/2)Catalan’s constant).
Moreover, βharm(α) > βGaussian(α)forevery α >1, withlimα→∞βharm(α)/βGaussian(α) =
π/2(Corollary 3.4).
3. Theorem 4.2 (Paley–Seidel Equiangular Frame Prime vs. Square-Prime-Power
Separation).For every odd prime power q≡ 1 ( mod 4)and M = ( q + 1)/2, let
A(q)
Paley ∈R q×M be the unit-row Paley–Seidel equiangular frame obtained by deleting the
bordering vector from the(q+ 1)-vector Paley conference ETF [19, 16]; its Gram matrix is
Gq = Iq + q−1/2Cq (rank M, spectrum{0(M−1) ,1(1),2(M−1) }, exact equiangular coherence
1/√q). We prove the exact spectral bridgeω(A(q)
Paley)2 = 1 + q−1/2 min|S|=M λmin(Cq[S])
and establish a sharp arithmetic separation between prime and square-prime-power orders:
forprime q≡ 1 ( mod 4), Chebotarev’s theorem yields full sparkω >0(as established
for prime-order DFT/Paley frames by Alexeev, Cahill, and Mixon [1]), and exhaustive
zero-float certification over allAGL+
1 (Fq)orbits yields ω(A(5)
Paley) =
√
1−2/
√
5 = tan(π/10),
ω(A(13)
Paley) ∈(0.05406,0.05408)( ≈8.00×Harmonic), and ω(A(17)
Paley) ∈(0.01350,0.01352)
(>17.6×Harmonic); whereas foreverysquare prime power q = s2 = p2r (p odd, r≥ 1),
3

--- Page 4 ---
classical Fs-line cocliques of the Paley graph [6, 7] produce explicit( −√q)-eigenvectors
v =1 L∗α −1L∗
β supported on2 s− 2 ≤M coordinates, forcing ω(A(q)
Paley) = 0identically.
Non-square odd prime powersq=p 2r+1 (r≥1, e.g.q= 125) remain open.
4. Theorem 5.1 (Baseline Deterministic Bounds, Grassmannian Plücker–Ptolemy
Golden-Ratio Theorem, and Max-Volume Reformulation).For unit-row frames
A∈R (2M−1)×M, we record the sharpM = 2optimum1 /
√
2 (Mercedes–Benz frame),
an elementary O(1/M)2D-projection upper bound ω(A) ≤
√
2 sin
( π
2(M+1)
)
, a Cauchy–
Binet max-volume completely-bounded-minor reformulation, and the exact Grassmannian
Plücker–Ptolemy Golden-Ratio TheoremmaxW∈Gr R(3,5)
min|pS(W)|
max|pS(W)| =ϕ−1 =
√
5−1
2 .
1.2 Verification Scope and Reproducibility
We explicitly distinguishmachine-checked / zero-float certified artifactsfromexploratory floating-
point illustrations:
• Standalone Lean 4.36.0 Formalization:The standalone Lean file lean/PhaseRe
trievalStabilityCore.lean machine-checks 21 auxiliary theorems with zero Math-
lib dependencies, compiled with the strict flag-DwarningAsError=true and verified to
depend on zero sorryAx, zero Classical.choice, zero Lean.ofReduceBool, and zero
Lean.trustCompiler. These cover the min-index non-membership lemma, central bino-
mial bounds, Wallis algebraic recurrence, the zero-division Plücker–Ptolemy Golden-Ratio
Theorem over arbitrary linearly ordered commutative domains, the square-prime-power
support and eigenvector cancellation identities, and exact rational-interval arithmetic checks
converting the Python Bareiss–Sylvesterλmin bounds intoωintervals for Paley(5), Paley(13),
and Paley(17). Analytic and measure-theoretic steps of Theorems 2.4–5.1 are proved directly
in Sections 2–5.
• AST-Pure Zero-Float Python Certifier:The verification script scripts/verify
_phase_retrieval_stability.py (archived under python/ in the AIRR deposit and
audited via Python’sast module to contain zerofloat literals, zerofloat() calls, and
zero floating-point library imports) exhaustively certifies all
(5
3
)
= 10,
(13
7
)
= 1,716(28
AGL+
1 (F13)orbits), and
(17
9
)
= 24,310(190 AGL+
1 (F17)orbits) submatrices via fraction-free
Bareiss determinants and Sylvester inertia, certifies the affine-line character sums and(−√q)-
eigenvectors forq= 9,25,49, and verifies rational intervals forG, e−4G/π, andϕ−1 (master
SHA-256:72060233834d4bae1781c5d812fa09c69871b965f983cd170764bed313cb37e1).
• Exploratory Numerical Illustrations:Finite-M harmonic SVD values and empirical unit-
row Gaussian medians displayed in Table 1 and Figure 1(b) are floating-point illustrations
for context and are not used in any proof. Likewise, the Paley-to-Harmonic ratios (≈8.00×
at M = 7, >17.6×at M = 9) compare our zero-float certified Paley intervals against the
floating-point harmonic SVD benchmarks0.006759and0 .0007665(the corresponding Lean 4
lemmas check exact rational arithmetic against those fixed benchmark fractions).
2 Elementary Min-Index Proof of the Gaussian Entropic Stabil-
ity Exponent
As noted in Section 1, the exact Gaussian stability exponent for Open Problem 21 was recently
established by Shmalo [17], Yang–Wen–Shmalo [21], and Häggblom [15]. Here we present a short,
self-contained, inverse-Wishart-free proof for arbitrary aspect ratioα> 1via a combinatorial
Min-Index Independenceconditioning trick, which serves as the exact probabilistic baseline for
our deterministic harmonic and Paley–Seidel comparisons in Sections 3–4.
4

--- Page 5 ---
We begin with a deterministic sandwich relatingσM(B)of any invertible M×M matrix B
to the distance from each row to the hyperplane spanned by the remainingM−1rows.
Lemma 2.1(Row-Normal Singular-Value Sandwich).Let B∈R M×M be invertible with rows
b⊤
1 ,...,b ⊤
M. For eachj∈{ 1,...,M} , letx−j ∈R M be a unit vector orthogonal to{bk : k̸= j}.
Then 1√
M
min
1≤j≤M
|bj ·x−j| ≤σM(B)≤min
1≤j≤M
|bj ·x−j|.(2)
Proof. For the upper bound, since ∥x−j∥2 = 1and bk ·x −j = 0for all k̸ = j, we have
σM(B) ≤∥Bx −j∥2 = |bj ·x−j|for every j. For the lower bound, let v1,...,v M ∈R M be
the columns of B−1. By BB−1 = IM, bk ·vj = δkj, so vj is a scalar multiple ofx−j with
∥vj∥2 = 1/|bj ·x−j|. Consequently,
σM(B)−1 =∥B −1∥2 ≤∥B −1∥F =


M∑
j=1
∥vj∥2
2


1/2
≤
√
M
min1≤j≤M |bj ·x−j|.
We now introduce the combinatorial key that unlocks the exact upper bound without any
spectral decoupling heuristics.
Lemma 2.2(Min-Index Independence Lemma).Let a1,...,a N ∈R M be independentN(0,IM)
random vectors withN≥M≥ 2. For eachM-element subsetS⊂{ 1,...,N} , writejS := min(S)
and TS := S\{j S}, and on the full-measure event{rank(ATS) = M− 1}let xTS ∈R M be the
unique unit vector orthogonal to{ak : k∈T S}whose first nonzero coordinate is positive (a
deterministic Borel-measurable function of{ak :k∈T S}). Define the event
ES(t) :=
{
|ajS ·xTS|≤t
}
(t>0).
Then:
(a)For everyS,a jS ·xTS ∼N(0,1), sop t :=P(ES(t)) =P(|Z|≤t)forZ∼N(0,1).
(b)Whenevermin(S)̸= min(S ′), the eventsES(t)andE S′(t)arestrictly independent:
P
(
ES(t)∩E S′(t)
)
=p 2
t.
Proof. (a) Since jS /∈TS, ajS is independent of xTS; conditioned on xTS (a unit vector),
ajS ·xTS ∼N(0,1), whose law does not depend onxTS.
(b) Assume without loss of generality thatmin(S) <min (S′). Since every elementx∈S ′sat-
isfies min(S′) ≤x, we immediately havemin(S) /∈S′(formalized in Lean 4 asmin_lt_not_mem).
Therefore ajS is independent of theσ-algebra F:= σ({ak : k̸= jS}), which contains bothxTS
and the entire eventES′(t). Conditioning onFgives
P
(
ES(t)∩E S′(t)
)
=E
[
1ES′(t) P(|ajS ·xTS|≤t|F)
]
=E
[
1ES′(t) pt
]
=p2
t.
Lemma 2.3(Colliding-Minimum Bivariate Gaussian Covariance Bound).Under the hypotheses
of Lemma 2.2, supposeS,S′satisfy min(S) = min(S′) = j and letk:= |TS\TS′|∈{ 1,...,M− 1}.
Then for everyt∈(0,1),
P
(
ES(t)∩E S′(t)
)
≤



2t2
π · k
k−1 , k≥2,
2t2(
1 + ln(1/t)
)
, k= 1.
(3)
5

--- Page 6 ---
Proof. Condition on the(M− 1 −k)rows {ai : i∈T S ∩TS′}, which almost surely span an
(M− 1 −k)-dimensional subspace V⊂R M with orthogonal complementV⊥ of dimension
k+ 1. BecauseTS \TS′ and TS′\TS are disjoint sets of sizek, their orthogonal projections onto
V⊥∼= Rk+1 form two independent families ofki.i.d. N(0,Ik+1)vectors. By rotational invariance
of N(0,Ik+1), multiplyingxTS and xTS′ by independent Rademacher signsε1,ε2 ∈{±1}leaves
the eventsES(t),ES′(t)invariant while making ˜xS := ε1xTS and ˜xS′ := ε2xTS′ independent and
uniformly distributed on thek-sphereSk ⊂V ⊥.
Condition further on(˜xS,˜xS′)and let θ∈ [0,π]be the angle between them, soρ:= ˜xS·˜xS′ =
cosθ and
√
1−ρ 2 = sinθ. Sinceaj ∼N(0,IM)is independent of{ai : i∈T S∪TS′}and( ε1,ε2),
the vector(Z1,Z2) := (aj ·˜xS,aj ·˜xS′)is centered bivariate Gaussian with unit variances and
correlation ρ. Its joint density is bounded pointwise by 1
2π
√
1−ρ2 = 1
2πsinθ , while the marginal
bound givesP(|Z1|≤t,|Z 2|≤t|θ)≤P(|Z 1|≤t)≤
√
2/πt. Integrating over[−t,t] 2 yields
P(|Z1|≤t,|Z 2|≤t|θ)≤min
(√
2
πt, 2t2
πsinθ
)
.(4)
For two independent uniform unit vectors onSk, the angleθ∈ [0,π]has density gk(θ) = sink−1 θ
2Ik−1
,
whereI m :=
∫π/2
0 sinmφdφis them-th Wallis integral.
Casek≥2.Integrating the second term in (4) againstg k(θ)gives
P
(
ES(t)∩E S′(t)
)
≤ 2t2
π
∫π
0
sink−2 θ
2Ik−1
dθ= 2t2
π
Ik−2
Ik−1
.
By Wallis’s recurrencekIk = (k−1)Ik−2 and monotonicityIk ≤Ik−1 (formalized algebraically
in Lean 4 aswallis_ratio_algebraic), we obtainIk−2
Ik−1
= k
k−1
Ik
Ik−1
≤ k
k−1 .
Case k= 1.Here g1(θ) = 1/π is uniform on[0,π]. By symmetry aroundπ/2and Jordan’s
inequalitysinθ≥ 2
πθon[0,π/2], splitting the integral atθ 0 =t∈(0,1)gives
P
(
ES(t)∩E S′(t)
)
≤ 2
π
∫t
0
√
2
πtdθ+ 2
π
∫π/2
t
2t2
π·(2θ/π) dθ
=t 2
(
2
√
2
π3/2 + 2
πln π
2t
)
≤2t 2(
1 + ln(1/t)
)
,
using 2
√
2
π3/2 + 2
π ln(π/2)≈0.795<2.
We now assemble the exact resolution of Open Problem 21 for arbitrary aspect ratioα> 1.
Theorem 2.4(Exact Gaussian Entropic Stability Exponent).Letα> 1be fixed, letN = ⌊αM⌋
(orN= 2M−1whenα= 2), and letA∈R N×M have i.i.d.N(0,1)entries. Then:
(a)Self-contained lower tail:For everyM≥2and everyt>0,
P
(
ωM(A)≤t
)
≤
√
2
πM3/2
(
N
M
)
t.(5)
In particular,P
(
ωM(A)<M −2(N
M
)−1)
≤
√
2
πM−1/2 →0.
(b)Polynomial-factor concentration sandwich:For all sufficiently largeM,
P
(
1
M2(N
M
)≤ω M(A)≤ M
(N
M
)
)
≥1−O α(M−1/2)−→1.(6)
6

--- Page 7 ---
(c)Exact entropic stability exponent:AsM→∞,
ωM(A)1/M P−→βGaussian(α) := (α−1) α−1
αα = 2 −αH2(1/α),(7)
and the identical limit holds for the row-normalized ratio
(
ωM(A)/max 1≤k≤N ∥ak∥2
)1/M.
At the critical phase-retrieval thresholdN= 2M−1(α= 2),
ω(A)1/M P−→1
4,
(
ω(A)
max1≤k≤2M−1 ∥ak∥2
)1/M
P−→1
4.
Proof. Part (a).By Lemma 2.1, ifωM(A) ≤t, then there exist anM-subset S⊂ [N]and an
index j∈S such that|aj ·xS\{j}|≤
√
Mt. Since aj ·xS\{j} ∼N(0,1)has density bounded by
1/
√
2π, a union bound over all
(N
M
)
subsetsSandMchoices ofj∈Syields
P
(
ωM(A)≤t
)
≤M
(
N
M
)
P(|Z|≤
√
Mt)≤M
(
N
M
)√
2
π
√
Mt=
√
2
πM3/2
(
N
M
)
t.
Part (b).Set t := M/
(N
M
)
(so t∈ (0,1/2)for all M sufficiently large since
(N
M
)
=
βGaussian(α)−M+o(M) grows exponentially inM). Define the count random variable
Yt :=
∑
S⊂{1,...,N}
|S|=M
1ES(t),
where ES(t) = {|amin(S) ·xS\{min(S)}|≤t} . By Lemma 2.1, on the event{Yt ≥1}there exists
an M-subset S with σM(AS) ≤|amin(S) ·xS\{min(S)}|≤t , henceωM(A) ≤t. It therefore suffices
to proveP(Yt = 0)≤Var(Y t)/E[Yt]2 =Oα(1/M).
SinceP(|Z|≤t)≥
√
2
π te−t2/2 ≥
√
2
π t(1−t 2/2), we have
E[Yt] =
(
N
M
)
pt = Θ(M), p 2
t ≥ 2t2
π (1−t 2).
Expand Var(Yt) = ∑
S,S′
(
P(ES(t) ∩ES′(t)) −p2
t
)
. By Lemma 2.2(b),every pair( S,S′)with
min(S) ̸= min(S′)contributes exactly zero.The remaining pairs sharemin(S) = min(S′) = j∈
{1,...,N−M + 1}. Writem:= M−1and r:= N−j∈{m,m + 1,...,N− 1}, and decompose
byk:=|T S \TS′|:
1. Diagonal (k= 0, S = S′):Contributes at most E[Yt], so dividing byE[Yt]2 gives1 /E[Yt] =
O(1/M).
2.Pairs withk≥2:By Lemma 2.3 andp 2
t ≥2t2
π (1−t 2),
P(ES(t)∩E S′(t))−p 2
t ≤ 2t2
π
( 1
k−1 +t2
)
.
The+ t2 term sums over at most
(N
M
)2
pairs and contributesO(t2) = O(M2/
(N
M
)2
)after
dividing by E[Yt]2. For the 1
k−1 term, use 1
k−1 ≤ 3
k+1 for k≥ 2, the identity 1
k+1
(m
k
)
=
1
m+1
(m+1
k+1
)
= 1
M
(M
m−k
)
, and Vandermonde’s convolution:
m∑
k=2
1
k−1
(
m
k
)(
r−m
k
)
≤ 3
M
m∑
k=0
(
M
m−k
)(
r−m
k
)
= 3
M
(
r+ 1
m
)
.
7

--- Page 8 ---
Summing overr = m,...,N− 1, bounding
(r
m
)
≤
(N−1
m
)
, and applying the Hockey-Stick
identity ∑N−1
r=m
(r+1
m
)
≤
(N+1
m+1
)
=
(N+1
M
)
yields
N−1∑
r=m
(
r
m
)
· 3
M
(
r+ 1
m
)
≤ 3
M
(
N−1
m
)(
N+ 1
M
)
.
Dividing byE[Yt]2 =
(N
M
)2
p2
t—where 2t2/π
p2
t
≤(1 −t2)−1 ≤4/3for t∈ (0,1/2)—and using
(N−1
M−1
)
/
(N
M
)
=M/Nand
(N+1
M
)
/
(N
M
)
= N+1
N−M+1 gives
2t2/π
E[Yt]2
N−M+1∑
j=1
∑
T,T′⊂{j+1,...,N}
|T\T′|≥2
1
|T\T ′|−1 ≤ 4
3 · 3
M ·M
N · N+ 1
N−M+ 1
= 4(N+ 1)
N(N−M+ 1) =O α
(1
M
)
.
3. Pairs withk = 1:There are ∑N−1
r=m
(r
m
)
m(r−m ) ≤m(N−m )
(N
M
)
≤MN
(N
M
)
such pairs.
By Lemma 2.3 andp2
t = Θ(t2), their normalized variance contribution is at most
O
(
MN(1 + ln(1/t))
(N
M
)
)
=O α
(
M3
(N
M
)
)
,
which vanishes exponentially fast inM.
Combining all three regimes,P(ωM(A) > M/
(N
M
)
) ≤P (Yt = 0) ≤Var (Yt)/E[Yt]2 = Oα(1/M).
Together with Part (a) att=M−2(N
M
)−1
, this proves (6).
Part (c).By Stirling’s formula,
(⌊αM⌋
M
)−1/M
→(α−1)α−1
αα = 2−αH2(1/α), while(M−2)1/M →1
and M1/M →1, giving(7). Finally, each∥ak∥2
2 ∼χ2
M concentrates exponentially aroundM, so
max1≤k≤N ∥ak∥2 ∈[1
2
√
M,2
√
M]withprobability1 −O(Ne−cM) →1; hence(maxk∥ak∥2)1/M →
1in probability. At N = 2M− 1,2
(2M−1
M
)
=
(2M
M
)
∼ 4M
√
πM (the identity2
(2m+1
m+1
)
=
(2m+2
m+1
)
and
bound
(2m
m
)
≤4 m are formalized in Lean 4), givingβGaussian(2) = 1/4.
Remark 2.5(Sharper Prefactor via Edelman’s Theorem).Substituting Edelman’s exact tail
bound P(σM(B) ≤t) ≤
√
Mt for anM×M i.i.d. N(0,1)matrix [11] into Part (a) sharpens(5)
to P(ωM(A) ≤t) ≤
√
M
(N
M
)
t. AtN = 2M− 1, since
(2M−1
M
)
= 1
2
(2M
M
)
≤ 4M
2
√
πM, this yields the
non-asymptotic universal boundP(ω(A) ≤δ· 4−M) ≤δ/(2√π)for every M≥ 1and δ >0. Our
self-contained bound(5) gives up only one polynomial factor ofM while keeping Theorem 2.4
completely elementary and dependency-free.
3 Catalan–Clausen Circular Rearrangement for Real Harmonic
Tight Frames
We now prove that unit-rowreal harmonic tight framesstrictly beat i.i.d. Gaussian frames at
everyaspect ratio α> 1, with an exact stability base governed by Clausen’s functionCl2 and
Catalan’s constantG.
Definition 3.1(Unit-Row Real Harmonic Tight Frame).For integersM≥ 2and N≥M + 1,
letθ k := 2πk
N (k= 0,1,...,N−1). DefineA (M,N)
harm ∈R N×M withk-th rowa ⊤
k ∈R M by:
•OddM= 2d+ 1(d≥1):
ak :=
√
1
M
(
1,
√
2 cosθk,
√
2 sinθk, ...,
√
2 cos(dθk),
√
2 sin(dθk)
)⊤
.
8

--- Page 9 ---
•EvenM= 2d(d≥1):
ak :=
√
2
M
(
cos 1
2 θk,sin 1
2 θk, ...,cos
(
d− 1
2
)
θk,sin
(
d− 1
2
)
θk
)⊤
.
Elementary geometric-sum orthogonality verifies that for both odd and evenM≥ 2and
every N≥M + 1, every row has unit norm (∥ak∥2 = 1) andA(M,N)
harm is a Parseval-scaled tight
frame: (
A(M,N)
harm
)⊤A(M,N)
harm = N
M IM.(8)
Crucially, forevery( M− 1)-element subsetT⊂{ 0,...,N− 1}, the trigonometric Lagrange
product
PT(θ) :=
∏
k∈T
sin
(θ−θ k
2
)
(9)
expands intospan{cos(rθ),sin (rθ) : 0 ≤r≤ (M−1)/2}when M is odd (integer frequencies) and
into span{cos((r− 1
2 )θ),sin ((r− 1
2 )θ) : 1 ≤r≤M/ 2}when M is even (half-integer frequencies),
because each factorsin((θ−θ k)/2) = 1
2i(ei(θ−θk)/2 −e−i(θ−θk)/2)shifts Fourier frequencies by
±1/2. Hence there exists a unique nonzero vectorvT ∈R M such thatar ·vT = PT(θr)for all
r∈{ 0,...,N− 1}. Conversely, for any nonzero vectorw∈R M, the functionfw(θ) := a(θ) ·w
(where a(θ)denotes the continuous harmonic curve of Definition 3.1) has the property that
ei(M−1)θ/2 fw(θ)is a nonzero algebraic polynomial inz = eiθ of degree at mostM− 1, which
can vanish at mostM− 1times on[0 ,2π). Consequently, no nonzerow∈R M can vanish on
an M-element subsetS⊂{ 0,...,N− 1}(proving thatA(M,N)
harm has full spark), and for every
(M− 1)-subset T the orthogonal complement{ak : k∈T} ⊥ is one-dimensional, spanned by
uT :=vT/∥vT∥2 (unique up to sign).
Proposition 3.2(Exact Non-Asymptotic Circular-Rearrangement Sandwich).For everyM≥ 2
and everyN≥M+ 1, define the contiguous subsets
S∗:={0,1,...,M−1}, j ∗:=
⌊M−1
2
⌋
, T ∗:=S ∗\{j∗}, r ∗:=
⌊M−1 +N
2
⌋
,
and the hole-free contiguous(M−1)-arc
Tarc :={0,1,...,M−2}, r arc :=
⌊M−2 +N
2
⌋
.
Thenr ∗∈{M,...,N−1},r arc ∈{M−1,...,N−1}, and
1
M
√
N
N−M+ 1
|PT∗(θj∗)|
|PTarc (θrarc )| ≤ω M
(
A(M,N)
harm
)
≤
√
N
M
|PT∗(θj∗)|
|PT∗(θr∗)|.(10)
Proof. Since N≥M + 1, we have2M≤M− 1 + N≤ 2N− 2, soM≤r ∗ ≤N− 1(hence
r∗ /∈S∗), and2M−2≤M−2 +N≤2N−3, soM−1≤r arc ≤N−1(hencer arc /∈Tarc).
Fix any( M− 1)-subset T⊂{ 0,...,N− 1}and letuT = cTvT (cT = ∥vT∥−1
2 >0) be the
unit normal to{ak :k∈T}. By the tight-frame identity (8) andP T(θk) = 0fork∈T,
N
M =∥A (M,N)
harm uT∥2
2 =c 2
T
∑
r/∈T
|PT(θr)|2.
Because the sum containsN−M+ 1terms,
max
r/∈T
|PT(θr)|2 ≤
∑
r/∈T
|PT(θr)|2 ≤(N−M+ 1) max
r/∈T
|PT(θr)|2,
9

--- Page 10 ---
and consequently, for everyj /∈T,
√
N
M(N−M+ 1)
|PT(θj)|
maxr/∈T|PT(θr)| ≤ |aj ·uT| ≤
√
N
M
|PT(θj)|
maxr/∈T|PT(θr)|.(11)
For theupper boundin (10), apply Lemma 2.1 and the right-hand side of(11) to S = S∗,
j=j ∗,T=T ∗, notingmax r/∈T∗|PT∗(θr)|≥|P T∗(θr∗)|.
For thelower boundin (10), letdN(a,b) := min
(
(a−b) modN, (b−a) modN
)
denote cyclic
distanceon Z/NZ, takingvaluesin {0,1,...,⌊N/ 2⌋}. Then|sin ((θa−θb)/2)|= sin(πdN(a,b)/N),
which is strictly increasing indN(a,b) ∈{1,...,⌊N/ 2⌋}. For any vertexj∈{ 0,...,N− 1}, the
full multiset of nonzero cyclic distances{dN(j,k) : k̸= j}contains each distance1 ≤d<N/ 2
with multiplicity2(andd=N/2with multiplicity1ifNis even). Therefore:
• For every(M−1)-subsetT̸∋j , ∏
k∈T sin(πdN(j,k)/N)is minimized when{dN(j,k) : k∈T}
equals theM− 1smallestelements of {dN(j,k) : k̸= j}, namely{1,1,2,2,...} —attained
exactly by(T∗,j∗). Thus|PT(θj)|≥|P T∗(θj∗)|.
• For every(M− 1)-subset T and everyr /∈T, ∏
k∈T sin(πdN(r,k)/N)is maximized when
{dN(r,k) : k∈T} equals theM− 1largestelements of {dN(r,k) : k̸= r}, attained exactly
by the hole-free contiguous arcTarc opposite torarc. Thusmax r/∈T|PT(θr)|≤|P Tarc (θrarc )|.
Substituting both extremal bounds into the left-hand side of(11) and applying Lemma 2.1
(σM(AS)≥ 1√
M minj∈S |aj ·uS\{j}|) gives the lower bound in (10).
Theorem 3.3(Catalan–Clausen Stability Exponent for Harmonic Tight Frames).For every
fixed aspect ratioα>1andN=⌊αM⌋(orN= 2M−1whenα= 2),
lim
M→∞
ωM
(
A(M,N)
harm
)1/M =β harm(α) := exp
(
−α
π
[
Cl2
(π
α
)
+ Cl2
(
π− π
α
)])
,(12)
whereCl2(θ) := −
∫θ
0 ln(2 sin(u/2)) duis Clausen’s integral. In particular, at the critical threshold
N= 2M−1(α= 2),
lim
M→∞
ω
(
A(M,2M−1)
harm
)1/M =e −4G/π = 0.311534991...,(13)
whereG= ∑∞
n=0
(−1)n
(2n+1)2 = Cl2(π/2)≈0.915965594is Catalan’s constant.
Proof.We first verify the exact single-factor identity relating the two denominators in (10):
|PTarc (θrarc )|
|PT∗(θr∗)| = sin(π⌊N/2⌋/N)
sin(π⌊(N−M+ 1)/2⌋/N) .(14)
Indeed, the cyclic distances{dN(rarc,k) : k∈T arc}form the M− 1largest elements of the
full distance multiset{dN(0,k) : 1 ≤k≤N− 1}, whereas {dN(r∗,k) : k∈S ∗}form theM
largest elements of the same multiset, whose smallest member isdlow := ⌊(N−M + 1)/2⌋.
Deleting the single antipodal vertex j∗ = ⌊(M− 1)/2⌋from S∗ removes one copy of the
maximum distancedN(r∗,j∗) = ⌊N/2⌋and leavesT∗= S∗\{j∗}. Thus the multiset{dN(r∗,k) :
k∈T ∗}equals {dN(rarc,k) : k∈T arc}with one copy of ⌊N/2⌋replaced by one copy of
⌊(N−M + 1)/2⌋, proving (14). As M→∞ with N = ⌊αM⌋, the right-hand side of(14)
converges to1 /sin
(π
2 (1 −1/α)
)
= Θα(1), and both polynomial prefactors in(10) have M-th
root tending to1.
Taking 1
M ln(·)of the numerator product |PT∗(θj∗)|sums ln sin(πd/N)twice over d =
1,...,⌊ (M− 1)/2⌋(plus one extra term atd= M/2when M is even). Becausex↦→ln sin(πx)
10

--- Page 11 ---
is strictly increasing and integrable on(0,1/2], standard integral comparison for monotone
functions bounds the Riemann-sum error byO
(1
M lnN
)
→0, yielding
lim
M→∞
1
M ln|PT∗(θj∗)|= 2α
∫ 1
2α
0
ln sin(πx)dx= α
π
∫π
α
0
ln sin(u/2)du=− α
π Cl2
(π
α
)
−ln 2,
usingln sin(u/2) = ln(2 sin(u/2))−ln 2. Similarly, for the denominator|PTarc (θrarc )|, the cyclic
distances from rarc cover d from ⌊(N−M + 2)/2⌋to ⌊N/2⌋twice (up to at most twoO(1)
endpoint terms bounded away from0), giving
lim
M→∞
1
M ln|PTarc (θrarc )|= 2α
∫1
2
1
2 −1
2α
ln sin(πx)dx
= α
π
∫π
π−π
α
ln sin(u/2)du= α
π Cl2
(
π− π
α
)
−ln 2,
since Cl2(π) = −
∫π
0 ln(2 sin(u/2)) du= 0, so
∫π
π−θ ln(2 sin(u/2)) du= Cl2(π−θ). Subtracting the
denominator limit from the numerator limit cancels−ln 2identically and proves(12). Setting
α= 2givesCl 2(π/2) + Cl2(π/2) = 2G, yielding (13).
Corollary 3.4(Harmonic Strictly Beats Gaussian for Allα >1and Exact π/2Limit).For
everyα>1,β harm(α)>β Gaussian(α). Moreover,
lim
α→1+
βharm(α)
βGaussian(α) = 1, βharm(2)
βGaussian(2) = 4e−4G/π ≈1.24614,limα→∞
βharm(α)
βGaussian(α) = π
2 .(15)
Proof. Set p := 1 /α∈ (0,1)and let f(p) := lnβharm(1/p) −lnβ Gaussian(1/p). Using the
substitutionu=πtand the symmetrysin((π−u)/2) = cos(u/2), we rewrite
lnβharm(1/p) = 1
πp
(∫πp
0
ln sin u
2 du−
∫πp
0
ln cos u
2 du
)
= 1
p
∫p
0
ln tan
(πt
2
)
dt,
while lnβGaussian(1/p) = 1−p
p ln(1 −p) +lnp = 1
p
∫p
0 ln t
1−t dt. Henceg(p) := pf(p) =
∫p
0 lnh(t) dt,
whereh(t) := (1−t) tan(πt/2)
t on(0,1).
First, g(0) = 0and g(1) =
∫1
0 ln tan(πt/2) dt−
∫1
0 ln t
1−t dt= 0because both integrands are
odd undert↦→1−t. Second, differentiating twice yields
g′′(p) = h′(p)
h(p) = π
sin(πp) −1
p − 1
1−p = πp(1−p)−sin(πp)
p(1−p) sin(πp) .
To verify thatψ(p) := sin(πp) −πp(1 −p) >0on(0 ,1), note thatψ is symmetric aboutp= 1/2
with ψ(0) = ψ′(0) = ψ′(1/2) = 0, whileψ′′(p) = 2π−π 2 sin(πp)changes sign exactly once on
(0,1/2)(from positive on(0 ,p0)where sin(πp0) = 2/π to negative on(p0,1/2]). Thusψ′(p)rises
from0to a positive maximum at p0 and decreases back toψ′(1/2) = 0, soψ′(p) >0on(0 ,1/2)
and henceψ(p) >0on all of(0 ,1). Consequentlyg′′(p) <0on(0 ,1): g is strictly concave on
[0,1]withg(0) =g(1) = 0, forcingg(p)>0andf(p) =g(p)/p>0for everyp∈(0,1).
Finally, asα→ 1+ (p→ 1−), f(p) = g(p)/p→g (1) = 0(ratio1), while as α→∞ (p→ 0+),
f(p) = 1
p
∫p
0 lnh(t)dt→lnh(0 +) = ln(π/2)(ratioπ/2).
4 Paley–Seidel Equiangular Frame Separation: Prime Gain vs.
Square-Prime-Power Collapse
Can frames with minimal pairwise coherence—specificallyequiangular framesderived from
symmetric conference matrices—dramatically outperform harmonic tight frames at the critical
countN= 2M−1?
11

--- Page 12 ---
2 4 6 8 100
0.2
0.4
0.6
e−4G/π≈0.3115
1
4 = 0.25
Aspect ratioα=N/M
Stability baseβ(α)
(a) Asymptotic Baseβ(α)
Harmonicβ harm(α)
Gaussianβ Gaussian(α)
2 3 4 5 6 7 8 910−5
10−4
10−3
10−2
10−1
100
8.0×
17.6×
DimensionM(N= 2M−1)
Minimal singular valueω(A)
(b) Finite-MStability (N= 2M−1)
Paley frame (primeq, cert.)
HarmonicA (M,2M−1)
harm
Gaussian median (explor.)
Reference4 −M
Figure 1:Stability hierarchy across random, harmonic, and Paley equiangular frames.
(a) Exact asymptotic basesβharm(α)(Theorem 3.3) andβ Gaussian(α)(Theorem 2.4, [17]); their
ratio exceeds1for every α> 1, equals4 e−4G/π ≈1.2461at α= 2, and approaches1( α→ 1+)
and π/2( α→∞ ). (b) Critical-threshold stabilityω(A)at N = 2M− 1: zero-float certified
prime Paley–Seidel frames atq= 5,13,17( M = 3,7,9; Theorem 4.2) outperform Harmonic tight
frames by≈8.00×at M = 7and >17.6×at M = 9, while Harmonic frames beat exploratory
unit-row Gaussian medians and the asymptotic4−M curve.
Definition 4.1(Paley–Seidel Equiangular Frame).Let q≡ 1 ( mod 4)be an odd prime power,
set M := (q+1)/2(so N = q= 2M−1), and letχ: Fq →{0,+1,−1}be the quadratic character
(χ(0) = 0, χ(u) = +1for u∈QR q, χ(u) = −1for u∈NQR q). Define the symmetricPaley
Seidel matrix Cq ∈{0,±1}q×q by( Cq)x,y := χ(x−y )for x,y∈F q, and its associated Gram
matrix
Gq :=I q + 1√qCq.(16)
Recall that the bordered symmetric conference matrix˜Cq+1 :=
(
01 ⊤
1C q
)
∈{0,±1}(q+1)×(q+1)
satisfies ˜C2
q+1 = qIq+1, so ˜Gq+1 := Iq+1 + q−1/2 ˜Cq+1 is the Gram matrix of the canonical
(q + 1)-vector real Paley conference ETF inRM [19, 16]. Deleting the bordering row and
column leavesGq = Iq + q−1/2Cq. Because Cq1= 0and C2
q = qIq −Jq (where Jq =11 ⊤), the
eigenvalues ofCq are+ √q (multiplicity M− 1),0(multiplicity1, eigenvector1), and −√q
(multiplicity M−1). Hence Gq ⪰0has exact rankM with spectrum{2(M−1) ,1(1),0(M−1) }, and
factors asGq = A(q)
Paley(A(q)
Paley)⊤ for a unit-row equiangular frameA(q)
Paley ∈R q×M (∥ax∥2 = 1,
|ax ·ay|=q −1/2 for allx̸=y, unique up to right orthogonal action).
Theorem 4.2(Paley–Seidel Equiangular Frame Separation).Let q≡ 1 ( mod 4)be an odd
prime power andM= (q+ 1)/2.
(a)Exact Seidel Spectral Bridge:For everyq≡1 (mod 4),
ω
(
A(q)
Paley
)2 = 1 + 1√q min
|S|=M
λmin
(
Cq[S]
)
= 1− 1√q max
|S|=M
λmax
(
Cq[S]
)
,(17)
whereCq[S]is theM×Mprincipal submatrix ofC q indexed byS⊂F q.
(b) Prime Case (q prime): Full Spark and Exhaustive Exact Certifications:Ifq≡ 1
(mod 4)is prime, then ω(A(q)
Paley) >0unconditionally (via Chebotarev’s theorem on prime-
order DFT minors [18, 1]). Moreover, exact zero-float Sylvester–Bareiss certification over
all
(q
M
)
subsets via the index-2 affine subgroupAGL+
1 (Fq) := {x↦→ax+b: a∈QR q, b∈F q}
yields:
12

--- Page 13 ---
•q= 5(M= 3, all10subsets):min |S|=3 λmin(C5[S]) =−2, hence
ω
(
A(5)
Paley
)
=
√
1− 2√
5 = tan
(π
10
)
∈
(324919
106 , 324920
106
)
.
•q = 13( M = 7, all1 ,716subsets via28 AGL+
1 (F13)orbits): attained on S∗
13 =
{0,1,5,8,10,11,12}with factored characteristic polynomial(x3 −x2 −9x+ 1)(x4 + x3 −
11x2 −x+ 18)andλ min ∈(−3.595011,−3.595010), certifying
ω
(
A(13)
Paley
)
∈
(2703
50000, 169
3125
)
= (0.05406,0.05408),
which is≈8.00×(specifically7 .9997×) the floating-point harmonic benchmarkω(A(7,13)
harm ) ≈
0.0067589.
•q = 17( M = 9, all24 ,310subsets via190 AGL+
1 (F17)orbits): attained on S∗
17 =
{0,1,2,4,5,7,11,12,14}withλ min ∈(−4.122354,−4.122353), certifying
ω
(
A(17)
Paley
)
∈
( 27
2000, 169
12500
)
= (0.01350,0.01352),
exceeding the floating-point harmonic benchmarkω(A(9,17)
harm )≈0.0007665by>17.6×.
(c) Square Prime-Power Collapse (q = s2 = p2r, p odd, r≥ 1):Foreverysquare odd
prime powerq=s 2 (necessarilyq≡1 (mod 4)),
ω
(
A(s2)
Paley
)
= 0identically.
Specifically, for any two distinct non-quadratic-residueFs-lines Lα = αFs and Lβ = βFs
in Fs2 (α,β∈NQR s2 , α/β /∈Fs), the classical Paley-graph coclique difference vector [6, 7]
v :=1 L∗α −1L∗
β ∈{−1,0,+1}Fs2 (where L∗
α := Lα \{0}) satisfiesCs2 v = −sv, Gs2 v = 0,
1⊤v = 0, and |supp (v)|= 2s− 2 ≤(s2 + 1)/2 = M. Thus A(s2)
Paley fails full spark and
the real complement property atN = 2M− 1, and the full(s2 + 1)-vector bordered Paley
conference ETF has spark at most2s−2 ≤M (and for alls≥ 5, three distinctNQR lines
yield two linearly independent null vectors supported on3s−3 ≤M + 1vertices, violating
the complement property even atN= 2M).
Proof. Part (a).For any M-subset S⊂F q, ASA⊤
S = Gq[S] = IM + q−1/2Cq[S], whose smallest
eigenvalue equalsσM(AS)2 = 1 + q−1/2λmin(Cq[S]). For the second equality, multiplyingS by
any η∈NQR q negates every quadratic characterχ(η(x−y )) = −χ(x−y ), soCq[ηS] = −Cq[S]
and henceλmin(Cq[ηS]) =−λ max(Cq[S]).
Part (b).When q≡ 1 ( mod 4)is prime, Cq is circulant onZ/qZ, diagonalized by the
discrete Fourier charactersωk(x) :=e2πikx/q (k∈F q) with eigenvalues
ˆCq(k) =
∑
u∈Fq
χ(u)e2πiku/q =χ(k)g(χ) =χ(k) √q,
since the quadratic Gauss sum equalsg(χ) = +√q for q≡ 1 ( mod 4). Therefore the column
space im(Gq) = span{1}⊕E +√q(Cq)coincides with the span of theM = (q+ 1)/2Fourier
columns {ωk : k∈{ 0}∪QR q}. By Chebotarev’s theorem on roots of unity [18], every square
submatrix of theq×q prime DFT matrix is nonsingular; hence everyM×M principal submatrix
Gq[S] =A SA⊤
S is strictly positive definite, provingω(A(q)
Paley)>0.
For explicit certifications:
13

--- Page 14 ---
• At q = 5( QR5 = {1,4}), the10three-subsets split into5inducing P3 (characteristic
polynomial x3 −3x+ 2 = (x− 1)2(x+ 2), λmin = −2) and5inducing P3 (characteristic
polynomial x3 −3x−2 = (x+ 1)2(x−2), λmin = −1). Both factorizations and the bracket√
1−2/
√
5∈ (0.324919,0.324920)are verified in Lean 4 (paley5_charpoly_factorization,
paley5_omega_bounds).
• At q = 13( QR13 = {1,3,4,9,10,12}) and q = 17( QR17 = {1,2,4,8,9,13,15,16}), the
index-2 affine automorphism subgroup AGL+
1 (Fq) = {x↦→ax + b : a∈QR q,b∈F q}
acts by permutations preservingCq, partitioning the
(13
7
)
= 1,716subsets into28orbits
and the
(17
9
)
= 24,310subsets into190orbits. For every orbit representative S, fraction-
free Bareiss determinants verify Sylvester’s criterion thatrhiIM + Cq[S] ≻0(with rhi =
3595011/106 for q = 13and rhi = 4122354/106 for q = 17), while failing at rlo = rhi −
10−6 on S∗
13 and S∗
17. Clearing denominators certifies the rational intervals in Lean 4
(paley13_omega_beats_harmonic_8x,paley17_omega_beats_harmonic_17x).
Part (c).Let q= s2 where s= pr ≥3is an odd prime power. Sinces2 −1 = (s−1)(s+ 1)
and s+ 1is even, every nonzero element t∈F ∗
s satisfies t(s2−1)/2 = ( ts−1)(s+1)/2 = 1, so
F∗
s ⊂QR s2 ! Moreover, Fs2 has( s2 −1)/(s− 1) = s+ 1one-dimensional Fs-lines through0:
(s+ 1)/2lines lie inQR s2 ∪{0}and(s+ 1)/2≥2lines lie inNQR s2 ∪{0}.
Claim (Affine-Line Character Sum):For everyγ∈F s2 \F s,
∑
t∈Fs
χ(γ−t) =−1.(18)
Proof of Claim:Fix γ∈F s2 \F s. Because {1,γ} is anFs-basis ofFs2 , every element ofFs2 \F s
is uniquely written asa(γ−t )with a∈F ∗
s and t∈F s. Since F∗
s ⊂QR s2 , χ(a(γ−t )) =
χ(a)χ(γ−t) =χ(γ−t)! Summingχover all ofF s2 gives
0 =
∑
u∈Fs2
χ(u) =
∑
t∈F∗s
χ(t) +
∑
a∈F∗s
∑
t∈Fs
χ
(
a(γ−t)
)
= (s−1) + (s−1)
∑
t∈Fs
χ(γ−t),
and dividing bys−1̸= 0proves (18).
Now pick any two distinctNQR lines Lα = αFs and Lβ = βFs (α,β∈NQR s2 , α/β /∈Fs; at
least( s+ 1)/2 ≥2such lines exist sinces≥ 3), and setv :=1 L∗α −1L∗
β. Clearly |supp (v)|=
2(s−1) = 2s−2 ≤(s2 + 1)/2 = M (since( s−2)2 ≥1 = ⇒ 4s−4 ≤s 2 + 1, formalized in
Lean 4 assquare_prime_power_support_le_M) and1 ⊤v = 0. For any α∈NQR s2 and any
x∈F s2 , computeSα(x) := ∑
y∈L∗α χ(x−y):
•Ifx= 0:S α(0) = ∑
t∈F∗s χ(−αt) = (s−1)χ(α) =−(s−1).
•Ifx=αu∈L ∗
α (u∈F ∗
s):S α(αu) = ∑
t∈F∗s\{u}χ(α(u−t)) = (s−2)χ(α) =−(s−2).
•Ifx /∈Lα: setγ:=x/α∈F s2 \F s. By (18),
Sα(x) =χ(α)

∑
t∈Fs
χ(γ−t)−χ(γ)

=−
(
−1−χ(x/α)
)
= 1−χ(x)
(sinceχ(α) =−1givesχ(x/α) =−χ(x)).
Evaluating(Cs2 v)(x) =Sα(x)−S β(x)in all four cases yields:
x= 0 :−(s−1)−(−(s−1)) = 0 =−sv(0),
x∈L ∗
α :−(s−2)−
(
1−(−1)
)
=−s=−sv(x),
x∈L ∗
β :
(
1−(−1)
)
−(−(s−2)) = +s=−sv(x),
x /∈Lα ∪Lβ : (1−χ(x))−(1−χ(x)) = 0 =−sv(x),
14

--- Page 15 ---
Table 1:Comparison of critical-threshold stabilityω(A)at N = 2M− 1across frame
families.Prime Paley–Seidel frames (q = 5,13,17) and square prime-power collapses (q =
9,25,49) are zero-float certified via Theorem 4.2. Harmonic values forM≤ 9are exact numerical
SVDs (bounded non-asymptotically by Proposition 3.2); forM = 13,25we report the contiguous-
submatrix upper boundσM(AS∗)(inside Proposition 3.2’s exact brackets[1.75×10−6,3.32×10−5]
and[1 .51×10−12,5.42×10−11]). Empirical unit-row Gaussian medians (M≤ 6) are floating-point
illustrations shown alongside4−M.
M NPaley–Seidelω(A (N)
Paley)Harmonicω(A (M,N)
harm )Gauss. med.4 −M Paley/Harm.
2 3—0.707107 = 1/
√
2(opt.)0.2025 6.25×10 −2 —
3 5 (0.324919,0.324920)(cert.)0.356822 0.0328 1.56×10 −2 0.91×
4 7—0.148053 0.00738 3.91×10 −3 —
5 9 0(q= 3 2, cert.)0.055276 0.00174 9.77×10 −4 0(collapse)
6 11—0.019601 0.000277 2.44×10 −4 —
7 13 (0.05406,0.05408)(cert.)0.006759—6.10×10 −5 8.00×
8 15—0.002290—1.53×10 −5 —
9 17 (0.01350,0.01352)(cert.)0.0007665—3.81×10 −6 17.6×
13 25 0(q= 5 2, cert.)≤8.94×10 −6 (σ13(AS∗ )) —1.49×10 −8 0(collapse)
25 49 0(q= 7 2, cert.)≤1.07×10 −11 (σ25(AS∗ )) —8.88×10 −16 0(collapse)
(verified identically in Lean 4 asnqr_line_eigenvector_cancellation). Hence Cs2 v= −sv,
so Gs2 v= (Is2 + s−1Cs2 )v= 0. Choosing anyM-subset S⊃supp (v)gives Gs2 [S] vS = 0with
vS ̸= 0, provingσM(AS) = 0and ω(A(s2)
Paley) = 0(and spark at most2 s−2 ≤M for bothA(s2)
Paley
and the bordered(s2 + 1)-vector Paley ETF, since paddingv with0at the bordering coordinate
satisfies ˜Cs2+1˜v= −s˜vbecause1 ⊤v= 0). Finally, whens≥ 5, there are(s+ 1)/2 ≥3distinct
NQR lines Lα,Lβ,Lγ, yielding two linearly independent null vectors1L∗α −1L∗
β and1 L∗
β −1L∗γ
supported onU := L∗
α∪L∗
β ∪L∗
γ of size3s−3 ≤(s2 + 3)/2 = M+ 1(since( s−3)2 ≥0); for the
bordered( s2 + 1)-vector (N = 2M) Paley conference ETF, any(M + 1)-subset S⊃U then has
rank at most(M + 1) −2 = M− 1while its complement Sc in {0}∪F s2 has sizeM− 1 <M ,
violating the real complement property even atN= 2M.
Remark 4.3(Explicit Finite-Field Models and Open Odd Prime-Power Regime).In our
zero-float Python verification suite,Fs2 is constructed explicitly asFs[x]/(x2 −d)with( s,d) ∈
{(3,2),(5,2),(7,3)}(eachd∈NQR s). For every elementγ∈F s2 \Fs, (18)is verified exhaustively,
and explicit( −√q)-eigenvectors ofCq supported on4 ≤5,8 ≤13, and12 ≤25coordinates
are certified in exact integer arithmetic. Note that Theorem 4.2 separates prime ordersq≡ 1
(mod 4)from square prime powersq= p2r, leaving non-square odd prime powersq= p2r+1 ≡1
(mod 4)with r≥ 1(the smallest being q = 5 3 = 125, M = 63) as an open intermediate
regime where neither Chebotarev’s theorem on prime-order DFT minors nor theFs-subfield-line
construction applies directly.
5 Baseline Deterministic Bounds, Plücker–Ptolemy Golden-
Ratio Theorem, and Max-Volume Reformulation
Turning to the Balan–Wang Conjecture 20 (universal upper bounds valid foreveryreal matrix
A∈R (2M−1)×M), we record three elementary baseline structural results—the sharpM = 2
optimum, anO(1/M)2D-projection bound (not yet exponential), and a Cauchy–Binet max-
volume reformulation—together with a sharp algebraic-geometric obstruction atM = 3arising
from Grassmannian cluster-algebra relations onGrR(3,5).
15

--- Page 16 ---
Theorem 5.1(Deterministic Bounds, Plücker–Ptolemy Obstruction, and Max-Volume Reduc-
tion).LetM≥2and letA∈R (2M−1)×M have rowsa1,...,a 2M−1 satisfyingmax k∥ak∥2 ≤1.
(a) Exact M = 2Optimum: maxAω(A) = 1√
2 , attained by the Mercedes–Benz frame
ak = (cos(2πk/3),sin(2πk/3))(k= 0,1,2).
(b)Universal 2D-Projection Bound:For everyM≥2,
ω(A)≤
√
2 sin
( π
2(M+ 1)
)
,(19)
which is exact atM= 2(
√
2 sin(π/6) = 1/
√
2).
(c) Grassmannian Plücker–Ptolemy Golden-Ratio Theorem onGrR(3,5):For every
3-dimensional subspace W∈Gr R(3,5)with Plücker coordinates pS(W)( |S| = 3, S⊂
{1,...,5}),
min|S|=3 |pS(W)|
max|S|=3 |pS(W)| ≤ϕ −1 =
√
5−1
2 = 0.6180339887...,(20)
with equality attained by the orthogonal complement of the regular-pentagon framebk =
(cos(kπ/5),sin(kπ/5))(k= 0,...,4).
(d) Max-Volume Completely-Bounded-Minor Reduction:Suppose A has full spark
and let S0 ⊂{1,..., 2M− 1}(|S0|= M) maximize |det (AS0 )|. Define C := ASc
0 A−1
S0 ∈
R(M−1)×M. Then everyk×kminor ofC(1≤k≤M−1) lies in[−1,1], and
ω(A)≤
√
Mmin
P⊂Sc
0,Q⊂S0
1≤|P|=|Q|≤M−1
σmin(CP,Q).(21)
Proof. Parts (a) and (b).Pick any(M−2)-element subsetU⊂{ 1,..., 2M−1}(with U = ∅
when M = 2). The orthogonal complementspan{ai : i∈U} ⊥⊂R M has dimension at least2;
choose a2-dimensional subspace W⊆span{a i : i∈U} ⊥ and letΠ W : RM →W ∼= R2 be the
orthogonal projection ontoW. Consider the remaining(2M− 1) −(M− 2) = M + 1projected
rowswk := ΠWak ∈W(k /∈U), each with∥wk∥2 ≤∥ak∥2 ≤1.
If somewk = 0, pick anyℓ /∈U∪{k}and setS := U∪{k,ℓ} ; thenW∩a ⊥
ℓ contains a unit
vector uorthogonal to allM rows ofAS, soω(A) ≤σM(AS) = 0. Otherwise, theM+ 1nonzero
lines Rwk (k /∈U) partition the semicircle[0,π)into M+ 1angular gaps summing toπ. By the
pigeonhole principle (formalized forM = 2in Lean 4 asmercedes_benz_angle_pigeonhole),
there exist distinctk,ℓ /∈Usuch that the acute angleθ∈ [0,π/2]between lines Rwk and Rwℓ
satisfies θ≤ π
M+1 . LetS := U∪{k,ℓ} and letu∈W be the unit vector making angleπ
2 −θ
2 with
both linesRwk and Rwℓ. Then ai ·u = 0for all i∈U and |ak ·u|= |wk ·u|= ∥wk∥2 sin(θ/2) ≤
sin(θ/2)(and likewise forℓ). Hence
ω(A)2 ≤σ M(AS)2 ≤ ∥ASu∥2
2 = (ak ·u) 2 + (aℓ ·u) 2 ≤2 sin 2(θ/2)≤2 sin 2
( π
2(M+ 1)
)
,
proving (19). AtM = 2, this givesω(A) ≤1/
√
2, which is attained by the Mercedes–Benz frame
(where every2 ×2submatrix has Gram matrix
( 1−1/2
−1/2 1
)
with eigenvalues3/2and1 /2, hence
σ2 = 1/
√
2).
Part (c).If any Plücker coordinatepS(W)vanishes, (20) holds trivially (0≤ϕ−1). Other-
wise, apply Hodge dualityGrR(3,5) ∼= GrR(2,5): choose B∈R 5×2 spanning W⊥, whose2 ×2
minors qij := det[bi,bj](0 ≤i < j≤ 4) satisfy |qSc|= c|pS(W)|for a single constantc >0.
Since allqij ̸= 0, the five rowsb0,...,b 4 ∈R 2 \{0}define five distinct lines through the origin.
16

--- Page 17 ---
After permuting rows and flipping signs of individual rows (which leaves every|qij|unchanged),
we may writebk = rk(cosθk,sinθ k)with rk >0and0 ≤θ0 < θ1 < θ2 < θ3 < θ4 < π, so that
qij =rirj sin(θj −θi)>0for all0≤i<j≤4.
Label the five boundary (adjacent) minorse0 := q01,e1 := q12,e2 := q23,e3 := q34,e4 := q04
and the five diagonal minors in cyclic pentagram order (Figure 2)
D0 :=q02, D 1 :=q13, D 2 :=q24, D 3 :=q03, D 4 :=q14.
The five three-term Grassmann–Plücker (Ptolemy) identities [13] on the five4-subsets of
{0,1,2,3,4}read
DiDi+1 =e iei+2 +ei+1Di+3 (i∈Z/5Z).(22)
Let m:= min({ei}∪{D i}) >0, Mmax := max({ei}∪{D i}), X := Mmax/m, andxi := Di/m∈
(0,X]for i∈Z/ 5Z. Since ej/m≥ 1for every j, dividing (22) by m2 yields the five cyclic
inequalities
1 +xi+3 ≤x ixi+1 (i∈Z/5Z).(23)
Multiplying all five inequalities in(23) yields ∏4
i=0(1 + xi) ≤∏4
i=0 x2
i. Meanwhile, for every
0 <xi ≤X , the monotonicity identityx2
i(1 + X) ≤X 2(1 + xi)holds (equivalently x2
i + x2
iX≤
X2 +X2xi). Multiplying these five inequalities gives
( 4∏
i=0
x2
i
)
(1 +X) 5 ≤X 10
4∏
i=0
(1 +xi)≤X 10
4∏
i=0
x2
i.
Canceling the strictly positive factor∏4
i=0 x2
i >0yields(1 + X)5 ≤(X2)5, hence1 + X≤X 2;
this entire zero-division ordered-domain deduction is formalized in Lean 4 asplucker_ptolemy_
golden_ratio. Therefore X≥ϕ = 1+
√
5
2 , som/Mmax = X−1 ≤ϕ−1. Equality is achieved at
bk = (cos(kπ/5),sin(kπ/5)), wheree i = sin(π/5)andD i = sin(2π/5) =ϕsin(π/5)for alli.
Part (d).By the Jacobi/Cauchy–Binet minor replacement formula [14], for any equal-sized
P⊂S c
0 and Q⊂S 0 (|P| = |Q|= k≥ 1), writing S′ := (S0 \Q) ∪P gives |det (CP,Q)|=
|det (AS′)|/|det (AS0 )|≤ 1by maximality of |det (AS0 )|. Next, for any unit vectorvQ ∈R Q,
extend vQ by zero onS0 \Q to obtain a unit vectorv∈R S0 and setw := A−1
S0 v̸= 0. Then
(AS0 w)i = vi = 0for every i∈S 0 \Q, while( ASc
0 w)i = (Cv)i = (CP,QvQ)i for everyi∈P ,
so ∥AS′w∥2 = ∥CP,QvQ∥2. On the other hand, since every row ofAS0 has norm at most1,
∥AS0 ∥2 ≤∥A S0 ∥F ≤
√
M, whence1 = ∥v∥2 = ∥AS0 w∥2 ≤
√
M∥w∥2, i.e., ∥w∥2 ≥M −1/2.
Therefore
ω(A)≤σ M(AS′)≤ ∥AS′w∥2
∥w∥2
≤
√
M∥CP,QvQ∥2.
Minimizing over all unit vectorsvQ ∈R Q and all equal-sized(P,Q)yields (21).
6 Formal Verification and Zero-Float Computational Audit
All code, formal proofs, test suites, and certificates are archived publicly under the MIT license
at https://github.com/lluiseriksson/phase-retrieval-stability-exponents (release
v1.0.2, continuous integration green on both Lean 4.36.0 and Python 3.12). Table 2 maps each
auxiliary theorem inlean/PhaseRetrievalStabilityCore.lean and each zero-float Python
verification module to the corresponding result in this manuscript.
17

--- Page 18 ---
e0 =q01
e1 =q12
e2 =q23
e3 =q34
e4 =q04
D0
D1D2
D3
D4
0
1
23
4
Plücker–Ptolemy Cycle onGrR(3,5) ∼= GrR(2,5)
Five cyclic identities (i∈Z/5Z):
DiDi+1 =eiei+2 +ei+1Di+3
Normalizing bym= min({e i}∪{D i}):
1 +xi+3 ≤xixi+1 =⇒1 +X≤X 2
Sharp extremal ratio:
max
W∈GrR(3,5)
min|pS(W)|
max|pS(W)| =ϕ−1 =
√
5−1
2
Figure 2:Geometric structure of Theorem 5.1(c) on GrR(3,5).Hodge duality maps
any full-spark3-plane W∈Gr R(3,5)to five ordered lines in R2, whose boundary minorsei
(solid blue) and pentagram diagonal minorsDi (dashed red) satisfy the five cyclic Plücker–
Ptolemy relations (22). The zero-division ordered-domain deduction (formalized in Lean 4
as plucker_ptolemy_golden_ratio) forcesmin|pS|/max|p S|≤ϕ −1, attained by the regular
pentagon.
7 Open Problems for Future Work
Our results reveal three sharp open problems connecting equiangular geometry, Grassmannian
cluster algebras, and complex phase retrieval:
Open Problem 7.1(Asymptotic Stability Exponent of Prime Paley–Seidel Frames).By
Theorem 4.2(b), prime Paley–Seidel frames outperform real harmonic tight frames by≈8.00×at
M = 7( q= 13) and>17.6×at M = 9( q= 17), whereas square prime powersq= s2 collapse
to ω= 0(and odd prime powersq= p2r+1, r≥ 1, remain open). Does the prime subsequence
satisfy an exponential decay limit
βPaley := lim infq→∞
q≡1 (mod 4)prime
ω
(
A(q)
Paley
)2/(q+1) <1,
and if so, doesβPaley strictly exceed the Catalan–Clausen harmonic basee−4G/π ≈0.311535?
Determining max|S|=(q+1)/2 λmax(Cq[S])for large primes q≡ 1 ( mod 4)directly links phase-
retrieval stability to the spectral Ramsey / localization properties of Paley graphs.
Open Problem 7.2(Higher-Dimensional Grassmannian Plücker Ratio and Conjecture 20).
Define the universal Grassmannian Plücker conditioning ratio
ρ(M) := sup
W∈Gr R(M,2M−1)
min|S|=M |pS(W)|
max|S|=M |pS(W)|.
We haveρ(2) = 1(Mercedes–Benz) and, by Theorem 5.1(c),ρ(3) = ϕ−1 = 0.618034 ... . Does
there exist a universal constantc0 ∈(0,1)such that ρ(M) ≤c M
0 for all M≥ 2? Note that
since max|S|=M |det (AS)|≤ 1for every unit-row A∈R (2M−1)×M (Hadamard’s inequality), and
σM(AS) ≤|det (AS)|1/M, provingρ(M) ≤cM2
0 (or combining Plücker relations with the max-
volume reduction(21) to boundmin|P|=|Q|σmin(CP,Q) ≤cM) would yield an algebraic-geometric
proof of Balan–Wang Conjecture 20! Even determining the exact value ofρ(4)on GrR(4,7)is
open.
Open Problem 7.3(Complex4 M− 4and Vinzant4 M− 5Bi-Lipschitz Stability Exponents).
In complex phase retrieval (CM/S1), Conca, Edidin, Hering, and Vinzant [10] proved that
N = 4M− 4generic measurements suffice for injectivity for everyM≥ 2, while Vinzant [20]
18

--- Page 19 ---
Table 2:Summary of standalone Lean 4.36.0 and zero-float Python verification
artifacts.All 21 Lean theorems compile under lean -DwarningAsError=true with zero
sorryAx, zero Classical.choice, zero Lean.ofReduceBool, and zero Lean.trustCompiler
(archived indata/lean_axioms_audit.txt).
Manuscript Result Lean 4.36.0 Auxiliary Theorems (21 total) Zero-Float Python Certification
Theorem 2.4
(Open Problem 21)
min_lt_not_mem,choose_le_two_pow,
choose_2m_le_4pow,two_mul_choose_2m1_eq,
wallis_ratio_algebraic,
entropic_bases_vs_harmonic
Exact rational Gaussian bases
βGaussian(α)atα= 2,3,4(1/4,4/27,
27/256)
Theorem 3.3
(Catalan–Clausen)
harmonic_sandwich_prefactor,
monotone_prod_step,
catalan_beats_gaussian_exact
Rational Taylor/Euler brackets forG,
4G/π, and
e−4G/π ∈(0.31153,0.31154)
Theorem 4.2
(Paley Separation)
square_prime_power_support_le_M,
nqr_line_eigenvector_cancellation,
paley5_charpoly_factorization,
paley5_omega_bounds,
paley13_omega_beats_harmonic_8x,
paley17_omega_beats_harmonic_17x,
paley13_quartic_root_bracket
ExhaustiveAGL +
1 (Fq)
Bareiss–Sylvester forq= 5,13,17(10,
1,716,24,310subsets) + exactF s2
eigenvectors and character sums at
q= 9,25,49
Theorem 5.1
(Plücker–Ptolemy)
mercedes_benz_angle_pigeonhole,
sq_over_one_add_mono,pow5_le_reflect,
cyclic_five_product_sq,
plucker_ptolemy_golden_ratio
Exact rational Golden-Ratio bracket
ϕ−1 ∈(618033/10 6,309017/500000)
constructed an explicit injective11-vector (4M− 5) frame inC4 (motivating Conjecture 19 in
Randomstrasse101[ 5]). While Shmalo [17] already determined the minimalM-subset singular
value exponentωM(A)1/M for complex Gaussian matrices, in the complex setting the true lower
bi-Lipschitz constant ofx↦→|Ax|on CM/S1 is governed by rank-2 Hermitian measurements
rather than reducing directly toωM(A)! What is the exact asymptotic decay exponent of the
complex phase-retrieval lower bi-Lipschitz constant at the critical thresholdsN = 4M− 4and
N= 4M−5for complex Gaussian frames and complex harmonic or Zauner-type ETFs?
Acknowledgments and Transparency Disclosure
This research was conducted by Lluis Eriksson using Google Antigravity autonomous research
assistance for symbolic exploration, literature cross-referencing, Lean 4 proof engineering, AST-
audited Python verification, and manuscript preparation. All proofs, exact certificates, and
Lean 4.36.0 machine-checked lemmas were independently verified via reproducible open-source
continuous integration before publication. The manuscript is released underCC-BY-4.0 and all
accompanying code and formal proofs under theMITlicense.
References
[1] Boris Alexeev, Jameson Cahill, and Dustin G. Mixon. Full spark frames.Journal of Fourier
Analysis and Applications, 18(6):1167–1194, 2012.
[2] Radu Balan, Pete Casazza, and Dan Edidin. On signal reconstruction without phase.
Applied and Computational Harmonic Analysis, 20(3):345–356, 2006.
[3] Radu Balan and Yang Wang. Invertibility and robustness of phaseless reconstruction.
Applied and Computational Harmonic Analysis, 38(3):469–488, 2015.
19

--- Page 20 ---
[4] Afonso S. Bandeira, Jameson Cahill, Dustin G. Mixon, and Aaron A. Nelson. Saving phase:
Injectivity and stability for phase retrieval.Applied and Computational Harmonic Analysis,
37(1):106–125, 2014.
[5] Afonso S. Bandeira, Daniil Dmitriev, Kevin Lucca, Petar Nizić-Nikolac, and Almut Rödder.
Randomstrasse101: Open problems of 2025. arXiv preprint arXiv:2603.29571 [math.PR],
Department of Mathematics, ETH Zürich, March 2026. Blog archive athttps://randomst
rasse101.math.ethz.ch; includes the Balan–Wang conjecture (Conjecture 20), Gaussian
stability exponent (Open Problem 21), and complex phase retrieval (Conjecture 19).
[6] Aart Blokhuis. On subsets ofGF(q2)with square differences.Indagationes Mathematicae
(Proceedings), 87(4):369–372, 1984.
[7] Andries E. Brouwer and Willem H. Haemers.Spectra of Graphs. Springer, New York, 2012.
[8] Jameson Cahill, Peter G. Casazza, and Ingrid Daubechies. Phase retrieval in infinite-
dimensional hilbert spaces.Transactions of the American Mathematical Society, Series B,
3(3):63–76, 2016.
[9] Emmanuel J. Candès, Thomas Strohmer, and Vladislav Voroninski. Phaselift: Exact and
stable signal recovery from magnitude measurements via convex programming.Communi-
cations on Pure and Applied Mathematics, 66(8):1241–1274, 2013.
[10] Aldo Conca, Dan Edidin, Milena Hering, and Cynthia Vinzant. An algebraic characterization
of injectivity in phase retrieval.Applied and Computational Harmonic Analysis, 38(2):346–
356, 2015.
[11] Alan Edelman. Eigenvalues and condition numbers of random matrices.SIAM Journal on
Matrix Analysis and Applications, 9(4):543–560, 1988.
[12] Yonina C. Eldar and Shahar Mendelson. Phase retrieval: Stability and recovery guarantees.
Applied and Computational Harmonic Analysis, 36(3):473–494, 2014.
[13] Sergey Fomin and Andrei Zelevinsky. Cluster algebras I: Foundations.Journal of the
American Mathematical Society, 15(2):497–529, 2002.
[14] Sergei A. Goreinov, Eugene E. Tyrtyshnikov, and Nickolai L. Zamarashkin. A theory of
pseudoskeleton approximations.Linear Algebra and its Applications, 261(1–3):1–21, 1997.
[15] Christian E. Häggblom. Gaussian critical-threshold instability in real phase retrieval. arXiv
preprint arXiv:2609.28198 [math.PR], September 2026.
[16] Joseph M. Renes. Equiangular tight frames from Paley tournaments.Linear Algebra and
its Applications, 426(2–3):497–501, 2007.
[17] Yitzchak Shmalo. Extreme least singular values of Gaussian row submatrices and a phase
retrieval stability problem. arXiv preprint arXiv:2607.06249 [math.PR], July 2026.
[18] Peter Stevenhagen and Hendrik W. Lenstra. Chebotarëv and his density theorem.The
Mathematical Intelligencer, 18(2):26–37, 1996.
[19] Thomas Strohmer and Robert W. Heath Jr. Grassmannian frames with applications to
coding and communication.Applied and Computational Harmonic Analysis, 14(3):257–275,
2003.
[20] Cynthia Vinzant. A small frame and a certificate of its injectivity. InProceedings of the
2015 International Conference on Sampling Theory and Applications (SampTA), pages
197–200, 2015.
20

--- Page 21 ---
[21] Xiufan Yang, Shu Wen, and Yitzchak Shmalo. Extreme least singular values of random row
submatrices with bounded-density subgaussian entries. arXiv preprint arXiv:2608.07410
[math.PR], August 2026.
21
