# Exact Center-Vortex Theta(N) Cosine-Integral Asymptotics, Bernoulli Vanishing of Tr(X^4) with an All-N Specific-Heat Interpolation Dichotomy (N=4 vs. N >= 5), and Universal Strong-Coupling k-String Binding for the Exterior-Power Lattice Action V_ext

EXACT CENTER-VORTEX Θ(N) COSINE-INTEGRAL ASYMPTOTICS, BERNOULLI
VANISHING OF Tr(X4) WITH AN ALL-N SPECIFIC-HEAT INTERPOLATION
DICHOTOMY (N = 4 VS. N ≥5), AND UNIVERSAL STRONG-COUPLING k-STRING
BINDING FOR THE EXTERIOR-POWER LATTICE ACTION Vext
LLUIS ERIKSSON
Abstract. The reflection-positive exterior-power lattice gauge potential Vext(U) = ∑N−1
m=1
1
m(N−m) (1 −
(N
m
)−1 Re Tr(ΛmU)) on SU(N) (N ≥2) matches Wilson’s ultraviolet curvature Hess Vext(IN) =
1
N g while
eradicating every nontrivial center local minimum ζk
NIN. We prove three unconditional theorems determin-
ing its exact large-N center-vortex scaling, weak-coupling quartic anharmonicity and specific-heat overshoot,
and strong-coupling k-string binding. First, partial fractions yield Vext(ζk
NIN) =
2
N
∑N−1
m=1
1−cos(2πmk/N)
m
,
giving the large-N limit limN→∞NVext(ζk
NIN) = 2 Cin(2πk) (2 Cin(2π) ∈[4.87530678, 4.87530679]), Θ(N)
center-vortex elevation over Wilson with slope Cin(2π)/π2 ∈[0.24698592, 0.24698593], and the maximal-
twist digamma law Vext(−IN) =
4
N
∑N/2−1
j=0
1
2j+1 =
2
N (ln N + γ + ln 2) + O(N−3) (N even).
Sec-
ond, using the Beta-integral representation of Vext(eiX) and the exact Bernoulli-polynomial vanishing
∫1
0 (1 −6t + 6t2) dt = 0, we prove that the single-trace quartic term Tr(X4) vanishes identically for ev-
ery N ≥2:
Vext(eiX) =
1
2N Tr(X2) + 0 · Tr(X4) −
1
48N (Tr X2)2 + O(X6).
Exact su(N) Wick con-
tractions and the Haar Jacobian ln J(X) = −N
12 Tr(X2) + O(X4) then give the exact 1/β specific heat
Cext
V
(β) = N2−1
2
(1 + N(N2−4N+1)
12β
+ O(β−2)) vs. Wilson’s universal −1
2β , establishing a sharp dichotomy
for convex reflection-positive interpolations Vλ = (1−λ)VW +λVext (λ ∈[0, 1]): a nonempty feasible window
(0, 3
5 ] exists at N = 4, whereas for every N ≥5 no λ ∈[0, 1] can simultaneously eradicate center minima
and avoid positive O(1/β) specific-heat overshoot (λCV (N) ≤1
6 < 1
2 < 1 −
1
√
5 = λMorse(5) ≤λMorse(N)).
Third, we prove exact strong-coupling k-string character asymptotics uext
Λk (β) =
β
k(N−k)
(N
k
)2 + O(β2)
vs. Wilson’s O(βk) scaling
1+δ2k,N
k!
(N
k
) ( β
2N )k, proving universal strong-coupling k-string binding separation
limβ→0+ σext
k
/σext
1
= 1 < k = limβ→0+ σW
k /σW
1
for all N ≥4 and 2 ≤k ≤⌊N/2⌋. All 24 certified rows
in Tables 1–3 are verified by an ast-audited zero-float Q/140-digit certifier (4/4 pytest) and a zero-axiom
Lean 4.36.0 kernel.
1. Introduction
In four-dimensional SU(N) lattice gauge theory [7], modifying the fundamental Wilson plaquette potential
VW (U) = 1 −1
N Re Tr(U) to eliminate center-sector metastability (N ≥5) [2] while preserving Osterwalder–
Schrader reflection positivity [5] naturally leads to the exterior-power potential
Vext(U) :=
N−1
∑
m=1
1
m(N −m)
(
1 −Re Tr(ΛmU)
(N
m
)
)
=
1
N
∫1
0
1 −Re det
(
(1 −t)IN + tU
)
t(1 −t)
dt.
(1)
Throughout, we equip the tangent space isu(N) of SU(N) at each group element with the bi-invariant metric
g(X, Y ) := Tr(XY ) (under which Hess VW (IN) = Hess Vext(IN) =
1
N g). Understanding how Vext reshapes
center-vortex actions [6], weak-coupling anharmonicity and specific-heat behavior, and strong-coupling k-
string confining tensions [4] relative to Wilson across all N requires exact analytical laws. We establish three
unconditional theorems:
(1) Theorem 2.1 (Center-Vortex Θ(N) Cosine-Integral and Digamma Laws):
Proves the
partial-fraction identity Vext(ζk
NIN) =
2
N
∑N−1
m=1
1−cos(2πmk/N)
m
∼
2
N Cin(2πk) (Θ(N) above Wilson)
and the even-N maximal-twist digamma expansion.
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-3NJF7A9GF09JMVNY v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
(2) Theorem 3.1 (Tr(X4) Vanishing, 1/β Specific Heat, and N = 4 vs. N ≥5 Dichotomy):
Proves Vext(eiX) =
1
2N Tr(X2) + 0 · Tr(X4) −
1
48N (Tr X2)2 + O(X6), derives Cext
V (β) vs. CW
V (β) to
O(1/β), and shows that Vλ = (1 −λ)VW + λVext has window (0, 3
5] at N = 4 but is empty for all
N ≥5.
(3) Theorem 4.1 (Strong-Coupling k-String Character Ratios and Universal Binding Sep-
aration): Proves exact leading β →0+ asymptotics of uext
Λk (β) = Θ(β) vs. uW
Λk(β) = Θ(βk) for all
N ≥2 and 1 ≤k ≤⌊N/2⌋, establishing limβ→0+ σext
k /σext
1
= 1 < k = limβ→0+ σW
k /σW
1 .
2. Center-Vortex Partial-Fraction Law and Θ(N) Cosine-Integral Asymptotics
Let ζN := e2πi/N, and let Cin(x) :=
∫x
0
1−cos t
t
dt = ∑∞
n=1(−1)n−1
x2n
2n (2n)! denote the entire cosine integral
[1], with γ the Euler–Mascheroni constant.
Theorem 2.1 (Center-Vortex Θ(N) Cosine-Integral Law and Maximal-Twist Expansion).
(a) (Exact partial-fraction identity.) For every N ≥2 and every 1 ≤k ≤N −1,
Vext(ζk
NIN) =
2
N
N−1
∑
m=1
1 −cos(2πmk/N)
m
.
(2)
In particular, Vext(iI4) = 7
6, Vext(−I4) = 4
3, and Vext(−I6) = 46
45.
(b) (Large-N Cosine-Integral limit and Θ(N) elevation over Wilson.) For every fixed integer k ≥1,
lim
N→∞N Vext(ζk
NIN) = 2 Cin(2πk),
lim
N→∞
Vext(ζk
NIN)
N VW (ζk
NIN) = Cin(2πk)
π2k2
.
(3)
At k = 1, 2 Cin(2π) ∈[4.87530678, 4.87530679] and Cin(2π)/π2 ∈[0.24698592, 0.24698593] (com-
pared to Wilson’s VW (ζNIN) = 2π2
N 2 + O(N −4), Vext elevates the minimal center-vortex height by a
factor Θ(N)).
(c) (Maximal-twist digamma expansion.) For every even N = 2r ≥2,
Vext(−IN) =
4
N
r−1
∑
j=0
1
2j + 1 =
2
N
(
ln N + γ + ln 2
)
+ O(N −3).
(4)
Proof. Part (a). On Λm(ζk
NIN) = ζmk
N I(N
m),
(N
m
)−1 Re Tr(Λm(ζk
NIN)) = cos( 2πmk
N
). Applying the partial-
fraction identity
1
m(N−m) = 1
N ( 1
m +
1
N−m) and the symmetry cos( 2π(N−m)k
N
) = cos( 2πmk
N
) gives
Vext(ζk
NIN) =
1
N
N−1
∑
m=1
( 1
m +
1
N −m
)(
1 −cos 2πmk
N
)
=
2
N
N−1
∑
m=1
1 −cos(2πmk/N)
m
,
proving (2). Direct evaluation gives Vext(iI4) = 2
4(1 + 2
2 + 1
3) = 7
6, Vext(−I4) = 2
4(2 + 0 + 2
3) = 4
3, and
Vext(−I6) = 4
6(1 + 1
3 + 1
5) = 46
45.
Part (b).
Setting tm :=
2πkm
N
and ∆t :=
2πk
N , (2) becomes N Vext(ζk
NIN) = 2 ∑N−1
m=1
1−cos tm
tm
∆t.
Since ϕ(t) :=
1−cos t
t
extends continuously to [0, 2πk] with ϕ(0) = 0, this Riemann sum converges to
2
∫2πk
0
1−cos t
t
dt = 2 Cin(2πk) as N →∞. Dividing by N 2VW (ζk
NIN) = N 2(1 −cos 2πk
N ) →2π2k2 yields (3).
Part (c). At k = r = N/2, 1 −cos(πm) = 2 for odd m = 2j + 1 (0 ≤j ≤r −1) and 0 for even m,
proving the exact sum in (4). Writing ∑r−1
j=0
1
2j+1 = H2r −1
2Hr and substituting Euler–Maclaurin Hn =
ln n+γ+ 1
2n −
1
12n2 +O(n−4) cancels the
1
2n terms identically: H2r−1
2Hr = 1
2(ln(2r)+γ+ln 2)+
1
48r2 +O(r−4),
proving (4).
□
3. Bernoulli Vanishing of Tr(X4), All-N Specific Heat, and Interpolation Dichotomy
For any smooth non-negative single-plaquette potential V on SU(N) (d := N 2 −1) possessing a unique
non-degenerate global minimum at U = IN (Hess V (IN) = 1
N g ≻0), let ZV (β) :=
∫
SU(N) e−βV (U) dHaar(U)
and CV (β) := β2 Varβ,V (V ) = β2 d2
dβ2 ln ZV (β) denote the single-plaquette specific heat, which approaches


CENTER-VORTEX Cin(2πk), QUARTIC VANISHING, CV DICHOTOMY, AND k-STRINGS
3
Table 1. Certified Q/140-digit brackets for Theorem 2.1. Cosine integrals Cin(2π) and
Cin(4π) are certified via alternating-series truncation (90 and 110 terms) with rigorous tail
intervals.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Exact SU(4) center height Vext(iI4)
7/6
[1.16666666, 1.16666667]
2
Exact SU(4) maximal twist Vext(−I4)
4/3
[1.33333333, 1.33333334]
3
Exact SU(6) maximal twist Vext(−I6)
46/45
[1.02222222, 1.02222223]
4
Entire cosine integral Cin(2π)
∫2π
0
1−cos t
t
dt
[2.43765339, 2.43765340]
5
Large-N limit 2 Cin(2π) of NVext(ζNIN)
2 Cin(2π)
[4.87530678, 4.87530679]
6
Finite-N = 100 witness 100Vext(ζ100I100)
2 ∑99
m=1
1−cos(2πm/100)
m
[4.87497779, 4.87497780]
7
Large-N limit 2 Cin(4π) of NVext(ζ2
NIN)
2 Cin(4π)
[6.22871310, 6.22871311]
8
Large-N elevation slope Cin(2π)/π2
limN→∞
Vext(ζN IN )
NVW (ζN IN )
[0.24698592, 0.24698593]
the Gaussian equipartition limit d
2 = N 2−1
2
as β →∞by Laplace’s method. Consider the convex reflection-
positive interpolation Vλ(U) := (1 −λ)VW (U) + λVext(U) (λ ∈[0, 1]), which satisfies Vλ(U) ≥0 with unique
global minimum Vλ(IN) = 0 and Hess Vλ(IN) = 1
N g ≻0 for every λ ∈[0, 1].
Theorem 3.1 (Bernoulli Tr(X4) Vanishing, 1/β Specific Heat, and N = 4 vs. N ≥5 Dichotomy).
(a) (Exact Bernoulli vanishing of Tr(X4) in Vext.) For every N ≥2 and every traceless Hermitian matrix
X ∈isu(N),
Vext(eiX) =
1
2N Tr(X2) + 0 · Tr(X4) −
1
48N
(
Tr X2)2 + O(X6),
(5)
in contrast to Wilson’s single-trace quartic expansion VW (eiX) =
1
2N Tr(X2) −
1
24N Tr(X4) + O(X6).
(b) (Exact all-N 1/β specific-heat expansion.) As β →∞, for every N ≥2,
CW
V (β) = N 2 −1
2
(
1 −1
2β + O(β−2)
)
,
Cext
V (β) = N 2 −1
2
(
1 + N(N 2 −4N + 1)
12β
+ O(β−2)
)
.
(6)
The 1/β coeﬀicient γ1(Vext) = N(N 2−4N+1)
12
agrees with Wilson (−1
2) at N ∈{2, 3} (where Vext ≡VW )
and turns strictly positive for every N ≥4 ( 1
3, 5
2, 13
2 at N = 4, 5, 6), forcing Cext
V (β) to overshoot
equipartition N 2−1
2
from above.
(c) (Sharp N = 4 vs. N ≥5 convex-interpolation dichotomy.)
For the convex interpolation Vλ =
(1 −λ)VW + λVext (λ ∈[0, 1]), the 1/β specific-heat coeﬀicient γ1(Vλ) = (1 −λ)(−1
2)+ λ N(N 2−4N+1)
12
is non-positive (N ≥4) iff λ ≤λCV (N) :=
6
6+N(N 2−4N+1), whereas Hess Vλ(ζk
NIN) ≺0 for all
1 ≤k ≤N −1 iff λ > λMorse(N), where λMorse(4) = 0 and λMorse(N) :=
(N−1) cos(2π/N)
1+(N−1) cos(2π/N) for
N ≥5. Consequently:
• At N = 4, the feasible window is nonempty: λ ∈(0, 3
5].
• For every N ≥5, the feasible window is empty:
λCV (N) ≤λCV (5) = 1
6 < 1
2 < 1 −1
√
5 = λMorse(5) ≤λMorse(N).
(7)
Proof. Part (a). By conjugacy invariance, diagonalize X = diag(x1, . . . , xN) with ∑N
j=1 xj = 0. For t ∈[0, 1],
expanding ln((1 −t) + teixj) = ln(1 + t(eixj −1)) in powers of xj yields the cumulants of a Bernoulli(t)
random variable:
ln det
(
(1 −t)IN + teiX)
= −t(1 −t)
2
Tr(X2) −it(1 −t)(1 −2t)
6
Tr(X3)
+ t(1 −t)(1 −6t + 6t2)
24
Tr(X4) + O(X5),


4
LLUIS ERIKSSON
Table 2. Certified Q/140-digit brackets for Theorem 3.1.
Exact polynomial checks at
N ∈{4, 5, 6} independently confirm c4 = 0 and c2,2 = −
1
48N in (5).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Universal Wilson 1/β CV coeff. γ1(VW )
−1/2 (all N ≥2)
[−0.50000000, −0.50000000]
2
SU(4) Vext 1/β CV coeff. γ1(Vext)
4(16 −16 + 1)/12 = 1/3
[0.33333333, 0.33333334]
3
SU(5) Vext 1/β CV coeff. γ1(Vext)
5(25 −20 + 1)/12 = 5/2
[2.50000000, 2.50000000]
4
SU(6) Vext 1/β CV coeff. γ1(Vext)
6(36 −24 + 1)/12 = 13/2
[6.50000000, 6.50000000]
5
SU(4) feasible upper ceiling λCV (4)
3/5 (window (0, 3/5])
[0.60000000, 0.60000000]
6
SU(5) CV upper ceiling λCV (5)
1/6 (≥λCV (N) for all N ≥5)
[0.16666666, 0.16666667]
7
SU(5) Morse lower floor λMorse(5)
1 −1/
√
5 > 1/2
[0.55278640, 0.55278641]
8
SU(6) exact rational Morse floor λMorse(6)
5/7 (> 1/14 = λCV (6))
[0.71428571, 0.71428572]
where the O(X) term vanishes since Tr X = 0. Exponentiating and taking real parts (noting the O(X3)
term is purely imaginary, so its square enters only at O(X6)) gives
1 −Re det
(
(1 −t)IN + teiX)
= t(1 −t)
2
Tr(X2) −t(1 −t)(1 −6t + 6t2)
24
Tr(X4)
−t2(1 −t)2
8
(
Tr X2)2 + O(X6).
Substituting into (1), dividing by Nt(1 −t), and integrating over t ∈[0, 1] using
∫1
0 1 dt = 1,
∫1
0 (1 −6t +
6t2) dt = [t −3t2 + 2t3]1
0 = 0, and
∫1
0 t(1 −t) dt = 1
6 yields (5) identically for every N ≥2.
Part (b).
In exponential coordinates U = eiX (X = ∑d
a=1 xaTa, Tr(TaTb) =
1
2δab), the Gaussian
weight exp(−β
2N Tr X2) = exp(−β
4N
∑
a x2
a) has covariance ⟨xaxb⟩G =
2N
β δab.
By su(N) completeness
∑
a(Ta)ij(Ta)kl = 1
2(δilδjk −1
N δijδkl), Wick’s theorem yields ⟨XijXkl⟩G = N
β (δilδjk −1
N δijδkl) and
⟨Tr(X2)⟩G = Nd
β ,
⟨(Tr X2)2⟩G = N 2d(d + 2)
β2
,
⟨Tr(X4)⟩G = Nd(2N 2 −3)
β2
,
where ⟨Tr(X4)⟩G sums the two adjacent pairings (2Nd2/β2) and the crossed pairing (−Nd/β2). The Haar
volume Jacobian J(X) = det( sin(adX /2)
adX /2
) [3] obeys ln J(X) = −1
24 Tradj(ad2
X) + O(X4) = −N
12 Tr(X2) +
O(X4) (since ∑
j,k(xj −xk)2 = 2N Tr X2), contributing ⟨ln J(X)⟩G = −N 2d
12β to ln ZV (β).
Adding the
quartic perturbation
β
24N ⟨Tr X4⟩G (Wilson) or
β
48N ⟨(Tr X2)2⟩G (Vext) yields the 1/β free-energy coeﬀicients
cW
1 = d(2N 2−3)
24
−N 2d
12 = −d
8 and cext
1
= Nd(d+2)
48
−N 2d
12 = dN(N 2−4N+1)
48
. Since β2 d2
dβ2 (−d
2 ln β + c1
β ) = d
2 + 2c1
β ,
we obtain (6) identically.
Part (c). Because Vλ(eiX) (λ ∈[0, 1]) is non-negative with unique global minimum at IN and fixed qua-
dratic term
1
2N Tr(X2), its 1/β specific-heat coeﬀicient is linear in λ: γ1(Vλ) = (1−λ)(−1
2)+λ N(N 2−4N+1)
12
≤
0 ⇐⇒λ ≤λCV (N) (for N ≥4, where N 2 −4N + 1 > 0). At each nontrivial center element ζk
NIN (1 ≤k ≤
N −1), expanding
(N
m
)−1 Re Tr(Λm(ζk
NeiX)) = cos( 2πmk
N
)(1 −m(N−m)
2N(N−1) Tr X2) + O(X3) (since Tr X = 0 and
∑
i1<···<im(xi1 + · · · + xim)2 =
(N−2
m−1
)
Tr X2) and summing ∑N−1
m=1 cos( 2πmk
N
) = −1 gives Hess Vext(ζk
NIN) =
−
1
N(N−1)g, while Hess VW (ζk
NIN) =
1
N cos( 2πk
N )g. Thus Hess Vλ(ζk
NIN) =
1
N ((1 −λ) cos 2πk
N −
λ
N−1)g. Be-
cause 1 −λ ≥0 for λ ∈[0, 1], the largest eigenvalue over 1 ≤k ≤N −1 occurs at k = 1. At N = 4,
cos π
2 = 0 gives λMorse(4) = 0 < 3
5 = λCV (4). For every N ≥5, h(N) := N(N 2 −4N + 1) increases strictly
(h′(N) = 3N 2 −8N + 1 > 0 for N ≥3) from h(5) = 30, so λCV (N) ≤
6
36 = 1
6; simultaneously (N −1) cos 2π
N
increases strictly from 4 cos 2π
5 =
√
5 −1, so λMorse(N) ≥
√
5−1
√
5
= 1 −
1
√
5 > 1
2 > 1
6 (as 5 > 4 and 125 > 36),
proving (7). (Even if λ ∈R were allowed, γ1(Vλ) ≤0 already forces λ ≤λCV (N) ≤3
5 < 1, whereas λ > 1
reverses 1 −λ < 0 and creates positive Hessian curvature at k = ⌊N/2⌋.)
□


CENTER-VORTEX Cin(2πk), QUARTIC VANISHING, CV DICHOTOMY, AND k-STRINGS
5
Table 3. Certified Q/140-digit brackets for Theorem 4.1. Rows 1–6 give exact leading
strong-coupling coeﬀicients cext
k (N) and cW
k (N); Rows 7–8 evaluate the exact leading-order
SU(5) k = 2 tension ratios from (8) at β = 10−3 (omitting subleading O(β/ ln(1/β)) ≈10−4
corrections).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
SU(4) k = 2 Vext linear coeff. cext
2
(4)
1/(4 · 62) = 1/144
[0.00694444, 0.00694445]
2
SU(4) k = 2 Wilson O(β2) coeff. cW
2 (4)
2/(2! · 6 · 82) = 1/384
[0.00260416, 0.00260417]
3
SU(5) k = 1 Vext linear coeff. cext
1
(5)
1/(4 · 52) = 1/100
[0.01000000, 0.01000000]
4
SU(5) k = 2 Vext linear coeff. cext
2
(5)
1/(6 · 102) = 1/600
[0.00166666, 0.00166667]
5
SU(5) k = 2 Wilson O(β2) coeff. cW
2 (5)
1/(2! · 10 · 102) = 1/2000
[0.00050000, 0.00050000]
6
SU(6) k = 3 Vext linear coeff. cext
3
(6)
1/(9 · 202) = 1/3600
[0.00027777, 0.00027778]
7
SU(5) k = 2 leading σext
2
/σext
1
(β = 10−3)
ln(6 · 105)/ ln(105) →1
[1.15563025, 1.15563026]
8
SU(5) k = 2 leading σW
2 /σW
1
(β = 10−3)
ln(2 · 109)/ ln(5 · 104) →2
[1.97937632, 1.97937633]
4. Strong-Coupling k-String Character Ratios and Universal Binding Separation
For any single-plaquette potential V on SU(N) (N ≥2) and 1 ≤k ≤⌊N/2⌋, define the normalized
antisymmetric k-string character ratio uV
Λk(β) :=
(N
k
)−1⟨Re Tr(ΛkU)⟩β,V and the corresponding 2D/strong-
coupling k-string tension σV
k (β) := −ln uV
Λk(β) (strict k-string binding requires σk/σ1 < k [4]).
Theorem 4.1 (Strong-Coupling k-String Character Ratios and Universal Binding Separation). For every
N ≥2 and every integer 1 ≤k ≤⌊N/2⌋, as β →0+:
uext
Λk (β) =
β
k(N −k)
(N
k
)2 + O(β2),
uW
Λk(β) = 1 + δ2k,N
k!
(N
k
)
( β
2N
)k
+ O(βk+1).
(8)
Consequently, for every N ≥4 and every 2 ≤k ≤⌊N/2⌋, the strong-coupling k-string tension ratio separates
strictly between universal binding under Vext and free-string additivity under Wilson:
lim
β→0+
σext
k (β)
σext
1 (β) = 1 < k =
lim
β→0+
σW
k (β)
σW
1 (β).
(9)
Proof. Let χm(U) := Tr(ΛmU) (1 ≤m ≤N −1), which are pairwise inequivalent nontrivial irreducible
characters of SU(N) with χm = χN−m, ⟨1, χm⟩L2 = 0, and orthonormal in L2(Haar) [3]. For Vext, write
−βVext(U) = −βCN + β ∑N−1
m=1 wmℜχm(U) with CN := ∑N−1
m=1
1
m(N−m) and wm :=
1
m(N−m)(N
m) = wN−m.
Since ⟨1, χm⟩L2 = 0, we have Zext(β) = e−βCN (1+O(β2)) and hence e−βVext/Zext(β) = 1+β ∑N−1
m=1 wmℜχm+
O(β2):
• If 2k = N, χk = χk is real, so ⟨ℜχk, ∑N−1
m=1 wmℜχm⟩L2 = wk⟨χk, χk⟩L2 = wk.
• If 2k < N, χk and χN−k = χk are distinct orthonormal characters with wk = wN−k, so their
combined term in ∑
m wmℜχm is 2wkℜχk = wk(χk+χk), and ⟨ℜχk, wk(χk+χk)⟩L2 = wk
2 (⟨χk, χk⟩+
⟨χk, χk⟩) = wk.
In both cases, dividing by
(N
k
)
yields uext
Λk (β) = βwk
(N
k) + O(β2) =
β
k(N−k)(N
k)
2 + O(β2).
For Wilson VW (U) = 1 −1
N ℜχ1(U), write e−βVW = e−β ∑∞
r=0
1
r!( β
2N )r(χ1 + χ1)r and note eβZW (β) =
1 + O(β2). For 1 ≤k ≤⌊N/2⌋, center N-ality forces every irreducible summand of V ⊗p ⊗V
⊗q (V = CN)
to have N-ality p −q (mod N), whereas ΛkV has N-ality k (mod N) (and ΛkV has −k (mod N)). Since
|p −q| ≤p + q < k ≤⌊N/2⌋excludes p −q ≡±k (mod N), ΛkV cannot appear for p + q < k; at p + q = k,
p−q ≡±k (mod N) forces (p, q) = (k, 0) (or also (0, k) iff 2k = N). In V ⊗k, ΛkV occurs with multiplicity 1
(the unique alternating summand), so ⟨χk, χk
1⟩L2 = 1 and ⟨χk, χ1k⟩L2 = δ2k,N. Hence ⟨ℜχk, (χ1+χ1)r⟩L2 = 0
for all r < k and equals 1 + δ2k,N at r = k; dividing by k!
(N
k
)
and by eβZW (β) = 1 + O(β2) (which enters
only at O(βk+2)) gives (8). Taking −ln(·) yields σext
k (β) = ln(1/β)+O(1) versus σW
k (β) = k ln(1/β)+O(1),
immediately proving (9).
□


6
LLUIS ERIKSSON
N
λ
0.0
0.2
0.4
0.6
0.8
1.0
4
5
6
7
8
Impossible (N ≥5)
Feasible (0, 3
5 ]
λMorse(N) (floor)
λCV (N) (ceiling)
(a) Linear-interpolation dichotomy
N
N V (ζk
NIN)
0
2
4
6
5
10
20
50
100
2 Cin(2π) ≈4.875
2 Cin(4π) ≈6.229
Wilson NVW (ζN) →0
(b) Θ(N) center-vortex elevation
Figure 1. (a) Exact linear-interpolation dichotomy for Vλ = (1 −λ)VW + λVext: feasible
window (0, 3
5] at N = 4 versus empty gap λCV (N) ≤1
6 < 1 −
1
√
5 ≤λMorse(N) for every
N ≥5 (Theorem 3.1). (b) Convergence of NVext(ζk
NIN) to 2 Cin(2πk) (k = 1, 2) contrasted
against Wilson’s NVW (ζNIN) = O(1/N) →0 (Theorem 2.1).
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-3NJF7A9GF09JMVNY and verified by three
standalone artifacts:
(1) the ast-audited zero-float Q/140-digit verifier certify_vext_cin_cv_kstring.py (0 float literals, 0 float()
calls, exact Q polynomial verification of c4 = 0 and c2,2 = −
1
48N at N ∈{4, 5, 6}, exact rational
k-string coeﬀicients, and 140-digit mpmath.iv interval certification of Cin(2πk),
√
5, and ln(·));
(2) the 4/4 pytest suite test_vext_cin_cv_kstring.py; and
(3) VextCinCvKstringCerts.lean, a standalone zero-axiom Lean 4.36.0 kernel compiled with zero warnings (flag
-DwarningAsError=true, #print axioms empty).
Remark 5.1 (Honest scope). Theorems 2.1–4.1 are unconditional single-plaquette and strong-coupling/weak-
coupling asymptotic theorems for Vext vs. VW on SU(N) and do not claim a proof of the interacting 4D
continuum Yang–Mills mass gap.
In particular, Theorem 3.1(c) exposes a genuine tradeoff for N ≥5:
eliminating center minima via Vext necessarily introduces double-trace quartic softening (−
1
48N (Tr X2)2)
and positive O(1/β) specific-heat overshoot on a single plaquette, which cannot be cancelled by linear
interpolation with Wilson.
References
[1] Milton Abramowitz and Irene A. Stegun. Handbook of Mathematical Functions with Formulas, Graphs, and Mathematical
Tables. National Bureau of Standards, 1964.
[2] Gyan Bhanot and Michael Creutz. Variant actions and phase structure in lattice gauge theory. Physical Review D,
24(12):3212–3217, 1981.
[3] Daniel Bump. Lie Groups. Springer, New York, 2nd edition, 2013.
[4] Biagio Lucini and Michael Teper. Confining strings in SU(n) gauge theories. Physical Review D, 64(10):105019, 2001.
[5] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Annals of Physics, 110(2):440–471, 1978.
[6] Gerard ’t Hooft. A property of electric and magnetic flux in non-Abelian gauge theories. Nuclear Physics B, 153:141–160,
1979.
[7] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.

