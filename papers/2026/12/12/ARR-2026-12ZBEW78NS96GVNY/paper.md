# Bosonic-vs-Classical Coincidence Advantage, the Exact Real-vs-Complex Phase Transition at n = 3, Quantitative Torus Log-Sobolev Stability, and the Universal Boson-Fermion Van der Waerden Exponent Chasm

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-12ZBEW78NS96GVNY` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/bosonic-coincidence-chasm (`v1.0.0`)  
**Canonical PDF SHA-256:** `833bd936378f653be8c71299f0e59dc00dbb86127532a9bf26bf09d85e467cc3`

## Abstract

When n single indistinguishable bosons enter an n-mode linear optical interferometer U in U(n), their no-collision coincidence probability is |per(U)|^2, whereas distinguishable particles produce the classical permanent per(|U|^{o2}) of the unistochastic matrix B = |U|^{o2}. We introduce and analyze the Bosonic-vs-Classical Coincidence Advantage ratio R(U) := |per(U)|^2 / per(|U|^{o2}) and its extremal constants B_R(n) := sup_{O in O(n)} R(O) and B_C(n) := sup_{U in U(n)} R(U), contrasted against the fermionic van der Waerden ceiling sup_{U in U(n)} |det(U)|^2 / per(|U|^{o2}) = n^n/n! ~ e^n / sqrt(2 pi n). We establish five main results: (1) At n = 3, every U in U(3) satisfies the exact identity |per(U)|^2 = 1 + 6 per(B) - 2 ||B||_F^2, and a universal cubic stability inequality on the Birkhoff polytope B_3 proves B_C(3) = 3/2, uniquely attained by the 3-point DFT F_3 (maximal Jarlskog CP-violation invariant |J| = 1/(6 sqrt(3))). (2) Over the real orthogonal group O(3), a 5-square plus 69-positive-monomial integer sum-of-squares proof on the ordered quaternion simplex proves B_R(3) = 1 < 3/2 = B_C(3), with equality if and only if O is a signed permutation matrix; hence observing 3-photon bosonic coincidence enhancement P_bos(1,1,1) > P_dist(1,1,1) unconditionally certifies genuine complex phase (J(U) != 0) with zero tomography. (3) For complex Householder interferometers U_n(theta) = I_n - (1 - e^{i theta}) J_n / n, a rigorous Laguerre-integral limit yields lim_{n->inf} R(U_n(theta)) = e^{2(1 - cos theta)} / (5 - 4 cos theta) (peaking at e^4/9 ~ 6.0665), alongside exact zero-float rational witnesses including R(O_4) = 8/3, the Gaussian-rational n = 5 complex separator R(U_5(arccos(-4/5))) = 928560265/312341497 ~ 2.9729 > 8/3, R(F_3^{o2}) = 10125/896, and Sylvester H_16 giving R(H_16/4) = 123109376/1002375 ~ 122.8177 (R^{1/16} > 1.3507). (4) Combining Glynn's complex-torus identity, the Weissler-Ledoux S^1 logarithmic Sobolev inequality, Herbst sub-Gaussian concentration, and a sharp exact sixth-moment cubic deficit 1 - E[sqrt(Y)] >= kappa_* Var(Y) (kappa_* = (2 - sqrt(3))/4 ~ 0.0669873; rational certificate 7/108), we prove a universal quantitative Marcus-Newman stability theorem |per(U)| <= (1 + n delta_tilde / (1 - delta_tilde)) exp(-n delta_tilde^2 / 2) for delta_tilde = kappa_* (1 - ||B||_F^2 / n), yielding an unconditional exponential improvement over Marcus-Newman for every real and complex Hadamard matrix (asymptotically (0.99355)^n n^{n/2}). (5) Pairing this bound with Gurvits's Bethe-Schrijver inequality per(B) >= exp(-n + ||B||_F^2 / 2) and Fekete supermultiplicativity establishes the Universal Boson-Fermion Van der Waerden Exponent Chasm: 0.300668 < (1/16) ln(123109376/1002375) <= gamma_R <= gamma_C <= 1 - kappa_*^2 ~ 0.995513 < 1 = gamma_ferm. Eighteen standalone theorems are formally verified in Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Lean.ofReduceBool; CI run #46927771329), paired with an AST-pure zero-float Python suite (5/5 pytest, master_sha256 90703d6b074394ad83debfe4d5215c6709aa7326bde74c681813a0365fd8a745). Repository: https://github.com/lluiseriksson/bosonic-coincidence-chasm (v1.0.0).

## Full Extracted Text

--- Page 1 ---
Bosonic-vs-Classical Coincidence Advantage, the
Exact Real-vs-Complex Phase Transition atn= 3,
Quantitative Torus Log-Sobolev Stability, and the
Universal Boson–Fermion Van der Waerden
Exponent Chasm
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
Whennnon-interacting particles enter distinct input ports of ann-mode linear-optical in-
terferometerU∈U(n)and are detected in single-particle coincidence (one particle per output
mode), the coincidence probability equals|per(U)|2 for indistinguishable bosons,per(|U|◦2)
for classically distinguishable particles, and|det(U)|2 = 1for indistinguishable fermions. We
introduce and analyze thebosonic-to-classical coincidence advantage ratio
R(U) := |per(U)|2
per(|U|◦2), B R(n) := sup
O∈O(n)
R(O), B C(n) := sup
U∈U(n)
R(U),
contrasting it with the fermionic ratioRferm(U) = 1/per(|U|◦2)≤n n/n!∼e n/
√
2πn, which
saturates the van der Waerden theorem (Egorychev–Falikman) at every complex Hadamard
matrix with asymptotic exponentγferm = 1.
We establish five structural theorems spanning linear optics, matrix permanents, quater-
nion geometry, and high-dimensional Riemannian concentration:
1.Exactn= 3Unitary Permanent Law and Birkhoff Cubic Stability (B C(3) =
3
2 ).EveryU∈U(3)with unistochastic matrixB=|U| ◦2 satisfies the exact phase-
independent identity|per(U)|2 = 1 + 6 per(B)−2∥B∥2
F. On the entire3×3Birkhoff
polytopeB3, we prove the cubic norm bound|per(∆)|≤
√
2
9 ∥∆∥3
F for zero-row/column-
sum matrices∆ =B− 1
3 J3, yielding4∥B∥2
F −2−9 per(B)≥ 1
2 ∥B− 1
3 J3∥2
F and hence
BC(3) = 3
2 , uniquely attained (up to permutation and diagonal phase equivalence) by
the3-point Fourier transformF3 (maximal Jarlskog CP-violation invariant|J|= 1
6
√
3 ).
2.Exact Real-vs-Complex Phase Transition atn= 3(B R(3) = 1< 3
2 =B C(3)).
ParametrizingSO(3)by unit quaternions(w,x,y,z)with(a,b,c,d) = (w 2,x2,y2,z2),
weproveper(O) =e 3
1−8e1e2+48e3 andcertifyper(O ◦2)−(per(O))2 = 8Phom(a,b,c,d)≥
0via an explicit five-square integer sum-of-squares decomposition with69strictly pos-
itive remainder monomials on the ordered simplex, provingBR(3) = 1with equality
if and only ifO∈O(3)is a signed permutation matrix. Consequently, observing
Pbos(1,1,1)> P dist(1,1,1)in any3-mode interferometer is an unconditional experi-
mental witness of genuine complex phase / non-vanishing Jarlskog invariantJ(U)̸= 0.
3.Complex Householder–Laguerre Law and Finite-nBenchmarks.ForU n(θ) =
In−(1−eiθ) 1
nJn, anexactintegralrepresentationyieldslim n→∞R(Un(θ)) =e2(1−cosθ) /(5−
4 cosθ)(peaking ate 4/9≈6.0665forθ=π). Exact finite-nevaluations include
R(O4) = 8
3 , an exact Gaussian-rationaln= 5witnessR(U 5(arccos(−4
5 ))) = 928560265
312341497 ≈
2.9729> 8
3 ,R(O 6) = 7569
1553 ≈4.8738,R(F ⊗2
3 ) = 10125
896 ≈11.3002, and Sylvester
HadamardR(H 16/4) = 123109376
1002375 ≈122.8177.
1
AIRR.SCIENCE  ·  ARR-2026-12ZBEW78NS96GVNY v1  [Mathematics]  2 Dec 2026

--- Page 2 ---
4.Quantitative Torus Log-Sobolev Marcus–Newman Stability and Hadamard
PermanentBound.CombiningGlynn’scomplex-torusrepresentationonT n, aderivative-
free global geodesic Lipschitz constantL= 1/√n, the Weissler–LedouxS1 logarithmic
Sobolev inequality (ρ= 1), and an exact sixth-moment cubic certificate (κ= 7
108 ,
optimalκ ∗= 2−
√
3
4 ), we prove for everyU∈U(n)withτ=∥B∥ 2
F/nthat
|per(U)|≤
(
1 + nδ
1−δ
)
exp
(
−nδ2
2
)
, δ:=κ ∗(1−τ).
Inparticular, everyn×nrealorcomplexHadamardmatrixH n satisfiesanunconditional
exponential improvement over Marcus–Newman:|per(Hn)|≤(1 +O(n)) exp(− 1
2 (1−√π/2)2n+O(1))n n/2 ≈(0.99355) nnn/2.
5.Universal Boson–Fermion Van der Waerden Exponent Chasm.By direct-sum
supermultiplicativityandFekete’slemma, theasymptoticexponentsγ R := limn→∞1
n lnBR(n)
andγC := limn→∞1
n lnBC(n)exist. Pairing Theorem 4 with Gurvits’s Bethe–Schrijver
permanental lower boundper(B)≥ ∏
i,j(1−Bij)1−Bij ≥exp(−n+ 1
2 ∥B∥2
F)establishes
the unconditional strict chasm
0.300668< 1
16 ln
(123109376
1002375
)
≤γR ≤γC ≤1−κ2
∗= 1−7−4
√
3
16 ≈0.995513<1 =γ ferm,
completing a three-tier coincidence hierarchy separating typical Haar bosons ((e/4)n),
classical particles (1), extremal bosons ([1.3507 n,e(1−κ2
∗)n]), and extremal fermions
(en/
√
2πn).
Eighteen core algebraic, SOS, moment, and rational-certificate theorems are formally ver-
ified in standalone Lean 4.36.0 (zerosorry, zero warnings, zeroClassical.choice, zero
Lean.ofReduceBool), accompanied by an AST-audited zero-float Python verification suite.
1 Introduction and Main Results
In multiparticle linear-optical interferometry [1, 15, 14], ann-mode passive interferometer is
specified by a unitary matrixU∈U(n). Whennsingle particles enter thendistinct input
ports(1,...,n), the probability of observing the collision-free single-particle coincidence outcome
⃗ s= (1,1,...,1)depends dramatically on quantum exchange statistics:
Pbos(1n;U) =|per(U)| 2, P dist(1n;U) = per(|U|◦2), P ferm(1n;U) =|det(U)| 2 = 1,(1)
whereB:=|U| ◦2 denotes the entrywise modulus-squared (unistochastic) matrixBij =|Uij|2. By
the landmark resolution of the van der Waerden conjecture by Egorychev [4] and Falikman [5],
every doubly stochastic matrixB∈Bn satisfiesper(B)≥n!/n n, with unique equality at the flat
matrix 1
nJn. Consequently, the fermionic-to-classical coincidence enhancement ratio satisfies
Rferm(U) := Pferm(1n;U)
Pdist(1n;U) = 1
per(|U|◦2) ≤nn
n! = en
√
2πn
(
1 +o(1)
)
,(2)
and attains the exact ceilingnn/n!at every complex Hadamard matrixU= 1√nHn (for in-
stance, the discrete Fourier transformFn), yielding the fermionic asymptotic growth rateγferm :=
limn→∞1
n ln supU∈U(n) Rferm(U) = 1.
In sharp contrast, bosonic bunching (exemplified by the Hong–Ou–Mandel effect atn= 2,
whereP bos(1,1;H 2/
√
2) = 0< 1
2 =Pdist(1,1;H 2/
√
2)) suggests heuristically that bosons should
prefer bunched outcomes and suppress coincidences. Indeed, for a typical Haar-random unitary
U∼Haar(U(n)), Schur’s lemma onSym n(Cn)gives
EU∼Haar
[
|per(U)|2
]
=
(
2n−1
n
)−1
∼√πn4 −n ≪
√
2πne−n ≤per(|U|◦2),
2

--- Page 3 ---
so generic interferometers suffer exponential bosonic coincidence suppression at rate(e/4)n ≈
(0.6796)n. Yet, just as Shchesnovich’s generalized bunching conjecture was recently shown to
fail for subset bunching via structured interferometers [13], single-event bosonicanti-bunching—
wherePbos(1n;U)>P dist(1n;U)—occurs abundantly forn≥3: already for the3-point DFTF 3,
|per(F3)|2 = 1
3 > 2
9 = per(|F3|◦2), giving a50%quantum coincidence enhancementR(F3) = 3
2 .
This motivates the systematic study of thebosonic-to-classical coincidence advantage:
R(U) := |per(U)|2
per(|U|◦2), B R(n) := sup
O∈O(n)
R(O), B C(n) := sup
U∈U(n)
R(U).(3)
BytheMarcus–Newmaninequality|per(U)|≤1[11]andthevanderWaerdenboundper(|U| ◦2)≥
n!/nn, everyU∈U(n)trivially obeysR(U)≤n n/n!≤e n. Furthermore, since both permanents
factor across block direct sums,R(U⊕V) =R(U)R(V), the sequencesB R(n)andB C(n)are
supermultiplicative. Fekete’s lemma therefore guarantees the existence of the asymptotic bosonic
exponents
γR := limn→∞
1
nlnBR(n), γ C := limn→∞
1
nlnBC(n),0≤γ R ≤γC ≤1 =γ ferm.
Fundamental Questions.This paper resolves three fundamental questions aboutB R(n),
BC(n),γ R, andγC:
1.Exact low-dimensional values and real-vs-complex phase transition:Forn= 2, everyU∈
U(2)satisfiesR(U)≤1. What are the exact constantsB R(3)andB C(3), and do real
orthogonal interferometers differ from complex unitary ones?
2.Quantitative stability of Marcus–Newman for delocalized unitaries:Can|per(U)|remain
close to1whenUis delocalized (in particular, whenU=H n/√nis a real or complex
Hadamard matrix)?
3.Boson–Fermion van der Waerden chasm:Isγ C <1 =γ ferm strictly, or can structured
bosonic interferometers asymptotically match the fermionic van der Waerden growth rate
en?
Our five main theorems answer all three questions unconditionally:
•Atn= 3, an exactreal-vs-complex phase transitionoccurs:B R(3) = 1< 3
2 =BC(3)(The-
orems 2.3 and 3.1). Real3-mode interferometers canneverbeat classical distinguishability
in single-photon coincidence, whereas complex interferometers reach3
2 uniquely at the3-
point Fourier transformF3 (maximal Jarlskog CP violation [8]).
•For generaln, the complex Householder familyU n(θ)obeys an exact Laguerre-integral
law (Theorem 4.1), exhibiting a second real-vs-complex separation atn= 5via an exact
Gaussian-rational witness, while Sylvester HadamardH16/4provesγ R ≥ 1
16 ln(123109376
1002375 )>
0.300668(Proposition 4.2).
•Using Glynn’s torus representation [6], a derivative-free global geodesic Lipschitz bound
onT n, the Weissler–LedouxS1 logarithmic Sobolev inequality [17, 10], and an exact cu-
bic sixth-moment certificate, we establish a universal exponential Marcus–Newman sta-
bility bound (Theorem 5.2) and deduce an unconditional exponential improvement over
|per(Hn)|≤n n/2 for every real and complex Hadamard matrix (Corollary 5.3).
•Pairing Theorem 5.2 with Gurvits’s Bethe–Schrijver permanental lower bound [7] closes the
Universal Boson–Fermion Van der Waerden Exponent Chasm:γC ≤1−κ 2
∗≈0.995513<
1 =γferm (Theorem 6.1).
3

--- Page 4 ---
Notation and Elementaryn= 2Baseline.Throughout,∥A∥ 2
F = ∑
i,j |Aij|2 denotes the
squared Frobenius norm,Jn is then×nall-ones matrix,B n is the Birkhoff polytope ofn×n
doubly stochastic matrices,Un ={|U|◦2 :U∈U(n)}is the set of unistochastic matrices, and
On ={O ◦2 :O∈O(n)}is the set of orthostochastic matrices [3]. Note thatR(U)is invariant
underU↦→D 1P1UP2D2 for any permutation matricesP1,P2 and diagonal unitary matrices
D1,D2. Forn= 2, anyU∈U(2)is equivalent to
(
c s
−s c
)
withc,s∈R,c 2 +s2 = 1, whence
per(U) =c 2 −s2 andper(|U|◦2) =c4 +s4, so
per(|U|◦2)−|per(U)| 2 = (c4 +s4)−(c 2 −s2)2 = 2c2s2 ≥0,
givingB R(2) =B C(2) = 1, with equality if and only ifUis monomial (a phased permutation
matrix).
2 Exactn= 3Unitary Permanent Law and Birkhoff Cubic Sta-
bility
We begin by showing that in dimensionn= 3, the bosonic coincidence probability|per(U)|2 is
completely determined by the doubly stochastic modulus matrixB=|U|◦2 without any residual
phase freedom.
Theorem 2.1(Exactn= 3Unitary Permanent Law).For everyU∈U(3)with unistochastic
matrixB=|U| ◦2 ∈U3,
|per(U)|2 = 1 + 6 per(B)−2∥B∥2
F.(4)
Proof.Multiplying the first row ofUby a global phase does not alter|per(U)|2 orB, so we may
assume without loss of generality thatdet(U) = 1, i.e.,U∈SU(3). Write the six permutation
productst σ := ∏3
i=1 Ui,σ(i) into the even sumP:= ∑
σ∈A3 tσ and odd sumM:= ∑
τ∈S3\A3 tτ.
Thenper(U) =P+Manddet(U) =P−M= 1. By the complex polarization identity
|P+M| 2 −|P−M| 2 = 4 Re(PM), we obtain
|per(U)|2 = 1 + 4
∑
σ∈A3
∑
τ∈S3\A3
Re(tσtτ).(5)
Crucially, inS3, every odd permutation is a transposition, so for every pair(σ,τ)∈A3 ×(S3 \A3)
the ratioσ −1τis odd and therefore a transposition. Thusσandτagree on a unique index
(r,s)∈{1,2,3} 2 (withs=σ(r) =τ(r)) and disagree on the complementary2×2submatrix
indexed by{r′,r′′}×{s′,s′′}. Conversely, each of the9entries(r,s)corresponds to a unique pair
(σ,τ)∈A 3 ×(S3 \A3)sharing(r,s). For that pair,
tσtτ =|Urs|2 Ur′s′Ur′′s′′Ur′s′′Ur′′s′.
SinceU∈SU(3), thecofactoridentityyields|U r′s′Ur′′s′′−Ur′s′′Ur′′s′|2 =|Urs|2 =Brs. Expanding
the left-hand side gives
2 Re
(
Ur′s′Ur′′s′′Ur′s′′Ur′′s′
)
=Br′s′Br′′s′′+Br′s′′Br′′s′−Brs = per(B(r,s))−B rs,
whereB (r,s) is the2×2minor ofBdeleting rowrand columns. Multiplying byB rs and
summing over all9entries(r,s)in (5) yields
|per(U)|2 = 1 + 2
3∑
r,s=1
Brsper(B(r,s))−2
3∑
r,s=1
B2
rs = 1 + 6 per(B)−2∥B∥2
F,
since ∑3
r,s=1 Brsper(B(r,s)) = 3 per(B)by Laplace expansion of the permanent along each of the
three rows.
4

--- Page 5 ---
We next prove an exact cubic permanent inequality for3×3zero-row/column-sum matrices,
which simultaneously yieldsBC(3) = 3
2 and a quantitative stability margin across the entire
Birkhoff polytopeB3.
Lemma 2.2(Sharp Zero-Sum Cubic Permanent Inequality).For every real3×3matrix∆
whose row sums and column sums all vanish,
|per(∆)|≤
√
2
9 ∥∆∥3
F,(6)
with equality attained at∆ =I3 −1
3 J3 (where∥∆∥F =
√
2andper(∆) = 4
9 ).
Proof.LetQ∈R 2×3 be the row-orthonormal matrix whose rows span1⊥⊂R 3:
Q:=
( 1√
2 −1√
2 0
1√
6
1√
6 −2√
6
)
, QQ T =I2, Q TQ=I 3 −1
3J3.
Since∆1= ∆ T1= 0, we have∆ =Q TMQfor the unique2×2matrixM=Q∆Q T =
(
p q
r s
)
,
and Frobenius norms agree:∥∆∥2
F =∥M∥2
F =p2 +q2 +r2 +s2. Direct polynomial expansion of
per(QTMQ)gives
9 per(∆) =s3 −3r2s+ 3s(p2 −q2) + 6pqr.
Introducing the two complex coordinatesα:=s+irandβ:=p+iq(so that|α| 2 +|β|2 =∥∆∥2
F),
we recognize the exact complex identity
9 per(∆) = Re
(
α3 + 3αβ2
)
.(7)
Leta:=|α|≥0andb:=|β|≥0, soa 2 +b2 =∥∆∥2
F. By the triangle inequality,
9|per(∆)|≤|α| 3 + 3|α||β|2 =a(a2 + 3b2).
Squaring and invoking the exact polynomial identity
2(a2 +b2)3 −a2(a2 + 3b2)2 = (b2 −a2)2(2b2 +a2)≥0,(8)
we obtain81|per(∆)|2 ≤2(a2 +b2)3 = 2∥∆∥6
F. Taking square roots gives (6).
Theorem 2.3(Universal Birkhoff Cubic Stability andBC(3) = 3
2 ).Every3×3doubly stochastic
matrixB∈B 3 satisfies
4∥B∥2
F −2−9 per(B)≥ 1
2
B− 1
3J3

2
F
≥0.(9)
Consequently, everyU∈U(3)withB=|U| ◦2 satisfies
R(U) = |per(U)|2
per(|U|◦2) ≤3
2 −∥B− 1
3 J3∥2
F
4 per(B) ≤3
2,(10)
henceB C(3) = 3
2 , with equality if and only ifB= 1
3 J3 (equivalently,Uis permutation- and
diagonal-phase-equivalent to the3-point Fourier transformF 3, which uniquely maximizes the
Jarlskog CP-violation invariant|J(U)|= 1
6
√
3 ).
5

--- Page 6 ---
Proof.WriteB= 1
3 J3 + ∆, where∆1= ∆ T1= 0. Since⟨J 3,∆⟩= 0and∥J 3∥2
F = 9, we have
∥B∥2
F = 1 +∥∆∥2
F. Because every entryBij ∈[0,1]and each row sums to1, ∑3
j=1 B2
ij ≤1, so
∥B∥2
F ≤3and hence∥∆∥ 2
F ≤2(equivalently,
√
2∥∆∥F ≤2). Expandingper( 1
3 J3 + ∆)in powers
of∆: the degree-0term isper( 1
3 J3) = 2
9 ; the degree-1term vanishes since∆has zero row sums;
for the degree-2term, each entry∆ij pairs with∑
k̸=i,l̸=j ∆kl = ∆ij (by zero row/column sums),
yielding 1
3 ·1
2
∑
i,j ∆2
ij = 1
6 ∥∆∥2
F; and the degree-3term isper(∆). Thus
per(B) = 2
9 + 1
6∥∆∥2
F + per(∆).(11)
Substituting∥B∥2
F = 1 +∥∆∥2
F and (11) into4∥B∥2
F −2−9 per(B)and applying Lemma 2.2
together with
√
2∥∆∥F ≤2gives
4∥B∥2
F−2−9 per(B) = 5
2∥∆∥2
F−9 per(∆)≥ 5
2∥∆∥2
F−
√
2∥∆∥3
F =∥∆∥2
F
(5
2 −
√
2∥∆∥F
)
≥1
2∥∆∥2
F.
This proves (9). ForU∈U(3), Theorem 2.1 yields
3
2 −R(U) = 3
2 −
(
6− 2∥B∥2
F −1
per(B)
)
= 4∥B∥2
F −2−9 per(B)
2 per(B) ≥ ∥∆∥2
F
4 per(B) ≥0.
Equality forces∥∆∥F = 0, i.e.,B= 1
3 J3, meaningUis a flat3×3complex Hadamard ma-
trix. By the classical uniqueness of order-3complex Hadamard matrices [3], every such ma-
trix is permutation- and diagonal-phase-equivalent toF3 = 1√
3 (ωjk)0≤j,k≤2 (ω=e 2πi/3), which
attains|per(F 3)|2 = 1
3 ,per(|F 3|◦2) = 2
9 ,R(F 3) = 3
2 , and the global maximum|J(F 3)|=
|Im(F00F11F01F10)|= 1
6
√
3 of the Jarlskog invariant [8].
3 Exact Real-vs-Complex Phase Transition atn= 3via Quater-
nion SOS
Over the real orthogonal groupO(3), the flat matrix1
3 J3 does not belong to the orthostochastic
bodyO3 (no real3×3Hadamard matrix exists). Remarkably, this geometric obstruction does
not merely reduce the maximum below3
2 : it destroys bosonic coincidence advantage completely.
Theorem 3.1(Exact Real-vs-Complex Phase Transition and Octahedral Rigidity).Every real
orthogonal matrixO∈O(3)satisfies
(per(O))2 ≤per(O ◦2),(12)
with equality if and only ifOis a signed permutation matrix (one of the48elements of the signed
symmetric groupB3 ⊂O(3)). In particular,
BR(3) = 1< 3
2 =BC(3).
Proof.Multiplying the first row ofOby−1if necessary preserves both(per(O)) 2 andper(O ◦2),
so we may assumeO∈SO(3). By Euler–Rodrigues’s theorem, everyO∈SO(3)is represented
by a unit quaternion(w,x,y,z)∈S 3 (w2 +x2 +y2 +z2 = 1) via
O(w,x,y,z) =


w2 +x2 −y2 −z2 2(xy−wz) 2(xz+wy)
2(xy+wz)w 2 −x2 +y2 −z2 2(yz−wx)
2(xz−wy) 2(yz+wx)w 2 −x2 −y2 +z2

.(13)
Note that negatingwsendsO↦→O T, while negating any two of(x,y,z)conjugatesOby a
diagonal sign matrix; both actions leaveper(O)andper(O ◦2)invariant. Setting(a,b,c,d) :=
6

--- Page 7 ---
(w2,x2,y2,z2)∈R 4
≥0 with elementary symmetric polynomialse1 =a+b+c+d,e 2 = ∑
i<j aiaj,
e3 = ∑
i<j<k aiajak, ande4 =abcd, exact homogeneous polynomial expansion (verified symboli-
cally and in Lean 4.36.0) yields
per(O(w,x,y,z)) =e 3
1 −8e1e2 + 48e3,(14)
per(O(w,x,y,z) ◦2)−(per(O(w,x,y,z))) 2 = 8Phom(a,b,c,d),(15)
where
Phom(a,b,c,d) :=e 4
1e2 −14e3
1e3 −4e2
1e2
2 + 32e2
1e4 + 80e1e2e3 −240e2
3.(16)
SinceP hom is totally symmetric in(a,b,c,d), we may order the non-negative variables asa≥
b≥c≥d≥0and introduce non-negative simplex increments(x,y,z,w)∈R 4
≥0 via
d=x, c=x+y, b=x+y+z, a=x+y+z+w.
Expanding2P hom(x+y+z+w,x+y+z,x+y,x)produces77monomials, of which72carry
strictlypositiveintegercoefficientsandonly5arenegative(namely−24x 2w4,−27xyw4,−6xzw4,
−3y2w4, and−4xz2w3 inPhom). Absorbingall5negativetermsintofiveexplicitweightedsquares
yields the exact integer identity
2Phom(x+y+z+w, x+y+z, x+y, x) = 6xw 3(w−4x) 2 +yw3(w−3y) 2 + 3yw3(w−9x) 2
+ 2zw3(w−3x) 2 + 2z2w2(w−2x) 2 +R(x,y,z,w),
(17)
whereR(x,y,z,w)is a sum of69monomials in(x,y,z,w)withstrictly positiveinteger coef-
ficients (completely listed and kernel-verified inBosonicCoincidenceChasmCore.lean). Since
x,y,z,w≥0, every term on the right-hand side of (17) is non-negative, provingPhom ≥0and
hence (12).
For the equality characterization, supposePhom = 0withx,y,z,w≥0ande 1 = 4x+ 3y+
2z+w= 1. Then every summand ofR(x,y,z,w)must vanish. In particular,Rcontains the
four positive monomials
42y6,8z 2w4,128xz 5,192x 3w3,
which immediately forcey= 0andzw=xz=xw= 0. Therefore at most one of{x,z,w}is
nonzero, leaving precisely three normalized orbits for the sorted squared quaternion(a,b,c,d):
1.(x,y,z,w) = (0,0,0,1) =⇒(a,b,c,d) = (1,0,0,0)(4rotations inSO(3): signed identi-
ties);
2.(x,y,z,w) = (0,0, 1
2 ,0) =⇒(a,b,c,d) = ( 1
2 ,1
2 ,0,0)(12rotations inSO(3): signed trans-
positions);
3.(x,y,z,w) = ( 1
4 ,0,0,0) =⇒(a,b,c,d) = ( 1
4 ,1
4 ,1
4 ,1
4 )(8rotations inSO(3): signed3-
cycles).
These4 + 12 + 8 = 24rotations constitute precisely the octahedral subgroupO⊂SO(3)of
signed permutation matrices of determinant+1; restoring the row-sign flip gives all48signed
permutation matrices inO(3).
Corollary 3.2(Exact3-Boson Witness of Nonzero Jarlskog Invariant / Complex Phase).Let
U∈U(3)be any3-mode linear-optical interferometer. IfP bos(1,1,1;U)>P dist(1,1,1;U), then
Uis not diagonal-phase-equivalent to any real orthogonal matrix; equivalently,B=|U| ◦2 ∈
U3 \O3 and the Jarlskog CP-violation invariantJ(U) = Im(U11U22U12U21)is strictly nonzero.
Proof.ForU∈U(3),J(U) = 0if and only ifU=D 1OD2 for diagonal unitary matricesD1,D2
and a real orthogonal matrixO∈O(3)[8, 3]. SinceR(D 1OD2) =R(O), Theorem 3.1 forces
R(U)≤1wheneverJ(U) = 0.
7

--- Page 8 ---
4 ComplexHouseholder–LaguerreLawandExactFinite-nBench-
marks
Forn≥4, real orthogonal interferometersdosurpass classical distinguishability. A remarkably
rich analytical family is the1-parameter complex Householder (Grover-phase) interferometer
Un(θ) :=In −(1−e iθ) 1
nJn ∈U(n), θ∈[0,2π],
whoseθ=πspecialization is the real symmetric Householder reflectionO n =In −2
nJn ∈O(n)
(note thatO4 = 1
2 (2I4 −J4)is equivalent to the order-4Sylvester Hadamard matrixH4/2).
Theorem 4.1(Exact Complex Householder–Laguerre Law).For everyn≥2andθ∈[0,2π],
lettingz:= 1−e iθ andu:= 1−cosθ= Re(z) = 1
2 |z|2 ∈[0,2],
per(Un(θ)) =
∫∞
0
e−t
(
1− zt
n
)n
dt=
n∑
k=0
(
n
k
)
k!
(
−z
n
)k
,(18)
per(|Un(θ)|◦2) =
∫∞
0
e−t
(
1− 2u
n + 2u
n2 t
)n
dt=
n∑
k=0
(
n
k
)
k!
(
1− 2u
n
)n−k(2u
n2
)k
.(19)
Moreover, asn→∞for every fixedθ∈[0,2π],
limn→∞per(Un(θ)) = 1
2−e iθ,lim n→∞per(|Un(θ)|◦2) =e−2(1−cosθ) ,lim n→∞R(Un(θ)) = e2(1−cosθ)
5−4 cosθ .
(20)
In particular,lim n→∞R(On) = e4
9 ≈6.066461.
Proof.For anyx,y∈C, expandingper(xI n +yJn)by the numbern−kof fixed points chosen
from thexIn diagonal part gives∑n
k=0
(n
k
)
k!xn−kyk (each subset ofkindices can be permuted in
k!ways using entriesyfromyJ n, while the remainingn−kindices pickx). Usingk! =
∫∞
0 e−ttkdt
and the binomial theorem yields the exact integral identityper(xIn+yJn) =
∫∞
0 e−t(x+yt) ndt.
Applying this toUn(θ) =I n −z
nJn gives (18). For|Un(θ)|◦2, the diagonal entry is|1−z/n|2 =
1−2u
n + 2u
n2 and the off-diagonal entry is|z/n|2 = 2u
n2 , so|Un(θ)|◦2 = (1−2u
n )In+ 2u
n2 Jn, giving (19).
For the limit in (18), sets=t/nand observe that sinceRe(z) = 1
2 |z|2 and|z|≤2,
|1−zs|2 = 1−2 Re(z)s+|z| 2s2 = 1 +|z|2(s2 −s).
Split the integral (18) att=n:
•Ont∈[0,n](0≤s≤1),s 2 −s≤0implies|1− zt
n|n ≤1. Since(1− zt
n)n →e−zt pointwise
ande −t ∈L 1(0,∞), dominated convergence yields
∫n
0 e−t(1− zt
n)ndt→
∫∞
0 e−(1+z)tdt=
1
1+z = 1
2−eiθ.
•Ont∈[n,∞)(s≥1),s 2 −s≥0and|z|≤2give|1−zs| 2 ≤1 + 4(s2 −s) = (2s−1) 2, so
|1−zs|≤2s−1. For alls≥1, the functiong(s) := (2s−1)e −3s/4 attains its maximum
ats= 11
6 , whereg( 11
6 ) = 8
3 e−11/8 ≈0.674< 3
4 . Therefore
⏐⏐⏐⏐
∫∞
n
e−t
(
1− zt
n
)n
dt
⏐⏐⏐⏐≤
∫∞
n
e−t/4
(3
4
)n
dt= 4e−n/4
(3
4
)n n→∞−−−→0.
For (19), similarly split att=n: fort∈[0,n]andn≥4,0≤1− 2u
n + 2u
n2 t≤1, so dominated
convergence yields
∫n
0 e−t(1− 2u
n + 2u
n2 t)ndt→
∫∞
0 e−te−2udt=e −2u. Fort≥n,0≤1− 2u
n +
2u
n2 t≤1 + 4t
n2 ≤e 4t/n2
, so the tail is bounded by
∫∞
n e−(1−4/n)tdt= e−(n−4)
1−4/n →0. Dividing
| 1
2−eiθ|2 = 1
5−4 cosθ bye−2(1−cosθ) gives (20).
8

--- Page 9 ---
Table 1: Exact zero-float certified bosonic-to-classical coincidence ratiosR(U) =
|per(U)|2/per(|U|◦2)across canonical real and complex interferometers, compared
with the fermionic van der Waerden ceilingn n/n!. All fractions are certified in
verify_bosonic_coincidence_chasm.py.
InterferometerU nField ExactR(U)R(U)(dec.)R(U) 1/n
Monomial / anyU∈U(2) 2R,C1 1.000000 1.000000
AnyO∈O(3)(Thm. 3.1)3R≤1≤1.000000≤1.000000
3-point DFTF3 (Thm. 2.3)3C3/2 1.500000 1.144714
HouseholderO 4 =H4/2 4R8/3 2.666667 1.277886
HouseholderU 5(arccos(−4
5 )) 5C928560265/312341497 2.972901 1.243472
HouseholderO 6 = 1
3 J6 −I6 6R7569/1553 4.873793 1.302101
SylvesterH8/
√
8 8R128/35 3.657143 1.175961
HouseholderO 8 = 1
4 J8 −I8 8R3569792/556403 6.415839 1.261556
Kronecker DFTF3 ⊗F3 9C10125/896 11.300223 1.309211
Paley HadamardH12/
√
12 12R1024/231 4.432900 1.132115
HouseholderO 12 = 1
6 J12 −I12 12R1968999902208/275476397213 7.147617 1.178094
SylvesterH16/4 16R123109376/1002375 122.817684 1.350762
Fermionic ceilingnn/n!(n= 16)16R,C16 16/16! 881661.36 2.352780
Proposition 4.2(Exact Finite-nBenchmarks,n= 5Complex Separation, and SylvesterH 16).
Table 1 records exact rational evaluations certified in zero-float arithmetic. In particular:
1. Atn= 4,R(O 4) =R(H4/2) = 8
3 ≈2.6667; atn= 6,R(O 6) = 7569
1553 ≈4.8738.
2. Atn= 5, whileO 4 ⊕[1]achievesR= 8
3 (matching our numerical supremum overO(5)),
the exact Gaussian-rational complex Householder matrixU5(θ0)withe iθ0 = −4+3i
5 (u= 9
5 ,
entries in 1
25 Z[i]) achieves
R(U5(θ0)) = 928560265
312341497 ≈2.97290073> 8
3,
providing an explicit exact witness forBC(5)> 8
3 (within2×10 −7 of the numerical maxi-
mum2.97290091atu≈1.800076).
3. Atn= 9, the Kronecker squareF⊗2
3 satisfiesper(W 3 ⊗W3) = 2025andR(F ⊗2
3 ) = 10125
896 ≈
11.300223(R 1/9 ≈1.309211).
4. Atn= 16, the Sylvester Hadamard matrixH 16 =H ⊗4
2 satisfiesper(H 16) = 50,692,096
(matching Wanless [16]) and
R(H16/4) = 506920962
16! = 123109376
1002375 ≈122.817684, R(H 16/4)1/16 ≈1.350762> 135
100.
(21)
5 Quantitative Torus Log-Sobolev Stability for Unitary Perma-
nents
We now prove our main analytic tool: a universal, quantitative exponential strengthening of the
Marcus–Newman inequality|per(U)|≤1governed by the Frobenius delocalization1−∥B∥ 2
F/n.
Lemma 5.1(Exact Sixth-Moment Cubic Deficit on the Complex Torus).Letu= (u1,...,u n)∈
Cn be a unit vector (∑n
j=1 |uj|2 = 1), setp j :=|u j|2,v:= 1− ∑n
j=1 p2
j ∈[0,1), and letz=
(z1,...,z n)be uniformly distributed on the complex torusTn = (S1)n. DefineY:=| ∑n
j=1 ujzj|2.
Then:
9

--- Page 10 ---
2 4 6 8 10 12 14 16
1
2
F3
U5
F⊗2
3 H16/4 (1.351)
BR(3) = 1
Number of modesn
Per-mode rootR(U) 1/n
Fermionic ceiling(nn/n!)1/n →e Van der Waerden limite≈2.7183
Real HouseholderOn Records (F3,U5,F⊗2
3 ,H16/4)
Classical baselineR= 1 Typical Haar bosonse/4≈0.680
Figure 1: Per-mode coincidence enhancement rootR(U) 1/n across structured interferometers
versus the fermionic van der Waerden ceiling(nn/n!)1/n →eand typical Haar suppression
e/4≈0.680. Atn= 3, real orthogonal interferometers cannot exceed the classical baseline1,
whereasF 3 attains(3/2) 1/3 ≈1.145; atn= 16, Sylvester HadamardH 16/4reaches1.3508.
1.E[Y] = 1,Var(Y) =E[(Y−1) 2] =v, andE[(Y−1) 3] = 2−6 ∑n
j=1 p2
j + 4∑n
j=1 p3
j ≤2v.
2. For everyt0 >2, lettingα(t 0) := 2t0−3
2t2
0(t0−1) ,β(t 0) := 1
2t3
0(t0−1) , andκ(t0) :=α(t0)−2β(t0) =
(2t0+1)(t0−2)
2t3
0(t0−1) >0, one has the pointwise inequality
√y≤1 + 1
2(y−1)−α(t 0)(y−1) 2 +β(t0)(y−1) 3 ∀y≥0,(22)
and consequently
1−E[
√
Y]≥κ(t 0)v.(23)
In particular,t0 = 3gives the clean rational constantκ(3) = 7
108 ≈0.064815, while the
global maximizert0 = 1 +
√
3givesκ ∗:=κ(1 +
√
3) = 2−
√
3
4 ≈0.0669873.
Proof.(1)SinceE[z azb] =δab, wehaveE[Y] = ∑
j pj = 1. ForE[Y2] =E[ ∑
a,b,c,duaubucudzazbzczd],
non-vanishing terms require the multisets{a,b}={c,d}: eithera=b=c=d(contributing∑
j p2
j) ora̸=bwith{c,d}={a,b}in2ways (contributing2 ∑
a̸=bpapb = 2(1−∑
j p2
j)). Hence
E[Y2] = 2−∑
j p2
j = 1 +v, soVar(Y) =v.
ForE[Y 3], non-vanishing terms require the multisets{a,b,c}={d,e,f}, partitioned by the
three partitions of3:
•a=b=c:1arrangement, contributing ∑
j p3
j;
•two equal indices and one distinct (a=b̸=c):3choices for the distinct position in(a,b,c)
and3in(d,e,f), giving9 ∑
a̸=cp2
apc = 9(∑
j p2
j −∑
j p3
j);
•three distinct indices:3! = 6pairings, contributing6 ∑
a,b,cdist. papbpc = 6(1−3 ∑
j p2
j +
2 ∑
j p3
j).
Summing givesE[Y 3] = 6−9 ∑
j p2
j + 4∑
j p3
j. Therefore
E[(Y−1) 3] =E[Y 3]−3E[Y 2] + 3E[Y]−1 = 2−6
n∑
j=1
p2
j + 4
n∑
j=1
p3
j.
10

--- Page 11 ---
Because0≤p j ≤1, we havep3
j ≤p2
j for everyj, whence−6 ∑ p2
j + 4∑ p3
j ≤−2 ∑ p2
j and thus
E[(Y−1) 3]≤2(1− ∑
j p2
j) = 2v.
(2) Writey=x 2 (x≥0) andt:=x+ 1≥1, soy−1 = (x−1)t= (t−2)t. Then
1 + 1
2(y−1)−α(t 0)(y−1) 2 +β(t0)(y−1) 3 −x= (x−1) 2 Qt0(t),
whereQ t0(t) :=β(t 0)t4 −2β(t0)t3 −α(t0)t2 + 1
2 . Direct polynomial division verifies the exact
factorization
Qt0(t) = (t−t 0)2
2t3
0(t0 −1)
(
t2 + 2(t0 −1)t+t 0(t0 −1)
)
≥0∀t≥1, t 0 >1.
(Att0 = 3, this reduces to108(x−1) 2Q3(x+ 1) = (x−1) 2(x−2) 2(x2 + 6x+ 11)≥0.) Taking
expectations in (22) and usingE[Y−1] = 0,E[(Y−1) 2] =v, andβ(t 0)>0withE[(Y−1) 3]≤2v
yields
E[
√
Y]≤1−α(t 0)v+β(t 0)E[(Y−1) 3]≤1−
(
α(t0)−2β(t 0)
)
v= 1−κ(t 0)v.
Finally,κ ′(t0) =− (4t0−3)(t2
0−2t0−2)
2t4
0(t0−1)2 vanishes on(2,∞)uniquely att 0 = 1 +
√
3, yieldingκ∗ =
2−
√
3
4 .
Theorem 5.2(Quantitative Torus Log-Sobolev Marcus–Newman Stability).LetU∈U(n)with
unistochastic matrixB=|U| ◦2 andτ:= 1
n∥B∥2
F ∈[ 1
n,1]. Define the torus-averagedL1 deficit
δ(U) := 1−E z∼Tn
[
1
n
n∑
i=1
|(Uz) i|
]
.
Thenδ(U)≥κ ∗(1−τ)(whereκ ∗= 2−
√
3
4 ≈0.0669873), and for every˜δ∈[0,δ(U)]with ˜δ <1,
|per(U)|≤
(
1 + n˜δ
1−˜δ
)
exp
(
−n˜δ2
2
)
.(24)
In particular, choosing˜δ=κ ∗(1−τ)gives the universal delocalization-controlled decay
|per(U)|2 ≤
(
1 + κ∗
1−κ ∗
n
)2
exp
(
−κ2
∗(1−τ) 2 n
)
.(25)
Proof. Step 1: Complex-torus Glynn identity and AM–GM.Expanding∏n
i=1(Uz) i = ∏n
i=1(∑n
j=1 Uijzj)
overT n with normalized Haar measuredµ(z) =∏n
j=1
dθj
2π (zj =eiθj), orthogonality of characters
isolates the multilinear coefficientz1z2 ···z n:
per(U) =
∫
Tn


n∏
j=1
zj


n∏
i=1
(Uz) idµ(z).
SettingF(θ) := 1
n
∑n
i=1 |(Ueiθ)i|, the triangle inequality and the AM–GM inequality give
|per(U)|≤
∫
Tn
n∏
i=1
|(Uz) i|dµ(z)≤
∫
Tn
F(θ) ndµ(θ).(26)
NoticealsothatbyCauchy–Schwarzandunitarity,0≤F(θ)≤
(1
n
∑n
i=1 |(Uz) i|2)1/2 =
(1
n∥Uz∥2
2
)1/2 =
1everywhere onT n.
Step 2: Derivative-free global geodesic Lipschitz bound.EquipTn = (S1)n with the standard
product Riemannian distancedTn(θ,ϕ) = ( ∑n
j=1 dS1(θj,ϕj)2)1/2, wheredS1(θj,ϕj)∈[0,π]. Since
11

--- Page 12 ---
|eiθj −eiϕj|= 2|sin( θj−ϕj
2 )|≤d S1(θj,ϕj), the reverse triangle inequality, Cauchy–Schwarz, and
unitarity ofUyield for allθ,ϕ∈T n:
|F(θ)−F(ϕ)|≤ 1
n
n∑
i=1
⏐⏐⏐|(Ueiθ)i|−|(Ue iϕ)i|
⏐⏐⏐≤1
n
n∑
i=1
|(U(eiθ −eiϕ))i|
≤ 1√n∥U(eiθ −eiϕ)∥2 = 1√n∥eiθ −eiϕ∥2 ≤ 1√ndTn(θ,ϕ).
ThusFis globallyL-Lipschitz onT n withL= 1/ √n.
Step 3: Torus logarithmic Sobolev inequality and Herbst tail bound.ByWeissler’stheorem[17]
(see also Ledoux [10, Theorem 5.2]), the normalized uniform measure on the unit circleS1 of
radius1satisfies the sharp logarithmic Sobolev inequalityEnt µS1 (g2)≤ 2
ρE[(g′)2]withρ= 1.
By tensorization of the logarithmic Sobolev inequality [10, Proposition 5.6], the product torus
Tn = (S1)n satisfiesEnt µ(g2)≤2E[|∇g| 2]with the same constantρ= 1independent ofn.
Applying Herbst’s argument toG:=F−E[F](which is(1/ √n)-Lipschitz, hence|∇G|2 ≤
1/na.e. by Rademacher’s theorem): settingg=e λG/2 andM(λ) :=E[e λG]forλ >0, we
haveλM ′(λ)−M(λ) lnM(λ) = Ent(e λG)≤2· λ2
4nM(λ) = λ2
2nM(λ), whence d
dλ(lnM(λ)
λ )≤ 1
2n.
Integrating from0toλ(usinglim λ→0
lnM(λ)
λ =E[G] = 0) giveslnM(λ)≤ λ2
2n, and optimizing
Markov’s inequality overλ>0yields
P
(
F(θ)−E[F]≥t
)
≤exp
(
−nt2
2
)
∀t≥0.(27)
Step 4: Moment deficit and Fubini–Tonelli tail integration.Averaging Lemma 5.1(2) over the
nunit rowsu 1,...,u n ofUgives
δ(U) = 1
n
n∑
i=1
(
1−E[|(Uz) i|]
)
≥κ∗
n
n∑
i=1

1−
n∑
j=1
B2
ij

=κ∗(1−τ).
Now fix any˜δ∈[0,δ(U)]with ˜δ <1, and set˜µ:= 1−˜δ≥E[F]. SinceF(θ)∈[0,1], we have the
pointwise inequality
F(θ) n ≤˜µn +
∫˜δ
0
n(˜µ+t)n−11{F(θ)≥˜µ+t}dt.
Taking expectations by Fubini–Tonelli and usingP(F≥˜µ+t)≤P(F−E[F]≥t)≤e −nt2/2
from (27) yields
E[Fn]≤(1− ˜δ)n + n
1−˜δ
∫˜δ
0
exp
(
n
(
ln(1−˜δ+t)− t2
2
))
dt.
Fort∈[0, ˜δ], the exponenth(t) := ln(1−˜δ+t)−t2
2 satisfiesh′(t) = 1
1−˜δ+t−t≥1− ˜δ >0, soh(t)≤
h(˜δ) =−
˜δ2
2 throughout[0, ˜δ]. Moreover(1− ˜δ)n ≤e −n˜δ ≤e −n˜δ2/2 since ˜δ∈[0,1). Combining
these bounds in (26) establishes (24), and squaring at˜δ=κ ∗(1−τ)≤κ ∗gives (25).
Corollary 5.3(Unconditional Exponential Bound for Complex Hadamard Permanents).Let
Hn be anyn×nreal or complex Hadamard matrix (|Hij|= 1,H nH∗
n =nIn). Then:
1. Non-asymptotically for everyn≥2, takingτ= 1/nin Theorem 5.2,
|per(Hn)|≤
(
1 + κ∗
1−κ ∗
n
)
exp
(
−κ2
∗
2
(
1− 1
n
)2
n
)
nn/2.
12

--- Page 13 ---
2. Asymptotically, since each row ofU=H n/√nhas flat moduli|U ij|= 1/ √n, the ex-
act Steinhaus sum expectationE z∈Tn
[
|1√n
∑n
j=1 zj|
]
= 1√n
∫∞
0 (1−J 0(t)n)t−2 dt=
√π
2 +
O(n−1)[9] yieldsδ(H n/√n) =δflat +O(n−1)withδ flat := 1−
√π
2 ≈0.1137731, giving
|per(Hn)|≤(1 +O(n)) exp
(
−(1−√π/2)2
2 n+O(1)
)
nn/2 ≈(0.993549) nnn/2.
Proof.Part (1) is immediate from (24) sinceper(Hn) =nn/2 per(Hn/√n)and∥|H n/√n|◦2∥2
F =
1. For Part (2), by rotation invariance of the uniform torus law,Sn := ∑n
j=1 ujzj with|u j|= 1
has the same radial distribution as∑n
j=1 zj, whose characteristic function inR2 isJ 0(|ξ|)n [9].
By the central limit theorem with Berry–Esseen / Edgeworth remainder (or Laplace’s method on
the Kluyver–Bessel integral),E[|Sn|/√n] =E[|CN(0,1)|]+O(n −1) =
√π
2 +O(n−1). Substituting
˜δ=δ(H n/√n)into (24) yields the stated bound (whereexp(−(1−√π/2)2/2)≈0.9935488).
6 The Universal Boson–Fermion Van der Waerden Exponent
Chasm
We now combine our torus Log-Sobolev stability bound (Theorem 5.2) with Gurvits’s Bethe–
Schrijver permanental lower bound [7] to prove that bosons are unconditionally separated by an
exponential chasm from the fermionic van der Waerden limitγferm = 1.
Theorem 6.1(Universal Boson–Fermion Van der Waerden Exponent Chasm).The asymptotic
bosonic coincidence exponentsγR = limn→∞1
n lnBR(n)andγ C = limn→∞1
n lnBC(n)exist and
satisfy
0.300668< 1
16 ln
(123109376
1002375
)
≤γR ≤γC ≤1−κ 2
∗= 1−7−4
√
3
16 ≈0.995513<1 =γ ferm.(28)
With the clean rational constantκ(3) = 7
108 , the elementary rational ceilingγ C ≤ 11615
11664 ≈
0.995799<1holds. In particular, everyU∈U(n)satisfies
R(U)≤
(
1 + κ∗
1−κ ∗
n
)2
exp
(
(1−κ 2
∗)n
)
≈poly(n)·(2.70611) n ≪ en
√
2πn.(29)
Proof. Existence and lower bound.Sinceper(U1 ⊕U2) = per(U1) per(U2)andper(|U 1 ⊕U2|◦2) =
per(|U1|◦2) per(|U2|◦2), we haveR(U1 ⊕U2) =R(U 1)R(U2), whenceBF(m+n)≥B F(m)BF(n)
forF∈{R,C}. Moreover, by Marcus–Newman and Egorychev–Falikman,B C(n)≤n n/n!≤e n,
so 1
n lnBF(n)≤1. By Fekete’s supermultiplicativity lemma, the limitsγ R andγ C exist and
equalsup n≥1
1
n lnBF(n). Settingn= 16withU=H 16/4∈O(16)in Proposition 4.2(4) gives
γR ≥ 1
16 ln(123109376
1002375 )>0.300668.
Upper bound via Gurvits’s Bethe–Schrijver inequality.LetU∈U(n)be arbitrary with
B=|U| ◦2 ∈Un ⊂Bn andτ= 1
n∥B∥2
F ∈[ 1
n,1]. By Gurvits’s Bethe permanental inequality [7]
(see also [12, 2]), every doubly stochastic matrixB∈Bn satisfies
per(B)≥
n∏
i,j=1
(1−B ij)1−Bij,(30)
with the convention00 = 1. For everyx∈[0,1), expanding(1−x) ln(1−x)in its absolutely
convergent Maclaurin series gives
(1−x) ln(1−x) = (1−x)
(
−x−
∞∑
k=2
xk
k
)
=−x+
∞∑
k=2
xk
k(k−1) ≥−x+ x2
2 ,
13

--- Page 14 ---
0 2·10 −2 4·10 −2 6·10 −2 8·10 −2 0.1 0.120
2
4
6
·10−2
Φ(0) =κ2
∗>0
Frobenius localization parameterτ=∥B∥ 2
F/n
Exponential deficit belowen
Gurvits Bethe–Schrijver bonusτ/2 Torus LSI decayκ2
∗(1−τ) 2
Total Boson–Fermion gapΦ(τ) = τ
2 +κ2
∗(1−τ) 2 Unconditional chasm floorΦmin =κ2
∗≈0.004487
Figure 2: The Boson–Fermion Van der Waerden tradeoff nearτ= 0. Delocalized unitaries
(τ≈0) incur mandatory exponential suppressionκ2
∗(1−τ) 2 from the Torus Log-Sobolev bound
(Theorem 5.2), while localized unitaries (τ >0) incur mandatory classical permanent inflation
τ/2from Gurvits’s Bethe–Schrijver inequality (31). Their sumΦ(τ)remains strictly positive
across allτ∈[0,1], forcingγ C ≤1−κ 2
∗<1 =γ ferm.
and the inequality remains valid by continuity atx= 1(0≥ −1 + 1
2 ). Summing over all
(i,j)∈{1,...,n} 2 and using∑
i,j Bij =nand ∑
i,j B2
ij =τn, we obtain from (30) the universal
Frobenius-enhanced van der Waerden lower bound:
per(B)≥exp


n∑
i,j=1
(1−B ij) ln(1−B ij)

≥exp
(
−n+ 1
2∥B∥2
F
)
= exp
(
−
(
1− τ
2
)
n
)
.(31)
Dividing Theorem 5.2 (25) by (31) yields
R(U) = |per(U)|2
per(B) ≤
(
1 + κ∗
1−κ ∗
n
)2
exp
((
1−Φ(τ)
)
n
)
,Φ(τ) := τ
2 +κ2
∗(1−τ) 2.(32)
For anyκ >0satisfying4κ 2 ≤1(which holds for bothκ ∗ ≈0.066987andκ(3) = 7
108 ), the
quadraticΦ(τ) = τ
2 +κ2(1−τ) 2 satisfies the exact identity
Φ(τ)−κ 2 =τ
(1
2 −2κ2 +κ2τ
)
≥0∀τ∈[0,1],
with unique minimumΦ(0) =κ 2 on[0,1]. SubstitutingΦ(τ)≥κ 2
∗ into (32) gives (29), and
taking 1
n ln(·)asn→∞proves (28).
Remark6.2 (TheThree-TierQuantum-ClassicalCoincidenceHierarchy).CombiningTheorem6.1
with Schur’s lemma onSymn(Cn)and the Egorychev–Falikman theorem reveals four cleanly sep-
arated exponential regimes for single-particle coincidence probabilities relative to distinguishable
particles:
Typical Haar bosons∼(e/4) n
  
exponential suppression
≪Classical baseline= 1  
distinguishable
≪Extremal bosons∈
[
(1.3507)n, e(1−κ2
∗)n]
  
strict sub-van-der-Waerden enhancement
≪Extremal fermions∼ en
√
2πn  
full van der Waerden saturation
.
Note also that for flat complex Hadamard matrices (B=1
nJn), Corollary 5.3(2) yields the tighter
asymptotic ceilingR(Hn/√n)≤poly(n)·exp((1−(1− √π/2)2)n)≈poly(n)·(2.6833) n.
14

--- Page 15 ---
7 Formal Verification in Lean 4.36.0 and Zero-Float Python Au-
dit
To ensure ironclad reproducibility and zero arithmetic error, all algebraic, SOS, moment-bound,
andrational-certificatecomponentsofthisworkaremachine-verifiedinthepublicMITrepository
https://github.com/lluiseriksson/bosonic-coincidence-chasm:
1.Standalone Lean 4.36.0 Formalization
(lean/BosonicCoincidenceChasmCore.lean).Eighteen theorems compiled with
-DwarningAsError=trueand zero external dependencies (no Mathlib), verified via
#print axiomsto depend on zerosorryAx, zeroClassical.choice, zero
Lean.ofReduceBool, and zeroLean.trustCompiler(archived in
data/lean_axioms_audit.txt). A pure kernel-verifiedO(M)-merge4-variable
polynomial reflection engine proves:
•n= 2gap:n2_coincidence_gap_nonneg;
•n= 3complex Birkhoff chain:polarization_perm_det_diff,
birkhoff_n3_permanent_expansion,cubic_norm_extremal_identity,
cubic_norm_extremal_nonneg,complex_cube_norm_sq,
birkhoff_cubic_stability_margin;
•SO(3)quaternion SOS and octahedral rigidity (BR(3) = 1):
so3_quaternion_permanent_formula,so3_quaternion_gap_identity,
so3_five_square_sos_identity,so3_coincidence_gap_nonneg,
so3_equality_forces_octahedral_orbits;
•Torus moment, chasm, and rational benchmarks:cubic_sqrt_upper_bound_identity,
cubic_sqrt_upper_bound_nonneg,sixth_moment_skewness_bound,
boson_fermion_chasm_phi_minimum,exact_rational_benchmarks_certificate,
direct_sum_ratio_multiplicative.
2.AST-AuditedZero-FloatPythonSuite.Thescriptscripts/verify_bosonic_coincidence_
chasm.pyindependently verifies36exact Gaussian-rationalSU(3)matrices (Q(i)),F 3 and
F⊗2
3 inZ[ω],624exact integer quaternions forSO(3), exact rational Householder tables for
n= 2,...,12(cross-checked by exact integer Ryser permanents forn≤8), exact Gaussian-
rationalU 5(arccos(−4
5 )), exact Sylvester HadamardH2,H4,H8,H16 and PaleyH12, and
outward-certified rational logarithmic brackets0.300668< 1
16 lnR(H16/4)<0.300669. An
AST guard verifies zero floating-point literals, zerofloat()calls, and zero floating-point
numerical libraries (ZERO_FLOAT_AST_CLEAN,5/5pytest), producing the deterministic cer-
tificate digest:
master_sha256: 90703d6b074394ad83debfe4d5215c67
09aa7326bde74c681813a0365fd8a745
Scope Boundary.The Lean 4.36.0 artifact formally certifies the exact algebraic identities,
the complete5-square+69-monomial SOS proof and octahedral rigidity forBR(3) = 1, the cubic
moment and skewness inequalities, the chasm quadratic minimization, and the exact rational sep-
aration inequalities. The analytic measure-theoretic ingredients—namely the Weissler–Ledoux
S1 logarithmic Sobolev inequality (ρ= 1), Herbst’s sub-Gaussian concentration, dominated
convergence in Theorem 4.1, Kluyver’s Bessel integral in Corollary 5.3(2), and Gurvits’s Bethe–
Schrijver permanental lower bound (30)—are proved analytically in Sections 4–6 citing their
published sources.
8 Open Problems
We conclude with three concrete open problems suggested by our results:
15

--- Page 16 ---
Open Problem 8.1(Exact Bosonic Exponents and Real-vs-Complex Asymptotic Separation).
Determine the exact values ofγR andγ C within[0.300668,0.995513]. In particular:
1. Does strict separationγR <γC persist asymptotically, or doesγR =γC?
2. Can the upper bound1−κ 2
∗ ≈0.995513be sharpened belowln 2≈0.6931(for in-
stance by analyzing the full parseval torus functionalT2(U) =
∫
Tn
∏n
i=1 |(Uz) i|2 dµ(z) =∑
⃗ sPbos(⃗ s)/∏
j sj!rather than AM–GM)?
Open Problem 8.2(Exact Low-Dimensional Extremizers forn= 4,5,6).Our numerical opti-
mization overO(n)andU(n)strongly indicatesB R(4) =B C(4) = 8
3 (attained byO4 =H 4/2),
BR(5) = 8
3 < BC(5)≈2.97290(attained byU 5(θ∗)), andBR(6) =B C(6) = 7569
1553 (attained by
O6 = 1
3 J6 −I6). Give rigorous proofs of these exact finite-nglobal maxima, and determine
whether real Householder matricesO2m maximizeR(U)overU(2m)for anym≥4.
Open Problem 8.3(Sharp Exponential Decay of Hadamard Matrix Permanents).Corol-
lary 5.3 proves unconditionally that every real or complex Hadamard matrix satisfies|per(Hn)|≤
(0.99355 +o(1)) nnn/2, while Sylvester Hadamard matrices exhibit|per(H16)/416|1/16 ≈0.7577
(andR(H 16/4)1/16 ≈1.3508). Determine the sharp constant
cHad := lim sup
n→∞
sup
Hn
(|per(Hn)|
nn/2
)1/n
∈(0,0.99355],
and determine the asymptotic growth rate of|per(H2k)|2/(2k)!along the Sylvester familyH2k =
H⊗k
2 .
References
[1] Scott Aaronson and Alex Arkhipov. The computational complexity of linear optics.Theory
of Computing, 9(4):143–252, 2013. Preliminary version in Proc. 43rd ACM STOC (2011),
pp. 333–342; arXiv:1011.3245.
[2] Nima Anari and Alireza Rezaei. A tight analysis of Bethe approximation for permanent.
InProceedings of the 60th IEEE Symposium on Foundations of Computer Science (FOCS),
pages 1434–1445, 2019. arXiv:1811.02933.
[3] Ingemar Bengtsson, Åsa Ericsson, Marek Kuś, Wojciech Tadej, and Karol Życzkowski.
Birkhoff’s polytope and unistochastic matrices,N= 3andN= 4.Communications in
Mathematical Physics, 259(2):307–324, 2005. arXiv:math/0402325.
[4] Georgy P. Egorychev. The solution of van der Waerden’s problem for permanents.Advances
in Mathematics, 42(3):299–305, 1981.
[5] Dmitry I. Falikman. Proof of the van der Waerden conjecture regarding the permanent of
a doubly stochastic matrix.Mathematical Notes, 29(6):475–479, 1981.
[6] David G. Glynn. The permanent of a square matrix.European Journal of Combinatorics,
31(7):1887–1891, 2010.
[7] Leonid Gurvits. Unleashing the power of Schrijver’s permanental inequality with the help of
the Bethe approximation, 2011. Also Electronic Colloquium on Computational Complexity
(ECCC), TR11-158.
[8] Cecilia Jarlskog. Commutator of the quark mass matrices in the standard electroweak model
and a measure of maximal CP nonconservation.Physical Review Letters, 55(10):1039–1042,
1985.
16

--- Page 17 ---
[9] Jan Cornelis Kluyver. A local probability problem.Proceedings of the Section of Sciences,
Koninklijke Nederlandse Akademie van Wetenschappen, 8:341–350, 1906.
[10] Michel Ledoux.The Concentration of Measure Phenomenon, volume 89 ofMathematical
Surveys and Monographs. American Mathematical Society, Providence, RI, 2001.
[11] Marvin Marcus and Morris Newman. Inequalities for the permanent function.Annals of
Mathematics, 75(1):47–62, 1962.
[12] Alexander Schrijver. Counting1-factors in regular bipartite graphs.Journal of Combinato-
rial Theory, Series B, 72(1):122–135, 1998.
[13] Benoît Seron, Leonardo Novo, and Nicolas J. Cerf. Boson bunching is not maximized by
indistinguishable particles.Nature Photonics, 17:702–709, 2023. arXiv:2203.01306.
[14] Valery S. Shchesnovich. Universality of generalized bunching and efficient assessment of
boson sampling.Physical Review Letters, 116(12):123601, 2016. arXiv:1509.01561.
[15] Malte C. Tichy. Sampling of partially distinguishable bosons and the relation to the multi-
dimensional permanent.Physical Review A, 91(2):022316, 2015. arXiv:1410.7687.
[16] Ian M. Wanless. Permanents of matrices of signed ones.Linear and Multilinear Algebra,
53(6):427–433, 2005.
[17] Fred B. Weissler. Logarithmic Sobolev inequalities and hypercontractive estimates on the
circle.Journal of Functional Analysis, 37(2):218–234, 1980.
17
