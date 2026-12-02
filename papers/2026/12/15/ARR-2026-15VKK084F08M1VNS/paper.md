# Non-Commutative s-List Operator Calculus, Polar-Decomposition Trace-Norm Stability, and the Quantum Wide-Coloring Hierarchy for Hedetniemi's Conjecture

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-15VKK084F08M1VNS` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/quantum-hedetniemi-operator-calculus (`v1.0.1`)  
**Canonical PDF SHA-256:** `41e540a9a56c223e19b30e5af681aeec8fbceefc74cb5ac62738c43292e6d99c`

## Abstract

In a recent landmark work (arXiv:2609.20690), Julius A. Zeiss disproved the quantum Hedetniemi conjecture of Godsil, Roberson, Samal, and Severini by exhibiting two isolated counterexamples at c=1538 (analytic, via the 1024-vertex truncated binary Golay coset graph F_1024) and c=1184 (SDP-certified on 788 vertices). We develop a general non-commutative operator calculus for anchored list colorings that systematically lifts the modern combinatorial hierarchy of Hedetniemi counterexamples—Tardif's wide-coloring theorem, Wrochna's c>=5 construction, and Tardif's c=4 construction—into arbitrary nonzero unital C*-algebras, and establishes dimension-free trace-norm stability for tracial C*-algebras. Our five main contributions are: (1) Universal Quantum Wide-Coloring and Purely Analytic All-c Refutation: generalizing Zeiss's framework from even-order graphs (p=2t, c=3t+2) to arbitrary 3-wide m-colorings (chi(Gamma_5(F))<=m, odd or even m) and all c>=max{m+q+1, 3q+2}, principal submatrices of Zeiss's analytic matrix M=A+10I on F_1024 (zero SDP) slash the analytic threshold by 186 colors to c=1352 (p=901 odd, q=450) and prove failure for every integer c>=1358 (plus {1352, 1355, 1356}) across all models chi_{C*}<=chi_{qc}<=chi_{qa}<=chi_{qs}=chi_q<=chi. (2) Non-Commutative s-List Cauchy-Schwarz Calculus and Quantum Tardif c=4 Lift: extending Zeiss's 2-list complementarity beyond binary lists via Phi^2 <= |Theta| Phi (sum_{r in Theta} D_{v,r}) Phi, we prove omega=theta_bar=xi_f=chi_f=4 < 5=chi_{C*}=chi_q=chi for every abstract Tardif graph H^{Tar}_{4,k} (k>=1, orders 14*2^{k-1}-1: 13, 27, 55 for k=1,2,3) admitting a homomorphism into K_4^G for every (2k+1)-wide 2^k-colorable G; while not yet a standalone counterexample at c=4, this reduces Tardif's wide-coloring route to Zeiss's Question 16 at c=4 to whether chi_{C*}(Omega_{4k+1}(K_{2^k}))>=5. (3) Quantum Wrochna c>=5 Lift and the 30-Vertex Witness H_30: lifting Wrochna's c>=5 second factors to arbitrary unital C*-algebras (reducing the c=5 route to chi_{C*}(Omega_7(K_6))>=6) and certifying inside K_5^{Omega_7(K_6)} (4686 vertices, 36015 edges) that the 30-vertex induced subgraph H_30 (153 edges) satisfies omega=theta_bar=xi_f=chi_f=5 < 6=xi=chi_{C*}=chi_q=chi. (4) Polar-Decomposition Trace-Norm Stability and Linear Quantum-Fractional Separation: via the exact isometry W=V(I+S_A)^{-1/2} in the GNS finite von Neumann algebra M=pi_tau(A)'', we prove ||I-D_{v,i}-D_{v,b}||_1 <= 3*tau(S_A)+2*sqrt(tau(S_A)) (independent of k and dimension) and disjoint-support orthogonality P_{u,a}R_a P_{v,a}=0, yielding explicit linear separation chi_{qc}(H^{v r}) >= (c_0+gamma)r above chi_f=xi_f=theta_bar=omega=c_0 r for H_13 (1/324), H_27 and H_1 (1/105000), H_30 (1/4700000), and H_55 (1/6.8e9), plus linear bounds on chi_{qc}(K_N^{Omega_7(K_6)}) and chi_{qc}(K_N^{Omega_{13}(K_8)}). (5) Spectral Anatomy of Omega_{2d+1}(K_m): proving theta_bar(Omega_{2d+1}(K_m))=Omega(m^{1/(4d+2)})->infinity via non-bipartite LPS Ramanujan graphs, contrasted with exploratory small-m SDP saturation. The 21 auxiliary ordered-*-algebra, combinatorial, analytic-cover, and exact-rational lemmas underlying these results are formalized in standalone Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Lean.ofReduceBool; CI run #46757759858) and backed by an AST-pure zero-float Python suite (6/6 pytest, master_sha256 e738b9d39e644eafd8142aaa93784446e84c67507922020b65bb8d2810092408); full C*- and von Neumann-algebra analytic steps are proved directly in the text. Repository: https://github.com/lluiseriksson/quantum-hedetniemi-operator-calculus (v1.0.1).

## Full Extracted Text

--- Page 1 ---
Non-Commutatives-List Operator Calculus,
Polar-Decomposition Trace-Norm Stability, and the
Quantum Wide-Coloring Hierarchy for Hedetniemi’s
Conjecture
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
Abstract
In a recent landmark work (arXiv:2609.20690), Julius A. Zeiss disproved the quantum
Hedetniemi conjecture of Godsil, Roberson, Šámal, and Severini by exhibiting two isolated
counterexamples atc= 1538(analytic, via the1024-vertex truncated binary Golay coset graph
F1024) andc= 1184(SDP-certified on788vertices). We develop a general non-commutative
operator calculus for anchored list colorings that systematically lifts the entire modern
combinatorial hierarchy of Hedetniemi counterexamples—Tardif’s wide-coloring theorem,
Wrochna’s c≥ 5construction, and Tardif’s c= 4construction—into arbitrary nonzero unital
C∗-algebras, and establishes dimension-free trace-norm stability for tracialC∗-algebras.
Our five main contributions are:
1. Universal Quantum Wide-Coloring & Purely Analytic All-c Refutation (The-
orem 3.2, Corollary 3.3):We generalize Zeiss’s framework from even-order graphs
(p = 2 t,c = 3 t+ 2) to arbitrary3-wide m-colorings (χ(Γ5(F)) ≤m , odd or evenm)
and allc≥max{m + q+ 1,3q+ 2}. Using only principal submatrices of Zeiss’s analytic
matrix M = A+ 10I on F1024 (zero SDP), this slashes the analytic threshold by186
colors to c = 1352( p = 901odd, q = 450) and proves that the quantum Hedetniemi
conjecture fails foreveryinteger c≥ 1358(plus c∈{ 1352,1355,1356}) across all models
χC∗ ≤χqc ≤χqa ≤χqs =χq ≤χ.
2. Non-Commutatives-List Cauchy–Schwarz Calculus & Quantum Tardifc= 4Lift
(Lemma 2.1, Theorem 4.1):Extending Zeiss’s2-list complementarity beyond binary lists
via the operator boundΦ2 ≤|Θ|Φ
(∑
r∈Θ Dv,r
)
Φ, we proveω = ϑ= ξf = χf = 4 <5 =
χC∗ = χq = χfor every abstract Tardif graphHTar
4,k (k≥ 1, |V(HTar
4,k )|= 14·2k−1 −1, giving
13,27,55vertices fork= 1,2,3) admitting a homomorphism intoKG
4 for every(2k+1)-wide
2k-colorable graphG. While this does not yet produce a standalone counterexample at
c= 4, it reduces Tardif’s wide-coloring route to Zeiss’s Question 16 atc= 4to whether
χC∗(Ω4k+1(K2k ))≥5for somek≥1.
3. Quantum Wrochnac≥ 5Lift & the30-Vertex Witness H30 (Theorem 4.2):We
lift Wrochna’sc≥ 5second factors to arbitrary unitalC∗-algebras (reducing thec = 5
route toχC∗(Ω7(K6)) ≥6) and certify insideKΩ7(K6)
5 (4686vertices,36 ,015edges) that
the30-vertex induced subgraphH30 (153edges) satisfiesω= ϑ=ξ f =χf = 5<6 =ξ=
χC∗ =χq =χ.
4. Polar-Decomposition Trace-Norm Stability & Linear Quantum–Fractional Sep-
aration (Theorem 5.2, Corollary 5.3):Working in the GNS finite von Neumann
algebra M = πτ(A)′′ of any tracial unital C∗-algebra( A,τ)via the exact isometry
W = V(I+ SA)−1/2, we prove the dimension-free and color-count-free stability estimate
∥I−D v,i −Dv,b∥1 ≤3τ(SA) + 2
√
τ(SA). Paired with non-commutative disjoint-support
orthogonality (Pu,aRaPv,a = 0), this establishes explicit linear separationχqc(H∨r) ≥
1
AIRR.SCIENCE  ·  ARR-2026-15VKK084F08M1VNS v1  [Mathematics]  1 Dec 2026

--- Page 2 ---
(c0 + γ)r above χf = ξf = ϑ= ω= c0r for H13 (γ = 1/324), H27 and H1 (γ = 1/105,000),
H30 (γ = 1/4,700,000), andH55 (γ = 1/6.8 ×109), together with linear lower bounds on
χqc(KΩ7(K6)
N )andχ qc(KΩ13(K8)
N )for allN≥c 0.
5. Spectral Anatomy ofΩ2d+1(Km)(Theorem 6.1):Via non-bipartite Lubotzky–Phillips–
Sarnak Ramanujan graphs, we proveϑ(Ω2d+1(Km)) = Ω(m1/(4d+2)) →∞, contrasted with
exploratory small-m SDP saturation showing why small universal wide-coloring graphs
cannot immediately bypassF1024 via ϑ.
The21auxiliary ordered- ∗-algebra, combinatorial, analytic-cover, and exact-rational lemmas
underlying these results are formalized in standalone Lean 4.36.0 (0 sorry, zero warnings
under -DwarningAsError=true, zeroClassical.choice, zeroLean.ofReduceBool), backed
by an AST-audited zero-float Python verification suite; fullC∗- and von Neumann-algebra
analytic steps are proved directly in the text.
1 Introduction
For finite simple graphsG and H, thecategorical(ortensor) product G×H has vertex set
V(G) ×V (H)with( x,y) ∼(x′,y′)if and only ifx∼G x′and y∼H y′. Hedetniemi conjectured
in 1966 thatχ(G×H ) = min{χ(G),χ(H)}for all finite graphs. While El-Zahar and Sauer
proved the casemin{χ(G),χ(H)}≤ 4[ 2], Shitov [11] disproved the conjecture in general. Rapid
subsequentbreakthroughsbyZhu[ 18,17], Tardif[12,13], andWrochna[14,15]pushedtheclassical
counterexample threshold all the way down toc= 4( χ(G×H ) = 4 <5 = min{χ(G),χ(H)}) and
bounded the Poljak–Rödl functionf(n) = min{χ(G×H ) : χ(G),χ(H) ≥n} by f(n) ≤⌈n/2⌉+ 3;
see the survey [19].
In quantum information theory and non-commutative graph theory [1, 9, 10, 5], ak-coloring
of a graphX in a nonzero unitalC∗-algebra A(with unitI) is a family of projections{Pv,a : v∈
V(X),a∈[k]}⊂Asatisfying
Pv,a =P ∗
v,a =P 2
v,a,
∑
a∈[k]
Pv,a =I, P u,aPv,a = 0 (u∼v, a∈[k]),(1)
where[ k] = {0,...,k− 1}and Pv,aPv,b = 0( a̸= b) follows automatically from∑
aPv,a = I.
Writing χC∗(X)for the least k admitting ak-coloring in some nonzero unitalC∗-algebra, χqc(X)
for the leastk admitting a k-coloring in a unitalC∗-algebra equipped with a faithful tracial
state [5], andχq(X)for the least k admitting ak-coloring in a finite-dimensional matrix algebra
Md(C)(d≥1), one has the standard hierarchy [10, 5, 16]
ω(X)≤ ϑ(X)≤χ C∗(X)≤χ qc(X)≤χ qa(X)≤χ qs(X) =χ q(X)≤χ(X),(2)
together with ϑ(X) ≤ξ f(X) ≤χ qc(X)and ϑ(X) ≤ξ f(X) ≤χ f(X)for the projective rank
ξf(X)[ 9, 5], whereϑ(X) = ϑ(X) = max{sum(M) : M⪰ 0 supported onX,trM = 1}is the
Lovász theta number of the complement [6]. Godsil, Roberson, Šámal, and Severini [4] proved
ϑ(G×H ) = min{ϑ(G),ϑ(H)}(and later the vector chromatic analogue [3]), and conjectured the
quantum Hedetniemi equalityχq(G×H) = min{χ q(G),χq(H)}.
Recently, Julius A. Zeiss [16] disproved the quantum Hedetniemi conjecture across all param-
eters in(2) between χC∗ and χ. Combining Zhu’s2021construction [18] with the1024-vertex
coset graph F1024 of the truncated binary Golay code (odd girth7, ϑ(F1024) = 16 /5), Zeiss
proved χ(G×H ) ≤1538 <1539 = min{χC∗(G),χC∗(H)}analytically, and certified a smaller
example atc= 1184via an SDP-pruned788-vertex induced subgraph F0 ⊂F1024. Zeiss’s key
innovation on the second factorHt was to replace classical color-fixing on an anchor cliqueKc by
non-commutative operatorsDv,b = ∑
aQb,aPv,aQb,a, showingDv,b + Dv,b′ = I for2-element lists
andD v,bDu,b = 0for singleton list intersections.
2

--- Page 3 ---
What remained open after Zeiss [16].Zeiss’s paper left several structural questions com-
pletely open:
1. Isolated values vs. all largec:Zeiss’s Theorem 2 hard-codes evenp= 2tand c= 3t+2, yielding
only two isolated values (c= 1538and c= 1184). It does not establish failure for allc≥c 0,
nor does it apply to odd-order base graphs or3-widem-colorings.
2. Higher-list and low-c combinatorial engines (Zeiss Question 16):Classical Hedetniemi refu-
tations descend fromc = 125to c = 14, c = 5, and c = 4via Tardif’s wide colorings [12],
Wrochna’s multi-step almost-constant chains [15], and Tardif’s3-list branching trees [13].
None of these had been lifted into non-commutativeC∗-algebras; in particular, Tardif’sc= 4
argument relies on3-element lists where Zeiss’s binary identityDv,b +Dv,b′ =Ifails.
3. Multi-copy joins, exponential graphs, and quantum Poljak–Rödl stability:Because quantum
chromatic numbers violate classical join additivity in general (Mančinska and Roberson [8]
showed χq(G13 ∨K1) = χq(G13) = 4), proving χqc(H∨r) > c0r or χqc(KG
N) > N+ Ω(N)
requires a genuinely quantitative non-commutative stability theory for anchored colorings
when extra colorsRa =I− ∑
r∈[N] Qr,a are present.
In this paper we resolve all three fronts by synthesizing operator-algebraic techniques (non-
commutative Cauchy–Schwarz, polar decomposition in finite von Neumann algebras, and disjoint-
support orthogonality) with the full wide-coloring hierarchy of Shitov, Zhu, Tardif, and Wrochna.
2 Non-Commutatives-List Operator Calculus
Let X be a finite graph with a distinguishedc-clique ofanchors e0,...,e c−1 ∈V (X). For every
vertexv∈V(X), define itsanchor list
L(v) :={b∈[c] :v̸∼e b}.
Suppose( Pv,a)v∈V(X),a∈[k] is ak-coloring ofX in a nonzero unitalC∗-algebra Awith k≥c . Put
Qb,a :=Peb,a (b∈[c]), Q Θ,a :=
∑
b∈Θ
Qb,a (Θ⊆[c]),
Ra :=I−Q [c],a, D v,b :=
∑
a∈[k]
Qb,aPv,aQb,a.
Note that when k = c, Ra = 0for every a∈ [c](since ∑
a(I−Q [c],a) = cI−cI = 0and
I−Q [c],a ≥0), recovering Zeiss’s setting [16, Lemma 12]. Even for arbitraryk≥c , ifRaPv,a = 0
for alla on a subgraphH⊆X , every identity of [16, Lemma 12] holds verbatim because the
proofs only use∑
a∈[k] Qb,a =Iand ∑
a∈[k] Pv,a =I.
To lift Tardif’sc= 4construction [13], we must handle vertices with lists of sizes≥3.
Lemma 2.1(Non-Commutative s-List Cauchy–Schwarz Operator Lemma).LetAbe a nonzero
unital C∗-algebra, letk≥c , and let(Pv,a)be a k-coloring ofX in Asuch thatRaPv,a = 0for
a vertex v∈V (X)and all a∈ [k]. Suppose L(v) = Θ ⊔ΓwithΘ ̸= ∅, and letΦ ∈A satisfy
Φ = Φ∗≥0andD v,bΦ = 0for everyb∈Γ. Then
Φ2 ≤ |Θ|Φ
(∑
r∈Θ
Dv,r
)
Φ.(3)
In particular, ifΦ̸= 0, then there exists at least one labelr∈ΘwithD v,r ̸= 0.
3

--- Page 4 ---
Proof.For eachb∈Γ, the conditionD v,bΦ = 0yields
0 = ΦDv,bΦ =
∑
a∈[k]
(Pv,aQb,aΦ)∗(Pv,aQb,aΦ),
and positivity inAimplies Pv,aQb,aΦ = 0for all a∈ [k]and b∈ Γ. Since RaPv,a = 0, we have
Pv,a =Pv,aQL(v),a =Pv,aQΘ,a + ∑
b∈Γ Pv,aQb,a, and therefore
Pv,aΦ =
∑
r∈Θ
Pv,aQr,aΦ (a∈[k]).
Applying them-term operator Cauchy–Schwarz inequality
(∑
r∈Θ
Xr
)∗(∑
r∈Θ
Xr
)
=|Θ|
∑
r∈Θ
X∗
rXr −1
2
∑
r,r′∈Θ
(Xr −Xr′)∗(Xr −Xr′)≤|Θ|
∑
r∈Θ
X∗
rXr
to Xr = Pv,aQr,aΦ(formalized for |Θ|= 2in Lean Theorem 2,two_term_cauchy_schwarz_star)
gives
ΦPv,aΦ = (Pv,aΦ)∗(Pv,aΦ)≤|Θ|
∑
r∈Θ
ΦQr,aPv,aQr,aΦ.
Summing overa∈ [k]and using ∑
a∈[k] Pv,a = I yields (3). Finally, ifDv,r = 0for all r∈ Θ, then
0≤Φ ∗Φ = Φ2 ≤0, soΦ = 0(Lean Theorem 3,three_list_operator_dichotomy).
3 Universal Quantum Wide-Coloring and Purely Analytic All-c
Refutation
For a graphF and an integerd≥ 1, letΓ 2d+1(F)denote the(2 d+ 1)-th odd walk power ofF
(vertices V(F), withu∼v iff there is a walk of length exactly2d+ 1between u and v in F). A
proper m-coloring γ : V(F) →[m]ofΓ 2d+1(F)is called a( d+ 1)-wide m-coloringof F [14, 12].
For a color classXi = γ−1(i), letN=ℓ(Xi)denote the set of vertices reachable fromXi by a walk
of length exactlyℓ.
When d = 2(3-wide m-coloring), putting OF
i := N=1(Xi), EF
i := Xi ∪N =2(Xi), and
TF
i := V(F) \(EF
i ∪OF
i )yields the exact structural partition formalized in Lean Theorem 9
(wide3_partition_properties): OF
i and EF
i are disjoint independent sets, and every neighbor
ofO F
i lies inEF
i (hence no edge joinsOF
i toT F
i ).
To make the lower bound on lexicographic blowupsF[Kq]completely self-contained, we first
record the tracelessC∗-algebraic Lovász bound of Zeiss [16, Lemma 5 and Corollary 6]. Recall
that a real symmetric matrixM = (Muv)u,v∈V(X) issupported on X if Muv = 0whenever u̸= v
andu̸∼ X v, andsum(M) := ∑
u,vMuv.
Lemma 3.1( C∗-Lovász Bound on Lexicographic Blowups [16]).Let F be a finite graph, let
q,c≥ 1be integers, and letM⪰ 0be a real positive-semidefinite matrix supported onF. If F[Kq]
admits ac-coloring in a nonzero unitalC∗-algebraA, thenqsum(M)≤ctr(M).
Proof. For any graphX with a c-coloring( Pv,a)in Aand any realN⪰ 0supported on X,
write N = BTB (B real) and setYv,a := cPv,a −I = Y∗
v,a. For each a∈ [c], positivity inA
gives ∑
u,vNuvYu,aYv,a = ∑
r(∑
uBruYu,a)∗(∑
vBrvYv,a) ≥0. Expanding Yu,aYv,a = c2Pu,aPv,a −
cPu,a −cPv,a +Iand summing overa∈[c]using ∑
aPu,a = ∑
aPv,a =Iyields
0≤
∑
a∈[c]
∑
u,v
NuvYu,aYv,a =c2 ∑
u,v
Nuv
∑
a∈[c]
Pu,aPv,a −csum(N)I=c
(
ctr(N)−sum(N)
)
I,
since for u̸= v either Nuv = 0or u∼X v (forcing Pu,aPv,a = 0), while for u = v we have∑
aP2
u,a = I. Because I̸= 0and c >0, sum(N) ≤ctr (N). Applying this toX = F[Kq]and
N = M⊗J q ⪰0(which is supported onF[Kq]with tr(N) = qtr (M)and sum(N) = q2 sum(M))
and dividing byqyieldsqsum(M)≤ctr(M).
4

--- Page 5 ---
Theorem 3.2(Universal Quantum Wide-Coloring Theorem).Letm,q,c≥ 1be integers satisfying
c≥max{m+q+ 1,3q+ 2}.(4)
Let F be a finite graph admitting a3-widem-coloring γ : V(F) →[m](with m odd or even),
and suppose there exists a real positive-semidefinite matrixM⪰ 0supported on F such that
qsum (M) >ctr (M)(equivalently qϑ(F) >c). Let G:= F[Kq], and letHm,q,c be the graph on
c+ 1 +m(3q+ 2)vertices defined below. Then:
(a)χ(G×H m,q,c)≤c;
(b)Ghas noc-coloring in any nonzero unitalC ∗-algebra;
(c)χ C∗(Hm,q,c) =χq(Hm,q,c) =χ(Hm,q,c) =c+ 1.
Consequently, every graph parameterπ with χC∗ ≤π≤χ satisfies π(G×H m,q,c) ≤c<c + 1 =
min{π(G),π(Hm,q,c)}.
Proof. SetΓ := {c−q− 1,...,c− 1}⊆ [c], so|Γ|= q+ 1andΓ ∩[m] = ∅by c≥m + q+ 1.
For eachi∈ [m], we have|[c] \(Γ ∪{i})|= c−q− 2 ≥2q by c≥ 3q+ 2; fix any2 q-subset
Λi ⊆[c] \(Γ ∪{i})and partitionΛ i = Ei ⊔Oi with |Ei|= |Oi|= q and bijectionsρE
i : [q] →Ei,
ρO
i : [q]→O i.
Define Hm,q,c with c anchors er (r∈ [c], list{r}), a centerf (list[ m]), and for eachi∈ [m]:
vertices ℓi,o (o∈ Oi, listΛ i), zi,b (b∈ Γ, listΛ i ∪{b}), and hi,b (b∈ Γ, list {i,b}). Put
Ci := {ℓi,o : o∈O i}∪{z i,b : b∈ Γ}, a clique of order2q+ 1. The edges are: (E1) all anchor pairs
erer′, (E2)ver forr /∈L(v), (E3) all pairs inside eachCi, (E4)fhi,b, and (E5)hi,bzi,b.
Part (a).For( v,j) ∈V (F) ×[q]define ψer (v,j) = r, ψf(v,j) = γ(v), ψhi,b(v,j) = b if
v∈X i ∪OF
i and i otherwise, and fory∈C i (with λℓi,o = o, λzi,b = b) defineψy(v,j) = ρE
i (j)
on EF
i , ρO
i (j)on OF
i , andλy on TF
i . Since ψy(x) ∈L(y), edges (E1)–(E2) are proper. On (E4)
f∼h i,b and( v,j) ∼G (v′,j′), equality requiresγ(v) = i (v∈X i), forcingv′∈X i ∪OF
i (both
when v′= v and whenv′∼F v) andψhi,b(v′,j′) = b̸= i. On (E5)hi,b ∼zi,b, equality requires
v∈X i ∪OF
i , forcingv′∈E F
i ∪OF
i and ψzi,b(v′,j′) ∈Λi ̸∋b. On (E3)y̸= y′∈Ci, same-vertex
blowup edges( v,j) ∼G (v,j′)( j̸= j′) are ruled out by injectivity ofρE
i on EF
i , injectivity ofρO
i
on OF
i , and injectivity ofy↦→λy on TF
i ; cross-vertex edgesv∼F v′are ruled out by independence
of EF
i and OF
i , disjointness ofEi,Oi,Γ, absence ofOF
i –TF
i edges, and injectivity ofy↦→λy. Thus
(x,y)↦→ψy(x)is a properc-coloring ofG×H m,q,c.
Part (b).Immediate from Lemma 3.1.
Part (c).The map er ↦→r, f↦→c, hi,b ↦→i, zi,b ↦→b, ℓi,o ↦→ois an explicit proper(c+ 1)-
coloring ofHm,q,c (on Ci, Oi ∩Γ = ∅). Conversely, given ac-coloring inA, for everyi∈ [m]we
have L(f) ∩L(hi,b) = {i}(since b∈ Γ ∩[m]c) andL(zi,b) ∩L(hi,b) = {b}(since i /∈Λi ∪{b}).
SettingΦ i = Df,i gives Dzi,b,bΦi = 0for all b∈ Γ, hencePv,aΦi = Pv,aQΛi,aΦi for allv∈C i, and
summing over the(2q+ 1)-clique Ci yields(2 q+ 1)Φ2
i ≤|Λi|Φ2
i = 2qΦ2
i, soΦ i = 0for all i∈ [m].
ThusPf,a =Pf,aQ[m],a = 0for alla, contradicting ∑
aPf,a =I̸= 0.
Corollary 3.3(Purely Analytic Odd-p Sharpening and All-c Refutation).Identify F10
2 with
{0,1,..., 1023}via binary expansion∑9
j=0 bj2j (addition is bitwise XOR⊕), and letF1024 =
Cay(F10
2 ,S)be Zeiss’s22-regular truncated binary Golay coset graph [16, Section 3] with connection
set
S={1,2,4,8,16,31,32,64,128,245,256,371,431,457,512,619,697,711,805,861,915,1022}
and analytic PSD matrixM = A+10I⪰ 0(whose minimal polynomial(A+10I)(A+2I)(A−6I) =
12J and odd girth7are certified directly fromS in our zero-float suite). For0≤r≤ 123, let
Dr := {0,1,...,r− 1}, letVr := {r,r+ 1,..., 1023}of orderp= 1024 −r, and letFp := F1024[Vr]
with principal submatrixMr := M|Vr ⪰0(using the trivial3-wide p-coloringm= p, valid sinceFp
has odd girth≥7). SinceF1024 is22-regular, tr(Mr) = 10pand sum(Mr) = 32,768−54r+2e(Dr),
where2e(Dr) :=|{(u,s)∈D r ×S:u⊕s∈D r}|. Then:
5

--- Page 6 ---
Table 1: Complete11-row purely analytic prefix table using principal submatricesMr = (A+
10I)|{r,...,1023} of F1024 = Cay(F10
2 ,S)(zero SDP): two below-1358rows (r = 123,121covering
{1352,1355,1356}, Lean Theorems 16–17) and a minimal9-row gapless cover of[1358,1542]
(Lean Theorem 18), overlappingr = 0( c≥ 1538, Lean Theorem 15). Every2e(Dr)is verified
directly fromSin the zero-float Python suite.
rdeletedp= 1024−r2e(D r) sum(M r)qCovered[c lo,chi]Marginqsum−c hi tr
123 901 (odd) 954 27,080 450[1352,1352]4,480
121 903 (odd) 930 27,164 451[1355,1356]6,284
119 905 (odd) 906 27,248 452[1358,1360]8,096
117 907 (odd) 882 27,332 453[1361,1365]846
115 909 (odd) 860 27,418 454[1364,1369]3,562
111 913 (odd) 820 27,594 456[1370,1378]1,724
105 919 (odd) 766 27,864 459[1379,1391]6,286
97 927 (odd) 708 28,238 463[1391,1410]3,494
85 939 (odd) 584 28,762 469[1409,1436]5,338
67 957 (odd) 458 29,608 478[1436,1478]8,164
39 985 (odd) 224 30,886 492[1478,1542]7,212
(a) At r= 123, F901 hasoddorder p= 901,2 e(D123) = 954, sum(M123) = 27,080, tr(M123) =
9010, and with q = 450, c = 1352satisfies qsum (M123) = 12 ,186,000 > 12,181,520 =
ctr (M123)(Lean Theorem 16). Similarly,r= 121( p= 903odd, q= 451,2 e(D121) = 930)
covers c∈ {1355,1356}(Lean Theorem 17). Hence Quantum Hedetniemi fails purely
analytically atc= 1352(improving Zeiss’s analyticc= 1538by186colors with zero SDP).
(b) Taking r = 0( F1024, ϑ = 16/5) coverseveryinteger c≥ 1538via q = ⌊(c− 2)/3⌋≥ 512
(since5 c <16q for all c≥ 1538; Lean Theorem 15). Together with the9explicit prefix
submatrices r∈{ 119,117,115,111,105,97,85,67,39}in Table 1 (Lean Theorem 18), the
quantum Hedetniemi conjecture fails purely analytically forevery single integerc≥ 1358
(plusc∈{1352,1355,1356}) across allπ∈[χ C∗,χ].
4 Quantum Lifts of Tardif’sc = 4and Wrochna’s c≥ 5Construc-
tions
For any graphG and integer c≥ 1, theexponential graph KG
c has vertices all functionsϕ :
V(G) →[c], withϕ∼ψ iff ϕ(u) ̸= ψ(v)for every edge uv∈E (G). Its constant mapsconstr
(r∈ [c]) form ac-clique of anchors withL(ϕ) = Im(ϕ), and( x,ϕ) ↦→ϕ(x)is always a proper
c-coloring ofG×K G
c .
4.1 The Quantum Tardifc= 4Theorem
Let k≥ 1and let G be any finite graph admitting a(2k+ 1)-wide2 k-coloring γ : V(G) →[2k]
(equivalentlyG→ Ω4k+1(K2k)[ 14, 13]). Following Tardif [13] (see also [19, Section 3]), define the
abstractfinite rooted binary-tree-of-5-cycles graphHTar
4,k independently ofGas follows: start with
a4-clique of anchors e0,e1,e2,e3 (with L(er) = {r}) and a root vertexu0 with L(u0) = {0,1}
(adjacent to e2,e3). Setting S0 = {0,..., 2k−1 −1}and S1 = [2 k] \S0, launchbothdepth-0
branches( u0,0,1,S0,0)and( u0,1,0,S1,0)from u0. Recursively, on each branch(u,a,b,S,depth )
withL(u) ={a,b}and|S|= 2 k−1−depth, letting{c,d}= [4]\{a,b}(orderedc<d):
• If depth<k− 1, splitS = R⊔T into equal halves, add a vertexw with list{c,d,a} adjacent
to u, add verticesσR (list {b,c}) andσT (list {b,d}) adjacent tow, connect each new vertex
to all anchors outside its list, and recurse on(σR,b,c,R,depth + 1)and( σT,b,d,T,depth + 1).
6

--- Page 7 ---
• If depth = k−1( S = {x}), attach4new vertices s1,s2,s′
2,s′
1 with respective lists{c,a}, {b,c},
{b,d}, {d,a} forming the5-cycle[ u,s1,s2,s′
2,s′
1], and connect each to all anchors outside its
list.
An immediate induction gives|V(HTar
4,k )|= 14 ·2k−1 −1(giving13 ,27,55vertices and34 ,76,160
edges for k = 1 ,2,3; Lean Theorem 14). To map HTar
4,k into KG
4 , assign φ(er) := constr,
φ(u0) := σ0,S0
0,1 ≡σ 0,S1
1,0 , and on every branch send w↦→τ 2 depth+1,R,T
c,d,a , σR ↦→σ2 depth+2,R
b,c ,
σT ↦→σ2 depth+2,T
b,d , and on terminal5-cycles(s1,s2,s′
2,s′
1) ↦→(σ2k−1,{x}
c,a ,σ2k,{x}
b,c ,σ2k,{x}
b,d ,σ2k−1,{x}
d,a ),
where
σℓ,S
a,b(x) :=
{
a x∈N =ℓ(γ−1(S)),
botherwise, τℓ,R,T
c,d,a (x) :=



c x∈N =ℓ(γ−1(R)),
d x∈N =ℓ(γ−1(T))\N =ℓ(γ−1(R)),
aotherwise.
Because N=ℓ(γ−1(S))
edge
− −− →N=ℓ+1(γ−1(S))and N=2k(γ−1({x}))is independent inG, φ: HTar
4,k →
KG
4 is a graph homomorphism for every(2k+ 1)-wide2 k-colorable G (Lean Theorems 10–12),
and is verified to be an injective embedding forH27 ↪→KΩ9(K4)
4 (244vertices,486edges) in our
zero-float Python suite.
Theorem 4.1(Quantum Tardif c= 4Lift).For every k≥ 1and every finite graphG admitting
a(2 k+ 1)-wide2 k-coloring, the abstract finite anchored graphHTar
4,k admits a homomorphism
φ:H Tar
4,k →K G
4 (whenceχ
(
G×H Tar
4,k
)
≤4) and satisfies
ω
(
HTar
4,k
)
= ϑ
(
HTar
4,k
)
=ξf
(
HTar
4,k
)
=χf
(
HTar
4,k
)
= 4<5 =χ C∗
(
HTar
4,k
)
=χq
(
HTar
4,k
)
=χ
(
HTar
4,k
)
.
In particular, while this does not yet yield a standalone counterexample atc= 4, Tardif’s wide-
coloring route to Zeiss’s Question 16 atc= 4reduces to whether χC∗(Ω4k+1(K2k)) ≥5for some
k≥1.
Proof. Because φ : HTar
4,k →K G
4 is a homomorphism,( x,v) ↦→φ(v)(x)is a proper4-coloring
of G×H Tar
4,k . Assigning color4to u0, colors0 ,1,2,3to the anchors, color a to each internal
branching vertexw (list {c,d,a}), and the second list colory to every non-rootσ-vertex (list
{x,y}) gives a proper5-coloring ofHTar
4,k , soχ(HTar
4,k ) ≤5. Moreover, HTar
4,k admits an explicit
inductive2-fold8-coloring using two copies {2r,2r+ 1}per colorr∈ [4]: assign {2r,2r+ 1}to
anchor er and {0,2}to u0; on any branch(u,a,b )where u holds {2a+ α,2b+ β}(α,β∈{ 0,1}),
at depth<k− 1assign {2a+ (1−α),2c}to w, {2b,2c+ 1}to σR, and{2b,2d}to σT and recurse;
at depthk−1assign {2a+ (1−α),2c}to s1, {2b+ β,2c+ 1}to s2, {2a+ (1−α),2d}to s′
1, and
{2b+ (1 −β),2d+ 1}to s′
2. Every vertex uses only copies of colors in its own list and all tree
and5-cycle edges are disjoint, proving4 =ω(H Tar
4,k )≤χ f(HTar
4,k )≤8/2 = 4.
Suppose for contradiction that(Pv,a)is a4-coloring of HTar
4,k in a nonzero unitalC∗-algebra
A. By [16, Lemma 12(d)] at the rootu0 (L(u0) = {0,1}), Du0,0 + Du0,1 = I̸= 0, so either
Du0,0 ̸= 0(selecting branch(0 ,1,S0)) orDu0,1 ̸= 0(selecting branch(1 ,0,S1)). We prove by
induction ondepth = 0,...,k− 1that there exists a tree vertexu on branch( u,a,b,S,depth )
with|S|= 2 k−1−depth andD u,a ̸= 0.
For the inductive step (depth< k− 1), putΦ := Du,a ≥0,Φ ̸= 0. Since u∼w and
L(u) ∩L(w) = {a,b}∩{c,d,a} = {a}, [16, Lemma 12(e)] givesDw,aΦ = 0. Applying ours-List
Cauchy–Schwarz Lemma 2.1 withΘ ={c,d}andΓ ={a}yields
Φ2 ≤2 Φ
(
Dw,c +Dw,d
)
Φ,
so at least one ofDw,c ̸= 0or Dw,d ̸= 0holds (Lean Theorem 3). IfDw,c ̸= 0, then atσR ∼w
(L(σR) = {b,c}, intersection {c}) Lemma 12(e) givesDσR,cDw,c = 0and Lemma 12(d) gives
7

--- Page 8 ---
DσR,bDw,c = (I−D σR,c)Dw,c = Dw,c ̸= 0, whence DσR,b ̸= 0; symmetrically Dw,d ̸= 0yields
DσT ,b ̸= 0.
At depth = k−1, we reachu withΨ := Du,a ̸= 0inside the terminal5-cycle[ u,s1,s2,s′
2,s′
1].
Along the left branch (L(s1) = {c,a}, L(s2) = {b,c}), Lemma 12(e,d) givesDs1,aΨ = 0 = ⇒
Ds1,cΨ = Ψ = ⇒D s2,cΨ = Ds2,cDs1,cΨ = 0 = ⇒D s2,bΨ = Ψ. Symmetrically along the
right branch (L(s′
1) = {d,a}, L(s′
2) = {b,d}), Ds′
2,bΨ = Ψ. Finally, on the closing edges2 ∼s′
2
(L(s2)∩L(s ′
2) ={b}), Lemma 12(e) givesDs′
2,bDs2,b = 0, whence
0 =Ds′
2,bDs2,bΨ =Ds′
2,bΨ = Ψ,
contradictingΨ ̸= 0(formalized in arbitrary ordered ∗-algebras as Lean Theorem 7,tardif_
five_cycle_contradiction).
4.2 The Quantum Wrochna Lift forc≥5and the30-Vertex WitnessH 30
Let c,k,n≥ 1satisfy c≥max{n + 1,2k+ 1,5}. Following Wrochna [15, Section 4], define the
abstractfinite anchored graphH Wr
c,k,n as follows:
• Vertices and anchor lists:ac-clique of anchorser (r∈ [c], list{r}); a center vertexf with list
[n]; and for eachq∈[n]:
(i) depth-1to depth-5chain vertices hq,(d)
i,j with list {i,j} (i̸= j∈ [c]), specifically: for
d = 1,( i,j) = (q,c− 1); for d = 2,( c−1,i)with i∈ [c] \{q,c− 1}; for d = 3,( i,j)
with i∈ [c] \{q,c− 1}and j∈ [c] \{c− 1,i}; ford= 4,( j,ℓ)with j∈ [c] \{c− 1}and
ℓ∈[c]\{j}; and ford= 5,(ℓ,i)withℓ̸=i∈[c];
(ii) a terminal(c−k)-cliqueG q ={gq
i :i∈[c]\[k]}whereL(g q
i) = [k]∪{i}.
• Edges:all anchor pairs erer′; every anchor-exclusion edgever for r /∈L(v); for eachq∈ [n], the
edge fhq,(1)
q,c−1, every consecutive chain edgehq,(d)
i,j hq,(d+1)
j,ℓ with distincti,j,ℓ∈ [c](valid at every
step becausec≥ 5: atd= 3 →4, choose anyij,ℓ ∈[c]\{q,j,ℓ,c− 1}; atd= 4 →5, choose any
jℓ,i ∈[c] \{c− 1,ℓ,i}), one edgehq,(5)
ℓi,i gq
i for eachi∈ [c] \[k]with a chosen ℓi ∈[c] \([k] ∪{i})
(valid sincec≥k+ 2), and all pairs inside the cliqueGq.
Given any finite graphG with a proper coloringγ : V(G) →[n] ×[k]ofΓ 13(G)(write α :
[n] ×[k] →[n]for the first coordinate andXq := γ−1(α−1(q))), defineφ: V(HWr
c,k,n) →V (KG
c )by
φ(er) := constr,φ(f)(x) :=α(γ(x)),
φ
(
hq,(d)
i,j
)
(x) :=
{
j x∈N =d(Xq),
iotherwise,
φ
(
gq
i
)
(x) :=
{
b∈[k]chosen withx∈N =6(γ−1(q,b))x∈N =6(Xq),
iotherwise.
Theorem 4.2(Quantum Wrochna Lift).Let c,k,n≥ 1be integers with c≥max{n + 1,2k+
1,5}, and letG be any finite graph withχ(Γ13(G)) ≤nk . Then φ : HWr
c,k,n →K G
c is a graph
homomorphism (whenceχ(G×H Wr
c,k,n)≤c) and
χC∗
(
HWr
c,k,n
)
=χq
(
HWr
c,k,n
)
=χ
(
HWr
c,k,n
)
=c+ 1.
Moreover, for( c,k,n ) = (5 ,2,3)and G = Ω 7(K6)(4686vertices,36 ,015edges), Wrochna’s
compact depth-2 30-vertex induced subgraphH30 ⊆K Ω7(K6)
5 (153induced edges) satisfies
ω(H30) = ϑ(H30) =ξf(H30) =χf(H30) = 5<6 =ξ(H 30) =χC∗(H30) =χq(H30) =χ(H30).
(5)
8

--- Page 9 ---
Proof. Homomorphism φ : HWr
c,k,n →K G
c .Anchor edges hold because Im(φ(v)) ⊆L (v). For
f∼h q,(1)
q,c−1 and xy∈E (G), equalityφ(f)(x) = φ(hq,(1)
q,c−1)(y)forces value q (since c−1 ≥n), so
x∈X q whiley /∈N=1(Xq), impossible. Forhq,(d)
i,j ∼hq,(d+1)
j,ℓ (i,j,ℓ distinct), equalityforcesvalue j,
so x∈N =d(Xq)and y /∈N=d+1(Xq), impossible (Lean Theorem 13,wrochna_adj_h_chain). For
hq,(5)
ℓi,i ∼gq
i (ℓi /∈[k] ∪{i}), equality forces valuei, sox∈N =5(Xq)and y /∈N=6(Xq), impossible.
Forgq
i ∼gq
i′(i̸= i′∈[c]\[k]), equalityforcesacommonvalue b∈ [k], puttingx,y∈N =6(γ−1(q,b)),
which yields a length-13walk between two vertices ofγ−1(q,b), contradicting properness ofγ on
Γ13(G). Thusφis a graph homomorphism andχ(G×H Wr
c,k,n)≤c.
Upper boundχ(HWr
c,k,n) ≤c + 1.Assign er ↦→r(r∈ [c]), f↦→c, everyhq,(d)
i,j ↦→i, and every
gq
i ↦→i. Every anchor-exclusion edge is proper sincei∈L (v); every edge incident tof is proper
since c /∈[c]; every chain edgehq,(d)
i,j hq,(d+1)
j,ℓ has distinct assigned colorsi̸= j; every terminal edge
hq,(5)
ℓi,i gq
i hasℓ i ̸=i; and every clique edgegq
igq
i′ hasi̸=i ′.
Lower bound χC∗(HWr
c,k,n) ≥c + 1.Given a c-coloring in a nonzero unitalC∗-algebra A,
putΦ q := Df,q ≥0for each q∈ [n]. Since L(f) ∩L(hq,(1)
q,c−1) = {q}, Lemma 12(e,d) gives
Dhq,(1)
q,c−1,c−1Φq = Φq. Inductively along every chain edgehq,(d)
i,j ∼hq,(d+1)
j,ℓ (intersection {j}, Lean
Theorem 8, wrochna_two_step_chain), Dhq,(d)
i,j ,jΦq = Φ q forces Dhq,(d+1)
j,ℓ ,ℓΦq = Φ q, reaching
Dhq,(5)
ℓi,i ,iΦq = Φq for everyi∈ [c] \[k]. Then hq,(5)
ℓi,i ∼g q
i (intersection {i}) forces Dgq
i ,iΦq = 0,
hence Pgq
i ,aΦq = Pgq
i ,aQ[k],aΦq. Summing over the(c−k )-clique Gq gives( c−k )Φ2
q ≤kΦ2
q, forcing
Φq = 0since c≥ 2k+ 1, and henceI = ∑
aPf,a = 0, contradiction. The identical argument on
the depth-2chains of H30 (Figure 1(b), whereΛq = {q,q1}has size2and Gq = {gq
3,gq
4,gq
q2}is a
3-clique) givesχC∗(H30)≥6.
Exact invariants ofH30 ⊆K Ω7(K6)
5 .Our zero-float certifier verifies all36,015edges ofΩ 7(K6),
all153induced edges of H30, an explicit proper6-coloring on all153induced edges, and an
explicit3-fold15-coloring proving χf(H30) ≤15/3 = 5 = ω(H30). Finally, to seeξ(H30) = 6,
suppose H30 had an orthogonal representationv↦→ψv ∈C 5 \{0}(⟨ψu,ψv⟩= 0for u∼v ).
Normalizing the5-clique anchor vectors yields an orthonormal basis{e0,...,e 4}of C5, and anchor
adjacencies forceψv ∈span{e r : r∈L (v)}for everyv. Writing ψf = ∑
q∈[3] αqeq ̸= 0, pick q
with αq ̸= 0. Along each2-list chain edge u∼v with L(u) ∩L(v) = {r}, ⟨ψu,ψv⟩= 0and
⟨er,ψu⟩̸= 0force ⟨er,ψv⟩= 0, so the other coordinate ofψv is nonzero. Propagating through
f→h q,(1) →hq,(2) →gq
i forces⟨ei,ψgq
i
⟩= 0for alli∈{ 3,4,q2}, placing the3mutually orthogonal
nonzerovectors {ψgq
3
,ψgq
4
,ψgq
q2
}insidethe2-dimensionalsubspace span{eq,eq1}, contradiction.
5 Polar-Decomposition Trace-Norm Stability and Linear Separa-
tion
We now turn to graphs containingN≥c 0 anchors e0,...,e N−1 colored withk≥N colors in a
unital C∗-algebra Aequipped with a faithful tracial stateτ (the exact algebraic characterization of
χqc [5, Theorem 3.2(3)], which lower-boundsχqa, χqs, andχq). Passing to the GNS representation
πτ : A↪→B(H)and its weak-operator closureM:= πτ(A)′′, Mis a finite von Neumann algebra
with faithful normal tracial stateτ, normalizedL2-norm ∥X∥2 := τ(X∗X)1/2, and trace norm
∥X∥1 :=τ(|X|).
Let Qr,a := Per,a (r∈ [N],a∈ [k]), QA,a := ∑
r∈AQr,a, and letRa := I−Q [N],a be the
extra-color projection for colora, so that
∑
a∈[k]
Ra = (k−N)I,
∑
a∈[k]
τ(Ra) =k−N.(6)
9

--- Page 10 ---
(a) Quantum Tardifc= 4(H13 /H55)
K4 anchors{0,1,2,3}
u0 :{a,b}
w:{c,d,a}
σR :{b,c} σT :{b,d}
{a}
{c} {d}
3-list Cauchy–Schwarz:
Φ2 ≤2Φ(Dw,c+Dw,d)Φ
s1 :{c,a} s′
1 :{d,a}
s2 :{b,c} s′
2 :{b,d}
{a}
{a}
{c} {d}
{b}
Closing edge{b}:
Ds′
2,bDs2,b = 0⇒Ψ = 0
(b) Quantum WrochnaH30 (branchq∈[3])
K5 anchors{0,1,2,3,4}
f:{0,1,2}
h(1)
q,3 :{q,3} h(1)
q,4 :{q,4}
h(2)
3,4 :{3,4} h(2)
4,3 :{4,3} h(2)
4,q2 :{4,q2}
gq
4 :{q,q1,4} gq
3 :{q,q1,3} gqq2 :{q,q1,q2}
{4} {3} {q2}
Figure 1: Non-commutativeC∗-algebraic deduction skeletons. (a) Tardif’sc= 4branching step
via our3-list Cauchy–Schwarz Lemma 2.1 and terminal5-cycle contradiction (Theorem 4.1;H13
has two terminal5-cycles sharing u0, H55 has depth2). (b) One of three branches (q∈ [3],
q1 = q+ 1, q2 = q+ 2 mod 3) of Wrochna’s30-vertex graphH30 ⊆K Ω7(K6)
5 terminating in the
3-clique{g q
3,gq
4,gq
q2}forced onto the2-element set{q,q 1}(Theorem 4.2).
For any subgraphHA whose vertices satisfyL(v) ⊆A⊆ [N](i.e. every v∈H A is adjacent to
all anchorser with r∈ [N] \A), define insideMthesecondary-support projections(using the
left/range support projectionsuppL(X)onto ran(X)) andsecondary-mass operator
ΣA,a :=
⋁
v∈V(HA)
suppL(RaPv,a)≤R a, S A :=
∑
a∈[k]
ΣA,a ≥0.
Notice that for everyv∈V (HA)and a∈ [k], we havePv,a = Pv,a(QL(v),a + ΣA,a) = (QL(v),a +
ΣA,a)Pv,a, whereQr,a (r∈A) andΣ A,a are pairwise orthogonal projections inM.
Lemma 5.1(Non-Commutative Disjoint-Support Orthogonality).Suppose HA and HB are
completely joined (u∼v for all u∈V (HA),v∈V (HB)) with L(u) ⊆A , L(v) ⊆B , and
A∩B=∅. Then for everya∈[k],
Pu,aRaPv,a = 0 (∀u∈H A, v∈H B),and henceΣ A,aΣB,a = 0.
Proof. Since A∩B = ∅, the three projectionsQA,a, QB,a, andRa are pairwise orthogonal, so
(QA,a +Ra)(QB,a +Ra) =Ra. UsingPu,a =Pu,a(QA,a +Ra)andP v,a = (QB,a +Ra)Pv,a gives
Pu,aRaPv,a =Pu,a(QA,a +Ra)(QB,a +Ra)Pv,a =Pu,aPv,a = 0
(formalized in Lean Theorem 4,disjoint_support_orthogonality). Thus( RaPu,a)∗(RaPv,a) =
Pu,aRaPv,a = 0, so the ranges ofRaPu,a and RaPv,a are orthogonal for allu∈H A,v∈H B, giving
ΣA,aΣB,a = 0.
Theorem 5.2(Polar-Decomposition Trace-Norm Stability).Let ε:= τ(SA) ≥0for an anchored
subgraphHA inside ak-coloring in(M,τ). Then, withzero dependenceon k or the representation
dimension:
(a)(Approximate2-list complementarity)Ifv∈V(H A)hasL(v) ={i,b}(i̸=b), then
I−D v,i −Dv,b

1 ≤3ε+ 2 √ε.(7)
(b) (Approximate singleton orthogonality)If u,v∈V (HA)satisfy u∼v and L(u) ∩L(v) = {b},
then Dv,bDu,b

1 ≤ε.(8)
10

--- Page 11 ---
(c) (Approximate3-list dichotomy)If u∼w in HA with L(w) = {c,d,a}, L(u) ∩L(w) = {a},
andΦ =D u,a satisfiesτ(Φ)≥δ≥0, then
max
{
τ(Dw,c), τ(Dw,d)
}
≥ δ2
8 −ε.(9)
Proof. Part (a).Put Qa := Qi,a + Qb,a + ΣA,a and P′
a := Qa −Pv,a. Since Pv,a ≤Qa, eachP′
a is
a projection inM, and∑
a∈[k] P′
a =I+I+S A −I=I+S A. Define
˜Z:=
∑
a∈[k]
(Qb,a + ΣA,a)Pv,a =I−
∑
a∈[k]
Qi,aPv,a =
∑
a∈[k]
Qi,aP′
a.
We evaluate˜Z˜Z∗in two ways. First, usingPv,aPv,a′ =δa,a′Pv,a,
˜Z˜Z∗=Dv,b +Ev +
∑
a∈[k]
(
Qb,aPv,aΣA,a + ΣA,aPv,aQb,a
)
,
where Ev := ∑
aΣA,aPv,aΣA,a ≤SA has ∥Ev∥1 = τ(Ev) ≤ε. By the trace-norm Cauchy–Schwarz
inequality∥XY∥ 1 ≤∥X∥2∥Y∥2,

∑
a∈[k]
Qb,aPv,aΣA,a

1
≤
∑
a∈[k]
∥Qb,aPv,a∥2 ∥Pv,aΣA,a∥2
≤
(∑
a∈[k]
τ(Pv,aQb,aPv,a)
)1/2(∑
a∈[k]
τ(Pv,aΣA,aPv,a)
)1/2
=
√
τ(Dv,b)τ(Ev)≤ √ε,
giving∥ ˜Z˜Z∗−Dv,b∥1 ≤ε+ 2 √ε.
Second, in the matrix von Neumann algebraMk(M)equipped with unnormalized traceTrk⊗τ,
consider the row operatorU := [Qi,0,...,Q i,k−1] : Hk →H (satisfying UU∗= ∑
aQi,a = I, so
U∗U≤I Hk is a projection), the column operatorV := [P′
0,...,P ′
k−1]T : H→H k (satisfying
V∗V = ∑
a(P′
a)2 = I+ SA ≥I ), and the diagonal projectionPdiag := diag(P′
0,...,P ′
k−1). Since
PdiagV=V, ˜Z=UV, andUP diagU∗= ∑
aQi,a(Qi,a −Pv,a)Qi,a =I−D v,i, we have
˜Z˜Z∗−(I−D v,i) =U
(
VV ∗−Pdiag
)
U∗.
Because I+ SA ≥I is strictly positive and invertible inM, the operatorW := V(I+ SA)−1/2 :
H → Hk is an exact isometry (W∗W = I) with PdiagW = W, so WW∗ ≤P diag is a pro-
jection. By the polar-decomposition difference identity (Lean Theorem 6, polar_decomp_
difference_identity),
VV ∗−Pdiag =WS AW∗−(Pdiag −WW ∗),
a difference of two positive operators inMk(M)whose traces both equalε:
(Trk⊗τ)(WSAW∗) =τ(W ∗WSA) =ε,(Tr k⊗τ)(Pdiag −WW ∗) = (1 +ε)−1 =ε.
Hence ∥VV ∗−Pdiag∥1 ≤2ε. Writing the Jordan decompositionM = VV ∗−Pdiag = M+ −M−,
positivityUM ±U∗≥0yields
∥UMU ∗∥1 ≤τ
(
U(M+ +M−)U∗)
= (Trk⊗τ)
(
(M+ +M−)U∗U
)
≤(Tr k⊗τ)(M+ +M−) =∥M∥1 ≤2ε.
Combining both estimates via the triangle inequality yields (7).
11

--- Page 12 ---
Part (b).Since( QL(v),a + ΣA,a)(QL(u),a + ΣA,a) = Qb,a + ΣA,a and Pv,aPu,a = 0, we have
Pv,aQb,aPu,a = −Pv,aΣA,aPu,a, so Dv,bDu,b = −∑
aQb,aPv,aΣA,aPu,aQb,a. Applying ∥XY∥1 ≤
∥X∥2∥Y∥2 and Cauchy–Schwarz overa∈[k]gives
∥Dv,bDu,b∥1 ≤
(∑
a∈[k]
τ(ΣA,aPv,a)
)1/2(∑
a∈[k]
τ(ΣA,aPu,a)
)1/2
≤ε.
Part (c).From Pw,αΦ = Pw,α(Qc,α + Qd,α + Qa,α + ΣA,α)Φ(summing over colors α∈ [k]),
applying4-term Cauchy–Schwarz and summingτ(ΦPw,αΦ)overα∈[k]gives
δ2 ≤τ(Φ) 2 ≤τ(Φ 2)≤4
(
τ(ΦDw,cΦ) +τ(ΦDw,dΦ) +τ(ΦDw,aΦ) +τ(ΦEwΦ)
)
,
using δ≥ 0in the first inequality. Since0 ≤ Φ ≤I , cyclicity of τ gives τ(ΦDw,rΦ) =
τ(D1/2
w,rΦ2D1/2
w,r) ≤τ (Dw,r)for r∈ {c,d}, while τ(ΦDw,aΦ) ≤ ∥Dw,aΦ∥1 ≤ε by (8) and
τ(ΦEwΦ)≤τ(E w)≤ε. Thusδ 2 ≤4(τ(D w,c) +τ(Dw,d) + 2ε), yielding (9).
In Corollary 5.3 below, we letH1 := H2,1,5 denote the16-vertex,72-edge anchored graph of
Theorem 3.2 at(m,q,c ) = (2,1,5)(which also equals Zeiss’st= 1graph [16]:5anchors, center f
with list{0,1}, and for eachi∈{ 0,1}a3-clique Ci on lists{1 −i, 2}, {1 −i, 2,3}, {1 −i, 2,4}
linked tofviah i,3,hi,4 with lists{i,3},{i,4}; it maps homomorphically intoK K2
5 ).
Corollary 5.3(Linear Quantum–Fractional Separation for Joins and Exponential Graphs).Let
γ(HA) >0denote the certified rational lower bound onτ(SA)in Table 2. For everyr≥ 1and
everyH∈{H 13,H27,H55,H1,H30}with anchor cliquec 0 =ω(H):
ω
(
H∨r)
= ϑ
(
H∨r)
=ξf
(
H∨r)
=χf
(
H∨r)
=c0r <
(
c0 +γ(H)
)
r≤χ qc
(
H∨r)
.(10)
Furthermore, for all integersN≥c 0:
χqc
(
KΩ7(K6)
N
)
≥N+ 1
4,700,000
⌊N
5
⌋
, χ qc
(
KΩ13(K8)
N
)
≥N+ 1
6.8×10 9
⌊N
4
⌋
.(11)
Proof. In H∨r (or KG
N with r= ⌊N/c0⌋pairwise disjointc0-subsets A1,...,A r ⊆[N]; using the
homomorphic images ofH30 and H55 in KG
Aj , noting that anyk-coloring ofKG
N pulls back along
φ to ak-coloring of the disjoint copies), the copiesHA1,...,H Ar are pairwise completely joined
with pairwise disjoint anchor subsets. By Lemma 5.1,∑r
j=1 ΣAj,a ≤R a for everya∈ [k], so
summing overa∈[k]and applyingτwith (6) yields
r∑
j=1
τ(SAj )≤k−N.
It remains to boundτ(SA) =εfrom below for each graphH:
•H 13 = HTar
4,1 :At u0, τ(Du0,0)+τ(Du0,1) = 1−τ(Eu0) ≥1−ε, soΨ := Du0,a hasτ(Ψ) ≥(1−ε)/2
for somea∈{ 0,1}. Walking around the5-cycle via(7) and (8) gives∥Ds2,bΨ−Ψ∥1 ≤8ε+4√ε
and ∥Ds′
2,bΨ−Ψ∥1 ≤8ε+4√ε, while∥Ds′
2,bDs2,b∥1 ≤ε, whence(1 −ε)/2 ≤∥Ψ∥1 ≤17ε+8√ε,
i.e.35ε+ 16 √ε≥1, givingε>1/324(Lean Theorem 19).
•H 27 and H55:Start with δ0 := (1 −ε)/2at u0. Each branching step (u∼w∼σ ′, where
L(w) = {c,d,a} and L(σ′) = {b,c} or {b,d}) combines (9) (τ(Dw,c) ≥δ 2/8 −ε) with the
2-list transferτ(Dσ′,b) ≥τ (Dσ′,bDw,c) = τ(Dw,c) −τ((I−D σ′,b−Dσ′,c)Dw,c) −τ(Dσ′,cDw,c) ≥
τ(Dw,c) −(4ε+ 2√ε)to yield δnext := δ2/8 −5ε− 2√ε, while the terminal5-cycle forces
δleaf ≤17ε+ 8√ε. ForH27 (one branching step), this readsδ2
0/8 ≤22ε+ 10√ε, which fails
for ε≤ 1/105,000(Lean Theorem 20). ForH55 (two branching steps), ifε≤ 1/6.8 ×109 then√ε≤ 1/82,462, forcingδ1 = δ2
0/8 −5ε−2√ε> 312/10,000and hence δ2 = δ2
1/8 −5ε−2√ε>
17ε+ 8 √ε, contradiction (Lean Theorem 21).
12

--- Page 13 ---
Table 2: Certified finite anchoredC∗-obstructions, exact combinatorial invariants, and Polar-
Decomposition Trace-Norm Stability constantsγ(H)verified in Lean 4.36.0 (Theorems 19–21)
and zero-float Python.
GraphH|V(H)| |E(H)|ω= ϑ=ξ f =χf χC∗ =χq =χCertifiedγ(H)TargetK G
c0
H13 =H Tar
4,1 13 34 4 51/324K Ω5(K2)
4
H27 =H Tar
4,2 27 76 4 51/105,000K Ω9(K4)
4
H55 =H Tar
4,3 55 160 4 51/6.8×10 9 KΩ13(K8)
4
H1 =H2,1,5 16 72 5 61/105,000K K2
5
H30 (Wrochna) 30 153 5 61/4,700,000K Ω7(K6)
5
•H 1 and H30:Atthecenter f, maxqτ(Φq) ≥(1−ε)/p(p= 2for H1, p= 3for H30). Propagating
via (7)–(8) to the3-clique Cq (|Λq|= 2) givesτ(ΦqDv,bΦq) ≤5ε+ 2√ε (H1) and≤9ε+ 4√ε
(H30) for each3-list vertex v∈C q with extra labelb. Splitting Pv,aΦq = Xv,a + Yv,a with
Xv,a = Pv,aQΛq,aΦq,2-term Cauchy–Schwarz gives∑
a∥Yv,a∥2
2 ≤2τ(ΦqDv,bΦq) + 2τ(ΦqEvΦq)
on each3-list vertex (and ≤ε on the2-list vertex of H1), so ∑
v∈Cq,a∥Yv,a∥2
2 ≤η where
η = 25 ε+ 8√ε (H1) and η = 60 ε+ 24√ε (H30). Putting T := τ(Φ2
q), the clique bound∑
v∈Cq Pv,a ≤I gives ∑
v,a∥Xv,a∥2
2 ≤2T, and theL2-triangle inequality yields
√
3T≤
√
2T +
√η, i.e.T≤ (5 + 2
√
6)η <10η. Since T≥τ (Φq)2 ≥(1 −ε)2/p2, we obtainε >1/105,000
(H1) andε>1/4,700,000(H 30; Lean Theorem 20).
Exact2-fold8-colorings for H13,H27,H55 (Theorem 4.1), a2-fold10-coloring for H1, and a3-fold
15-coloring for H30 (verified in zero-float Python) proveχf(H) = c0 for all five graphs, and
additivity ofω, ϑ,ξf,χf under graph joins completes the proof.
6 Spectral Anatomy ofΩ 2d+1(Km)
Because every graph F admits a( d+ 1)-wide m-coloring iff F→ Ω2d+1(Km)[ 14] and ϑ is
homomorphism-monotone, Theorem 3.2 naturally asks howϑ(Ω2d+1(Km))grows withm.
Theorem 6.1(Ramanujan–LPS Unboundedness ofϑ(Ω2d+1(Km))).For every fixed integerd≥ 1,
ϑ(Ω2d+1(Km))→∞asm→∞; specifically, ϑ(Ω2d+1(Km)) = Ω
(
m1/(4d+2))
.
Proof. For sufficiently largem, choose a primep≡ 1 ( mod 4)with( p+ 1)2d+1 + 1 ≤m and
p= Θ(m1/(2d+1))(by prime density in arithmetic progressions), and choose a sufficiently large
prime q≡ 1 ( mod 4)with Legendre symbol
(p
q
)
= +1so that the non-bipartite( p+ 1)-regular
Lubotzky–Phillips–Sarnak Ramanujan graph Xp,q [7] has girth strictly greater than2d+ 1.
ThenΓ 2d+1(Xp,q)is loopless with maximum degree at most( p+ 1)2d+1, so greedy coloring
gives χ(Γ2d+1(Xp,q)) ≤(p+ 1)2d+1 + 1 ≤m , whenceXp,q →Ω2d+1(Km). By homomorphism
monotonicity and Hoffman’s bound for the Ramanujan spectrum|λmin(Xp,q)|≤2 √p,
ϑ(Ω2d+1(Km))≥ ϑ(Xp,q)≥1 + p+ 1
2√p >
√p
2 = Ω
(
m1/(4d+2))
.
Remark 6.2(Exploratory Small-mObstruction onΩ3(Km)andΩ 5(Km)).Despite Theorem 6.1,
exploratory floating-point interior-point SDP calculations (using Clarabel, outside our zero-
float formal certificate suite and not used in any theorem) indicate thatϑ(Ω5(Km))grows
very slowly at smallm: numerical SDP values giveϑ(Ω3(K3)) ≈2.0642, ϑ(Ω3(K4)) ≈2.1436,
ϑ(Ω3(K5)) ≈2.2363, ϑ(Ω5(K3)) ≈2.0223, andϑ(Ω5(K4)) ≈2.0502, while the unweightedSm-
trivial-irrep Hoffman ratio onΩ5(Km)remains below2 .456up to m= 50. Thus, highϑinΩ 5(Km)
concentrates on sparse high-girth subgraphs (such as Golay/Ramanujan graphs), explaining why
replacing|V(F)|byχ(Γ 5(F))does not immediately yield aϑ>3witness at smallm≈10.
13

--- Page 14 ---
7 Formal Verification and Reproducibility
All core auxiliary lemmas and finite computational certificates are accompanied by two in-
dependent, publicly available verification artifacts inhttps://github.com/lluiseriksson/
quantum-hedetniemi-operator-calculus:
1. Standalone Lean 4.36.0 Formalization (lean/QuantumHedetniemiCore.lean):21stan-
dalone auxiliary lemmas with zero Mathlib dependency—covering abstract ordered-∗-algebra
identities (Theorems 1–8), combinatorial walk-partition and adjacency lemmas (Theorems 9–
14), analytic prefix-cover ratio checks forc = 1352, c∈ {1355,1356}, and all c≥ 1358
(Theorems 15–18), and exact-rational Polar-Decomposition stability bounds (Theorems 19–
21)—compiled with lean -DwarningAsError=true (zero sorry, zero warnings) and auto-
mated#print axiomschecks confirming zeroClassical.choice, zeroLean.ofReduceBool,
and zeroLean.trustCompiler. FullC∗- and von Neumann-algebra operator-analytic steps
(such as GNS closure, polar isometry construction, and Lovász SDP bounds) are proved
analytically in Sections 2–6.
2. AST-Audited Zero-Float Python Suite (scripts/verify_quantum_hedetniemi.py):
Pure int/Fraction verification (AST-audited for0float literals,0 float() calls, and0
floating-point module imports) certifying theF1024 minimal polynomial and odd girth directly
from S, every internal edge sum2e(Dr)in Table 1 and the c = 1352, {1355,1356}, and
c≥ 1358analytic covers, the exact embeddings H27 ↪→KΩ9(K4)
4 and H30 ↪→KΩ7(K6)
5 ,
exact2- and3-fold colorings for H13,H27,H55,H1,H30, and all rational Polar-Decomposition
stability bounds (deterministic certificate SHA-256:e738b9d39e644eafd8142aaa93784446
e84c67507922020b65bb8d2810092408).
8 Open Problems
Our results sharpen Zeiss’s questions [16, Section 7] into three concrete frontier targets:
Open Problem 8.1(Quantum Chromatic Number of Universal Wide-Coloring Graphs).By
Theorem 4.1, the quantum Hedetniemi conjecture fails atc = 4if there exists k≥ 1with
χC∗(Ω4k+1(K2k)) ≥5(and similarly at c = 5if χC∗(Ω7(K6)) ≥6by Theorem 4.2). Does
χq(Ω4k+1(K2k))remain unbounded in k (or exceed4for k= 3), or can universal wide-coloring
graphs be quantum4-colored via non-classical orthogonal representations?
Open Problem 8.2(Asymptotic Quantum Poljak–Rödl Function).Definefπ(n) := min{π(G×
H) : π(G),π(H) ≥n} for π∈{χ C∗,χqc,χq}. Corollary 3.3 gives fπ(n) ≤n− 1for all n≥
1359, while Corollary 5.3 yieldsχqc(KG
N) ≥(1 + γ(H)/c0)N for fixed G. Can one eliminate
the t-dependence in γ(Ht)(establishing τ(SA) ≥γ 0 > 0uniformly in t, or directly proving
χqc(H∨r
t ) =r(c+ 1)) to provelim n→∞(n−f qc(n)) =∞andlim sup n→∞fqc(n)/n≤1/2?
Open Problem 8.3(Sharp Threshold forϑ(Ω5(Km)) >3 + 2/⌈(m−1)/2⌉).What is the least
integer m for which ϑ(Ω5(Km)) > 3 + 2/⌈(m− 1)/2⌉? By Theorem 3.2, any m <788with
this property (even for a graphF→ Ω5(Km)having |V(F)|≫ 788) immediately lowers Zeiss’s
c= 1184bound on Question 16.
Acknowledgments and AI Disclosure.This work was developed with extensive assistance
from Google Antigravity (powered by Gemini 4 Neon High) for mathematical exploration, operator-
algebraic proof drafting, Lean 4 formalization, and exact Python verification. All mathematical
proofs, formal Lean 4 kernels, and zero-float computational certificates have been rigorously
audited and verified; the author assumes full responsibility for all claims.
14

--- Page 15 ---
References
[1] Peter J. Cameron, Ashley Montanaro, Michael W. Newman, Simone Severini, and Andreas
Winter. On the quantum chromatic number of a graph.Electronic Journal of Combinatorics,
14:R81, 2007.
[2] Mohamed El-Zahar and Norbert W. Sauer. The chromatic number of the product of two
4-chromatic graphs is 4.Combinatorica, 5(2):121–126, 1985.
[3] Chris Godsil, David E. Roberson, Brendan Rooney, Robert Šámal, and Antonios Varvitsiotis.
Vector coloring the categorical product of graphs.Mathematical Programming, 182:275–314,
2020.
[4] Chris Godsil, David E. Roberson, Robert Šámal, and Simone Severini. Sabidussi versus
Hedetniemi for three variations of the chromatic number.Combinatorica, 36(4):395–415,
2016.
[5] J. William Helton, Kyle P. Meyer, Vern I. Paulsen, and Matthew Satriano. Algebras,
synchronous games, and chromatic numbers of graphs.New York Journal of Mathematics,
25:328–361, 2019.
[6] László Lovász. On the Shannon capacity of a graph.IEEE Transactions on Information
Theory, 25(1):1–7, 1979.
[7] Alexander Lubotzky, Ralph Phillips, and Peter Sarnak. Ramanujan graphs.Combinatorica,
8(3):261–277, 1988.
[8] Laura Mančinska and David E. Roberson. Oddities of quantum colourings.Baltic Journal
on Modern Computing, 4(4):846–859, 2016.
[9] Laura Mančinska and David E. Roberson. Quantum homomorphisms.Journal of Combina-
torial Theory, Series B, 118:228–267, 2016.
[10] Vern I. Paulsen, Simone Severini, Daniel Stahlke, Ivan G. Todorov, and Andreas Winter.
Estimating quantum chromatic numbers.Journal of Functional Analysis, 270(6):2188–2222,
2016.
[11] Yaroslav Shitov. Counterexamples to Hedetniemi’s conjecture.Annals of Mathematics,
190(2):663–667, 2019.
[12] Claude Tardif. The chromatic number of the product of 14-chromatic graphs can be 13.
Combinatorica, 42(2):301–308, 2022.
[13] Claude Tardif. The chromatic number of the product of 5-chromatic graphs can be 4.
Combinatorica, 43(6):1067–1073, 2023.
[14] Marcin Wrochna. On inverse powers of graphs and topological implications of Hedetniemi’s
conjecture.Journal of Combinatorial Theory, Series B, 139:267–295, 2019.
[15] Marcin Wrochna. Smaller counterexamples to Hedetniemi’s conjecture.arXiv preprint
arXiv:2012.13558, 2020.
[16] Julius A. Zeiss. A counterexample to the quantum Hedetniemi conjecture.arXiv preprint
arXiv:2609.20690, 2026.
[17] Xuding Zhu. A note on the Poljak–Rödl function.Electronic Journal of Combinatorics,
27(3):P3.2, 2020.
15

--- Page 16 ---
[18] Xuding Zhu. Relatively small counterexamples to Hedetniemi’s conjecture.Journal of
Combinatorial Theory, Series B, 146:141–150, 2021.
[19] Xuding Zhu. A survey on Hedetniemi’s conjecture.Computer Science Review, 58:100794,
2025.
16
