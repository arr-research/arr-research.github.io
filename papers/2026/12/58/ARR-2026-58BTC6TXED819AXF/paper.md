# Unitary and Multiplicative Finite Free Information Theory: Heat Semigroups, Calogero-Moser Fisher Information, Schur-Cohn Superadditivity, Cramer-Rao Bounds, and Unitary Stam for n in {2, 3, 4}

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-58BTC6TXED819AXF` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/unitary-multiplicative-finite-free-info (`v1.0.1`)  
**Canonical PDF SHA-256:** `429c7c5aaa7d71886ee647a76b07dd0eb3ef73509a68252e170876719c5051bd`

## Abstract

We extend the finite free information theory recently introduced for additive convolution boxplus_n on real-rooted polynomials by Garza-Vargas, Srivastava, and Stier (2026) to the compact unitary group setting of S^1-rooted polynomials P_n^T under Szego-unitary convolution boxtimes_n^T, and to the positively supported real-rooted setting P_n^+ under multiplicative finite free convolution boxtimes_n. We establish six main results: (1) Exact Heat Semigroups, Calogero-Sutherland Flows, and De Bruijn Identities (all n >= 2): the unitary and multiplicative heat kernels h_t^T(z) = sum_{k=0}^n (-1)^k C(n,k) exp(-t/2 k(n-k)) z^{n-k} in P_n^T and h_t^+(x) = sum_{k=0}^n (-1)^k C(n,k) exp(+t/2 k(n-k)) x^{n-k} in P_n^+ govern deterministic Calogero-Sutherland root flows satisfying exact De Bruijn identities d/dt chi_n^T(p_t) = Phi_n^T(p_t) and d/dt chi_n^boxtimes(p_t) = Phi_n^coth(p_t) = Psi_n^boxtimes(p_t) + n(n^2-1)/12, with closed-form Calogero-Moser Fisher informations Phi_n^T(p) = (1/2) sum_{i<j} csc^2((theta_i-theta_j)/2) - n(n^2-1)/12 >= 0 and Psi_n^boxtimes(p) = 2 sum_{i<j} lambda_i lambda_j / (lambda_i - lambda_j)^2 > 0. (2) Score-Jacobian Intertwining and Universal Monotonicity (all n >= 2): root-map Jacobians J_theta, J_phi (on P_n^T) and J_y, J_z (on P_n^+) are entrywise nonnegative and doubly stochastic (proved via Szego's composition theorem on the closed unit disk and closed upper half-plane), and satisfy exact score intertwining, proving Phi_n^T(p boxtimes_n^T q) <= min(Phi_n^T(p), Phi_n^T(q)), Psi_n^boxtimes(p boxtimes_n q) <= min(Psi_n^boxtimes(p), Psi_n^boxtimes(q)), chi_n^T(p boxtimes_n^T q) >= max(chi_n^T(p), chi_n^T(q)), and universal root simplicity of p boxtimes_n^T q and p boxtimes_n q for every n >= 2. (3) Sharp Unitary and Multiplicative Finite Free Cramer-Rao Inequalities (all n >= 2): Phi_n^T(p) >= (n(n-1)^2/4) |a_1(p)|^2 / (1 - |a_1(p)|^2) on P_n^T and Phi_n^coth(p) >= (n(n-1)^2/4) bar_lambda^2 / Var(lambda) on P_n^+. (4) Schur-Cohn-Bezoutian Bridge Theorem & Unconditional Unitary Stam for n in {2, 3, 4}: the covariance Bezoutian K_p = C_u P C_u^* >= 0 coincides identically with n B(p'/n) (the (n-1)x(n-1) Schur-Cohn matrix of p'/n), and Jacobian contraction P(J_theta J_theta^T + J_phi J_phi^T)P <= P is equivalent to Schur-Cohn superadditivity Delta_n(p, q) = B((p boxtimes_n^T q)'/n) - D_b B(p'/n) D_b^* - D_a B(q'/n) D_a^* >= 0. Via the Schur Product Theorem, a universal rank-2 PSD kernel U_n (n >= 3) whose residual R_n = Delta_K - U_n o K_p o K_q annihilates the entire boundary {1, n-1} for all n >= 3, and an exact degree-4 S^1 sum-of-squares identity 1 - 4|a_1|^2 + 3|a_2|^2 = (1/24) sum_{3 pairings} |(u_i-u_j)(u_k-u_l)|^2, we prove Unitary Finite Free Stam 1/Phi_n^T(p boxtimes_n^T q) >= 1/Phi_n^T(p) + 1/Phi_n^T(q) unconditionally for n in {2, 3, 4}. (5) Curvature Trichotomy and Universal Breakdown of Jacobian Contraction on P_n^+ (all n >= 2): for every n >= 2 and every non-degenerate pair (p, q) in P_n^+ x P_n^+, the centered-root witness v = w - bar_w 1 satisfies ||v||^2 - ||J_y^T v||^2 - ||J_z^T v||^2 = -n(n-1)(a_1^2 - a_2)(b_1^2 - b_2) < 0, proving lambda_max(P(J_y J_y^T + J_z J_z^T)P) > 1 universally on P_n^+ (contrasting with +n(1-|a_1|^2)(1-|b_1|^2) > 0 on P_n^T and 0 on P_n^R); at n = 2, Psi_2^boxtimes nonetheless obeys an exact super-additive Stam identity (general n >= 3 remains open, supported by seeded 50-digit mpmath experiments). (6) Exact Cayley Stability (all n >= 2): by Szego's Composition Theorem, the (2n+1)-variable Cayley lift of boxtimes_n^T is H_+-stable (and strictly real-stable after a constant unit-modulus phase normalization). Twenty standalone Z-algebraic reductions are verified in Lean 4.36.0 (0 sorryAx, 0 Classical.choice, -DwarningAsError=true), paired with an AST-pure zero-float Python/SymPy suite (5/5 pytest, master_sha256 be0de1b3784a0d0c72045ab5b2ad4835fac51cbebbc21e5a6054b54851838fdc) and archived seeded adversarial scripts. Repository: https://github.com/lluiseriksson/unitary-multiplicative-finite-free-info (v1.0.1).

## Full Extracted Text

--- Page 1 ---
Unitary and Multiplicative Finite Free Information
Theory:
Heat Semigroups, Calogero–Moser Fisher Information, Schur–Cohn
Superadditivity,
Cramér–Rao Bounds, and Unitary Stam forn∈{2,3,4}
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We extend the finite free information theory recently introduced for additive convolu-
tion⊞ n on real-rooted polynomials by Garza-Vargas, Srivastava, and Stier (2026) to the
compact unitary group setting ofS1-rooted polynomialsPT
n under Szegő–unitary convolu-
tion⊠ T
n, and to the positively supported real-rooted settingP+
n under multiplicative finite
free convolution⊠n. We establish six main results:
1.Exact Heat Semigroups, Calogero–Sutherland Flows, and De Bruijn
Identities (alln≥2):The unitary and multiplicative heat kernelsh T
t(z) =∑n
k=0(−1)k(n
k
)
e−t
2 k(n−k)zn−k ∈PT
n andh +
t (x) = ∑n
k=0(−1)k(n
k
)
e+ t
2 k(n−k)xn−k ∈P+
n
govern deterministic Calogero–Sutherland root flows˙θj =S cot
j (θ)and˙y j =S coth
j (y)
satisfying exact De Bruijn identities d
dtχT
n(pt) = Φ T
n(pt)and d
dtχ⊠
n(pt) = Φ coth
n (pt) =
Ψ⊠
n(pt) + n(n2−1)
12 , with closed-form Calogero–Moser Fisher informationsΦ T
n(p) =
1
2
∑
i<jcsc2 θi−θj
2 −n(n2−1)
12 ≥0andΨ ⊠
n(p) = 2 ∑
i<j
λiλj
(λi−λj)2 >0.
2.Score–Jacobian Intertwining and Universal Monotonicity (alln≥2):The
root-map JacobiansJθ,Jϕ (onPT
n) andJy,Jz (onP+
n) are entrywise nonnegative and
doubly stochastic (proved via Szegő’s composition theorem onDand H+), and satisfy
Scot(ψ) =J θScot(θ) =J ϕScot(ϕ)andS coth(w) =J yScoth(y) =J zScoth(z). Con-
sequently,Φ T
n(p⊠ T
n q)≤min(Φ T
n(p),Φ T
n(q)),Ψ ⊠
n(p⊠ n q)≤min(Ψ ⊠
n(p),Ψ ⊠
n(q)), and
χT
n(p⊠ T
n q)≥max(χ T
n(p),χT
n(q))hold for everyn≥2, which in turn implies root
simplicity ofp⊠ T
n qandp⊠ n qonP T
n,simp ×PT
n,simp andP+
n,simp ×P+
n,simp.
3.Sharp Unitary and Multiplicative Finite Free Cramér–Rao Inequalities (all
n≥2):Φ T
n(p)≥ n(n−1)2
4
|a1(p)|2
1−|a1(p)|2 onPT
n (sharp on all ofPT
2 and asymptotically sharp
as|a 1|→1for everyn≥2) andΦ coth
n (p)≥ n(n−1)2
4
¯λ2
Var(λ) onP+
n.
4.Schur–Cohn–Bézoutian Bridge Theorem & Unconditional Unitary Stam for
n∈{2,3,4}:The Vandermonde–Bézout covariance matrixK p :=C uPC∗
u ⪰0coin-
cides identically withnB(p ′/n)(the(n−1)×(n−1)Schur–Cohn matrix ofp ′/n),
and Jacobian contractionP(J θJ⊤
θ +JϕJ⊤
ϕ )P⪯Pis equivalent to Schur–Cohn su-
peradditivity∆ n(p,q) :=B((p⊠ T
n q)′/n)−D bB(p′/n)D∗
b −DaB(q′/n)D∗
a ⪰0. Via
the Schur Product Theorem, a universal rank-2 positive semidefinite kernelUn ⪰0
(n≥3) whose residualR n = ∆ K −Un ◦Kp ◦Kq annihilates the entire boundary
{1,n−1}for alln≥3, and an exact degree-4 unit-circle sum-of-squares identity
1−4|a 1|2 + 3|a2|2 = 1
24
∑
3 pairings|(ui −uj)(uk −ul)|2, we prove∆n ⪰0—and there-
1
AIRR.SCIENCE  ·  ARR-2026-58BTC6TXED819AXF v1  [Mathematics]  2 Dec 2026

--- Page 2 ---
fore theUnitary Finite Free Stam InequalityΦ T
n(p⊠ T
n q)−1 ≥Φ T
n(p)−1 + ΦT
n(q)−1—
unconditionally forn∈{2,3,4}.
5.Curvature Trichotomy and Universal Breakdown of Jacobian Contraction
onP+
n (alln≥2):Foreveryn≥2andeverynon-degenerate pair(p,q)∈P +
n ×P+
n,
the centered-root vectorv=w−¯w1∈1 ⊥satisfies∥v∥2
2 −∥J⊤
y v∥2
2 −∥J⊤
z v∥2
2 =−n(n−
1)(a2
1 −a2)(b2
1 −b2)<0, provingλ max(P(JyJ⊤
y +JzJ⊤
z )P)>1universally onP +
n
(contrasting with+n(1−|a 1|2)(1−|b 1|2)>0onP T
n and0onP R
n). Atn= 2,Ψ ⊠
2
nonetheless obeys an exact super-additive Stam identity; general-degree multiplicative
Stam (n≥3) remains open (supported numerically by 50-digitmpmathexperiments).
6.Exact Cayley Stability (alln≥2):By Szegő’s Composition Theorem, the(2n+1)-
variable Cayley lift of⊠T
n isH +-stable (zero-free onH2n+1
+ , and strictly real-stable after
a constant unit-modulus phase normalization).
The elementary algebraic identities, matrix-positivity reductions, Cramér–Rao vari-
ance bounds, and No-Go certificates underlying these theorems are machine-checked
overZin standalone Lean 4.36.0 (20/20 theorems, zero Mathlib, zerosorryAx, zero
Classical.choice), while the symbolic polynomial identities (n≤7), degree-4 SOS
identity, and exactQ[i]/rational witnesses are verified by an AST-audited zero-float
Python/SymPy suite. Analytic and complex-variable arguments are proved in full in the
text. We conclude with three concrete open problems forn≥5, multiplicative Stam
(n≥3), and the Compact Unitary Entropy Power Inequality (n≥3).
Keywords:finite free probability, unitary convolution, Szegő composition, Schur–Cohn ma-
trix, Bézoutian, Calogero–Moser system, Stam inequality, Cramér–Rao inequality, real-stable
polynomials, Lean 4 formal verification.
1 Introduction and Cross-Domain Motivation
Finite free probability, initiated by Marcus, Spielman, and Srivastava [10, 11] and developed
systematically by Marcus [9] and Arizmendi–Perales [1], replaces random matrices of fixed
dimensionnwith their expected characteristic polynomials under Haar-distributed orthogonal
or unitary conjugations. For two monic polynomialsp(z) =∑n
k=0(−1)k(n
k
)
akzn−k andq(z) =∑n
k=0(−1)k(n
k
)
bkzn−k of degreen, themultiplicative/unitary finite free convolutionis defined
algebraically by the coefficientwise Hadamard product (classical Szegő composition [14]):
(p⊠ n q)(z) :=
n∑
k=0
(−1)k
(
n
k
)
akbkzn−k.(1)
By the expected characteristic polynomial theorem of Marcus–Spielman–Srivastava [11], if
A,B∈U(n)have characteristic polynomialsp,q∈P T
n (the space of monic degree-npolyno-
mials with all roots on the unit circleS1 =T), then
(p⊠ T
n q)(z) =E W∼Haar(U(n))
[
det(zI−AWBW ∗)
]
∈ PT
n.
Likewise, ifA,B≻0are positive definite Hermitian matrices with characteristic polynomials
p,q∈P +
n (monic degree-npolynomials with all roots inR>0), then(p⊠nq)(x) =E W[det(xI−
AWBW ∗)]∈P +
n . In the large-degree limitn→∞,⊠ T
n and⊠ n recover Voiculescu’s free
multiplicative convolutions onS1 andR >0 [15, 1].
In a landmark recent breakthrough, Garza-Vargas, Srivastava, and Stier [4] (followed by
Hashemi–Hyun [7]) built a completeadditivefinite free information theory for⊞ n on real-
rooted polynomialsPR
n, resolving conjectures of Shlyakhtenko [13] and Gribinski [5] by proving
finitefreeFisherinformationmonotonicity, Stam’sinequality, andtheentropypowerinequality
(EPI) via root-map Jacobians and hyperbolic polynomial convexity. Their theory operates
2

--- Page 3 ---
strictly on the flat Euclidean real lineRunder⊞ n, with Hermite polynomials as Gaussian
extremizers.
What changes on the compact circleS1 and the hyperbolic half-lineR >0?This
work develops the parallel theory for the two non-Euclidean multiplicative geometries: the
positively curved circleS1 (PT
n,⊠T
n) and the negatively curved positive half-lineR>0 (P+
n ,⊠n).
Moving off the flat lineRreveals three dramatic structural phenomena that are completely
invisible in the additive setting:
1.Calogero–Moser Spectral Shift:Along the unitary and multiplicative heat semigroups
(which correspond to expected characteristic polynomials of Brownian motion onU(n)and
GL+
n [6, 8]), the Euclidean root repulsion 1
xi−xj
is replaced by trigonometric1
2 cot θi−θj
2 on
S1 andhyperbolic 1
2 coth yi−yj
2 onR >0. Expanding∥S∥2
2 generatesanexacttopologicalshift
∓n(n2−1)
12 : onS1,Φ T
n(p) = 1
2
∑
i<j csc2 θi−θj
2 −n(n2−1)
12 ≥0vanishes uniquely at equidistant
roots of unityzn −eiα; onR >0, rawΦ coth
n (p)is bounded below by+ n(n2−1)
12 >0and fails
Stam’s inequality, forcing the introduction of the shifted pure-rationalCalogero–Moser
multiplicative Fisher informationΨ⊠
n(p) := Φcoth
n (p)− n(n2−1)
12 = 2 ∑
i<j
λiλj
(λi−λj)2 >0.
2.The Schur–Cohn–Bézoutian Bridge onS 1:Whereas the additive proof of Stam’s
inequality in [4] relies on Gårding hyperbolicity of homogeneous polynomials, onS1 the
Vandermonde–Lagrange factorization of the root-map JacobiansJθ,Jϕ transforms the con-
traction inequalityP(J θJ⊤
θ +JϕJ⊤
ϕ )P⪯Pinto anexact, root-free matrix inequalityon
the covariance BézoutianKp :=C uPC∗
u ⪰0(whose positive semidefiniteness is immedi-
ate by congruence, and which coincides identically withnB(p′/n),ntimes the classical
(n−1)×(n−1)Schur–Cohn matrix of the normalized derivativep ′/n):
∆n(p,q) :=B
(
(p⊠ T
n q)′/n
)
−DbB(p′/n)D∗
b −DaB(q′/n)D∗
a ⪰0.(2)
Astonishingly, forn∈{2,3,4}this matrix inequality admits a purely algebraic proof via
the Schur Product Theorem (1911) [12], a universal explicit rank-2 kernelUn ⪰0(n≥3)
whose residualRn = ∆K −Un◦Kp◦Kq annihilates the entire matrix boundary{1,n−1}
foralln≥3, and a single-term sum-of-squares identity of degree4onS 1.
3.The Curvature Trichotomy and Universal Breakdown of Jacobian Contraction
onP+
n :Testing the centered-root vectorv=w−¯w1∈1 ⊥reveals an exact sign trichotomy
across the three constant-curvature geometries:
∥v∥2
2 −∥J⊤
1 v∥2
2 −∥J⊤
2 v∥2
2 =



+n(1−|a 1|2)(1−|b 1|2)>0onS 1 (positive curvature),
0onR(flat curvature),
−n(n−1)(a 2
1 −a2)(b2
1 −b2)<0onR >0 (negative curvature).
Thus Jacobian contractionP(JyJ⊤
y +JzJ⊤
z )P⪯Pfails onevery single non-degenerate pair
(p,q)∈P +
n ×P+
n foreveryn≥2! Yet paradoxically, the shifted Calogero–Moser Fisher
informationΨ ⊠
n still satisfies an exact super-additive Stam identity atn= 2and exhibits
zero counterexamples in 50-digit adversarial optimization atn∈{3,4,5}, signaling that
multiplicative Stam onP+
n requires a genuinely non-Jacobian mechanism.
Transparency and Verification.The elementary integer/algebraic identities, matrix-
positivity reductions, Cramér–Rao variance bounds, and No-Go inequalities underlying
our theorems have been formally machine-checked overZin standalone Lean 4.36.0 (zero
Mathlib, 20/20 theorems passing under-DwarningAsError=true, zerosorryAx, zero
3

--- Page 4 ---
Classical.choice, zeroofReduceBool, zerotrustCompiler); the symbolic polynomial
identities (n≤7), degree-4 SOS identity, and exactQ[i]/rational witnesses are independently
verified by a self-auditing zero-float Python/SymPy script (ZERO_FLOAT_AST_CLEAN, 5/5
pytest). All analytic, complex-variable, and polynomial-stability steps are proved in full in
the text. The repository, Lean sources, verification certificate, and reproducible adversarial
numerical script for Section 9 are archived athttps://github.com/lluiseriksson/unita
ry-multiplicative-finite-free-info. This research was carried out with autonomous
mathematical exploration, formalization, and verification assistance from Google Antigravity;
the author takes full responsibility for all mathematical statements and proofs.
2 Preliminaries: Convolutions, HeatSemigroups, andCalogero–
Moser Fisher Information
LetP T
n denote the set of monic degree-npolynomialsp(z) = ∏n
j=1(z−u j)with all roots
uj =e iθj ∈S 1, and letP T
n,simp ⊂ PT
n denote the open dense subset with simple roots.
Similarly, letP+
n (resp.P+
n,simp) denote monic degree-npolynomialsp(x) = ∏n
j=1(x−λj)with
positive (resp. simple positive) real rootsλj =eyj >0. Write
p(z) =
n∑
k=0
ck(p)zn−k =
n∑
k=0
(−1)k
(
n
k
)
ak(p)zn−k, a 0(p) = 1,(3)
soak(p) =ek(u1,...,u n)/
(n
k
)
is the normalizedk-th elementary symmetric mean of the roots.
Forp∈P T
n, every root satisfies¯uj =u−1
j , sopisself-inversive:
|an(p)|= 1and ak(p) = an(p)an−k(p) (0≤k≤n).(4)
Since rotatingz↦→e −iαzmultipliesa k bye ikα and leaves all angular differencesθ i −θj
invariant, we may without loss of generality normalizean(p) = 1(i.e. ∏n
j=1 uj = 1) whenever
convenient, in which caseak =an−k.
Definition 2.1(Finite Free Entropies, Score Vectors, and Fisher Informations).1. Forp∈
PT
n,simp with rootsu j =e iθj (θ1 <···< θ n < θ1 + 2π), define theunitary finite free
entropy,cotangent score vector, andunitary finite free Fisher information:
χT
n(p) :=
∑
1≤i<j≤n
log
⏐⏐⏐⏐2 sin θi −θj
2
⏐⏐⏐⏐= 1
2 log|Disc(p)| ≤ n
2 logn,(5)
Scot
j (θ) := 1
2
∑
k̸=j
cot θj −θk
2 ,Φ T
n(p) :=∥S cot(θ)∥2
2 =
n∑
j=1
(
Scot
j (θ)
)2.(6)
2. Forp∈P +
n,simp with rootsλj =e yj >0(y 1 <···< y n), define themultiplicative finite
free entropy,hyperbolic score vector,rawcoth-Fisher information, andCalogero–Moser
multiplicative Fisher information:
χ⊠
n(p) :=
∑
1≤i<j≤n
log
⏐⏐⏐⏐2 sinh yi −yj
2
⏐⏐⏐⏐= 1
2 log |Disc(p)|
(∏
j λj)n−1 ,(7)
Scoth
j (y) := 1
2
∑
k̸=j
coth yj −yk
2 = 1
2
∑
k̸=j
λj +λk
λj −λk
,(8)
Φcoth
n (p) :=∥S coth(y)∥2
2,Ψ ⊠
n(p) := Φcoth
n (p)− n(n2 −1)
12 .(9)
4

--- Page 5 ---
Note that the upper boundχT
n(p)≤ n
2 lognfollows immediately from Hadamard’s inequal-
ity applied to the Vandermonde matrixV(u)(since ∑n−1
k=0 |uk
j|2 =ngives|detV(u)| 2 ≤nn),
with equality if and only ifu1,...,u n are equidistant roots of unity, i.e.p(z) =zn −eiα.
Theorem 2.2(Heat Semigroups, Calogero–Sutherland Flows, Calogero–Moser Identities, and
Exact De Bruijn Identities).Letn≥2andt>0. Define theunitaryandmultiplicative heat
kernels
hT
t(z) :=
n∑
k=0
(−1)k
(
n
k
)
e−t
2 k(n−k)zn−k, h +
t (x) :=
n∑
k=0
(−1)k
(
n
k
)
e+ t
2 k(n−k)xn−k.(10)
Then:
1.Root Location and Semigroup Property:For allt,s>0,h T
t ∈PT
n,simp,h +
t ∈P+
n,simp,
hT
t ⊠T
n hT
s =hT
t+s, andh+
t ⊠n h+
s =h+
t+s. Moreover,hT
t(z)→z n + (−1)n ast→∞.
2.Calogero–Sutherland Root Dynamics:Withθ=z d
dz, the flowspT
t :=p⊠ T
n hT
t and
p+
t :=p⊠ nh+
t solve the PDEs∂tpT
t = 1
2
(
(θ−n
2 )2 −n2
4
)
pT
t and∂tp+
t =−1
2
(
(θ−n
2 )2 −n2
4
)
p+
t .
Their roots evolve by the deterministic Calogero–Sutherland systems
˙θj(t) =S cot
j (θ(t))onP T
n,˙y j(t) =S coth
j (y(t))onP +
n .(11)
3.Exact De Bruijn Identities:For allp∈P T
n,simp (resp.p∈P +
n,simp) andt≥0,
d
dtχT
n(pT
t) = ΦT
n(pT
t), d
dtχ⊠
n(p+
t ) = Φcoth
n (p+
t ) = Ψ⊠
n(p+
t ) + n(n2 −1)
12 .(12)
4.Exact Calogero–Moser Identities:For allp∈P T
n,simp andq∈P +
n,simp,
ΦT
n(p) = 1
2
∑
1≤i<j≤n
csc2
(θi −θj
2
)
−n(n2 −1)
12 =−2
∑
1≤i<j≤n
uiuj
(ui −uj)2 −n(n2 −1)
12 ≥0,
(13)
Ψ⊠
n(q) = 1
2
∑
1≤i<j≤n
csch2
(yi −yj
2
)
= 2
∑
1≤i<j≤n
λiλj
(λi −λj)2 >0,(14)
withΦ T
n(p) = 0if and only ifp(z) =z n −eiα for someα∈R.
Proof.We note that parts (1) and (2) build on the unitary/hyperbolic heat-flow framework
of Hall–Ho [6] and Kabluchko [8] together with classical Calogero–Sutherland root dynamics,
while parts (3) and (4) establish the unitary and multiplicative finite free De Bruijn identities
and the shifted Calogero–Moser Fisher informationΨ⊠
n in this setting.
(1)The semigroup identitieshT
t ⊠T
nhT
s =hT
t+s andh+
t ⊠nh+
s =h+
t+s are immediate from (1)
sincee ∓t
2 k(n−k)e∓s
2 k(n−k) =e∓t+s
2 k(n−k). ForhT
t ∈PT
n,simp, observe thathT
t(z)is the expected
characteristic polynomialE[det(zI−U t)]of Brownian motionU t onSU(n)(or equivalently,
rescaled Brownian motion onU(n)normalized to have unimodular determinant; see Hall–
Ho [6] and Kabluchko [8], who prove that all roots ofhT
t lie onS 1 and are strictly simple
for everyt >0, withh T
t(z)→z n + (−1)n ast→∞). Forh +
t ∈P +
n,simp, writeh +
t (x) =
e
t
8 n2 ∑n
k=0(−1)k(n
k
)
e−t
2 (k−n/2)2
xn−k; the Gaussian multiplier sequenceγk =e −t
2 (k−n/2)2
is a
strict Pólya–Schur multiplier sequence (generated by the Laguerre–Pólya functione−t
2 x2
with
strictlylog-concavecoefficientsγ 2
k >γk−1γk+1), whichmaps(x−1) n ∈P+
n intoP+
n,simp (strictly
simple positive real roots for everyt>0; see Borcea–Brändén [2]).
5

--- Page 6 ---
(2)On monomialsz n−k,(θ− n
2 )2zn−k = (n
2 −k) 2zn−k = (n2
4 −k(n−k))z n−k, confirming
both PDEs. Writingpt(z) = ∏n
j=1(z−zj(t))and evaluating the PDE at a simple rootz=zj(t)
uses
(θpt)(zj) =zjp′
t(zj),(θ 2pt)(zj) =zjp′
t(zj) +z2
jp′′
t(zj) =zjp′
t(zj)

1 +
∑
k̸=j
2zj
zj −zk

.
Since 2zj
zj−zk
= 1 + zj+zk
zj−zk
, we obtain
(
(θ− n
2 )2 −n2
4
)
pt
⏐⏐
z=zj
=zjp′
t(zj)

1−n+ (n−1) +
∑
k̸=j
zj +zk
zj −zk

=zjp′
t(zj)
∑
k̸=j
zj +zk
zj −zk
.
On the other hand, differentiatingpt(zj(t)) = 0gives∂ tpt(zj) + ˙zjp′
t(zj) = 0.
•Forp +
t withz j =e yj (˙zj =z j ˙yj):−z j ˙yjp′
t(zj) =− 1
2 zjp′
t(zj) ∑
k̸=j
zj+zk
zj−zk
, yielding˙yj =
1
2
∑
k̸=j coth yj−yk
2 =S coth
j (y).
•Forp T
t withz j =e iθj (˙zj =iz j ˙θj and eiθj+eiθk
eiθj−eiθk
=−icot θj−θk
2 ):−iz j ˙θjp′
t(zj) =
1
2 zjp′
t(zj) ∑
k̸=j(−i) cot θj−θk
2 , yielding ˙θj =S cot
j (θ).
(3)Differentiatingχ T
n(pT
t) = ∑
i<j log|2 sin θi−θj
2 |along ˙θi =S cot
i (θ)gives
d
dtχT
n(pT
t) =
∑
1≤i<j≤n
1
2 cot θi −θj
2 ( ˙θi−˙θj) =
n∑
i=1
˙θi

1
2
∑
j̸=i
cot θi −θj
2

=
n∑
i=1
(
Scot
i (θ)
)2 = ΦT
n(pT
t).
The exact same calculation withsinhandcothyields d
dtχ⊠
n(p+
t ) = Φcoth
n (p+
t ).
(4)Letc ij := zi+zj
zi−zj
for distinctz1,...,z n ∈C\{0}. Notice the universal three-variable
algebraic identity (verified in Lean 4,thm10_calogero_moser_triplet_identity):
cijcjk +cjkcki +ckicij =−1∀distincti,j,k,(15)
which follows directly by clearing denominators to(zi +zj)(zj +zk)(zk −zi) + cyc =−(zi −
zj)(zj −zk)(zk −zi). Expanding ∑n
i=1(1
2
∑
j̸=i cij)2 separates diagonal pairs (j=k) and
unordered triples{i,j,k}:
n∑
i=1

1
2
∑
j̸=i
cij


2
= 1
2
∑
i<j
c2
ij + 1
4
∑
{i,j,k}
2(−cijcjk −cjkcki −ckicij) = 1
2
∑
i<j
c2
ij + 1
2
(
n
3
)
.
Sincec 2
ij = 1 + 4zizj
(zi−zj)2 , summing1over all
(n
2
)
pairs yields
n∑
i=1

1
2
∑
j̸=i
cij


2
= 2
∑
i<j
zizj
(zi −zj)2 + 1
2
((
n
2
)
+
(
n
3
))
= 2
∑
i<j
zizj
(zi −zj)2 + n(n2 −1)
12 ,
using the combinatorial identity3n(n−1) +n(n−1)(n−2) =n(n 2 −1)(Lean 4,
thm11_calogero_moser_shift_combinatorial). Settingz j =λ j =e yj gives (14) im-
mediately (since 4λiλj
(λi−λj)2 = csch2 yi−yj
2 ). Settingz j =u j =e iθj givesc ij =−icot θi−θj
2 , so
ΦT
n(p) =− ∑
i(1
2
∑
j̸=i cij)2 =−2 ∑
i<j
uiuj
(ui−uj)2 −n(n2−1)
12 , which equals (13) since −4uiuj
(ui−uj)2 =
4
|ui−uj|2 = csc2 θi−θj
2 . Finally,Φ T
n(p) = 0⇐⇒S cot(θ) = 0⇐⇒ ˙θ= 0⇐⇒p⊠ T
n hT
t =pfor
allt>0⇐⇒a k(p) = 0for all1≤k≤n−1⇐⇒p(z) =z n −eiα.
6

--- Page 7 ---
3 Doubly Stochastic Jacobians, Score Intertwining, and Uni-
versal Monotonicity
Forp,q∈P T
n,simp with rootsuj =eiθj andvj =eiϕj, letr=p⊠ T
nq∈P T
n have rootswk =eiψk.
We first work on the open dense subsetUT :={(p,q)∈P T
n,simp ×PT
n,simp :p⊠ T
n q∈P T
n,simp}
(which is dense becauseDisc(p⊠T
n q)is a polynomial in the coefficients of(p,q)that does not
vanish identically: atq(z) = (z−1) n,p⊠ T
n q=p∈P T
n,simp, and hence in any neighborhood
of(p,(z−1) n)there are pairs inU T; in fact, Theorem 3.1(4) will immediately proveUT =
PT
n,simp ×PT
n,simp). OnUT, the rootswk are smooth functions of(θ,ϕ)by the implicit function
theorem, and we define the root-map Jacobian matricesJθ,Jϕ ∈R n×n by(J θ)kj = ∂ψk
∂θj
and
(Jϕ)kj = ∂ψk
∂ϕj
. DefineU+ :={(p,q)∈P +
n,simp ×P+
n,simp :p⊠ n q∈P +
n,simp}andJ y,Jz ∈R n×n
identically onU+ via(J y)kj = ∂wlog
k
∂yj
whereµ k =ewlog
k are the roots ofp⊠n q.
Theorem 3.1(Analytic Root-Map Jacobians, Doubly Stochasticity, Intertwining, and Uni-
versal Monotonicity).Letn≥2.
1.Closed-Form Jacobians:For(p,q)∈U T (resp.U+) withr=p⊠ T
n q(resp.p⊠ n q)
having simple rootsw1,...,w n,
(Jθ)kj =
uj
(p(z)
z−uj
⊠T
n q(z)
)⏐⏐⏐
z=wk
wkr′(wk) ,(J ϕ)kj =
vj
(
p(z)⊠ T
n
q(z)
z−vj
)⏐⏐⏐
z=wk
wkr′(wk) ,(16)
where degree-(n−1)factors are viewed as degree-npolynomials with leading coefficient0
under(1). The identical formula holds forJy,Jz onU+.
2.Doubly Stochasticity:BothJ θ,Jϕ (onUT) andJy,Jz (onU+) are entrywise nonnegative
(Jkj ≥0) and satisfyJ1=1and1 ⊤J=1 ⊤.
3.Exact Score Intertwining:OnU T andU+,
Scot(ψ) =JθScot(θ) =JϕScot(ϕ), S coth(wlog) =JyScoth(y) =JzScoth(z).(17)
4.Universal Simplicity, Fisher Information Monotonicity, and Entropy Mono-
tonicity:For everyn≥2and every(p,q)∈P T
n,simp ×PT
n,simp (resp.P+
n,simp ×P+
n,simp),
the convolutionp⊠ T
n qlies inP T
n,simp (resp.p⊠ n q∈P +
n,simp), and
ΦT
n(p⊠ T
n q)≤min
(
ΦT
n(p),Φ T
n(q)
)
, χ T
n(p⊠ T
n q)≥max
(
χT
n(p), χT
n(q)
)
,(18)
Φcoth
n (p⊠ n q)≤min
(
Φcoth
n (p),Φ coth
n (q)
)
,Ψ ⊠
n(p⊠ n q)≤min
(
Ψ⊠
n(p),Ψ ⊠
n(q)
)
.(19)
Proof. (1)Differentiatingp(z) = ∏
l(z−u l)withu j =e iθj gives ∂p
∂θj
(z) =−iu j
p(z)
z−uj
. By
linearity of⊠T
n inp, ∂r
∂θj
(z) =−iuj( p(z)
z−uj
⊠T
nq)(z). Implicit differentiation ofr(eiψk) = 0yields
iwkr′(wk)∂ψk
∂θj
+ ∂r
∂θj
(wk) = 0, giving (16). OnU +,u j =e yj replacesiby1on both sides,
yielding the identical expression.
(2) Row sums:Rotatingp(z)↦→p(e −iαz)(resp. scalingp(x)↦→e nαp(e−αx)) shifts every
angleθj ↦→θj+α(resp.y j ↦→yj+α) and shifts every output angleψk ↦→ψk+α; differentiating
atα= 0yieldsJ θ1=1.Column sums:Sincea n(r) =a n(p)an(q), ∑n
k=1 ψk ≡∑n
j=1 θj +∑n
j=1 ϕj (mod 2π)(and exact equality onP+
n ); differentiating with respect toθj gives1 ⊤Jθ =
1⊤.
7

--- Page 8 ---
Entrywise nonnegativity (Jθ ≥0onU T):Fix(p,q)∈U T andj∈{1,...,n}. For complex
tnear0, perturb the single rootu j tou j(t) :=ujeit while keeping allul (l̸=j) and all roots
v1,...,v n ofqfixed, and letp t(z) := (z−u jeit) ∏
l̸=j(z−ul). Sincer=p⊠ T
nqhas simple roots
w1,...,w n ∈S 1, by the holomorphic implicit function theorem the rootswk(t)ofr t :=pt⊠T
nq
are analytic in a neighborhood oft= 0with
wk(t) =wkexp
(
it(Jθ)kj +O(t2)
)
=wk
(
1 +it(Jθ)kj +O(t2)
)
.
Now evaluate along the positive imaginary axist=iδ(δ >0small). Then|u j(iδ)|=e −δ <1,
while|ul|= 1(l̸=j) and|v m|= 1for allm. Thus every root ofp iδ and every root ofqlies in
the closed unit diskD. By Szegő’s Composition Theorem [14] applied to the circular regionD
(since D·D= D), every rootwk(iδ)ofr iδ =piδ ⊠T
n qsatisfies|w k(iδ)|≤1. Comparing with
the Taylor expansion att=iδ,
|wk(iδ)|=
⏐⏐1−δ(J θ)kj +O(δ2)
⏐⏐= 1−δ(J θ)kj +O(δ2)≤1
for all sufficiently smallδ >0, which forces(Jθ)kj ≥0immediately! By symmetry,(J ϕ)kj ≥0.
Entrywise nonnegativity (Jy ≥0onU +):Fix(p,q)∈U + andj∈{1,...,n}, and perturb
uj ↦→ujet for complextnear0, sow k(t) =w k(1 +t(Jy)kj +O(t2)). Att=iδ(δ∈(0,π/2)
small),Im(u jeiδ) =u j sinδ >0, so all roots ofp iδ lie in the closed upper half-plane H+
while all roots ofqlie inR >0. Since H+ is a circular region inˆCinvariant under multiplica-
tion byR >0 (H+ ·R >0 = H+), Szegő’s Composition Theorem [14] implieswk(iδ)∈ H+, i.e.
Im(wk(iδ)) =δw k(Jy)kj +O(δ2)≥0for smallδ >0. Becausew k >0, this forces(J y)kj ≥0,
and symmetrically(Jz)kj ≥0.
(3)Because⊠ T
n is associative and commutative,(p⊠ T
n hT
t)⊠ T
n q= (p⊠ T
n q)⊠ T
n hT
t =
p⊠ T
n (q⊠ T
n hT
t). Differentiating the simple output root vectorψ(t)att= 0onU T by the
chain rule and substituting the Calogero–Sutherland velocities (11) from Theorem 2.2(2) gives
Scot(ψ) =J θScot(θ) =J ϕScot(ϕ)immediately. The identical argument withh+
t onU+ yields
Scoth(wlog) =JyScoth(y) =JzScoth(z).
(4)Every entrywise nonnegative doubly stochastic matrixJsatisfies∥J∥ 2→2 = 1(by
Birkhoff–von Neumann convexity). Hence onUT,
ΦT
n(p⊠ T
n q) =∥JθScot(θ)∥2
2 ≤∥S cot(θ)∥2
2 = ΦT
n(p),
and symmetricallyΦ T
n(p⊠ T
n q)≤Φ T
n(q). Now let(p,q)∈P T
n,simp ×PT
n,simp bearbitrary. Since
UT is dense inPT
n,simp ×PT
n,simp, choose a sequence(pm,qm)∈U T converging to(p,q). Then
rm :=pm ⊠T
n qm →r:=p⊠ T
n q, and by (13),
1
2
∑
1≤i<j≤n
csc2

ψ(m)
i −ψ(m)
j
2

= ΦT
n(rm)+n(n2 −1)
12 ≤Φ T
n(pm)+n(n2 −1)
12 −→Φ T
n(p)+n(n2 −1)
12 <∞.
Thus no two roots ofr m can coalesce in the limit, proving thatr=p⊠ T
n qhas strictly
simple roots (r∈P T
n,simp, i.e.UT =PT
n,simp ×PT
n,simp) and that (18) forΦT
n holds on all of
PT
n,simp×PT
n,simp. The identical density-and-compactness argument using (14) andΦcoth
n (pm⊠n
qm)≤Φ coth
n (pm)provesU + =P+
n,simp ×P+
n,simp and (19) on all ofP+
n,simp ×P+
n,simp. Finally, for
unitary entropy monotonicity, applyΦT
n((p⊠T
nq)⊠ T
nhT
t) = ΦT
n((p⊠T
nhT
t)⊠T
nq)≤Φ T
n(p⊠T
nhT
t)
for allt≥0and integrate fromt= 0to∞using Theorem 2.2(3) andlim t→∞χT
n(pT
t) = n
2 logn:
n
2 logn−χ T
n(p⊠ T
n q) =
∫∞
0
ΦT
n
(
(p⊠ T
n q)⊠ T
n hT
t
)
dt≤
∫∞
0
ΦT
n(p⊠ T
n hT
t)dt= n
2 logn−χ T
n(p),
whenceχ T
n(p⊠ T
n q)≥χ T
n(p)and symmetricallyχ T
n(p⊠ T
n q)≥χ T
n(q).
8

--- Page 9 ---
4 Sharp Unitary and Multiplicative Finite Free Cramér–Rao
Inequalities
In classical and additive finite free probability, the Cramér–Rao inequality lower-bounds Fisher
information by inverse variance [4]. On the circleS1, the natural measure of dispersion is the
circular variance1−|a 1(p)|2 = 1−
⏐⏐1
n
∑n
j=1 eiθj
⏐⏐2 ∈[0,1].
Theorem 4.1(Sharp Unitary and Multiplicative Finite Free Cramér–Rao Inequalities).Let
n≥2.
1. For everyp∈P T
n,simp with circular meana1(p) = 1
n
∑n
j=1 eiθj,
ΦT
n(p)≥ n(n−1) 2
4
|a1(p)|2
1−|a 1(p)|2 .(20)
Equality holds identically on all ofPT
2 , and the constantn(n−1)2
4 is sharp for everyn≥2
in the small-angle Hermite limit|a1(p)|→1.
2. For everyp∈ P+
n,simp with rootsλ 1,...,λ n >0, mean ¯λ= 1
n
∑n
j=1 λj, and empirical
varianceVar(λ) = 1
n
∑n
j=1(λj −¯λ)2,
Φcoth
n (p)≥ n(n−1) 2
4
¯λ2
Var(λ).(21)
Proof. (1)Rotating all roots by−arga 1(p)preserves bothΦ T
n(p)and|a 1(p)|, so we may
assumea 1(p) = 1
n
∑n
j=1 cosθj =|a 1(p)|≥0and ∑n
j=1 sinθj = 0. Symmetrizing over pairs
(j,k)and using the elementary identitycot θj−θk
2 (sinθj −sinθ k) = 2 cos θj−θk
2 cos θj+θk
2 =
cosθj + cosθk, we obtain
n∑
j=1
Scot
j (θ) sinθj = 1
4
∑
j̸=k
cot θj −θk
2 (sinθj −sinθ k) = n−1
2
n∑
j=1
cosθj = n(n−1)
2 |a1(p)|.
(22)
By Cauchy–Schwarz onRn,
n2(n−1) 2
4 |a1(p)|2 =


n∑
j=1
Scot
j (θ) sinθj


2
≤Φ T
n(p)
n∑
j=1
sin2 θj.
Finally, by Cauchy–Schwarz on∑n
j=1 cosθj =n|a 1(p)|, we have ∑n
j=1 cos2 θj ≥n|a 1(p)|2,
hence∑n
j=1 sin2 θj =n−∑n
j=1 cos2 θj ≤n(1−|a1(p)|2)(Lean4,thm14_cramer_rao_variance_bound).
Dividing yields (20).
Forn= 2with rootse ±iα,|a 1|= cosαandΦ T
2 = 1
2 cot2 α= 2·12
4
|a1|2
1−|a1|2 , so equality
holds everywhere onPT
2 . For generaln≥2, takeu j =e iεxj wherex 1,...,x n are the roots
of the monic probabilists’ Hermite polynomialHen(x) =x n −
(n
2
)
xn−2 +···, which satisfies
He′′
n(x)−xHe ′
n(x) +nHe n(x) = 0. At each rootxj, the additive score isSR
j (x) = He′′
n(xj)
2He′
n(xj) =
1
2 xj, and ∑n
j=1 x2
j = 2
(n
2
)
=n(n−1), givingΦ R
n(Hen) = 1
4
∑n
j=1 x2
j = n(n−1)
4 . Asε→0 +,
ΦT
n(pε) = n(n−1)
4ε2 +O(1)whilea 1(pε) = 1− ε2
2n
∑n
j=1 x2
j +O(ε4) = 1− n−1
2 ε2 +O(ε4), hence
1−|a 1(pε)|2 = (n−1)ε 2 +O(ε4)andΦ T
n(pε)1−|a1(pε)|2
|a1(pε)|2 →n(n−1)2
4 , proving exact sharpness for
everyn≥2.
9

--- Page 10 ---
(2)OnP +
n,simp, the analogous pairing identity is
n∑
j=1
Scoth
j (y)λj = 1
4
∑
j̸=k
λj +λk
λj −λk
(λj −λk) = n−1
2
n∑
j=1
λj = n(n−1)
2
¯λ.
Because∑n
j=1 Scoth
j (y) = 0, wemayreplaceλ j byλj−¯λontheleft-handside. Cauchy–Schwarz
gives n2(n−1)2
4
¯λ2 ≤Φ coth
n (p) ∑n
j=1(λj −¯λ)2 =nVar(λ)Φ coth
n (p), proving (21).
5 The Schur–Cohn–Bézoutian Bridge and Exact Unitary Stam
forn∈{2,3,4}
LetP:=I n −1
n11⊤ be the orthogonal projection onto1⊥ ⊂R n. We first record the exact
four-line bridge from Jacobian contraction to Unitary Stam.
Lemma 5.1(Contraction Implies Unitary Stam).For anyp,q∈P T
n,simp withΦ T
n(p),Φ T
n(q)>
0, if the root-map Jacobians satisfy the operator contraction
P
(
JθJ⊤
θ +JϕJ⊤
ϕ
)
P⪯P,(23)
then theUnitary Finite Free Stam Inequalityholds:
ΦT
n(p⊠T
nq)
(
ΦT
n(p)+ΦT
n(q)
)
≤Φ T
n(p)ΦT
n(q),equivalently 1
ΦTn(p⊠ Tn q) ≥ 1
ΦTn(p)+ 1
ΦTn(q) ,
(24)
under the standard convention1/0 = +∞whenp⊠ T
n qis equidistant (ΦT
n(p⊠ T
n q) = 0).
Proof.IfΦ T
n(p⊠T
nq) = 0, then (24) holds trivially. Otherwise∥Scot(ψ)∥2 >0. SinceS cot(ψ)∈
1⊥ andS cot(ψ) =J θScot(θ) =J ϕScot(ϕ)(Theorem 3.1), for anyα,β >0withα+β= 1,
Cauchy–Schwarz inR2n yields
∥Scot(ψ)∥2
2 =
⟨
Scot(ψ), αJθScot(θ) +βJϕScot(ϕ)
⟩
=α
⟨
J⊤
θ Scot(ψ), Scot(θ)
⟩
+β
⟨
J⊤
ϕ Scot(ψ), Scot(ϕ)
⟩
≤
√
∥J⊤
θ Scot(ψ)∥2
2 +∥J⊤
ϕ Scot(ψ)∥2
2
√
α2ΦTn(p) +β2ΦTn(q)
≤∥S cot(ψ)∥2
√
α2ΦTn(p) +β2ΦTn(q),
wherethelastinequalityuses(23). Settingα= ΦT
n(q)
ΦTn(p)+ΦTn(q) andβ= ΦT
n(p)
ΦTn(p)+ΦTn(q) yieldsΦ T
n(p⊠T
n
q)≤ ΦT
n(p)ΦT
n(q)
ΦTn(p)+ΦTn(q) (verified constructively in Lean 4,thm12_stam_optimal_weight_identity
andthm13_stam_from_contraction), which is (24).
We now unveil the central algebraic discovery of this paper: onS 1, the operator in-
equality (23) transforms identically into aroot-freepositive semidefiniteness condition on the
classical Schur–Cohn matrix [3] of the normalized derivativep′(z)/n.
For anyp∈P T
n with normalized coefficientsak = (−1)kck(p)/
(n
k
)
, letf(z) := 1
np′(z) =∑n−1
k=0 (−1)k(n−1
k
)
akzn−1−k (note thatfshares the exact same normalized coefficients
a0,...,a n−1, so(p⊠ T
n q)′/n= (p ′/n)⊠ T
n−1 (q′/n)!). By the Gauss–Lucas theorem, all
roots offlie in the closed unit diskD, so its(n−1)×(n−1)Schur–Cohn matrix
B(f) ij :=
min(i,j)∑
r=0
(
ci−r(f)cj−r(f)− cn−1−i+r(f)cn−1−j+r(f)
)
(0≤i,j≤n−2)(25)
is Hermitian positive semidefinite:B(p′/n)⪰0(and strictly positive definite iffp∈P T
n,simp).
10

--- Page 11 ---
Theorem 5.2(The Schur–Cohn–Bézoutian Bridge Theorem — Alln≥2).Letp,q∈P T
n,simp
with rootsu,v∈(S 1)n and normalized coefficientsak,bk, and letr=p⊠ T
n qhave roots
w∈(S 1)n. Define then×nLagrange coefficient matrixCu whosej-th column contains the co-
efficients ofzn−1,...,z 0 inuj
p(z)
z−uj
, and letDa := diag(a1,...,a n−1),Db := diag(b1,...,b n−1).
Then:
1.Vandermonde–Lagrange Factorization:LettingW w :=C −1
w (whose(k,m)entry is
wn−m
k
wkr′(wk) ), ˜Da := diag(a1,...,a n), and ˜Db := diag(b1,...,b n),
Jθ =Ww ˜DbCu, J ϕ =Ww ˜DaCv.(26)
2.Exact Bézoutian–Schur–Cohn Identity:Then×ncovariance BézoutianC uPC∗
u has
identically zero last row and last column, and its leading(n−1)×(n−1)blockKp satisfies,
for all1≤m,l≤n−1,
(Kp)ml = (−1)l−m
min(m,l)∑
d=max(1,m+l−n)
(n−m−l+ 2d)
(
n
m−d
)(
n
l−d
)
(
am−dal−d −amal
)
(27)
=nB(p ′/n)m−1,l−1
=n(−1) l−m
min(m−1,l−1)∑
r=0
(
n−1
m−1−r
)(
n−1
l−1−r
)
(
am−1−ral−1−r −am−ral−r
)
.
(28)
In particular,Kp =nB(p ′/n)⪰0.
3.Exact Superadditivity Equivalence:Define the(n−1)×(n−1)Hermitian matrix
∆K(p,q) :=K p⊠Tnq −DbKpD∗
b −DaKqD∗
a
=n
(
B((p⊠ T
n q)′/n)−D bB(p′/n)D∗
b −DaB(q′/n)D∗
a
)
.
(29)
Then∆ K(p,q)admits the exact bilinearly factorized entry formula
∆K(p,q) ml = (−1)l−m
min(m,l)∑
d=max(1,m+l−n)
(n−m−l+ 2d)
(
n
m−d
)(
n
l−d
)
×
(
am−dal−d −amal
)(
bm−dbl−d −bmbl
)
,
(30)
and∆ K(p,q)⪰0onC n−1 implies the Jacobian contractionP(JθJ⊤
θ +JϕJ⊤
ϕ )P⪯P(with
equivalence on the real-conjugate subspaceW∗
w1⊥).
Proof. (1)By (1), convolving a degree-(n−1)polynomial ∑n
m=1 fmzn−m withq(z)multiplies
fm bybm. Applying this touj
p(z)
z−uj
(whose coefficient vector is columnjofCu) and evaluating
atwk divided bywkr′(wk)gives (26). Moreover,∑n
m=1(Ww)km(Cw)mj =
wj(r(z)/(z−wj))|z=wk
wkr′(wk) =
δkj, soWw =C −1
w .
(2)Consider the Hermitian matrixHu :=CuC∗
u. Its bivariate generating polynomial is
n∑
m,l=1
(Hu)mlzn−m¯ζn−l =
n∑
j=1
p(z)p(ζ)
(z−u j)(¯ζ−u −1
j ) =
(
zp′(z)− n
2 p(z)
)
p(ζ) +p(z)
(
ζp′(ζ)− n
2 p(ζ)
)
z¯ζ−1 ,
11

--- Page 12 ---
by the exact partial-fraction identity 1
(z−uj)(¯ζ−u−1
j ) = 1
z¯ζ−1
(uj
z−uj
+
¯ζ
¯ζ−u−1
j
)
together with
∑n
j=1
uj
z−uj
= zp′(z)
p(z) −nand ∑n
j=1
¯ζ
¯ζ−u−1
j
=
¯ζp′(ζ)
p(ζ) . Writingp(z) = ∑n
r=0 crzn−r, dividing the
numerator byz¯ζ−1, and extracting the coefficient ofzn−m¯ζn−l yields
(Hu)ml =
m−1∑
r=0
(n−l+m−2r)c rcr+l−m (1≤m≤l≤n).
Noticethatforanyindexrwithr+l−m≤nandr>n−l, settingr ′:=n−r−l+mpairsrwith
r′∈{n−l+1,...,m−1}; by self-inversivity ck = (−1)ncncn−k we havecrcr+l−m =cr′cr′+l−m
while(n−l+m−2r ′) =−(n−l+m−2r), so all terms withr>n−lcancel pairwise identically
(and the middle term2r=n−l+m, when integer, has weight0). Settingd:=m−rtherefore
restricts the sum symmetrically tomax(1,m+l−n)≤d≤min(m,l):
(Hu)ml =
min(m,l)∑
d=max(1,m+l−n)
(n−m−l+ 2d)c m−d(p)cl−d(p).
Note thatK p =C uPC∗
u ⪰0is already immediate by Hermitian congruence; we now
identifyK p explicitly withnB(p ′/n). Next, the vectorg u :=C u1has entries(g u)m =
coeffn−m
(∑
j uj
p(z)
z−uj
)
= coeff n−m
(
zp′(z)−np(z)
)
=−mc m(p) =−m(−1) m(n
m
)
am. Setting
p(z) = (z−1) n (ak ≡1, whereC u1spans the rank-1 matrixH u = 1
ngug∗
u) proves the exact
binomial identity
min(m,l)∑
d=max(1,m+l−n)
(n−m−l+ 2d)
(
n
m−d
)(
n
l−d
)
= ml
n
(
n
m
)(
n
l
)
.(31)
Subtracting 1
n(gug∗
u)ml = (−1) l−mml
n
(n
m
)(n
l
)
amal from(H u)ml therefore yields (27) for
CuPC∗
u =Hu −1
ngug∗
u. Notice that(Cu)nj =uj(−1)n−1 ∏
s̸=j us = (−1)n−1an is independent
ofj, so then-th row and column ofCuPC∗
u vanish identically.
To proveKp =nB(p ′/n)in (28), substitute self-inversivity an−1−i+r = anai−r+1 and(n−1
n−1−s
)
=
(n−1
s
)
into (25) to get the second equality of (28). Now compare the coefficients of
asat in (27) and innB(p′/n)m−1,l−1 (form≤l, settingt−s=l−m≥0): in (27),a sat appears
with weight(n−(l−m)−2s)
(n
s
)(n
t
)
for0≤s≤m−1; innB(p ′/n)m−1,l−1, the telescoping
sum ∑m−1
r=0
(n−1
m−1−r
)(n−1
l−1−r
)
(am−1−ral−1−r −am−ral−r)givesa sat (s<m) the coefficient
n
[(
n−1
s
)(
n−1
t
)
−
(
n−1
s−1
)(
n−1
t−1
)]
=n
(
n
s
)(
n
t
)[(n−s)(n−t)
n2 −st
n2
]
= (n−s−t)
(
n
s
)(
n
t
)
,
which equals(n−(l−m)−2s)
(n
s
)(n
t
)
identically! And fors=m,t=l, the coefficient is
−n
(n−1
m−1
)(n−1
l−1
)
=−ml
n
(n
m
)(n
l
)
, matching the−amal term in (27) via (31)!
(3)UsingJ θP=PJ θ (sinceJ θ is doubly stochastic) andJθ =C −1
w ˜DbCu, conjugating
P(I−J θJ⊤
θ −JϕJ⊤
ϕ )PbyC w on the left andC∗
w on the right yields
CwP(I−J θJ⊤
θ −JϕJ⊤
ϕ )PC∗
w =CwPC∗
w −˜Db(CuPC∗
u) ˜D∗
b −˜Da(CvPC∗
v) ˜D∗
a,
whosen-th row and column vanish identically and whose leading(n−1)×(n−1)block
is precisely∆ K(p,q). Finally, substituting (27) into (29) and applying the scalar algebraic
identity(αβ−α 0β0)−β 0(α−α 0)−α 0(β−β 0) = (α−α 0)(β−β 0)to each summandd
yields (30).
12

--- Page 13 ---
We now extract the universal rank-2 Schur product kernelUn ⪰0and prove∆ K(p,q)⪰0
unconditionally forn∈{2,3,4}.
Theorem 5.3(Universal Rank-2 Schur Kernel, Boundary Annihilation, and Exact Unitary
Stam forn∈{2,3,4}).
1.Universal Rank-2 Kernel and Boundary Annihilation (alln≥3):Define the
(n−1)×(n−1)real symmetric matrix
(Un)ml := (−1)l−m
n
(n−1
m−1
)(n−1
l−1
)
(
1 + n
n−2
(m−1)(l−1)
(n−m)(n−l)
)
(1≤m,l≤n−1).(32)
ThenU n = 1
nv1v⊤
1 + 1
n−2 v2v⊤
2 ⪰0has exact rank2(with(v 1)m = (−1)m
(n−1
m−1) and(v 2)m =
(−1)m(m−1)
(n−m)(n−1
m−1)). Moreover, for allp,q∈P T
n, the Hadamard residual
Rn(p,q) := ∆ K(p,q)−U n ◦Kp ◦Kq (33)
vanishes identically on the entire boundary:Rn(p,q) ml = 0wheneverm∈{1,n−1}or
l∈{1,n−1}.
2.Unconditional Unitary Finite Free Stam forn∈{2,3,4}:For everyn∈{2,3,4}
and allp,q∈P T
n,simp, we have∆K(p,q)⪰0,P(J θJ⊤
θ +JϕJ⊤
ϕ )P⪯P, and therefore
1
ΦTn(p⊠ Tn q) ≥ 1
ΦTn(p) + 1
ΦTn(q) .(34)
Specifically:
•(n= 2):∆ K(p,q) = 2(1−|a 1|2)(1−|b 1|2)≥0. In addition,Φ T
2 obeys theexact
super-additive Stam identityandexact Compact Unitary EPI(ET
2 (p) :=|Disc(p)|/4 =
sin2 α):
1
ΦT
2 (p⊠ T
2 q) = 1
ΦT
2 (p)+ 1
ΦT
2 (q) + 1
2 ΦT
2 (p) ΦT
2 (q) ,1−E T
2 (p⊠T
2 q) =
(
1−ET
2 (p)
)(
1−ET
2 (q)
)
.
(35)
•(n= 3):R 3(p,q)≡0, so∆ K(p,q) =U 3 ◦Kp ◦Kq ⪰0by the Schur Product Theorem
(withU 3 =
(1/3−1/6
−1/6 1/3
)
≻0). Moreover, normalizinga 3 = 1,Φ T
3 has the exact closed
rational form
ΦT
3 (a1) = 6|a2
1 −a1|2
(1−|a 1|2)2 −4|a 2
1 −a1|2 .(36)
•(n= 4):R 4(p,q) =R 4(p,q) 22 e2e⊤
2 is supported on the single interior entry(2,2),
where (settingxk := 1−|a k|2,y k := 1−|b k|2)
24R4(p,q) 22 = 16(9x2 −8x1)(4y1 −3y2) + 64y1(4x1 −3x2)≥0,(37)
sinceKp[2,2] = 4(9x2 −8x1)≥0and4x 1 −3x2 = 1−4|a 1|2 + 3|a2|2 ≥0by the exact
degree-4 unit-circle sum-of-squares identity
1−4|a 1|2 + 3|a2|2 = 1
24
(⏐⏐(u1 −u2)(u3 −u4)
⏐⏐2
+
⏐⏐(u1 −u3)(u2 −u4)
⏐⏐2 +
⏐⏐(u1 −u4)(u2 −u3)
⏐⏐2)
≥0.
(38)
Hence∆ K(p,q) =U 4 ◦Kp ◦Kq +R4(p,q) 22 e2e⊤
2 ⪰0by the Schur Product Theorem.
13

--- Page 14 ---
Proof. (1)The rank-2 Gram decompositionU n = 1
nv1v⊤
1 + 1
n−2 v2v⊤
2 ⪰0is immedi-
ate from (32) sincev 1 andv 2 are linearly independent forn≥3(verified in Lean 4,
thm19_Un_rank2_kernel_nonneg). For boundary annihilation, observe from (27) and (30)
that wheneverm= 1(for any1≤l≤n−1), the summation rangemax(1,1 +l−n)≤d≤
min(1,l)collapses to thesingleindexd= 1! Thus(K p)1l = (−1)l−1W1(1,l)(a0al−1 −a1al),
(Kq)1l = (−1)l−1W1(1,l)(b0bl−1 −b1bl), and(∆K)1l = (−1)l−1W1(1,l)(a0al−1 −a1al)(b0bl−1 −
b1bl), whereW1(1,l) = (n−l+ 1)
(n
0
)(n
l−1
)
=n
(n−1
l−1
)
. Multiplying directly (without dividing
by(Kp)1l or(K q)1l), since(Un)1l = (−1)l−1
n(n−1
l−1 ) = (−1)l−1
W1(1,l) , we have
(Un)1l(Kp)1l(Kq)1l = (−1)l−1W1(1,l)
(
a0al−1 −a1al
)(
b0bl−1 −b1bl
)
= (∆K)1l,
soRn(p,q) 1l = 0identically for all1≤l≤n−1. Similarly, whenm=n−1and1≤l≤n−1,
the summation rangemax(1,l−1)≤d≤lcontains at most the two indicesd=l−1(for
l≥2) andd=l. Ford=l−1, we havem−d=n−landl−d= 1, so by self-inversivity (4),
am−dal−d −amal =an−la1 −an−1al = (anal)a1 −(ana1)al ≡0.
Thus only the single termd=lsurvives atm=n−1, with binomial weightW l(n−1,l) =
(n−(n−1)−l+ 2l)
( n
n−1−l
)(n
0
)
= (l+ 1)
(n
l+1
)
=n
(n−1
l
)
. Meanwhile, substitutingm=n−1
into (32) (using
(n−1
n−2
)
=n−1,(n−l) +n(l−1) = (n−1)l, and n−l
l
(n−1
l−1
)
=
(n−1
l
)
) gives
(Un)n−1,l = (−1)l−(n−1)
n(n−1)
(n−1
l−1
)
(
1 + n(l−1)
n−l
)
= (−1)l−(n−1)
n(n−1)
(n−1
l−1
)·(n−1)l
n−l = (−1)l−(n−1)
n
(n−1
l
) ,
so(Un)n−1,l(Kp)n−1,l(Kq)n−1,l = (∆K)n−1,l directly without division! HenceRn(p,q) n−1,l = 0
for all1≤l≤n−1, and by Hermitian symmetryR n(p,q) ml = 0on the entire boundary
m∈{1,n−1}orl∈{1,n−1}for alln≥3.
(2)SinceK p =nB(p ′/n)⪰0,K q =nB(q ′/n)⪰0, andU n ⪰0, the Schur Product
Theorem [12] impliesUn ◦Kp ◦Kq ⪰0for everyn≥3.
•Forn= 2, (30) is the1×1scalar2(1−|a 1|2)(1−|b 1|2)≥0. Writingx= cos 2 α=|a 1|2,
y= cos 2 β=|b 1|2, we havez= cos 2 γ=xyandΦ T
2 (p) = x
2(1−x) , whence 2(1−xy)
xy =
2(1−x)
x + 2(1−y)
y + 1
2
2(1−x)
x
2(1−y)
y (Lean 4,thm07_n2_unitary_super_stam), and1−sin 2 γ=
cos2 αcos 2 β= (1−sin 2 α)(1−sin 2 β)(Lean 4,thm09_n2_compact_unitary_epi).
•Forn= 3, thematrix size is2×2, so every entry belongsto the boundary{1,2}; henceR3 ≡
0and∆ K =U3 ◦Kp◦Kq ⪰0immediately (withU 3 ⪰0verified in Lean 4,thm15_U3_psd).
To derive (36), recall that for any cubic with elementary symmetric polynomialse1,e2,e3,
Disc(p) =e2
1e2
2 −4e3
1e3 −4e3
2 +18e1e2e3 −27e2
3 and2 ∑
i<j
uiuj
(ui−uj)2 = 2e3
1e3+2e3
2−18e1e2e3+54e2
3
Disc(p) .
Substitutinge 1 = 3a1,e 2 = 3a1,e 3 = 1givesDisc(p) =−27
(
(1−|a 1|2)2 −4|a2
1 −a1|2)
and−2 ∑
i<j
uiuj
(ui−uj)2 −2 = 2(a3
1+a13−3|a1|2+1)
(1−|a1|2)2−4|a2
1−a1|2 −2 = 6|a2
1−a1|2
(1−|a1|2)2−4|a2
1−a1|2 , since|a2
1 −a1|2 =
|a1|4 +|a1|2 −a3
1 −a13.
•Forn= 4, the matrix size is3×3, so by part (1) every entry ofR 4(p,q)vanishes except
(2,2). From (27) and (30) withm=l= 2,K p[2,2] = 32(x2 −x1) + 4x2 = 4(9x2 −8x1)≥
0(sinceK p ⪰0), and∆ K[2,2] = 32(x 2 −x 1)(y2 −y 1) + 4x2y2. Since(U 4)22 = 1
24 ,
expanding24(∆ K[2,2]−1
24 Kp[2,2]Kq[2,2])givestheexactpolynomialidentity(37)(verified
constructively in Lean 4,thm18_n4_residual_nonneg, alongsidethm17_U4_rank2_psdfor
U4 ⪰0). Finally, multiplying (38) by24and expanding with uj =u −1
j confirms (38)
identically (verified zero-float in SymPy), proving4x1 −3x2 ≥0and4y 1 −3y2 ≥0, hence
R4(p,q) 22 ≥0and∆ K(p,q)⪰0.
Applying Theorem 5.2(3) and Lemma 5.1 completes the proof of (34) forn∈{2,3,4}.
14

--- Page 15 ---
6 The Curvature Trichotomy and Universal Breakdown of Ja-
cobian Contraction onP+
n
Given the striking success of Jacobian contraction on bothPR
n [4] andPT
n (Section 5), one
might naturally expectP(JyJ⊤
y +JzJ⊤
z )P⪯Pto hold onP +
n as well. We now prove that the
exact opposite is true: Jacobian contraction breaks downeverywhereonP+
n ×P+
n forevery
n≥2, governed by a sharp three-way curvature trichotomy.
Theorem 6.1(Universal Breakdown of Jacobian Contraction onP +
n and Curvature Tri-
chotomy).Letn≥2.
1.Universal No-Go onP+
n (alln≥2):Foreverypair(p,q)∈P +
n,simp×P+
n,simp with roots
u,v∈R n
>0, output rootsw∈R n
>0 ofp⊠ nq, and centered root vectorv0 :=w−¯w1∈1 ⊥\{0},
the root-map JacobiansJy,Jz satisfy
J⊤
y v0 =b1(u−¯u1), J ⊤
z v0 =a1(v−¯v1),(39)
and the exact negative quadratic form identity
∥v0∥2
2 −∥J⊤
y v0∥2
2 −∥J⊤
z v0∥2
2 =−n(n−1)(a 2
1 −a2)(b2
1 −b2)<0.(40)
Consequently, for everyn≥2and every(p,q)∈P +
n,simp ×P+
n,simp,
λmax
(
P
(
JyJ⊤
y +JzJ⊤
z
)
P
)
≥1 + (a2
1 −a2)(b2
1 −b2)
a2
1b2
1 −a2b2
>1.(41)
2.Dual Positive Contraction onP T
n (alln≥2):OnP T
n,simp ×PT
n,simp, the complex
centered root vectorv0 :=w−¯w1∈C n∩1 ⊥ satisfies the exact dual identity with opposite
sign:
∥v0∥2
2 −∥J⊤
θ v0∥2
2 −∥J⊤
ϕ v0∥2
2 = +n(1−|a 1|2)(1−|b 1|2)>0.(42)
3.Exactn= 2Curvature Trichotomy and Multiplicative Super-Stam:Forn= 2,
lettingJ 1,J2 be the root-map Jacobians on1⊥,
1−
(
∥J1|1⊥∥2 +∥J2|1⊥∥2)
=



+sin2 αsin 2 β
sin2 γ >0onP T
2 (curvature+ 1),
0onP R
2 (curvature0),
−sinh2 αsinh 2 β
sinh2 γ <0onP +
2 (curvature−1),
(43)
wherecosγ= cosαcosβonS 1 andcoshγ= coshαcoshβonR >0. Paradoxically, despite
the breakdown(43)onP +
2 , the Calogero–Moser multiplicative Fisher informationΨ⊠
2 obeys
the exact super-additive Stam identity
1
Ψ⊠
2 (p⊠ 2 q) = 1
Ψ⊠
2 (p) + 1
Ψ⊠
2 (q) + 1
2 Ψ⊠
2 (p) Ψ⊠
2 (q) .(44)
Proof. (1)By (1), ∑n
k=1 wk =na 1b1 = 1
n(∑
j uj)(∑
j vj). Differentiating with respect to
yj = loguj (using ∂uj
∂yj
=uj and ∂wk
∂yj
=wk(Jy)kj) gives∑n
k=1 wk(Jy)kj =b1uj, i.e.J⊤
y w=b 1u.
SinceJ ⊤
y 1=1and¯w=a 1b1 =b 1 ¯u, subtracting¯w1=b1 ¯u1givesJ⊤
y v0 =b 1(u−¯u1), and
15

--- Page 16 ---
0 0.2 0.4 0.6 0.8 1 1.2
−1
−0.5
0
0.5
Contraction (≤1)
Breakdown (>1)
Half-separationα=β
1−(∥J 1|1⊥∥2 +∥J2|1⊥∥2)
(a)n= 2Curvature Trichotomy
S1 (+1) R(0) R>0 (−1)
0 0.2 0.4 0.6 0.80
10
20
30
exact eq. (n= 2)
Circular concentration|a1(p)|2
Unitary Cramér–Rao boundΦT
n
(b) Sharp Unitary Cramér–Rao
n= 2( 1
2 ) n= 3(3) n= 4(9)
Figure 1:(a)The exactn= 2curvature trichotomy of Theorem 6.1(3) evaluated atα=
β: positive contraction onS 1 (+ sin2 α/(1 + cos2 α)>0), exact zero onR, and universal
breakdown onR>0 (−sinh 2 α/(1 + cosh2 α)<0).(b)Sharp Unitary Finite Free Cramér–Rao
lower boundsn(n−1)2
4
|a1|2
1−|a1|2 of Theorem 4.1(1) forn= 2,3,4, attained identically onPT
2 .
symmetricallyJ ⊤
z v0 =a1(v−¯v1). Now compute the squared Euclidean norms via Newton’s
identity ∑
j u2
j =e1(u)2 −2e2(u) =n2a2
1 −n(n−1)a 2:
∥u−¯u1∥2
2 =
n∑
j=1
u2
j −na2
1 =n(n−1)(a 2
1 −a2)>0,
strictly positive by Maclaurin’s inequality (sinceuhas distinct roots). Analogously∥v−¯v1∥2
2 =
n(n−1)(b 2
1 −b2)>0and∥v 0∥2
2 =n(n−1)(a 2
1b2
1 −a2b2)>0. Hence
∥v0∥2
2 −∥J⊤
y v0∥2
2 −∥J⊤
z v0∥2
2 =n(n−1)
(
(a2
1b2
1 −a2b2)−b 2
1(a2
1 −a2)−a 2
1(b2
1 −b2)
)
=−n(n−1)(a 2
1 −a2)(b2
1 −b2)<0
(formalizedinLean4,thm01_pos_nogo_identityandthm02_pos_nogo_strictly_negative),
immediately yielding (41).
(2)OnP T
n,simp, ∂wk
∂θj
=iwk(Jθ)kj and ∂uj
∂θj
=iuj, soJ⊤
θ w=b 1uandJ ⊤
θ v0 =b1(u−¯u1)hold
identically; however,|uj|2 = 1gives∥u−¯u1∥ 2
2 =n(1−|a 1|2)and∥v 0∥2
2 =n(1−|a 1|2|b1|2),
whose difference is+n(1−|a1|2)(1−|b 1|2)>0(Lean 4,thm03_unitary_top_left_identity
andthm04_unitary_top_left_pos).
(3)Forn= 2onP T
n (resp.P +
n ), differentiatingcosγ= cosαcosβ(resp.coshγ=
coshαcoshβ) gives∥J 1|1⊥∥= sinαcosβ
sinγ and∥J 2|1⊥∥= cosαsinβ
sinγ (resp.sinh/cosh). Apply-
ingsin 2 γ= sin 2 αcos 2 β+ cos 2 αsin 2 β+ sin 2 αsin 2 βonS 1 andsinh 2 γ= sinh 2 αcosh 2 β+
cosh2 αsinh 2 β−sinh2 αsinh 2 βonR >0 proves(43)(Lean4,thm05_curvature_trichotomy_S1
andthm06_curvature_trichotomy_Rpos). Finally, onP+
2 withX= sinh 2 α,Y= sinh 2 β, we
haveΨ ⊠
2 (p) = 1
2X,Ψ ⊠
2 (q) = 1
2Y , andZ= sinh 2 γ= cosh 2 αcosh 2 β−1 =X+Y+XY, so2Z=
2X+ 2Y+ 1
2 (2X)(2Y), proving (44) (Lean 4,thm08_n2_multiplicative_super_stam).
16

--- Page 17 ---
7 Exact Cayley Stability of Unitary Finite Free Convolution
In the additive theory [4], real-stability and Gårding hyperbolicity ofEW[det(τI−diag(x)−
Wdiag(y)W ∗)]supply the global mechanism behind Stam’s inequality. We record that the
unitary convolution⊠T
n admits an exact(2n+ 1)-variableH +-stable lift via the multiplicative
Cayley transform, linking⊠T
n directly to the Borcea–Brändén stability framework [2].
Theorem 7.1(Cayley Stability of Unitary Finite Free Convolution — Alln≥2).Fixn≥2,
base rootsu= (u 1,...,u n)∈(S 1)n,v= (v 1,...,v n)∈(S 1)n, and anyw 0 ∈S 1. For
(τ,x,y)∈C×C n ×C n, define the Cayley-perturbed polynomials
pCay
x (z) :=
n∏
j=1
(
z
(
1− i
2 xj
)
−uj
(
1 + i
2 xj
))
, q Cay
y (z) :=
n∏
j=1
(
z
(
1− i
2 yj
)
−vj
(
1 + i
2 yj
))
,
and define the(2n+ 1)-variable polynomial
˜H(τ,x,y) :=
(
1 + i
2 τ
)n ·
(
pCay
x ⊠T
n qCay
y
)
(
w0
1− i
2 τ
1 + i
2 τ
)
.(45)
Then:
1. ˜H(τ,x,y)isH +-stable: it has no zeros wheneverIm(τ)>0,Im(x j)>0, andIm(y j)>0
for all1≤j≤n. Moreover, choosing any square rootω∈S 1 of(−1) nan(p) an(q)w−n
0 ,
the phase-normalized polynomialω ˜H(τ,x,y)has all real coefficients and is thereforereal-
stablein the sense of [2].
2. For any strictly positive velocity vectorsx,y∈R n
>0 and anyz 0 ∈S 1, the univariate
polynomialt↦→(p Cay
tx ⊠T
n qCay
ty )(z0)has degree at most2n(and exact degree2nwhenever
(p⊠ T
n q)(z0)̸= 0) with all roots real.
Proof. (1)SupposeIm(τ)>0,Im(x j)>0, andIm(y j)>0for allj. Writex j =aj +ibj with
bj >0. Then
⏐⏐1 + i
2 xj
⏐⏐2 =
(
1− bj
2
)2
+ a2
j
4 <
(
1 + bj
2
)2
+ a2
j
4 =
⏐⏐1− i
2 xj
⏐⏐2
(formalized overZin Lean 4,thm20_cayley_strict_contraction), so1− i
2 xj ̸= 0and
every rootu j(xj) =u j
1+ i
2 xj
1−i
2 xj
ofp Cay
x lies strictly inside the open unit diskD={|z|<1}.
Identically, every rootvj(yj)ofq Cay
y lies inD. By Szegő’s Composition Theorem [14], every
rootwofp Cay
x ⊠T
n qCay
y has the formw=αβwithα,β∈D, hence|w|<1. Conversely,
sinceIm(τ)>0, the same strict inequality gives1 + i
2 τ̸= 0and
⏐⏐w0
1−i
2 τ
1+ i
2 τ
⏐⏐>1. Therefore
˜H(τ,x,y)̸= 0onH 2n+1
+ . For real(τ,x,y),p Cay
x andqCay
y are self-inversive with constant terms
(−1)nan(p) ∏
j(1 + i
2 xj)and(−1) nan(q) ∏
j(1 + i
2 yj), so conjugating (45) gives˜H(τ,x,y) =
(−1)nan(p) an(q)w−n
0 ˜H(τ,x,y); henceω ˜H(τ,x,y)is real-valued onR 2n+1 and thus has real
coefficients.
(2)Specializing toτ= 0and(x,y)↦→(tx,ty)withx,y∈R n
>0 shows(p Cay
tx ⊠T
n
qCay
ty )(z0)̸= 0forIm(t)>0, and by conjugation symmetry (mappingDtoC\ D)
also forIm(t)<0, so all roots intare real. Extracting thet 2n coefficient from
pCay
tx (z) = (−i
2 t)n(∏
j xj) ∏
j(z+uj)+O(tn−1) = ( i
2 t)n(∏
j xj)p(−z)+O(tn−1)yieldstheleading
t2n coefficient(−1
4 )n(∏
j xj)(∏
j yj) (p(−z)⊠T
nq(−z))|z=z0 = (−1
4 )n(∏
j xj)(∏
j yj) (p⊠T
nq)(z0),
which is nonzero if and only if(p⊠T
n q)(z0)̸= 0.
17

--- Page 18 ---
Root-Map Jacobians
Jθ =C −1
w ˜DbCu
Jϕ=C −1
w ˜DaCv
Schur–Cohn Bridge
Kp=CuPC∗
u=n B(p′/n)⪰0
∆K =Kp⊠Tnq−DbKpD∗
b −DaKqD∗
a
Rank-2 Schur Split
∆K =Un◦Kp◦Kq  
⪰0∀n≥3
+Rn
Rn|boundary{1,n−1}≡0
Thm. 5.2 Thm. 5.3(1)
n= 3(2×2)
R3 ≡0
(exact!)
n= 4(3×3)
R4 ≥0
0 0 0
0 0 0
n= 5(4×4)
2×2interior
(Open Prob. 9.1)
0 0 0 0
0 0 0 0
Figure 2: Architecture of the Schur–Cohn–Bézoutian Bridge (Theorem 5.2) and universal
rank-2 Hadamard decomposition∆K =Un ◦Kp ◦Kq +Rn (Theorem 5.3). For everyn≥3,
the entire outer frame{1,n−1}ofR n vanishes identically, closingn= 3immediately (0×0
interior),n= 4via the exact degree-4 SOS identity (38) (1×1interior), and isolating Open
Problem 9.1 cleanly to the(n−3)×(n−3)interior block forn≥5.
8 Formal Verification and Exact Reproducibility
To eliminate floating-point illusions and guarantee airtight reproducibility, every core alge-
braic theorem and exact rational witness in this manuscript is independently verified by two
machine-checked artifacts summarized in Table 1.
Artifact / Module Scope Verified Audit Status
lean/UnitaryMultiplicativeFiniteFree.lean20 standaloneZ-algebraic
reductions (Thms. 2.2–7.1)
Lean 4.36.0,
-DwarningAsError=true
lean/AuditAxioms.leanAxiom audit across all 20
theorems
0sorryAx, 0
Classical.choice
scripts/verify_unitary_mult_finite_free.pyZero-float SymPy/Q[i]
symbolic certificates (n≤7,
SOS)
ZERO_FLOAT_AST_CLEAN
tests/test_unitary_mult_finite_free.pyAutomated regression test
suite
5/5pytestPASS
scripts/adversarial_open_problems.pySeeded Nelder–Mead &
50-digitmpmathchecks
(Sec. 9)
Archived indata/
Table 1: Machine verification summary. Lean 4.36.0 covers the elementary in-
teger/algebraic identities and inequalities (1 theorem uses only[propext], 19 use
[propext, Quot.sound]; exact log indata/lean_axioms_audit.txt), while SymPy
verifies symbolic polynomial/matrix identities (n≤7), the degree-4 SOS iden-
tity, and exactQ[i]/rational witnesses (data/verification_certificate.json, SHA-
256be0de1b3784a0d0c72045ab5b2ad4835fac51cbebbc21e5a6054b54851838fdc). Analytic
steps are proved in the text.
Specifically, the zero-float SymPy suite verifies: (i) the universal triplet identity (15) and
Calogero–Moser Fisher identities forn∈{2,3,4,5}; (ii) the exact symbolic Bézoutian–Schur–
Cohn identityKp =nB(p ′/n)and binomial sum (31) forn∈{2,...,7}, together with root-
levelC uPC∗
u =K p forn∈ {2,3,4}; (iii) exactn= 3Hadamard factorizationR 3 ≡0,
closed rational forms forΦ T
3 andΨ ⊠
3 , exactn= 4interior decomposition (37) and SOS
identity (38), and universal rank-2 decomposition and symbolic boundary annihilation ofRn
forn∈{3,...,7}; (iv) universal pairwise Cramér–Rao identities onS 1 andR >0; and (v)
exact Pythagorean unit-circle configurations inQ[i](Sylvester leading principal minors of∆K
strictly positive forn∈{2,3,4}) and exact rationalP +
n No-Go Rayleigh quotients strictly
18

--- Page 19 ---
exceeding1forn∈{2,3,4,5}.
9 Three Open Problems
Our results and extensive adversarial numerical experiments leave three sharp, high-impact
open problems for the finite free probability and polynomial stability communities.
Open Problem 9.1(General-Degree Schur–Cohn Superadditivity and Infinitesimal Unitary
Lidskii Majorization forn≥5).Prove that for alln≥5and allp,q∈P T
n,simp, the(n−
3)×(n−3)interior block of the residualR n(p,q) = ∆ K(p,q)−U n ◦Kp ◦Kq in (33) is
positive semidefinite (hence∆ K(p,q)⪰0and Unitary Finite Free Stam (24) holds for all
n≥2). More strongly, for vectorsx,y∈R n letx⊞ n y∈R n denote the vector of roots of the
additive finite free convolutionpx ⊞n py (wherep x(z) := ∏n
j=1(z−x j)). Seeded Nelder–Mead
optimization (scripts/adversarial_open_problems.py, seed777,15restarts per degree on
[−π,π] 2n with normalizedx,y∈1 ⊥) shows zero violation (max discrepancy≤4.7×10 −15 at
n= 3,4) of theInfinitesimal Unitary Lidskii Majorization
Jθx+J ϕy≺x⊞ n y∀p,q∈P T
n,simp,∀x,y∈R n.(46)
Forx,y∈1 ⊥, additive variance conservation under⊞n gives∥x⊞ ny∥2
2 =∥x∥2
2 +∥y∥2
2, so (46)
implies∥Jθx+J ϕy∥2
2 ≤∥x∥2
2 +∥y∥2
2 by Schur-convexity ofv↦→∥v∥2
2, which by operator-norm
duality of
(
Jθ Jϕ
)
is equivalent toP(JθJ⊤
θ +JϕJ⊤
ϕ )P⪯P. Can (46) be proved for alln≥2
from Cayley stability (Theorem 7.1) or iterated Schur–Cohn complements?
Open Problem 9.2(Multiplicative Finite Free Stam onP+
n Without Jacobian Contraction
(n≥3)).By Theorem 6.1(1), unweighted Jacobian contractionP(J yJ⊤
y +J zJ⊤
z )P⪯P
fails oneverynon-degenerate pair inP +
n ×P +
n . Yet forn= 2,Ψ ⊠
2 satisfies the
exact super-additive Stam identity (44), and seeded 50-digitmpmathadversarial opti-
mization (scripts/adversarial_open_problems.py, seed123, log-root gapse x with
x∈[−2.5,2.5] 2(n−1)) yields strictly positive minima (≥3.9×10−6 acrossn∈{3,4,5}) for
1
Ψ⊠n(p⊠ n q) ≥ 1
Ψ⊠n(p) + 1
Ψ⊠n(q) ∀p,q∈P +
n,simp.(47)
Find a proof (or high-degree counterexample) of (47) forn≥3. In particular, forn= 3with
a3 =b 3 = 1, we computed the exact rational formulaΨ ⊠
3 (a1,a2) = 2(a3
1+a3
2+1−3a1a2)
3a2
1a2
2+6a1a2−4a3
1−4a3
2−1 ;
does (47) admit an algebraic sum-of-squares proof atn= 3?
Open Problem 9.3(The Compact Unitary Finite Free Entropy Power Inequality
(CU-EPI)).Define the normalized unitary entropy powerE T
n(p) := exp
( 4
n(n−1) (χT
n(p)−
n
2 logn)
)
=
(
|Disc(p)|/nn) 2
n(n−1) ∈(0,1]. Atn= 2, Theorem 5.3(2) establishes exact
equality1−E T
2 (p⊠ T
2 q) = (1−E T
2 (p))(1−E T
2 (q)), and seeded adversarial optimization
(scripts/adversarial_open_problems.py, seed99,18uniform/near-equidistant/clustered
restarts atn∈ {3,4,5}) yields zero material violation (mingap≥ −2.9×10 −11) of the
Compact Unitary Finite Free EPI
1−E T
n(p⊠ T
n q)≤
(
1−E T
n(p)
)(
1−E T
n(q)
)
⇐⇒E T
n(p⊠ T
n q)≥E T
n(p) +ET
n(q)−E T
n(p)ET
n(q).
(48)
Notice that asn→∞,E T
n(p)→e 2Σ(µ) whereΣ(µ) =
∫∫
log|eiθ −eiϕ|dµ(θ)dµ(ϕ)≤0is
Voiculescu’s logarithmic free entropy onS1. Prove (48) for alln≥3(and itsn→∞free-
probability limite2Σ(µ⊠ν) ≥e2Σ(µ) +e2Σ(ν) −e2Σ(µ)+2Σ(ν)), and determine the sharp constant in
the Super-Stam enhancementΦT
n(p⊠T
nq)−1 −ΦT
n(p)−1 −ΦT
n(q)−1 ≥cn(ΦT
n(p)ΦT
n(q))−1 (c2 = 1
2 ).
19

--- Page 20 ---
References
[1] O. Arizmendi and D. Perales,Cumulants for finite free convolution, J. Combin. Theory
Ser. A155(2018), 244–266.
[2] J. Borcea and P. Brändén,The Lee–Yang and Pólya–Schur programs. I. Linear operators
preserving stability, Invent. Math.177(2009), 541–569.
[3] A. Cohn,Über die Anzahl der Wurzeln einer algebraischen Gleichung in einem Kreise,
Math. Z.14(1922), 110–148.
[4] J. Garza-Vargas, N. Srivastava, and Z. Stier,Finite free information inequalities,
arXiv:2602.15822 [math.PR], February 2026.
[5] A. Gribinski,Finite free entropy power conjecture(as formulated and resolved in [4]),
2024.
[6] B. C. Hall and C.-W. Ho,The heat flow conjecture for random matrices, arXiv:2202.09660
[math.PR], 2022.
[7] B. Hashemi and S. Hyun,Finite free information inequalities and polynomial flows,
arXiv:2609.10367 [math.PR], September 2026.
[8] Z. Kabluchko,Repeated differentiation and free unitary Poisson process, arXiv:2112.14729
[math.PR], 2022.
[9] A. W. Marcus,Polynomial convolutions and (finite) free probability, arXiv:2108.07054
[math.CO], 2021.
[10] A. W. Marcus, D. A. Spielman, and N. Srivastava,Interlacing families II: Mixed charac-
teristic polynomials and the Kadison–Singer problem, Ann. of Math.182(2015), 327–350.
[11] A. W. Marcus, D. A. Spielman, and N. Srivastava,Finite free convolutions of polynomials,
Probab. Theory Related Fields182(2022), 807–848.
[12] I. Schur,Bemerkungen zur Theorie der beschränkten Bilinearformen mit unendlich vielen
Veränderlichen, J. Reine Angew. Math.140(1911), 1–28.
[13] D. Shlyakhtenko,Finite free Fisher information and Stam conjectures(as formulated and
resolved in [4]), 2024.
[14] G. Szegő,Bemerkungen zu einem Satz von J. H. Grace über die Wurzeln algebraischer
Gleichungen, Math. Z.13(1922), 28–55.
[15] D. Voiculescu,The analogues of entropy and of Fisher’s information measure in free
probability theory, V. Noncommutative Hilbert transforms, Invent. Math.132(1998),
189–227.
20
