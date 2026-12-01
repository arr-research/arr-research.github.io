# Non-Abelian Gauge-Covariant Brouwer Theory: Universal d-Independent k^(4/3) Bounds, Clifford-Radon-Hurwitz Bott Periodicity, and Strict Gauge-Rank Non-Monotonicity

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-118K63M6KB9BVT2T` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/nonabelian-clifford-brouwer (`v1.0.1`)  
**Canonical PDF SHA-256:** `4c65ec78cf4b75a4f5718abc3c915062b3a3d61ae900f6b9d69be90a0c8f6ec9`

## Abstract

Brouwer's Laplacian eigenvalue sum conjecture S_k(L(G)) <= m + C(k+1, 2) was recently settled for ordinary graph Laplacians by Kothari and Tudose (June 2026) and for signless Laplacians Q(G) by Yuan and Zhang (September 2026), while the scalar abelian signed (Z_2) and Hermitian unit-gain (U(1)) excess was recently shown to satisfy lim_{k->inf} Delta(k)/k^(4/3) = 3/2^(7/3) (Eriksson, December 2026, ARR-2026-5KKKR2GY2E9MZT2S). We study the non-abelian setting of unitary and orthogonal lattice gauge connections U : E(G) -> U(d) or O(d) (d >= 1) with covariant Laplacian L_U(G) = D(G) tensor I_d - A_U, normalized Ky Fan excess Delta_d(G, U; k) := (1/d) S_{kd}(L_U(G)) - m - C(k+1, 2), and extremal functions Phi_{U(d)}(n) := max_{|V|=n, k, U} Delta_d(G, U; k) and Psi_{U(d)}(k) := sup_{G, U} Delta_d(G, U; k). We prove: (1) Universal d-independent upper bounds (1/d) S_{kd}(L_U(G)) <= m + C(k+1, 2) + (3/4) k^(2/3) m^(1/3) - k/2 - k^2/(2n) and (3/(2^(7/3)(1-eps)^(2/3))) k^(4/3) + k/eps - k/2 for all eps in (0,1), combined with a self-contained all-k/all-n Wootters-Fields MUB kernel-restriction lower bound Delta_d(K_{k+p}, U; k) >= k*sqrt(p) - p^2/2 - k - p/2 establishing lim Phi_{U(d)}(n)/n^(4/3) = lim Psi_{U(d)}(k)/k^(4/3) = 3/2^(7/3) for every d >= 1, plus exact k=1 zero-excess and proof that (n,k)=(4,2) is the unique minimal violation; (2) Exact Clifford-Radon-Hurwitz Bott-periodicity classification at r = 2 (k = n - 2): U(d) attains the Welch-Brouwer ceiling on K_n iff n <= 2*nu_2(d) + 4, O(d) attains it iff n <= rho(d) + 2 (yielding period-8 real-complex resonances iff nu_2(d) == 3 mod 4), and SU(d) exhibits an exact parity dichotomy (all even d >= 2 attain n <= 2*nu_2(d)+4 inside SU(d), while every odd d is strictly obstructed for all n >= 3); (3) Strict gauge-rank non-monotonicity: SU(2) strictly outperforms every odd-rank group U(2m+1) (including SU(3)) on K_5 and K_6, backed by zero-float certificates over Z[i] (K_4), Q(sqrt(6),i) (K_5), Q(sqrt(2),sqrt(5),i) (K_6), and purely dyadic rational SO(8, Z[1/2]) on K_10 (denominators <= 16, (2L_U - 21 I_80)(L_U - 3 I_80) = 0, exact excess +3); and (4) Purely real Z_2 Kerdock MUB family achieving >= (3/2) 2^(2s)(2^s-1)^2 (certified at K_128 with exact excess 216). Formalized in standalone Lean 4.36.0 (22 theorems, 0 sorry, 0 warnings, 0 Classical.choice; CI #46629122784) and AST-pure zero-float Python (7/7 pytest) at https://github.com/lluiseriksson/nonabelian-clifford-brouwer (v1.0.1).

## Full Extracted Text

--- Page 1 ---
Non-Abelian Gauge-Covariant Brouwer Theory:
Universald-Independentk 4/3 Bounds,
Clifford–Radon–Hurwitz Bott Periodicity, and Strict
Gauge-Rank Non-Monotonicity
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
Abstract
Brouwer’s Laplacian eigenvalue sum conjectureSk(L(G)) ≤m +
(k+1
2
)
was recently
settled for ordinary graph Laplacians by Kothari and Tudose (June 2026) and for signless
Laplacians Q(G)by Yuan and Zhang (September 2026), while the scalar abelian signed (Z2)
and Hermitian unit-gain (U(1)) excess was recently shown to satisfylimk→∞∆(k)/k4/3 =
3/27/3 (Eriksson, December 2026,ARR-2026-5KKKR2GY2E9MZT2S). Here we study the non-
abelian setting of unitary and orthogonal lattice gauge connectionsU : ⃗E(G) →U (d)or
O(d)( d≥ 1) with covariant LaplacianLU (G) = D(G) ⊗Id −AU and normalized Ky Fan
excess∆ d(G,U; k) := 1
dSkd(LU (G))−m−
(k+1
2
)
. Define the extremal functionsΦU(d) (n) :=
max|V(G)|=n,1≤k≤n, U∈U(d) E ∆d(G,U;k)andΨ U(d) (k) := supG, U∈U(d)E ∆d(G,U;k).
We establish a sharp dichotomy betweenasymptotic gauge-rank invarianceandfinite-n
Bott periodicity:
1. Universal d-Independent Bounds andk= 1Zero-Excess (Theorem 2.2):For
every simple graphGwith nvertices andmedges, every gauge rankd≥ 1, and every
U : ⃗E(G) →U (d), a four-line proof viapu +pv −1 = pupv −quqv, nuclear-to-Frobenius
contraction, and(4,2,4)-Hölder yields
1
dSkd(LU (G))≤m+
(k+ 1
2
)
+ 3
4k2/3m1/3 −k
2 −k2
2n,
and an explicit(n,m,d )-independent bound 3
27/3(1−ε)2/3 k4/3 + k
ε −k
2 for allε∈ (0,1).
Combinedwithaself-containedall- k/all-nkernel-restrictionlowerboundviaWootters–
Fields mutually unbiased bases (Theorem 5.1(a)), this proves unconditionally that
limn→∞ΦU(d) (n)/n4/3 = limk→∞ΨU(d) (k)/k4/3 = 3/27/3 for everyd≥ 1. Moreover,
k = 1satisfies 1
dSd(LU (G)) ≤λ 1(Q(G)) ≤m + 1, and no graph withn≤ 3or
(n,k) ∈{(4,1),(4,3),(4,4)}violates Brouwer’s bound, making(n,k) = (4 ,2)the
unique minimal violation across alld≥1.
2. Clifford–Radon–Hurwitz Bott-Periodicity Classification andSU(d)Parity
Dichotomy (Theorem 3.2):At corankr= 2( k= n−2) onKn, Proposition 3.1
translates attainment of the Welch–Brouwer ceiling(n−2)(n−1)+
√
2(n−2)(n−1)
into tight equi-isoclinicd-planes inC2d (resp. R2d). Combining this reduction with
classical Clifford/Radon–Hurwitz theory yields attainment overU(d)iff n≤ 2ν2(d)+4
and overO(d)iff n≤ρ (d) + 2, producing period-8real–complex resonancesnU(d)
max =
nO(d)
max iff ν2(d) ≡3 ( mod 4). InsideSU(d), we prove an exact parity dichotomy: every
even d≥ 2attains n≤ 2ν2(d) + 4inside SU(d), whereas every oddd= 2m+ 1is
strictly obstructed for alln≥3by determinant/holonomy parity.
1
AIRR.SCIENCE  ·  ARR-2026-118K63M6KB9BVT2T v1  [Mathematics]  1 Dec 2026

--- Page 2 ---
3. Strict Gauge-Rank Non-Monotonicity and Exact Algebraic Certificates
(Theorem 4.1):Since ν2(2) = 1 >0 = ν2(2m+ 1),SU(2)strictly outperforms every
odd-rank groupU(2m+ 1)—including SU(3)—on K5 (k= 3) andK6 (k= 4). We
give explicit zero-float certificates forK4 in U(1)over Z[i](6+2
√
3> 7+
√
5), K5 and
K6 in SU(2)over Q(
√
6,i)and Q(
√
2,
√
5,i), andK10 at the first octonionic resonance
d= 8as a purely dyadic rational connection inSO(8,Z[1
2 ])with denominators in
{1,8,16}and minimal polynomial(2LU −21I80)(LU −3I80) = 0(exact integer excess
+3).
4. All-n/All-k MUB Sharpness and Real Kerdock Family (Theorem 5.1):
Restricting Wootters–Fields MUBs inCp to the firstn = k+ p vectors (k≤p 2)
yields∆ d(Kk+p,U′⊗Id; k) ≥k√p−p 2/2 −k−p/ 2for every integerk,n, closing the
asymptotic limit self-containedly; alongn= 2 ·8s, real Kerdock MUBs inR4s
(s≥ 2)
achieve∆ 1(Kn,σ; k) ≥3
2 22s(2s −1)2 in purely realZ2 signs (certified atK128 with
exact excess216).
The core algebraic identities, Bott-periodicity laws, and finite certificates are formalized in
standalone Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice) and cross-checked
by an AST-audited zero-float Python suite at https://github.com/lluiseriksson/
nonabelian-clifford-brouwer(tagv1.0.1).
1 Introduction and Context
Let G= (V,E)be a finite simple graph onn= |V| vertices withm= |E|edges, degree matrix
D(G), and adjacency matrixA(G). For1 ≤k≤n , denote bySk(M) := ∑k
i=1 λi(M)the sum
of thek largest eigenvalues of a Hermitian matrixM. Brouwer’s conjecture [3] asserted that
the combinatorial LaplacianL(G) =D(G)−A(G)satisfies
Sk(L(G))≤m+
(
k+ 1
2
)
(1≤k≤n).(1)
In June 2026, Kothari and Tudose [11] resolved (1) in full generality by establishing an
equivalence with the Grone–Merris–Bai theorem on split graphs. Shortly thereafter, in
September 2026, Yuan and Zhang [15] proved the corresponding Brouwer-type inequality
Sk(Q(G))≤m+
(k+1
2
)
for the signless LaplacianQ(G) =D(G) +A(G).
From the standpoint of lattice gauge theory,L(G)and Q(G)correspond to the two spatially
uniform scalar gauge fieldsUuv ≡+1and Uuv ≡−1. Once edge signs are allowed to vary with
frustrated holonomies,(1) fails: Cooper [6] showed that random signed complete graphs exceed
m+
(k+1
2
)
byΩ( n), and very recently Eriksson [7] determined the exact universal asymptotic
constant for all scalar abelian (Z2 signed andU(1)complex unit-gain) graphs:
lim
k→∞
sup(G,ϕ)
(
Sk(Lϕ(G))−m−
(k+1
2
))
k4/3 = 3
27/3 ≈0.5952753944.
The Non-Abelian Frontier.Fix a gauge rank d≥ 1and an orientation of each edge ofG.
Aunitary gauge connection(or U(d)-bundle connection) onG assigns a matrixUuv ∈U (d)
to each directed edge(u,v) ∈⃗E(G)with Uvu = U∗
uv. When everyUuv ∈O (d)(resp. SU(d),
SO(d)), we callU an orthogonal (resp. special unitary, special orthogonal) connection. The
associatedgauge-covariant Laplacianacting on CV ⊗C d ∼= Cnd is the positive semidefinite
Hermitian operator
LU(G) :=D(G)⊗I d −AU =
∑
uv∈E(G)
(eu ⊗Id −ev ⊗Uvu)(eu ⊗Id −ev ⊗Uvu)∗,(2)
where( AU)uv = Uuv for uv∈E (G)and0otherwise. Notice that tr(LU(G)) = 2 md, and
embedding a scalar connectionϕ∈U (1)E as Uuv = ϕuvId repeats each eigenvalued times.
2

--- Page 3 ---
Hence the natural normalized Brouwer functional at spectral rankk∈{1,...,n}is
∆d(G,U;k) := 1
dSkd(LU(G))−m−
(
k+ 1
2
)
,(3)
and the corresponding universal extremal functions at fixed vertex countn and fixed spectral
rankk:
ΦU(d) (n) := max
|V(G)|=n,1≤k≤n
U∈U(d) E(G)
∆d(G,U;k),Ψ U(d) (k) := sup
G=(V,E),|V|≥k
U∈U(d) E(G)
∆d(G,U;k).(4)
Two natural questions immediately arise:
1. Does increasing the non-abelian gauge rankd enlarge the universal asymptotic Brouwer
constant beyond3 /27/3, or can non-abelian holonomies break Brouwer’s bound already
atk= 1?
2. At finiten and k, how does the maximum normalized excess depend on the gauge group
O(d),U(d),SU(d)? Is it monotone in the rankd?
The main contribution of this paper is that Question 1 has auniversal,d-independentanswer
(Section 2), while Question 2 reveals an unexpected bridge toClifford algebras, equi-isoclinic
fusion frames, and real/complex Bott periodicity(Section 3), causing dramaticgauge-rank
non-monotonicitysuch as SU(2)strictly outperforming SU(3)on K5 and K6 (Section 4).
Section 5 presents an elementary, closed-form realZ2 Kerdock MUB family achieving the sharp
3/27/3 limit, Section 6 documents our Lean 4.36.0 and zero-float Python verification artifacts,
and Section 7 formulates three open problems.
HonestScopeandAIDisclosure.Thisworkstrictlyextendsthescalarabeliansigned/Hermitian
Brouwer theory of [7] (credited in full for the scalard = 1constant3 /27/3) to non-abelian
O(d)/U(d)/SU(d)gauge bundles and solves the exact attainment problem at corankr = 2
(k= n−2) on complete graphs. Corankr≥ 3attainment and exact non-optimal odd-rank max-
ima (e.g.U(3)on K5) remain open (Section 7). This manuscript and its formal/computational
verification artifacts were produced by Lluis Eriksson with AI research assistance from Google
Antigravity; every theorem is proved self-containedly and checked independently by Lean 4.36.0
and exact zero-float code.
2 Universal d-Independent Gauge-Covariant Brouwer Bounds
Let P∈C nd×nd be an orthogonal projection (P = P∗ = P2) of rankkd, partitioned into
d×dblocksP uv (u,v∈V), and setQ:=I nd −P. Define the normalized vertex weights and
off-diagonal Frobenius amplitudes
pu := 1
dtr(Puu)∈[0,1], q u := 1−pu = 1
dtr(Quu)∈[0,1], a uv :=
√
1
d∥Puv∥2
F ≥0.(5)
Note that∑n
u=1 pu =k.
Lemma 2.1(Block-Projection Contraction and Harmonic Identity).For every rank- kd
orthogonal projectionPonC nd:
(i) For every pairu,v∈V , 1
d∥Puv∥S1 ≤auv and 1
d∥Puv∥S1 ≤√pupv, where∥·∥S1 denotes
the trace (nuclear) norm.
3

--- Page 4 ---
(ii) For every vertexu∈V , ∑
v̸=ua2
uv = pu −1
d∥Puu∥2
F ≤puqu. In particular,qu = 0 = ⇒
auv = 0for allv̸=u.
(iii)Summing over all unordered pairs withqu,qv >0,
∑
u<v
qu,qv>0
a2
uv√quqv
≤k
2.(6)
Proof. (i) Letσ1,...,σ d ≥0be the singular values ofPuv. By Cauchy–Schwarz,1
d∥Puv∥S1 =
1
d
∑d
j=1 σj ≤
√
1
d
∑d
j=1 σ2
j = auv. Furthermore, since the2d×2dprincipal submatrix
(Puu Puv
Pvu Pvv
)
is positive semidefinite, there exists a contractionK (∥K∥op ≤1) such thatPuv = P1/2
uu KP1/2
vv .
By Hölder’s inequality for Schatten norms,
∥Puv∥S1 ≤∥P 1/2
uu ∥S2 ∥K∥op∥P1/2
vv ∥S2 ≤
√
tr(Puu) tr(Pvv) =d√pupv.
(ii) Taking the(u,u)-block of P = P2 gives Puu −P 2
uu = ∑
v̸=uPuvP∗
uv. Taking 1
d tr yields∑
v̸=ua2
uv = pu −1
d∥Puu∥2
F. By Cauchy–Schwarz on thed eigenvalues ofPuu, 1
d∥Puu∥2
F ≥
(1
d trPuu)2 = p2
u, so ∑
v̸=ua2
uv ≤p u(1 −pu) = puqu. (iii) Applying Cauchy–Schwarz to the
symmetric sum and using (ii):
∑
u<v
qu,qv>0
a2
uv√quqv
= 1
2
∑
u̸=v
qu,qv>0
auv
√qu
·auv
√qv
≤1
2
∑
u:qu>0
1
qu
∑
v̸=u
a2
uv ≤1
2
∑
u:qu>0
pu ≤k
2.
Theorem 2.2(Universal d-Independent Gauge-Covariant Brouwer Bounds).LetG= (V,E)
be any finite simple graph onn vertices withm edges, letd≥ 1, and letU : ⃗E(G) →U (d)be
any unitary connection. Then:
(a) Exactk= 1Zero-Excess and Unique Minimal Violation:
1
dSd(LU(G))≤λ 1(Q(G))≤m+ 1.
Moreover,∆ d(G,U; k) ≤0whenever n≤ 3(for all k) orn= 4and k∈{ 1,3,4}(for
all d≥ 1). Hence( n,k) = (4,2)is the unique minimal violation across all gauge ranks
d≥1.
(b) Sharp-Constant Edge-Count Upper Bound:For everyk∈{1,...,n},
1
dSkd(LU(G))≤m+
(
k+ 1
2
)
+ 3
4k2/3m1/3 −k
2 −k2
2n.(7)
(c) Explicit( n,m,d )-Independent Rank-kCeiling and Exact Limit:For everyk∈{ 1,...,n}
and everyε∈(0,1),
1
dSkd(LU(G))≤m+
(
k+ 1
2
)
+ 3
27/3(1−ε) 2/3 k4/3 + k
ε −k
2.(8)
In particular, choosing ε = k−1/6 (k≥ 2) yields∆ d(G,U; k) ≤ 3
27/3 k4/3 + O(k7/6)
uniformly over all graphsG and all ranksd≥ 1. Combined with the self-contained MUB
lower bound in Theorem 5.1(a), this establishes unconditionally for every fixedd≥1:
limn→∞
ΦU(d) (n)
n4/3 = lim
k→∞
ΨU(d) (k)
k4/3 = 3
27/3 .
4

--- Page 5 ---
Proof. ByKyFan’svariationalprinciple, Skd(LU(G)) = tr(PLU(G))fortherank- kdorthogonal
projectionPonto a topkd-dimensional invariant subspace ofL U(G). Expanding (2),
1
dSkd(LU(G)) =
∑
uv∈E
(
pu +pv −2
dRe tr(UuvPvu)
)
≤
∑
uv∈E
(
pu +pv + 2
d∥Puv∥S1
)
,(9)
using the von Neumann trace inequality|tr(UuvPvu)|≤∥U uv∥op∥Pvu∥S1 =∥Puv∥S1 .
Proof of (a):For k = 1, set xu := √pu ≥0, so ∥x∥2
2 = ∑
upu = 1. By Lemma 2.1(i)
and (9),
1
dSd(LU(G))≤
∑
uv∈E
(
pu +pv + 2√pupv
)
=
∑
uv∈E
(xu +xv)2 =x⊤Q(G)x≤λ 1(Q(G))≤m+ 1,
where the last inequality is the elementary boundλ1(Q(G)) ≤max uv∈E(du + dv) ≤m + 1.
For n≤ 3and k≥ 2, sinceLU(G) ⪰0and m≤
(3
2
)
= 3, we have1
dSkd(LU) ≤1
d tr(LU) =
2m≤m + 3 ≤m +
(k+1
2
)
. Likewise, forn= 4and k∈{ 3,4}, m≤
(4
2
)
= 6and
(k+1
2
)
≥6, so
1
dSkd(LU) ≤2m≤m + 6 ≤m +
(k+1
2
)
. Since( n,k) = (4,2)already exhibits positive excess
(Section 4), it is the unique minimal violation.
Proof of (b):Subtracting m+
(k+1
2
)
from (9), applying Lemma 2.1(i) (1
d∥Puv∥S1 ≤auv),
and inserting the exact identitypu +pv −1 =p upv −quqv:
∆d(G,U;k)≤
(∑
uv∈E
pupv −
(
k+ 1
2
))
+
∑
uv∈E
(
2auv −quqv
)
.(10)
Sincep u ≥0and ∑n
u=1 pu =k,
∑
uv∈E
pupv −
(
k+ 1
2
)
≤
∑
1≤u<v≤n
pupv −k2 +k
2 =−k+ ∑n
u=1 p2
u
2 ≤−k
2 −k2
2n.
Let E0 := {uv∈E : qu >0 andq v >0}; by Lemma 2.1(ii), everyuv∈E\E 0 has auv = 0
and contributes0. Set S := 2 ∑
uv∈E0 auv and T := ∑
uv∈E0 quqv. If T = 0, thenS = 0and (7)
holds trivially. IfT >0, three-factor Hölder’s inequality with exponents(4,2,4)together with
Lemma 2.1(iii) yields
S= 2
∑
uv∈E0
(quqv)1/4
(
a2
uv√quqv
)1/2
11/4 ≤2T 1/4
(k
2
)1/2
|E0|1/4 ≤(4k2mT)1/4,
soS 4 ≤4k2mT. By the polynomial identity
27S4−256(S−T) 3T= (S−4T) 2(27S2−40ST+16T 2) = (S−4T) 2
27
(
(27S−20T) 2+32T2)
≥0,
(11)
we obtain64(S−T) 3 ≤27k2m, i.e.,S−T≤ 3
4 k2/3m1/3. Substituting into (10) proves (7).
Proof of (c):Fix ε∈ (0,1)and partition V = A⊔B where A := {u∈V : pu ≥1 −ε}
and B := {u∈V : pu < 1 −ε} (so qv > εfor allv∈B ). Then(1 −ε)|A|≤ ∑
u∈Apu ≤k ,
so mA := |E(A,A)|≤ |A|2
2 ≤ k2
2(1−ε)2 . Applying the exact same(4,2,4)-Hölder argument on
E(A,A)gives
∑
uv∈E(A,A)
(2auv −quqv)≤ 3
4k2/3m1/3
A ≤ 3
27/3(1−ε) 2/3 k4/3.
For every edgeuv∈E (A,B)with u∈A,v∈B , we haveqv >ε; ifqu = 0then auv = 0, while
ifq u >0, AM–GM gives
2auv −quqv ≤2auv −εqu ≤a2
uv
εqu
.
5

--- Page 6 ---
For every edgeuv∈E (B,B), both qu,qv > ε, so averaging the two AM–GM bounds gives
2auv −quqv ≤ 1
2ε
(a2
uv
qu + a2
uv
qv
)
. Summing over alluv∈E\E (A,A)and applying Lemma 2.1(ii),
∑
uv∈E\E(A,A)
(2auv −quqv)≤ 1
ε
∑
u:qu>0
∑
v̸=u
a2
uv
qu
≤1
ε
∑
u:qu>0
pu ≤k
ε.
Combiningwith −k+
∑
p2
u
2 ≤−k
2 yields(8). Settingε= k−1/6 (k≥ 2)proves lim supk→∞ΨU(d) (k)/k4/3 ≤
3/27/3, while(7) with m≤
(n
2
)
<n2/2and k≤n giveslim supn→∞ΦU(d) (n)/n4/3 ≤3
4 ·2−1/3 =
3/27/3. The matching self-containedlim inf bounds for every integern and k and everyd≥ 1
are proved in Theorem 5.1(a) below (without invoking [7]).
3 Clifford–Radon–Hurwitz Bott Periodicity at Corankr= 2
Theorem 2.2 proves that the asymptotic constant3/27/3 is completely blind to the gauge rank
d. We now prove that atfiniten, the exact opposite happens: the extremal spectrum onKn
atk=n−2is governed by Bott periodicity.
First observe the sharp Welch–Brouwer ceiling onKn for arbitrary corankr=n−k:
Proposition 3.1(Non-Abelian Welch–Brouwer Ceiling onKn).For every n≥ 3,1 ≤k≤n− 1
(withr=n−k),d≥1, andU: ⃗E(Kn)→U(d),
1
dSkd(LU(Kn))≤k(n−1) +
√
rk(n−1).(12)
Equality holds if and only ifQ = Ind −P is a rank-rd orthogonal projection with uniform
diagonal blocksQuu = r
nId for allu∈Vand equi-isoclinic off-diagonal blocks satisfying
Q∗
uvQuv = r(n−r)
n2(n−1) Id andU uv =
√
n2(n−1)
r(n−r) Quv (∀u̸=v).
Proof. On Kn, ∑
uv∈E(Kn)(pu + pv) = (n−1) ∑
upu = k(n−1). By Lemma 2.1(i)–(ii) and
Cauchy–Schwarz over the
(n
2
)
edges,
2
d
∑
u<v
∥Puv∥S1 ≤2
∑
u<v
auv ≤
√2
(
n
2
) n∑
u=1
(
pu −1
d∥Puu∥2
F
)
≤
√
n(n−1)
(
k− k2
n
)
=
√
rk(n−1),
using 1
d∥Puu∥2
F ≥p 2
u and ∑ p2
u ≥k 2/n. Tracing equality in every inequality forces: (1)
Puu = k
nId (hence Quu = r
nId), (2) all d singular values ofQuv = −Puv coincide and are
constant across allu̸= v, with common valuer
n
√ n−r
r(n−1) =
√
r(n−r)
n2(n−1) , and (3) sincePvu =
−Qvu = −Q∗
uv, −Re tr(UuvPvu) = Re tr(UuvQ∗
uv) ≤∥Quv∥S1 holds with equality if and only if
Uuv equals the unitary polar factor ofQuv, namelyUuv =
√
n2(n−1)
r(n−r) Quv (which automatically
satisfies Uvu = U∗
uv because Q = Q∗). Conversely, if Q satisfies these conditions, then
AU = α−1(nQ/r−I nd)where α=
√ n−r
r(n−1) , soLU(Kn)has exact eigenvalues( n−1) + α−1
(mult. kd) onran(I−Q )and( n−1) −(n−r )α−1/r (mult. rd) onran(Q), achieving equality
in (12).
Write ν2(d)for the2-adic valuation of d≥ 1, and define the classical Radon–Hurwitz
number [13, 10]
ρ(d) := 8a+ 2 b whenν 2(d) = 4a+b, a≥0, b∈{0,1,2,3}.
6

--- Page 7 ---
Theorem 3.2(Clifford–Radon–Hurwitz Bott-Periodicity Classification atr= 2).Fix n≥ 3
andd≥1, and setk=n−2(r= 2).
(a) Complex Gauge GroupU(d)(Period-2Complex Bott Periodicity):There exists
U∈U (d)E(Kn) attaining the Welch–Brouwer ceiling1
dS(n−2)d(LU(Kn)) = (n−2)(n−
1) +
√
2(n−2)(n−1) if and only ifC2d carries a representation of the complex Clifford
algebraCℓn−1, which holdsif and only if
n≤n U(d)
max := 2ν2(d) + 4
(
equivalently,2 ⌊(n−1)/2⌋|2d
)
.(13)
Moreover, for every evend≥ 2and every n≤ 2ν2(d) + 4, equality is attained inside
SU(d); conversely, for every oddd= 2m+ 1, noSU(d)connection attains the ceiling
for anyn≥3.
(b) Real Orthogonal Gauge GroupO(d)(Period-8Real Bott Periodicity):There
exists U∈O (d)E(Kn) attaining the Welch–Brouwer ceilingif and only ifR2d carries n−1
pairwise anticommuting real symmetric involutions (a representation ofCℓn−1,0), which
holdsif and only if
n≤n O(d)
max :=ρ(d) + 2.(14)
Proof. We combine Proposition 3.1 with the classical equi-isoclinic involution reduction of
Lemmens and Seidel [12] and Clifford/Radon–Hurwitz representation theory [13, 10, 1], then
establish theSU(d)determinant parity dichotomy.
Necessity:Suppose U∈U (d)E(Kn) (resp. O(d)E(Kn)) attains equality in(12) at r= 2. By
Proposition 3.1, the rank-2d projection Q= WW∗(W∈C nd×2d with W∗W = I2d, resp. real
W∈R nd×2d) hasd×2d vertex blocksWu satisfying WuW∗
u = 2
nId and( WuW∗
v)(WvW∗
u) =
2(n−2)
n2(n−1) Id for u̸= v. Setting Vu :=
√
n
2 W∗
u ∈C 2d×d gives n isometries (V∗
uVu = Id) whose
rank-d projectionsΠ u := VuV∗
u on C2d satisfy ∑n
u=1 Πu = n
2 I2d andΠ uΠvΠu = λΠu for all
u̸=v, withλ= n−2
2(n−1) .
Define Hermitian (resp. real symmetric) involutionsHu := 2Πu −I2d (u= 1,...,n ). Then
H2
u = I2d and ∑n
u=1 Hu = 0. To computeHuHv+HvHu for u̸= v, observe that onran(Πu)the
relationΠ uΠvΠu = λΠu givesΠ uHvΠu = (2λ−1)Πu = − 1
n−1 Πu. SinceHu = 2Πu−I2d, wehave
1
2 (HuHv + HvHu) = ΠuHvΠu−(I2d−Πu)Hv(I2d−Πu). BecauseΠ u andΠ v are equi-isoclinic
d-planes inC2d with principal anglearccos
√
λ, the orthogonal complementI2d −Πu makes
constant principal anglearccos
√
1−λ withΠ v, i.e.,(I2d−Πu)Πv(I2d−Πu) = (1−λ)(I2d−Πu).
Hence(I 2d −Π u)Hv(I2d −Π u) = (2(1−λ)−1)(I 2d −Π u) = + 1
n−1 (I2d −Π u), and therefore
1
2(HuHv +HvHu) =− 1
n−1 Πu − 1
n−1 (I−Π u) =− 1
n−1 I2d (∀u̸=v).
Consequently, on the real linear spanV= spanR{H1,...,H n}, the symmetric bilinear form
⟨A,B⟩I2d := 1
2 (AB+ BA)has n×n Gram matrix n
n−1 In− 1
n−1 Jn with respect to the spanning
set {H1,...,H n}, which is positive semidefinite of rankn− 1with one-dimensional kernel
R1(corresponding to ∑n
u=1 Hu = 0). Hence ⟨·,·⟩ is a genuine inner product on the(n−1)-
dimensional spaceV, and applying real Gram–Schmidt to{H1,...,H n−1}yields n−1pairwise
anticommuting Hermitian (resp. real symmetric) involutionsΓ1,...,Γ n−1 onC 2d (resp.R 2d).
In the complex case,Γ1,..., Γn−1 define a representation ofCℓn−1 on C2d. Since Cℓ2m ∼=
M2m(C)and Cℓ2m+1 ∼= M2m(C) ⊕M2m(C), every complex representation has dimension
divisible by2⌊(n−1)/2⌋. Thus2 ⌊(n−1)/2⌋|2d, which is equivalent to⌊(n−1)/2⌋≤ν 2(d) + 1, i.e.,
n≤2ν 2(d) + 4.
In the real case, orthogonally diagonalizeΓ 1 = diag(Id,−Id)(note tr(Γ1) = 0since
Γ2Γ1Γ2 = −Γ1 for n≥ 3). Anticommutation withΓ1 and symmetry forceΓj =
(0B j
B⊤
j 0
)
with
7

--- Page 8 ---
Bj ∈O (d)for j = 2,...,n− 1. Conjugating the second block byB2 ∈O (d)sets B2 = Id.
Anticommutation withΓ 2 then forces B⊤
j = −Bj and B2
j = −Id for j = 3,...,n− 1, and
pairwise anticommutation forcesBiBj + BjBi = 0for3 ≤i < j≤n− 1. By the Radon–
Hurwitz theorem [13,10], the maximum number of pairwise anticommuting real skew-symmetric
orthogonal matrices onRd isρ(d)−1. Hence(n−1)−2≤ρ(d)−1, i.e.,n≤ρ(d) + 2.
Sufficiency andSU(d)Realization:Conversely, if n≤ 2ν2(d) + 4(resp. n≤ρ (d) + 2), we
have n−1pairwise anticommuting Hermitian (resp. real symmetric) involutionsΓ1,..., Γn−1
on C2d (resp. R2d), explicitly realizable in block formΓ1 = diag(Id,−Id)andΓ j+1 =
(0B j
B∗
j 0
)
(j = 1,...,n− 2) whereB1 = Id and B2,...,B n−2 are anticommuting skew-Hermitian (resp.
real skew-symmetric) unitaries onCd (resp. Rd). Let x(0),...,x (n−1) ∈S n−2 ⊂R n−1 be
the vertices of a regular(n− 1)-simplex with x(0) = (1,0,..., 0)and x(u) = (− 1
n−1 ,x′(u))
(u= 1,...,n−1). DefineV 0 =
(Id
0
)
and
Vu :=
(
αId
1
2αB(x′(u))∗
)
, α:=
√
n−2
2(n−1) , B(x ′) :=
n−2∑
j=1
x′
jBj.
Direct computation confirmsV∗
uVu =Id,U 0u =α−1V∗
0 Vu =Id, and for1≤u̸=v≤n−1,
Uuv := 1
αV∗
uVv =αId + 1
4α3 B(x′(u))B(x′(v))∗∈U(d) (resp.O(d)).(15)
When dis even in the complex case,B2,...,B n−2 are built from traceless Pauli tensor products
iγj on Cd (with tr(γj) = 0and tr(γjγk) = −tr (γkγj) = 0for j̸= k). WritingUuv = cId + S
with c= n−4
2α(n−2) ∈R and S∗= −S, we havetr(S) = 0and U∗
uvUuv = Id =⇒S 2 = −(1−c2)Id.
Hence the eigenvalues ofS are ±i
√
1−c 2 with equal multiplicityd/2, so the eigenvalues of
Uuv occur in complex-conjugate pairs c±i
√
1−c 2 and det(Uuv) = ( c2 + 1 −c2)d/2 = 1,
proving Uuv ∈SU (d)(for n = 3, c = −1with U12 = −Id ∈SU (d)since( −1)d = 1
for even d). Conversely, for odd d = 2 m+ 1: at n = 3, equality forces LU(K3)to have
eigenvalue4with multiplicity d, which requires the triangle holonomyU01U12U20 = −Id
of determinant( −1)d = −1 ̸= 1; at n = 4, gauge-fixing U0u = Id in A2
U = 3 I4d forces
U21 + U31 = 0, U12 + U32 = 0, U13 + U23 = 0, whence U∗
12 = −U12 has eigenvalues in{±i}
and det(U12) ∈{±i}̸∋ 1; and forn≥ 5, evenU(d)is obstructed by (13). By Proposition 3.1,
LU(Kn)attains equality in (12).
Corollary 3.3(Period-8Real–Complex Bott Resonance Law).For every gauge rankd≥ 1,
nO(d)
max ≤nU(d)
max and the exact gap depends solely onν2(d) mod 4:
nU(d)
max −nO(d)
max =



1ifν 2(d)≡0 (mod 4),
2ifν 2(d)≡1or2 (mod 4),
0ifν 2(d)≡3 (mod 4).
In particular, real orthogonal connections catch up to complex unitary connections at exact
period-8resonances d= 24a+3 ·(2m+1)( d= 8,24,40,..., 128,... ), starting with the octonionic
coincidencenO(8)
max =nU(8)
max = 10onK 10.
4 Strict Gauge-Rank Non-Monotonicity and Zero-Float Exact
Certificates
Theorem 4.1(Strict Gauge-Rank Non-Monotonicity: SU(2)Strictly Beats All Odd Ranks).
For every odd integerd = 2 m+ 1 ≥ 1(including U(1)and SU(3)) and for n∈ {5,6}
8

--- Page 9 ---
Figure 1:Clifford–Radon–Hurwitz Bott Periodicity and Gauge-Rank Non-
Monotonicity.(a) Exact Welch–Brouwer attainment thresholdsnU(d)
max = 2ν2(d) + 4(blue
circles) and nO(d)
max = ρ(d) + 2(red squares) for1 ≤d≤ 32, highlighting the period-8oc-
tonionic resonances atd = 8,24( SO(d) = U(d) = 10) and the non-monotonic drop from
SU(2)(6) to SU(3)(4). (b) Complete6-tier hierarchy of normalized Brouwer excess onK5
(k= 3, Brouwer bound16), illustrating the strict odd-rank dip ofU(3)(0 .8482) belowSU(2)
(2
√
6−4≈0.8990).
(k=n−2),
max
U∈U(2m+1) E(Kn)
1
2m+ 1 S(n−2)(2m+1)(LU(Kn))
<max
U∈SU(2) E(Kn)
1
2S2(n−2)(LU(Kn)) = (n−2)(n−1) +
√
2(n−2)(n−1).
Proof. Since U(2m+ 1)E(Kn) is compact and U↦→ 1
2m+1 S(n−2)(2m+1)(LU(Kn))is continu-
ous, the left-hand maximum is attained by some connectionU∗. Because ν2(2m+ 1) = 0,
Theorem 3.2(a) givesnU(2m+1)
max = 4 < n∈{5,6}, so U∗ cannot attain the Welch–Brouwer
ceiling (12). Conversely,ν2(2) = 1gives nU(2)
max = 6 ≥n, and Theorem 3.2(a) explicitly realizes
the ceiling insideSU(2).
Remark4.2 (Exploratory Numerical Comparison onK5).To illustrate the non-monotonic dip
quantitatively (not required for the rigorous proof of Theorem 4.1), we ran exploratory Rieman-
nian gradient ascent on the complex GrassmannianGr(2d,C5d)maximizing 2
d
∑
u<v∥Quv∥S1 +
12(6Haar-random restarts per rank, up to180backtracking QR-retraction steps, gradient
tolerance10 −8). On K5 (k = 3, Brouwer bound16, Welch ceiling12 + 2
√
6≈ 16.898979),
the best observed values are16.746733for U(1)(gap0 .152246),16 .898979for SU(2)(exact
ceiling, gap0),16 .848231for U(3)(gap0 .050749 ≈1
3 ·0.152246), and16 .898979for SU(4).
Notice that the observedU(3)value coincides to six decimals with the block-diagonal direct
sumSU(2)⊕U(1)(Figure 1b; see Open Problem 2).
4.1 Explicit Exact Algebraic Witnesses (Zero Floats)
Table 1 summarizes four explicit finite-n witnesses verified in exact algebraic arithmetic
(Section 6):
1. Minimal Violation K4 (U(1)vs. Z2) over Z[i].Exhaustive exact characteristic
polynomial evaluation over all26 = 64real Z2 signings ofK4 yields exactly three switching
9

--- Page 10 ---
Graph Gauge Group Number Field Minimal Polynomial 1
dSkd(LU )Excess
K4 (k= 2)U(1)Z[i]A 2
U = 3I4 6 + 2
√
3 2
√
3−3
K5 (k= 3)SU(2)Q(
√
6,i)A 2
U −
√
6
3 AU −4I10 = 0 12 + 2
√
6 2
√
6−4
K6 (k= 4)SU(2)Q(
√
2,
√
5,i)A 2
U −
√
10
2 AU −5I12 = 0 20 + 2
√
10 2
√
10−5
K10 (k= 8)SO(8,Z[ 1
2 ])Q(denom.≤16)2A 2
U −9AU −18I80 = 0 84 +3
Table 1: Exact zero-float algebraic certificates attaining the non-abelian Welch–Brouwer ceiling
atr= 2.
classes: λ(λ−4)3 (8signings, S2 = 8),( λ−6)(λ−2)3 (8signings, S2 = 8), and( λ−4)(λ−
2)(λ2 −6λ+ 4)(48signings, S2 = 7 +
√
5≈ 9.2361). By contrast, the purely Gaussian-integer
U(1)tetrahedral SIC-POVM adjacency matrix
AU(K4) =


0 1 1 1
1 0i−i
1−i0i
1i−i0

∈M4(Z[i])
satisfies A2
U = 3I4, givingLU(K4) = 3I4 −AU with eigenvalues3 ±
√
3 (multiplicity2each)
and S2(LU(K4)) = 6 + 2
√
3≈ 9.4641 > 7 +
√
5> 9. Explicitly,6 + 2
√
3> 7 +
√
5⇐⇒
2
√
3− 1 >
√
5⇐⇒ 13 −4
√
3> 5 ⇐⇒ 8 > 4
√
3⇐⇒ 64 > 48, while7 +
√
5> 9 ⇐⇒√
5>2⇐⇒5>4.
2. DyadicRationalOctonionicResonance SO(8,Z[1
2 ])on K10.Atthefirstreal–complex
Bott resonanced = 8, the coupling parameter in(15) is exact rational:α =
√
10−2
2(10−1) = 2
3 .
Moreover, the9vertices of a regular8-simplex in R8 admit purely rational coordinates
y(0),...,y (8) ∈Q 8 (with ∥y(a)∥2 = 8
9 , y(a) ·y(b) = −1
9 ) obtained by applying the rational
Householder reflectionI9 −1
6 uu⊤, u= (1,1,1,1,1,1,1,1,−2)⊤, to the standard basis ofR9
and projecting onto the first8coordinates. Setting B0 = I8 and lettingB1,...,B 7 ∈SO (8,Z)
be the seven left-multiplication matrices of the imaginary octonion units [2] for the cyclic
Fano triples(1 ,2,4),(2,3,5),(3,4,6),(4,5,7),(5,6,1),(6,7,2),(7,1,3), the quadratic factor
x′(u) ⊗x′(v) = 10
9 y(u−1) ⊗y(v−1) eliminates all square roots in (15):
U0u =I8, U uv = 2
3I8 + 15
16B(y(u−1))B(y(v−1))⊤∈SO(8,Z[ 1
2 ]) (1≤u̸=v≤9).
Every entry of all45link matrices has denominator in{1,8,16}(so16 LU(K10) ∈M80(Z)),
every link has exact determinant+1, and(2LU −21I80)(LU −3I80) = 0with tr(LU) = 720,
proving eigenvalues21
2 (mult.64) and3(mult.16) and 1
8 S64(LU(K10)) = 84 = 45 + 36 + 3.
5 All-n/All-k MUB Lower Bounds and RealZ2 Kerdock Sharp-
ness
In this section we supply two self-contained mutually unbiased basis (MUB) lower-bound
constructions [14, 5, 4]: Part (a) establishes the matchinglim inf foreveryinteger k and
everyinteger n (and alld≥ 1) via a five-line kernel-restriction argument on Wootters–Fields
MUBs without relying on [7]; Part (b) constructs purely realZ2 signed complete graphs along
n= 2·8 s via real Kerdock MUBs.
Theorem 5.1(Self-Contained All-k/All-nMUB Lower Bound and Real Kerdock Family).
10

--- Page 11 ---
(a) All-k/All-n U(d)Sharpness via Kernel Restriction:Let p be any odd prime (or
prime power), letk≥ 1be any integer satisfyingk≤p 2, and setn= k+p≤p (p+1). Take
the firstn vectorsΨ = [ ψ1,...,ψ n] ∈C p×n from a complete set ofp+ 1Wootters–Fields
MUBs inCp, partitioned into blocks by basis membership. Define theU(1)connection U′
on Kn by U′
uv = 1if u,v lie in the same basis andU′
uv = √p⟨ψu,ψv⟩∈U (1)otherwise.
Then for everyd≥1andU=U ′⊗Id ∈U(d) E(Kn),
∆d(Kk+p,U;k)≥k √p− p2
2 −k− p
2.(16)
Choosing p to be the largest prime≤(k/2)2/3 (resp. ≤(n/2)2/3 with k= n−p ) yields,
by the Prime Number Theorem (p= (k/2)2/3(1−o(1))),
lim inf
k→∞
ΨU(d) (k)
k4/3 ≥ 3
27/3 andlim infn→∞
ΦU(d) (n)
n4/3 ≥ 3
27/3 (∀d≥1).
(b) Purely Real Z2 Kerdock MUB Family:Let q = 4 s (s≥ 2) and M = 2 ·2s ≤
22s−1 + 1. Using M real MUBsΨ 1,..., ΨM ∈O (q)(via a Cameron–Seidel Kerdock
set [5]), the purely±1signed complete graph Kn on n = Mq = 2 ·23s vertices with
σuv = sgn(⟨ψu,ψv⟩)across distinct bases and σuv = +1within each basis satisfies at
k= (M−1)q= (2 s+1 −1)2 2s:
∆1(Kn,σ;k)≥tr
(
(In−Q)Lσ(Kn)
)
−
(
n
2
)
−
(
k+ 1
2
)
= 3
222s(2s−1)2 = 3
27/3 n4/3(
1−2 −s)2 ,
(17)
where Q= 1
MΨ⊤Ψis the rank-q tight-frame projection. Ats= 2( q = 16,M = 8,n =
128,k= 112),∆ 1(K128,σ; 112)≥216(actualS 112 −14456≈217.8371).
Proof. (a)Let G:= Ψ∗Ψ ∈C n×n be the Gram matrix of then= k+ p MUB vectors. Then
Guu = 1, Guv = 0for distinct u,v in the same basis, and√pGuv = U′
uv ∈U (1)for u,v in
distinct bases. LetB∈{ 0,1}n×n be the block-diagonal all-ones matrix of basis membership
(Buv = 1iff u,v belong to the same basis, soB⪰ 0and tr(B) = n). Then the magnetic
adjacency matrix satisfies the exact identity
AU′ = √p(G−I n) + (B−I n),
so LU′(Kn) = (n−1)In−AU′ = (n+ √p)In−√pG−B . SinceΨ ∈C p×n has rank at mostp,
the kernelker(G) ⊂C n has dimension at leastn−p = k. Let ˜P be any rank-k orthogonal
projection with ran( ˜P) ⊆ker (G). Since G˜P = 0and0 ⪯ ˜P⪯I n with B⪰ 0, we have
tr( ˜PB)≤tr(B) =n, whence Ky Fan’s principle gives
Sk(LU′(Kn))≥tr
(˜PLU′(Kn)
)
=k(n+ √p)−tr( ˜PB)≥k(k+p+ √p)−(k+p).
Subtracting
(k+p
2
)
+
(k+1
2
)
= k2 + kp+ p2−p
2 yields (16) for d = 1, and tensoring with Id
preserves∆ d. For any largek, taking the largest primep≤ (k/2)2/3 ensures k≤p 2 and
p = ( k/2)2/3(1 −o(1))by the Prime Number Theorem, giving k√p−p 2/2 −k−p/ 2 =(
2−1/3 −1
2 2−4/3)
k4/3(1 −o(1)) = 3
27/3 k4/3(1 −o(1)). For any largen, taking the largest prime
p≤ (n/2)2/3 and k= n−p similarly yieldsk≤p 2 and∆ d(Kn,U; n−p ) ≥(n−p )√p−p 2/2 −
n+p/2 = 3
27/3 n4/3(1−o(1)).
(b)BecauseΨ = [Ψ 1,..., ΨM] ∈R q×Mq satisfiesΨΨ ⊤= MIq, the matrixQ= 1
MΨ⊤Ψis
a rank-q orthogonal projection withQuu = 1
M, Quv = 0inside each basis, and|Quv|= 1
M√q
between distinct bases. Hence P = In −Q has rank k = (M− 1)q, diagonal1 − 1
M, and
11

--- Page 12 ---
Figure 2:Universal d-Independent n4/3 Envelope and Real Kerdock MUB Sharpness.
Convergence of the realZ2 Kerdock MUB family (q = 4s, M = 2 ·2s, Theorem 5.1) to the
universal U(d)upper bound of Theorem 2.2(b) and asymptotic constant3/27/3 ≈0.59528,
compared against affine-planeAG(2,q)Steiner ETFs [9] (which converge to1/2).
Puv = −Quv for u̸= v. Since σuvPuv = −|Quv|on all
(M
2
)
q2 cross-basis edges andPuv = 0on
intra-basis edges,
tr(PLσ(Kn)) =k(n−1) + 2
(
M
2
)
q2 · 1
M√q = (M−1)q(Mq−1) + (M−1)q 3/2.
Setting t= 2s so thatq = t2, M = 2t, n= 2t3, k = (2t−1)t2, exact polynomial expansion
yields2
[
tr(PLσ(Kn))−
(n
2
)
−
(k+1
2
)]
= 3t2(t−1) 2, proving (17).
6 Formal Lean 4 and Zero-Float Computational Verification
All code, Lean proofs, and deterministic certificates are archived under the MIT license at
https://github.com/lluiseriksson/nonabelian-clifford-brouwer (tag v1.0.1). To be
explicit about scope: the Lean 4 module formalizes the core algebraic identities, polynomial
factorizations, Bott-periodicity arithmetic, and finite kernel witnesses, while the Hilbert-space
spectral/Ky Fan steps are proved analytically in Sections 2–5:
• Standalone Lean 4.36.0 Core (lean/CliffordBrouwerCore.lean):22public theo-
remscompiledwith -DwarningAsError=true (zerosorry, zerowarnings, zeroClassical.choice),
certifying: the exact diagonal–complement and Brouwer subtraction identities; the poly-
nomial ring factorization (11) and cube-form(4 ,2,4)-Hölder bound; the light-edge
AM–GM absorption lemma; then≤ 3zero-excess theorem; the period-8real–complex
Bott resonance law (Corollary 3.3) and odd-rank dominance ofSU(2)for all m≥ 0; the
Z[i] K4 SIC-POVM certificateH2 = 3I4; the7octonionic Cℓ0,7 matrices onR8 and K10
spectral multiplicity arithmetic; and the exact Kerdock MUB polynomial identity (17).
• AST-Audited Zero-Float Python Suite (python/verify_clifford_brouwer.py,
7/7 pytest pass):Contains 0 floating-point literals,0 float() calls, and0 floating-
point library imports (verified by its own AST pass). Certifies over exact ringsZ, Q, Z[i],
12

--- Page 13 ---
Q(
√
6,i), andQ(
√
2,
√
5,i): all64signings of K4 vs. theZ[i] U(1)SIC-POVM; all10
SU(2)links and minimal polynomial onK5; all15 SU(2)links and minimal polynomial
on K6; all45dyadic rational SO(8,Z[1
2 ])links ( det = +1, denominators ≤16) and
(2LU −21I80)(LU −3I80) = 0on K10; the Bott resonance table for1≤d≤ 4096; and
the explicit8-element Kerdock set and8real MUBs on K128 yielding exact excess216
(master_sha256:7509fbb63569f84d...).
7 Open Problems
We highlight three concrete open problems linking spectral graph theory, frame theory, and
non-abelian lattice gauge theory:
Open Problem 7.1(Higher-Corank (r≥ 3) Non-Abelian Welch–Brouwer Classification).
By Proposition 3.1, attaining theU(d)(resp. O(d)) Welch–Brouwer ceiling onKn at corank
r = n−k≥ 3is equivalent to the existence ofn equi-isoclinic d-planes in Crd (resp. Rrd)
with parameter λ = n−r
r(n−1) forming a tight fusion frame. Forr = 3, determine the exact
threshold nU(d)
max (3)and identify whether non-abelian SU(2)or SO(8)connections beat the
complex Zauner SIC-POVM boundn≤9(cf. [8]).
Open Problem 7.2(Exact Odd-Rank Extremizers and Direct-Sum Rigidity).On K5
(k = 3), Theorem 4.1 proves thatU(2m+ 1)is strictly bounded below SU(2)(12 + 2
√
6),
and numerical optimization forU(3)converges to 2
3 (12 + 2
√
6) + 1
3 maxU(1) S3(LU(K5)) ≈
16.848231. Is the block-diagonal direct sumSU(2)⊕m ⊕U (1)the exact global maximizer of
1
2m+1 S3(2m+1)(LU(K5))overU(2m+ 1) E(K5) for allm≥1?
Open Problem 7.3(Holonomy-Constrained Covariant Brouwer Bounds on4D Lattice
Complexes).In4-dimensional SU(N)lattice gauge theory on hypercubic (Z4) orD4 24-cell
lattices, physicalweak-couplingconfigurationsobeysmallplaquettefrustration ∥IN−W□∥F ≤δ.
Quantify how the universal Brouwer excess∆N(G,U; k)interpolates smoothly between0at
δ= 0(flat gauge, Kothari–Tudose [11]) and3
4 k2/3m1/3 at unconstrained holonomyδ= O(
√
N).
References
[1] M. F. Atiyah, R. Bott, and A. Shapiro. Clifford modules.Topology, 3:3–38, 1964.
[2] John C. Baez. The octonions.Bulletin of the American Mathematical Society, 39(2):145–
205, 2002.
[3] Andries E. Brouwer and Willem H. Haemers. Spectra of graphs. 2012.
[4] A. R. Calderbank, P. J. Cameron, W. M. Kantor, and J. J. Seidel.Z4-Kerdock codes,
orthogonal spreads, and extremal Euclidean line-sets.Proceedings of the London Mathe-
matical Society, 75(2):436–480, 1997.
[5] Peter J. Cameron and Johan J. Seidel. Quadratic forms overGF(2).Indagationes
Mathematicae, 76:1–8, 1973.
[6] Joshua N. Cooper. Constraints on Brouwer’s Laplacian spectrum conjecture.Linear
Algebra and its Applications, 615:11–27, 2021.
[7] Lluis Eriksson. The exact universal signed and Hermitian Brouwer constant3 /27/3.
AIRR.SCIENCE, December 2026. ARR-2026-5KKKR2GY2E9MZT2S, v1.
[8] Boumediene Et-Taoui. Quaternionic equiangular lines.Advances in Geometry, 18(3):273–
279, 2018.
13

--- Page 14 ---
[9] Matthew Fickus, Dustin G. Mixon, and Janet C. Tremain. Steiner equiangular tight
frames.Linear Algebra and its Applications, 436(5):1014–1027, 2012.
[10] Adolf Hurwitz. Über die Komposition der quadratischen Formen.Mathematische Annalen,
88:1–25, 1923.
[11] Pravesh K. Kothari and Stefan Tudose. On Brouwer’s Laplacian conjecture.arXiv
preprint, June 2026. Resolution of Brouwer’s Laplacian eigenvalue sum conjecture via the
Grone–Merris–Bai theorem on split graphs.
[12] P. W. H. Lemmens and J. J. Seidel. Equi-isoclinic subspaces of Euclidean spaces.Indaga-
tiones Mathematicae, 76(2):98–107, 1973.
[13] Johann Radon. Lineare Scharen orthogonaler Matrizen.Abhandlungen aus dem Mathe-
matischen Seminar der Universität Hamburg, 1:1–14, 1922.
[14] William K. Wootters and Brian D. Fields. Optimal state-determination by mutually
unbiased measurements.Annals of Physics, 191(2):363–381, 1989.
[15] Ruisong Yuan and Xiao-Dong Zhang. On the Brouwer-type conjecture for signless
Laplacian eigenvalues of graphs.arXiv preprint, September 2026. Proof of the Ashraf–
Omidi–Tayfeh-Rezaie signless Laplacian Brouwer conjecture.
14
