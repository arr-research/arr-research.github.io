# Exact theta-Vacuum Free-Energy Enclosures, Topological Susceptibility, Dilute-Instanton-to-Witten-Veneziano Kurtosis Crossover, Lee-Yang Zero-Free Strips, and Constructive theta = pi Spontaneous CP-Breaking in 2D U(N) Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-4A6QBNRQKM8SHBBM` (v1)  
**Canonical PDF SHA-256:** `0ddbd1cc69e8ccc87ddf2f5262b265efee8f7453f0b0dcf5c7b9d2edc648b55a`

---

AIRR.SCIENCE · ARR-2026-4A6QBNRQKM8SHBBM v1 [Mathematical Physics] 29 Nov 2026
EXACT θ-VACUUM FREE-ENERGY ENCLOSURES, TOPOLOGICAL
SUSCEPTIBILITY, DILUTE-INSTANTON-TO-WITTEN–VENEZIANO
KURTOSIS CROSSOVER, LEE–YANG ZERO-FREE STRIPS, AND
CONSTRUCTIVE θ = π SPONTANEOUS CP-BREAKING IN 2D U(N) LATTICE
YANG–MILLS THEORY
LLUIS ERIKSSON
Abstract. We establish exact, non-asymptotic, machine-certified theorems governing the θ-
vacuum free energy, topological susceptibility χt(N, s), fourth-cumulant kurtosis b2(N, s), complex
Lee–Yang zero-free θ-strips, and θ = π spontaneous CP-breaking in the 2D determinant-constrained
U(N) / U(1)-twisted SU(N) single-plaquette Wilson lattice gauge model on Z2 (s = 2N/λ):
(1) Exact Fourier inversion, strict positivity, and Vafa–Witten diamagnetic inequality:
The
winding-sector generating function ZU(N)(s, θ) := ∑
q∈Z eiqθZ(q)
U(N)(s) (with Z(q)
U(N)(s) =
det1≤j,l≤N Ij−l+q(s) > 0) satisfies the exact Fourier-inversion identity
ZU(N)(s, θ) =
∫
SU(N)
exp
(
s Re Tr
(
eiθ/NU
))
dU > 0
∀N ≥1, ∀s > 0, ∀θ ∈R,
identifying ZU(N)(s, θ) with the SU(N) plaquette integral under uniform U(1) twist eiθ/N
(equivalently, U(N) with det Vp = eiθ, reducing at θ = 0 to ZSU(N)(s)).
This proves
simultaneously unconditional absence of sign-problem zeros on the real θ-axis (including
θ = π at arbitrarily weak coupling) and the strict Vafa–Witten diamagnetic inequality
∆EN(s, θ) := ln(ZU(N)(s, 0)/ZU(N)(s, θ)) > 0 for all θ ∈(−π, π] \ {0}.
(2) Exact topological cumulants and DIGA-to-Witten–Veneziano kurtosis crossover: Differentiat-
ing fN(s, θ) := ln ZU(N)(s, θ) yields exact positive winding-moment formulas for χt(N, s) and
b2(N, s) := −c4/(12χt) with explicit Hadamard tails. For N = 1 (Jacobi–Anger), χt(1, s) ≡s
and b2(1, s) ≡−1
12 identically. For every N ≥2, b2(N, s) interpolates smoothly between the
universal Dilute Instanton Gas value −1
12 as s →0+ and the semiclassical Witten–Veneziano
value −
1
12N2 as s →∞, obeying the certified bracket −1
12 < b2(N, 2N/λ) < −
1
12N2 across all
21 benchmarks spanning both phases of the Gross–Witten–Wadia transition (λc = 2).
(3) Complex Lee–Yang zero-free θ-strips: Whenever the suﬀicient triangle-inequality criterion
2 ∑∞
q=1 Z(q)
U(N)(s) cosh(qθI) < Z(0)
U(N)(s) holds, ZU(N)(s, θ) is zero-free throughout |ℑθ| ≤θI
(∀ℜθ ∈R).
Across our 21 certified benchmarks, the suﬀicient-condition lower bound
θ∗
I(N, 2N/λ) turns on already at λ = 2 and grows strictly monotonically with N at λ ∈{3, 4}
(reaching θ∗
I ≥5.407 at N = 8, λ = 4), while the true zero-free half-width remains strictly
positive for all λ > 0.
(4) Six-line global maximum proof and semiclassical θ = π first-order CP-breaking: A six-line
Lagrange-multiplier proof establishes maxU∈SU(N) Re Tr(eiθ/NU) = N cos(θ/N) for all N ≥2
and |θ| ≤π, attained uniquely at U = IN for |θ| < π, and at θ = ±π at two degenerate
center vacua {IN, e∓2πi/NIN} for every N ≥3 (while for N = 2, Re Tr(±iU) ≡0 yields
ZU(2)(s, ±π) ≡1 identically).
Consequently, lims→∞s−1 ln ZU(N)(s, θ) = N cos(θ/N) on
[−π, π] with an exact first-order CP-breaking derivative discontinuity between ± sin(π/N) at
θ = π. Twenty-one 120-digit zero-quadrature Python interval certificates and a standalone
zero-import, zero-axiom Lean 4.36.0 kernel verify the algebraic lemmas and cross-multiplied
integer inequalities on all outward-rounded bounds.
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | editor@airr.science | CC-BY-4.0 / MIT | ARR-2026-4A6QBNRQKM8SHBBM


2
LLUIS ERIKSSON
1. Introduction and Honest Scope
The dependence of non-Abelian Yang–Mills vacuum energy on the topological angle θ lies at the
crossroads of instanton physics, large-N dynamics, and spontaneous CP violation [12, 9, 13, 8, 14,
10, 1, 5]. Three benchmark phenomena govern E(θ) −E(0) = 1
2χtθ2(1 + b2θ2 + · · · ):
(1) Vafa–Witten diamagnetism: The vacuum energy is minimized at θ = 0 (E(θ) > E(0) for
θ̸ ≡0 (mod 2π)) [8].
(2) Kurtosis crossover: In a dilute instanton gas (DIGA), E(θ) −E(0) = χt(1 −cos θ) gives
bDIGA
2
= −1
12 ≈−0.08333, whereas in the large-N / semiclassical multi-branch picture
E(θ) = mink∈Z ˜E((θ + 2πk)/N) [13, 14], the fourth-order kurtosis is suppressed as b2 =
O(1/N2) [1].
(3) Spontaneous CP-breaking at θ = π: When two distinct vacuum branches cross at θ = π, the
free energy develops a cusp with a non-zero first-order jump in topological charge density
⟨q⟩π± [13, 5], signaled in the complex θ-plane by Lee–Yang zeros [7] pinching down onto
θ = π.
In our constructive lattice Yang–Mills series, Paper VII [3] established finite-N Borodin–
Okounkov enclosures and exact winding-sector SU(N)–U(N) splitting across the 2D Gross–
Witten–Wadia (GWW) transition [6, 11], Paper VIII [2] proved exact adjoint string breaking, and
Paper IX [4] established ZN-graded k-string tension enclosures. The present tenth installment ana-
lyzes the exact θ-vacuum structure of the 2D determinant-constrained U(N) / U(1)-twisted SU(N)
single-plaquette Wilson lattice gauge model on Z2, providing completely rigorous, zero-quadrature,
machine-certified proofs of all three phenomena across both phases of the GWW transition (λ < 2,
λ = 2, λ > 2).
Remark 1.1 (Honest Scope, Exact Model Identification, and Non-Claims). All theorems apply to
the factorized 2D single-plaquette θ-model ZΛ(s, θ) = (ZU(N)(s, θ))V on finite boxes Λ ⊂Z2 with
free boundary conditions at lattice spacing a = 1. Precisely, in unconstrained 2D U(N) Wilson
lattice gauge theory with free boundary conditions, comb axial gauge gives (Z(0)
U(N)(s))V at θ = 0,
whereas the winding-sector generating function ZU(N)(s, θ) := P
q∈Z eiqθZ(q)
U(N)(s) reduces at θ = 0
to ZSU(N)(s) = P
q∈Z Z(q)
U(N)(s) (e.g., ZU(1)(s, 0) = es̸ = I0(s)). By Theorem 2.1(1), ZU(N)(s, θ)
is physically the 2D SU(N) single-plaquette partition function with uniform U(1) background
twist eiθ/N (equivalently, 2D U(N) Wilson theory with each plaquette determinant constrained
to det Vp = eiθ, where θ is Fourier-conjugate to the winding index q). Accordingly, χt(N, s) ∼s/N
grows linearly as s →∞, and the DIGA limit b2 →−1
12 occurs at strong coupling (s →0+) while
the multi-branch Witten–Veneziano limit b2 →−
1
12N2 and θ = π cusp occur at weak coupling
(s →∞), opposite in coupling direction to thermal 4D Yang–Mills [1]. The Fourier inversion iden-
tity, strict positivity, Vafa–Witten inequality, and cumulant representations hold for all N ≥1 and
all couplings s > 0, while the semiclassical θ = π CP-breaking and kurtosis asymptotics hold in the
s →∞limit for every fixed N ≥2. This paper does not treat 4D θ-dependence, does not construct
the 4D continuum limit, and does not claim any resolution of the Clay Millennium Yang–Mills
Existence and Mass Gap Problem.
2. Exact Fourier Inversion, Positivity, and Vafa–Witten Inequality
Let N ≥1, s > 0 (in the ’t Hooft parametrization s = 2N/λ of Paper VII [3]), and θ ∈R. For
each integer winding number q ∈Z, recall the U(N) winding-sector single-plaquette integral
Z(q)
U(N)(s) :=
Z
U(N)
(det V )−q es Re Tr V dV =
det
1≤j,l≤N Ij−l+q(s).
(1)


EXACT 2D U(N) θ-VACUUM ENCLOSURES AND CP-BREAKING
3
Since I−m(s) = Im(s) and e(s/2) Tr V = P
ℓ(λ)≤N cλ(s)sλ(V ) expands in U(N) Schur characters
with strictly positive coeﬀicients cλ(s) > 0, while (det V )qsλ(V ) = sλ+q1(V ) for q ≥0, Schur
orthogonality on U(N) gives Z(q)
U(N)(s) = P
ℓ(λ)≤N cλ(s)cλ+|q|1(s) > 0 (cf. [3, Theorem 4.1]); hence
every sector satisfies
Z(q)
U(N)(s) = Z(−q)
U(N)(s) > 0
∀q ∈Z, ∀s > 0, ∀N ≥1.
(2)
On any finite box Λ ⊂Z2 with V = |P(Λ)| plaquettes and free boundary conditions, constraining
each plaquette’s determinant in comb axial gauge [3] to det Vp = eiθ (equivalently, applying a
uniform U(1) twist eiθ/N to each SU(N) plaquette) gives the exact factorized partition function
ZΛ(s, θ) =
 ZU(N)(s, θ)
V , where
ZU(N)(s, θ) :=
X
q∈Z
eiqθ Z(q)
U(N)(s) = Z(0)
U(N)(s) + 2
∞
X
q=1
Z(q)
U(N)(s) cos(qθ).
(3)
Theorem 2.1 (Exact Fourier Inversion, Unconditional Positivity, and Vafa–Witten Inequality).
Let N ≥1 and s > 0. Then:
(1) (Exact SU(N) integral representation) For every θ ∈R,
ZU(N)(s, θ) =
Z
SU(N)
exp

s Re Tr
 eiθ/NU

dU > 0.
(4)
In particular, ZU(N)(s, θ) is strictly positive for every real θ ∈R (including θ = π) and
every s > 0, with ZU(N)(s, 0) = ZSU(N)(s).
(2) (Strict Vafa–Witten diamagnetic inequality) For every θ ∈(−π, π] \ {0},
∆EN(s, θ) := ln
ZU(N)(s, 0)
ZU(N)(s, θ)

> 0,
(5)
so the vacuum free-energy density −ln ZU(N)(s, θ) attains its unique strict global minimum
on (−π, π] at θ = 0.
Proof. (1) Define hN(s, α) :=
R
SU(N) exp(s Re Tr(eiα/NU)) dU for α ∈R.
Because e2πi/NIN ∈
Z(SU(N)) ⊂SU(N), left Haar invariance of SU(N) gives hN(s, α + 2π) = hN(s, α), so hN(s, ·) ∈
C∞(R/2πZ). Consider the N-to-1 covering homomorphism Π : U(1) × SU(N) →U(N) given by
Π(eiϕ, U) = eiϕU (ϕ ∈[−π, π], with det(eiϕU) = eiNϕ), which pushes normalized product Haar
measure dϕ
2π dU forward to normalized Haar measure dV on U(N). Setting α = Nϕ ∈[−Nπ, Nπ]
gives dϕ
2π =
dα
2πN , and 2π-periodicity of e−iqαhN(s, α) collapses the N-period integral to [−π, π]:
Z(q)
U(N)(s) =
Z
U(N)
(det V )−q es Re Tr V dV =
1
2πN
Z Nπ
−Nπ
e−iqα hN(s, α) dα
= 1
2π
Z π
−π
e−iqα hN(s, α) dα = bhN(q).
Since hN(s, ·) is smooth and 2π-periodic, its Fourier series converges absolutely and point-
wise to hN(s, θ) for every θ ∈R, establishing (4).
Strict positivity follows immediately from
exp(s Re Tr(eiθ/NU)) > 0 pointwise on SU(N).
(2) By (2) and (3),
ZU(N)(s, 0) −ZU(N)(s, θ) = 2
∞
X
q=1
Z(q)
U(N)(s)
 1 −cos(qθ)

≥2 Z(1)
U(N)(s)
 1 −cos θ

> 0
for every θ ∈(−π, π] \ {0}, which together with ZU(N)(s, θ) > 0 proves (5).
□


4
LLUIS ERIKSSON
3. Topological Cumulants, Hadamard Tails, and Lee–Yang Strips
By (2), PN,s(Q = q) := Z(q)
U(N)(s)/ZSU(N)(s) defines a symmetric strictly positive probability
distribution on Z whose characteristic function is E[eiθQ] = ZU(N)(s, θ)/ZSU(N)(s).
Expanding
fN(s, θ) := ln ZU(N)(s, θ) = fN(s, 0)−1
2χtθ2 + c4
24θ4 +· · · defines the exact topological susceptibility
χt, fourth cumulant c4, and lattice-QCD kurtosis parameter b2 [1, 10]:
χt(N, s) := E[Q2] =
2 P∞
q=1 q2Z(q)
U(N)(s)
ZSU(N)(s)
> 0,
c4(N, s) := E[Q4] −3 χt(N, s)2,
b2(N, s) := −c4(N, s)
12 χt(N, s).
(6)
Theorem 3.1 (Hadamard Moment Tails, Complex Lee–Yang Strip, and DIGA Limit). Let N ≥1
and s > 0.
(1) (Exact weighted Hadamard tails) Fix any integer Q ≥N such that m0 := Q + 2 −N ≥1,
ρQ := (
s
2(m0+1))N < 1
4, and ρQe4/(Q+1) < 1
2. Setting B0 := (
√
N I0(s) (s/2)m0/m0!)N, the
winding-sector moment tails obey, for each p ∈{0, 2, 4},
0 < 2
∞
X
q=Q+1
qp Z(q)
U(N)(s) ≤
2 B0 (Q + 1)p
1 −ρQ ep/(Q+1) .
(7)
(2) (Complex Lee–Yang zero-free θ-strip) With Q, B0, ρQ as in part (1), if θI > 0 satisfies
ρQeθI < 1 and
2
Q
X
q=1
Z(q)
U(N)(s) cosh(qθI) + 2 B0 e(Q+1)θI
1 −ρQeθI
< Z(0)
U(N)(s),
(8)
then ZU(N)(s, θ)̸ = 0 throughout the entire closed complex strip {θ ∈C : |ℑθ| ≤θI}, and
fN(s, θ) = ln ZU(N)(s, θ) is holomorphic on |ℑθ| < θI. We denote by θ∗
I(N, s) any certified
lower bound on the supremum of θI > 0 satisfying (8) (taking θ∗
I = 0, printed as “—”
in Table 1, when Z(0)
U(N)(s) ≤2 PQ
q=1 Z(q)
U(N)(s)). Because ZU(N)(s, θ) is entire and strictly
positive on R, the true zero-free strip half-width is strictly positive for all N ≥1 and s > 0
even when (8) does not apply (e.g., for N = 2, ZU(2)(s, θ) = I1(2s cos(θ/2))/(s cos(θ/2))
has exact nearest zeros at θ = π ± 2i arsinh(j1,1/(2s))).
(3) (Exact N = 1 identity and universal strong-coupling DIGA limit) For N = 1, ZU(1)(s, θ) =
es cos θ gives χt(1, s) = s, b2(1, s) = −1
12, and ∆E1(s, π) = 2s identically for all s > 0. For
every fixed N ≥2, as s →0+,
lim
s→0+ b2(N, s) = −1
12.
(9)
Proof. (1) For q = Q + 1 + r (r ≥0), every matrix entry in Z(q)
U(N)(s) = det1≤j,l≤N Ij−l+q(s) has
index |j −l + q| ≥m0 + r ≥1, so 0 < Ij−l+q(s) ≤I0(s) (s/2)m0+r
(m0+r)!
[3]. By Hadamard’s inequality,
0 < Z(Q+1+r)
U(N)
(s) ≤B0ρr
Q. Using (Q + 1 + r)p = (Q + 1)p(1 +
r
Q+1)p ≤(Q + 1)pepr/(Q+1) and
summing the geometric series in r ≥0 yields (7).
(2) For θ = θR + iθ′
I ∈C with |θ′
I| ≤θI, | cos(qθ)| ≤cosh(qθI) ≤eqθI. Applying the triangle
inequality to (3) and bounding the q > Q tail via Z(Q+1+r)
U(N)
(s) ≤B0ρr
Q gives
ZU(N)(s, θ)
 ≥Z(0)
U(N)(s) −2
Q
X
q=1
Z(q)
U(N)(s) cosh(qθI) −2B0e(Q+1)θI
1 −ρQeθI
> 0.


EXACT 2D U(N) θ-VACUUM ENCLOSURES AND CP-BREAKING
5
(3) For N = 1, SU(1) = {1} in (4) gives ZU(1)(s, θ) = es cos θ (Jacobi–Anger), whence f1(s, θ) =
s cos θ, χt(1, s) = s, c4(1, s) = s, and b2(1, s) = −1
12. For any fixed N ≥2 as s →0+, Z(0)
U(N)(s) =
1 + O(s2), and Z(1)
U(N)(s) = (s/2)N
N!
(1 + O(s2)) (since in (Tr V )N = P
|λ|=N fλsλ(V ), the determinant
det V = s(1N)(V ) has f(1N) = 1, so
R
U(N)(det V )−1(Tr V )NdV = 1). For every intermediate sector
2 ≤q ≤N, every permutation σ ∈SN in the Leibniz expansion of (1) obeys PN
j=1 |j −σ(j) + q| ≥
PN
j=1(j −σ(j) + q) = qN, whence Z(q)
U(N)(s) = O(sqN) = O(s2N); for the infinite tail q ≥N + 1,
applying (7) with Q = N (m0 = 2) gives P∞
q=N+1 qpZ(q)
U(N)(s) = O(s2N) for p ∈{0, 2, 4}. Hence
χt = 2Z(1)/Z(0) + O(s2N), E[Q4] = 2Z(1)/Z(0) + O(s2N), and c4/χt = 1 + O(sN) =⇒b2(N, s) =
−1
12 + O(sN) →−1
12.
□
4. Six-Line Global Maximum and Semiclassical θ = π CP-Breaking
We now determine the exact semiclassical (s →∞, fixed N ≥2) free-energy density, kurtosis
limit, and first-order CP-breaking transition at θ = π.
Lemma 4.1 (Exact Global Maximum on SU(N)). Let N ≥2 and θ ∈[−π, π]. Then
max
U∈SU(N) Re Tr
 eiθ/NU

= N cos
 θ
N

.
(10)
For |θ| < π and every N ≥2, the global maximum is attained uniquely at U = IN. At θ = π (resp.
θ = −π), for every N ≥3 it is attained at exactly two degenerate center elements, {IN, e−2πi/NIN}
(resp. {IN, e2πi/NIN}); for N = 2, Re Tr(±iU) ≡0 on all of SU(2).
Proof. Writing the eigenvalues of eiθ/NU as eiψ1, . . . , eiψN , we maximize S(ψ) := PN
j=1 cos ψj on
the compact torus {ψ ∈(R/2πZ)N : PN
j=1 ψj ≡θ (mod 2π)}. By Lagrange multipliers, every
global maximizer satisfies sin ψj = µ for all j = 1, . . . , N, so every ψj ∈{α, π −α} for a single
α ∈[−π/2, π/2] (m copies of α and r := N −m copies of π −α; when α = ±π/2, α ≡π −α
(mod 2π) and S(ψ) = 0 is already strictly below N cos(θ/N) except in the N = 2, θ = ±π case
handled below). Thus S(ψ) = (m −r) cos α ≤p := |2m −N|, where p ≡N (mod 2).
• If p = N (i.e., r = 0 or m = 0), all ψj coincide: ψj ≡(θ + 2πk)/N for some k ∈Z,
giving S(ψ) = N cos((θ + 2πk)/N) ≤N cos(θ/N) on [−π, π], with equality uniquely at
k = 0 (U = IN) for |θ| < π, at k ∈{0, −1} ({IN, e−2πi/NIN}) for θ = π, and at k ∈{0, 1}
({IN, e2πi/NIN}) for θ = −π.
• If p ≤N −2: for N = 2, p = 0 gives S(ψ) = 0 < 2 cos(θ/2) whenever |θ| < π, while
at θ = ±π, Re Tr(±iU) = ∓Im Tr U ≡0 identically on SU(2) (since Tr U ∈R for all
U ∈SU(2)). For every N ≥3, p ≤N −2 implies
S(ψ) ≤N −2 < N −π2
2N ≤N cos
 π
N

≤N cos
 θ
N

,
using cos x ≥1 −x2
2
and
π2
2N
<
10
2N
< 2 for all N
≥3 (certified in Lean 4 by
semiclassical_gap_all_n_ge_3).
Hence for every N ≥3 the maximizers are exclusively U = IN (|θ| < π), {IN, e−2πi/NIN} (θ = π),
and {IN, e2πi/NIN} (θ = −π).
□
Remark 4.2 (Exact N = 2 Identity at θ = π). For N = 2, Re Tr(iU) ≡0 on SU(2) implies
the exact finite-s identity ZU(2)(s, π) =
R
SU(2) 1 dU = 1 for every s > 0.
Since ZSU(2)(s) =
2
π
R π
0 e2s cos ϕ sin2 ϕ dϕ = I1(2s)/s, the θ = π Vafa–Witten barrier is exactly ∆E2(s, π) = ln(I1(2s)/s)
for all s > 0 (matching all five U(2) rows of Table 1 to every printed digit).


6
LLUIS ERIKSSON
Theorem 4.3 (Semiclassical Free Energy, Witten–Veneziano Kurtosis, and θ = π CP-Breaking).
Let N ≥2.
(1) (Exact semiclassical free-energy limit with cusp at θ = π) For every θ ∈[−π, π],
lim
s→∞
1
s ln ZU(N)(s, θ) = N cos
 θ
N

.
(11)
In particular, by 2π-periodicity, the limiting free-energy density lims→∞s−1fN(s, θ) =
N cos(mink∈Z |θ+2πk|/N) exhibits an exact first-order CP-breaking derivative discontinuity
at θ = π:
lim
θ→π−
d
dθ

N cos θ
N

= −sin
 π
N

< 0 < + sin
 π
N

= lim
θ→π+
d
dθ

N cos 2π −θ
N

.
(12)
(2) (Exact semiclassical susceptibility and Witten–Veneziano O(1/N2) kurtosis limit) For every
fixed N ≥2,
lim
s→∞
χt(N, s)
s
= 1
N ,
lim
s→∞b2(N, s) = −
1
12N2 .
(13)
Proof. (1) By (4) and Lemma 4.1, ZU(N)(s, θ) ≤exp(sN cos(θ/N)), so
lim sup
s→∞
1
s ln ZU(N)(s, θ) ≤N cos
 θ
N

.
Conversely, for any ε > 0, continuity of U 7→Re Tr(eiθ/NU) at U = IN provides an open neighbor-
hood Bε ⊂SU(N) of IN of strictly positive Haar measure µ(Bε) > 0 on which Re Tr(eiθ/NU) ≥
N cos(θ/N) −ε. Hence
ZU(N)(s, θ) ≥µ(Bε) exp
 s(N cos(θ/N) −ε)

,
yielding lim infs→∞s−1 ln ZU(N)(s, θ) ≥N cos(θ/N) −ε. Letting ε →0+ proves (11), and differen-
tiating N cos(θ/N) on [−π, π] vs. N cos((2π −θ)/N) on [π, 3π] yields (12).
(2) Define the entire-in-θ complexified phase Ψθ(U) := 1
2
 eiθ/N Tr U + e−iθ/N Tr U †
for θ ∈C
and U ∈SU(N).
Both ZU(N)(s, θ) = P
q∈Z eiqθZ(q)
U(N)(s) (by the super-exponential Hadamard
bound (7)) and
R
SU(N) exp(s Ψθ(U)) dU are entire functions of θ ∈C that coincide on R by (4),
hence coincide identically on C by the identity theorem. In exponential coordinates U = exp(iH)
on a small neighborhood Br(IN) ⊂SU(N) symmetric under H 7→−H (H = H†, Tr H = 0),
Tr(e±iH) = N −1
2 Tr(H2) + O(∥H∥3) gives
Ψθ(eiH) = N cos
 θ
N

−1
2 cos
 θ
N

Tr(H2) + O(∥H∥3)
holomorphically in θ.
Choosing r > 0 small enough and δ ∈(0, π/4) small enough that
ℜ(cos(θ/N)) ≥
1
2 and ℜ(Ψθ(eiH) −N cos(θ/N)) ≤−c ∥H∥2 on Br(IN) for some c > 0 uni-
formly on |θ| ≤δ, compactness of SU(N) \ Br(IN) (since U = IN is the unique global maximizer of
ℜΨ0(U) = Re Tr U) gives cr > 0 such that ℜΨθ(U) ≤ℜ(N cos(θ/N))−cr/2 on SU(N)\Br(IN) for
all |θ| ≤δ. Thus the complement integral is bounded in modulus by exp(sℜ(N cos(θ/N)) −crs/2),
contributing O(e−crs/2) relative to the leading saddle factor exp(sN cos(θ/N)) uniformly on |θ| ≤δ.
On Br(IN), complex Laplace asymptotics with non-degenerate quadratic form 1
2 cos(θ/N) Tr(H2)
on the (N2 −1)-dimensional tangent space su(N) yields, for all suﬀiciently large s (so the
multiplicative remainder has modulus < 1
2 and its principal logarithm is holomorphic on |θ| < δ),
ln ZU(N)(s, θ) = sN cos
 θ
N

−N2 −1
2
ln
s cos(θ/N)
2π

+ CN + RN(s, θ),


EXACT 2D U(N) θ-VACUUM ENCLOSURES AND CP-BREAKING
7
λ
−b2(N, λ)
1
2
3
4
0.02
0.04
0.06
0.08
1
12
λc = 2
U(2)
U(3)
U(4)
U(6)
(a) Kurtosis crossover −b2(N, λ)
N
θ∗
I(N, λ)
2
3
4
6
8
1
2
3
4
5
6
λ = 4 (strong)
λ = 3 (strong)
λ = 2 (critical)
(b) Lee–Yang zero-free strip θ∗
I
Figure 1. (a) Machine-certified 120-digit kurtosis crossover −b2(N, λ) across the
Gross–Witten–Wadia transition λc = 2 (Table 1), interpolating smoothly be-
tween the universal strong-coupling DIGA limit
1
12 and the weak-coupling Witten–
Veneziano O(1/N2) limit
1
12N2 . (b) Certified suﬀicient-condition Lee–Yang zero-free
θ-strip half-widths θ∗
I(N, λ) > 0 from (8), turning on at λ = 2 and growing mono-
tonically with N at λ ∈{3, 4}.
where RN(s, θ) is holomorphic on |θ| < δ and satisfies sup|θ|≤δ/2 |RN(s, θ)| = O(s−1) as s →∞
(the O(s−1/2) term vanishes identically because the cubic term 1
6 sin(θ/N) Tr(H3) in Ψθ(eiH) is
odd in H whereas the Haar Jacobian J(H) = det(sinh(adiH /2)/(adiH /2)) and Gaussian weight
exp(−s
2 cos(θ/N) Tr(H2)) are even in H, and CN is independent of s and θ). Applying Cauchy’s
integral formula on |θ| = δ/2 to differentiate 2 and 4 times at θ = 0 gives χt(N, s) =
s
N −N2−1
2N2 +
O(s−1) and c4(N, s) =
s
N3 + O(1), whence χt(N, s)/s →
1
N and b2(N, s) = −c4/(12χt) →−
1
12N2 ,
proving (13).
□
5. Certified Quantitative Benchmarks and Dual Verification
All 21 benchmarks in Table 1 are verified by certify_theta_vacuum.py at 120-digit mpmath.iv
precision with zero black-box special functions and zero numerical quadrature: every modified Bessel
value Im(s) is enclosed from its positive power series with exact monotone geometric remainder,
every winding sector Z(q)
U(N)(s) is computed via interval Gaussian elimination on (1) with weighted
Hadamard tails (7), and every outward-rounded table bound and Lean 4 integer is computed directly
via 120-digit mp.floor/mp.ceil with zero intermediate 64-bit floating-point rounding.
The
standalone
zero-import
Lean
4.36.0
file
ThetaVacuumCerts.lean
compiles
cleanly
under
-DwarningAsError=true
with
0
sorry
and
0
axioms
(pure
construc-
tive
Nat
arithmetic
without
propext,
Quot.sound,
or
Classical.choice),
verifying
semiclassical_gap_all_n_ge_3, kurtosis_endpoint_separation, diga_kurtosis_identity,
exact cross-multiplied kurtosis bracketing −1
12
<
b2
<
−
1
12N2
across all 21 certificates
(all_21_certs_valid), and strict monotonicity of the Lee–Yang strip half-width in N at
λ = 4.0 (lam4_leeyang_strip_strictly_increasing).
References
1. Claudio Bonati, Massimo D’Elia, Haralambos Panagopoulos, and Ettore Vicari, Change of θ dependence in 4D
SU(N) gauge theories across the deconfinement transition, Physical Review Letters 110 (2013), no. 25, 252003.
2. Lluis
Eriksson,
Exact
adjoint
string
breaking,
chromomagnetic
gluelump
mass
enclosures,
and
zero-
N-ality
perimeter-law
screening
in
d-dimensional
SU(N)
Wilson
lattice
Yang–Mills
theory,
AIRR,
ARR-2026-5Y6VS2AD8T924BYJ, 2026.


8
LLUIS ERIKSSON
Table 1. Twenty-one machine-certified 120-digit θ-vacuum benchmarks across
N ∈{2, 3, 4, 6, 8} and λ ∈[0.5, 4.0] (s = 2N/λ).
All bracketed intervals [a, b]
and suﬀicient-condition Lee–Yang bounds θ∗
I from (8) are strictly outward-rounded
directly from 120-digit interval arithmetic (zero 64-bit float rounding); “—” marks
rows where Z(0)
U(N)(s) ≤2 P
q≥1 Z(q)
U(N)(s) so (8) does not apply (though the true
zero-free half-width remains > 0).
Every row satisfies −1
12 < b2 < −
1
12N2 and
∆EN(s, π) > 0 in both the Python verifier and the zero-axiom Lean 4 kernel.
G
λ
s
χt(N, s)
b2(N, s)
∆EN(s, π)
θ∗
I (N, s)
U(2)
0.5
8
[3.6312, 3.6313]
[−0.0271, −0.0270]
[11.5911, 11.5912]
—
U(2)
1.0
4
[1.6384, 1.6385]
[−0.0341, −0.0340]
[4.6048, 4.6049]
—
U(2)
2.0
2
[0.6580, 0.6581]
[−0.0488, −0.0487]
[1.5850, 1.5851]
≥0.516
U(2)
3.0
4/3
[0.3525, 0.3526]
[−0.0604, −0.0603]
[0.7861, 0.7862]
≥1.337
U(2)
4.0
1
[0.2165, 0.2166]
[−0.0678, −0.0677]
[0.4641, 0.4642]
≥1.882
U(3)
0.5
12
[3.5485, 3.5486]
[−0.0132, −0.0131]
[14.1463, 14.1464]
—
U(3)
1.0
6
[1.5421, 1.5422]
[−0.0191, −0.0190]
[5.1594, 5.1595]
—
U(3)
2.0
3
[0.5388, 0.5389]
[−0.0392, −0.0391]
[1.3764, 1.3765]
≥0.768
U(3)
3.0
2
[0.2339, 0.2340]
[−0.0591, −0.0590]
[0.5236, 0.5237]
≥1.809
U(3)
4.0
3/2
[0.1156, 0.1157]
[−0.0703, −0.0702]
[0.2446, 0.2447]
≥2.582
U(4)
0.5
16
[3.5176, 3.5177]
[−0.0077, −0.0076]
[15.2439, 15.2440]
—
U(4)
1.0
8
[1.5023, 1.5024]
[−0.0122, −0.0121]
[5.5775, 5.5776]
—
U(4)
2.0
4
[0.4749, 0.4750]
[−0.0350, −0.0349]
[1.2434, 1.2435]
≥0.924
U(4)
3.0
8/3
[0.1669, 0.1670]
[−0.0617, −0.0616]
[0.3680, 0.3681]
≥2.200
U(4)
4.0
2
[0.0655, 0.0656]
[−0.0742, −0.0741]
[0.1361, 0.1362]
≥3.204
U(6)
1.0
12
[1.4707, 1.4708]
[−0.0061, −0.0060]
[6.0367, 6.0368]
—
U(6)
2.0
6
[0.4044, 0.4045]
[−0.0317, −0.0316]
[1.0762, 1.0763]
≥1.125
U(6)
3.0
4
[0.0923, 0.0924]
[−0.0684, −0.0683]
[0.1968, 0.1969]
≥2.870
U(6)
4.0
3
[0.0224, 0.0225]
[−0.0795, −0.0794]
[0.0455, 0.0456]
≥4.342
U(8)
3.0
16/3
[0.0534, 0.0535]
[−0.0737, −0.0736]
[0.1113, 0.1114]
≥3.466
U(8)
4.0
4
[0.0080, 0.0081]
[−0.0819, −0.0818]
[0.0161, 0.0162]
≥5.407
3.
, Exact finite-N Borodin–Okounkov discrete Bessel enclosures, winding-sector SU(N)–U(N) splitting, and
constructive non-asymptotic bounds for the Gross–Witten–Wadia third-order phase transition in 2D lattice Yang–
Mills theory, AIRR, ARR-2026-5NV93DX2G88CMRGR, 2026.
4.
, Exact k-string tension enclosures, ZN-graded homological weight floors, antisymmetric–symmetric binding
dichotomy, and constructive strong-coupling exclusion of Casimir and Sine-Law scaling in d-dimensional SU(N)
Wilson lattice Yang–Mills theory, AIRR, ARR-2026-2EV2GBS5C88TBS0C, 2026.
5. Davide Gaiotto, Anton Kapustin, Zohar Komargodski, and Nathan Seiberg, Theta, time reversal, and temperature,
Journal of High Energy Physics 2017 (2017), no. 05, 091.
6. David J. Gross and Edward Witten, Possible third-order phase transition in the large-N lattice gauge theory,
Physical Review D 21 (1980), no. 2, 446–453.
7. Tsung-Dao Lee and Chen-Ning Yang, Statistical theory of equations of state and phase transitions. II. Lattice gas
and Ising model, Physical Review 87 (1952), no. 3, 410–419.
8. Cumrun Vafa and Edward Witten, Parity conservation in quantum chromodynamics, Physical Review Letters
53 (1984), no. 6, 535–536.
9. Gabriele Veneziano, U(1) without instantons, Nuclear Physics B 159 (1979), no. 1–2, 213–224.
10. Ettore Vicari and Haralambos Panagopoulos, θ dependence of SU(N) gauge theories in the presence of a topological
term, Physics Reports 470 (2009), no. 3–4, 93–150.
11. Spenta R. Wadia, N = ∞phase transition in a class of exactly soluble model lattice gauge theories, Physics
Letters B 93 (1980), no. 4, 403–410.
12. Edward Witten, Current algebra theorems for the U(1) “Goldstone boson”, Nuclear Physics B 156 (1979), no. 2,
269–283.
13.
, Large N chiral dynamics, Annals of Physics 128 (1980), no. 2, 363–375.
14.
, Theta dependence in the large N limit of four-dimensional gauge theories, Physical Review Letters 81
(1998), no. 14, 2862–2865.


EXACT 2D U(N) θ-VACUUM ENCLOSURES AND CP-BREAKING
9
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
