# Positive-Semidefinite Graph Positivity, Exact Rank Phase Transitions, the O(m) Loop-Model Cycle-Packing Law, and the Octonionic Clifford Disproof of Bipartite PSD-Positivity for K_{3,3}

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-3ZN2S9WGDZ8WT9JD` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/psd-graph-positivity-clifford-chasm (`v1.0.0`)  
**Canonical PDF SHA-256:** `3aa22c1312d931433d1d48dc8e307fb90dbfb62af6d5e5a0a0098aee60e98935`

## Abstract

For a finite simple graph H = (V, E) and an n x n real symmetric matrix A, the graph homomorphism density t(H, A) := n^{-|V|} sum_{phi: V -> [n]} prod_{uv in E} A_{phi(u), phi(v)} has been studied extensively over all symmetric kernels S (Lovasz's Positive Graph Conjecture) and entrywise nonnegative matrices N (Sidorenko's conjecture). Here we initiate a systematic theory over the intermediate positive semidefinite (PSD) Gram cone S_+ = {A >= 0}, defining the PSD-negativity rank threshold r_-(H) := inf{rank(A) : A >= 0, t(H, A) < 0} in {1, 2, 3, ..., inf}, and establish five structural theorems: (1) Rank-1 Parity Dichotomy and PSD-Sidorenko Cone Inversion: r_-(H) >= 2 if and only if every odd integer k >= 1 appears with even multiplicity in the degree sequence of H; every graph with an odd degree >= 3 fails PSD-Sidorenko at rank 1, whereas every cycle C_k (including odd cycles K_3, C_5, ...), path P_k, and even star K_{1,2r} satisfies PSD-Sidorenko for all A >= 0. Combined with a universal Schur-product positivity theorem for generalized theta graphs Theta_{a_1,...,a_m}, this completely classifies all connected graphs on <= 4 vertices. (2) Exact Rank-2 O(2) Harmonic Positivity and Rigidity: decomposing binary cubics T in Sym^3(R^2) into spin-1 and spin-3 harmonics (z_1, z_3), we prove 16 K_4(T) = 2|z_1^2 + conj(z_1) z_3|^2 + 4|z_1|^2(|z_1|^2+|z_3|^2) >= 0 (equality iff z_1 = 0) and the sharp two-square lower bound K_{3,3}(T) >= (2/9)||T||_F^6 >= 0 (unique O(2)-extremizer e_0 otimes e_1^2), proving r_-(K_4) >= 3 and r_-(K_{3,3}) >= 3. (3) Universal O(m) Cycle-Packing Law and Exact Rank Phase Transitions: via odd-order Waring surjectivity and axisymmetric tensors T_{m,x} in Sym^{2r+1}(R^{m+1}), Z_H(T_{m,x}) equals the exact vertex-disjoint cycle-packing polynomial sum_C m^{c(C)} x^{|V|-|V(C)|}, proving exact phase transitions r_-(P_10) = 2 for the Petersen graph (explicit 3x3 rank-2 integer PSD witness hom = -171353661319631) and r_-(K_4) = 3 (Z_{K_4}(T_{m,x}) = x^4 + 4mx + 3m attaining 3m(1 - m^{1/3}), explicit 5x5 and 4x4 rank-3 integer PSD witnesses hom = -163391 and -570474125122645855). (4) All Even Complete Graphs K_{2k} (2k >= 4) Fail PSD-Positivity: under x = -t m^{1/3}, m^{-2k/3} Z_{K_{2k}}(T_{m, -t m^{1/3}}) -> P_{2k}(t) = (2k)![z^{2k}] exp(tz - z^3/6), and Polya-Schur Bessel multiplier sequences 1/Gamma(alpha + s + 1) (alpha in {-2/3, -1/3, 1/3, 2/3}) prove P_{2k}(t) has floor(2k/3) >= 1 simple positive roots, forcing r_-(K_{2k}) < inf for all k >= 2. (5) Exact Operator Trace Identities and Octonionic Clifford Disproof for K_{3,3}: with W = sum_a M_a otimes M_a and swap S, Z_{Prism}(T) = tr(W^3) = sum (tr M_a M_b M_c)^2 >= 0 while Z_{K_{3,3}}(T) = tr(S W^3) = sum tr((M_a M_b M_c)^2) = tr(W_{Sym^2}^3) - tr(W_{Lambda^2}^3). Embedding p anticommuting real symmetric Clifford involutions Gamma_1, ..., Gamma_p in Sym_q(R) yields Z_{K_{3,3}}(T_Gamma) = 6 q p (-p^2 + 6p - 4), flipping from +480 at p = 5 to -2304 at p = 6. Via the octonionic representation Cl_{6,0} -> Sym_{16}(R) and 4-vector Waring polarization, we obtain an explicit 192x192 rank-22 integer PSD matrix A_{192} with hom(K_{3,3}, A_{192}) = -9437184 < 0, proving 3 <= r_-(K_{3,3}) <= 22 and refuting bipartite PSD-positivity. Nineteen standalone theorems are formally verified in Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound, 0 Lean.ofReduceBool), paired with an AST-pure zero-float Python suite (5/5 pytest, master_sha256 63950f5e2b77802af8cad2eff531a1d5d891621719ad0b8c121a854cb59ff22c). Repository: https://github.com/lluiseriksson/psd-graph-positivity-clifford-chasm (v1.0.0).

## Full Extracted Text

--- Page 1 ---
Positive-Semidefinite Graph Positivity, Exact Rank
Phase Transitions, theO(m)Loop-Model
Cycle-Packing Law, and the Octonionic Clifford
Disproof of Bipartite PSD-Positivity forK3,3
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
For a finite simple graph H = ( V,E)and an n×n real symmetric matrix A, the
graph homomorphism density t(H,A) := n−|V|∑
ϕ:V→[n]
∏
uv∈E Aϕ(u),ϕ(v) has been stud-
ied extensively over two extremal cones: all symmetric kernelsS(Lovász’s Positive Graph
Conjecture) and entrywise nonnegative matricesN (Sidorenko’s conjecture). Here we ini-
tiate a systematic theory over the intermediatepositive semidefinite (PSD) Gram cone
S+ = {A⪰ 0}, where t(H,A) = Ex1,...,x|V| ∼µ[∏
uv∈E⟨xu,xv⟩]is the graph-coupled inner-
product expectation of a finite vector cloud in Rd. We define thePSD-negativity rank
threshold r−(H) := inf{rank(A) : A⪰ 0, t(H,A) < 0}∈{ 1,2,3,...,∞} and establish five
structural theorems:
1. Rank-1Parity Dichotomy and PSD-Sidorenko Cone Inversion.A graphH satisfies
r−(H) ≥2if and only if every odd integerk≥ 1occurs with even multiplicity in the degree
sequence ofH. Every graph containing a vertex of odd degreek≥ 3fails PSD-Sidorenko
(t(H,A) ≥t(K2,A)|E|) already at rank1, whereas every cycleCk (including odd cycles
K3,C5,... ), pathPk, and even starK1,2r satisfies PSD-Sidorenko for allA⪰ 0, inverting
the classical Sidorenko cone. Combined with a universal Schur-product positivity theorem
for generalized theta graphsΘa1,...,am, this yields a complete classification of all connected
graphs on≤4vertices.
2. Exact Rank-2 O(2)Harmonic Positivity and Rigidity forK4 and K3,3.Decom-
posing the binary cubic moment tensorT∈Sym 3(R2)into spin-1and spin-3harmonics
(z1,z3), we prove the exact identity16K4(T) = 2|z2
1 + z1z3|2 + 4|z1|2(|z1|2 + |z3|2) ≥0
(equality iffz1 = 0) and the sharp two-square lower boundK3,3(T) ≥2
9 ∥T∥6
F ≥0(unique
O(2)-extremizere 0 ⊙e2
1), provingr−(K4)≥3andr −(K3,3)≥3.
3. Universal O(m)Cycle-Packing Law and Exact Phase Transitions at r− =
2,3.By odd-order Waring surjectivity, rank-d PSD-positivity of any(2 r+ 1)-regular
graph H is equivalent to nonnegativity of the tensor contractionZH(T)on Sym2r+1(Rd).
On axisymmetric tensors Tm,x ∈Sym 2r+1(Rm+1), ZH(Tm,x)equals the exact vertex-
disjoint cycle-packing polynomial∑
Cmc(C)x|V|−|V(C)| . This establishes exact rank phase
transitions r−(P10) = 2for the Petersen graph (realized by a3×3rank-2integer PSD
matrix withhom(P10,APet) = −171,353,661,319,631) andr−(K4) = 3(with ZK4 (Tm,x) =
x4 + 4mx+ 3mattaining3 m(1 −m1/3), realized by explicit5×5and4 ×4rank-3integer
PSD matrices giving−163,391and−570,474,125,122,645,855).
4. PSD-Negativity of All Even Complete Graphs K2k (2k≥ 4).Under x =
−tm1/3, m−2k/3ZK2k(Tm,−tm1/3 )converges to the generalized Airy polynomialP2k(t) =
(2k)![z2k] exp(tz−z 3/6). Applying Pólya–Schur Bessel multiplier sequences γs(α) =
1/Γ(α+ s+ 1)( α∈{− 2
3 ,−1
3 ,1
3 ,2
3 }) proves thatP2k(t)has ⌊2k/3⌋≥ 1simple positive
roots, forcinginf t>0 P2k(t)<0andr −(K2k)<∞for everyk≥2.
1
AIRR.SCIENCE  ·  ARR-2026-3ZN2S9WGDZ8WT9JD v1  [Mathematics]  2 Dec 2026

--- Page 2 ---
5. Exact Operator Trace Identities and the Octonionic Clifford Disproof for
K3,3.With W := ∑d
a=1 Ma ⊗Ma and the swapS, we proveZPrism(T) = tr(W3) =∑
a,b,c(tr(MaMbMc))2 ≥0and ZK3,3 (T) = tr(SW3) = ∑
a,b,ctr((MaMbMc)2) = tr(W3
Sym2 )−
tr(W3
Λ2 ). Embedding p anticommuting real symmetric Clifford involutionsΓ1,..., Γp ∈
Symq(R)into a bipartite symmetric3-tensor TΓ ∈Sym 3(Rp+q)yields the exact law
K3,3(TΓ) = 6 qp(−p2 + 6p− 4), which flips sign from+480at p = 5to −2304at
p = 6. Using the octonionic representationCl6,0 ↪→Sym16(R)and exact4-vector War-
ing polarization produces an explicit192 ×192rank-22integer PSD matrix A192 with
hom(K3,3,A192) = −9,437,184 < 0, proving3 ≤r −(K3,3) ≤22and refuting bipartite
PSD-positivity.
Nineteen standalone theorems are formally verified in Lean 4.36.0 (zerosorry, zero warnings,
zero Classical.choice, zeroQuot.sound, zeroLean.ofReduceBool), paired with an AST-
pure zero-float Python verification suite.
1 Introduction: Three Cones of Graph Homomorphism Densities
Let H = (V,E)be a finite simple graph and letA = (Aij)n
i,j=1 ∈R n×n be a real symmetric
matrix. Thehomomorphism countandhomomorphism densityofHinAare defined by
hom(H,A) :=
∑
ϕ:V→[n]
∏
uv∈E
Aϕ(u),ϕ(v), t(H,A) := 1
n|V| hom(H,A).(1)
In the theory of graph limits and extremal combinatorics [12], the sign and extremal behavior of
t(H,A)have been investigated primarily on two cones of symmetric matrices:
• The unconstrained symmetric spaceS= {A= AT}.A graph H is calledpositive(in the
sense of Antolín Camarena–Csóka–Hubai–Lippner–Lovász [3]) ift(H,A) ≥0for all symmetric
matrices A∈S . The Positive Graph Conjecture [3] posits thatH is positive onSif and only
if H admits a cut-involution (gluing two mirror copies of a graph along an independent set).
Any graph with an odd number of edges fails onStrivially viaA=−Jn.
• The entrywise nonnegative coneN= {A= AT, Aij ≥0}.On N, every graph satisfies
t(H,A) ≥0trivially, and Sidorenko’s conjecture [16, 5, 8, 17] asserts thatt(H,A) ≥t(K2,A)|E|
holds for every bipartite graphH (while every non-bipartite graph fails onNvia any bipartite
adjacency matrix).
In this work, we investigate the natural third cone lying geometrically betweenSand N—
neither contained inN nor equal toS—namely thepositive semidefinite (PSD) Gram
cone
S+ :=
⋃
n≥1
Sn
+,S n
+ :={A∈R n×n :A=A T, A⪰0}.
Every A∈S n
+ of rank d factors as A = XXT for X∈R n×d with rows v1,...,v n ∈R d, so
Aij = ⟨vi,vj⟩. Under this Gram representation,t(H,A)is the expectation of a graph-coupled
inner product over i.i.d. draws from the empirical measureµ=1
n
∑n
i=1 δvi onR d:
t(H,A) =E x1,...,x|V|∼µ
[∏
uv∈E
⟨xu,xv⟩
]
= 1
n|V|
∑
α:E→[d]
∏
u∈V
( n∑
i=1
∏
e∋u
vi,α(e)
)
.(2)
For ak-regular graph H, writing T := ∑n
i=1 v⊗k
i ∈Sym k(Rd)for the k-th empirical moment
tensor, (2) becomes theO(d)-invariant tensor network contraction
hom(H,A) =Z H(T) :=
∑
α:E→[d]
∏
u∈V
T(α(e))e∋u,(3)
directly connecting extremal graph homomorphism theory toO(d)random tensor models [4, 10],
Waring decompositions of symmetric tensors [11], and reflection positivity [7].
2

--- Page 3 ---
Table 1: Exact classification of PSD-positivity, rank thresholdsr−(H), and PSD-Sidorenko
behavior across canonical graph families. Every explicit negative witness and rank-2SOS bound
is certified in zero-float arithmetic and Lean 4.36.0.
GraphH|V|,|E|Deg. seq.r −(H)PSD-Sid. Mechanism / Certificate
Pk (k≥1)k+1,k2,...,2,1,1∞Yes Spectral Jensen on1 T Ak1
Ck (k≥3)k,k2 k ∞Yestr(A k)≥⟨u,Au⟩ k (cone inversion)
K1,2r (even star)2r+1,2r2r,1 2r ∞Yes Hölder on
∑
i(A1)2r
i
K1,3,K 3+e4,3/4,4 3,1 3 /3,2 2,1 1No Odd mult. of deg.3:hom =−5,−245
Θa,K 2,s,C 4+evaries varies∞No (odd≥3) Schur product1 T (Aa1 ◦···◦A am)1≥0
Kr,2s, Prism,Q3 varies varies∞No (odd≥3) Even powers / cut-involution /
∑
(trMaMbMc)2
PetersenP10 10,15 3 10 2No3×3rank-2A Pet:hom =−1.71×10 14
K4 (tetrahedron)4,6 3 4 3NoO(2)SOS (d≤2) vs.5×5A 5 (−163,391)
K2k (k≥2)2k,
(2k
2
)
(2k−1)2k <∞NoO(m)loop model + Pólya–Schur Bessel zeros
K3,3 (bipartite)6,9 3 6 ∈[3,22]NoO(2)sharp 2
9 ∥T∥6
F vs.Cl 6,0 A192 (−9.44×10 6)
Definition 1.1(PSD-Positivity and Rank Threshold).A finite simple graphH isrank- d PSD-
positiveif t(H,A) ≥ 0for all A∈ S+ with rank(A) ≤d , anduniversally PSD-positiveif
t(H,A)≥0for allA∈S +. ItsPSD-negativity rank thresholdis
r−(H) := inf
{
rank(A) :A∈S +, t(H,A)<0
}
∈{1,2,3,...,∞},
with the conventioninf∅=∞(meaningHis universally PSD-positive).
Because every A∈ S+ has nonnegative eigenvalues, many graphs that arenotpositive
on Sbecome universally PSD-positive: for example, every odd cycleC2r+1 has t(C2r+1,A) =
n−(2r+1) tr(A2r+1) ≥0, everypathPk hast(Pk,A) = n−(k+1)1TAk1 ≥0, andK2,3 hast(K2,3,A) =
n−51T(A2)◦31 ≥0by Schur’s product theorem [15]. Conversely, even simple trees such as the
clawK1,3 can be PSD-negative at rank1.
This raises three sharp structural questions:
Q1. Which graphs satisfyr−(H) = 1, which satisfy1 < r−(H) <∞, and what happens to
Sidorenko’s inequality onS+?
Q2. Does r−(H)exhibit sharp finite-rank phase transitions—for instance, canH be globally
PSD-positive at rank2yet strictly PSD-negative at rank3, or globally positive through
rank8yet negative at higher rank?
Q3. Are all regular bipartite graphs with even odd-degree multiplicity—most notablyK3,3—
universally PSD-positive?
The main surprise of this paper is thatQ3has anegativeanswer whose obstruction is genuinely
high-dimensional and non-abelian:K3,3 is strictly positive for all rank-≤2PSD matrices with the
sharp O(2)-invariant lower boundK3,3(T) ≥2
9 ∥T∥6
F (and remains strictly positive throughout
numerical optimization up to rank8), yet fails PSD-positivity at rank22via the minimal real
symmetric representation of the octonionic Clifford algebraCl6,0 [14, 9, 1]! Meanwhile,K4 exhibits
an exact phase transitionr−(K4) = 3, the Petersen graphP10 satisfies r−(P10) = 2, and every
even complete graphK2k (2k≥ 4) satisfies r−(K2k) <∞ via Pólya–Schur real-rootedness of
generalized Airy polynomials. Table 1 summarizes the complete landscape proved in Sections 2–5.
2 Rank-1 Parity Dichotomy, PSD-Sidorenko Cone Inversion, and
Schur-Product Positivity
We begin at the bottom of the rank hierarchy (rank(A) = 1) and establish the exact degree-
multiplicity criterion forr−(H) = 1together with the universal Schur-product positivity family.
3

--- Page 4 ---
Theorem 2.1(Rank-1Odd-Degree Parity Dichotomy and PSD-Sidorenko Obstruction).Let
H = (V,E)be a finite simple graph with degree multiset{degH(u) : u∈V} , and letmk(H) :=
|{u∈V: deg H(u) =k}|denote the multiplicity of degreek.
(1) (Exact Rank-1PSD-Positivity Criterion.)We have r−(H) ≥2(i.e., t(H,vvT) ≥0for every
n≥1andv∈R n) if and only ifmk(H)is even for every odd integerk≥1.
(2) (Rank-1Obstruction to PSD-Sidorenko.)If H has at least one vertex of odd degreek≥ 3, then
H fails the PSD-Sidorenko inequalityt(H,A) ≥t (K2,A)|E| already at rank1: specifically,
for n = 2 k + 1and v = ( −2,1,..., 1) ∈R n, A = vvT ∈ Sn
+ satisfies t(H,A) = 0 <
((2k −2)/(2 k + 1))2|E|=t(K2,A) |E|.
(3) (PSD-Sidorenko Cone Inversion.)Every cycleCk (k≥ 3, including all odd cyclesK3,C5,... ),
every pathPk (k≥ 1), and every even starK1,2r (r≥ 1) satisfiest(H,A) ≥t(K2,A)|E| for
everyA∈S +.
Proof.For anyv= (v 1,...,v n)∈R n andA=vv T, (1) factors identically as
t(H,vvT) =
∏
u∈V
(
1
n
n∑
i=1
vdegH(u)
i
)
=
∏
k≥0
(
E[vk]
)mk(H).(4)
(1)If mk(H)is even for every odd k, then every factor in(4) is either E[v2r]m2r ≥0or
(E[v2r+1]2)m2r+1/2 ≥0, sot(H,vv T)≥0.
Conversely, suppose that some odd degreekj has odd multiplicitymkj (H). Let k1 < k2 <
···< k s be all distinct odd degrees withmki(H) ≥1, and choose distinct positive reals0 <
a1 <a2 <···<a s. Consider thes×s generalized Vandermonde matrixVi,r := aki
r . We claim
det(V) ̸= 0: indeed, if∑s
i=1 ciaki
r = 0for all r= 1,...,s , then the polynomialp(x) = ∑s
i=1 cixki
has at leastsdistinct positive rootsa1,...,a s, whereasphas at mostsnonzero terms and therefore
at mosts−1sign changes in its coefficients; by Descartes’s rule of signs,c1 =···=c s = 0.
Because V is invertible, there exists a vectorw= (w1,...,w s) ∈R s solving ∑s
r=1 wrakj
r = −1
and ∑s
r=1 wraki
r = +1for all i̸= j. Writewr = w+
r −w−
r with w+
r ,w−
r ≥0, setZ := ∑s
r=1 |wr|> 0,
and define the probability measure
µ:= 1
Z
s∑
r=1
(
w+
r δ+ar +w−
r δ−ar
)
.
Since eachki is odd,Eµ[Xki] = Z−1 ∑s
r=1(w+
r −w−
r )aki
r = Z−1 ∑s
r=1 wraki
r , which equals−Z−1 <
0for i= jand+ Z−1 >0for i̸= j. Everyevenmomentsatisfies Eµ[X2r] = Z−1 ∑s
r′=1 |wr′|a2r
r′ >0.
Approximating the nonnegative weightsw±
r /Z by rational probabilitiesp±
r /N preserves all strict
moment signs by continuity of finite linear combinations, yielding a finite vectorv∈R N (repeating
±ar with multiplicityp±
r ) such thatE[vkj ] <0while every other odd and even moment in(4) is
strictly positive. Becausemkj (H)is odd,t(H,vv T)<0, sor −(H) = 1.
(2)For k≥ 3odd and v = (−2,1,..., 1) ∈R 2k+1, we have∑
ivk
i = (−2)k + 2k = 0and∑
ivi = 2k −2 >0. Hence t(K2,vvT) = (E[v])2 = ((2k −2)/(2k + 1))2 >0, whereas(4) contains
the factorE[vk] = 0, givingt(H,vv T) = 0.
(3)Let A∈ Sn
+ have spectral decomposition A = ∑n
r=1 λruruT
r with λr ≥ 0, and let
u := n−1/21be the unit all-ones vector, withpr := ⟨u,ur⟩2 (∑n
r=1 pr = 1). Then t(K2,A) =
n−21TA1= n−1⟨u,Au⟩= n−1 ∑
rprλr. By Jensen’s inequality for the convex mapλ↦→λk on
[0,∞):
t(Pk,A) = 1
nk+1 1TAk1= 1
nk
n∑
r=1
prλk
r ≥
(
1
n
n∑
r=1
prλr
)k
=t(K2,A) k,
t(Ck,A) = 1
nk tr(Ak) = 1
nk
n∑
r=1
λk
r ≥ 1
nk
n∑
r=1
prλk
r ≥t(K2,A) k (pr ≤1).
4

--- Page 5 ---
For the even starK1,2r, writingdi := (A1)i, Hölder’s inequality (power-mean convexity ofx↦→x2r
onR) yields
t(K1,2r,A) = 1
n2r+1
n∑
i=1
d2r
i = 1
n
n∑
i=1
(di
n
)2r
≥
(
1
n2
n∑
i=1
di
)2r
=t(K 2,A) 2r.
Remark2.2 (Cone Inversion BetweenNand S+).Theorem 2.1(2)–(3) exhibits a strikingcone
inversionbetween the classical nonnegative Sidorenko coneNand the PSD coneS+: onN, every
bipartite graphK2,3,K3,3,Q3 satisfies Sidorenko’s inequality while every odd cycleK3,C5,... fails;
on S+, every odd cycleK3,C5,... satisfies PSD-Sidorenko unconditionally whileK2,3,K3,3,Q3
all fail already at rank1.
Next, Schur’s product theorem [15] generates an infinite family of universally PSD-positive
graphs that arenotpositive onS(for instance, having an odd number of edges).
Proposition 2.3(Universal Schur-Product Positivity Family).LetA∈S n
+.
(1) For any integersm≥ 1and a1,...,a m ≥1, the generalized theta graphΘa1,...,am (two poles
joined byminternally vertex-disjoint paths of lengthsa1,...,a m) satisfies
t(Θa1,...,am,A) = 1
n|V| 1T(
Aa1 ◦Aa2 ◦···◦A am
)
1≥0,
where ◦denotes the Hadamard (entrywise) product. In particular, every complete bipartite
graph K2,s = Θ2,...,2 (s≥ 1), the diamondC4 + e = Θ1,2,2, and the house graphΘ1,2,3 are
universally PSD-positive (r−(H) =∞).
(2) The bull graph (a triangle with pendant edges at two vertices) satisfiest(Bull,A) = n−5(A1)T(A◦
A2)(A1)≥0, sor −(Bull) =∞.
(3)Every complete bipartite graphKr,2s with an even part satisfies
t(Kr,2s,A) = 1
nr+2s
∑
x1,...,xr


n∑
y=1
r∏
i=1
Axiy


2s
≥0,
and every Lovász cut-involution graph (including the prismK3□K2 and hypercubeQd) satisfies
r−(H) =∞.
Proof. Since A⪰ 0, every matrix powerAaj (aj ≥1) is positive semidefinite. By Schur’s product
theorem [15], the Hadamard productB := Aa1 ◦···◦A am is positive semidefinite, sovTBv≥ 0
for everyv∈R n. Setting v=1gives (1), and setting v= A1with B = A◦A 2 gives (2). Part (3)
is immediate from summing even powers and from [3].
3 Exact Rank-2O(2)Harmonic Positivity and Rigidity forK4
andK 3,3
To classify rank-2PSD matrices for3-regular graphs (K4 and K3,3), we pass via(3) to the space
Sym3(R2)of binary cubic symmetric3-tensors T = (Tijk)i,j,k∈{0,1}, uniquely parametrized by the
four components
t0 :=T000, t 1 :=T001 =T010 =T100, t 2 :=T011 =T101 =T110, t 3 :=T111,
with Frobenius norm squared∥T∥2
F = t2
0 + 3t2
1 + 3t2
2 + t2
3. Under the orthogonal groupO(2),
Sym3(R2)decomposes into two irreducible representationsV1 ⊕V3 of spin1(trace vector) and
spin3(harmonic binary cubic), given in complex coordinates by
z1 :=a+ib:= (t 0 +t2) +i(t1 +t3), z 3 :=c+id:= (t 0 −3t2) +i(3t1 −t3),(5)
5

--- Page 6 ---
with inverse transformation4(t0,t1,t2,t3) = (3a+ c, b+ d, a−c, 3b−d ). Setting R1 := |z1|2 =
a2 +b2,R 3 :=|z3|2 =c2 +d2, and the unique degree-4O(2)-invariant coupling
C13 := Re
(
z3
1z3
)
= (a3 −3ab2)c+ (3a2b−b 3)d,(6)
we have ∥T∥2
F = 3
4 R1 + 1
4 R3 and |C13| ≤R3/2
1 R1/2
3 by Lagrange’s identity R3
1R3 −C 2
13 =
(Im(z3
1z3))2 ≥0.
Theorem 3.1(Exact Rank-2 O(2)Harmonic Positivity and Rigidity forK4).For every T∈
Sym3(R2)with O(2)harmonic coordinates( z1,z3)as in (5), the tetrahedral contractionK4(T) :=∑
i,j,k,l,m,n∈{0,1}TijkTilmTjlnTkmn satisfies the exact sum-of-squares identity
16K4(T) = 6|z 1|4 + 6|z1|2|z3|2 + 4 Re
(
z3
1z3
)
= 2
⏐⏐z2
1 + z1 z3
⏐⏐2 + 4|z1|2(
|z1|2 +|z3|2)
≥0.(7)
Consequently, for every PSD matrixA= XXT ∈Sn
+ of rank≤2(rows v1,...,v n ∈R 2), we have
t(K4,A) ≥0, with equality if and only ifz1 = 0, i.e.,∑n
i=1 ∥vi∥2vi = 0. In particular,r−(K4) ≥3,
and equality is attained by the rank-2equilateral triangle Gram matrixAtri = 3
2 I3 −1
2 J3.
Proof. Substituting4( t0,t1,t2,t3) = (3a+ c,b + d,a−c, 3b−d )into the11-monomial polynomial
K4(T) =t 4
0 + 6t2
0t2
1 + 12t0t2
1t2 + 4t0t3
2 + 3t4
1 + 4t3
1t3 + 12t2
1t2
2 + 12t1t2
2t3 + 3t4
2 + 6t2
2t2
3 +t4
3
yields the first equality in(7) (notice that the pure spin-3coefficient|z3|4 vanishes identically
because K4 is non-bipartite and therefore admits no±1edge orientation matching opposite spin-3
charges across every edge). Expanding the Hermitian square gives
⏐⏐z2
1 + z1 z3
⏐⏐2 =|z 1|4 +|z1|2|z3|2 + 2 Re
(
z2
1 ·z1z3
)
=|z 1|4 +|z1|2|z3|2 + 2 Re
(
z3
1z3
)
.
Multiplying by2and adding4 |z1|2(|z1|2 + |z3|2)proves the second equality in(7). Both terms
are manifestly nonnegative, and their sum vanishes if and only if|z1|2(|z1|2 + |z3|2) = 0, which
forces z1 = 0. Since z1 = (∑
i(x3
i + xiy2
i)) + i(∑
i(x2
iyi + y3
i)), the conditionz1 = 0is equivalent
to ∑n
i=1 ∥vi∥2vi = 0. For the equilateral trianglevk = (cos 2πk
3 ,sin 2πk
3 )( k = 0,1,2), ∥vk∥= 1
and ∑ vk = 0, so t(K4,Atri) = 0. All algebraic steps are formally certified in Lean 4.36.0
(o2_k4_harmonic_identity,o2_k4_nonneg,o2_k4_equality_forces_traceless).
Even more surprisingly, for the bipartite graphK3,3 at rank2, the contractionK3,3(T)does
not even touch zero for any nonzeroT∈Sym3(R2): it obeys a sharp positive spectral floor!
Theorem 3.2(Sharp Rank-2Lower Bound and UniqueO(2)Extremizer for K3,3).For every
T∈Sym 3(R2)withO(2)harmonic coordinates(z 1,z3), theK3,3 contraction
K3,3(T) :=
∑
i1,i2,i3,j1,j2,j3,k1,k2,k3∈{0,1}
Ti1i2i3 Tj1j2j3 Tk1k2k3 Ti1j1k1 Ti2j2k2 Ti3j3k3
satisfies the exactO(2)-invariant identity
256K3,3(T) = 51R 3
1 + 99R2
1R3 + 9R1R2
3 +R3
3 + (72R1 + 24R3)C13,(8)
and the sharp universal lower bound
K3,3(T)≥ 2
9 ∥T∥6
F ≥0.(9)
Equality in (9) holds if and only ifT is a scalar multiple of anO(2)-rotation ofe0 ⊙e2
1 (i.e.,
|z3|= 3|z1|andC 13 =−|z1|3|z3|). In particular,r−(K3,3)≥3.
6

--- Page 7 ---
Proof. Direct polynomial expansion ofK3,3(T)under4( t0,t1,t2,t3) = (3a+ c,b + d,a−c, 3b−d )
proves (8) (formally verified in Lean 4.36.0 aso2_k33_harmonic_identity). Set x := |z1|=√R1 ≥0and y := |z3|= √R3 ≥0. Because72 R1 + 24R3 ≥0and C13 ≥−x3y (by Lagrange’s
identitycauchy_schwarz_c13_identity), we obtain
256K3,3(T)≥51x 6 −72x5y+ 99x4y2 −24x3y3 + 9x2y4 +y6.
Since ∥T∥2
F = 1
4 (3x2 + y2), we have9 ·256 ·2
9 ∥T∥6
F = 8(3x2 + y2)3. Subtracting yields the exact
two-square factorization (verified aso2_k33_sharp_two_square_identity):
9
(
51x6 −72x5y+ 99x4y2 −24x3y3 + 9x2y4 +y6)
−8(3x2 +y2)3
= (y−3x) 2
[
(y2 + 3xy)2 + 27x2(y−x) 2
]
≥0.(10)
Forx,y≥ 0, the bracketed quartic vanishes only at(x,y) = (0,0), so equality holds if and only
if y = 3x and C13 = −x3y (Theorem o2_k33_extremizer_rigidity). Rotating z1 onto the
positive real axis givesa= x> 0, b= 0, c= −3x, d= 0, whence( t0,t1,t2,t3) = (0,0,x, 0), i.e.,
T=x(e 0 ⊙e2
1).
4 Universal O(m)Cycle-Packing Law, Exact Rank Phase Transi-
tions, and All Even Complete Graphs
We now show how the rank-2positivity ofK4 breaks sharply at rank3, how the Petersen graph
breaks already at rank2, and howeveryeven complete graphK2k (2k≥ 4) fails PSD-positivity
at finite rank. The key bridge between PSD matrices and symmetric tensors of odd order is
Waring surjectivity.
Lemma 4.1(Odd-Order Real Waring Equivalence).Let k = 2r+ 1 ≥1be odd and d≥ 1.
Every symmetrick-tensor T∈Sym k(Rd)admits a finite real decompositionT = ∑N
j=1 v⊗k
j with
v1,...,v N ∈R d. Consequently, for anyk-regular graphH,
r−(H) = inf
{
d≥1 :∃T∈Sym k(Rd)withZ H(T)<0
}
.(11)
Proof. It is classical [11] that{v⊗k : v∈R d}spans Symk(Rd)(for instance, by the polarization
identityk! ∏k
s=1 xs = 2−(k−1) ∑
ϵ∈{±1}k−1 (∏ϵs)(x1+∑k
s=2 ϵsxs)k). Hence everyT∈Sym k(Rd)can
be written asT = ∑N
j=1 cju⊗k
j with cj ∈R . Because k is odd, settingvj := sgn(cj)|cj|1/kuj ∈R d
gives v⊗k
j = cju⊗k
j and T = ∑N
j=1 v⊗k
j . TakingX∈R N×d with rowsvj yields A= XXT ∈SN
+
of rank ≤d with hom(H,A) = ZH(T). Conversely, every rank-≤d PSD matrix A = XXT
determinesT= ∑n
j=1 v⊗k
j ∈Sym k(Rd)withhom(H,A) =Z H(T).
Remark4.2.Note that foreven-regular (Eulerian) graphs such as K5 (k= 4),( −v)⊗4 = +v⊗4, so∑ v⊗4
j spans only the proper cone of sums-of-fourth-powers tensors rather than all ofSym4(Rd).
Indeed, our numerical tests findZK5 (T) <0easily on unconstrained Sym4(R3)while t(K5,A)
remained nonnegative on all tested PSD matrices; see Open Problem 7.2.
Theorem 4.3(Universal Axisymmetric O(m)Cycle-Packing Law).Let H = ( V,E)be any
(2r+ 1)-regular graph (r≥ 1), let m≥ 1and x∈R , and define the axisymmetric symmetric
tensorT m,x ∈Sym 2r+1(Rm+1)(indexed by{0,1,...,m}) by
(Tm,x)m,...,m =x,(T m,x)i,i,m,...,m = 1 (and all permutations, for0≤i≤m−1),
with all other entries zero. Then the tensor contractionZH(Tm,x)equals the exact bivariate
vertex-disjoint cycle-packing polynomial ofH:
ZH(Tm,x) =
∑
C
mc(C) x|V|−|V(C)| ,(12)
7

--- Page 8 ---
where the sum runs over all edge subsetsC⊆E whose connected components are vertex-disjoint
simple cycles (includingC= ∅), c(C)is the number of cycles inC, and|V(C)|is the number of
vertices covered byC.
Proof. In (3), an edge coloringα: E→{ 0,1,...,m} gives a nonzero product∏
u∈V(Tm,x)(α(e))e∋u
if and only if at every vertexu∈V , either all2r+ 1incident edges carry colorm (contributing
factor x), or exactly two incident edges carry the same coloriu ∈{0,...,m− 1}and the remaining
2r−1incident edges carry colorm (contributing factor1). Let C:= {e∈E : α(e) ̸= m}. Then
every vertex ofH has degree0or2in C, soCis a vertex-disjoint union of simple cycles. Moreover,
at every degree-2vertex ofC, both incident edges ofCmust share the same color in{0,...,m− 1},
forcing α to be constant on each cycle component ofC. Each of thec(C)cycles independently
receives any ofm colors, while each of the|V|−|V (C)|uncovered vertices contributes a factorx.
Summing over allCyields (12).
Theorem 4.3 immediately locks down exact finite-rank phase transitions at bothr−= 2and
r−= 3:
Corollary 4.4(Exact Rank Phase Transitionsr−(K4) = 3andr −(P10) = 2).
(1)TetrahedronK 4 (r−(K4) = 3):The cycle-packing polynomial ofK4 is
ZK4 (Tm,x) =x 4 + 4mx+ 3m,(13)
whose global minimum overx∈R is attained atx= −m1/3 with value3 m(1 −m1/3). At
m= 1(rank2), x4 + 4x+ 3 = (x+ 1)2((x−1)2 + 2) ≥0, consistent with Theorem 3.1; for
every m≥ 2(rank d= m+ 1 ≥3),3 m(1 −m1/3) <0. Explicitly, the5 ×5and4 ×4rank-3
integer PSD matricesA5 =X5XT
5 andA 4 =X4XT
4 with
X5 =


3 0 1
−3 0 1
0 3 1
0−3 1
0 0−3


, X 4 =


−38−12−15
−39 22 22
47−14 27
−3 0−50


satisfy hom(K4,A5) = −163,391 < 0and hom(K4,A4) = −570,474,125,122,645,855 < 0.
Combined with Theorem 3.1,r−(K4) = 3exactly.
(2) Petersen Graph P10 (r−(P10) = 2):Every vertex of P10 has degree3(multiplicity10,
even), sor−(P10)≥2by Theorem 2.1(1). Its cycle-packing polynomial is
ZP10 (Tm,x) =x 10 + 12mx5 + 10mx4 + 15mx2 + 20mx+ 6m2.(14)
Already atm = 1(rank2), ZP10 (T1,−2/3) = −15014
59049 ≈−0.2543 < 0. Explicitly, the3 ×3
rank-2integer PSD matrix
XPet =


4 1
−4 1
0−3

, A Pet =XPetXT
Pet =


17−15−3
−15 17−3
−3−3 9

∈S3
+
realizes T = 32 T1,−25/32 and gives hom(P10,APet) = −171,353,661,319,631 < 0. Hence
r−(P10) = 2exactly.
Proof. In K4, the nonempty cycle packings are4triangles (c= 1,|V (C)|= 3) and3Hamiltonian
4-cycles (c = 1,|V (C)|= 4), giving (13). For X5, ∑5
i=1 v⊗3
i = 18 T2,−23/18, so hom(K4,A5) =
(−23)4 + 8 ·183(−23) + 6·184 = −163,391; bothA5 and A4 are also verified directly by kernel
evaluation in Lean 4.36.0 (k4_integer_5x5_psd_witness, k4_integer_4x4_psd_witness). In
8

--- Page 9 ---
−2 −1.8 −1.6 −1.4 −1.2 −1 −0.8 −0.6 −0.4 −0.2 0 0.2
−5
0
5
x=−1(tangent)
A5:x=− 23
18
Axisymmetric fugacityx=T m,...,m/Ti,i,m,...,m
ZK4 (Tm,x) =x4 + 4mx+ 3m
m= 1(rank2):min = 0atx=−1 m= 2(rank3):min = 6(1−2 1/3)≈−1.560
m= 3(rank4):min = 9(1−3 1/3)≈−3.980 m= 4(rank5):min = 12(1−4 1/3)≈−7.049
Figure 1: Exact rank phase transition forK4 in the O(m)axisymmetric loop-model family
ZK4 (Tm,x) = x4 + 4mx+ 3m (Theorem 4.3 and Corollary 4.4). At rankd = 2( m = 1), the
curve kisses zero tangentially atx= −1and never goes negative (Theorem 3.1); for every rank
d=m+ 1≥3, a strictly negative trough opens with depth3m(m 1/3 −1)>0.
the Petersen graphP10, the nonempty cycle packings consist of12 5-cycles,10 6-cycles,15 8-cycles,
20 9-cycles (noteP10 is non-Hamiltonian and has girth5), and6pairs of vertex-disjoint5-cycles
(c= 2,|V (C)|= 10), yielding(14). ForXPet, ∑3
i=1 v⊗3
i has T001 = 32and T111 = 2 −27 = −25,
so hom(P10,APet) = 3210ZP10 (T1,−25/32) = −171,353,661,319,631(also cross-checked by direct
enumeration over all310 = 59,049maps inverify_psd_graph_positivity.py).
Corollary 4.5(Complete Classification of All Connected Graphs on≤4Vertices).Among
the6connected simple graphs on4vertices: P3, C4, and C4 + e are universally PSD-positive
(r−= ∞, Theorem 2.1 and Proposition 2.3);K1,3 and K3 + e satisfy r−= 1(Theorem 2.1); and
K4 satisfies r−(K4) = 3(Corollary 4.4). All connected graphs on≤3vertices (K1,K2,P2,K3)
satisfyr −=∞.
We now apply Theorem 4.3 to all even complete graphsK2k (k≥2).
Theorem 4.6(All Even Complete GraphsK2k (2k≥ 4) Fail PSD-Positivity).For every integer
k≥ 2, the(2 k−1)-regular complete graphK2k satisfies r−(K2k) <∞. More precisely, under the
scalingx=−tm 1/3 (t∈R),
limm→∞m−2k/3 ZK2k
(
Tm,−tm1/3
)
=P 2k(t) :=
⌊2k/3⌋∑
j=0
(−1)j (2k)!
6j j! (2k−3j)! t2k−3j,(15)
and the generalized Airy polynomialP2k(t)has exactly M := ⌊2k/3⌋≥ 1strictly simple positive real
roots. In particular,P2k(t)changes sign at its largest positive root and satisfiesinft>0 P2k(t) <0,
soZK2k(Tm,−t∗m1/3 )<0for all sufficiently largem.
Proof. In (12) for H = K2k, a vertex-disjoint cycle packingCwith c(C)cycles covering |V(C)|
vertices contributes underx=−tm 1/3 a term proportional to
mc(C)(−tm1/3)2k−|V(C)| = (−1) 2k−|V(C)|t2k−|V(C)| m
2k
3 −|V(C)|−3c(C)
3 .
Because every simple cycle has length≥3, we have|V(C)|≥ 3c(C), with equality if and only if
every component ofCis a triangle (3-cycle). Every packing containing a cycle of length≥4is
therefore suppressed by at leastm−1/3 relative tom2k/3. The number of packings ofj vertex-
disjoint triangles inK2k is (2k)!
(3!)j j! (2k−3j)! = (2k)!
6j j! (2k−3j)! , and for such packings(−1)2k−3j = (−1)j.
Dividing bym2k/3 and lettingm→∞proves (15).
9

--- Page 10 ---
To prove thatPN(t)( N = 2k≥ 4) has exactlyM = ⌊N/3⌋≥ 1simple positive roots, write
N= 3M+rwithr∈{0,1,2}, soP N(t) =trQN(t3)where
QN(u) =
M∑
j=0
(−1)j (3M+r)!
6j j! (3M+r−3j)! uM−j.
Reindexing bys:=M−j∈{0,1,...,M}and using 1
(M−s)! = s!
M!
(M
s
)
gives
QN(u) = (−1)M(3M+r)!
6M M!
M∑
s=0
(
M
s
)
s!
(3s+r)! (−6u)s.
By Gauss’s triplication formula for the Gamma function,(3s+ r)! = Γ(3s+ r+ 1) = cr33sΓ(s+
r+1
3 ) Γ(s+ r+2
3 ) Γ(s+ r+3
3 )with cr >0. For everyr∈{ 0,1,2}, one of the three shifted parameters
r+1
3 ,r+2
3 ,r+3
3 equals1(givingΓ( s+ 1) = s!, which cancels the numerators!identically), while
the other two have the formα1 + 1andα 2 + 1with
(α1,α2) =



(−2
3 ,−1
3 )ifr= 0,
(−1
3 ,+ 1
3 )ifr= 1,
(+1
3 ,+ 2
3 )ifr= 2,
satisfyingα 1,α2 >−1in all three cases. Since6 s/33s = (2/9)s, we obtain
QN(u) = (−1)M(3M+r)!
6M M!cr
M∑
s=0
(
M
s
)
1
Γ(α1 +s+ 1) Γ(α2 +s+ 1)
(
−2u
9
)s
.(16)
Now, for every realα>−1, the Bessel entire function
Φα(z) :=
∞∑
s=0
zs
s! Γ(α+s+ 1) =z −α/2Iα(2√z)
has genus0and only real negative zeros (equivalently,Jα(w)has only real zeros forα>− 1by
Lommel’s theorem [18]), soΦ α ∈LP+ belongs to the Laguerre–Pólya class of transcendental
entire functions with strictly negative zeros. By the Pólya–Schur theorem [13, 2] (and the
strict-simplicity refinement of Craven–Csordas [6, Theorem 2.7]), the multiplier sequenceγs(α) :=
1/Γ(α+s+1)sends any real-rooted polynomial with nonnegative roots (not identically a monomial)
to a polynomial whose nonzero roots are allreal, positive, and strictly simple. Starting from
(1 −w)M = ∑M
s=0
(M
s
)
(−w)s (w= 2u
9 ) and applyingγs(α1)followed by γs(α2)proves that QN(u)
has M = ⌊N/3⌋≥ 1strictly simple positive real roots0 < u1 <···< u M. Taking cube roots
gives M strictly simple positive real rootstj = u1/3
j of PN(t) = trQN(t3). Since PN(t) →+∞as
t→ +∞and tM >0is a simple root,PN(t) <0on( tM −ε,t M)for small ε> 0. Choosing any
t∗∈(tM −ε,t M), (15) forces ZK2k(Tm,−t∗m1/3 ) <0for all sufficiently largem, and Lemma 4.1
yieldsr −(K2k)<∞.
5 Exact Operator Trace Identities and the Octonionic Clifford
Disproof forK 3,3
For any bipartite3-regular graphH (such asK3,3 or Q3), every cycle has even length, so the
axisymmetric polynomial(12) contains only even powers ofx with strictly positive coefficients
and isstrictly positivefor all m≥ 1and x∈R . Moreover, Theorem 3.2 showsK3,3(T) ≥2
9 ∥T∥6
F
at rank2, and numerical optimization over Sym3(Rd)finds strictly positive minima across
d= 2,3,..., 8(attaining 2
9 , 1
18 , 2
81 , 1
72 for d= 2,3,4,5and 1
216 at d= 6). One might therefore be
tempted to conjecture thatK3,3 is universally PSD-positive!
10

--- Page 11 ---
We now shatter this conjecture by proving an exact operator trace representation that reveals
a hiddenantisymmetric sector −tr ((W|Λ2 )3), and then exciting that sector using the minimal
real symmetric representation of the octonionic Clifford algebraCl6,0.
Theorem 5.1(Exact Operator Trace Identities for the Prism andK3,3).Let T∈Sym 3(Rd)
be any real symmetric3-tensor, and letM1,...,M d ∈Sym d(R)be its symmetric matrix slices
(Ma)bc := Tabc. Define the symmetric operatorW∈Sym d2 (R)on Rd⊗Rd and the swap involution
S(u⊗v) :=v⊗uby
W:=
d∑
a=1
Ma ⊗Ma.
Then S commutes withW (preserving the orthogonal splittingRd ⊗R d = Sym2(Rd) ⊕Λ2(Rd)),
and:
ZPrism(T) = tr(W 3) =
d∑
a,b,c=1
(
tr(MaMbMc)
)2 = tr
(
(W|Sym2 )3)
+ tr
(
(W|Λ2 )3)
≥0,(17)
ZK3,3 (T) = tr(SW 3) =
d∑
a,b,c=1
tr
(
(MaMbMc)2
)
= tr
(
(W|Sym2 )3)
−tr
(
(W|Λ2 )3)
.(18)
Proof. Label the vertices ofK3,3 as L1,L2,L3 and R1,R2,R3 with9edge indices arranged in the
3×3grid
(a b c
d e f
g h i
)
, where rows indexL1,L2,L3 and columns indexR1,R2,R3:
ZK3,3 (T) =
d∑
a,b,c,d,e,f,g,h,i=1
TabcTdef TghiTadgTbehTcfi.
Contracting along the diagonal matching(a,e,i )expresses the three vertex pairs in terms of the
matrixW (p,q),(r,s) := ∑d
a=1(Ma)pr(Ma)qs = (∑d
a=1 Ma ⊗Ma)(p,q),(r,s):
∑
a
TabcTadg =W(b,d),(c,g),
∑
i
TghiTcfi =W(c,g),(f,h) ,
∑
e
TdefTbeh =W(f,h),(d,b) = (SW) T
(f,h),(b,d).
Here we used the symmetryTxyz = Txzy throughout. Summing over( b,d),(c,g),(f,h) ∈[d]2
yields
ZK3,3 (T) =
∑
(b,d),(c,g),(f,h)
W(b,d),(c,g) W(c,g),(f,h) W(f,h),(d,b) = tr
(
SW3)
.
By contrast, removing the swap betweenband d(joining( b,c,f )into a triangle and(d,g,h )into
a second triangle linked by matching(a,e,i)) yieldsZPrism(T) = tr(W3).
Now expand W3 = ∑d
a,b,c=1(MaMbMc) ⊗(MaMbMc)and apply the elementary identities
tr(X⊗X ) = (trX)2 and tr(S(X⊗X )) = tr(X2)to obtain the middle equalities in(17) and (18).
Finally,S(Ma⊗Ma)S = Ma⊗Ma, soS commutes withW; sinceS = +I on Sym2(Rd)and S = −I
onΛ 2(Rd), taking the trace on each invariant subspace yields the final equalities in(17)–(18).
Notice whyZK3,3 (T)can go negative even thoughZPrism(T) ≥0: for a triple ofanticommuting
real symmetric involutionsΓ a,Γb,Γc, the productΓ aΓbΓc isskew-symmetric((Γ aΓbΓc)T =
ΓcΓbΓa = −ΓaΓbΓc), so its square is−I and tr((ΓaΓbΓc)2) = −q <0! We now lift this Clifford
anticommutation into a completely symmetric3-tensorTΓ ∈Sym 3(Rp+q).
Theorem5.2(OctonionicCliffordDisproofofBipartitePSD-Positivityfor K3,3).LetΓ 1,..., Γp ∈
Symq(R)be p pairwise anticommuting real symmetric involutions (ΓT
a = Γ a,Γ 2
a = Iq, and
ΓaΓb+ ΓbΓa = 0for all1 ≤a<b≤p ). Define the bipartite symmetric3-tensorTΓ ∈Sym 3(Rp+q)
by setting, fora∈{1,...,p}andu,v∈{p+ 1,...,p+q},
(TΓ)a,u,v = (TΓ)u,a,v = (TΓ)u,v,a := (Γ a)u−p,v−p,(19)
and all other entries equal to zero. Then:
11

--- Page 12 ---
(1) (Exact Closed-Form Clifford Law.)TheK3,3 contraction satisfies
ZK3,3 (TΓ) = 6
p∑
a,b,c=1
tr
(
(ΓaΓbΓc)2
)
= 6qp
(
−p2 + 6p−4
)
.(20)
In particular,ZK3,3 (TΓ)>0for all1≤p≤5, whereasZ K3,3 (TΓ)<0for everyp≥6.
(2) (Minimal OctonionicCl6,0 Realization at Rank22.)By Radon–Hurwitz / Bott periodicity [14,
9, 1], the minimal matrix dimensionq supporting p = 6real symmetric anticommuting
involutions is q = 16, constructed explicitly from7octonionic8 ×8real skew-symmetric
anticommuting matricesS1,...,S 7 ∈so (8)viaΓ r := Sr ⊗J2 (1 ≤r≤ 7),Γ 8 := I8 ⊗X2,
Γ9 := I8 ⊗Z2 (yielding up to9involutions in Sym16(R)). Atp= 6,q = 16(rank d= p+ q=
22),
ZK3,3 (TΓ) = 6·16·6·(−4) =−2304<0.
(3) (Explicit192 ×192Integer Rank-22PSD Witness.)Applying the exact4-vector Waring
polarization identity
(x+y+z) 3 + (−x−y+z) 3 + (−x+y−z) 3 + (x−y−z) 3 = 24xyz(21)
to the6 ×8 = 48nonzero upper-triangular entries ofΓ 1,..., Γ6 produces an explicit matrix
X192 ∈ {−1,0,1}192×22 (each row of Hamming weight3) whose Gram matrix A192 :=
X192XT
192 ∈S192
+ (Z)has rank22, diagonal entries3, and exact homomorphism count
hom(K3,3,A192) = 4 6·(−2304) =−9,437,184<0, t(K 3,3,A192) =− 9,437,184
1926 <0.
Combined with Theorem 3.2, this proves3≤r−(K3,3)≤22.
Proof. (1)Partition the index set[p+q]intoredindices {1,...,p} andblueindices {p+1,...,p +q}.
By (19), TΓ is completely symmetric (since eachΓ a is symmetric) and vanishes unless its
three indices consist of exactly one red index and two blue indices. Thus an edge coloring
α: E(K3,3) →[p+ q]contributes a nonzero term toZK3,3 (TΓ)if and only if the red edges form a
perfect matchingMofK 3,3 and the blue edges form the complementary6-cycleC6 =K3,3 \M.
There are3! = 6perfect matchings of K3,3. For any fixed matchingM = {e1,e2,e3}with red
colors( a,b,c ) ∈[p]3, the three matching edges connect diametrically opposite pairs of vertices on
the complementary6-cycle C6, so walking cyclically aroundC6 encounters the red colors in the
exact periodic sequence(a,b,c,a,b,c ). Summing over the6blue edge indices alongC6 therefore
yields tr(ΓaΓbΓcΓaΓbΓc) = tr((ΓaΓbΓc)2). Summing over all6matchings and all( a,b,c ) ∈[p]3
proves the first equality in (20).
Now evaluatetr((ΓaΓbΓc)2)using the Clifford relationsΓ 2
a =Iq andΓ aΓb =−Γ bΓa (a̸=b):
•All three equal (a=b=c,ptriples):(Γ 3
a)2 = Γ6
a =Iq, trace+q.
• Exactly two equal (3p(p−1)triples):by cyclic invariance of the trace,(Γ aΓaΓb)2 = Γ2
b = Iq
and(Γ aΓbΓa)2 = (−Γb)2 =Iq, trace+q.
• All three distinct (p(p−1)(p−2)triples):movingΓ a,Γb,Γc past one another incurs three
transpositions (3minus signs), giving(Γ aΓbΓc)2 = (−1)3Γ2
aΓ2
bΓ2
c =−Iq, trace−q!
Summing these three contributions gives
p∑
a,b,c=1
tr
(
(ΓaΓbΓc)2
)
=q
(
p+ 3p(p−1)−p(p−1)(p−2)
)
=qp
(
−p2 + 6p−4
)
.
Multiplying by6establishes (20). Forp∈{ 1,2,3,4,5}, −p2 + 6p−4equals1 ,4,5,4,1 >0; for
p= 6, it flips to−4<0(and remains strictly negative for allp≥6).
12

--- Page 13 ---
1 2 3 4 5 6 7 8 9
−2
−1
0
·104
+480
−2304(d= 22)
Number of anticommutingClp,0 real symmetric involutionsp(q= 16, rankd=p+ 16)
ZK3,3 (TΓ) = 6qp(−p2 + 6p−4)
Positive regime (p≤5):+96,+768,+1440,+1536,+480
Negative Clifford regime (p≥6):−2304,−7392,−15360,−26784
Figure 2: The exact Clifford–Radon–Hurwitz sign transitionZK3,3 (TΓ) = 6qp(−p2 + 6p−4)at
q = 16(Theorem 5.2). For p≤ 5, the contraction remains strictly positive; atp= 6(minimal
octonionic Cl6,0 realization, rankd= 22), the antisymmetric sector−tr ((W|Λ2 )3)overwhelms
tr((W|Sym2 )3), flipping the sign to−2304and producing the explicit192×192integer PSD matrix
A192 withhom(K 3,3,A192) =−9,437,184<0.
(2)Let I2,X2,Z2 be the2 ×2identity and real Pauli matrices, andJ2 :=
(0−1
1 0
)
(JT
2 = −J2,
J2
2 =−I2). The left- and right-quaternionic4×4real skew-symmetric triples
A1 =J2 ⊗I2, A2 =X2 ⊗J2, A3 =Z2 ⊗J2;B 1 =I2 ⊗J2, B2 =J2 ⊗X2, B3 =J2 ⊗Z2
satisfy ArAs = −AsAr, BrBs = −BsBr (r̸= s), andArBs = BsAr for allr,s. Therefore the
7matrices Sr := Ar ⊗Z2 (r = 1,2,3), S3+r := Br ⊗X2 (r = 1,2,3), and S7 := I4 ⊗J2 are
pairwise anticommuting8 ×8real skew-symmetric matrices withS2
r = −I8 (generating Cl0,7).
Tensoring withJ2 gives7pairwise anticommuting realsymmetric16 ×16involutionsΓ r := Sr⊗J2
(since( Sr ⊗J2)T = (−Sr) ⊗(−J2) = Sr ⊗J2 and( Sr ⊗J2)2 = (−I8) ⊗(−I2) = I16), which also
anticommute withΓ 8 := I8 ⊗X2 andΓ 9 := I8 ⊗Z2. (By the Hurwitz–Radon theorem [14, 9],
q= 8admits at most5pairwise anticommuting real symmetric involutions, sinceCl6,0 ∼= M4(H)
has minimal real module dimension16.) SelectingΓ 1,..., Γ6 gives p = 6,q = 16,d = 22, and
ZK3,3 (TΓ) =−2304.
(3)EachΓ a (1 ≤a≤ 6) is a zero-diagonal signed permutation matrix inSym16({−1,0,1}),
having exactly8nonzero entries(Γ a)u,v = ϵ∈{± 1}with u<v . Replacing each cubic monomial
6ϵxaxp+uxp+v by4integer vectors s1ea + s2ep+u + s3ep+v with s1,s2 ∈{±1}and s3 = ϵs1s2
yields by(21) (verified in Lean 4.36.0 aswaring_cubic_four_term_polarization) a total of
6 ×8 ×4 = 192integer vectors in {−1,0,1}22 whose sum of cubes is identically∑192
r=1 v⊗3
r = 4 TΓ.
Hence A192 = X192XT
192 ∈S192
+ (Z)has rank22and hom(K3,3,A192) = ZK3,3 (4TΓ) = 46(−2304) =
−9,437,184 <0(also cross-checked directly from the192×192matrix A192 without the tensor
shortcut inverify_psd_graph_positivity.py).
6 Formal Verification in Lean 4.36.0 and AST-Pure Zero-Float
Audit
All algebraic identities,O(2)sum-of-squares bounds, rigidity characterizations, Waring polariza-
tion, and exact integer PSD counterexamples in this paper are machine-verified in the public MIT
repositoryhttps://github.com/lluiseriksson/psd-graph-positivity-clifford-chasm:
1.Standalone Lean 4.36.0 Formalization (lean/PsdGraphPositivityCore.lean).
Nineteen theorems compiled with-DwarningAsError=trueand zero external dependencies
13

--- Page 14 ---
(no Mathlib), verified via#print axiomsto depend on zerosorryAx, zero
Classical.choice, zeroQuot.sound, zeroLean.ofReduceBool, and zero
Lean.trustCompiler(archived indata/lean_axioms_audit.txt). A pure constructive
O(M)-merge4-variable polynomial reflection engine proves:
•O(2)harmonicK 4 andK 3,3 theorems:o2_k4_harmonic_identity,o2_k4_nonneg,
o2_k4_equality_forces_traceless,o2_k33_harmonic_identity,
cauchy_schwarz_c13_identity,o2_k33_sharp_two_square_identity,
o2_k33_sharp_lower_bound,o2_k33_extremizer_rigidity;
•K 4 phase transition and kernel-checked PSD witnesses:k4_axisymmetric_rank2_sos,
k4_axisymmetric_rank2_nonneg,k4_axisymmetric_rank3_negative,
k4_integer_5x5_psd_witness,k4_integer_4x4_psd_witness;
•Petersen, Waring, CliffordCl 6,0, rank-1, Airy, and Prism certificates:
petersen_rank2_polynomial_negative,waring_cubic_four_term_polarization,
clifford_k33_formula_sign_flip,rank1_odd_sidorenko_and_claw_obstruction,
airy_even_cliques_negative_certificates,prism_trace_sq_nonneg.
2. AST-Pure Zero-Float Python Suite (scripts/verify_psd_graph_positivity.py).
Pure standard-library integer/rational verification (5/5 pytest, ZERO_FLOAT_AST_CLEAN)
independently verifying: (a) rank-1claw/paw negativity (−5,−245) and odd-degree PSD-
Sidorenko obstructions; (b)256exact integer grid points for bothO(2)harmonic identities; (c)
exact hom(K4,A5) = −163,391, hom(K4,A4) = −570,474,125,122,645,855, and exact310-map
enumeration hom(P10,APet) = −171,353,661,319,631; (d) exact cycle-packing polynomials for
K4, Prism, K3,3, Q3, and P10, plus exact integer negativity ofP2k(t)for2 k = 4,6,..., 20;
and (e) all7octonionic8 ×8skew matrices, all9symmetric16 ×16Clifford involutions, and
direct sparse192 ×192matrix evaluationof hom(K3,3,A192) = −9,437,184 <0, producing
the deterministic certificate digest:
master_sha256: 63950f5e2b77802af8cad2eff531a1d5
d891621719ad0b8c121a854cb59ff22c
Scope Boundary.The Lean 4.36.0 artifact formally certifies theO(2)harmonic polynomial
identities, SOS bounds, and rigidity theorems overZ (lifting to R by polynomial identity /
homogeneity), the exact5 ×5and4 ×4integer PSD witness evaluations forK4, the4-term
Waring polarization identity, and all finite integer/rational certificates. The infinite-family
combinatorial and analytic arguments—Descartes’s rule of signs in Theorem 2.1(1), spectral
Jensen and Schur’s product theorem in Theorem 2.1(3) and Proposition 2.3, odd-order Waring
surjectivity in Lemma 4.1, theO(m)cycle-packing bijection in Theorem 4.3, the Pólya–Schur
Bessel multiplier proof in Theorem 4.6, and the trace/Clifford derivation in Theorems 5.1–5.2—are
proved analytically in Sections 2–5.
7 Open Problems
Our results expose three natural open problems for the broader research community:
Open Problem7.1 (Exact PSD-Negativity Rank Threshold of K3,3).We have proved3 ≤
r−(K3,3) ≤22, while numerical L-BFGS minimization overSym3(Rd)found strictly positive min-
imaforall2 ≤d≤ 8. Whatistheexactvalueof r−(K3,3)? Inparticular, isK3,3(T) ≥ 2
9(d−1)2 ∥T∥6
F
sharp ford= 3,4,5, and does non-bipartite coupling allowK3,3(T) <0strictly below the Clifford–
Radon–Hurwitz thresholdd= 22?
Open Problem7.2 (PSD-Positivity and PSD-Sidorenko for Eulerian Graphs).Does every Eulerian
graph H (every vertex of even degree)—and in particularK5 and the octahedronK2,2,2—satisfy
r−(H) = ∞(universal PSD-positivity)? WhileZK5 (T) <0is easy to achieve on unconstrained
14

--- Page 15 ---
Sym4(R3), PSD matrices restrictT = ∑
iv⊗4
i to the positive cone of sums of fourth powers. Even
more ambitiously, does every Eulerian graph satisfy the PSD-Sidorenko inequalityt(H,A) ≥
t(K2,A) |E| for allA∈S +?
Open Problem7.3 (Complete Characterization of Universally PSD-Positive Graphs).Analogous
to Lovász’s Positive Graph Conjecture onS[3] (cut-involutions), what is the structural char-
acterization of graphs withr−(H) = ∞? Does every universally PSD-positive graph belong
to the closure of cycles, stars, and even-part bipartite graphs under Schur-product gluing and
cut-involutions, or do exotic PSD-positive graphs exist (e.g.,K3,5, where ourA192 witness yielded
hom(K3,5,A192)>0)?
Acknowledgments and AI Assistance Disclosure
This research was conducted by Lluis Eriksson with AI assistance (Google Antigravity) for
cross-domain conjecture synthesis, algebraic/analytic proof development, standalone Lean 4.36.0
formalization, and AST-pure zero-float Python verification. All mathematical claims, proofs,
Lean 4 certificates, and computational artifacts were verified independently by the author.
References
[1] Michael F. Atiyah, Raoul Bott, and Arnold Shapiro. Clifford modules.Topology, 3:3–38,
1964.
[2] Julius Borcea and Petter Brändén. Pólya–Schur master theorems for circular domains and
their boundaries.Annals of Mathematics, 170(1):465–492, 2009.
[3] Omar Antolín Camarena, Endre Csóka, Tomáš Hubai, Gábor Lippner, and László Lovász.
Positive graphs.European Journal of Combinatorics, 52:290–301, 2016.
[4] Sylvain Carrozza and Adrian Tanasa.o(n)random tensor models.Letters in Mathematical
Physics, 106:1531–1559, 2016.
[5] David Conlon, Jacob Fox, and Benny Sudakov. An approximate version of Sidorenko’s
conjecture.Geometric and Functional Analysis, 20(6):1354–1366, 2010.
[6] Thomas Craven and George Csordas. Location of zeros. Part I: Real polynomials and entire
functions.Illinois Journal of Mathematics, 27(2):244–278, 1983.
[7] Michael Freedman, László Lovász, and Alexander Schrijver. Reflection positivity, rank
connectivity, and homomorphism of graphs.Journal of the American Mathematical Society,
20(1):37–51, 2007.
[8] Hamed Hatami. Graph norms and Sidorenko’s conjecture.Israel Journal of Mathematics,
175:125–150, 2010.
[9] Adolf Hurwitz. Über die Komposition der quadratischen Formen.Mathematische Annalen,
88:1–25, 1923.
[10] Igor R. Klebanov and Grigory Tarnopolsky. Uncolored random tensors, melon diagrams, and
the Sachdev–Ye–Kitaev models.Physical Review D, 95:046004, 2017.
[11] Joseph M. Landsberg.Tensors: Geometry and Applications, volume 128 ofGraduate Studies
in Mathematics. American Mathematical Society, 2012.
[12] László Lovász.Large Networks and Graph Limits, volume 60 ofAMS Colloquium Publications.
American Mathematical Society, 2012.
15

--- Page 16 ---
[13] Georg Pólya and Issai Schur. Über zwei Arten von Faktorenfolgen in der Theorie der
algebraischen Gleichungen.Journal für die reine und angewandte Mathematik, 144:89–113,
1914.
[14] Johann Radon. Lineare Scharen orthogonaler Matrizen.Abhandlungen aus dem Mathematis-
chen Seminar der Universität Hamburg, 1:1–14, 1922.
[15] Issai Schur. Bemerkungen zur Theorie der beschränkten Bilinearformen mit unendlich vielen
Veränderlichen.Journal für die reine und angewandte Mathematik, 140:1–28, 1911.
[16] Alexander Sidorenko. A correlation inequality for bipartite graphs.Graphs and Combinatorics,
9(2–4):201–204, 1993.
[17] Balázs Szegedy. An information theoretic approach to Sidorenko’s conjecture.arXiv preprint
arXiv:1501.00660, 2015.
[18] George Neville Watson.A Treatise on the Theory of Bessel Functions. Cambridge University
Press, 2nd edition, 1944.
16
