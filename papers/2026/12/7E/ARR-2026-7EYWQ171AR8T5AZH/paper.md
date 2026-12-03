# Universal All-SU(N) 2-Weingarten Skew-Hermitian Cancellation, Z_N N-ality 3-Block Witten-Schrodinger Spectral Gaps, and Four-Dimensional Lattice Yang-Mills Applications

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-7EYWQ171AR8T5AZH v1  
**Date:** 2026-12-03

## Abstract

We establish a universal representation-theoretic 3-block Witten-Schrodinger spectral-gap framework for arbitrary single-link Gibbs measures d mu_C(U) = Z(C)^(-1) exp(2 Re Tr(U C)) dU on (SU(N), <.,.>_HS), valid simultaneously for every N >= 3 and every complex staple matrix C. First, we prove a multiplicity-1 Peter-Weyl multiplication norm lemma on any compact group G, bounding |<u_1, Tr(C^dag rho^F) u_2>| by sqrt(min(d_1, d_2)/max(d_1, d_2)) ||C||_HS ||u_1||_2 ||u_2||_2. Second, we prove a universal 2-Weingarten skew-Hermitian cancellation identity for N = 3 and all N >= 5 (beta_12(N)^2 <= 2(2N^2-1)/(N(N^2-1)) ||C_V||_HS^2 and ||V f||_2^2 <= 2(3N^2-2)/(N(N^2-1)) ||C_V||_HS^2), together with the exact SU(4) self-conjugate Lambda^2(4) determinant-channel bound (53/40 and 73/40). Third, decomposing 1^perp = H_1 + H_2 + H_{>=3}, we prove exact Z_N N-ality selection rules and the exact universal L >= 3 Casimir floor inf C_2 = 32/3 (N=3), 39/4 (N=4), 64/5 (N=5), and 3(N+1)(N-3)/N (N >= 6). On SU(3), H_2 = V_8 + (V_6 + V_{6bar}) is purely bipartite under V_1 with Casimir-split floor d_22(c_V) = (19 - sqrt(1 + 27 c_V^2/2))/3 and beta_23^2 <= (31 + sqrt(385))/30 c_V^2, while for N = 4 and all N >= 6 both Pi_{H_1} V_1 Pi_{H_1} = 0 and Pi_{H_2} V_1 Pi_{H_2} = 0 identically. At strong fields V_max = (17/20) C_2(L=2), the 3-block gap amplifies 2-block Courant-Fischer by 1.70x-7.86x across SU(4)-SU(10), remains positive past 2-block collapse on 4D Z^4 and D_4 SU(3) Wilson, and lifts the 4D D_4 SU(3) Symanzik square-plaquette V_24 uniqueness frontier to beta = 1577/10000 (1.962x BE). Verified by a zero-float Sylvester-certified mpmath.iv script and a zero-axiom Lean 4.36.0 kernel.

---

UNIVERSAL ALL-SU(N) 2-WEINGARTEN SKEW-HERMITIAN
CANCELLATION, ZN N-ALITY 3-BLOCK WITTEN–SCHRÖDINGER
SPECTRAL GAPS, AND FOUR-DIMENSIONAL LATTICE YANG–MILLS
APPLICATIONS
LLUIS ERIKSSON
Abstract. We establish a universal representation-theoretic 3-block Witten–Schrödinger spectral-
gap framework for arbitrary single-link Gibbs measures dµC(U) = Z(C)−1e2 Re Tr(UC) dU on SU(N)
equipped with the Hilbert–Schmidt metric, valid simultaneously for every N ≥3 and every com-
plex staple matrix C ∈CN×N. First, we prove a multiplicity-1 Peter–Weyl multiplication norm
lemma on any compact group G, bounding |⟨u1, Tr(C†ρF )u2⟩| by
√
min(d1, d2)/ max(d1, d2) times
∥C∥HS∥u1∥2∥u2∥2. Second, we prove a universal 2-Weingarten skew-Hermitian cancellation iden-
tity for N = 3 and all N ≥5 showing that both skew-Hermitian invariants k = | Tr K|2 and
u = ∥K∥2
HS vanish identically in ∥Y1∥2
2 + Var(Y2), yielding β12(N)2 ≤
2(2N2−1)
N(N2−1) ∥CV ∥2
HS and
∥V f∥2
2 ≤2(3N2−2)
N(N2−1) ∥CV ∥2
HS, together with the exact SU(4) self-conjugate Λ24 determinant-channel
bound β12(4)2 ≤53
40∥CV ∥2
HS and ∥V f∥2
2 ≤73
40∥CV ∥2
HS. Third, decomposing 1⊥= H1 ⊕H2 ⊕H≥3
by fundamental-box level, we prove exact ZN N-ality selection rules and the exact universal
L ≥3 Casimir floor infR∈H≥3 C2(R) equal to 32/3 (N = 3), 39/4 (N = 4), 64/5 (N = 5),
and 3(N + 1)(N −3)/N (N ≥6). On SU(3), H2 = V8 ⊕(V6 ⊕V¯6) is purely bipartite under V1 with
Casimir-split floor d22(cV ) = 1
3(19 −(1 + 27
2 c2
V )1/2) and β2
23 ≤31+
√
385
30
c2
V , while for N = 4 and all
N ≥6 both ΠH1V1ΠH1 = 0 and ΠH2V1ΠH2 = 0 identically. At strong fields Vmax = 17
20C2(L = 2),
the 3-block Schur-complement gap amplifies 2-block Courant–Fischer by 1.70×–7.86× across SU(4)–
SU(10) and stays strictly positive across regimes where 2-block collapses (including 4D Z4 SU(3)
Wilson at β = 3/4 and 4D D4 Wilson at β = 11/20), while lifting the 4D D4 SU(3) Symanzik
square-plaquette V24 uniqueness frontier from β = 14647/100000 (1.823× BE) to β = 1577/10000
(1.962× BE). All 24 table rows and 5 algebraic theorems are verified by a zero-float Sylvester-
certified mpmath.iv script and a zero-axiom Lean 4.36.0 kernel.
1. Introduction and Metric Conventions
Uniform positive lower bounds on the spectral gap λ1(µC) of single-link conditional lattice Yang–
Mills measures
dµC(U) :=
1
Z(C)eH1(U) dU,
H1(U) := 2 Re Tr(UC) = Tr(UC) + Tr(U †C†),
(1)
on (SU(N), ⟨·, ·⟩HS) (where C ∈CN×N is an arbitrary complex staple matrix, s := ∥C∥HS, and dU is
normalized Haar measure) form the analytic core of constructive Dobrushin–Shlosman uniqueness
proofs at fixed lattice spacing a = 1 [3, 4, 10, 5, 6]. Equip su(N) = {X ∈CN×N : X† = −X, Tr X =
0} with the bi-invariant Hilbert–Schmidt inner product ⟨X, Y ⟩HS := Tr(X†Y ). In this normalization
[1], the Ricci curvature is RicSU(N) = N/2, and for any irreducible representation R of SU(N) with
partition λ = (λ1 ≥· · · ≥λN−1 ≥λN = 0) (k = P
i λi) and Dynkin labels mj := λj −λj+1 ∈Z≥0
(1 ≤j ≤N −1), the Laplace–Beltrami operator −∆HS acts on the Peter–Weyl isotypic subspace
Date: December 3, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-7EYWQ171AR8T5AZH v1  [Mathematical Physics]  3 Dec 2026


2
LLUIS ERIKSSON
VR := span{ρR
ab} ⊂L2(SU(N)) as scalar multiplication by the quadratic Casimir
C2(λ) =
N
X
i=1
λi(λi +N +1−2i)−k2
N =
N−1
X
i,j=1
min(i, j)(N −max(i, j))
N
mimj +
N−1
X
j=1
j(N −j) mj. (2)
In particular, the fundamental representation N (m = e1) satisfies −∆HSUab = N2−1
N
Uab. Conju-
gating the Dirichlet generator −LµC = −∆HS −∇H1 · ∇on L2(µC) by eH1/2 produces the Witten
Schrödinger operator on L2(SU(N), dU):
LSch = −∆HS+V1+ 1
4∥∇H1∥2
HS ≥−∆HS+V1,
V1 := 1
2∆HSH1 = −N2 −1
2N
H1 = 2 Re Tr(UCV ),
(3)
where CV := −N2−1
2N C has Hilbert–Schmidt norm cV := ∥CV ∥HS = N2−1
2N s and lower potential
ceiling Vmax := supU∈SU(N)(−V1(U)) ≤N2−1
√
N s (by | Tr(UC)| ≤∥C∥1 ≤
√
N∥C∥HS).
Standard single-link gap bounds degrade rapidly as s grows: Bakry–Émery (Ric −Hess H1 ≥
N
2 −2s) breaks down at s = N/4; Holley–Stroock [8] decays exponentially as N2−1
N
e−4
√
Ns; and the
2-block Courant–Fischer decomposition 1⊥= H1 ⊕H≥2 [6] hits a hard wall once Vmax = C2(L = 2)
(e.g., Vmax = 6 on SU(3), killing 2-block bounds completely at β = 3/4 for 4D Z4 Wilson and
β = 1/2 for 4D D4 Wilson). In this paper, we push the Witten–Schrödinger decomposition one full
Peter–Weyl level deeper—to 1⊥= H1 ⊕H2 ⊕H≥3—using three exact representation-theoretic tools
that work simultaneously across all SU(N) (N ≥3) and all staple matrices C. All results apply
strictly at fixed unit lattice spacing a = 1; no claim of continuum a →0 mass-gap reconstruction
is made.
2. Universal Multiplicity-1 Peter–Weyl Norm and All-SU(N) 2-Weingarten
Cancellation
Lemma 2.1 (Universal Multiplicity-1 Peter–Weyl Multiplication Norm). Let G be a compact topo-
logical group with normalized Haar measure dU, let F be a finite-dimensional unitary representa-
tion of G, and let R1, R2 ∈bG be irreducible unitary representations of dimensions d1, d2. For any
C ∈End(F), let φC(U) := Tr(C†ρF (U)), and let VR := span{ρR
ab} ⊂L2(G).
(1) If mult(R1 ⊂F ⊗R2) = 0, then ⟨u1, φCu2⟩L2(G) = 0 for all u1 ∈VR1 and u2 ∈VR2.
(2) If mult(R1 ⊂F ⊗R2) = 1, then for every u1 ∈VR1 and u2 ∈VR2,
⟨u1, φCu2⟩L2(G)
 ≤
s
min(d1, d2)
max(d1, d2) ∥C∥HS ∥u1∥2 ∥u2∥2.
(4)
Proof. Write ur(U) = √dr Tr(A†
rρRr(U)) with ∥Ar∥HS = ∥ur∥2 (r = 1, 2). Then φC(U)u2(U) =
√d2 Tr((C† ⊗A†
2)(ρF (U) ⊗ρR2(U))). If mult(R1 ⊂F ⊗R2) = 0, Peter–Weyl orthogonality im-
mediately gives ⟨u1, φCu2⟩= 0.
If mult(R1 ⊂F ⊗R2) = 1, let W : Cd1 ,→F ⊗Cd2 be an
isometric G-equivariant intertwiner (W †W = Id1). Projecting ρF ⊗ρR2 onto its R1-isotypic com-
ponent WρR1W † and applying Schur orthogonality
R
G
 Tr(A†
1ρR1)
∗Tr(B†
1ρR1) dU =
1
d1 Tr(A1B†
1)
with B†
1 := W †(C† ⊗A†
2)W yields
⟨u1, φCu2⟩=
r
d2
d1
Tr

A1W †(C† ⊗A†
2)W

.
Since WW † is an orthogonal projection, ∥W †XW∥HS ≤∥X∥HS, so Cauchy–Schwarz gives
|⟨u1, φCu2⟩| ≤
r
d2
d1
∥A1∥HS∥C† ⊗A†
2∥HS =
r
d2
d1
∥C∥HS∥u1∥2∥u2∥2.


UNIVERSAL ALL-SU(N) N-ALITY 3-BLOCK WITTEN–SCHRÖDINGER SPECTRAL GAPS
3
By Frobenius reciprocity, mult(R2 ⊂¯F ⊗R1) = 1, so applying the same bound to ⟨u1, φCu2⟩=
⟨u2, Tr(CT ρ ¯F )u1⟩(with ∥CT ∥HS = ∥C∥HS) gives the symmetric factor
p
d1/d2. Taking the mini-
mum proves (4).
□
Next, we generalize the SU(3) 2-Weingarten skew-Hermitian cancellation identity of [6] to all
SU(N) (N ≥3), accounting explicitly for the SU(4) self-conjugate Λ24 determinant channel
(e8πi/4 = 1).
Theorem 2.2 (Universal 2-Weingarten Skew-Hermitian Cancellation (N = 3, N ≥5) and SU(4)
Determinant-Channel Bound). Let f ∈H1 = VN ⊕V ¯N be any real-valued unit vector (∥f∥L2(Haar) =
1), let V (U) = 2 Re Tr(UM0) (M0 ∈CN×N), and let P0, P1 denote the Haar orthogonal projections
onto constants and H1.
(1) Exact Skew-Hermitian Cancellation for N = 3 and all N ≥5:
∥(I −P0 −P1)(V f)∥2
2 ≤2(2N2 −1)
N(N2 −1) ∥M0∥2
HS,
∥V f∥2
2 ≤2(3N2 −2)
N(N2 −1) ∥M0∥2
HS.
(5)
In particular, N = 3 recovers 17
12 and 25
12, while for large N both decay as O(1/N).
(2) Exact SU(4) Determinant-Channel Bound (N = 4): Due to self-conjugacy Λ24 ∼= Λ24
(det U = 1), the degree-4 channel adds at most
7
24∥M0∥2
HS to 31
30∥M0∥2
HS, giving
∥(I −P0 −P1)(V f)∥2
2 ≤53
40 ∥M0∥2
HS,
∥V f∥2
2 ≤73
40 ∥M0∥2
HS.
(6)
Proof. Write f(U) =
√
N(Tr(UA) + Tr(U †A†)) with ∥A∥2
HS =
1
2, set R := ∥M0∥2
HS∥A∥2
HS =
1
2∥M0∥2
HS, and decompose V f = Y1+Y2 into degree ±2 (Y1 =
√
N(W+ ¯W), W := Tr(UM0) Tr(UA))
and degree 0 (Y2 =
√
N(Z + ¯Z), Z := Tr(UM0) Tr(U †A†)). For every N ≥3, center symmetry
U 7→e2πi/NU satisfies e4πi/N̸ = 1, so Y1 ⊥Y2 in L2(Haar), P0Y1 = 0, and P1Y2 = 0, yielding
∥(I −P0 −P1)(V f)∥2
2 ≤∥Y1∥2
2 + Var(Y2), where ∥Y1∥2
2 = 2N(E[|W|2] + ℜE[W 2]).
For (1), when N = 3 or N ≥5, e8πi/N̸ = 1 forces E[W 2] = 0 identically! Let M := M0A† = H+K
with H = H†, K = −K†, and set h := (Tr H)2, k := | Tr K|2, t := ∥H∥2
HS, u := ∥K∥2
HS.
Using the exact SU(N) 2-Weingarten weights Wg(id) =
1
N2−1 and Wg((12)) = −
1
N(N2−1) [2] with
E[Z] = 1
N Tr(M):
2N E[|W|2] = 2N
"
R + h + k
N2 −1
−∥M†
0A∥2
HS + t + u
N(N2 −1)
#
,
Var(Y2) = 2N

R
N2 −1 +
h + k
N2(N2 −1) +
N2 + 1
N2(N2 −1)(h −k)
−∥M†
0A∥2
HS + t + u
N(N2 −1)
−
2(t −u)
N(N2 −1)
#
.
Summing the two lines, both skew-Hermitian coeﬀicients vanish identically for every N ≥3:
1
N2 −1 +
1
N2(N2 −1) −
N2 + 1
N2(N2 −1) = 0
(on k),
−
1
N(N2 −1) −
1
N(N2 −1) +
2
N(N2 −1) = 0
(on u).
Hence
2N E[|W|2] + Var(Y2) = 2N
"
2R
N2 −1 +
2N2 + 2
N2(N2 −1)h −
4
N(N2 −1)t −2∥M†
0A∥2
HS
N(N2 −1)
#
.


4
LLUIS ERIKSSON
By N × N Cauchy–Schwarz, h = (Tr H)2 ≤N∥H∥2
HS = Nt (so −
4
N(N2−1)t ≤−
4
N2(N2−1)h) and
h ≤|⟨A, M0⟩|2 ≤R. The h-coeﬀicient telescopes cleanly via
2N2+2−4
N2(N2−1) =
2
N2 , yielding
2N E[|W|2] + Var(Y2) ≤2N

2
N2 −1 + 2
N2

R = 2(2N2 −1)
N(N2 −1) ∥M0∥2
HS.
For N = 3 and N ≥5 (E[W 2] = 0), this proves the first bound of (5), and adding ∥P0Y2∥2
2 = 4
N h ≤
2
N ∥M0∥2
HS gives 2(3N2−2)
N(N2−1) ∥M0∥2
HS (algebraic identities verified in Lean 4.36.0 Theorem 1).
For (2), at N = 4, W = Tr((U ⊗U)(M0 ⊗A)) decomposes into Sym2 4 and the 6-dimensional
self-conjugate representation Λ24 ∼= Λ24 via the orthogonal antisymmetrizer PΛ = 1
2(I −S) (S
the swap operator on C4 ⊗C4). Since Sym2 4 ⊗Sym2 4 contains no trivial representation while
Λ24 is orthogonal (real) of dimension 6, Schur orthogonality yields |ℜE[W 2]| ≤1
6∥BΛ∥2
HS, where
BΛ := PΛ(M0 ⊗A)PΛ satisfies
∥BΛ∥2
HS = 1
4 Tr
 (I −S)(M†
0 ⊗A†)(I −S)(M0 ⊗A)

= 1
4

R + | Tr M|2 −∥M∥2
HS −∥M†
0A∥2
HS

.
By 4 × 4 Cauchy–Schwarz, | Tr M|2 ≤4∥M∥2
HS, so | Tr M|2 −∥M∥2
HS ≤3
4| Tr M|2 ≤3
4R, giving
8
ℜE[W 2]
 ≤4
3∥BΛ∥2
HS ≤1
3

R + 3
4R

= 7
12R = 7
24∥M0∥2
HS.
Adding
7
24∥M0∥2
HS to the N = 4 value 31
30∥M0∥2
HS of 8 E[|W|2] + Var(Y2) yields 31
30 + 7
24 = 53
40, and
adding ∥P0Y2∥2
2 ≤1
2∥M0∥2
HS yields 73
40, proving (6)! (As a sharp check, M0 = I4, A = I4/
√
8 gives
∥(I −P0 −P1)(V f)∥2
2 = 5 < 53
40 · 4 = 5.3.)
□
3. Exact SU(3) Z3 Bipartite 3-Block Casimir-Split Spectral Gap
Decompose 1⊥= H1⊕H2⊕H≥3 on L2(SU(3)), where H1 = V3⊕V¯3 (C2 = 8
3), H2 = V8⊕V6⊕V¯6
(C2(8) = 6, C2(6) = C2(¯6) = 20
3 ), and H≥3 = L
p+q≥3 V(p,q).
Theorem 3.1 (Exact SU(3) Z3 Bipartite 3-Block Casimir-Split Witten–Schrödinger Gap). Let
dµC(U) = Z(C)−1e2 Re Tr(UC) dU on (SU(3), ⟨·, ·⟩HS) with V1 = −4
3H1 = 2 Re Tr(UCV ), cV :=
∥CV ∥HS = 4
3∥C∥HS, and Vmax := sup(−V1) ≤
8
√
3∥C∥HS. Then:
(1) Exact L ≥3 Casimir Floor: Every SU(3) irrep (p, q) with p + q ≥3 obeys
C2(p, q) = 2
3(p2 + pq + q2 + 3p + 3q) ≥C2(2, 1) = 32
3 ,
(7)
with equality iff (p, q) ∈{(2, 1), (1, 2)} (15, 15).
(2) Tridiagonal Sparsity and Exact Bipartite Vanishing on H2: ΠH≥3V1ΠH1 ≡0, and
on H2 = V8 ⊕(V6 ⊕V¯6) all four diagonal and 6 ↔¯6 blocks vanish identically:
⟨V8, V1V8⟩= ⟨V6, V1V6⟩= ⟨V¯6, V1V¯6⟩= ⟨V6, V1V¯6⟩= 0.
(8)
(3) Exact Casimir-Split H2 Floor and H2 →H≥3 Norm:
ΠH2(−∆HS + V1)ΠH2 ⪰d22(cV ) IH2,
d22(cV ) :=
19 −
q
1 + 27
2 c2
V
3
> 6 −
r
3
2 cV ,
(9)
ΠH≥3V1ΠH2

op ≤β23(cV ) :=
s
31 +
√
385
30
cV .
(10)


UNIVERSAL ALL-SU(N) N-ALITY 3-BLOCK WITTEN–SCHRÖDINGER SPECTRAL GAPS
5
(4) 3-Block Tridiagonal Spectral-Gap Bound: Setting d11 := 8
3 −cV
√
3, β12 :=
q
17
12 cV , and
d33 := 32
3 −Vmax, the spectral gap satisfies λ1(µC) ≥λmin(M3), where
M3(cV , Vmax) :=


d11
−β12
0
−β12
d22(cV )
−β23(cV )
0
−β23(cV )
d33

.
(11)
In particular, λ1(µC) > 0 holds whenever d11 > 0, d33 > 0, and the Schur complement
satisfies d22(cV ) −β2
12
d11 −β2
23
d33 > 0.
Proof. For (1), set n := p + q ≥3.
If n = 3, then pq ≤2 (attained at {p, q} = {2, 1}), so
p2 +pq +q2 +3n = n2 −pq +3n ≥16; if n ≥4, then n2 −pq +3n ≥3
4n2 +3n ≥24 > 16 (formalized
with zero axioms in Lean 4.36.0 Theorem 2).
For (2), by SU(3) Clebsch–Gordan decompositions [7] (all multiplicity 1):
3 ⊗3 = 6 ⊕¯3,
3 ⊗¯3 = 1 ⊕8,
3 ⊗8 = 3 ⊕¯6 ⊕15,
3 ⊗6 = 8 ⊕10,
¯3 ⊗6 = 3 ⊕15.
Hence (3 ⊕¯3) ⊗H1 ⊂H0 ⊕H1 ⊕H2 (giving ΠH≥3V1ΠH1 ≡0). Moreover, 3 ⊗8 contains no 8, and
neither 3⊗6 nor ¯3⊗6 contains 6 or ¯6, establishing exact bipartite vanishing on H2 = V8⊕(V6⊕V¯6).
For (3), write any unit ψ2 = a8u8 + a6u6 + a¯6u¯6 ∈H2 with a8, a6, a¯6 ≥0, a2
8 + s2
2 = 1 (s2 :=
q
a2
6 + a2¯6). Only Tr(UCV ) : V6 →V8 and Tr(U †C†
V ) : V¯6 →V8 (and their adjoints) contribute to
⟨ψ2, V1ψ2⟩, each bounded by
p
6/8 cV =
√
3
2 cV via Lemma 2.1. Thus
|⟨ψ2, V1ψ2⟩| ≤2a8 ·
√
3
2 cV (a6 + a¯6) ≤
√
6 cV a8s2 = 2
r
3
2 cV a8s2.
Combining with ⟨ψ2, (−∆HS)ψ2⟩= 6a2
8 + 20
3 s2
2 yields
⟨ψ2, (−∆HS + V1)ψ2⟩≥
 a8
s2
 
6
−
p
3/2 cV
−
p
3/2 cV
20/3
 
a8
s2

≥
19 −
q
1 + 27
2 c2
V
3
,
proving (9). For (10), the H≥3 targets of V1ψ2 are V10 (from 3 ⊗6, factor
p
6/10), V10 (from
¯3 ⊗¯6,
p
6/10), V15 (from 3 ⊗8 and ¯3 ⊗6, factors
p
8/15 and
p
6/15), and V15 (conjugate). By
Peter–Weyl orthogonality, Lemma 2.1, and a6 + a¯6 ≤
√
2 s2:
∥ΠH≥3(V1ψ2)∥2
2 ≤c2
V

6
10s2
2 +
 
a8
r
8
15 + a6
r
6
15
!2
+
 
a8
r
8
15 + a¯6
r
6
15
!2

≤c2
V
"
16
15a2
8 +
 6
10 + 6
15

s2
2 + 8
√
6
15 a8s2
#
= c2
V
 a8
s2
 
16/15
4
√
6/15
4
√
6/15
1
 
a8
s2

.
The larger eigenvalue of this 2 × 2 matrix is
31+√1+384
30
=
31+
√
385
30
, proving (10) (Lean 4.36.0
Theorem 3).
Finally, since LSch = −∆HS + V1 + 1
4∥∇H1∥2
HS is real-symmetric, its lowest non-
constant eigenvalue is attained on real-valued functions ψ = c1ψ1 + c2ψ2 + c3ψ3 ∈H1 ⊕H2 ⊕H≥3
(with each ψj real unit). Using |⟨ψ1, V1ψ1⟩| ≤cV
√
3 [6], Theorem 2.2(1) (β12 =
p
17/12 cV ), (1)–
(3), and LSch ≥−∆HS + V1 yields ⟨ψ, LSchψ⟩≥(c1, c2, c3)M3(c1, c2, c3)T ≥λmin(M3), proving (4)
(Sylvester positivity verified in Lean 4.36.0 Theorem 5).
□


6
LLUIS ERIKSSON
4. Universal All-SU(N) (N ≥4) ZN Center-Parity Vanishing and 3-Block Gap
For N ≥4, the center ZN imposes even stronger vanishing than on SU(3): the fundamental-box
level H2 = Vadj ⊕VSym2 ⊕VSym2 ⊕VΛ2 ⊕VΛ2 (with VΛ2 = VΛ2 self-conjugate at N = 4) has zero
diagonal perturbation at both L = 1 and L = 2 for every N /∈{3, 5}.
Theorem 4.1 (Universal All-SU(N) (N ≥4) ZN Center-Parity Vanishing and 3-Block Gap). For
every N ≥4 and every dµC(U) = Z(C)−1e2 Re Tr(UC) dU on (SU(N), ⟨·, ·⟩HS) with cV = N2−1
2N ∥C∥HS
and Vmax = sup(−V1):
(1) Exact ZN Center-Parity Vanishing:
(a) ΠH1V1ΠH1 ≡0 (δ11(N) = 0) identically for all N ≥4.
(b) ΠH2V1ΠH2 ≡0 (δ22(N) = 0) identically for N = 4 and all N ≥6. For N = 5, only
the 5-baryon channel Λ25 ↔Λ25 ∼= Λ35 survives, giving δ22(5) ≤cV .
(2) Exact Universal L ≥3 Casimir Floor:
For every irreducible representation R /∈
H0 ⊕H1 ⊕H2,
C2(R) ≥Cmin
2
(N, L ≥3) :=













39
4
(N = 4, attained at Hook4, Hook4),
64
5
(N = 5, attained at (1, 1; 1), (1; 1, 1)),
3(N + 1)(N −3)
N
(N ≥6, attained at Λ3N, Λ3N).
(12)
(3) Exact All-N 3-Block Spectral Gap: Setting d11 = N2−1
N
, d22 = 2(N+1)(N−2)
N
−δ22(N),
d33 = Cmin
2
(N, L ≥3) −Vmax, β12(N) =
q
2(2N2−1)
N(N2−1) cV for N ≥5 (β12(4) =
q
53
40 cV
by Theorem 2.2(2)), and β23(N) =
p
λmax(B23(N)) cV (with B23(N) the explicit 3 × 3
symmetric Peter–Weyl matrix on (aadj, sSym, sΛ) constructed below via Lemma 2.1), we
have λ1(µC) ≥λmin(M3(N)).
Proof. For (1), under the center ZN, V1 has N-ality ±1 (mod N), H1 has N-ality ±1 (mod N),
and H2 has N-alities {0, +2, −2} (mod N).
For N ≥4, {±1} ± 1 = {0, ±2} is disjoint from
{±1} (mod N), proving ΠH1V1ΠH1 = 0. Similarly, {0, ±2} ± 1 = {±1, ±3} can intersect {0, ±2}
(mod N) only if 3 ≡0 (N = 3), 3 ≡±2 (N = 5), or 1 ≡2 (impossible), proving ΠH2V1ΠH2 = 0
for N = 4 and all N ≥6. At N = 5, 5 ⊗Λ25 = Λ25 ⊕Hook5 is the unique H2 →H2 channel (dim
10 →10, factor
p
10/10 = 1 by Lemma 2.1), so |⟨ψ2, V1ψ2⟩| ≤2|aΛ||a¯Λ|cV ≤(a2
Λ + a2¯Λ)cV ≤cV .
For (2), every entry of the quadratic form Gij = min(i,j)(N−max(i,j))
N
and linear term j(N −j)
in (2) is strictly positive, so C2(m) is strictly increasing in every Dynkin label mj ∈Z≥0. The
irreps of H0 ⊕H1 ⊕H2 are precisely m ∈{0, e1, eN−1, 2e1, 2eN−1, e1 + eN−1, e2, eN−2}.
Every
m /∈H0 ⊕H1 ⊕H2 therefore dominates componentwise at least one minimal boundary vector from
{ej (3 ≤j ≤N −3), 3e1, 2e1 + eN−1, e1 + e2, e2 + eN−1, 2e2, e2 + eN−2} (and conjugates), whose
Casimirs are respectively j(N−j)(N+1)
N
≥3(N−3)(N+1)
N
(N ≥6), 3(N−1)(N+3)
N
, 3N2+2N−1
N
, 3(N2−3)
N
,
3N2−2N−1
N
, 4(N−2)(N+2)
N
(= 12 at N = 4), and 4(N −1) (N ≥5, giving 16 > 64/5 at N = 5).
Taking the minimum over these closed-form expressions yields (12) identically (formalized for all
N ≥6 in Lean 4.36.0 Theorem 4 and exhaustively audited for N = 3, . . . , 8 in certify_ym191.py).
For (3), let dadj = N2 −1, dS = N(N+1)
2
, dΛ = N(N−1)
2
, d2;1 = N(N+2)(N−1)
2
, d11;1 = N(N−2)(N+1)
2
,
dS3 = N(N+1)(N+2)
6
, dH = N(N2−1)
3
, and dΛ3 = N(N−1)(N−2)
6
(N ≥6). Every tensor product of
N or ¯N with H2 is multiplicity-free. For N ≥7, all 10 target irreps in H3 are pairwise distinct,
and applying Lemma 2.1 with sS :=
q
a2
S + a2¯S, sΛ :=
q
a2
Λ + a2¯Λ yields the 3 × 3 symmetric matrix
B23(N) with diagonal entries
  2dadj
d2;1 + 2dadj
d11;1 ,
dS
d2;1 + dS
dH + dS
dS3 ,
dΛ
d11;1 + dΛ
dH + dΛ
dΛ3

and off-diagonal entries


UNIVERSAL ALL-SU(N) N-ALITY 3-BLOCK WITTEN–SCHRÖDINGER SPECTRAL GAPS
7
B01 =
√
2dadjdS
d2;1
, B02 =
√
2dadjdΛ
d11;1
, B12 =
√dSdΛ
dH
. At N = 6, self-conjugacy Λ36 = Λ36 (dΛ3 = 20)
doubles the
dΛ
dΛ3 term in B22 (λmax(B23(6)) ∈[2.214172, 2.214173]); at N = 5, Λ35 = Λ25 ∈H2
removes
dΛ
dΛ3 (λmax(B23(5)) ∈[2.113340, 2.113341]); and at N = 4, self-conjugacy Λ24 = Λ24
(dΛ = 6) and the dualities (1; 1, 1)4 = Hook4, (1, 1; 1)4 = Hook4 (dH = 20) merge the three edges
into Hook4, Hook4, yielding the explicit symmetric matrix on (aadj, sS, aΛ):
B23(4) =




7
3
7
√
3
9
3
√
10
10
7
√
3
9
23
18
√
30
10
3
√
10
10
√
30
10
3
5



,
λmax
 B23(4)

∈[3.644589, 3.644590].
(13)
Restricting to real-valued eigenfunctions of real-symmetric LSch and combining with d22, Theo-
rem 2.2, and Courant–Fischer proves λ1(µC) ≥λmin(M3(N)).
□
5. Certified Zero-Float Tables, 4D Lattice Yang–Mills Applications, and Lean 4
Kernel
All 24 rows of Tables 1–3 are certified by the standalone script code/certify_ym191.py, au-
dited by Python’s ast module to contain zero float literals, zero float() calls, and zero
numpy/scipy/math imports. Every coupling is an exact fractions.Fraction, and every 3 × 3
eigenvalue bound (λmin(M3) lower bounds and λmax(B23(N)) upper bounds) is rigorously en-
closed via 64-step Sylvester leading-principal-minor bisection [9] in outward-rounded mpmath.iv
(iv.dps = 28, mp.dps = 36), passing 4/4 pytest checks including fresh out-of-table probes at
SU(3) s = 9/10 and SU(7). All 5 algebraic theorems in lean/Core.lean compile under lean.exe
-DwarningAsError=true (Lean 4.36.0) with zero imports, zero sorry, and literally zero axioms
(does not depend on any axioms).
Corollary 5.1 (Upgraded Zero-Seed 4D D4 SU(3) Symanzik Square V24 Frontier). For the 4D
D4 SU(3) O(a2)-improved Symanzik square-plaquette action [6] (H1 ∈[−10β, 17β], s ≤3
√
3 β,
cV ≤4
√
3 β, Vmax ≤68
3 β, βBE = 9/112), the 1-link and vertex-star V24 Haar-cancelled Dobrushin–
Shlosman bounds of [6] are explicitly
α1link = 38c1,
αV24 = 10c1 + 440
3 c2
1
1 −18c1
,
mDS = −1
2 ln αV24,
c1 =
β tiltL1(β)
3
√
6
p
λ1(β)
,
(14)
where the λ1(β)−1/2 factor follows from Poincaré and Cauchy–Schwarz on CovµC(f, ∂θjH1), and
tiltL1(β)2 :=
sup
s∈[0,smax]
min
 eR(s), 1 + s/
√
3 + 25
12ψ2(R(s))s2
max
 1, 1 + s2/3 −s3/(9
√
3)

,
with R(s) = min(H1,max, 2
√
3 s) and ψ2(R) = (eR −1 −R)/R2 (evaluated via a certified 48-
subinterval enclosure on [0, smax], with (smax, H1,max) = (3
√
3β, 17β) for D4 Symanzik square).
Substituting the Casimir-split 3-block spectral gap of Theorem 3.1 into (14) lifts the certified zero-
seed infinite-volume Gibbs uniqueness and exponential decay frontier from β = 14647/100000 =
0.14647 (1.8227 × βBE) to β = 1577/10000 = 0.1577 (1.9624 × βBE, αV24 ≤0.995024 < 1, mDS ≥
0.002494, Table 3). (As in [6], negative square weight breaks lattice OS reflection positivity, so
this strictly certifies a = 1 Gibbs uniqueness and correlation decay.) For the 4D Z4 Wilson action
(6 plaquettes/link, 18 neighbors, (smax, H1,max) = (
√
3β, 6β), Vmax = 8β, α1link = 18c1) and
4D D4 Wilson action (8 triangles/link, 16 neighbors, (smax, H1,max) = ( 4
√
3β, 8β), Vmax = 32
3 β,
α1link = 16c1), both share βBE = 3/16 and use the same c1 and 48-subinterval tiltL1(β) formula
in (14); Table 3 certifies positive 3-block single-link spectral gaps past complete 2-block collapse


8
LLUIS ERIKSSON
Table 1. (8/8) Certified universal all-SU(N) (N ≥3) representation-theoretic 3-
block
constants
(Theorems
2.2–4.1),
transcribed
verbatim
from
certified_ym191.json.
# Group
Invariant
Exact Expression
Enclosure
Structural Note
1 SU(3), N≥5 β12(N)2/c2
V
2(2N2−1)
N(N2−1) [N=4:
53
40 ]
[1.416666, 1.416667]
N=3 ⇒17
12 ; N=4:
31
30 +
7
24
2 SU(3)
d22(cV ) split floor (19 −
√
1 + 27
2 c2
V )/3
[5.064037, 5.064038]
At cV =1 vs.
6−
√
3/2=4.7753
3 SU(3)
β2
23/c2
V
(31 +
√
385)/30
[1.687380, 1.687381]
Exact 2 × 2 max eig. on
L=2→3
4 SU(3)
Cmin
2
(L ≥3)
C2(2, 1) = 32/3
[10.666666, 10.666667] +77.78% ceiling lift
over C2(8)=6
5 SU(4)
β23(4)2/c2
V
λmax(B23(4)) (13), C2= 39
4
[3.644589, 3.644590]
δ11=δ22=0; merged
Hook4
6 SU(5)
β23(5)2/c2
V
δ11=0, δ22≤cV , C2= 64
5
[2.113340, 2.113341]
5-baryon Λ35=Λ25 in
L=2
7 SU(6)
β23(6)2/c2
V
δ11=δ22=0, C2= 21
2
[2.214172, 2.214173]
Self-conj. Λ36 factor-2
diag.
8 SU(N≥7)
β23(N)2/c2
V
δ11=δ22=0, C2= 3(N+1)(N−3)
N
[1.062132, 1.062133]
Shown at N=10;
O(1/N) decay
Table 2. (8/8) Part A (Rows 1–4): universal SU(3) single-link sweep (s = ∥C∥HS).
Part B (Rows 5–8): all-SU(N) (N = 4, 5, 6, 10) strong-field comparison at Vmax =
17
20C2(L = 2).
# Group
Field Parameter
cV (hi) Vmax (hi) λHS (lo) λ2blk (lo) λ3blk (lo) λ3blk,split (lo) Regime
1 SU(3)
s = 1/2
0.6667
2.3095
0.0834
1.9251
2.0713
2.0876 Moderate field
2 SU(3)
s = 3/4
1.0001
3.4642
0.0147
1.1016
1.5969
1.6359 BE breakdown (s=3/4)
3 SU(3)
s = 1
1.3334
4.6189
0.0026
0.0312
0.9916
1.0591 33.9× over 2-block
4 SU(3)
s = 5/4
1.6667
5.7736
0.0004
DEAD
0.2479
0.3434 2-blk dead, 3-blk alive
# Group
Field Parameter
cV (hi) Vmax (hi) λHS (lo) λ2blk (lo) λ3blk (lo)
λ3blk/λ2blk Regime
5 SU(4)
Vmax = 17
20 C2(L=2)
1.0626
4.2501
0.0402
0.3145
2.4714
7.8561× Zero-diag SU(4) ( 53
40 )
6 SU(5)
Vmax = 17
20 C2(L=2)
1.3685
6.1201
0.0292
0.7063
3.4604
4.8987× 5-baryon SU(5)
7 SU(6)
Vmax = 17
20 C2(L=2)
1.6194
7.9334
0.0253
1.0307
1.7539
1.7016× Self-conj. Λ3 SU(6)
8 SU(10) Vmax = 17
20 C2(L=2)
2.3654
14.9601
0.0234
2.3423
7.4921
3.1985× Generic SU(10)
Table 3. (8/8) Direct 4D SU(3) lattice Yang–Mills applications: upgraded D4
Symanzik square-plaquette V24 frontier (Rows 1–4) and strong-coupling Z4 and D4
Wilson spectral gaps past 2-block collapse (Rows 5–8).
# 4D Action
Exact β
β/βBE λ2blk (lo) λ3blk (lo) α1link (hi)
αV24 (hi)
mDS (lo) Milestone
1
D4 Sym-Sq
14647/100000
1.8227
1.1359
1.6145
0.976995
0.659057
0.208472 Prior frontier →0.659
2
D4 Sym-Sq
3/20
1.8666
1.0679
1.5764
1.032682
0.744028
0.147838 Past 1.86× BE
3
D4 Sym-Sq
31/200
1.9288
0.9697
1.5213
1.117543
0.894405
0.055798 Past 1.92× BE
4
D4 Sym-Sq 1577/10000
1.9624
0.9157
1.4909
1.166541 0.995024 0.002494 NEW V24 record!
5
Z4 Wilson
11/20
2.9333
0.2457
1.1786
2.621669
—
gap> 0 4.80× over 2-block
6
Z4 Wilson
3/4
4.0000
DEAD
0.1859
14.597968
—
gap> 0 2-blk dead (Vmax=6)
7
D4 Wilson
1/2
2.6666
DEAD
0.6333
3.806550
—
gap> 0 2-blk dead, 3-blk +0.63
8
D4 Wilson
11/20
2.9333
DEAD
0.2793
7.443089
—
gap> 0 2-blk dead, 3-blk +0.28
(β = 3/4 on Z4 and β = 1/2, 11/20 on D4; note α1link > 1 at those couplings, so these rows certify
single-link spectral gaps rather than global Dobrushin uniqueness).


UNIVERSAL ALL-SU(N) N-ALITY 3-BLOCK WITTEN–SCHRÖDINGER SPECTRAL GAPS
9
s
λ1
(a) Universal SU(3) Spectral Gap λ1(s)
0.25
0.50
0.75
1.00
1.25
0.5
1.0
1.5
2.0
8/3
3-blk split
2-blk CF
Bakry–Émery
Holley–Stroock
SU(N)
λ3blk/λ2blk
(b) All-SU(N) Strong-Field Gain (0.85 C2)
1×
2x
4x
6x
8x
N=4
7.86×
N=5
4.90×
N=6
1.70×
N=8
2.79×
N=10
3.20×
Figure 1. (a) Universal SU(3) single-link spectral-gap lower bounds λ1(s) vs. staple
norm s = ∥C∥HS (Table 2): our Casimir-split 3-block bound (Theorem 3.1) extends
strict positivity from s ≈1.005 (2-block) to s ≈1.355 (+34.8%), achieving a 33.9×
gap boost at s = 1. (b) Strong-field amplification λ3blk/λ2blk across SU(4)–SU(10)
at Vmax = 17
20C2(L = 2) (Theorem 4.1; on SU(3) the ratio is +∞because 2-block is
negative while 3-block remains > 0.77).
6. Discussion
Our three representation-theoretic ingredients—multiplicity-1 Peter–Weyl bounds (Lemma 2.1),
all-SU(N) 2-Weingarten skew-Hermitian cancellation (Theorem 2.2), and ZN N-ality center-parity
decoupling of H1⊕H2⊕H≥3 (Theorems 3.1–4.1)—provide a drop-in spectral-gap upgrade for every
SU(N) (N ≥3) lattice gauge action in any dimension, raising the potential ceiling from C2(L = 2)
to C2(L ≥3) while eliminating all L = 1 and L = 2 diagonal perturbations for N = 4 and N ≥6.
Extending the same banded Schur-complement hierarchy to L = 4 (C2(L ≥4) = 16 on SU(3)) and
combining it with nonlinear multi-link couplings or multiscale RG steps remains a natural direction
for future constructive strong-coupling work.
References
1. Dominique Bakry, Ivan Gentil, and Michel Ledoux, Analysis and geometry of markov diffusion operators,
Grundlehren der mathematischen Wissenschaften, vol. 348, Springer, Cham, 2014.
2. Benoît Collins, Moments and cumulants of polynomial random variables on unitary groups, the Itzykson–Zuber
integral, and free probability, International Mathematics Research Notices (2003), no. 17, 953–982.
3. Roland L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of
its regularity, Theory of Probability and Its Applications 13 (1968), no. 2, 197–224.
4. Roland L. Dobrushin and Senya B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Statistical
Physics and Dynamical Systems, Birkhäuser, Boston, 1985, pp. 347–370.
5. Lluís Eriksson, Uniform all-n (∀n ≥11) infinite-family zero-seed mass gap theorem for four-dimensional d4 SU(n)
heat-kernel yang–mills via vertex-star wv16 cancellation and one-sided hrem jensen tilt, AI Research Repository
(airr.science), Paper ID ARR-2026-3RM02XEQ7S92E8BA, 2026.
6.
, Zero-seed infinite-volume gibbs uniqueness and exponential decay for the four-dimensional d4 o(a2)-
improved symanzik square-plaquette action via monochromatic decimation obstruction and vertex-star v24 haar-
invariance cancellation, AI Research Repository (airr.science), Paper ID ARR-2026-1RHJ8WJ8MT8HCTF2, 2026.
7. William Fulton and Joe Harris, Representation theory: A first course, Graduate Texts in Mathematics, vol. 129,
Springer, New York, 1991.
8. Richard Holley and Daniel Stroock, Logarithmic Sobolev inequalities and stochastic Ising models, Journal of
Statistical Physics 46 (1987), 1159–1194.
9. Roger A. Horn and Charles R. Johnson, Matrix analysis, 2nd ed., Cambridge University Press, Cambridge, 2013.
10. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

