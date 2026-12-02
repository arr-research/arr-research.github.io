# The Universal Positive-Grassmannian Plucker Conditioning Theorem, Trilogarithmic Scaling, the Balan-Wang Stability Bound on Gr_{>0}(M, 2M-1), and the Super-Exponential Real-vs-Positive Chasm

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-6XZABKR3RX9MJBEQ` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/positive-grassmannian-plucker-chasm (`v1.0.1`)  
**Canonical PDF SHA-256:** `a2257b0f28fcf15e2dffd5641fe5c082a3782ec735545c38e566c31bc9673fe7`

## Abstract

For a k-dimensional subspace W in Gr_R(k, N) with Plucker coordinates {p_S(W)}_{|S|=k}, the Plucker conditioning ratio rho(W) := min_{|S|=k}|p_S(W)| / max_{|S|=k}|p_S(W)| measures how uniformly the maximal minors distribute across all C(N, k) coordinate projections. Motivated by real error-correcting codes, Berman, Gerasimenko, and Zefirov (1987) posed the minimax problem of maximizing rho(W) on Gr_{>0}(2, N), which Ogranovich (2020) solved for k = 2 by proving that the regular N-gon is optimal. We solve this minimax problem in full generality for all 1 <= k <= N - 1 via an elementary proof combining a Universal Interlacing Positive Plucker Identity with the twisted cyclic shift T(v_0,...,v_{N-1}) = (v_1,...,v_{N-1},(-1)^{k-1}v_0) on Gr_{>0}(k, N): for every k-subset S in Z/NZ decomposing into r >= 2 maximal contiguous cyclic arcs and its shift S + 1, the (r + 1)-term Grassmann-Plucker exchange relation carries +1 signs in every term, allowing r-term geometric-mean superadditivity and lexicographic descent on (r, l_min) to prove that the cyclic-harmonic Vandermonde subspace W_harm^{(k,N)} in Gr_{>0}(k, N) globally dominates every cyclic-orbit geometric mean G_{[S]}(W)/p_S^* >= G_{[S_min]}(W)/p_{S_min}^*, where p_S^* := prod_{i<j in S} sin(pi(j-i)/N). Discrete Karamata majorization yields the exact closed form rho_{>0}(k, N) = p_{S_min}^* / p_{S_Beatty}^* at the Beatty-Sturmian subset S_Beatty = {floor(j N / k)} and establishes the super-exponential trilogarithmic scaling law lim_{k->inf} (1/k^2) ln rho_{>0}(k, floor(alpha k)) = -Lambda(alpha) := -(alpha^2/(4 pi^2))(zeta(3) - Re Li_3(e^{2 pi i/alpha})), satisfying exact Hodge-duality invariance (alpha-1)^2 Lambda(alpha/(alpha-1)) = Lambda(alpha) and evaluating at alpha = 2 to Apery's constant -7 zeta(3)/(4 pi^2) ~ -0.21313920. Two consequences follow: (1) Hadamard's inequality plus omega_M(A) <= (min_{|S|=M} p_S(A))^{1/M} proves the Balan-Wang exponential stability bound unconditionally on the entire M(M-1)-dimensional totally positive Grassmannian Gr_{>0}(M, 2M-1), giving omega_M(A) <= (rho_{>0}(M, 2M-1))^{1/M} = exp(-(7 zeta(3)/(4 pi^2)) M + O(ln M)) ~ (0.80804...)^M; (2) while rho_R(2, N) = rho_{>0}(2, N) for all N >= 4, at the first non-dual Grassmannian Gr(3, 6) an exact Positive-vs-Real chasm opens: rho_{>0}(3, 6) = 1/3 < phi^{-1} = (sqrt(5)-1)/2 = rho_R(3, 6), realized on Gr_R(3, 6) by the regular icosahedron frame (a non-positive oriented matroid with all 20 minors in {+-2 phi, +-2 phi^2} satisfying all 30 Plucker relations). Asymptotically, a Bartlett chi-squared negative-moment bound proves rho_R(k, floor(alpha k)) >= exp(-(alpha ln 2 H_2(1/alpha) + 1/2 + o(1)) k) (yielding rho_R(M, 2M) >= (1/(4 sqrt(e)) - o(1))^M), whence rho_R(M, 2M)/rho_{>0}(M, 2M) >= exp(+(7 zeta(3)/(4 pi^2)) M^2 - O(M ln M)) diverges super-exponentially. Sixteen standalone theorems are verified in Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Lean.ofReduceBool; CI run #46820558763), paired with an AST-pure zero-float Python verification suite (520 exact rational interlacing identities, 20 Z[phi] icosahedron minors + 30 Plucker checks, integer 3x7 witness rho = 3/10, 5/5 pytest, master_sha256 8fb81ccf32341e563762fd8881c471c2a89b5fc4a0f226904bd41c97866f24e3). Repository: https://github.com/lluiseriksson/positive-grassmannian-plucker-chasm (v1.0.1).

## Full Extracted Text

--- Page 1 ---
The Universal Positive-Grassmannian Plücker
Conditioning Theorem,
Trilogarithmic Scaling, the Balan–Wang Stability
Bound onGr >0(M,2M−1),
and the Super-Exponential Real-vs-Positive Chasm
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
For ak-dimensional subspaceW∈Gr R(k,N)with Plücker coordinates{p S(W)}|S|=k,
the Plücker conditioning ratioρ(W) := min |S|=k |pS(W)|/max |S|=k |pS(W)|measures how
uniformly the maximal minors of a spanningk×Nmatrix distribute across all
(N
k
)
coordinate
projections. Motivated by real error-correcting codes, Berman, Gerasimenko, and Zefirov
(1987) posed the minimax problem of maximizingρ(W)on the totally positive Grassmannian
Gr>0(2,N), which Ogranovich (2020) solved fork= 2by proving that the regularN-gon is
optimal.
We solve this minimax problem in full generality forall1≤k≤N−1via an elementary
proof combining aUniversal Interlacing Positive Plücker Identitywith thetwisted cyclic shift
T(v0,...,v N−1 ) = (v1,...,v N−1 ,(−1) k−1v0)onGr >0(k,N): for everyk-subsetS⊂Z/NZ
decomposing intor≥2maximal contiguous cyclic arcs and its shiftS+ 1, the(r+ 1)-
term Grassmann–Plücker exchange relation carries+1signs in every term, allowingr-term
geometric-meansuperadditivityandlexicographicdescenton(r,ℓ min)toprovethatthecyclic-
harmonic Vandermonde subspaceW(k,N)
harm ∈Gr >0(k,N)globally dominates every cyclic-orbit
geometric mean:
G[S](W)
p∗
S
≥ G[Smin](W)
p∗
Smin
∀W∈Gr >0(k,N),∀S∈
([N]
k
)
,
wherep ∗
S := ∏
i<j∈S sin(π(j−i)/N). Combining this with discrete Karamata majoriza-
tion yields the exact closed formρ>0(k,N) =p ∗
Smin /p∗
SBeatty at the Beatty–Sturmian subset
SBeatty ={⌊jN/k⌋}k−1
j=0 , and establishes a universal super-exponential trilogarithmic scaling
law for every fixed aspect ratioα=N/k >1:
lim
k→∞
1
k2 lnρ>0(k,⌊αk⌋) =−Λ(α) :=− α2
4π2
(
ζ(3)−Re Li 3
(
e2πi/α))
,
satisfying exact Hodge-duality invariance(α−1) 2Λ(α/(α−1)) = Λ(α)and evaluating at
α= 2to Apéry’s constant− 7ζ(3)
4π2 ≈−0.21313920.
Two consequences follow. First, Hadamard’s inequality combined withω M(A)≤
(min|S|=M pS(A))1/M proves the Balan–Wang exponential stability conjecture uncondition-
ally on the entireM(M−1)-dimensional totally positive GrassmannianGr>0(M,2M−1): ev-
ery unit-row totally positive frame satisfiesωM(A)≤(ρ >0(M,2M−1)) 1/M = exp(−7ζ(3)
4π2 M+
O(lnM))≈(0.80804...) M. Second, weestablishasharpPositive-vs-RealGrassmannian
Conditioning Chasm: whileρR(2,N) =ρ >0(2,N)for allN≥4, at the very first non-dual
GrassmannianGr(3,6)a strict exact gap opens,
ρ>0(3,6) = 1
3 < ϕ−1 =
√
5−1
2 =ρ R(3,6),
1
AIRR.SCIENCE  ·  ARR-2026-6XZABKR3RX9MJBEQ v1  [Mathematics]  2 Dec 2026

--- Page 2 ---
realized onGrR(3,6)by the regular icosahedron frame (a non-positive oriented matroid with
all20minors in{±2ϕ,±2ϕ 2}). Asymptotically, a Bartlett chi-squared negative-moment
bound provesρ R(k,⌊αk⌋)≥exp(−(αln 2·H 2(1/α) + 1
2 +o(1))k)(yieldingρ R(M,2M)≥
( 1
4√e −o(1)) M), whenceρ R(M,2M)/ρ >0(M,2M)≥exp(+ 7ζ(3)
4π2 M2 −O(MlnM))diverges
super-exponentially. Sixteen standalone theorems are formally verified in Lean 4.36.0 (zero
sorry, zeroClassical.choice) alongside an AST-pure zero-float Python verification suite.
Keywords:Positive Grassmannian, Plücker coordinates, Ogranovich theorem, trilogarithm,
Apéry’s constant, Balan–Wang stability conjecture, phase retrieval stability, regular icosahedron,
oriented matroids, Lean 4 formalization.
Contents
1 Introduction 2
1.1 Origins and Prior Art . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.2 Summary of Main Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
2 Interlacing Positive Plücker Identity and Twisted Cyclic Shift 4
3 Universal Positive-Grassmannian Plücker Conditioning Theorem 6
4 Beatty–Sturmian Maximizer and Trilogarithmic Scaling Law 9
5 Balan–Wang Exponential Stability Bound onGr>0(M,2M−1)11
6 The Positive-vs-Real Grassmannian Conditioning Chasm 12
7 Formal Lean 4.36.0 and AST-Pure Zero-Float Verification 16
8 Open Problems 16
1 Introduction
Let1≤k≤N−1be integers and write[N] :={0,1,...,N−1}identified cyclically withZ/NZ.
Anyk-dimensional subspaceW∈Gr R(k,N)is represented by a full-rankk×Nreal matrixA
(unique up to left multiplication byGLk(R)), and itsPlücker coordinatesare the
(N
k
)
maximal
minors
pS(W) := det(A S), S={s 1 <s2 <···<s k}∈
(
[N]
k
)
,
defined up to a single nonzero global scalar. A subspaceWlies in thetotally positive Grassman-
nianGr >0(k,N)[12] if its Plücker coordinates can be scaled simultaneously to satisfypS(W)>0
for allS∈
([N]
k
)
.
This paper determines the extremal behavior of thePlücker conditioning ratio
ρ(W) := min|S|=k |pS(W)|
max|S|=k |pS(W)| ∈[0,1],(1)
across both the positive and full real Grassmannians:
ρ>0(k,N) := sup
W∈Gr >0(k,N)
ρ(W), ρ R(k,N) := sup
W∈Gr R(k,N)
ρ(W).
Notice thatρ(W)is invariant underGL k(R)row operations, invariant under cyclic shifts on
Gr>0(k,N)(via the twisted cyclic shift of Lemma 2.2), invariant under arbitrary column per-
mutations and column sign flips onGrR(k,N), and satisfies exact Hodge dualityρ>0(k,N) =
2

--- Page 3 ---
ρ>0(N−k,N)andρ R(k,N) =ρ R(N−k,N)via orthogonal complementationW↦→W ⊥(which
maps|p S|to|p [N]\S|up to a single global factor and preserves total positivity via alternating
column signs).
1.1 Origins and Prior Art
The extremal problem of minimizingE(W) =ρ(W) −1 connects two distinct research threads:
(i)Real error-correcting codes and positive Grassmannians.Berman, Gerasimenko,
and Zefirov [4] posed the minimax problem of minimizingE(W) = maxi<j ∆ij/min i<j ∆ij
overGr >0(2,N)for error-resilient real projection codes. Ogranovich [11] solved thek= 2
case for allN≥4, proving that the regularN-gon matrixC= (cos(jπ/N),sin(jπ/N)) N−1
j=0
minimizesE(W), yieldingρ >0(2,N) = sin(π/N)/sin(⌊N/2⌋π/N). To the best of our
knowledge, the higher-rank GrassmanniansGr>0(k,N)fork≥3and the systematic com-
parison betweenρ>0(k,N)andρ R(k,N)remained open.
(ii)Phase retrieval stability and the Balan–Wang conjecture.In real phase retrieval [1,
2, 6], a frameA∈R N×M at the minimal generic injectivity thresholdN= 2M−1has
bi-Lipschitz stability controlled by the minimalM-subset singular value
ωM(A) := min
S⊂[N]
|S|=M
σmin(AS),(2)
whereA S ∈R M×M denotes the submatrix of rows indexed byS. Balan and Wang [1]
(see also [2]) investigated the asymptotic decay ofsup AωM(A)over unit-row frames
a0,...,a 2M−2 ∈S M−1 , conjecturing universal exponential decayωM(A)≤Cβ M for con-
stantsC >0andβ∈(0,1). Proving uniform exponential decay over a rich, nonlinear,
high-dimensional family of real frames—and identifying where determinant-ratio methods
succeed versus fail—has remained open.
1.2 Summary of Main Results
We establish five main theorems:
Theorem 1. Universal Interlacing Positive Plücker Identity and Twisted Cyclic Shift
(Theorem 2.1 and Lemma 2.2).Over any commutative ringR, for ev-
ery(k−r)-subsetI⊂[N](r≥2) and every strictly interlacing2r-tuple
x1 < y1 <···< x r < yr (ory 1 < x1 <···< y r < xr) disjoint fromI, every
term on the right-hand side of the(r+1)-term Grassmann–Plücker exchange rela-
tion onpI∪XpI∪Y carries sign+1. Pairing this identity with the twisted cyclic shift
T(v0,...,v N−1 ) = (v1,...,v N−1 ,(−1) k−1v0)transfers the all-positive exchange re-
lation uniformly across every cyclic shiftS+t(t∈Z/NZ).
Theorem 2. Universal Positive-Grassmannian Plücker Conditioning Theorem (The-
orem 3.3).Forall1≤k≤N−1, everyW∈Gr >0(k,N), and everyS∈
([N]
k
)
,
the cyclic-orbit geometric meansG[S](W) := (∏N−1
t=0 pS+t(W)) 1/N satisfy
G[S](W)
p∗
S
≥ G[Smin](W)
p∗
Smin
, p ∗
S :=
∏
i<j
i,j∈S
sin
(π(j−i)
N
)
,
whereS min ={0,1,...,k−1}. Thus the cyclic-harmonic Vandermonde subspace
W(k,N)
harm ∈Gr >0(k,N)globally maximizesρonGr >0(k,N)for every(k,N), ex-
tending Ogranovich [11] fromk= 2to all1≤k≤N−1.
3

--- Page 4 ---
Theorem 3. Beatty–Sturmian Closed Form and Trilogarithmic Scaling Law (Theo-
rems 4.1 and 4.2).Discrete Karamata majorization proves thatp∗
S is maximized
at the Beatty–Sturmian subsetSBeatty ={⌊jN/k⌋: 0≤j < k}, yielding an ex-
plicit closed form forρ>0(k,N)for all(k,N)and the super-exponential scaling
law for every fixed aspect ratioα=N/k>1:
lim
k→∞
1
k2 lnρ>0(k,⌊αk⌋) =−Λ(α) :=− α2
4π2
(
ζ(3)−Re Li 3
(
e2πi/α))
=− α2
2π2
∞∑
n=1
sin2(πn/α)
n3 ,
with explicitO α(klnk)error control, exact Hodge-duality invariance(α−
1)2Λ(α/(α−1)) = Λ(α), and exact Apéry special valuesΛ(2) = 7ζ(3)
4π2 ,Λ(3) =
13ζ(3)
4π2 ,Λ(4) = 35ζ(3)
8π2 , andΛ(6) = 6ζ(3)
π2 .
Theorem 4. Balan–Wang Exponential Stability Bound onGr>0(M,2M−1)(Theo-
rem 5.1).For everyM≥2and every unit-row (ormax j ∥aj∥2 ≤1) totally
positive frameA∈Gr >0(M,2M−1),
ωM(A)≤
(
ρ>0(M,2M−1)
)1/M = exp
(
−7ζ(3)
4π2 M+O(lnM)
)
≈(0.80804···+o(1)) M,
confirming the Balan–Wang exponential stability bound unconditionally across the
M(M−1)-dimensional totally positive cellGr >0(M,2M−1), and more generally
ωM(A)≤exp(−Λ(α)M+O α(lnM))onGr >0(M,⌊αM⌋)for everyα>1.
Theorem 5. The Positive-vs-Real Grassmannian Conditioning Chasm (Theo-
rem 6.1).Whileρ R(2,N) =ρ >0(2,N)for allN≥4(andρ R(N−2,N) =
ρ>0(N−2,N)by Hodge duality), the minimal non-dual GrassmannianGr(3,6)
exhibits an exact separation:
ρ>0(3,6) = 1
3 < ϕ−1 =
√
5−1
2 =ρ R(3,6),
attained onGr R(3,6)by the6-vector regular icosahedron equiangular tight
frame [13] (whose20maximal minors take only the values±2ϕand±2ϕ 2 in
Z[ϕ]) and bounded above by one-index contraction toGrR(2,5). Asymptotically, a
Bartlett chi-squared negative-moment bound proveslim infk→∞1
k lnρR(k,⌊αk⌋)≥
−αln 2·H 2(1/α)− 1
2 (yieldingρ R(M,2M)≥( 1
4√e −o(1)) M ≈(0.15163...) M).
Comparing this probabilistic lower bound with the exact positive value shows
thatρ R(k,⌊αk⌋)/ρ>0(k,⌊αk⌋)≥exp(+Λ(α)k 2 −O α(klnk))diverges super-
exponentially.
2 Interlacing Positive Plücker Identity and Twisted Cyclic Shift
For anyk-subsetT⊂[N]written in strictly increasing ordert 1 < t2 <···< t k, let
pT(A) := det(v t1 ,...,v tk)denote the maximal minor of ak×NmatrixA= (v 0,...,v N−1 )
over a commutative ringR.
Theorem 2.1(Universal Interlacing Positive Plücker Identity).LetRbe any commutative ring,
A= (v0,...,v N−1 )∈R k×N,r≥2, andI⊂[N]a(k−r)-subset. LetX={x 1 <···<x r}and
Y={y 1 <···<y r}be disjointr-subsets of[N]\Ithat strictly interlace in[N], i.e., either
x1 <y1 <x2 <y2 <···<x r <yr ory 1 <x1 <y2 <x2 <···<y r <xr.(3)
4

--- Page 5 ---
Then every term of the(r+1)-term Grassmann–Plücker exchange relation swappingx1 = minX
intoYcarries a+1sign:
pI∪X(A)pI∪Y (A) =
r∑
j=1
pI∪((X\{x1})∪{yj})(A)pI∪((Y\{yj})∪{x1})(A).(4)
Proof.WriteI={i 1 <···< i k−r}. For any ordered sequenceu 1,...,u k ∈[N], write
D(u1,...,u k) := det(vu1 ,...,v uk). For anyZ={z 1 <···< z r}⊂[N]\I, define the merge-
inversion countinv(I,Z) :=|{(a,b)∈I×Z:a>b}|, so that
D(I,z1,...,z r) = (−1) inv(I,Z) pI∪Z(A).
By the standard(r+ 1)-term Grassmann–Plücker relation (vanishing of an alternating(k+ 1)-
form onRk applied tovx1 ,vy1 ,...,v yr after contractingI),
D(I,x1,x2,...,x r)D(I,y 1,...,y r) =
r∑
j=1
(−1)j−1 D(I,yj,x2,...,x r)D(I,x 1,y1,..., ˆyj,...,y r).
(5)
SetX j := (X\{x 1})∪{y j}andY j := (Y\{y j})∪{x 1}.
Step 1: ExactI-inversion cancellation.As multisets,X j⊔Yj =X⊔Yfor everyj. Therefore
inv(I,Xj) + inv(I,Yj) =
∑
z∈Xj⊔Yj
|{a∈I:a>z}|= inv(I,X) + inv(I,Y),
so(−1) inv(I,X)+inv(I,Y) = (−1)inv(I,Xj)+inv(I,Yj) cancels identically on both sides of (5).
Step 2: Internal sorting sign.Letτ j be the number of transpositions sorting(yj,x2,...,x r)
into increasing order, andσj the number sorting(x1,y1,..., ˆyj,...,y r).
•Case A (x1 <y1 <x2 <y2 <···<x r <yr):Sincex 2 <···<x j <yj <xj+1,τ j =j−1,
whilex 1 <y1 givesσj = 0. Hence(−1) j−1(−1)τj+σj = (−1)2(j−1) = +1.
•Case B (y 1 < x1 < y2 < x2 <···< y r < xr):Forj= 1,y 1 < x2 andx 1 < y2 give
τ1 =σ 1 = 0, so(−1) 0 = +1. Forj≥2,x 2 <···< x j−1 < yj < xj givesτ j =j−2, while
y1 <x1 <y2 givesσj = 1. Henceτj +σj =j−1and(−1) j−1(−1)τj+σj = +1.
Every term on the right-hand side carries sign+1, proving (4).
To transfer Theorem 2.1 acrossallcyclic shiftsS+twithout ever requiringx 1 +tmodNto
be the linear minimum ofX+t, we use Postnikov’s twisted cyclic shift operator [12]:
Lemma 2.2(Twisted Cyclic Shift Invariance).LetRbe a commutative ring andA=
(v0,v1,...,v N−1 )∈R k×N. Define thetwisted cyclic shift
T(A) :=
(
v1,v2,...,v N−1 ,(−1) k−1v0
)
∈R k×N.
Then for everyk-subsetU∈
([N]
k
)
and every integert≥0,
pU
(
Tt(A)
)
=p U+t(A),(6)
whereU+t:={(u+t) modN:u∈U}. In particular,TmapsGr >0(k,N)bijectively onto itself.
Proof.It suffices to checkt= 1, since (6) then follows by induction ont. WriteU={u1 <···<
uk}⊂[N].
•Ifu k < N−1, thenU+ 1 ={u 1 + 1<···< u k + 1}, and columnsu1,...,u k ofT(A)are
preciselyv u1+1,...,v uk+1 in the same order, sopU(T(A)) =p U+1 (A).
5

--- Page 6 ---
•Ifu k =N−1, thenU+ 1 ={0<u 1 + 1<···<u k−1 + 1}, while columnsu1,...,u k−1,N−1
ofT(A)are(v u1+1,...,v uk−1+1,(−1) k−1v0). Moving the last column(−1) k−1v0 left across
k−1columns multiplies the determinant by(−1) k−1, giving
pU(T(A)) = (−1) k−1 ·(−1) k−1 det(v0,vu1+1,...,v uk−1+1) =p U+1 (A).
Remark 2.3(Cyclic Shift Interlacing and Arbitrary-Shift Positivity).SupposeS∈
([N]
k
)
decom-
poses intor≥2maximal contiguous cyclic arcsA 1,...,A r ⊂Z/NZ. LetI:=S∩(S+ 1)(size
k−r),X:=S\(S+ 1)(therleft endpoints ofA 1,...,A r), andY:= (S+ 1)\S(therelements
immediately following the right endpoints ofA1,...,A r). In linear order on{0,...,N−1},X
andYstrictly interlace in Case A (x1 < y1 <···< x r < yr) if and only ifN−1/∈S, and in
Case B (y1 < x1 <···< y r < xr) if and only ifN−1∈S. (Indeed, ifN−1∈S, the arc
containingN−1either ends atN−1giving0∈Ybefore all elements ofX, or wraps past0so
its right-plus-one endpointy1 ∈Yprecedes the next arc’s left endpointx 1 ∈X.)
Moreover, if we first rotateScyclically so that a chosen arcA 1 begins atx 1 = 0∈S
(which forcesN−1/∈Sby maximality ofA 1), thenx1 = 0 = minXlies in Case A. Applying
Theorem 2.1 to the twisted-shifted matrixTt(A)and invoking Lemma 2.2 immediately yields,
foreveryshiftt∈{0,...,N−1},
pS+t(A)pS+t+1(A) =p S
(
Tt(A)
)
pS+1
(
Tt(A)
)
=
r∑
j=1
pTj+t(A)pUj+t(A),(7)
whereT j := (S\{0})∪{y j}andU j := ((S+ 1)\{y j})∪{0}.
3 Universal Positive-Grassmannian Plücker Conditioning Theo-
rem
For anyW∈Gr >0(k,N)and anyk-subsetS∈
([N]
k
)
, define itscyclic-orbit geometric mean
G[S](W) :=
(N−1∏
t=0
pS+t(W)
)1/N
>0,(8)
where[S]denotes theZ/NZ-orbit ofS. Notice thatG [S](W)is invariant under the positive torus
(R>0)N acting by column rescalingvj ↦→djvj up to the single global factor(∏N−1
j=0 dj)k/N, which
cancels in every ratioG[S]/G[T] .
Lemma 3.1(r-Term Geometric-Mean Superadditivity).For any positive real numbersCj,t >0
(1≤j≤r,0≤t≤N−1),


N−1∏
t=0
r∑
j=1
Cj,t


1/N
≥
r∑
j=1
(N−1∏
t=0
Cj,t
)1/N
,(9)
with equality if and only if for everyj, the ratioCj,t/∑r
ℓ=1 Cℓ,t is independent oft.
Proof.SetS t := ∑r
j=1 Cj,t >0andq j,t :=Cj,t/St >0, so ∑r
j=1 qj,t = 1for everyt. By AM–GM
applied to eachj,
r∑
j=1
(N−1∏
t=0
qj,t
)1/N
≤
r∑
j=1
1
N
N−1∑
t=0
qj,t = 1
N
N−1∑
t=0
r∑
j=1
qj,t = 1,
with equality iffqj,0 =···=q j,N−1 for everyj. Multiplying by( ∏N−1
t=0 St)1/N gives (9).
6

--- Page 7 ---
Lemma 3.2(Cyclic-Harmonic Vandermonde SubspaceW(k,N)
harm ∈Gr >0(k,N)).For all1≤k≤
N−1, setθ j := 2πj
N (j= 0,...,N−1) and define thek×Nreal matrixW (k,N)
harm by:
•For oddk= 2m+ 1: rows1,cos(θ j),sin(θj),...,cos(mθ j),sin(mθj).
•For evenk= 2m: half-integer harmonic rowscos((r− 1
2 )θj),sin((r− 1
2 )θj)forr= 1,...,m.
After multiplying row1by±1if necessary so thatdet(W (k,N)
harm )Smin >0, every maximal minor
satisfies
pS
(
W(k,N)
harm
)
= 2 (k
2)−⌊k/2⌋p∗
S >0, p ∗
S :=
∏
i<j
i,j∈S
sin
(π(j−i)
N
)
.(10)
In particular,W (k,N)
harm ∈Gr >0(k,N), and its Plücker coordinates are cyclically invariant:
pS+1(W(k,N)
harm ) =pS(W(k,N)
harm ).
Proof.Letz j :=e iθj =e 2πij/N. By Euler’s formula, the rows ofW(k,N)
harm are obtained from the
complex Vandermonde matrix(za
s)with consecutive exponentsa∈{− k−1
2 ,−k−1
2 + 1,..., k−1
2 }
via⌊k/2⌋independent2×2row-pair transformations
(1/2 1/2
−i/2i/2
)
of determinanti/2. Hence, up
to a single global phaseϵk ∈{±1,±i}independent ofS,
det
(
W(k,N)
harm
)
S =ϵ k2−⌊k/2⌋∏
s∈S
z−(k−1)/2
s
∏
u<v
u,v∈S
(zv −zu).
Sincezv−zu =ei(θv+θu)/2 ·2isin
(
θv−θu
2
)
and ∏
u<v∈S ei(θv+θu)/2 = ∏
s∈Sz(k−1)/2
s , allS-dependent
phase factors cancel identically. Becausesin(π(v−u)/N)>0for0≤u<v≤N−1, orienting
row1positively yields (10). For cyclic invariance, observe that underj↦→j+ 1, the columns
vj satisfyv j+1 =R kvj for an orthogonal rotationRk ∈SO(k)(withv N = (−1) k−1v0: peri-
odic for oddkand anti-periodic for evenk), soT(W (k,N)
harm ) =R kW(k,N)
harm . SincedetR k = 1,
Lemma 2.2 givesp S+1(W(k,N)
harm ) =p S(T(W(k,N)
harm )) =p S(W(k,N)
harm )(also evident directly from
sin(π(N−d)/N) = sin(πd/N)).
Theorem 3.3(Universal Positive-Grassmannian Plücker Conditioning Theorem).For all inte-
gers1≤k≤N−1, everyW∈Gr >0(k,N), and everyk-subsetS∈
([N]
k
)
,
G[S](W)
p∗
S
≥ G[Smin](W)
p∗
Smin
,(11)
whereSmin :={0,1,...,k−1}. Consequently,
ρ>0(k,N) = max
W∈Gr >0(k,N)
min|S|=k pS(W)
max|S|=k pS(W) = p∗
Smin
max|S|=k p∗
S
,(12)
attained at the cyclic-harmonic Vandermonde subspaceW(k,N)
harm ∈Gr >0(k,N).
Proof.FixW∈Gr >0(k,N)represented by ak×NmatrixAwith all maximal minors positive,
and define the orbit ratios
r[S] := G[S](W)/p∗
S
G[Smin](W)/p∗
Smin
>0,
sor [Smin] = 1. Letm:= min [S] r[S] >0andM:={[S] :r [S] =m}. We prove[Smin]∈M, which
impliesm= 1and hence (11).
Suppose for contradiction that[Smin]/∈M. Then every[S]∈Mdecomposes intor(S)≥2
maximal contiguous cyclic arcs inZ/NZ. Choose[S]∈Mminimizing the lexicographic pair
7

--- Page 8 ---
(r(S),ℓmin(S)), wherer:=r(S)≥2is the number of maximal arcs andℓ min(S)≥1is the length
of a shortest arc. Choose the representativeS∈[S]rotated so that a shortest maximal arcA1
begins at0, i.e.,A 1 ={0,1,...,ℓ min(S)−1}. BecauseA 1 is a maximal cyclic arc,N−1/∈S;
henceA1,A2,...,A r all lie strictly inside{0,...,N−2}without wraparound, with left endpoints
0 =x1 <x2 <···<x r and right-plus-one gap endpointsy1 <y2 <···<y r ≤N−1satisfying
0 =x1 <y1 <x2 <y2 <···<x r <yr (Case A of Theorem 2.1).
By (7) (combining Theorem 2.1 and Lemma 2.2), for everyt∈{0,...,N−1},
pS+t(A)pS+t+1(A) =
r∑
j=1
pTj+t(A)pUj+t(A),
whereT j := (S\{0})∪{y j}andU j := ((S+ 1)\{y j})∪{0}. Taking the geometric mean over
t= 0,...,N−1via Lemma 3.1 yields
G[S](W) 2 ≥
r∑
j=1
G[Tj](W)G[Uj](W).
By Lemma 3.2,W(k,N)
harm has cyclically invariant Plücker coordinates proportional top∗, so equality
holds in (7) forp∗:
(p∗
S)2 =
r∑
j=1
p∗
Tj p∗
Uj.
Dividingtheinequalityby(p ∗
S)2(G[Smin](W)/p∗
Smin )2 withpositiveweightsµ j :=p∗
Tjp∗
Uj/(p∗
S)2 >0
(∑r
j=1 µj = 1) gives
m2 =r 2
[S] ≥
r∑
j=1
µj r[Tj] r[Uj] ≥
r∑
j=1
µjm2 =m 2.
Hence equality holds in every summand, forcing[Tj]∈Mand[U j]∈Mfor allj= 1,...,r.
Sincer≥2, considerT 2 = (S\{0})∪{y 2}∈M:
•Subcase 1 (|A 1|= 1).Removing0eliminatesA 1 completely, while adjoiningy 2 extends
A2 by one element (either keepingA2 separate or merging it withA3 whenr≥3). Thus
r(T2)≤r−1<r, contradicting the minimality ofr.
•Subcase 2 (|A1|≥2).Removing0shrinksA 1 toA′
1 :={1,...,ℓ min(S)−1}of lengthℓ min(S)−
1≥1. The two cyclic neighbors ofA ′
1 inZ/NZare0andy 1 =ℓ min(S). Neither equals
y2:0 =x 1 < y1 < x2 < y2 ≤N−1. Thusy 2 is not adjacent toA′
1, soA ′
1 remains a
maximal arc ofT2 of lengthℓmin(S)−1. Adjoiningy 2 toA 2 either leavesr(T2) =r(with
ℓmin(T2)≤|A ′
1|< ℓmin(S)) or mergesA2 withA 3 whenr≥3(givingr(T 2) =r−1< r).
Both contradict the lexicographic minimality of(r(S),ℓmin(S)).
Therefore[S min]∈M, proving (11).
To deduce (12), note first that for everyW∈Gr>0(k,N)and everyS∈
([N]
k
)
,
ρ(W) = min|T|=k pT(W)
max|T|=k pT(W) ≤ G[Smin](W)
G[S](W) ≤ p∗
Smin
p∗
S
,
soρ(W)≤p ∗
Smin /max Sp∗
S. Finally, we verify thatmin|T|=k p∗
T =p∗
Smin , so thatW(k,N)
harm achieves
equality: for anyk-subsetT⊂Z/NZ, writelnp ∗
T = 1
2
∑k−1
r=1
∑k−1
i=0 f(di,r(T))as in (15) below,
wheref(x) := ln sin(πx/N)is strictly concave on(0,N). For eachr∈{1,...,k−1}, every
r-step cyclic chorddi,r(T)satisfies the box constraintr≤d i,r(T)≤N−k+r(asTcontains
at leastr−1elements strictly inside the forward arc andk−r−1elements strictly inside the
8

--- Page 9 ---
complementary arc) with fixed sum∑k−1
i=0 di,r(T) =rN. The contiguous arcSmin ={0,...,k−1}
realizes the unique box-extreme vector(r,...,r,N−k+r,...,N−k+r)(withk−rentries
equal torandrentries equal toN−k+r), which majorizes every other feasible vector in
[r,N−k+r] k ∩{∑ =rN}. By Karamata’s inequality [7],p ∗
T ≥p ∗
Smin for allT(with strict
inequality wheneverT /∈[Smin]). Henceρ(W (k,N)
harm ) =p∗
Smin /max Sp∗
S.
Remark 3.4(Non-Isolated Maximizers on the Positive Torus Orbit).While Theorem 3.3 proves
thatW (k,N)
harm achievesρ >0(k,N), the maximizer need not be isolated up to global scaling. For
instance, at(k,N) = (2,6), rescaling the even columns ofW (2,6)
harm by
√
tand the odd columns
by1/
√
tleaves all adjacent minorsp j,j+1 = 1and all antipodal minorsp j,j+3 = 2unchanged
while perturbing the intermediate minors topj,j+2 ∈ {
√
3t,
√
3/t}. Consequently, everyt∈
[
√
3/2,2/
√
3]along this one-parameter subgroup of the(R>0)6-torus orbit ofW(2,6)
harm attains the
exact optimumρ(W) = 1/2.
4 Beatty–Sturmian Maximizer and Trilogarithmic Scaling Law
We now evaluatemax|S|=k p∗
S in exact closed form for all(k,N)and derive the super-exponential
asymptotics.
Theorem 4.1(Beatty–Sturmian Exact Maximizer).For all integers1≤k≤N−1, the Beatty–
Sturmian subset
SBeatty :=
{⌊jN
k
⌋
:j= 0,1,...,k−1
}
maximizesp ∗
S overS∈
([N]
k
)
(uniquely up to cyclic shift). Hence
ρ>0(k,N) =
∏k−1
d=1 sin
(
πd
N
)k−d
∏
0≤i<j<k sin
(π(⌊jN/k⌋−⌊iN/k⌋)
N
).(13)
In particular, wheneverk|NwithN=mk(m≥2), the cyclotomic Vandermonde identity∏
0≤i<j<k 2 sin(π(j−i)/k) =k k/2 simplifies(13)to
ρ>0(k,mk) = 2(k
2)
kk/2
k−1∏
d=1
sin
(πd
mk
)k−d
.(14)
Proof.LetS={s 0 < s1 <···< s k−1}⊂Z/NZhave cyclic gapsg i := (si+1 −si) modN≥1
(i∈Z/kZ, ∑k−1
i=0 gi =N). For each stepr∈{1,...,k−1}, define ther-step cyclic chord lengths
di,r(S) :=
r−1∑
t=0
gi+tmodk ∈ {1,...,N−1}, i= 0,...,k−1.
Every unordered pair{sa,sb}⊂Sappears twice among(d i,r(S))i∈Z/kZ,1≤r≤k−1 (once asdand
once asN−d, withsin(π(N−d)/N) = sin(πd/N)). Hence
lnp∗
S = 1
2
k−1∑
r=1
k−1∑
i=0
f
(
di,r(S)
)
, f(x) := ln sin
(πx
N
)
.(15)
For each fixedr∈{1,...,k−1}, thekpositive integers(d i,r(S))k−1
i=0 have constant sumrN.
Becausef ′′(x) =−(π/N) 2 csc2(πx/N)<0on(0,N),fis strictly concave. By discrete Karamata
majorization [7], ∑k−1
i=0 f(di,r)is maximized over integer vectors summing torNif and only if
everydi,r ∈{⌊rN/k⌋,⌈rN/k⌉}.
9

--- Page 10 ---
ForS Beatty, extendings j :=⌊jN/k⌋to allj∈Nsatisfiess j+k =s j +N, so for every
i∈{0,...,k−1}andr∈{1,...,k−1},
di,r(SBeatty) =
⌊(i+r)N
k
⌋
−
⌊iN
k
⌋
=
⌊rN
k
⌋
+
⌊(iNmodk) + (rNmodk)
k
⌋
∈
{⌊rN
k
⌋
,
⌊rN
k
⌋
+ 1
}
,
which achieves the Karamata maximumsimultaneously for everyr= 1,...,k−1, proving (13).
(Moreover, anySachievingd i,r(S)∈{⌊rN/k⌋,⌈rN/k⌉}for allrhas balanced indicator word
inZ/NZof densityk/N, which is unique up to cyclic shift by the characterization of periodic
balanced/Christoffel words [9, Chapter 2]; this uniqueness is not needed for (13)–(14).)
WhenN=mk,S Beatty ={0,m,2m,...,(k−1)m}, sop ∗
SBeatty = 2−(k
2) ∏
0≤i<j<k |e2πij/k −
e2πii/k|= 2 −(k
2)|det(ωab)0≤a,b<k|= 2 −(k
2)kk/2 (sincek −1/2(ωab)is unitary), yielding (14).
Exact special evaluations follow directly from (13) (at(2,5)) and (14) (at(2,6),(3,6),(4,8)):
ρ>0(2,5) =ϕ −1, ρ >0(2,6) = 1
2, ρ >0(3,6) = 1
3, ρ >0(4,8) =
√
2−1
4 ≈0.10355339.
Theorem 4.2(Trilogarithmic Super-Exponential Scaling Law).For every fixed aspect ratio
α >1and any sequence of integersNk > kwith|N k −αk|≤C 0 (in particularNk =⌊αk⌋or
Nk = 2k−1),
lnρ>0(k,Nk) =−Λ(α)k 2 +Oα,C0 (klnk) (k→∞),(16)
where the positive scaling exponentΛ(α)is given by
Λ(α) :=−
∫1
0
(1−x) ln
(
2 sin
(πx
α
))
dx
= α2
4π2
(
ζ(3)−Re Li 3
(
e2πi/α))
= α2
2π2
∞∑
n=1
sin2(πn/α)
n3 .
(17)
Moreover,Λsatisfies exact Hodge-duality invariance(α−1) 2Λ
(
α
α−1
)
= Λ(α)for allα>1, and
evaluates in closed form in terms of Apéry’s constantζ(3)at rational multiples:
Λ(2) = 7ζ(3)
4π2 ≈0.21313920,Λ(3) = 13ζ(3)
4π2 ≈0.39582994,
Λ(4) = 35ζ(3)
8π2 ≈0.53284800,Λ(6) = 6ζ(3)
π2 ≈0.73076297.
Proof.Writeρ >0(k,N) =
(∏k−1
d=1(2 sin(πd/N))k−d)
/
(∏
0≤i<j<k 2 sin(π(sj −si)/N)
)
wheres j =
⌊jN/k⌋.
Step 1: Denominator bound isO α(klnk).Using the cyclic-chord decomposition (15) for
SBeatty, the symmetryd i,k−r(SBeatty) =N−d i+rmodk,r (SBeatty)andsin(π(N−x)/N) =
sin(πx/N)yield
ln
(
2(k
2)p∗
SBeatty
)
= 1
2
k−1∑
r=1
k−1∑
i=0
ln
(
2 sin
(πdi,r
N
))
.
By Theorem 4.1,d i,r ∈ {⌊rN/k⌋,⌈rN/k⌉}, sou i,r :=d i,r/Nandv r :=r/ksatisfy|u i,r −
vr|≤1/N. For1≤r≤⌊k/2⌋andklarge enough thatN≥k+ 1, bothu i,r andv r lie in
[r/(2k),1−r/(2k)](sinced i,r ≥⌊rN/k⌋≥randN−d i,r ≥k−r≥r). On[t,1−t](t∈(0,1/2]),
|d
dx ln sin(πx)|=π|cot(πx)|≤1/t. Applying the mean-value theorem to each pair(u i,r,vr)and
usingr↔k−rsymmetry gives
⏐⏐⏐⏐⏐⏐
∑
0≤i<j<k
ln
(
2 sin
(π(sj −si)
N
))
−
∑
0≤i<j<k
ln
(
2 sin
(π(j−i)
k
))⏐⏐⏐⏐⏐⏐
≤
⌊k/2⌋∑
r=1
k−1∑
i=0
1
N ·2k
r
≤ 2k2
N (1 + lnk) =O α(klnk).
10

--- Page 11 ---
Since the second sum is the exact cyclotomic Vandermondeln(kk/2) = 1
2 klnk, the entire denom-
inator contributesOα(klnk)tolnρ >0(k,Nk).
Step 2: Numerator perturbation and Riemann-sum singularity control.WriteNk =αk+δ k
with|δ k| ≤C0. For1≤d≤k−1andksufficiently large, bothd/N k andd/(αk)lie in
[c1d/k,1−c 2]for positive constantsc 1,c2 depending only on(α,C 0), and|d/Nk −d/(αk)|≤
C0d/(αkNk). Since| d
dx ln sin(πx)|≤C 3/xon(0,1−c 2], each summand(k−d) ln(2 sin(πd/Nk))
differs from(k−d) ln(2 sin(πd/(αk)))by at mostk· C0d
αkNk
·C3k
c1d =O α,C0 (1); summing over
1≤d≤k−1produces an errorO α,C0 (k).
Next, setg(x) := (1−x) ln(2 sin(πx/α))on(0,1]andx 0 := min(1,α/2).
•On(0,x 0], decomposeg(x) =g 1(x) +g2(x)whereg 1(x) := ln(2 sin(πx/α))is strictly increas-
ing andg2(x) :=−xln(2 sin(πx/α))is continuous on[0,x 0]with finite total variationVα <∞
(sinceg ′
2(x) =−ln(2 sin(πx/α))−(πx/α) cot(πx/α)is integrable on(0,x 0]). By monotone
Riemann-sum sandwiching ong1,
⏐⏐⏐⏐⏐⏐
1
k
⌊x0k⌋∑
d=1
g1
(d
k
)
−
∫x0
1/k
g1(x)dx
⏐⏐⏐⏐⏐⏐
≤ |g1(x0)|+|g 1(1/k)|
k =O α
(lnk
k
)
,
and
⏐⏐⏐
∫1/k
0 g1(x)dx
⏐⏐⏐=Oα(lnk
k ). For the bounded-variation partg2, the Riemann-sum error is
at mostVα/k=O α(1/k).
•On[x 0,1](nonempty only when1<α<2),gisC 1 with bounded derivative, so the Riemann-
sum error isOα(1/k).
Multiplying byk2 yields ∑k−1
d=1(k−d) ln(2 sin(πd/Nk)) =k2 ∫1
0 g(x)dx+O α,C0 (klnk), establish-
ing (16).
Step 3: Exact trilogarithmic evaluation.Integrating theL 1(0,2π)Fourier series
ln(2 sin(θ/2)) =−∑∞
n=1
cos(nθ)
n atθ= 2πx/αagainst(1−x)∈L ∞(0,1)via
∫1
0 (1−x) cos(ωx)dx=
1−cosω
ω2 = 2 sin2(ω/2)
ω2 (ω= 2πn/α) gives
Λ(α) = α2
4π2
∞∑
n=1
1−cos(2πn/α)
n3 = α2
4π2
(
ζ(3)−Re Li 3
(
e2πi/α))
= α2
2π2
∞∑
n=1
sin2(πn/α)
n3 .
Hodge-duality invariance follows directly fromsin2(πn(1−1/α)) = sin 2(πn/α):
(α−1) 2Λ
( α
α−1
)
= (α−1) 2 ·(α/(α−1)) 2
2π2
∞∑
n=1
sin2(πn(α−1)/α)
n3 = Λ(α).
Finally, the classical distribution identities forLi 3 at roots of unity [8] (Li3(−1) =− 3
4 ζ(3),
Re Li3(e2πi/3) =−4
9 ζ(3),Re Li 3(i) =− 3
32 ζ(3),Re Li 3(eπi/3) = 1
3 ζ(3)) give the four exact Apéry
values.
5 Balan–Wang Exponential Stability Bound onGr>0(M,2M−1)
We now apply Theorems 3.3–4.2 to real phase retrieval stability [1, 2]. LetA∈RN×M have rows
a0,...,a N−1 ∈R M withmax 0≤j<N ∥aj∥2 ≤1(in particular, unit-norm frame vectors∥aj∥2 = 1).
We sayAistotally positive(A∈Gr >0(M,N)) if its transposeA⊤∈R M×N has allM×Mminors
strictly positive (equivalently, all nonzero with consistent orientation up to a fixed leftGLM(R)
action).
11

--- Page 12 ---
Theorem 5.1(Balan–Wang Exponential Stability Bound onGr >0(M,2M−1)).For every
integerM≥2and every totally positive frameA∈R (2M−1)×M withmax j ∥aj∥2 ≤1,
ωM(A) := min
S⊂[2M−1]
|S|=M
σmin(AS)≤
(
ρ>0(M,2M−1)
)1/M = exp
(
−7ζ(3)
4π2 M+O(lnM)
)
.(18)
Explicitly, for everyM≥2,
ωM(A)≤


∏M−1
d=1 sin
(
πd
2M−1
)M−d
∏
0≤i<j<M sin
(π(⌊j(2M−1)/M⌋−⌊i(2M−1)/M⌋)
2M−1
)


1/M
,(19)
with asymptotic exponential baseexp(−7ζ(3)
4π2 )∈[0.80804365,0.80804366]<1. More generally,
for every fixed oversampling ratioα >1and every totally positive frameA∈Gr >0(M,⌊αM⌋)
withmax j ∥aj∥2 ≤1,ω M(A)≤exp(−Λ(α)M+O α(lnM)).
Proof.For everyM-subsetS⊂[2M−1], letσ 1(AS)≥···≥σ M(AS) =σ min(AS)>0be the
singular values ofAS. Then
σmin(AS)M ≤
M∏
i=1
σi(AS) =|det(A S)|=p S(A).
Meanwhile, by Hadamard’s inequality, for everyM-subsetT⊂[2M−1],
pT(A) =|det(A T)| ≤
∏
j∈T
∥aj∥2 ≤1.
Combining these two inequalities with Theorem 3.3 gives
ωM(A)M = min
|S|=M
σmin(AS)M ≤min
|S|=M
pS(A) =ρ(A)·max
|T|=M
pT(A)≤ρ >0(M,2M−1).
TakingM-throotsandsubstitutingTheorems4.1and4.2atα= 2(withN M = 2M−1 = 2M−1,
C0 = 1) yields (18) and (19); the identical argument applies toN=⌊αM⌋for anyα>1.
Remark 5.2.At the critical thresholdN= 2M−1, every partition[2M−1] =S⊔T
places at leastMrows in one part and at mostM−1rows (henceσ min = 0) in the other,
soω M(A)coincides identically with the Balan–Wang complement-property stability constant
minS⊔T=[2M−1] max(σmin(AS),σmin(AT))[1]. Theorem 5.1 establishes exponential decay uni-
formly across theM(M−1)-dimensional totally positive cellGr >0(M,2M−1). The full real
Balan–Wang conjecture over arbitrary (non-positive) oriented matroids remains open, and Sec-
tion 6 explains why the determinant-ratio mechanism cannot cross fromGr>0 toGr R.
6 The Positive-vs-Real Grassmannian Conditioning Chasm
Does restricting from the full real GrassmannianGr R(k,N)to the positive Grassmannian
Gr>0(k,N)restrict achievable Plücker conditioning? We prove a sharp dichotomy: there is
zero separation fork= 2(andk=N−2), an exact finite separation opens at the minimal
non-dual dimensionGr(3,6), and asymptotically a super-exponential separation dividesρR from
ρ>0.
Theorem 6.1(Positive-vs-Real Grassmannian Conditioning Chasm).
(a)Zero Separation fork= 2andk=N−2.For allN≥4,
ρR(2,N) =ρ >0(2,N) =ρ R(N−2,N) =ρ >0(N−2,N) = sin(π/N)
sin(⌊N/2⌋π/N) .
12

--- Page 13 ---
(b)First Exact Separation onGr(3,6).At the minimal Grassmannian not dual tok≤2,
ρ>0(3,6) = 1
3 < ϕ−1 =
√
5−1
2 =ρ R(3,6),(20)
with exact ratioρR(3,6)/ρ>0(3,6) = 3(
√
5−1)
2 ≈1.854102. The real optimumϕ−1 is attained
by the regular icosahedron frameVico ∈R 3×6.
(c)Asymptotic Super-Exponential Separation.For every fixed aspect ratioα >1and
Nk :=⌊αk⌋,
lim inf
k→∞
1
klnρR(k,Nk)≥ −αln 2·H 2
(1
α
)
−1
2,(21)
whereH2(p) :=−plog 2 p−(1−p) log 2(1−p). In particular, atα= 2,
ρR(M,2M)≥
( 1
4√e −o(1)
)M
≈(0.15163266...) M,
ρ>0(M,2M) = exp
(
−7ζ(3)
4π2 M2 +O(MlnM)
)
,
(22)
soρ R(M,2M)/ρ >0(M,2M)≥exp
(
+7ζ(3)
4π2 M2 −O(MlnM)
)
(and in general
ρR(k,⌊αk⌋)/ρ>0(k,⌊αk⌋)≥exp(+Λ(α)k 2 −Oα(klnk))) diverges super-exponentially.
Proof.Part (a).LetW∈Gr R(2,N)haveρ(W)>0, represented byNpairwise non-collinear
vectorsv0,...,v N−1 ∈R 2 \{0}. Negating any columnvj ↦→−vj leaves every|pij|=|det(v i,vj)|
invariant, so we may assume everyvj lies in the half-open upper half-plane{r(cosθ,sinθ) :r >
0,0≤θ < π}. Permuting the columns into strictly increasing polar angle0≤θ 0 < θ1 <···<
θN−1 < πleavesρ(W)unchanged and guaranteesdet(v i,vj) =∥v i∥∥vj∥sin(θj −θi)>0for all
i < j, placing the resulting matrix inGr>0(2,N). Thusρ R(2,N) =ρ >0(2,N); the equality for
k=N−2follows by Hodge duality.
Part(b).Thatρ >0(3,6) = 1/3isaspecialcaseofTheorem4.1. (Italsoadmitsadirectthree-
line zero-division proof from the four cyclic-orbit geometric meansa:=G[{0,1,2}],b1 :=G[{0,1,3}],
b2 :=G [{0,1,4}],c:=G [{0,2,4}] onGr >0(3,6), which satisfyb 1c≥ab 1 +b2
2,b 2c≥ab 2 +b2
1, and
b1b2 ≥a 2 +acvia Lemma 3.1 applied to the 3-term Plücker relations: adding the first two
gives(b 1 +b2)(c−a)≥b 2
1 +b2
2 ≥ 1
2 (b1 +b2)2, hence2(c−a)≥b 1 +b2, and squaring yields
4(c−a) 2 ≥(b1 +b2)2 ≥4b1b2 ≥4(a2 +ac), i.e.,c(c−3a)≥0, soc≥3a.)
FortheupperboundonGr R(3,6): letW∈Gr R(3,6)havefullspark(ρ(W)>0). Fixingindex
0∈[6]and restricting to the
(5
2
)
= 10triples containing0produces a subspaceW/{0}∈Gr R(2,5)
whose Plücker coordinates areq{i,j}=p{0,i,j}(W). Therefore
ρ(W) = min|S|=3 |pS(W)|
max|S|=3 |pS(W)| ≤ min1≤i<j≤5 |p{0,i,j}(W)|
max1≤i<j≤5 |p{0,i,j}(W)| =ρ(W/{0})≤ρ R(2,5) = sin(π/5)
sin(2π/5) =ϕ −1.
For the lower bound onGrR(3,6), consider the3×6regular icosahedron frame [13] with
columns corresponding to the six antipodal vertex pairs of the regular icosahedron overZ[ϕ]
(ϕ2 = 1 +ϕ):
Vico :=


0 0 1 1ϕ−ϕ
1 1ϕ−ϕ0 0
ϕ−ϕ0 0 1 1

.(23)
Direct computation of all
(6
3
)
= 20maximal minors overZ[ϕ](Table 1, which satisfies all30
Grassmann–Plücker relations identically) shows that exactly10minors equal±2ϕand exactly
10minors equal±2ϕ 2. Henceρ(Vico) = (2ϕ)/(2ϕ2) =ϕ−1, provingρR(3,6) =ϕ −1. (In oriented-
matroid terms [5],Vico represents the non-alternating rank-3icosahedral chirotope, which cannot
be reoriented or permuted intoGr>0(3,6).)
13

--- Page 14 ---
Part (c).LetA∈R k×Nk have i.i.d.N(0,1)entries, whereN k =⌊αk⌋.
Upper bound onmax |S|=k |detA S|.Each columna j ∈R k has∥a j∥2
2 ∼χ 2
k. For any fixed
δ >0, the standard Chernoff bound forχ2
k givesP(∥aj∥2
2 >(1 +δ)k)≤exp(− k
2 (δ−ln(1 +δ))).
By a union bound over allNk =⌊αk⌋columns,
P
(
∃j∈[N k] :∥aj∥2 >
√
(1 +δ)k
)
≤αkexp
(
−k
2
(
δ−ln(1 +δ)
))
→0.
On the complementary event, Hadamard’s inequality yields
max
|S|=k
|detA S| ≤max
|S|=k
∏
j∈S
∥aj∥2 ≤
(
(1 +δ)k
)k/2.(24)
Lower bound onmin |S|=k |detA S|.Fix anyk-subsetS∈
([Nk]
k
)
. By Bartlett’s decomposi-
tion [3, 10],|detA S|2 d= ∏k
i=1 Zi, whereZi ∼χ 2
i are mutually independent. Fix anyθ∈(0,1).
SinceE[Z −θ/2
i ] = 2 −θ/2Γ((i−θ)/2)/Γ(i/2)<∞(finite even ati= 1since(1−θ)/2>0),
independence yields
E
[
|detA S|−θ]
= 2 −kθ/2
k∏
i=1
Γ
(i−θ
2
)
Γ
(i
2
).
By Stirling’s formula,ln Γ((i−θ)/2)
Γ(i/2) =−θ
2 ln
(
i
2
)
+Oθ
(
1
i
)
fori≥2. Summing overi= 1,...,k
gives
ln
(
kkθ/2 E[|detA S|−θ]
)
= kθ
2 lnk− kθ
2 ln 2−θ
2
(
klnk−k−kln 2
)
+Oθ(lnk)
= θ
2 k+O θ(lnk).
Applying Markov’s inequality and a union bound over all
(Nk
k
)
≤2 αH2(1/α)k subsets att k :=
εkkk/2 yields
P
(
∃S∈
(
[Nk]
k
)
:|detA S|≤t k
)
≤
(
Nk
k
)
tθ
kE
[
|detA S|−θ]
≤exp
(
k
(
αln 2·H 2(1/α) +θlnε+ θ
2
)
+Oθ(lnk)
)
.
Choosing anyεwithlnε<− 1
θαln 2·H 2(1/α)−1
2 , this failure probability vanishes exponentially
ink. Intersecting with (24), there existsA∈R k×Nk withρ(A)≥(ε/
√
1 +δ) k for all sufficiently
largek. Lettingδ→0 + andθ→1 −establishes (21); settingα= 2(2H 2(1/2) = 2,e−2 ln 2−1/2 =
1
4√e) and dividing by Theorem 4.2 gives (22) and theexp(+Λ(α)k2 −Oα(klnk))divergence.
Table 1: Exact machine-verified certification of all20maximal minors of the regular icosahedron
frameV ico ∈R 3×6 in (23) overZ[ϕ](ϕ 2 = 1 +ϕ). Ten minors equal±2ϕand ten equal±2ϕ 2,
satisfying all30Grassmann–Plücker relations identically and attainingρR(3,6) =ϕ −1 >1/3 =
ρ>0(3,6).
TripleSdet(V ico)S TripleSdet(V ico)S TripleSdet(V ico)S TripleSdet(V ico)S
{0,1,2} −2ϕ{0,2,4} −2ϕ 2 {1,2,3}+2ϕ 2 {1,4,5} −2ϕ
{0,1,3} −2ϕ{0,2,5}+2ϕ {1,2,4}+2ϕ{2,3,4} −2ϕ
{0,1,4} −2ϕ 2 {0,3,4}+2ϕ {1,2,5} −2ϕ 2 {2,3,5} −2ϕ
{0,1,5}+2ϕ 2 {0,3,5} −2ϕ 2 {1,3,4} −2ϕ 2 {2,4,5} −2ϕ 2
{0,2,3} −2ϕ 2 {0,4,5} −2ϕ {1,3,5}+2ϕ{3,4,5}+2ϕ 2
14

--- Page 15 ---
2 3 4 5 6 7 8 9 10 11 12
−10
−5
0 Gr(3,6)chasm: 1
3 →ϕ−1 (1.854×)
Super-exponential crossover (M≈10.3)
DimensionM(balanced GrassmannianGr(M,2M))
log10 ρ(M,2M)
Super-Exponential Positive-vs-Real Grassmannian Conditioning Chasm onGr(M,2M)
Exactlog 10 ρ>0(M,2M)(Thm. 4.1) Apéry law− 7ζ(3)
4π2 ln 10M2
Real Bartlett boundMlog 10
(
1
4√e
)
Exactlog 10 ρR(M,2M)(M= 2,3)
Figure 1: Comparison oflog 10 ρ>0(M,2M)(quadratic decay governed by Apéry’s con-
stant− 7ζ(3)
4π2 ln 10M2) against the single-exponential real-Grassmannian Bartlett lower bound
Mlog 10( 1
4√e)and the exactGr(3,6)icosahedral separation 1
3 <ϕ−1.
1 1.5 2 2.5 3 3.5 4 4.5 5 5.5 60
0.2
0.4
0.6
0.8
13ζ(3)
16π2
7ζ(3)
4π2
13ζ(3)
4π2
35ζ(3)
8π2
6ζ(3)
π2
Aspect ratioα=N/k
Scaling exponentΛ(α)
Universal Trilogarithmic ExponentΛ(α) = α2
4π2 (ζ(3)−Re Li 3(e2πi/α))
ExactΛ(α)(Theorem 4.2)
Exact Apéry rational-ζ(3)points
Figure 2: The universal trilogarithmic scaling exponentΛ(α)across aspect ratiosα=N/k∈
(1,6], marking exact closed-form Apéry values atα= 3/2,2,3,4,6. Notice Hodge-duality reflec-
tion betweenα= 3/2andα= 3:(3−1) 2Λ(3/2) = Λ(3).
15

--- Page 16 ---
7 Formal Lean 4.36.0 and AST-Pure Zero-Float Verification
To provide machine-checked assurance alongside our analytic proofs, the companion repos-
itory (https://github.com/lluiseriksson/positive-grassmannian-plucker-chasm) con-
tains two independent verification suites executed on GitHub Actions CI:
1.StandaloneLean4.36.0Formalization(lean/PositiveGrassmannianChasmCore.lean).
Compiled under-DwarningAsError=truewith zero external dependencies, zerosorry, zero
Classical.choice, zeroLean.ofReduceBool, and zeroLean.trustCompiler, formally
proving 16 core theorems (Table 2): ther= 2andr= 3(standard and wraparound)
Universal Interlacing Positive Plücker Identities over an arbitrary commutative ring
CommRingLike Rvia Cramer’s3×3identity; the twisted cyclic shift invariance lemmas
(twisted_shift_k2_wrap,twisted_shift_k3_wrap); zero-division ordered-domain proofs
ofρ >0(2,5)≤ϕ −1,ρ >0(2,6)≤1/2,ρ >0(3,6)≤1/3, and the strict chasmϕ <2<3; the
binary convex minimum-propagation step; exactZ[ϕ]certification of all20icosahedron
minors (10of magnitude2ϕ,10of magnitude2ϕ 2); the universal Beatty–Sturmian gap
balance theorem for allk >0,N,i,r∈N; lexicographic arc-descent termination; and
kernel-decided rational brackets on7ζ(3)
4π2 and 1
3 <ϕ−1.
2.AST-PureZero-FloatPythonVerifier(scripts/verify_positive_grassmannian_chasm.py).
Self-audited via Python’sastmodule (ZERO_FLOAT_AST_CLEAN: zero float literals, zero
float()calls, zero floating-point imports). Using exactfractions.FractionGaus-
sian elimination, it certifies all520multi-arc instances of Theorem 2.1 across7to-
tally positive Cauchy Grassmannians (Gr >0(2,6)throughGr >0(5,10),574positive
minors, exact residual0), verifies all20icosahedral minors and all30Grassmann–
Plücker relations onV ico inZ[ϕ], certifies the explicit integer3×7witnessM 20 with
ρ(M20) = 3/10, verifies strict Beatty uniqueness for allN≤10via rigorous rational
interval arithmetic, and certifies the exact outward-roundedM-th root Balan–Wang
bounds in Table 3,Λ(α)atα∈ {3/2,2,3,4,6},exp(−Λ(2))∈[0.80804365,0.80804366],
and 1
4√e ∈[0.15163266,0.15163267](5/5 pytest, deterministicmaster_sha256:
8fb81ccf32341e563762fd8881c471c2a89b5fc4a0f226904bd41c97866f24e3).
Scope boundary.The Lean 4 formalization machine-checks the finite-rank algebraic iden-
tities (r= 2,3), twisted cyclic shift lemmas (k= 2,3), ordered-domain inequalities,Z[ϕ]icosahe-
dral minor census, and Beatty/descent combinatorial lemmas; the arbitrary-rank analytic steps
(Lemma 3.1, Lemma 3.2, Riemann-sum singularity control in Theorem 4.2, and Bartlett Stirling
asymptotics in Theorem 6.1(c)) are proved by hand in Sections 2–6 and cross-checked by exact
rational interval arithmetic.
8 Open Problems
Our results reveal three natural open problems connecting Grassmannian geometry, oriented
matroids, and phase retrieval stability:
Open Problem 8.1(Exact Values and Asymptotic Exponent ofρR(k,N)).Determine the exact
value ofρR(3,7). The explicit integer matrix
M20 :=


20 0 0−12 6 14−6
0 20 0 6 14 10 15
0 0 20−17 20−6 12

 ∈Z 3×7
has all35maximal minors bounded between2400and8000(certified in exact integer arithmetic
by our verification suite), provingρR(3,7)≥ 3
10 = 0.30>0.24698≈ρ >0(3,7). More generally,
16

--- Page 17 ---
Table 2: Summary of all 16 standalone Lean 4.36.0 theorems formally audited with zerosorry,
zeroClassical.choice, zeroLean.ofReduceBool, and zeroLean.trustCompiler.
Lean 4 Theorem Identifier Mathematical Content Axioms Used
plucker_interlacing_r23-term positive interlacing identity over
CommRingLike R
[propext]
plucker_interlacing_r34-term positive interlacing identity (r= 3)
via Cramer’s rule
[propext]
plucker_interlacing_r3_wrapWraparound ordering (y 1 <x1 <...) pos-
itive identity
[propext]
twisted_shift_k2_wrapTwisted cyclic shift Plücker invariance for
k= 2
[propext]
twisted_shift_k3_wrapTwisted cyclic shift Plücker invariance for
k= 3
[propext]
gr25_golden_ratio_boundZero-division ordered-domain proof of
ρ>0(2,5)≤ϕ −1
[propext]
gr26_half_boundZero-division ordered-domain proof of
ρ>0(2,6)≤1/2
[propext]
gr36_positive_one_third_boundPure 3-line polynomial proof ofρ >0(3,6)≤
1/3
[propext]
golden_ratio_lt_threeStrict chasmϕ <2<3( 1
3 < ϕ−1) in
OrderedDomain R
[propext]
minimum_propagation_binaryConvex-combination propagation of mini-
mizers in descent
[propext]
ZPhi.icosahedron_minor_count_smallExactly10minors ofV ico equal±2ϕinZ[ϕ][propext]
ZPhi.icosahedron_minor_count_largeExactly10minors ofV ico equal±2ϕ 2 in
Z[ϕ]
[propext]
ZPhi.icosahedron_all_20_minors_two_valuedAll20minors ofV ico lie in{±2ϕ,±2ϕ 2}[propext]
beatty_gap_balance⌊rN/k⌋ ≤ ⌊(i+r)N/k⌋ − ⌊iN/k⌋ ≤
⌊rN/k⌋+ 1
[propext, Quot.sound]
arc_descent_lexLexicographic descent of(r,ℓ min)forr≥2[propext, Quot.sound]
apery_and_chasm_rational_bracketsExact integer brackets for 7ζ(3)
4π2 and 1
3 <
ϕ−1
[](none)
Table 3: Exact Beatty–Sturmian maximizers, zero-float rational interval brackets forρ>0(k,N),
and exact outward-certifiedM-th root Balan–Wang upper bounds(ρ>0(M,2M−1)) 1/M.
Grassmannian Beatty SubsetS Beatty Exactρ >0(k,N)Bracket (8 digits) Exact Form / Certified BW Bound
Gr>0(2,5){0,2}[0.61803398,0.61803399]ϕ −1 (dual(3,5):ω 3 ≤0.85180)
Gr>0(2,6){0,3}[0.50000000,0.50000000] 1/2(equalsρ R)
Gr>0(3,6){0,2,4}[0.33333333,0.33333334] 1/3<ϕ −1 =ρR(3,6)
Gr>0(3,7){0,2,4}[0.24697960,0.24697961]Hodge dual of(4,7)
Gr>0(4,7){0,1,3,5}[0.24697960,0.24697961]Certifiedω 4 ≤0.70497
Gr>0(4,8){0,2,4,6}[0.10355339,0.10355340] (
√
2−1)/4
Gr>0(5,9){0,1,3,5,7}[0.06417777,0.06417778]Certifiedω 5 ≤0.57741
Gr>0(5,10){0,2,4,6,8}[0.02111456,0.02111457]BalancedM= 5
Gr>0(6,11){0,1,3,5,7,9}[0.01086355,0.01086356]Certifiedω 6 ≤0.47062
Gr>0(6,12){0,2,4,6,8,10}[0.00282044,0.00282045]BalancedM= 6
17

--- Page 18 ---
determine the exact real-Grassmannian linear exponent
cR(α) := lim
k→∞
1
klnρR(k,⌊αk⌋).
Theorem 6.1(c) provescR(2)≥−ln(4 √e)≈−1.8863. Doesc R(2)equal a sharp constant at-
tainable by Paley/conference equiangular tight frames or Hadamard-bordered designs, and does
ρR(M,2M)decay strictly exponentially (cR(2)<0)?
Open Problem 8.2(Oriented-Matroid Threshold for the Super-Exponential Barrier).For a
uniform rank-krealizable oriented matroidχon[N], letρ χ := sup W∈Gr χ(k,N) ρ(W). Theo-
rem 4.2 showsρχ = exp(−Θ(k2))whenχis the alternating (totally positive) matroid, while
Theorem 6.1(c) showsmaxχρχ = exp(−O(k)). Which combinatorial invariant ofχ(such as the
minimum number of mutation flips from the alternating matroid, or the size of the largest totally
positive minor) governs the transition fromexp(−Θ(k2))toexp(−Θ(k))?
Open Problem 8.3(Extending the Balan–Wang Stability Bound Beyond Positive Oriented
Matroids).Theorem 5.1 proves exponential decay ofωM(A)unconditionally onGr >0(M,2M−
1)becauseρ >0(M,2M−1) 1/M decays exponentially inM. On the full real Grassmannian
GrR(M,2M−1), deleting a single column from aM×2Mmatrix can only keep or increase
min|pS|/max|p S|, so monotonicityρR(M,2M−1)≥ρ R(M,2M)combined with Theorem 6.1(c)
shows thatρ R(M,2M−1) 1/M doesnotdecay to0(it stays bounded below by 1
4√e −o(1)).
Consequently, any proof of the full real Balan–Wang conjecture onGrR(M,2M−1)cannot
proceed solely via the Plücker ratioρ(A)plus Hadamard’s inequality—it must exploit the gap
betweenσmin(AS)and|detA S|1/M or a sub-Hadamard boundmax|T|=M |detA T|≪1forced by
overlapping rows. Can an explicit sub-Hadamard determinant inequality close this gap?
Acknowledgments
This manuscript, its standalone Lean 4.36.0 formalization, and its AST-pure zero-float Python
verification suite were developed by Lluis Eriksson using Google Antigravity as an autonomous
mathematical research and formal verification assistant. All theorems, proofs, and software
artifacts were audited and verified through automated formal compilation and exact rational
computation.
References
[1] Radu Balan and Yang Wang. Invertibility and robustness of phaseless reconstruction.Ap-
plied and Computational Harmonic Analysis, 38(3):469–488, 2015.
[2] Afonso S. Bandeira, Jameson Cahill, Dustin G. Mixon, and Aaron A. Nelson. Saving phase:
Injectivity and stability for phase retrieval.Applied and Computational Harmonic Analysis,
37(1):106–125, 2014.
[3] M. S. Bartlett. On the theory of statistical regression.Proceedings of the Royal Society of
Edinburgh, 53:260–283, 1933.
[4] S. D. Berman, B. P. Gerasimenko, and V. N. Zefirov. Detection and estimation of the
largest error in the determination of a vector by the projection method.Problems of Bionics,
38(ii):43–50, 1987. In Russian; cited in Ogranovich (2020).
[5] Anders Björner, Michel Las Vergnas, Bernd Sturmfels, Neil White, and Günter M. Ziegler.
Oriented Matroids, volume 46 ofEncyclopedia of Mathematics and its Applications. Cam-
bridge University Press, Cambridge, 2nd edition, 1999.
18

--- Page 19 ---
[6] Aldo Conca, Dan Edidin, Milena Hering, and Cynthia Vinzant. An algebraic character-
ization of injectivity in phase retrieval.Applied and Computational Harmonic Analysis,
38(2):346–356, 2015.
[7] G. H. Hardy, J. E. Littlewood, and G. Pólya.Inequalities. Cambridge University Press,
Cambridge, 1934.
[8] Leonard Lewin.Polylogarithms and Associated Functions. North-Holland, New York, 1981.
[9] M. Lothaire.Algebraic Combinatorics on Words, volume 90 ofEncyclopedia of Mathematics
and its Applications. Cambridge University Press, Cambridge, 2002.
[10] Robb J. Muirhead.Aspects of Multivariate Statistical Theory. John Wiley & Sons, New
York, 1982.
[11] Vadim Ogranovich. The regular polygon minimizes the ratio of plücker coordinates on the
positive grassmannian, 2020.
[12] Alexander Postnikov. Total positivity, grassmannians, and networks, 2006.
[13] Thomas Strohmer and Robert W. Heath. Grassmannian frames with applications to coding
and communication.Applied and Computational Harmonic Analysis, 14(3):257–275, 2003.
19
