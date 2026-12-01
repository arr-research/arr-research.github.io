# Edmonds-Majorana hbar-Perfection, Symplectic Sym^2 Conservation Laws, Clifford-Square Self-Duality, and Exact Forbidden-Subgraph Anatomy for Pauli Frustration Graphs

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-22QX3K79HR8H0V3H` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/hbar-perfect-edmonds-clifford (`v1.0.1`)  
**Canonical PDF SHA-256:** `aa6bae650ecab1f5672e0acdd3f7e639e4fdac8eb0976d02006a1d3ba3b4d2ca`

## Abstract

Xu, Schwonnek, and Winter (PRX Quantum 5, 020318, 2024) and Xu, Wang, Ye, Kossmann, Schwonnek, and Winter (arXiv:2511.13531, Nov. 2025) introduced the Pauli frustration-graph parameter beta(G,w) = sup_rho sum_v w_v Tr(rho S_v)^2, its convex corner BETA(G), and the class of hbar-perfect graphs satisfying BETA(G) = STAB(G) (equivalently beta(G,w) = alpha(G,w) for all w >= 0). They proved that every perfect or h-perfect graph is hbar-perfect while leaving open the identification of infinite hbar-perfect families beyond h-perfectness, larger Lovasz-to-Pauli separations theta/beta, and exact algebraic descriptions of small hbar-imperfect obstructions. By combining polyhedral combinatorics (Edmonds' matching polytope), Majorana-Clifford representations, symplectic character sums on F_2^{2m}, and 3-local cubic Majorana chains, we establish four main theorems backed by an AST-pure zero-float exact Python verification suite (5/5 certificates, 7/7 pytest, master_sha256 a8d6749b02f4cb896a2f8078727b21b57b96a826d75fc0a87f8939dffcfc3579) and a standalone zero-Mathlib Lean 4.36.0 formalization (22 public theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Lean.ofReduceBool; green CI run #46707121935): (1) Edmonds-Majorana hbar-Perfection Theorem: every line graph L(H) (simple or loopless multigraph) is hbar-perfect, BETA(L(H)) = STAB(L(H)) = M(H), via Majorana bilinear covariances M_{uv} = Tr(rho i*gamma_u*gamma_v); this embeds G_15 = L(K_6) into all L(K_n), yields the infinite non-h-perfect hbar-perfect family L(K_{2k+1}) (k >= 2, blossom gap +1/2), and separates Jordan-Wigner line-graph free-fermion models (100% hbar-perfect) from general claw-free graphs (broken at C_7_bar and M_{9b}). (2) Symplectic Sym^2 Conservation Law and Menon Hadamard Family G_q (q >= 3): constructing N = 4^{q-1} = 4t^2 (t = 2^{q-2}) Pauli strings F_q satisfying P_sym (sum_{P in F_q} P x P) P_sym = t * P_sym (I - J_q x J_q) P_sym with J_q = YYI^{q-2}, exact F_2^{2(q-1)} character sums prove G_q = srg(4t^2, 2t^2+t, t^2+t, t^2+t) has exact alpha = beta = t, theta = 2t^2/(t+1), and theta/beta = 2t/(t+1) -> 2; at q=3, G_3 = Clebsch_bar is neither a line graph nor h-perfect and avoids C_7_bar, C_9_bar, M_{9b}, and all alpha >= 3 graphs, while across all q >= 3 lexicographic powers peak at G_4^{[r]} with theta/beta = N^{log_64(8/5)} ~ N^{0.11301}. (3) Clifford-Square Graph Operator S(G), Self-Duality of C_7_bar, and 3-Local Odd Antiholes: the exact correspondence A_r <-> B_{3r mod 7} (S(C_7_bar) ~= C_7_bar) preserves prod A_r = prod B_{3r mod 7} = +I, fixing the exact characteristic polynomial (lam^2 - 2*lam - 7)*(lam^3 + lam^2 - 9*lam - 1)^2 of H(C_7_bar) and beta(C_7_bar) >= (9 + 4*sqrt(2))/7 > 2; cubic Majorana strings realize C_{2k+1}_bar on k qubits with S(C_m_bar) ~= C_m^2, proving lambda_max(H_B(m))/m <= (1/2)*sec(pi/m) -> 1/2 and certifying minimal hbar-imperfection (beta > 2) for all five odd antiholes m in {7, 9, 11, 13, 15}. (4) Exact Q(sqrt(2)) Anatomy and Zero-Numerics Minimality of M_8* (GCrdrk), plus Claw-Free M_{9b} (HQz^fv]): proving unweighted alpha = beta = theta = chi_bar = 3 and unconditional zero-numerics minimality of M_8* (all 8 proper induced subgraphs verified hbar-perfect via cliques, C_5, and two explicit 6-vertex line graphs L(H_1), L(H_2)), proving beta(M_8*, w*) >= (10 + 8*sqrt(2))/7 > 3 on w* = (1,1,1,1,1,1,2,2) via exact quartic determinant det(H^2 - (28 + 20*sqrt(2))*I_8) = 0, constructing the 10-vertex unweighted false-twin violation M_10*, and certifying beta(M_{9b}) >= 5087724/2509056 = 2.027744... > 2 for the claw-free (C_7_bar, C_9_bar)-free 9-vertex graph M_{9b}. Repository: https://github.com/lluiseriksson/hbar-perfect-edmonds-clifford (v1.0.1).

## Full Extracted Text

--- Page 1 ---
Edmonds–Majoranaℏ-Perfection, SymplecticSym 2
Conservation Laws, Clifford-Square Self-Duality, and
Exact Forbidden-Subgraph Anatomy for Pauli
Frustration Graphs
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
Abstract
Xu, Schwonnek, and Winter (PRX Quantum5, 020318, 2024) and Xu, Wang, Ye, Koßmann,
Schwonnek, and Winter (arXiv:2511.13531, Nov. 2025) introduced the Pauli frustration-graph
parameter β(G,w) = supρ
∑
v∈V wvTr(ρSv)2, its convex cornerBETA(G), and the class of
ℏ-perfect graphssatisfying BETA(G) = STAB(G)(equivalently β(G,w) = α(G,w)for all
w∈R V
≥0). They proved that every perfect orh-perfect graph isℏ-perfect while leaving open
the identification of infiniteℏ-perfect families beyond h-perfectness, larger Lovász-to-Pauli
separationsϑ/β, and exact algebraic descriptions of smallℏ-imperfect obstructions.
By combining polyhedral combinatorics (Edmonds’ matching polytope), Majorana–Clifford
representations, symplectic character sums onF2m
2 , and 3-local cubic Majorana chains, we
establish four main theorems backed by an AST-pure zero-float exact Python verification suite
and a standalone Lean 4.36.0 formalization (22 theorems, zerosorry, zeroClassical.choice,
zeroLean.ofReduceBool):
1. Edmonds–Majorana ℏ-Perfection Theorem:Every line graph G = L(H)(simple
or loopless multigraph) is ℏ-perfect: BETA(L(H)) = STAB(L(H)) = M(H). The
proof maps Majorana bilinear covariancesMuv = Tr(ρiγuγv)( ∥M∥op ≤1) directly into
Edmonds’ matching polytope using the fact that every odd-order real skew-symmetric
matrix has a zero eigenvalue. This embeds the isolated15-vertex exampleG15 = L(K6)
of arXiv:2511.13531 into allL(Kn), yields the infinite non-h-perfect ℏ-perfect family
L(K2k+1)( k≥ 2, starting atP10 = L(K5)), and draws a sharp boundary: Jordan–Wigner
line-graph free-fermion models are100% ℏ-perfect, whereas general claw-free graphs break
ℏ-perfection already atC7 (7vertices) andM 9b (9vertices).
2. Symplectic Sym2 Conservation Law and Menon Hadamard FamilyGq (q≥ 3):
From the quadratic refinement(−1)nY (Q) of the Pauli symplectic form onF2(q−1)
2 and
the symmetric involutionJq = Y⊗Y⊗I ⊗(q−2), we constructN = 4q−1 = 4t2 (t= 2q−2)
Pauli stringsFq obeying Psym
(∑
P∈Fq
P⊗P
)
Psym = tPsym(I−J q ⊗Jq)Psym, hence the
pure-state conservation law∑
P∈Fq ⟨ψ|P|ψ⟩2 + t⟨ψ|Jq|ψ⟩2 ≡t . Exact F2(q−1)
2 character
sums prove for allq≥ 3that its frustration graph is the regular Menon Hadamard graph
Gq = srg(4t2,2t2 + t,t2 + t,t2 + t)with exact α(Gq) = β(Gq) = t, ϑ(Gq) = 2t2
t+1 , and
ϑ(Gq)/β(Gq) = 2t
t+1 →2. At q= 3, G3 = Clebsch is neither a line graph norh-perfect and
avoidsC7,C9,M9b, and allα≥ 3graphs; across allq≥ 3, lexicographic powers achieve their
maximum separation exponent atG[r]
4 (N = 64r, ϑ/β = (8/5)r = Nlog64(8/5) ≈N 0.11301),
strictly exceedingG[r]
3 (N0.10376),L(K 5)[r] (N0.09691), andC[r]
5 (N0.06932).
3. Clifford-Square Graph OperatorS(G), Self-Duality ofC7, and 3-Local Odd
Antiholes:The identity H(1)2 = |V|I + 2∑
{u,v}∈E(G) AuAv defines a graph operator
G↦→S(G)whose m= 7cubic Majorana realization exhibits the exact self-dualityAr ↔
B3rmod 7 (S(C7) ∼= C7) preserving the central invariant∏6
r=0 Ar = ∏6
r=0 B3rmod 7 = +I.
1
AIRR.SCIENCE  ·  ARR-2026-22QX3K79HR8H0V3H v1  [Mathematics]  1 Dec 2026

--- Page 2 ---
Unitary equivalence forcesf(λ) = 1
2 (λ2 −7)to permute spec(H(C7)), fixing the exact
characteristic polynomial(λ2 −2λ−7)(λ3 +λ2 −9λ−1)2 and provingΛmax = 1 + 2
√
2 and
β(C7) ≥9+4
√
2
7 ≈2.093836 >2. For every oddm= 2k+ 1 ≥5, cubic Majorana strings
Aj = iγjγj+1γj+2 on k qubits realizeCm with S(Cm) ∼= C2
m (matching the frustration
graph of Fendley’s 2019 3-local chain), yieldingλmax(HB(m))/m≤ 1
2 sec(π/m) →1
2 and
exact zero-float integer certificates proving minimalℏ-imperfection (β(Cm) >2) for all
five odd antiholesm∈{7,9,11,13,15}.
4. Exact Q(
√
2)Anatomy and Zero-Numerics Minimality of M∗
8 (GCrdrk), plus
Claw-Free M9b:We prove unconditionally—without relying on numerical moment
hierarchies—that the8-vertex,15-edge graph M∗
8 (GCrdrk) is C7-free andminimally
ℏ-imperfect (all8proper induced subgraphs are certifiedℏ-perfect via cliques,C5, and two
explicit6-vertex line graphs L(H1),L(H2)using Theorem 2.1). Unweighted, a3-clique
cover provesα(M∗
8 ) = β(M∗
8 ,1) = ϑ(M∗
8 ) = χ(M∗
8 ) = 3; on w∗ = (1,1,1,1,1,1,2,2)
(α(M∗
8 ,w∗) = 3), a purely real3-qubit Hamiltonian has exact symbolic eigenvalueΛ2 =
28 + 20
√
2 (nullity2), proving β(M∗
8 ,w∗) ≥10+8
√
2
7 ≈3.044815 > 3and yielding a10-
vertex unweighted false-twin violationM∗
10. Independently, a zero-float integer witness
certifies β(M9b) ≥5087724
2509056 = 2.027744 ... > 2 = α(M9b)for the claw-free,( C7,C9)-free
9-vertex graphM9b (HQzˆfv]).
1 Introduction
Given a finite simple graph G = ( V,E), aPauli realizationof G on q qubits is a collection
S = {Sv}v∈V of Hermitian involutions (S†
v = Sv, S2
v = I) drawn from the signedq-qubit Pauli
group ±{I,X,Y,Z} ⊗q such that {Su,Sv}= 0whenever {u,v}∈E and[ Su,Sv] = 0whenever
{u,v}/∈E (u̸= v). Every finite simple graph admits a Pauli realization [15], andG is called the
frustration graph(or anticommutation graph) ofS.
Building on uncertainty relations and fermionic Hamiltonian optimization [5, 11, 15], Xu, Wang,
Ye, Koßmann, Schwonnek, and Winter [16] defined the simultaneous variance rangeQ(S) :=
{(⟨Sv⟩2
ρ)v∈V :ρquantum state}, thebeta body
BETA(G) := Conv
(
↓Q(S)
)
∩R V
≥0,(1)
where↓T:={x∈R V :∃y∈T, y−x∈R V
≥0}, and the weighted Pauli frustration parameter
β(G,w) := max
x∈BETA(G)
∑
v∈V
wvxv = sup
ρ
∑
v∈V
wv
(
Tr(ρSv)
)2 (w∈R V
≥0),(2)
writing β(G) := β(G,1)for the unweighted case. Crucially, Xu–Schwonnek–Winter [15] and Xu et
al. [16, Proposition 1] proved that bothBETA(G)and β(G,w)are independent of the concrete
Pauli realization S of G. For every graph G and every w∈R V
≥0, β(G,w)sits inside Lovász’s
sandwich [13, 15, 16]:
STAB(G)⊆BETA(G)⊆TH(G), α(G,w)≤β(G,w)≤ϑ(G,w)≤ χ(G,w),(3)
where STAB(G)is the vertex-packing (stable-set) polytope, TH(G)is the Grötschel–Lovász–
Schrijver theta body [10], α(G,w)is the weighted independence number,ϑ(G,w)is the weighted
Lovász theta number, andχ(G,w)is the weighted clique-cover number.
Parallel to perfect graphs (STAB(G)determined by non-negativity and clique inequalities [12, 4])
and h-perfect graphs (STAB(G)determined by non-negativity, clique, and odd-hole inequalities [9,
14, 10]), Xu et al. [16] defined a graphGto beℏ-perfectif
BETA(G) = STAB(G),equivalentlyβ(G,w) =α(G,w)∀w∈R V
≥0.(4)
They established the strict chainperfect⊊h-perfect⊊ ℏ-perfect [16, Theorem 4], exhibited a single
15-vertex non-h-perfect ℏ-perfect exampleG15 arising from the15non-identity2-qubit Paulis [ 16,
App. A2], classified graphs up to9vertices numerically via moment hierarchies, and left four
structural questions open:
2

--- Page 3 ---
Figure 1:(a)Exact Lovász-to-Pauli separation ϑ(Gq)/β(Gq) = 2q−1
2q−2+1 →2for the infinite Menon
Hadamard strongly regular familyGq (N = 4 q−1 vertices, Theorem 3.1), contrasted with the
ℏ-perfect non-h-perfect line graphL(K5) = P10 (5/4 = 1.25, Theorem 2.1) and theh-perfect odd
hole C5 (
√
5/2 ≈1.118).(b)Zero-float certified lower bounds β(Cm) >2 = α(Cm)for all five odd
antiholes m∈{ 7,9,11,13,15}via the 3-local cubic Majorana realization (Theorem 4.2), sitting
strictly beneath Lovász’s envelopeϑ(Cm) = 1 + sec(π/m) = 2 + π2
2m2 +O(m−4).
• Question A (Infiniteℏ-perfect families beyondh-perfectness):Which natural infinite
graph classes areℏ-perfect without beingh-perfect, and how doesℏ-perfection align with
graph-theoretic free-fermion solvability [3]?
• Question B (Larger Lovász-to-Pauli separationsϑ/β):Can explicit algebraic Pauli
families achieveϑ(G)/β(G)substantially larger than theC5 ratio
√
5/2≈1.118?
• Question C (Odd antiholes and exactC7 spectrum):What exact algebraic mechanism
governs β(C7) > 2, and do higher odd antiholesC2k+1 (k≥ 4) yield minimalℏ-imperfect
obstructions?
• Question D (Exact anatomy ofC7-free obstructions and unweighted vs. weighted
ℏ-perfection):Can one prove minimality and exact algebraic violations for8- and9-vertex
C7-free obstructions without numerical moment tolerances, and exhibit minimalℏ-imperfect
graphs satisfying unweightedβ(G) =α(G)?
Summary of results.We advance Questions A–D through four cross-domain structural theorems
(Figures 1–2 and Tables 1–2):
1. Section 2 (Theorem 2.1):Every line graph L(H)(simple or loopless multigraph) is
ℏ-perfect. A six-line proof maps Majorana bilinear covariances Muv = Tr(ρiγuγv)into
Edmonds’ matching polytopeM(H)[ 6]. This embedsG15 = L(K6)into all L(Kn), gives an
infinite non-h-perfect ℏ-perfect familyL(K2k+1)( k≥ 2), and separates line-graph free-fermion
models [3] (allℏ-perfect) from general claw-free graphs (broken atC7 andM 9b).
2. Section 3 (Theorem 3.1):A symplecticSym2 conservation law onFq (N = 4q−1 = 4t2,
t= 2q−2, q≥ 3) yields an explicit infinite family of regular Menon Hadamard strongly regular
graphs Gq = srg(4t2,2t2 + t,t2 + t,t2 + t)with exact α(Gq) = β(Gq) = t and ϑ(Gq) = 2t2
t+1 ,
giving ϑ/β = 2t
t+1 →2. At q = 3, G3 = Clebsch is neither a line graph norh-perfect and
avoids C7,C9,M9b, and allα≥ 3graphs; across all q≥ 3, lexicographic powers peak atG[r]
4
withϑ/β=N log64(8/5) ≈N 0.11301.
3

--- Page 4 ---
3. Section 4 (Theorem 4.2):The Clifford-Square graph operatorG↦→S(G)exhibits an exact
self-duality Ar ↔B3rmod 7 (S(C7) ∼= C7) preserving the centralZ2 invariant+ I, determining
the exact characteristic polynomial(λ2 −2λ−7)(λ3 + λ2 −9λ−1)2 of H(C7)and proving
β(C7) ≥9+4
√
2
7 >2. Cubic Majorana strings realizeC2k+1 on k qubits withS(Cm) ∼= C2
m,
yielding λmax(HB(m))/m≤ 1
2 sec(π/m) → 1
2 and zero-float integer certificates proving
minimalℏ-imperfection form∈{7,9,11,13,15}(leavingm≥17as Open Problem 7.2).
4. Section 5 (Theorem 5.1):Exact Q(
√
2)spectral anatomy and zero-numerics minimal-
ity proof for the8-vertex graph M∗
8 (GCrdrk), proving unweightedβ(M∗
8 ) = α(M∗
8 ) = 3
via a3-clique cover while certifying β(M∗
8 ,w∗) ≥ 10+8
√
2
7 > 3 = α(M∗
8 ,w∗)on w∗ =
(1,1,1,1,1,1,2,2), producing a10-vertex unweighted violation M∗
10 via false-twin blow-
up, and certifyingβ(M9b) ≥2.027744 >2for the claw-free,( C7,C9)-free9-vertex graph M9b
(HQzˆfv]).
Sections 6 and 7 detail our formal and exact verification architecture and state three open problems.
2 The Edmonds–Majoranaℏ-Perfection Theorem
For a finite undirected graph (or loopless multigraph)H= (U,F), itsline graphL(H)has vertex
set F, with two distinct edgese,e′∈F adjacent inL(H)iff e∩e ′̸= ∅. Independent sets ofL(H)
are matchings ofH, soSTAB(L(H))coincides with Edmonds’ matching polytopeM(H)[6].
Theorem 2.1(Edmonds–Majorana ℏ-Perfection).Every line graph G= L(H)of a finite simple
graph or loopless multigraphH= (U,F)isℏ-perfect:
BETA
(
L(H)
)
= STAB
(
L(H)
)
=M(H),
and consequentlyβ(L(H),w) =α(L(H),w)for everyw∈R F
≥0.
Proof. Case 1: H = (U,F)is a simple graph with|U|= n.Let {γu}u∈U be n Majorana operators
realized as Hermitian Pauli strings onq= ⌈n/2⌉qubits via the standard Jordan–Wigner encoding
(γ†
u = γu, {γu,γv}= 2δuvI). For each edgee= {u,v}∈F (fixing an orientationu<v ), define the
bilinear Hermitian Pauli string
Ae :=iγ uγv ∈ ±{I,X,Y,Z}⊗q.
Then A†
e = Ae, A2
e = I, and two distinct edgese,e′∈F satisfy {Ae,Ae′}= 0if |e∩e ′|= 1and
[Ae,Ae′] = 0if e∩e ′ = ∅. Thus S = {Ae}e∈F is a Pauli realization ofL(H). By realization
independence ofBETA(G)[ 16, Proposition 1] and [15], we haveBETA(L(H)) = Conv(↓Q(S)) ∩
RF
≥0.
Fix an arbitrary quantum stateρ on C2q
and form then×n real skew-symmetric Majorana
covariance matrixM= (M uv)u,v∈U with entries
Muv := Tr(ρiγ uγv) (u̸=v), M uu := 0
(
MT =−M
)
,
so thatxe := Tr(ρAe)2 = M2
uv for everye = {u,v}∈F . For every pair of orthonormal vectors
a,b∈R n, the linear Majorana operatorsΓ(a) = ∑
uauγu andΓ( b) = ∑
vbvγv satisfyΓ( a)2 =
Γ(b)2 = I and {Γ(a),Γ(b)}= 2(aTb)I = 0, soiΓ(a)Γ(b)is a Hermitian involution with eigenvalues
±1. Therefore
aTMb= Tr
(
ρiΓ(a)Γ(b)
)
∈[−1,1]∀orthonormala,b∈R n.
Because M is real skew-symmetric,bTMb = 0for every unit vectorb∈R n, soMb⊥b ; takinga=
Mb/∥Mb∥2 whenever Mb̸= 0gives ∥M∥op = max∥b∥2=1 ∥Mb∥2 = maxa⊥b,∥a∥2=∥b∥2=1 aTMb≤ 1
(every singular value ofM lies in[0 ,1]). We now verify all three families of defining inequalities of
Edmonds’ matching polytopeM(H)[6]:
4

--- Page 5 ---
1.Non-negativity:x e =M 2
uv ≥0for alle∈F.
2.Degree (star) inequalities:For every vertexu∈U,
∑
e∈δ(u)
xe =
∑
v:{u,v}∈F
M2
uv ≤ ∥Meu∥2
2 ≤ ∥M∥2
op ≤1.
3. Odd-set (blossom) inequalities:For every subsetS⊆U of odd cardinality|S|= 2k+ 1 ≥3,
let MS be the(2 k+ 1) ×(2k+ 1)principal submatrix of M indexed byS. Then MS is real
skew-symmetric with∥MS∥op ≤∥M∥op ≤1. Because2 k+ 1is odd, det(MS) = det(MT
S) =
(−1)2k+1 det(MS) = −det (MS), sodet(MS) = 0: at least one singular value ofMS is zero,
and the remaining2ksingular values occur inkequal pairss 1,s1,...,s k,sk ∈[0,1]. Hence
∑
e∈F(S)
xe ≤
∑
u<v
u,v∈S
M2
uv = 1
2 Tr(MT
SMS) = 1
2
k∑
j=1
2s2
j =
k∑
j=1
s2
j ≤k= |S|−1
2 .
(The discrete singular-value inequality is formalized in Lean 4 asblossom_odd_set_from_rank.)
By Edmonds’ theorem [6], x∈M (H) = STAB(L(H)). Since STAB(L(H))is a convex corner,
taking downward closure and convex hull yieldsBETA(L(H)) ⊆STAB (L(H)). Combining with
the reverse inclusion (3) givesBETA(L(H)) = STAB(L(H)).
Case 2: H = (U,F)is a loopless multigraph.Parallel edges between the same pair{u,v} in H
share the same closed neighborhood inL(H)(they are adjacent true twins forming a clique inL(H)).
Iteratively splitting a vertex into two adjacent true twins preservesℏ-perfection [16, Properties 4–6
and App. A1]. Reducing each parallel edge class to a single edge yields the underlying simple graph
Hsimp, whose line graphL(Hsimp)isℏ-perfect by Case 1.
Remark 2.2(Direct realization-free lift forL(K2k+1)).One can also verify the odd-set bound
directly on anarbitraryPauli realization {A′
e}of L(K2k+1)without invoking [16, Proposition 1]:
every triangle productCuvw := −iA′
uvA′
vwA′
uw commutes with allA′
e and acts as a scalar sign
σuvw ∈{±1}on each irreducible block, givingA′
uv = +iσ1uvA′
1uA′
1v for2 ≤u < v. Lifting to
H⊗C 2 via γ1 := I⊗X and γv := A′
1v ⊗Y (2 ≤v≤ 2k+ 1) produces2 k+ 1Majorana operators
with iγ1γv = −A′
1v ⊗Z and iγuγv = +σ1uvA′
uv ⊗I, so on˜ρ= ρ⊗|0⟩⟨0|we getM2
uv = Tr(ρA′
uv)2
identically for every edge.
Remark 2.3(Optimal qubit count forL(Kn)).In the even-parity sector of2q+ 2Majorana opera-
tors, the last operatorγ2q+1 is redundant up to parity, soL(K2q+2)admits a realization onq qubits
by mapping{a,b}(a<b≤ 2q) toiγaγb and {a,2q+1}to γa (verified inverify_hbar_clifford.py
for n = 4,5,6,7,8). At q = 2, this reproducesL(K6) = G15, the15non-identity2-qubit Paulis
of [16, App. A2].
Theorem 2.1 yields two immediate corollaries advancing Question A:
Corollary 2.4(Infinite family separating ℏ-perfect from h-perfect graphs).For every integer
k≥ 2, the complete-graph line graphL(K2k+1)(on k(2k+ 1)vertices, realizable on k qubits) is
ℏ-perfect yetnoth-perfect, with exact blossom gap+1/2:
α
(
L(K2k+1)
)
=β
(
L(K2k+1)
)
=k < k+ 1
2 =ϑ
(
L(K2k+1)
)
= max
x∈OH(L(K2k+1))
1Tx.
In particular, L(K5) = P10 (10vertices,2qubits) achieves ϑ/β = 5 /4 = 1 .25, and its r-fold
lexicographic powersL(K5)[r] (N = 10r vertices) areℏ-perfect withϑ/β = (5/4)r = Nlog10(5/4) ≈
N0.09691. Moreover, L(K2k+1)produces non-h-perfect ℏ-perfect graphs of unbounded chromatic
numberχ(L(K2k+1)) = 2k+ 1, embeddingG15 =L(K6)of [16, App. A2] into the familyL(Kn).
5

--- Page 6 ---
Proof. By Theorem 2.1, β(L(K2k+1)) = α(L(K2k+1)) = k. Summing the2 k + 1vertex-star
clique inequalities ∑
e∈δ(u) xe ≤1gives21 Tx≤ 2k+ 1, hence maxx∈OH(L(K2k+1)) 1Tx≤k + 1
2 .
Conversely, setx∗:= 1
2k1 ∈R k(2k+1). Every clique ofL(K2k+1)is either a vertex star (size2k)
or a triangle (size3 ≤2k), so∑
e∈K x∗
e ≤1for every clique K. Every odd holeC2r+1 (r≥ 2) of
L(K2k+1)corresponds to an odd cycle ofK2k+1, so2 ≤r≤k and ∑
e∈C2r+1 x∗
e = 2r+1
2k ≤r (verified
symbolically for allk≥ 2,2 ≤r≤k in Lean 4 Theoremlk_odd_non_hperfect_blossom_gap).
Thus x∗ ∈OH (L(K2k+1))attains1 Tx∗ = k(2k+1)
2k = k + 1
2 > k, proving L(K2k+1)is not h-
perfect. Since L(K2k+1) = srg(k(2k+ 1),4k−2,2k−1,4)has smallest adjacency eigenvalue−2,
Lovász’s formula givesϑ(L(K2k+1)) = k(2k+1)·2
(4k−2)+2 = k+ 1
2 . Because ℏ-perfection is closed under
lexicographic products [16, Property 4] and bothα and ϑ are multiplicative,L(K5)[r] is ℏ-perfect
withϑ/β= (5/4) r.
Corollary 2.5(Line-graph free fermions vs. general claw-free graphs).Every Jordan–Wigner
free-fermion spin model whose frustration graph is a line graph (Chapman–Flammia [3]) is uncon-
ditionally ℏ-perfect, whereas the strictly larger class of claw-free graphs breaksℏ-perfection already
at the7-vertex odd antiholeC7 (α= 2 < 9+4
√
2
7 ≤β (C7)) and at the9-vertex( C7,C9)-free graph
M9b (Theorem 5.1(4)).
Remark 2.6(Relationship to( even-hole,claw)-free graphs).Notice that C7 (as well as everyCm
for m≥ 7and M9b) contains an inducedC4 (e.g., {0,1,3,4}in C7 is2 K2, whose complement in
C7 is C4), and hence doesnotbelong to the( even-hole,claw)-free class of “free fermions behind
the disguise” studied by Elman, Chapman, and Flammia [7]. Whether every(even-hole,claw)-free
graph isℏ-perfect remains an open structural question.
3 Symplectic Sym2 Conservation Law and Infinite Menon
Hadamard FamilyGq
To advance Question B and construct non-line, non-h-perfect Pauli families with larger Lovász-to-
Pauli ratiosϑ(G)/β(G), we exploit the Arf-invariant-0quadratic refinement of the symplectic form
onF 2m
2 .
Fix an integerq≥ 3and set m := q− 1 ≥2, t := 2q−2 = 2m−1. Let Pm = {I,X,Y,Z} ⊗m
be the4 m unsigned m-qubit Pauli strings. ForA,B∈P m, write A·B∈P m for the unsigned
Pauli product,nY(A)for the number ofY factors inA, andχA(B) ∈{+1,−1}for the symplectic
character defined byAB=χ A(B)BA. Let
R:=Y⊗Y⊗I ⊗(m−2) ∈Pm
(
nY(R) = 2, RT =R
)
, J q :=R⊗I∈P q.
Partition Am := {Q∈P m : χR(Q) = −1}into Aeven
m := {Q∈A m : nY(Q) even}and Aodd
m :=
{Q∈A m :nY(Q)odd}, and define theq-qubit Pauli family
Fq :=
(
Aeven
m ⊗{I}
)
∪
(
Aodd
m ⊗{X,Y,Z}
)
,(5)
with frustration graphGq onN=|F q|vertices.
Theorem 3.1(Symplectic Sym2 Conservation Law and Menon Hadamard Family).For every
integerq≥3, lett= 2 q−2 andN= 4 q−1 = 4t2. Then:
1. Exact Sym2 operator identity and pure-state conservation law:WithPsym = 1
2 (I+
SWAPq)denoting the projector ontoSym 2(C2q
),
Psym

 ∑
P∈Fq
P⊗P

Psym =tP sym
(
I−J q ⊗Jq
)
Psym.(6)
Consequently, every pureq-qubit state|ψ⟩∈C 2q
obeys the exact quadratic conservation law
∑
P∈Fq
⟨ψ|P|ψ⟩2 +t⟨ψ|J q|ψ⟩2 =t.(7)
6

--- Page 7 ---
2. Exact Menon Hadamard strongly regular graph:The signed adjacency matrixM =
J− 2A(Gq)satisfies M1= −2t1and M2 = 4t2IN (a regular symmetric Menon Hadamard
matrix [2]), so
Gq = srg
(
4t2,2t 2 +t, t2 +t, t2 +t
)
.
3.Exact independence, Pauli, and Lovász parameters:For everyq≥3,
α(Gq) =β(Gq) =t= 2 q−2, ϑ(G q) = 2t2
t+ 1 , ϑ(Gq)
β(Gq) = 2t
t+ 1 = 2q−1
2q−2 + 1
q→∞
−−−→2.(8)
4. Non-line, non-h-perfect G3 = Clebsch and optimal lexicographic exponent atG4:
At q = 3, G3 ∼= Clebsch = srg(16,10,6,6)is neither a line graph norh-perfect, avoidsC7,
C9, M9b, and every graph withα≥ 3(including M∗
8 ). For everyq≥ 3and r≥ 1, ther-fold
lexicographic powerG[r]
q (N = (4t2)r) satisfiesα(G[r]
q ) = β(G[r]
q ) = tr and ϑ(G[r]
q )/β(G[r]
q ) =(2t
t+1
)r = Nlog4t2 (2t/(t+1)). Across allq≥ 3, this separation exponent achieves its unique global
maximum atq= 4(G 4,N= 64,ϑ/β= 8/5):
log64
(8
5
)
≈0.11301>log 16
(4
3
)
≈0.10376>log 10
(5
4
)
≈0.09691>log 5
(√
5
2
)
≈0.06932,
strictly exceedingG[r]
3 (equal toG[r]
5 ),L(K 5)[r], andC[r]
5 .
Proof. Proof of (1).On( C2m
)⊗2, raising the1-qubit identitiesI⊗2 + X⊗2 + Y⊗2 + Z⊗2 = 2 SWAP1
andI ⊗2 +X⊗2 −Y ⊗2 +Z⊗2 = 4|Φ+
1 ⟩⟨Φ+
1 |to them-th tensor power gives
∑
Q∈Pm
Q⊗Q= 2 mSWAPm,
∑
Q∈Pm
(−1)nY (Q)Q⊗Q= 2 2m|Φ+
m⟩⟨Φ+
m|,
where |Φ+
m⟩= 2−m/2 ∑
x∈{0,1}m |x⟩⊗|x⟩. Conjugating the first tensor factor byR maps Q⊗Q↦→
(RQR) ⊗Q = χR(Q) Q⊗Q . Using SWAPm(R⊗I ) = (I⊗R )SWAPm and1 Q∈Am = 1
2 (1 −χR(Q)),
subtracting yields
∑
Q∈Am
Q⊗Q= 2 m−1(I−R⊗R) SWAP m,
∑
Q∈Am
(−1)nY (Q)Q⊗Q= 2 2m−1(
|Φ+
m⟩⟨Φ+
m|−|Φ R⟩⟨ΦR|
)
,
where |ΦR⟩:= ( R⊗I )|Φ+
m⟩. Writing X⊗2 + Y⊗2 + Z⊗2 = 2 SWAP1 −I ⊗2 and1 Aeven/odd
m
=
1±(−1)nY (Q)
2 1Am, we expand (5):
∑
P∈Fq
P⊗P=

 ∑
Q∈Am
Q⊗Q

⊗SWAP1 +

 ∑
Q∈Am
(−1)nY (Q)Q⊗Q

⊗(I⊗2 −SWAP1)
= 2m−1(I−J q ⊗Jq) SWAPq + 2 2m(
|Φ+
m⟩⟨Φ+
m|−|Φ R⟩⟨ΦR|
)
⊗|Ψ −⟩⟨Ψ−|,
where |Ψ−⟩= 1√
2 (|01⟩−|10⟩)satisfies SWAP1|Ψ−⟩= −|Ψ−⟩. Because R = Y⊗Y⊗I ⊗(m−2) is
real symmetric (RT =R), we have(I⊗R)|Φ +
m⟩= (RT ⊗I)|Φ +
m⟩=|Φ R⟩, and hence
SWAPm|ΦR⟩= (I⊗R)SWAP m|Φ+
m⟩= (I⊗R)|Φ +
m⟩= +|Φ R⟩.
Thus both|Φ+
m⟩⊗|Ψ−⟩and |ΦR⟩⊗|Ψ−⟩lie in the−1eigenspace of SWAPq = SWAPm ⊗SWAP1
and are identically annihilated byPsym = 1
2 (I + SWAPq). Applying Psym(·)Psym gives (6) with
2m−1 =t, and evaluating on|ψ⟩⊗|ψ⟩∈Sym 2(C2q
)yields (7).
Proof of (2).The parity signA↦→(−1)nY (A) is the quadratic refinement ofχonF 2m
2 :
(−1)nY (A·B) = (−1) nY (A)(−1)nY (B)χA(B)∀A,B∈P m (9)
7

--- Page 8 ---
(checked directly form= 1and extended multiplicatively). Summing overQ′∈Pm via U = Q·Q ′
gives the Gauss sum∑
Q′∈Pm(−1)nY (Q′)χQ(Q′) = (−1)nY (Q)2m, and hence for everyU∈P m (using
(−1)nY (R) = +1):
∑
Q′∈Am
(−1)nY (Q′)χU(Q′) = 2 m−1
(
(−1)nY (U) −(−1)nY (U·R)
)
= 2 m−1(−1)nY (U) (
1−χR(U)
)
.(10)
AtU=I, (10) vanishes, so|A even
m |=|A odd
m |= 1
4 ·4 m =t2 andN=|F q|=t 2 + 3t2 = 4t2.
For P = Q⊗σ and P′ = Q′⊗σ ′ in Fq, we have MP,P′ = χP(P′) = χQ(Q′)χσ(σ′), and∑
σ′∈{X,Y,Z}χτ(σ′) = +3ifτ=Iand−1ifτ∈{X,Y,Z}.
• Row sumsM1= −2t1:For P = Q⊗σ∈F q, we haveQ /∈{I,R}and χR(Q) = −1, so∑
Am χQ = 0by character orthogonality and∑
Am(−1)nY (Q′)χQ(Q′) = (−1)nY (Q)2m by (10).
Splitting by parity gives∑
Aevenm χQ = (−1)nY (Q)tand ∑
Aoddm χQ = −(−1)nY (Q)t. IfQ∈A even
m
(σ = I),( M1)P = (+1)(+t) + (+3)(−t) = −2t; if Q∈A odd
m (σ∈{X,Y,Z} ),( M1)P =
(+1)(−t) + (−1)(+t) =−2t. ThusM1=−2t1andG q isk-regular withk= N+2t
2 = 2t2 +t.
• Hadamard orthogonalityM2 = 4t2IN:Clearly( M2)P,P = N = 4t2. For P1 = Q1 ⊗σ1 ̸=
P2 = Q2 ⊗σ2 ∈Fq, letU = Q1 ·Q2 and τ = σ1 ·σ2. Since χR(Q1) = χR(Q2) = −1, we have
χR(U) = +1, and(M 2)P1,P2 = ∑
Aevenm χU +
(∑
{X,Y,Z}χτ
)∑
Aoddm χU.
– If U = I: then Q1 = Q2, forcing σ1 ̸= σ2 ∈ {X,Y,Z}, hence τ∈ {X,Y,Z} and
(M2)P1,P2 =t2 + (−1)t2 = 0.
– If U = R: by (9),( −1)nY (Q2) = −(−1)nY (Q1), so exactly one ofσ1,σ2 is I and the
other is in {X,Y,Z}, forcing τ∈ {X,Y,Z} ; since χR ≡ −1on Am,( M2)P1,P2 =
−t2 + (−1)(−t2) = 0.
– If U /∈{I,R}: then ∑
Am χU = 0by orthogonality and ∑
Am(−1)nY (Q′)χU(Q′) = 0
by (10) (sinceχR(U) = +1), so both half-sums vanish and(M2)P1,P2 = 0.
From A = 1
2 (J−M ), J2 = 4 t2J, JM = MJ = −2tJ, and M2 = 4 t2I, we obtain A2 =
t2I+ (t2 +t)J = (2t2 +t)I+ (t2 +t)A+ (t2 +t)(J−I−A ), provingGq = srg(4t2,2t2 +t,t2 +t,t2 +t)
(SRG equation formalized in Lean 4 Theoremmenon_srg_parameters_identity).
Proof of (3).By (7), convexity ofρ↦→∑
P Tr(ρP)2, and realization independence [16, Propo-
sition 1], we haveβ(Gq) ≤t (Lean 4 Theoremmenon_conservation_implies_beta_le_t). Con-
versely, the commuting subset
Iq :={X⊗I, I⊗X}⊗{I,Z} ⊗(q−3) ⊗{I} ⊆ Aeven
m ⊗{I} ⊆ Fq
has cardinality2 ·2q−3 = 2 q−2 = t and consists of pairwise commuting strings (forming an
independent set inGq), provingt≤α(G q)≤β(G q)≤t, i.e.,α(G q) =β(Gq) =t.
For ϑ(Gq), A = 1
2 (J−M )has eigenvalue k = 2t2 + t on span(1)and eigenvalues ±t on1 ⊥
(since M2 = 4t2I; tracingM gives multiplicity2 t2 + t >0for λA = −t and2 t2 −t− 1 > 0for
λA = +t). Define
B:=J− 2t
t+ 1 A, X:= 1
4t2
(
I+ 1
t+ 1 (J−I−A)
)
.
Then Bii = 1, Bij = 1for i̸∼j , and the eigenvalues ofB are 2t2
t+1 (on1and the −t eigenspace)
and −2t2
t+1 (on the+ t eigenspace), givingϑ(Gq) ≤λmax(B) = 2t2
t+1 . Conversely,X has Tr(X) = 1,
Xij = 0for i∼j , and eigenvalues 2t2
4t2(t+1) > 0(on1),0(on+ t), and 2t
4t2(t+1) > 0(on −t),
so X⪰ 0and ϑ(Gq) ≥ ⟨J,X⟩= 2t2
t+1 . Hence ϑ(Gq) = 2t2
t+1 and ϑ(Gq)/β(Gq) = 2t
t+1 (Lean 4
Theoremmenon_srg_lovasz_theta_formula).
Proof of (4).At q= 3( t= 2), G3 = srg(16,10,6,6)is the unique complement of the Clebsch
graph srg(16,5,0,2)[ 2] (the16 ×16regular Hadamard matrix is verified unconditionally in Lean 4
8

--- Page 9 ---
Table 1: Exact structural parameters and Lovász-to-Pauli separationsϑ(G)/β(G)for the infinite
Edmonds–Majoranaline-graphfamily L(Kn)(Theorem2.1)andtheinfiniteSymplectic Sym2 Menon
Hadamard family Gq (Theorem 3.1), verified in zero-float Python (verify_hbar_clifford.py)
and Lean 4.36.0.
GraphGFamily / ClassN=|V|qSRG(N,k,λ,µ)α=β ϑ(G)ϑ/β
C5 h-perfect (baseline)5 2 (5,2,0,1) 2 √5 √5/2≈1.1180
L(K4)ℏ-perfect (line)6 1 (6,4,2,4) 2 2 1
L(K5) =P10 ℏ-perfect, non-h-perf.10 2 (10,6,3,4) 2 5/2 5/4 = 1.2500
L(K6) =G15 ℏ-perfect (line)15 2 (15,8,4,4) 3 3 1
L(K7)ℏ-perfect, non-h-perf.21 3 (21,10,5,4) 3 7/2 7/6≈1.1667
L(K2k+1)ℏ-perfect, non-h-perf.k(2k+ 1)k(k(2k+ 1),4k−2,2k−1,4)k k+ 1
2 1 +1
2k
G3 = ClebschMenon SRG, non-line, non-h16 3 (16,10,6,6) 2 8/3 4/3≈1.3333
G4 Menon SRG (t= 4, max lex exp)64 4 (64,36,20,20) 4 32/5 8/5 = 1.6000
G5 Menon SRG (t= 8)256 5 (256,136,72,72) 8 128/9 16/9≈1.7778
Gq (q≥3) Menon SRG (t= 2 q−2)4 q−1 q(4t 2,2t2 +t,t2 +t,t2 +t)t 2t2
t+1
2t
t+1 →2
Theorem menon_q3_hadamard_exact). For any vertexv of G3, the complement of its neighborhood
N(v)is the10-vertex Petersen graph P10, which is non-bipartite; henceN(v)cannot be partitioned
into two cliques, soG3 is not a line graph [1]. Moreover,ω(G3) = 5and α(G3) = 2, so every induced
odd hole inG3 has length5(no C2r+1 with r≥ 3can occur since α(C2r+1) = r≥ 3 >2). Thus
x = 1
5 1 ∈R 16 satisfies every clique inequality (≤1) and every odd-hole inequality (5
5 = 1 ≤2),
yet1 Tx = 16
5 = 3.2 > 2 = α(G3), provingG3 is noth-perfect. Exhaustive zero-float inspection
in verify_hbar_clifford.py over all
(16
7
)
=
(16
9
)
= 11,440induced7- and9-vertex subgraphs
confirmsG3 is( C7,C9,M9b)-free, andα(G3) = 2excludes every graph withα≥3(includingM ∗
8 ).
Finally, the sub-multiplicative lexicographic boundβ(G1[G2],w) ≤β
(
G1,(β(G2,w(u)))u
)
estab-
lished in [16, Property 4, Eq. (A14)] holds for all graphsG1,G2, yieldingβ(G1[G2]) ≤β (G1)β(G2)
atw≡1. Sinceα(G q) =β(Gq) =tand bothαandϑare multiplicative under lexicographic prod-
ucts, induction givesα(G[r]
q ) = β(G[r]
q ) = tr and ϑ(G[r]
q )/β(G[r]
q ) = (2t/(t+ 1))r = Nlog4t2 (2t/(t+1)).
Comparing exponents acrossq≥ 3: at q = 5( t= 8), log256(16/9) = 2 ln(4/3)
2 ln 16 = log16(4/3), while
for everyq≥ 6(4 t2 = 22(q−1)), ln(2t/(t+1))
ln(4t2) < ln 2
2(q−1) ln 2= 1
2(q−1) ≤ 1
10 = 0.10 <log 16(4/3). At q= 4
versus q= 3,64 2 = 163 and(8 /5)2 = 64/25 >64/27 = (4/3)3 (27 >25), provingq= 4is the unique
global maximum. The full strict hierarchylog64(8/5) >log 16(4/3) >log 10(5/4) >log 5(
√
5/2)is
certified in exact integers by Lean 4 Theoremlexicographic_exponent_hierarchy.
4 Clifford-Square Self-Duality and 3-Local Cubic Majorana Odd
Antiholes
We now turn to Question C: the algebraic mechanism underlying minimalℏ-imperfect odd antiholes,
starting withC7 and extending toC2k+1.
Definition 4.1(Clifford-Square graph operator S(G)).Given a graph G = (V,E)with Pauli
realization {Av}v∈V (A2
v = I), define for each non-edgee= {u,v}∈E (G)the commuting product
Be := AuAv (a Hermitian involution, since[Au,Av] = 0). TheClifford-Square graph S(G)is the
frustration (anticommutation) graph of{Be}e∈E(G). Equivalently,S(G)is a purely combinatorial
graph operator onE(G): two non-edges e1,e2 ∈E (G)are adjacent in S(G)iff the number of
anticommuting pairs(a,b)∈e 1 ×e2 with{a,b}∈E(G)is odd.
Expanding the square of the uniform HamiltonianH(1) = ∑
v∈V Av cancels every anticommuting
pair (AuAv + AvAu = 0for {u,v}∈E (G)) and doubles every commuting pair, giving theuniversal
Clifford-Square identity:
H(1)2 =|V|I+ 2
∑
e∈E(G)
Be.(11)
9

--- Page 10 ---
By Cauchy–Schwarz on any state|ψ⟩, ⟨ψ|H(1)|ψ⟩2 ≤|V| ∑
v⟨ψ|Av|ψ⟩2 ≤|V|β (G) ≤|V|ϑ (G),
giving the universal spectral bound
λmax


∑
e∈E(G)
Be

 ≤ |V|
2
(
β(G)−1
)
≤ |V|
2
(
ϑ(G)−1
)
.(12)
Theorem 4.2(Clifford-Square Self-Duality ofC7 and 3-Local Cubic Majorana Odd Antiholes).
For every odd integerm= 2k+ 1 ≥5, let{γ0,...,γ m−1}be m Majorana operators realized onk
qubits via Jordan–Wigner (withγm−1 = γ2k = (−i)kγ0 ···γ 2k−1). Define them Hermitian 3-local
cubic Majorana Pauli strings (indices modulom):
Aj :=iγ jγj+1γj+2 (j∈Z m).(13)
Then:
1. Exact odd-antihole realization and Clifford-Square graphC2
m:The operators {Aj}j∈Zm
satisfy A†
j = Aj, A2
j = I, and commute iff cyclic distancedistm(j,ℓ) = 2(isomorphic to
Cm via j↦→2jmodm since gcd(2,m) = 1). Setting Bj := AjAj+2 = −γjγj+1γj+3γj+4
and relabeling ˜Br := B2rmodm (r∈Z m), two operators˜Br, ˜Bs anticommute iffdistm(r,s) ∈
{1,2}, so S(Cm) ∼= C2
m (matching the frustration graph of Fendley’s 2019 3-local spin
chain BFendley
j = XjXj+1Zj+2 [8]; for m∈{ 5,7,9,11,13,15}, exact verification confirms
∏m−1
r=0 ˜Br = +I and ∏m−1
j=0 BFendley
j = −Z⊗m, so both share central sign+I in the odd parity
sectorZ ⊗m =−I).
2.Spectral energy-density bound forHB(m) = ∑m−1
j=0 Bj:For every oddm≥5,
λmax(HB(m))
m ≤ ϑ(Cm)−1
2 = 1
2 sec
(π
m
)
= 1
2 + π2
4m2 +O(m−4) m→∞−−−−→1
2.(14)
3. Exact self-duality and complete spectrum ofC7:At m= 7(3qubits), the correspondence
Ar ↦→˜B5rmod 7 = B3rmod 7 is an exact commutation isomorphismS(C7) ∼= C7 preserving
the centralZ2 invariant ∏6
r=0 Ar = ∏6
r=0 B3rmod 7 = +I. HenceHB = ∑6
j=0 Bj is unitarily
equivalent toH = ∑6
j=0 Aj, forcing the quadratic mapf(λ) = 1
2 (λ2 −7)to permute spec(H).
The exact characteristic polynomial onC8 is
det(λI−H) = (λ 2 −2λ−7) (λ 3 +λ2 −9λ−1) 2,(15)
splitting into the two fixed points1 ±2
√
2 (multiplicity1) and one period-3orbit of f
(multiplicity2). In particular,λ max(H) = 1 + 2
√
2, yielding
β(C7)≥ (1 + 2
√
2)2
7 = 9 + 4
√
2
7 = 2.093836321356... >2 =α( C7).(16)
4. Zero-float exact certificates for five minimalℏ-imperfect odd antiholes:Every
proper induced subgraph ofCm (m = 2k+ 1 ≥7) is an induced subgraph ofPm−1, hence
perfect [12] and ℏ-perfect. Explicit exact Gaussian-integer quantum states in thek-qubit
cubic Majorana realization unconditionally certifyβ(Cm) >2 = α(Cm)—and thus minimal
ℏ-imperfection—for all five odd antiholesm∈{7,9,11,13,15}(Table 2).
Proof. Proof of (1).Since iγaγbγc is a product of three distinct anticommuting Majorana operators,
(iγaγbγc)† = −iγcγbγa = iγaγbγc and( iγaγbγc)2 = −(−1)3I = +I. Two3-element subsets Sj =
{j,j + 1,j + 2}and Sℓ = {ℓ,ℓ + 1,ℓ + 2}of Zm (m≥ 5) overlap in s = |Sj ∩Sℓ|elements:
commuting Sj past Sℓ accumulates sign(−1)3·3−s = (−1)1−s, soAj and Aℓ commute iffs is odd,
i.e., s= 1 ⇐⇒dist m(j,ℓ) = 2. Thus the commuting graph of{Aj}is them-cycle j∼j + 2, so the
frustration graph isCm. For the commuting pairsBj = AjAj+2 = −γjγj+1γj+3γj+4 (supported on
Tj = {j,j + 1,j + 3,j + 4}of size4), two4-subsets anticommute iff|Tj ∩Tℓ|is odd. Direct shift
inspection gives:
10

--- Page 11 ---
• for m≥ 9: |T0 ∩Td|= (2,1,2,1)for d= 1,2,3,4and0for d≥ 5, soBj and Bℓ anticommute
iffdist m(j,ℓ)∈{2,4};
• for m = 7: |T0 ∩Td|= (2,1,3)for d = 1,2,3, so Bj and Bℓ anticommute iffdist7(j,ℓ) ∈
{2,3}≡{2,4}(mod 7);
•form= 5:|T 0 ∩Td|= (3,3)ford= 1,2, givingK 5 =C 2
5 .
Under the bijection˜Br := B2rmodm (gcd(2,m) = 1), {2,4}= 2 ·{1,2}, so ˜Br and ˜Bs anticommute
iff distm(r,s) ∈{1,2}, provingS(Cm) ∼= C2
m. The central product identities∏m−1
r=0 ˜Br = +I and∏m−1
j=0 BFendley
j =−Z ⊗m are checked in zero-float Python form∈{5,7,9,11,13,15}.
Proof of (2).By Lovász [13], ϑ(Cm) = mcos(π/m)
1+cos(π/m) and ϑ(Cm) = m/ϑ(Cm) = 1 + sec(π/m)for
oddm. Substituting into (12) yields (14).
Proof of (3).At m= 7, the mapϕ(r) = 5rmod 7sends {1,2}mod7onto {5,3}≡{ 2,3}mod
7, giving a graph isomorphismC2
7 →C7 (Lean 4 Theorem c7bar_self_duality_bijection).
Composing with ˜Br = B2rmod 7 gives ˜B5rmod 7 = B10rmod 7 = B3rmod 7. Direct check in
verify_hbar_clifford.py confirms thatAr ↔B3rmod 7 is an exact commutation isomorphism
and ∏6
r=0 Ar = ∏6
r=0 B3rmod 7 = +I on C8. Hence {Ar}and {B3rmod 7}generate isomorphic
irreducible representations of the same finite Clifford–Pauli algebra and are unitarily equivalent:
∃U∈U (8)with UArU† = B3rmod 7 for all r∈Z 7. Therefore HB = UHU† is isospectral to
H, and by(11), HB = 1
2 (H2 −7I) = f(H)commutes with H, so f(λ) = 1
2 (λ2 −7)permutes
spec(H). Evaluating det(λI8 −H )exactly over Q(i)at the nine integers λ∈ {−4,..., 4}in
verify_hbar_clifford.py uniquely determines the monic degree-8characteristic polynomial(15),
whose largest root is the positive fixed point1+2
√
2 (Lean 4 Theoremszsqrt2_c7bar_fixed_point
and zsqrt2_c7bar_beta_gt_two). Applying Cauchy–Schwarz to the unique top eigenvector|ψ+⟩
yields (16).
Proof of (4).Every proper induced subgraph of Cm is an induced subgraph ofPm−1, the
complement of a bipartite (hence perfect) graph, so by Lovász’s Perfect Graph Theorem [12] it
is perfect and thusℏ-perfect [16, Theorem 4]. Form∈{ 7,9,11,13,15}, exact Gaussian-integer
vectors |ψm⟩ ∈(Z + iZ)2k
(stored in data/odd_antihole_witnesses.json and audited with
zero floating-point operations inverify_hbar_clifford.py; the m = 7witness is additionally
proved kernel-internally in Lean 4 Theoremc7bar_integer_quantum_witness_gt_two) certify
β(Cm)>2 =α( Cm)(Table 2).
Remark 4.3(Finite-size excess and witness optimality).By (14), λmax(HB(m))/m≤ 1
2 + π2
4m2 +
O(m−4), while exploratory matrix-product-state trials heuristically suggest the thermodynamic
energy density approachese∞ = 1 /2, making any violationβ(Cm) > 2at large m a delicate
O(1/m2)finite-size excess (bounded above bysec(π/15) −1 ≈0.0223at m= 15). Note that the
exact rational witnesses in Table 2 are certified lower bounds onβ(Cm)rather than claimed global
optima (in particular, them= 11witness2 .0035is suboptimal relative to the smooth trend, yet
still strictly certifiesβ(C11)>2). Extending the proof to all oddm≥17is Open Problem 7.2.
5 Exact Q(
√
2)Anatomy and Zero-Numerics Minimality of M∗
8
(GCrdrk), plus Claw-FreeM9b
Numerical moment-hierarchy tables in [16] identifiedC7-free ℏ-imperfect graphs on8and9vertices,
notably the8-vertex graph G8 (which we denoteM∗
8 , graph6GCrdrk,15edges) and the9-vertex
claw-free graphM9b (graph6 HQzˆfv],25edges). We establish the exact Q(
√
2)spectral anatomy
and a **zero-numerics proof of minimality** forM∗
8 , construct its10-vertex unweighted false-twin
blow-upM ∗
10, and certifyM9b in exact integer arithmetic, advancing Question D.
11

--- Page 12 ---
Figure 2:(a)Explicit3-qubit purely real Pauli realization of the8-vertex minimally ℏ-imperfect
graph M∗
8 (GCrdrk,15edges), displaying its3-clique cover {0,3,6}⊔{1,4}⊔{2,5,7}(solid blue,
proving unweightedα= β = ϑ= χ= 3) and the two weight-2vertices6(YIY) and7( XYY) of its
violating facetw∗= (1,1,1,1,1,1,2,2).(b)Relative quantum excess( β(G,w)/α(G,w) −1)in
percent across certified forbidden subgraphs and twin blow-ups onn≤ 10vertices, highlighting the
unweighted-vs.-weighted jump ofM∗
8 (0.000% →+1.494%), its false-twin descendantsMtwin
9 and
M∗
10, and the claw-free non-antihole obstructionM9b (+1.387%certified).
Theorem 5.1(Exact Q(
√
2)Anatomy and Zero-Numerics Minimality ofM∗
8 , plus Claw-FreeM9b).
Consider the8-vertex,15-edge graph M∗
8 (GCrdrk) realized on3qubits by the purely real Hermitian
Pauli strings (Figure 2(a)):
(A0,...,A 7) = (XII, IXI, IIX, ZII, ZZI, ZZZ, YIY, XYY).
Then:
1. C7-freeness, exact unweighted equality, and zero-numerics minimality:M∗
8 is
C7-free and partitioned into the three cliques{0,3,6}⊔{1,4}⊔{2,5,7}, while{0,1,2}is an
independent set, so
α(M∗
8 ) =β(M ∗
8 ,1) =ϑ(M ∗
8 ) = χ(M∗
8 ) = 3.
Moreover, every proper induced subgraphM∗
8 −v (v∈{ 0,..., 7}) is unconditionallyℏ-perfect—
proved analytically without numerical moment hierarchies via cliques,C5 odd holes, and the
two explicit6-vertex line graphsM∗
8 [{1,2,4,5,6,7}] ∼= L(H1)and M∗
8 [{0,1,3,4,6,7}] ∼= L(H2)
(Theorem 2.1).
2. Exact Q(
√
2)facet violation on w∗= (1,1,1,1,1,1,2,2):Exhaustive enumeration over
all2 8 = 256subsets gives α(M∗
8 ,w∗) = 3. Setting κ:=
√
1 +
√
2 and forming the purely real
3-qubit Hamiltonian
H(M∗
8 ) := (−A 0 +A2 +A3 +A5) +κ(−A 1 +A4 + 2A6 −2A7),(17)
the exact symbolic determinant satisfiesdet
(
H(M∗
8 )2 −(28 + 20
√
2)I8
)
= 0(rank6, nullity2).
Selecting an eigenvector|ψ⟩of H(M∗
8 )itself with eigenvalue ±
√
28 + 20
√
2 and applying
weighted Cauchy–Schwarz yields the exact closed-form violation
β(M∗
8 ,w∗)≥ 28 + 20
√
2
10 + 6
√
2 = 10 + 8
√
2
7 = 3.044815499854... >3 =α(M ∗
8 ,w∗).(18)
12

--- Page 13 ---
Moreover, the compact purely real integer vectorv = (11 ,4,−3,−4,−1,−4,−3,6)T ∈Z 8
(∥v∥2
2 = 224) unconditionally certifies β(M∗
8 ,w∗) ≥ 151712
50176 = 3 .023596 ... > 3(and v′ =
(14,6,−3,−5,−1,−6,−3,8)T certifies 429696
141376 = 3.039384 ... > 3). Thus M∗
8 is a C7-free,
minimallyℏ-imperfect8-vertex graph satisfying unweightedβ(M ∗
8 ,1) =α(M ∗
8 ).
3. False-twin blow-up converting weighted violation to unweighted10-vertexM∗
10:
Adding a non-adjacent false-twin copy6′of vertex6yields the9-vertex graph Mtwin
9 (20edges)
with identical violation10+8
√
2
7 >3on weight(1 ,..., 1,2)(weight2only on vertex7); adding
non-adjacent false-twin copies6′,7′ of both vertices6and7(keeping6 ′∼7′,6 ′∼7,6 ∼7′)
produces the10-vertex graph M∗
10 (26edges) with exhaustive unweighted α(M∗
10) = 3and
exact unweighted violationβ(M∗
10,1)≥ 10+8
√
2
7 >3.
4. Claw-free,( C7,C9)-free9-vertex obstruction M9b (HQzˆfv]):The9-vertex,25-edge
graphM9b realized on3qubits by
(XII, IXI, ZII, IZI, YZX, ZYZ, YYY, YYX, ZYY)
satisfies α(M9b) = 2(hence is claw-free), isC7-free (all36induced7-subgraphs) and C9-free
(25 ̸= 27edges), and admits an explicit Gaussian-integer state unconditionally certifying
β(M9b) ≥5087724
2509056 = 2.027744 ...> 2 = α(M9b). Thus odd antiholes do not exhaustℏ-imperfect
graphs even within the claw-free,α= 2subclass.
Proof. Combinatorial assertions forM∗
8 and M9b (edge counts,3-clique cover {0,3,6}⊔{1,4}⊔
{2,5,7}, C7-freeness, exhaustive subset checks forα(M∗
8 ,w∗) = 3over2 8 subsets andα(M9b) = 2
over2 9 subsets) and both compact integer quantum-state certificates (vfor M∗
8 and ψ9b for M9b) are
verified in zero-float Python (verify_hbar_clifford.py) and kernel-internally in Lean 4.36.0 (The-
oremsm8_star_pauli_edge_count_exactthroughm9b_integer_quantum_witness_gt_two).
Zero-numerics minimality ofM∗
8 .For each v∈{ 0,..., 7}, letPv ⊆[0,1]7 be the polytope cut
out by the maximal cliques ofM∗
8 −v, its inducedC5 odd holes, and—forv∈{ 0,3}—the uniform
6-vertex inequality∑
u∈S1 xu ≤2on S1 = {1,2,4,5,6,7}, or—forv∈{ 2,5}—∑
u∈S2 xu ≤2on S2 =
{0,1,3,4,6,7}. Exact zero-float Motzkin–Burger vertex enumeration inverify_hbar_clifford.py
confirms that every extreme point ofPv is integral{0,1}7 (matching the exact independent-set
counts21 ,19,18,18,19,21,23,23for v = 0,..., 7), so Pv = STAB(M∗
8 −v)for all8subgraphs!
Every clique andC5 inequality holds onBETA(M∗
8 −v)by [16, Theorem 4]. Meanwhile,M∗
8 [S1]
and M∗
8 [S2]are exact line graphsL(H1)and L(H2)of the5-vertex,6-edge simple graphs H1 =
{(0,1),(2,3),(0,4),(1,2),(3,4),(1,3)}and H2 = {(0,1),(2,3),(0,4),(1,2),(1,4),(3,4)}(verified
kernel-internally in Lean 4 Theoremm8_star_6v_facets_are_line_graphs), both withα = 2;
hence by Theorem 2.1 both6-vertex inequalities hold unconditionally onBETA(M∗
8 −v). Thus
BETA(M∗
8 −v) ⊆Pv = STAB(M∗
8 −v)for all v∈{ 0,..., 7}, provingM∗
8 is minimallyℏ-imperfect
with zero numerical tolerances.
Exact Q(
√
2)ratio (18).Every Ai has an even number of Y factors, so H(M∗
8 ) ∈R 8×8
is real symmetric. In exact symbolic arithmetic over Q(
√
2,κ)( verify_hbar_clifford.py),
det
(
H(M∗
8 )2 −(28+20
√
2)I8
)
= 0with rank6(nullity2). Because H(M∗
8 )is real symmetric and the
2-dimensional subspaceW := ker
(
H(M∗
8 )2−(28+20
√
2)I8
)
is nonzero andH(M∗
8 )-invariant,H(M∗
8 )
restricts to a symmetric operator onW whose eigenvalues lie in{+
√
28 + 20
√
2,−
√
28 + 20
√
2}.
Choosing a unit eigenvector|ψ⟩∈W of H(M∗
8 )itself gives ⟨ψ|H(M∗
8 )|ψ⟩2 = 28 + 20
√
2. Weighted
Cauchy–Schwarz with∑7
i=0 c2
i/w∗
i = 4 + 6(1 +
√
2) = 10 + 6
√
2then yields
β(M∗
8 ,w∗)≥ 28 + 20
√
2
10 + 6
√
2 = (28 + 20
√
2)(10−6
√
2)
100−72 = 10 + 8
√
2
7 >3
(formalized in Lean 4 Theoremm8_star_exact_zsqrt2_ratio).
Parts (3)–(4).By [ 16, Property 6 / App. A1] (copying a vertex into a non-adjacent false
twin), duplicating vertexu into a non-adjacent copyu′ with identical open neighborhood con-
verts w∗
u = 2into two unit weights(1 ,1)while preserving both α and the Pauli realization
13

--- Page 14 ---
Table 2: Exact zero-float quantum-state certificates and algebraic closed forms for cer-
tified ℏ-imperfect graphs and twin blow-ups (Theorems 4.2 and 5.1), cross-verified by
verify_hbar_clifford.pyand Lean 4.36.0.
GraphG(|V|,|E|,q)w α(G,w)Exact / Certified Lower Bound onβ(G,w)Excess Lean 4 Cert
C7 (7,14,3)12 9+4
√
2
7 = 2.093836...( 297052
3782 = 2.0789)+4.692%Thms. 1, 2, 10–13
M∗
8 (GCrdrk)(8,15,3)13 = 3(3-clique cover, unweighted exact)0.000%Thms. 14–16, 22
M∗
8 (GCrdrk)(8,15,3)w ∗ 3 10+8
√
2
7 = 3.044815...( 151712
2242 = 3.0236)+1.494%Thms. 3, 17, 18
M∗
10 (false twins)(10,26,3)13 10+8
√
2
7 = 3.044815...( 429696
3762 = 3.0394)+1.494%Python Cert 4
M9b (HQzˆfv])(9,25,3)12 5087724
2509056 = 2.027744...( 321714
3992 = 2.0208)+1.387%Thms. 19, 20
C9 (9,27,4)12 3305802606
1606807225 = 2.057373...+2.869%Python Cert 3
C11 (11,44,5)12 16267314900
8119451664 = 2.003499...+0.175%Python Cert 3
C13 (13,65,6)12 16335568668
8078054884 = 2.022215...+1.111%Python Cert 3
C15 (15,90,7)12 51822093724
25668525796 = 2.018896...+0.945%Python Cert 3
(assigning the commuting copyA′
u = Au gives ⟨Au⟩2 + ⟨A′
u⟩2 = 2 ⟨Au⟩2). Exhaustive enumer-
ation over all2 10 = 1024subsets of M∗
10 confirms α(M∗
10,1) = 3. For M9b, the realization
(XII,IXI,ZII,IZI,YZX,ZYZ,YYY,YYX,ZYY )has25edges, α= 2, is(C7,C9)-free, and sat-
isfies β(M9b) ≥5087724
2509056 = 2.027744 ...> 2(Lean 4 Theorems m9b_alpha_eq_two_and_c7bar_free
andm9b_integer_quantum_witness_gt_two).
Remark 5.2(Non-minimal8-vertex extensions and minimality scope for M9b).Unweighted
equality β(G,1) = α(G)together with ℏ-imperfection is not unique toM∗
8 at8vertices: for
instance, the non-minimal8-vertex extensionC7 + v obtained by joiningv to {2,3,4,5,6}⊂V (C7)
has independent set{0,1,v}and3-clique cover {0,2,4}⊔{1,3,5}⊔{6,v}, henceα= β = ϑ= χ= 3
unweighted while containingC7. Likewise, while Theorem 5.1(1) proves the minimality ofM∗
8
completely without numerics, the minimality ofM9b among9-vertex graphs is inherited from the
numerical8-vertex enumeration of [16] (whose4non-perfect8-vertex induced subgraphsM 9b −v,
v∈{ 0,1,7,8}, each carry a single unweighted full-support facet∑7
i=0 xi ≤2not settled analytically
here).
6 Formal Verification and Reproducibility Architecture
Every computational and finite algebraic claim in this paper is backed by two indepen-
dent, publicly reproducible verification layers in https://github.com/lluiseriksson/
hbar-perfect-edmonds-clifford:
1. AST-pure zero-float exact Python certifier (python/verify_hbar_clifford.py +
python/test_hbar_clifford.py):Enforces an internal Python AST self-audit confirming
0floating-point literals,0 float() calls, and0floating-point library imports (numpy, scipy,
math, sympy). All computations execute strictly overZ, Q (fractions.Fraction), Gaussian
integers/rationalsQ(i), and the exact quartic number fieldQ(
√
2,
√
1 +
√
2), covering:L(K4)–
L(K8); G3,G4,G5 (plus all11,440induced7- and9-subgraphs of G3); theB3rmod 7 self-duality,
exact8 ×8characteristic polynomial ofH(C7), and integer witnesses forC7–C15; exact quartic
determinant and zero-float Motzkin–Burger minimality proof forM∗
8 ; and exact witnesses
for M∗
10 and M9b. Running python python/verify_hbar_clifford.py and pytest -q
reproduces all five certificates in<1s with canonical hash
master_sha256 = a8d6749b02f4cb896a2f8078727b21b57b96a826d75fc0a87f8939dffcfc3579
2. Standalone zero-Mathlib Lean 4.36.0 formalization (lean/HbarPerfectCore.lean):
Contains22public theorems covering: (i) exact Z[
√
2]identities for C7 and M∗
8 (Theo-
rems 1–3), (ii) the Edmonds–Majorana discrete blossom bound and all-k non-h-perfection
14

--- Page 15 ---
inequality for L(K2k+1)(Theorems 4–5), (iii) the all- t Menon SRG parameter identity,
Lovász-theta formula, conservation bound, and exact integer lexicographic exponent hier-
archy log64(8/5) >log 16(4/3) >log 10(5/4) >log 5(
√
5/2)(Theorems 6–9), (iv) complete
end-to-end 3-qubit Pauli algebra, exhaustive subset checks,C7-freeness, and integer quantum-
state witnesses for C7, M∗
8 , and M9b (Theorems 10–20), (v) the exact16 ×16regular
symmetric Hadamard matrix identity forG3 = Clebsch (Theorem 21), and (vi) the exact
line-graph isomorphismsM∗
8 [{1,2,4,5,6,7}] ∼= L(H1)and M∗
8 [{0,1,3,4,6,7}] ∼= L(H2)(The-
orem 22). Compiled in GitHub Actions CI (Run #46707121935, commit f80c13f) with
lean -DwarningAsError=true and automated#print axioms auditing:22 /22theorems
verified with0 sorry,0warnings,0 Classical.choice, and0 Lean.ofReduceBool
(full audit log indata/lean_axioms_audit.txt).
Transparent scope boundary.Continuous linear-algebraic steps (operator-norm contraction
∥M∥op ≤1, spectral theorem for real skew-symmetric matrices, Edmonds’ matching polytope theo-
rem [6], Lovász’s SDP sandwich [13], and realization independence [16, Proposition 1]) are proved an-
alytically in Sections 2–5; the Lean 4.36.0 file formalizes the discrete algebraic, polyhedral, character-
theoretic, line-graph, and 3-qubit Pauli quantum-witness core, whileverify_hbar_clifford.py
certifies the exact symbolic determinants, Motzkin–Burger vertex enumerations,11,440-subgraph
checks, higher-qubit Menon families, and4–7qubit odd-antihole witnesses.
7 Open Problems for the Community
Our structural theorems expose three concrete open problems at the boundary ofℏ-perfection,
spin-chain physics, and strongly regular graphs:
Open Problem 7.1(Co-leaf preservation and the11-vertex graphG7).Does adjoining aco-leaf
(a vertex adjacent to all vertices except a single non-neighbor, conjectured as Property 7 in [16,
Sec. V]) preserveℏ-perfection? An affirmative proof would settle theℏ-perfection of the11-vertex
candidate G7 highlighted in [16]. Note that simple one-parameter state-reweighting inequalities fail
to close the gap, suggesting a genuinely non-commutative operator inequality is needed.
Open Problem 7.2(All odd antiholesC2k+1 (k≥ 8)).Theorem 4.2 proves minimalℏ-imperfection
for C7,C9,C11,C13,C15 and connectsβ(Cm) >2to the Clifford-Square Hamiltonian HB(m)on
C2
m. Prove analytically thatβ(Cm) > 2(for example, via λmax(HB(m)) > m/2, perhaps using
Fendley’s transfer-matrix polynomial [8]) for every oddm≥ 17, which would establish an infinite
family of minimal forbidden subgraphs.
Open Problem 7.3(Weightedℏ-perfection ofGq,( even-hole,claw)-free graphs, and theχ(G) ≤3
conjecture).Theorem 3.1 proves unweighted α(Gq) = β(Gq) = 2 q−2 for all q≥ 3and shows
G3 = Clebsch is neither a line graph norh-perfect while avoiding C7,C9,M9b, and all α≥ 3
graphs. Is G3 = Clebsch (or Gq) fullyweighted ℏ-perfect? Independently, settle whether every
(even-hole,claw)-free graph [7] isℏ-perfect, and resolve the conjecture of [16] that every3-colorable
graph (χ(G) ≤3) is ℏ-perfect (which survived all exploratory tests on Petersen facets, Tietze,
Andrásfai, and Cartesian products, as well as triangle-freeχ= 4graphs such as Grötzsch, Chvátal,
and Clebsch).
AI Disclosure and Licensing.This research was conducted by Lluis Eriksson using Google
Antigravity as an AI research assistant for cross-domain synthesis, adversarial falsification, exact
Python and Lean 4.36.0 proof engineering, and manuscript drafting. All mathematical statements,
proofs, and verification artifacts have been audited for complete reproducibility. The manuscript
is released underCC-BY-4.0; all companion Python and Lean 4.36.0 code is released under the
MIT Licenseathttps://github.com/lluiseriksson/hbar-perfect-edmonds-clifford.
15

--- Page 16 ---
References
[1] Lowell W. Beineke. Characterizations of derived graphs.Journal of Combinatorial Theory,
9(2):129–135, 1970.
[2] Andries E. Brouwer and Hendrik Van Maldeghem.Strongly Regular Graphs, volume 182 of
Encyclopedia of Mathematics and its Applications. Cambridge University Press, 2022.
[3] Adrian Chapman and Steven T. Flammia. Characterization of solvable spin models via graph
invariants.Quantum, 4:278, 2020.
[4] Maria Chudnovsky, Neil Robertson, Paul Seymour, and Robin Thomas. The strong perfect
graph theorem.Annals of Mathematics, 164(1):51–229, 2006.
[5] Carlos de Gois, Kiara Hansenne, and Otfried Gühne. Uncertainty relations from graph theory.
Physical Review A, 107(6):062211, 2023.
[6] Jack Edmonds. Maximum matching and a polyhedron with 0,1-vertices.Journal of Research
of the National Bureau of Standards, Section B, 69:125–130, 1965.
[7] Samuel J. Elman, Adrian Chapman, and Steven T. Flammia. Free fermions behind the disguise.
Communications in Mathematical Physics, 388(2):969–1003, 2021.
[8] Paul Fendley. Free fermions in disguise.Journal of Physics A: Mathematical and Theoretical,
52(33):335002, 2019.
[9] Jean Fonlupt and Jean-Pierre Uhry. Transformations which preserve perfectness andh-
perfectness of graphs.Annals of Discrete Mathematics, 16:83–95, 1982.
[10] Martin Grötschel, László Lovász, and Alexander Schrijver.Geometric Algorithms and Combi-
natorial Optimization. Springer-Verlag, Berlin, 1988.
[11] Matthew B. Hastings and Ryan O’Donnell. Optimizing strongly interacting fermionic Hamilto-
nians. InProceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing
(STOC 2022), pages 776–789, 2022.
[12] László Lovász. Normal hypergraphs and the perfect graph conjecture.Discrete Mathematics,
2(3):253–267, 1972.
[13] László Lovász. On the Shannon capacity of a graph.IEEE Transactions on Information
Theory, 25(1):1–7, 1979.
[14] Najiba Sbihi and Jean-Pierre Uhry. A class of h-perfect graphs.Discrete Mathematics,
51(2):191–205, 1984.
[15] Zhen-Peng Xu, René Schwonnek, and Andreas Winter. Bounding the joint numerical range of
Pauli strings by graph parameters.PRX Quantum, 5(2):020318, 2024. arXiv:2308.00753.
[16] Zhen-Peng Xu, Jie Wang, Qi Ye, Gereon Koßmann, René Schwonnek, and Andreas Winter.
Simultaneous variances of Pauli strings, weighted independence numbers, and a new kind of
perfection of graphs, 2025. Dated 14 November 2025.
16
