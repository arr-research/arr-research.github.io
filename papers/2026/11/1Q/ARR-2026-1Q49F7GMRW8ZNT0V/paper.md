# The Hurwitz Stability Dichotomy of Immanant Polynomials over the Hermitian Positive Semidefinite Cone

**Author:** Lluis Eriksson

## Abstract

For a partition lambda |- n and an n x n Hermitian positive semidefinite matrix M >= 0, we study the multivariate immanant polynomial P_lambda(X; M) := imm_lambda(X + M) on the open right half-plane polydisk H_n^+ := {diag(x_1, ..., x_n) : Re(x_k) > 0 for all k} and its univariate specialization X = x I_n. While classical results of Schur (1918) and Lieb (1966) establish pointwise inequalities on the PSD cone, the location of complex zeros of imm_lambda(X + M) exhibits a sharp structural dichotomy governed by two partition invariants: the non-first-column box count b(lambda) := |lambda| - l(lambda) and the first row length lambda_1. We prove four main theorems. First, at b(lambda) <= 1, imm_{(2,1^{n-2})}(X + M) is universally multivariate Hurwitz stable over H_n^+, satisfying the sharp half-plane bound Re(imm_{(2,1^{n-2})}(X + M) / det(X + M)) > (3/4)n - 1 saturated as y -> 0^+ along X = (y^3 + i y) I_{2k} on M = J_2^{\oplus k}, together with a univariate quadrant Kantorovich refinement. Second, in small dimensions, per(X + M) / imm_{(2,1)}(X + M) is universally multivariate positive-real at n = 3, and both per(x I_4 + R) and imm_{(2,2)}(x I_4 + R) are Hurwitz stable for every 4 x 4 correlation matrix R >= 0. Third, for rank-one perturbations M = v v^*, we derive an exact Frobenius-Pieri master formula, prove via an explicit four-column Vandermonde-Frobenius certificate and Newton inequalities that universal rank-one stability across all shapes of width lambda_1 holds if and only if lambda_1 <= 4, obtain an explicit Laguerre integral formula for rectangular partitions, establish universal rank-one positive-real separation at b(lambda) = 2, and resolve the complete hook trichotomy on J_n (r <= 4 always stable; r = 5 stable iff n >= 7; r >= 6 always unstable via Hermite-Biehler and Newton real-root discriminant). Fourth, even at small fixed first row lambda_1 in {2, 3, 4}, multi-block PSD matrices destabilize: for M = J_2^{\oplus k}, imm_{(2^k)}(x I_{2k} + J_2^{\oplus k}) is a shifted Catalan polynomial that is Hurwitz stable if and only if k <= 4, failing via Delta_4 < 0 for every k >= 5, and explicit negative Hurwitz certificates destabilize (2^{15}, 1, 1), (3^3), and (4^2). We conclude with exact symbolic/rational verification and two open conjectures on b = 2 multivariate separation and the b <= 3 stability boundary.

## Extracted Full Text

--- Page 1 ---
THE HURWITZ STABILITY DICHOTOMY OF IMMANANT POLYNOMIALS
OVER THE HERMITIAN POSITIVE SEMIDEFINITE CONE
LLUIS ERIKSSON
Abstract.For a partitionλ⊢nand ann×nHermitian positive semidefinite matrixM⪰0, we
study the multivariate immanant polynomialP λ(X;M) := imm λ(X+M) on the open right poly-half-
planeH +
n :={diag(x 1, . . . , xn) : Re(x k)>0∀k}and its univariate specializationX=xI n. While
classical results of Schur (1918) and Lieb (1966) establish pointwise inequalities on the Hermitian
positive semidefinite cone, the location of complex zeros of imm λ(X+M) exhibits a sharp structural
dichotomy governed by two partition invariants: the non-first-column box countb(λ) :=|λ| −ℓ(λ)
and the first row lengthλ 1.
We prove four main theorems. First, atb(λ)≤1, imm (2,1n−2)(X+M) is universally multivariate
Hurwitz stable overH +
n , satisfying the sharp half-plane bound Re(imm (2,1n−2)(X+M)/det(X+
M))> 3
4 n−1 saturated asy→0 + alongX= (y 3 +iy)I 2k onM=J ⊕k
2 , together with a univariate
quadrant Kantorovich refinement. Second, in small dimensions, per(X+M)/imm (2,1)(X+M) is
universally multivariate positive-real atn= 3, and both per(xI 4 +R) and imm (2,2)(xI4 +R) are
Hurwitz stable for every 4×4 correlation matrixR⪰0. Third, for rank-one perturbationsM=vv ∗,
we derive an exact Frobenius–Pieri master formula, prove via an explicit four-column Vandermonde–
Frobenius certificate and Newton’s inequalities that universal rank-one stability across all shapes of
widthλ 1 holds if and only ifλ 1 ≤4, obtain an explicit Laguerre integral formula for rectangular
partitions, establish universal rank-one positive-real separation atb(λ) = 2, and resolve the complete
hook trichotomy onJ n (r≤4 always stable;r= 5 stable iffn≥7;r≥6 always unstable via Hermite–
Biehler and Newton’s real-root discriminant). Fourth, even at small fixed first rowλ1 ∈ {2,3,4}, multi-
block PSD matrices destabilize: forM=J ⊕k
2 , imm(2k)(xI2k +J ⊕k
2 ) is a shifted Catalan polynomial
that is Hurwitz stable if and only ifk≤4, failing via ∆ 4 <0 for everyk≥5, and explicit negative
Hurwitz certificates destabilize (2 15,1,1), (3 3), and (4 2). We conclude with exact symbolic/rational
verification and two open conjectures onb= 2 multivariate separation and theb≤3 stability
boundary.
1.Introduction and Main Dichotomy
LetS n be the symmetric group on [n] :={1, . . . , n}. For an integer partitionλ⊢nwith irreducible
characterχ λ :S n →Zand degreef λ :=χ λ(id), theλ-immanantof ann×ncomplex matrixA= (a ij)
is
immλ(A) :=
X
σ∈Sn
χλ(σ)
nY
i=1
ai,σ(i),
introduced by Littlewood [9] to interpolate between the determinant (λ= (1 n)) and the permanent
(λ= (n)). Over the cone ofn×nHermitian positive semidefinite (PSD) matricesM⪰0, Schur [12]
proved the fundamental inequality imm λ(M)≥f λ det(M)≥0, later refined by Lieb’s permanental
inequality [7], Heyfron’s hook dominance theorem [4], and Stembridge’s positivity theory [14].
In contrast to real positivity onM⪰0, the complex zero locus of theimmanant polynomial
Pλ(X;M) := imm λ(X+M) forX= diag(x 1, . . . , xn)∈C n on the open right poly-half-planeH +
n :=
{diag(x1, . . . , xn) : Re(x k)>0 for allk∈[n]}(and its univariate diagonal restrictionP λ(x;M) :=
2020Mathematics Subject Classification.Primary 15A15, 15A45; Secondary 05E05, 26C10, 30C15.
Key words and phrases.Immanants, Hurwitz stability, half-plane property, Schur complement, positive-real func-
tions, Young lattice, Catalan polynomials.. Manuscript licensed under CC-BY-4.0. Verification suite and figure scripts licensed
under MIT and archived athttps://github.com/lluiseriksson/immanant-hurwitz-stability(releasev1.0.1).
1
AIRR.SCIENCE  ·  ARR-2026-1Q49F7GMRW8ZNT0V v1  [Mathematics]  28 Nov 2026

--- Page 2 ---
2 LLUIS ERIKSSON
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
Non-first-column boxes b(λ) = |λ| − ℓ(λ)
1
2
3
4
5
6
7
8
9
First row length λ1
Thm 1
Multivariate
(b ≤ 1)
Conj B
b ≤ 3
Boundary
Rank-1 universal stability (λ1 ≤ 4, Thm 3(b))
Hook destabilization (r ≥ 6, Thm 3(e))
(5, 1n − 5): n ≥ 7 S / n ∈ {5, 6} U
(6, 1n − 6) (Δ5 < 0 ∀n)
(24) stable (25) destabilizes (Δ4 < 0)
(214, 1, 1) S
(215, 1, 1) U (J⊕16
2 )
(33) on J⊕3
3
(42) on J⊕2
4
(3, 1) / (2, 2) (b = 2)
Hurwitz Stability Phase Diagram across the (b(λ), λ1) Young Lattice
Hurwitz stable on test family
Conditional (n ≥ 7 stable, n ∈ {5, 6} unstable)
Explicitly unstable (Thms 3(e), 4(b)-(c))
Figure 1.Hurwitz stability phase diagram across the (b(λ), λ 1) Young lattice. Uni-
versal multivariate stability holds atb(λ)≤1 (Theorem 1.1); rank-one stability across
all widths holds iffλ 1 ≤4 (Theorem 1.3); multi-block matricesJ ⊕k
r destabilize (2k)
atk≥5, (2 15,1,1) onJ ⊕16
2 (plotted with (213,1,1), (2 14,1,1) slightly vertically offset
aboveλ 1 = 2 for readability), (33), and (42) (Theorem 1.4).
immλ(xIn+M)) is far subtler. A polynomialP(x 1, . . . , xn) ismultivariate Hurwitz stable(or possesses
thehalf-plane property[2, 1]) ifP(X)̸= 0 for allX∈ H +
n ; a univariate polynomialP(x) isHurwitz
stable(resp.strictly Hurwitz stable) if all its roots satisfy Re(x)≤0 (resp. Re(x)<0).
Forλ= (1 n),P (1n)(X;M) = det(X+M) is trivially non-vanishing onH +
n because Re(X+M) =
Re(X)+M⪰Re(X)≻0. At the opposite extremeλ= (n), the permanent per(xI 5 +J5) of the 5×5
all-ones matrixJ 5 already has roots in Re(x)>0 (max Re(x)≈0.2398). This paper identifies the
exact structural boundary separating universal Hurwitz stability from complex-plane destabilization
across the Young lattice.
The governing coordinates are thefirst row lengthλ 1 and thenon-first-column box count
b(λ) :=|λ| −ℓ(λ) =|λ| −λ′
1 =
ℓ(λ)X
i=1
(λi −1),
whereℓ(λ) denotes the number of nonzero parts ofλandλ ′ is the conjugate partition. Notice that
b((1n)) = 0,b((2,1 n−2)) = 1, and every partitionλsatisfiesλ 1 ≤b(λ) + 1. Figure 1 summarizes the
complete phase diagram established by Theorems 1.1–1.4.
Main Results.Our first theorem resolves theb(λ)≤1 regime completely for arbitraryn≥2 and
arbitrary PSDM⪰0.
Theorem 1.1(Universal Multivariate Hurwitz Stability and Sharp Half-Plane Law atb(λ)≤1).Let
n≥2, letM⪰0be anyn×nHermitian positive semidefinite matrix, and letX= diag(x 1, . . . , xn)∈
H+
n . SetB:=X+MandR:=B −1.
(a)(Schur-Complement Disk Bound)For everyk∈[n],
Re(BkkRkk)> 3
4.

--- Page 3 ---
HURWITZ STABILITY DICHOTOMY OF IMMANANT POLYNOMIALS 3
(b)(Universal Positive-Real Ratio)The subdominant hook immanant satisfies
Re
imm(2,1n−2)(X+M)
det(X+M)

= Re
 nX
k=1
BkkRkk −1
!
> 3
4n−1≥ 1
2.
In particular,imm (2,1n−2)(X+M)is universally multivariate Hurwitz stable overH +
n .
(c)(Sharpness)For every evenn= 2k≥2, the bound in(a)and(b)is sharp: takingM=J ⊕k
2
(whereJ m =1 m1∗
m) andX= (y 3 +iy)I 2k withy >0, one haslim y→0+ Re(BkkRkk) = 3
4 and
hence
lim
y→0+
Re
 
imm(2,1n−2)(X+J ⊕k
2 )
det(X+J ⊕k
2 )
!
= 3
4n−1.
(d)(Quadrant Kantorovich Refinement)For univariateX=xI n withRe(x)>0, ifM=UΛU ∗
is a spectral decomposition withp ka :=|U ka|2, then for everyk∈[n],
Re(BkkRkk)≥ 1
2 + 1
2
nX
a=1
p2
ka ≥ 1
2 + 1
2n.
At small dimensionsn≤4, stability extends beyondb(λ) = 1, including full multivariate positive-
real separation atn= 3 and equal-diagonal quartet stability atn= 4.
Theorem 1.2(Small-nPositive-Real Separation and Equal-Diagonal Quartet Stability).
(a)(Completen= 3 Multivariate Positive-Real Separation)For every3×3Hermitian PSD
matrixM⪰0and everyX= diag(x 1, x2, x3)∈ H+
3 ,
Re
 per(X+M)
imm(2,1)(X+M)

>0.
In particular,per(X+M)is universally multivariate Hurwitz stable overH +
3 .
(b)(Exact Equal-Diagonaln= 4 Quartet Stability)LetR⪰0be any4×4Hermitian correlation
matrix (R kk = 1fork= 1, . . . ,4). Then all Hurwitz minors ofper(xI 4 +R)are strictly
positive (∆3(per(xI4 +R))≥64), soper(xI 4 +R)is strictly Hurwitz stable. Furthermore,
1
2imm(2,2)(xI4 +R)has∆ 1 = 4,∆ 2 = 20 + 1
2C3 >0,∆ 3 = 1
4(256−C 2
3 −64S 2,2)≥0, and all
roots in the closed left half-planeRe(x)≤0.
RestrictingM=vv ∗ to the rank-one cone yields an exact algebraic theory that characterizes first-
row stability, connects rectangular immanants to Laguerre moments, proves universalb= 2 rank-one
separation, and settles every hook partition onJ n.
Theorem 1.3(Rank-One Master Formula,λ 1 ≤4 Threshold, Laguerre Law,b= 2 Separation, and
Hook Trichotomy).Letv∈C n withw i :=|v i|2 ≥0fori∈[n], and letλ⊢n.
(a)(Multivariate Rank-One Master Formula)For everyX= diag(x 1, . . . , xn),
immλ(X+vv ∗) =
λ1X
k=0
ck(λ)
X
S⊆[n]
|S|=k

Y
j∈S
wj


 Y
i/∈S
xi
!
, c k(λ) :=k!
X
µ⊢n−k
λ/µ∈Hk
fµ,
whereλ/µ∈ Hk means thatλ/µis a horizontalk-strip.
(b)(Widthλ 1 ≤4 Threshold)For everyn≥1, every partitionλ⊢nwithλ 1 ≤4, and every
v∈C n, the univariate polynomialimm λ(xIn +vv ∗)has all roots inRe(x)≤0(and strictly in
Re(x)<0outside zero roots whenk 0 :=|{i:w i >0}| ≥1is accounted for). Conversely, for
everyr≥5,λ= (r)fails Hurwitz stability onJ r; hence universal rank-one Hurwitz stability
over all shapes of widthλ 1 =rholds if and only ifr≤4.

--- Page 4 ---
4 LLUIS ERIKSSON
(c)(Exact Rank-One Rectangle Laguerre Law)For any rectangular partitionλ= (w k)⊢n=wk,
imm(wk)(xIwk +J wk) =f (wk)xwk−w
wX
j=0
w
j

(k)j xw−j = f(wk)xwk−w
Γ(k)
Z ∞
0
e−ttk−1(x+t) w dt,
where(k) j :=k(k+ 1)···(k+j−1)is the rising factorial.
(d)(Rank-Oneb= 2 Positive-Real Law)For everyn≥4and everyv∈C n withe 2(w)>0, both
ratios
imm(3,1n−3)(xIn +vv ∗)
imm(2,1n−2)(xIn +vv ∗) and imm(2,2,1n−4)(xIn +vv ∗)
imm(2,1n−2)(xIn +vv ∗)
are strictly positive-real onRe(x)>0(and equal to the positive constant n−2
2 or n(n−3)
2(n−1) when
e2(w) = 0).
(e)(Complete Hook Trichotomy onJ n)For every hookλ= (r,1 n−r)with1≤r≤n,
imm(r,1n−r)(xIn +J n) =
n−1
r−1

xn−rQr,n(x), Q r,n(x) :=x r +n(r−1)!
r−1X
m=0
xm
m! .
The factorQ r,n(x)obeys an exact trichotomy:
(i) Forr≤4:Q r,n is strictly Hurwitz stable for alln≥r.
(ii) Forr= 5:Q 5,n is unstable forn∈ {5,6}and strictly Hurwitz stable for alln≥7.
(iii) Forr≥6:Q r,n has at least one root inRe(x)>0for everyn≥r.
Crucially, bounded first rowλ 1 ≤4 doesnotsuffice for multi-block PSD matricesM⪰0. Our
fourth theorem exhibits the exact multi-block Catalan–Chebyshev mechanism through which small-
width shapes destabilize as soon asb(λ)≥5.
Theorem 1.4(Multi-Block Catalan–Chebyshev Destabilization).
(a)(Two-Column Generating Function onJ ⊕k
2 )For allk≥1and0≤r≤k, the immanant
imm(2r,12k−2r)(xI2k +J ⊕k
2 )equals the coefficient[z r]ofz r in
Gk(x, z) := (1−z)

x(x+ 2)(1 +z) 2 + 2z
k
.
(b)(Exact Catalan Dichotomy atλ 1 = 2)Specializing tor=kgives the Catalan–Chebyshev
polynomial
P(2k)(x;J ⊕k
2 ) =
kX
m=0
k
m

2k−mCm xm(x+ 2) m, C m := 1
m+ 1
2m
m

,
which is strictly Hurwitz stable if and only ifk≤4. Fork∈ {1,2,3,4}, all2kHurwitz
minors ofP (2k) are strictly positive. For everyk≥5, the reciprocal polynomialR k(t) :=
t2kP(2k)(1/t;J ⊕k
2 )has strictly negative4×4Hurwitz determinant
∆4(Rk) =− 24kk2(k−1)
302400 g7(k)<0,
whereg 7(k) := 4654k7 −10136k 6 −79166k 5 −16796k 4 + 539221k3 + 402511k2 −2051184k+
806796satisfiesg 7(5 +u)>0for allu≥0; moreover∆ 3(Rk)<0for allk≥7.
(c)(Explicit Negative Integer Certificates atλ 1 ∈ {2,3,4})The polynomialsimm (215,1,1)(xI32 +
J⊕16
2 )(after factoring outx),imm (33)(xI9 +J ⊕3
3 ), andimm (42)(xI8 +J ⊕2
4 )all possess roots
inRe(x)>0, certified by strictly negative exact integer Hurwitz determinants∆ 31,∆ 9, and
∆8.

--- Page 5 ---
HURWITZ STABILITY DICHOTOMY OF IMMANANT POLYNOMIALS 5
The remainder of the paper is organized as follows. Section 2 establishes the representation-
theoretic and polynomial-stability preliminaries. Sections 3–6 contain complete, self-contained proofs
of Theorems 1.1–1.4. Section 7 summarizes the exact symbolic/rational verification suite and formu-
lates Conjectures 7.1 and 7.2.
2.Preliminaries and Representation-Theoretic Reductions
We collect the symmetric-group character identities and complex-polynomial criteria invoked
throughout the proofs. For a partitionλ= (λ 1 ≥λ 2 ≥ ··· ≥λℓ >0)⊢n, its conjugateλ ′ has
partsλ ′
j =|{i:λ i ≥j}|, soℓ(λ) =λ ′
1 andb(λ) =n−λ ′
1. The degreef λ =χ λ(id) is given by the
Frame–Robinson–Thrall hook-length formula [3]
fλ = n!Q
(i,j)∈λ hλ(i, j), h λ(i, j) := (λi −j) + (λ ′
j −i) + 1.(1)
Tensoring with the sign representation conjugates the partition:χ λ′(σ) = sgn(σ)χ λ(σ) for allσ∈
Sn [10]. Moreover, for any Hermitian matrixM=M ∗, conjugating every permutationσtoσ −1
yields Q
i Mi,σ(i) = Q
i Mi,σ−1(i); sinceχ λ(σ−1) =χ λ(σ)∈Z, the polynomial imm λ(xIn +M) always
has real coefficients.
Letp(x) =a 0xN +a1xN−1 +···+a N ∈R[x] witha 0 >0. ItsN×NHurwitz matrixH(p) has entries
H(p)ij =a 2j−i (with 1≤i, j≤Nanda m := 0 outside 0≤m≤N), and its leading principal minors
are ∆m(p) := detH(p) [m],[m] for 1≤m≤N[6, 11]. By the Routh–Hurwitz theorem,pis strictly
Hurwitz stable if and only if ∆ m(p)>0 for all 1≤m≤N. Under Li´ enard–Chipart [8], ifa m >0 for
allm≥0, then strict Hurwitz stability is equivalent to ∆ m(p)>0 for oddm(or equivalently even
m). Whena N >0, the reciprocal polynomialR(x) :=x N p(1/x) has roots{1/α:p(α) = 0}; since
z7→1/zpreserves the open left half-plane,pis strictly Hurwitz stable if and only ifRis strictly
Hurwitz stable.
For boundary arguments, we repeatedly combine two classical complex-analytic principles:
Lemma 2.1(Hurwitz Continuity and Hermite–Biehler Criterion [11]).
(i)(Root Continuity)If a sequence of monic polynomialsp ε →pcoefficient-wise and everyp ε
has all roots inRe(x)<0, then every root ofpsatisfiesRe(x)≤0.
(ii)(Hermite–Biehler)Writep(iy) =U(y) +iV(y)fory∈Rwith real polynomialsU, V. Suppose
p(x)has all roots inRe(x)≤0andp(0)̸= 0. Writingp(x) = fW(x)ep(x)where fW(x) =Qs
j=1(x2 +y 2
j )(y j >0) gathers all imaginary-axis roots andep(x)is strictly Hurwitz stable,
we haveU(y) =W(y) eU(y)andV(y) =W(y) eV(y)whereW(y) = Qs
j=1(y2
j −y 2)and both
eU, eVhave only real simple roots. Consequently, every root ofU(y)and every root ofV(y)
must be real.
3.Universal Multivariate Stability atb(λ)≤1
We prove Theorem 1.1 via a Schur-complement reduction on range(M k)⊕ker(M k), the operator
Cayley equivalence, and an exact rational sharpness family.
Proof of Theorem 1.1.Part (a).Fixk∈[n]. Without loss of generality (by permuting indices),
takek= 1 and partitionB=X+Mas
B=

x1 +m 11 v∗
v X 1 +M 1

, M=

m11 v∗
v M 1

⪰0,
whereX 1 := diag(x2, . . . , xn) satisfies Re(X1)≻0 andM 1 ⪰0. Notice thatB 1 :=X 1 +M1 is strictly
accretive (Re(B1) = Re(X1) +M 1 ≻0), hence invertible, and by block inversion the (1,1)-entry of
R=B −1 isR 11 =
 
B11 −v ∗B−1
1 v
−1.

--- Page 6 ---
6 LLUIS ERIKSSON
Ifm 11 = 0, thenM⪰0 forcesv= 0, soB 11R11 = 1 and Re(B11R11) = 1> 3
4. Assume henceforth
thatm 11 >0. BecauseM⪰0, the vectorvlies in range(M 1) and satisfiesm 11 −v ∗M+
1 v≥0,
whereM +
1 is the Moore–Penrose pseudoinverse ofM 1 [5]. LetC n−1 = range(M1)⊕ker(M 1) be the
orthogonal decomposition alongM 1; in an adapted orthonormal basis,M 1 =M 11 ⊕0 withM 11 ≻0
on range(M1), whileX 1 =

X11 X12
X21 X22

has Re(X1)≻0 and thus Re(X 22)≻0.
By block inversion ofX 1 + (M11 ⊕0), the upper-left (range(M 1)×range(M 1)) block ofB −1
1 is
(M11 + eX1)−1, where
eX1 :=X 11 −X 12X−1
22 X21.
We claim that Re( eX1)≻0 on range(M 1). Indeed, for any nonzerou 1 ∈range(M 1), setu 2 :=
−X−1
22 X21u1 andu:= (u 1, u2)T ̸= 0. BecauseX 21u1 +X 22u2 = 0, we have
u∗X1u=u ∗
1(X11u1 +X 12u2) +u ∗
2(X21u1 +X 22u2) =u ∗
1 eX1u1,
and taking real parts gives Re(u ∗
1 eX1u1) =u ∗ Re(X1)u >0.
Writev 1 :=M −1/2
11 v|range(M1), so∥v 1∥2
2 =v ∗M+
1 v≤m 11. Ifv 1 = 0, thenv= 0 andB 11R11 = 1.
Assumev 1 ̸= 0 and putα:=∥v 1∥2
2/m11 ∈(0,1]. DefiningT:=I+M −1/2
11 eX1M−1/2
11 on range(M1),
we have Re(T) =I+M −1/2
11 Re( eX1)M−1/2
11 ≻I. By the matrix Cayley equivalence, Re(T)≻Iholds
if and only if
0≺T ∗ +T−2I⇐⇒2Z ∗Z≺Z ∗ +Z⇐⇒
 
Z− 1
2I
∗  
Z− 1
2I

≺ 1
4I⇐⇒


Z− 1
2I


op < 1
2,
whereZ:=T −1. Consequently, the normalized Rayleigh quotientw:= (v ∗
1T−1v1)/∥v1∥2
2 satisfies
|w− 1
2|< 1
2, which is equivalent to Re(1/w)>1. WritingV:= 1/w(so Re(V)>1) andU:=
B11/m11 = 1 +x 1/m11 (so Re(U)>1), we obtain
v∗B−1
1 v=v ∗
1T−1v1 =∥v 1∥2
2w= αm11
V , B 11R11 = m11U
m11U−αm 11/V = UV
UV−α .
SettingZ 0 :=UV, a direct calculation gives
4 Re
 Z0
Z0 −α

−3 = 4 Re
 
Z0(Z0 −α)

−3|Z 0 −α| 2
|Z0 −α| 2
= |Z0 +α| 2 −4α 2
|Z0 −α| 2 = α2 
|(U/α)V+ 1| 2 −4

|Z0 −α| 2 .
PutU/α=c+isandV=d+it; since 0< α≤1, we havec= Re(U)/α >1 andd= Re(V)>1.
Expanding|(c+is)(d+it) + 1| 2 −4 = (cd−st+ 1) 2 + (ct+ds) 2 −4 yields the exact identity
|(c+is)(d+it) + 1| 2 −4 =
 
(cd+ 1) 2 −4

+ (s−t) 2 + (c2 −1)t 2 + (d2 −1)s 2 +s 2t2 >0,(2)
becausecd >1 andc 2 −1, d2 −1>0. Thus Re(B 11R11)> 3
4 (and simultaneouslyZ 0 ̸=α).
Part (b).The irreducible representation ofS n indexed by (n−1,1) is the (n−1)-dimensional
standard representationV std, whose character isχ (n−1,1)(σ) =c 1(σ)−1, wherec 1(σ) =|{i∈[n] :
σ(i) =i}|. Since (2,1 n−2) = (n−1,1) ′, conjugation givesχ (2,1n−2)(σ) = sgn(σ)(c1(σ)−1). Grouping
permutations by their fixed points yields
imm(2,1n−2)(B) =
X
σ∈Sn
c1(σ) sgn(σ)
nY
i=1
Bi,σ(i) −det(B) =
nX
k=1
Bkk detB[k c |k c]−det(B),
whereB[k c |k c] is the (n−1)×(n−1) principal submatrix obtained by deleting row and column
k. Since Re(B)⪰Re(X)≻0, det(B)̸= 0 everywhere onH +
n , and Jacobi’s cofactor identity gives

--- Page 7 ---
HURWITZ STABILITY DICHOTOMY OF IMMANANT POLYNOMIALS 7
10−3 10−2 10−1 100
Imaginary perturbation parameter y (log scale)
0.75
0.80
0.85
0.90
0.95
1.00
Re(BkkRkk)
Sharp limit 3
4 as y → 0 +
(a) Sharp Schur-complement saturation on J2
Re(BkkRkk) on J2 at x = y3 + iy
Universal lower bound 3/4
Diagonal limit 1 (y → ∞)
2 3 4 5 6 7 8 9 10
Matrix dimension n
0
2
4
6
8
Re(imm(2, 1n − 2)(X + M)/det(X + M))
(b) Universal half-plane bound 3
4n − 1 (Theorem 1(b))
Sharp universal floor 3
4n − 1
J⊕k
2  at x = y3 + iy (y = 10−3)
Random Hermitian PSD trials
Figure 2.Sharpness of Theorem 1.1. (a) Exact convergence Re(B kkRkk)→ 3
4 onJ 2
alongx=y 3 +iy. (b) Universal lower bound 3
4n−1 saturated byJ ⊕k
2 across even
n= 2k, with random Hermitian PSD trials strictly above the floor.
detB[k c |k c]/det(B) =R kk. Applying Part (a) term by term gives
Re
imm(2,1n−2)(B)
det(B)

=
nX
k=1
Re(BkkRkk)−1> 3
4n−1≥ 1
2.
Because det(B)̸= 0 and the real part of the ratio is strictly positive, imm (2,1n−2)(X+M)̸= 0 on all
ofH +
n .
Part (c).Letn= 2k≥2,M=J ⊕k
2 , andX=xI 2k withx=y 3 +iy(y >0). By block-diagonality,
each 2×2 blockB (2) =

x+ 1 1
1x+ 1

has inverse entryR kk = x+1
x(x+2), soB kkRkk = (x+1)2
x(x+2) and
Re(BkkRkk) = y10 + 4y7 + 2y6 + 5y4 + 4y3 +y 2 + 2y+ 3
y10 + 4y7 + 2y6 + 4y4 + 4y3 +y 2 + 4 = 3
4 + 1
2y+O(y 2)
asy→0 +. Hence lim y→0+ Re(BkkRkk) = 3
4. By Part (b), the real part of the ratio imm (2,1n−2)/det
equalsnRe(B kkRkk)−1→ 3
4n−1 (Figure 2).
Part (d).LetX=xI n withx=r+it(r >0, t∈R) and diagonalizeM=UΛU ∗ with eigenvalues
λ1, . . . , λn ≥0. SetZ a :=x+λ a =r a +it, wherer a :=r+λ a >0, andp ka :=|U ka|2 ≥0
(Pn
a=1 pka = 1). ThenB kk = Pn
a=1 pkaZa andR kk = Pn
b=1 pkbZ−1
b , so
BkkRkk =
nX
a=1
p2
ka +
X
1≤a<b≤n
pkapkb
Za
Zb
+ Zb
Za

.
BecauseZ a andZ b share the exact imaginary partt, expanding the real part gives the exact rational
identity
Re
Za
Zb
+ Zb
Za

−1 = rarb
 
(ra −r b)2 +r arb

+ 2rarbt2 +t 4
(r2a +t 2)(r2
b +t 2) >0.
Thus Re(Za/Zb +Z b/Za)>1 for alla, b∈[n], whence
Re(BkkRkk)≥
nX
a=1
p2
ka +
X
1≤a<b≤n
pkapkb =
nX
a=1
p2
ka + 1− Pn
a=1 p2
ka
2 = 1
2 + 1
2
nX
a=1
p2
ka ≥ 1
2 + 1
2n,
the final step following from Cauchy–Schwarz ( Pn
a=1 p2
ka ≥ 1
n(P
a pka)2 = 1
n).□

--- Page 8 ---
8 LLUIS ERIKSSON
4.Small-nSeparation and Equal-Diagonal Quartet Stability
We next prove Theorem 1.2, handling boundary degeneracies via correlation regularization and
proving then= 3 andn= 4 bounds algebraically.
Proof of Theorem 1.2.Part (a).LetM= (m ij)⪰0 andX= diag(x 1, x2, x3)∈ H+
3 . Recall the
character values onS 3:χ (3) ≡1, whereasχ (2,1)(id) = 2,χ (2,1)((ij)) = 0, andχ (2,1)((ijk)) =−1.
Case 1: Some diagonal entrym kk = 0.By permutation symmetry, assumem 33 = 0. SinceM⪰0,
the third row and column ofMvanish, soX+M= (X 2 +M 2)⊕(x 3). Only permutations fixing 3
contribute, giving
per(X+M) =
 
B11B22 +|m 12|2
x3,imm (2,1)(X+M) = 2B 11B22x3,
sinceχ (2,1)((12)) = 0. Ifm 11 = 0 orm 22 = 0, thenm 12 = 0 and the ratio is 1
2 >0. Ifm 11, m22 >0,
setz j :=B jj /mjj = 1 +x j/mjj (Re(zj)>1) andρ:=|m 12|2/(m11m22)∈[0,1], so
per(X+M)
imm(2,1)(X+M) = 1
2

1 + ρ
z1z2

.
Writez j =r jeiθj with|θ j|< π
2 andr j >secθ j, and setu j := tanθ j ∈R. We claim Re(1/(z 1z2)) =
cos(θ1 +θ2)/(r1r2)>− 1
8. Indeed, if cos(θ 1 +θ2)≥0, then Re(1/(z 1z2))≥0>− 1
8 trivially. If instead
cos(θ1 +θ 2)<0, then multiplying 0<(r 1r2)−1 <cosθ 1 cosθ 2 by the negative factor 8 cos(θ 1 +θ 2)
and using cos(θ1 +θ 2) cosθ1 cosθ 2 = 1−u1u2
(1+u2
1)(1+u2
2) gives
8 Re
 1
z1z2

+ 1 = 8 cos(θ1 +θ 2)
r1r2
+ 1> 8(1−u 1u2)
(1 +u 2
1)(1 +u 2
2) + 1 = (u1u2 −3) 2 + (u1 −u 2)2
(1 +u 2
1)(1 +u 2
2) ≥0.
Hence in all cases Re(1/(z 1z2))>− 1
8 and Re(per/imm(2,1)) = 1
2(1 +ρRe(1/(z 1z2)))> 1
2(1− 1
8) =
7
16 >0.
Case 2:m 11, m22, m33 >0.DefineD:= diag(m 11, m22, m33)≻0. SettingW:=D −1X=
diag(w1, w2, w3)∈ H+
3 andR:=D −1/2MD−1/2 ⪰0, we haveR kk = 1 andX+M=D 1/2(W+
R)D1/2. Because both per and imm (2,1) scale by det(D)>0 under congruence byD 1/2, the ratio
f(W;R) := per(W+R)/imm (2,1)(W+R) agrees with per(X+M)/imm (2,1)(X+M).
To avoid any boundary pole when rank(R) = 1, fixδ∈(0,1) and pass to the strictly positive
definite correlation matrixR δ := (1−δ)R+δI 3 ≻0. Lettinga:=|(R δ)23|2,b:=|(R δ)13|2,d:=
|(Rδ)12|2, andc:= Re
 
(Rδ)12(Rδ)23(Rδ)31

(equivalently Re
 
(Rδ)12(Rδ)23(Rδ)13

sinceR δ =R ∗
δ),
we have 0≤a, b, d≤(1−δ) 2 <1,|c| ≤
√
abd <1, and det(R δ) = 1−a−b−d+ 2c >0. Direct
expansion ofS 3 gives
per(W+R δ) =w 1w2w3 + (w1w2 +w 1w3 +w 2w3)
+ (1 +a)w1 + (1 +b)w2 + (1 +d)w3 + (1 +a+b+d+ 2c),
imm(2,1)(W+R δ) = 2w1w2w3 + 2(w1w2 +w 1w3 +w 2w3) + 2(w1 +w 2 +w 3) + 2(1−c).
Crucially, foreveryW= diag(w 1, w2, w3)∈ H+
3 (including the pure imaginary boundaryiR 3 and
every mixed boundary face where one or two Re(w k) = 0), the shifted matrix fW:=W+δI 3 lies
strictly in the open poly-half-planeH +
3 (Re(wk +δ)≥δ >0 fork= 1,2,3), while (1−δ)R⪰0 is
Hermitian PSD. WritingW+R δ = fW+ (1−δ)R, Theorem 1.1(b) guarantees imm (2,1)(W+R δ)̸= 0
on all of H+
3 (in fact, on the open neighborhood{Re(w k)>−δ}). Consequently,f δ(W) :=f(W;R δ)
is holomorphic on an open neighborhood of the entire closed orthant H+
3 .
Evaluating on the boundaryW=iT(t= (t 1, t2, t3)T ∈R 3) and writingy:= (t 2t3, t1t3, t1t2)T , the
numerator of Re(fδ(iT)) decomposes into homogeneous even-degree forms:
Re

per(iT+R δ) imm(2,1)(iT+R δ)

=G 0 +t T G2t+y T G4y+ 2(t 1t2t3)2,(3)

--- Page 9 ---
HURWITZ STABILITY DICHOTOMY OF IMMANANT POLYNOMIALS 9
whereG 0 = 2(1−c)(1 +a+b+d+ 2c) and
G2 =


2(a+ 1)−(c+d)−(b+c)
−(c+d) 2(b+ 1)−(a+c)
−(b+c)−(a+c) 2(d+ 1)

, G 4 =


2−d−b
−d2−a
−b−a2

.
ClearlyG 0 >0 (asc <1 and 1 +a+b+d+ 2c= det(R δ) + 2(a+b+d)>0) andG 4 ≻0 by strict
diagonal dominance (2> d+bsinceb, d <1). We prove thatG2 is also diagonally dominant, verifying
the first row (the remaining two follow symmetrically): we must show 2(a+ 1)≥ |c+d|+|b+c|.
•Ifc <0: whenc+d≥0 andb+c≥0,|c+d|+|b+c|=b+d+ 2c < b+d <2≤2(a+ 1); when
c+d <0 andb+c <0, det(R δ)>0 gives−2c <1−a−b−d, so|c+d|+|b+c|=−2c−b−d <
1−a−2b−2d≤1<2(a+ 1); whenb+candc+dhave opposite signs (sayb+c≥0> c+d),
|c+d|+|b+c|=b−d≤1<2(a+ 1).
•Ifc≥0: then|c+d|+|b+c|=b+d+2c. Rotating column phases ofR δ so (Rδ)12 =s:=
√
d∈[0,1)
and (R δ)13 =τ:=
√
b∈[0,1), write (R δ)23 =ξ+iηwitha=ξ 2 +η 2 andc=sτξ. Here
det(Rδ)>0 is the disk (ξ−sτ) 2 +η 2 < ρ2
0, whereρ 0 :=
p
(1−s 2)(1−τ 2). Rewriting the gap
yields
2(a+ 1)−(b+d+ 2c) = 2
h
ξ− sτ
2
2
+η 2
i
+ 2−s 2 −τ 2 − 1
2s2τ2.
If 1
2sτ≤ρ 0, then (1−sτ) 2 ≥ρ 2
0 ≥ 1
4s2τ2 givessτ≤ 2
3, so 2−s 2 −τ 2 − 1
2s2τ2 =
 
1−s 2 −τ 2 +
3
4s2τ2
+
 
1− 5
4s2τ2
≥(ρ 2
0 − 1
4s2τ2) + 4
9 >0. If 1
2sτ > ρ0, the triangle inequality on the disk
gives
q
(ξ− 1
2sτ)2 +η 2 > 1
2sτ−ρ 0, so
2(a+ 1)−(b+d+ 2c)>2
sτ
2 −ρ 0
2
+ 2−s 2 −τ 2 − 1
2s2τ2
= 4−3(s 2 +τ 2) + 2s2τ2 −2
 
s
p
1−τ 2 
τ
p
1−s 2
≥4−4(s 2 +τ 2) + 4s2τ2 = 4(1−s 2)(1−τ 2)>0,
by AM–GM.
ThusG 2 ⪰0 and Re(f δ(iT))>0 for allT∈R 3. For fixedw 2, w3 ∈ H+
1 ,w 1 7→f δ(w1, w2, w3) is
holomorphic on H+
1 with finite limit (w2+1)(w3+1)+a
2(w2+1)(w3+1) as|w 1| → ∞(since Re(wj +1)≥1). Applying the
one-variable Phragm´ en–Lindel¨ of / harmonic minimum principle successively inw1,w 2, andw 3 shows
Re(fδ(W))≥0 onH +
3 . Lettingδ→0 + yields Re(f(W;R))≥0 onH +
3 ; becausef(xI 3;R)→ 1
2 >0
asx→+∞, the strong minimum principle for harmonic functions guarantees Re(f(W;R))>0
everywhere onH +
3 .
Part (b).For any 4×4 Hermitian correlation matrixR= (r ij)⪰0 (r ii = 1), define the invariants
S2 :=
X
0≤i<j≤3
|rij|2, S 2,2 :=|r 01|2|r23|2 +|r 02|2|r13|2 +|r 03|2|r12|2,
C3 := 2
X
0≤i<j<ℓ≤3
Re(rijrjℓrℓi), C 4 := 2
X
4-cycles
Re(ri1i2 ri2i3 ri3i4 ri4i1 ),
where theC 4 sum runs over the three undirected 4-cycles ofK 4. Expandingχ (4) ≡1 andχ (2,2)
(χ(2,2)(14) = 2,χ (2,2)(2,1 2) = 0,χ (2,2)(22) = 2,χ (2,2)(3,1) =−1,χ (2,2)(4) = 0) gives
per(xI4 +R) =x 4 + 4x3 + (6 +S2)x2 + (4 + 2S2 +C 3)x+ (1 +S 2 +S 2,2 +C 3 +C 4),
1
2imm(2,2)(xI4 +R) =x 4 + 4x3 + 6x2 +
 
4− 1
2C3

x+
 
1 +S 2,2 − 1
2C3

.
SinceR⪰0 withR ii = 1, every entry satisfies|r ij| ≤1, whenceS 2 ∈[0,6],S 2,2 ∈[0,3],|C 3| ≤8,
and|C 4| ≤6. Moreover, all immanants of a PSD matrix are nonnegative by Schur’s theorem [12], so
1
2imm(2,2)(R) = 1 +S 2,2 − 1
2C3 ≥0; for the permanent, iterating Lieb’s permanental inequality [7]

--- Page 10 ---
10 LLUIS ERIKSSON
on 1×1 and complementary principal blocks yields strict positivity of both the constant and linear
coefficients of per(xI4 +R):
a4 = per(R)≥
3Y
k=0
Rkk = 1>0, a 3 = 4 + 2S2 +C 3 =
3X
j=0
per
 
R[{j}c]

≥
3X
j=0
1 = 4>0.
For per(xI4 +R), we have ∆ 1 = 4>0, ∆ 2 = 20 + 2S2 −C 3 ≥12>0, and
∆3(per(xI4 +R)) = 64 + 32S2 + 4S2
2 −C 2
3 −16S 2,2 −16C 4.
Writingx e :=|r ij|2 ∈[0,1] for the six edgeseofK 4 andm 1, m2, m3 for the products of opposite
edge moduli (S 2,2 =m 2
1 +m 2
2 +m 2
3), we have|C 4| ≤2(m1m2 +m 1m3 +m 2m3)≤2S 2,2 and
C2
3 ≤16 P
T
Q
e∈T xe ≤ 16
3
P
T
P
e∈T xe = 32
3 S2 by Cauchy–Schwarz over the four trianglesTofK 4
(sincex e ∈[0,1] givesx axbxc ≤ xa+xb+xc
3 ). ExpandingS 2
2 = P
e x2
e + 2 P
e∼f xexf + 2S2,2 yields
4S2
2 −48S 2,2 ≥ −40S2,2 ≥ −20S2 (as 2xaxb ≤x a +x b on [0,1]), so
∆3(per(xI4 +R))≥64 + 4
3S2 + 4
X
e
x2
e + 8
X
e∼f
xexf ≥64>0.
Since all coefficients and ∆ 1,∆ 2,∆ 3 are strictly positive, per(xI 4 +R) is strictly Hurwitz stable by
Li´ enard–Chipart.
For 1
2imm(2,2)(xI4 +R), we compute directly: ∆ 1 = 4>0, ∆ 2 = 20 + 1
2C3 ≥16>0, and
∆3
 1
2imm(2,2)(xI4 +R)

= 256−C 2
3 −64S 2,2
4 ≥ 256−64−192
4 = 0,
using onlyC 2
3 ≤64 andS 2,2 ≤3. WheneverR≻0 strictly (in particular, along the perturbation
Rε := (1−ε)R+εI 4 forε∈(0,1)), every off-diagonal entry satisfies|(R ε)ij| ≤1−ε <1, so
C3(Rε)2 +64S2,2(Rε)<256 strictly, giving ∆ 3 >0 and strict positivity of the constant termc 4(Rε)≥
(1−ε) 4c4(R) +ε 4 >0 (indeed, imm (2,2)(Rε)≥2 det(R ε)>0 by Schur’s theorem). Hence all four
roots of imm (2,2)(xI4 +R ε) lie in Re(x)<0; lettingε→0 + via Lemma 2.1(i) places all roots of
imm(2,2)(xI4 +R) in Re(x)≤0. (Equality ∆ 3 = 0 is attained atR=J 4, where 1
2imm(2,2)(xI4 +J4) =
x2(x2 + 4x+ 6).) □
5.Rank-One Theory, Laguerre Rectangles, and Hook Trichotomy
We now prove Theorem 1.3, establishing the complete rank-one picture.
Proof of Theorem 1.3.Part (a).Writev i = √wieiθi. Along any cycle (i 1 . . . im) ofσ∈S n of length
m≥2, the phase factors telescope: Qm
s=1(visvis+1 ) = Qm
s=1
√wiswis+1 = Qm
s=1 wis. ExpandingQn
i=1(xiδi,σ(i) +v ivσ(i)) over the subsetS⊆[n] of indices where we selectv ivσ(i) (soσ(i) =ion
Sc := [n]\S, i.e.,σ=τ×id Sc forτ∈S S) gives
immλ(X+vv ∗) =
X
S⊆[n]

Y
j∈S
wj


 Y
i/∈S
xi
! X
τ∈SS
χλ(τ×id Sc).
If|S|=k, then P
τ∈Sk χλ(τ×id n−k) =k! P
µ⊢n−k mµχµ(idn−k), wherem µ =⟨χ λ ↓Sn
Sk×Sn−k
,1 Sk ⊗χµ⟩.
By Frobenius reciprocity and Pieri’s rule [10, 13],m µ =⟨χ λ,(1 Sk ⊗χ µ)↑ Sn⟩equals 1 ifλ/µis a
horizontalk-strip and 0 otherwise. Since any horizontal strip has at most one box per column,k≤λ 1,
proving Part (a).
Part (b).Assumeλ 1 ≤4. Leth 1 ≥h 2 ≥h 3 ≥h 4 ≥0 be the column lengths ofλ(soλ ′ =
(h1, h2, h3, h4) andn= P4
j=1 hj), and define the gapsd 4 :=h 4,d 3 :=h 3 −h 4,d 2 :=h 2 −h 3,

--- Page 11 ---
HURWITZ STABILITY DICHOTOMY OF IMMANANT POLYNOMIALS 11
d1 :=h 1 −h2 ∈Z ≥0. Settingx j :=h j +4−jgivesx 1 > x2 > x3 > x4 =d 4 ≥0 and, by the Frobenius
determinant formula forf λ′
=f λ [10],
fλ = n!Q4
j=1 xj!
∆(x),∆(x) :=
Y
1≤i<j≤4
(xi −x j).
A horizontalk-stripλ/µremoves at most one box from the bottom of each of the four columns,
corresponding to subsetsS⊆ {1,2,3,4}with|S|=ksuch thatx j −1≥x j+1 + 1 wheneverj∈S, j+
1/∈Sandx 4 ≥1 if 4∈S. Remarkably, if 4∈Swithx 4 = 0 then Q
j∈S xj = 0, while ifj∈S, j+1/∈S
withx j −1 =x j+1 then ∆(x−1 S) = 0. Therefore, setting ˜ck(λ) :=
 n
k

ck(λ) = n!
(n−k)!
P
λ/µ∈Hk fµ,
every invalid subset drops out automatically and the normalized ratiosR k := ˜ck(λ)/fλ are exact
polynomials in (d1, d2, d3, d4):
Rk(d1, d2, d3, d4) =
X
S⊆{1,2,3,4}
|S|=k

Y
j∈S
xj

 ∆(x−1 S)
∆(x) (0≤k≤4).
Explicitly,R 0 = 1,R 1 =d 1 + 2d2 + 3d3 + 4d4 =n,R 4 =d 4(d3 +d 4 + 1)(d2 +d 3 +d 4 + 2)(d1 +d 2 +
d3 +d 4 + 3), and
R2 =d 1d2 + 2d1d3 + 3d1d4 +d 2
2 + 4d2d3 + 6d2d4 +d 2 + 3d2
3 + 9d3d4 + 3d3 + 6d2
4 + 6d4,
R3 =d 1d2d3 + 2d1d2d4 +d 1d2
3 + 4d1d3d4 +d 1d3 + 3d1d2
4 + 3d1d4 +d 2
2d3 + 2d2
2d4 + 2d2d2
3
+ 8d2d3d4 + 3d2d3 + 6d2d2
4 + 8d2d4 +d 3
3 + 6d2
3d4 + 3d2
3 + 9d3d2
4 + 15d3d4 + 2d3
+ 4d3
4 + 12d2
4 + 8d4.
LetD 2 :=R 1R2 −R0R3 andD 3 :=R 1R2R3 −R0R2
3 −R2
1R4. Substitutingd 4 = 1+u 4 (valid whenever
λ1 = 4, withd 1, d2, d3, u4 ≥0) gives polynomials in (d 1, d2, d3, u4) every single monomial coefficient
of which is at least +1, with constant termsD 2(d4 = 1)≥24 andD 3(d4 = 1)≥192. Likewise, when
λ1 = 3 (d 4 = 0, d3 = 1 +u 3), every monomial coefficient ofD 2(d1, d2,1 +u 3,0) is at least +1 with
constant term 12.
Now fixw∈R n
≥0 and letk 0 :=|{i∈[n] :w i >0}|. Ifk 0 = 0, thenP λ(x; 0) =f λxn has only zero
roots. Assume henceforth thatk 0 ≥1, and setm:= min(λ 1, k0)∈ {1,2,3,4}. Then the normalized
elementary symmetric averages ˆek :=e k(w)/
 n
k

satisfy ˆek >0 for 0≤k≤mand ˆe k = 0 fork > m.
Because everyd j ≥0 andR k >0 for 0≤k≤λ 1, we factor
Pλ(x;vv ∗) =f λxn−mQ0(x), Q 0(x) :=
mX
k=0
Rkˆekxm−k,
where allm+ 1 coefficients ofQ 0(x) are strictly positive. By Newton’s inequalities [5] onw∈R n
≥0,
ˆe2
k ≥ˆek−1ˆek+1 holds for every 1≤k≤m−1, yielding ˆe 3 ≤ˆe1ˆe2 (whenm≥3) and ˆe 1ˆe4 ≤ˆe2ˆe3,
hence ˆe2
3 ≤ˆe1ˆe2ˆe3 and ˆe2
1ˆe4 ≤ˆe1ˆe2ˆe3 (whenm= 4):
•Ifm≤2,Q 0 is linear or quadratic with strictly positive coefficients, hence strictly Hurwitz
stable.
•Ifm= 3 (soλ 1 ∈ {3,4}andD2 ≥12>0), ∆ 2(Q0) =R 1R2ˆe1ˆe2 −R 0R3ˆe3 ≥D 2ˆe3 >0.
•Ifm= 4 (soλ 1 = 4,D 2 ≥24>0,D 3 ≥192>0), ∆ 2(Q0)≥D 2ˆe3 >0 and ∆ 3(Q0) =
R1R2R3ˆe1ˆe2ˆe3 −R 0R2
3ˆe2
3 −R 2
1R4ˆe2
1ˆe4 ≥D 3ˆe1ˆe2ˆe3 >0.
By Li´ enard–Chipart, every root ofQ0 lies strictly in Re(x)<0, so all nonzero roots of imm λ(xIn+vv∗)
lie strictly in Re(x)<0 (and all roots lie in Re(x)≤0). Conversely, ifr≥5, Part (e)(ii)–(iii) below
shows imm(r)(xIr +J r) =Q r,r(x) has roots in Re(x)>0.

--- Page 12 ---
12 LLUIS ERIKSSON
Part (c).For the rectangleλ= (w k)⊢n=wk, the unique horizontalj-strip (0≤j≤w) removes
jboxes from the bottom row, leavingµ= (w k−1, w−j). Comparing the hook products (1) of (w k)
and (wk−1, w−j):
•In rows 1, . . . , k−1 and columns 1, . . . , w−j, every hook length (w−c)+(k−r)+1 is unchanged.
•In rows 1, . . . , k−1 and columnsc=w−j+ 1, . . . , w, each column height drops fromktok−1,
so the column-chook product telescopes by Qk−1
r=1
w−c+k−r+1
w−c+k−r = w−c+k
w−c+1 ; across alljcolumns this
gives (k)j
j! .
•Rowkshrinks from hook productw! to (w−j)!, contributing w!
(w−j)! =
 w
j

j!.
Multiplying these contributions shows that the total hook-product ratio equals
 w
j

(k)j, whence
wk
j

cj((wk)) = (wk)!
(wk−j)! f(wk−1,w−j) =f (wk)
w
j

(k)j.
Summingj= 0, . . . , win Part (a) withwi = 1 yields the polynomial identity
imm(wk)(xIwk +J wk) =f (wk)xwk−w
wX
j=0
w
j

(k)jxw−j.
Since 1
Γ(k)
R∞
0 e−ttk−1+j dt= Γ(k+j)
Γ(k) = (k)j, expanding (x+t) w under the integral yields the Laguerre
representation.
Part (d).Letn≥4. Direct evaluation of Part (a) givesc((2,1 n−2)) = [n−1, n−1,2],c((3,1 n−3)) =
[
 n−1
2

,
 n−1
2

,2(n−2),6], andc((2,2,1 n−4)) = [ n(n−3)
2 , n(n−3)
2 ,2(n−3)]. Lete j :=e j(w)≥0. If
e2 = 0, thenwhas at most one nonzero coordinate soe 3 = 0 and both ratios reduce to positive
constants n−2
2 and n(n−3)
2(n−1) . Assumee 2 >0. ThenP (2,1n−2)(x;vv ∗) =x n−3q0(x) withq 0(x) = (n−
1)x3 + (n−1)e 1x2 + 2e2xhaving all roots in Re(x)≤0 and no poles in Re(x)>0. On the boundary
x=iy(y∈R\ {0}), dividing outy 2 gives quadratics int:=y 2:
Re
 
P(3,1n−3)(iy) P(2,1n−2)(iy)

y2n−4 = (n−1) 2(n−2)
2 t2 + (n−1)(n−2)

(n−1)e 2
1 −6e 2

2 t
+

4(n−2)e 2
2 −6(n−1)e 1e3

,
Re
 
P(2,2,1n−4)(iy) P(2,1n−2)(iy)

y2n−4 = n(n−1)(n−3)
2 t2 + (n−3)

n(n−1)e 2
1 −2(3n−2)e 2

2 t+ 4(n−3)e 2
2.
By Newton’s inequalities onw 1, . . . , wn ≥0, we havee 2
1 ≥ 2n
n−1e2 ande 2
2 ≥ 3(n−1)
2(n−2)e1e3. The constant
term of the first quadratic is therefore≥0 (and 4(n−3)e 2
2 >0 for the second). Writinge 2
1 = 2n
n−1e2 +δ
(δ≥0), the coefficient oftin the first quadratic becomes 1
2(n−1)(n−2)

(n−1)δ+ 2(n−3)e 2

>0
for alln≥4, and in the second becomes 1
2(n−1)(n−3)

nδ+2(n−2)e 2

>0 for alln≥4. Thus both
boundary real parts are strictly positive oniR\ {0}; sinceq 0(x) has at most a simple zero atx= 0
(whereP (3,1n−3)/q0 has positive residue 6e3
2e2
≥0 andP (2,2,1n−4)/q0 is regular with valuen−3>0),
the harmonic minimum principle on Re(x)>0 (with positive limit at∞) completes the proof.
Part (e).Forλ= (r,1 n−r),f λ =
 n−1
r−1

. A horizontalj-strip (1≤j≤r) either leaves the
first column intact (j≤r−1, giving (r−j,1 n−r) of dimension
 n−j−1
r−j−1

) or removes its bottom
box (n > r, giving (r−j+ 1,1 n−r−1) of dimension
 n−j−1
r−j

, or 1 ifj=r). By Pascal’s identity,
 n
j

cj(λ) = n!
(r−j)!(n−r)! =f λn(r−1)!
(r−j)! , which givesQ r,n(x) =x r +n(r−1)! Pr−1
m=0
xm
m! upon setting
m=r−j(includingn=r).
Forr≤4: atr= 1,2,3 all Hurwitz minors are strictly positive (Q 3,n =x 3 +nx 2 + 2nx+ 2nhas
∆2 = 2n(n−1)>0 forn≥3), and atr= 4 we obtain ∆ 1 =n, ∆ 2 = 3n(n−2), ∆ 3 = 12n2(n−3),
∆4 = 72n3(n−3)>0 for alln≥4.

--- Page 13 ---
HURWITZ STABILITY DICHOTOMY OF IMMANANT POLYNOMIALS 13
Forr= 5: direct evaluation gives
∆1 =n,∆ 2 = 4n(n−3),∆ 3 = 24n2(n−5),
∆4 = 192n2(n2 −6n−3),∆ 5 = 4608n3(n2 −6n−3).
Atn∈ {5,6},n 2 −6n−3∈ {−8,−3}<0, so ∆ 4 <0 andQ 5,n is unstable; for everyn≥7,
n2 −6n−3 = (n−3) 2 −12≥4>0, so all five Hurwitz minors are strictly positive (Figure 3(b)).
Forr= 6: ∆ 5(Q6,n) =−38400n 3 
(n−5) 2 + 20

<0 for alln≥6.
For arbitraryr≥6 andn≥r, suppose for contradiction thatQ r,n(x) has all roots in Re(x)≤0.
SinceQ r,n(0) =n(r−1)!>0, Lemma 2.1(ii) implies that bothU(y) andV(y) inQ r,n(iy) =
U(y) +iV(y) have only real roots.
•Ifr= 2K+ 1≥7 (K≥3), thenU(y) =n(2K)!C K(y2), whereC K(t) := PK
j=0(−1)j tj
(2j)! of
degreeKmust have allKrootst 1, . . . , tK ∈R >0 (if anyt j ≤0,y=± √tj would be non-real
or zero). Yet the elementary symmetric sums of the roots ofC K(t) aree 1 = 2K(2K−1) and
e2 = 2K(2K−1)(2K−2)(2K−3), giving
X
1≤i<j≤K
(ti −t j)2 = (K−1)e 2
1 −2Ke 2 = 4K2(2K−1)(K−1)(5−2K)<0,
a contradiction for everyK≥3.
•Ifr= 2M≥6 (M≥3), thenV(y) =n(2M−1)!y S M (y2), whereS M (t) := PM−1
j=0 (−1)j tj
(2j+1)!
of degreed:=M−1≥2 must have alldrootst 1, . . . , td ∈R >0. Yete 1 = (2M−1)(2M−2) and
e2 = (2M−1)(2M−2)(2M−3)(2M−4), giving
X
1≤i<j≤d
(ti −t j)2 = (d−1)e 2
1 −2de 2 = 4(2M−1)(M−1) 2(M−2)(5−2M)<0,
a contradiction for everyM≥3.
ThereforeQ r,n(x) has at least one root in Re(x)>0 for everyr≥6 andn≥r.□
Remark5.1 (Link to Szeg˝ o Curves, Sturm Sequences, and Rouch´ e–Vieta Tails).The polynomial
Qr,n(x) pairsx r with the truncated exponential partial sume r−1(x) = Pr−1
m=0 xm/m! studied by
Szeg˝ o [15], whose zeros asymptotically trace|ze 1−z|= 1. As an independent check alongside the
exact two-line Newton real-root discriminant proof above, the verification script computes exact
integer Sturm sequences onC K(t) (K∈ {3,4,5,6,9,10}) andS M (t) (M∈ {3, . . . ,8}) as well as exact
rational Rouch´ e–Vieta tail bounds comparingCK(y2) with cos(y) on|y|=mπ(K∈ {7,11..25}) and
SM (y2) with siny
y on|y|= (m+ 1
2)π(M∈ {9..20}), whereK−mroots forced outside|y|=mπ
violate Pti = 2K(2K−1).
6.Multi-Block Catalan–Chebyshev Destabilization
We now prove Theorem 1.4, demonstrating how direct sumsJ ⊕k
b destabilize partitions of small
constant widthλ 1 ∈ {2,3,4}.
Proof of Theorem 1.4.Part (a).SinceM=J ⊕k
2 is block diagonal with 2×2 blocksJ 2, only
permutationsσ∈S k
2 ≤S 2k contribute to imm(2r,12k−2r)(xI2k +J ⊕k
2 ). Ifσconsists ofjtranspositions
andk−jidentities across thekblocks, its cycle type is (2 j,1 2k−2j), its matrix-entry product is
(x+ 1) 2k−2j, and there are
 k
j

such permutations.
Conjugating (2r,1 2k−2r) yields (2k−r, r), soχ (2r,12k−2r)(σ) = (−1) jχ(2k−r,r)(2j,1 2k−2j). By the
Frobenius two-row character formula [10],χ (2k−r,r)(µ) = [z r] (1−z) Q
c∈µ(1 +z c) for 0≤r≤k,
giving the polynomial congruence moduloz k+1:
kX
r=0
χ(2r,12k−2r)(2j,1 2k−2j)zr ≡(−1) j(1−z)(1 +z 2)j(1 +z) 2k−2j (modz k+1).

--- Page 14 ---
14 LLUIS ERIKSSON
−0.125 −0.100 −0.075 −0.050 −0.025 0.000 0.025 0.050
Re(x)
−1.5
−1.0
−0.5
0.0
0.5
1.0
1.5
Im(x)
k = 3
k = 4 k = 5
k = 6
k = 7
(a) Catalan destabilization: imm(2k)(xI2k + J⊕k
2 )
Unstable (Re x > 0)
Hurwitz stable (Re x < 0)
k = 3
k = 4
k = 5
k = 6
k = 7
−0.5 −0.4 −0.3 −0.2 −0.1 0.0 0.1 0.2 0.3
Re(x)
−3
−2
−1
0
1
2
3
Im(x)
n = 5
n = 6
n = 7
n = 8
n = 10
(b) Hook stabilization (r = 5): Q(5, 1n − 5)(x; Jn)
n = 5
n = 6
n = 7
n = 8
n = 10
Figure 3.Complex zero migration across Re(x) = 0. (a) Rightmost zero pair of
the Catalan polynomial imm (2k)(xI2k +J ⊕k
2 ) crosses from−0.0237±0.395i(k= 4)
into +0.00657±0.318i(k= 5). (b) Rightmost zero pair of ther= 5 hookQ 5,n(x)
stabilizes across Re(x) = 0 from +0.0641±3.102i(n= 6) to−0.0605±3.042i(n= 7).
Multiplying by
 k
j

(x+ 1) 2k−2j and summing overj= 0, . . . , kyields
kX
r=0
imm(2r,12k−2r)(xI2k +J ⊕k
2 )zr ≡(1−z)
kX
j=0
k
j
 
−(1 +z 2)
j 
(x+ 1)(1 +z)
2k−2j
= (1−z)

(x+ 1) 2(1 +z) 2 −(1 +z 2)
k
= (1−z)

x(x+ 2)(1 +z) 2 + 2z
k
=G k(x, z) (modz k+1),
so imm(2r,12k−2r)(xI2k +J ⊕k
2 ) = [zr]Gk(x, z) for every 0≤r≤k.
Part (b).ExpandingG k(x, z) by the binomial theorem gives
Gk(x, z) = (1−z)
kX
m=0
k
m

2k−mzk−m(1 +z) 2mxm(x+ 2) m.
Extracting the coefficient [z k]Gk(x, z) uses [zm](1−z)(1 +z) 2m =
 2m
m

−
  2m
m−1

=C m, yielding
P(2k)(x;J ⊕k
2 ) = Pk
m=0
 k
m

2k−mCmxm(x+ 2) m.
Fork∈ {1,2,3,4}, direct exact evaluation of the Hurwitz matrixH(P (2k)) gives strictly positive
minors across all 2korders (Table 1). Notice thatP (2k)(0;J ⊕k
2 ) = 2k >0, soP (2k) is strictly Hurwitz
stable if and only if its reciprocal polynomialR k(t) :=t 2kP(2k)(1/t;J ⊕k
2 ) = 2 k P2k
j=0 dj(k)t2k−j is
strictly Hurwitz stable. Sincet 2k−2m(1+2t)m = Pm
s=0
 m
s

2st2k−2m+s, settingj= 2m−s(s= 2m−j)
yields
dj(k) =
jX
m=⌈j/2⌉
k
m

Cm
 m
j−m

2m−j (0≤j≤7),
namelyd 0 = 1,d 1 =k,d 2 = 1
2k+k(k−1),d 3 =k(k−1) + 5
6k(k−1)(k−2), and so on throughd 7(k).
Forming the 4×4 leading Hurwitz minor ∆ 4(Rk) = 24k det
 d1 d3 d5 d7
d0 d2 d4 d6
0d 1 d3 d5
0d 0 d2 d4
!
and factoring symbolically

--- Page 15 ---
HURWITZ STABILITY DICHOTOMY OF IMMANANT POLYNOMIALS 15
Table 1.Exact Hurwitz minor diagnostics forP (2k)(x;J ⊕k
2 ) andR k(t) =t 2kP(2k)(1/t;J ⊕k
2 ).
kmin 1≤m≤2k ∆m(P(2k)) ∆ 3(Rk) ∆ 4(Rk) max Re(x) Status
1 2 — —−1.0000 Stable
2 8 384 768−0.2929 Stable
3 30 29056 1212672−0.0950 Stable
4 112 770048 177668096−0.0237 Stable
5−7.4468×10 26 10567680−5320474624 +0.0066 Unstable
6−5.1348×10 41 24117248−3115931664384 +0.0206 Unstable
7−1.7756×10 59 −2954362880−381168331522048 +0.0273 Unstable
Table 2.Exact integer Hurwitz determinant destabilization certificates at constant
λ1 ∈ {2,3,4}.
(λ, M) degQNeg. Minors Exact ∆ last max Re(x)
(215,1,1), J ⊕16
2 31 ∆ 30,∆ 31 365-digit neg. int. (≈ −4.917×10364) +0.001478
(33), J⊕3
3 9 ∆ 8,∆ 9 −110743304709380039484899328 +0.101840
(42), J⊕2
4 8 ∆ 7,∆ 8 −336793649845226176512 +0.158835
gives
∆4(Rk) =− 24kk2(k−1)
302400 g7(k),
where the degree-7 factor shifted tok= 5 +uexpands with strictly positive integer coefficients:
g7(5 +u) = 4654u 7 + 152754u6 + 2060104u5 + 14564304u4
+ 56878051u3 + 117407676u2 + 105605001u+ 15343776.
Hence ∆4(Rk)<0 for every integerk≥5, proving thatR k andP (2k) are unstable for allk≥5
(Figure 3(a)). Note that the 3×3 minor ofR k (including thed 5 entry inH(R k)1,3) is ∆ 3(Rk) =
−23kk2(k−1)(34k 3 −146k 2 −511k+ 794)/360, which remains positive atk∈ {5,6}before turning
negative for allk≥7; thus ∆ 4(Rk) is the sharp leading obstruction beginning atk= 5.
Part (c).Using the conjugacy-class decomposition onS ×m
b , exact integer arithmetic produces the
certificates reported in Table 2. Notice that the polynomial imm(2k−1,1,1)(xI2k +J ⊕k
2 ) remains strictly
Hurwitz stable (after dividing out the simple rootx= 0) for allk≤15 (max Re(x)≈ −0.000278 at
k= 15) before crossing into Re(x)>0 atk= 16 (λ= (2 15,1,1), max Re(x)≈+0.001478).□
7.Computational Verification and Open Frontier
Every algebraic identity, symbolic Hurwitz determinant, Sturm sequence, Rouch´ e–Vieta tail bound,
and random PSD trial in Theorems 1.1–1.4 is reproduced deterministically by the verification script
code/verify immanant hurwitz.pyand verified bypytestviatests/test immanant hurwitz.py
(all 6 test suites passing). In particular, exact integer Hurwitz checks on skewed full-rank and singular
PSD matrices verify universal stability for (2,2,1) and (2,2,2), while extensive numerical trials across
n≤6 reveal two structural open problems that frame the remaining frontier.
Conjecture 7.1(Universalb= 2 Positive-Real Separation).For everyn≥4, every Hermitian PSD
matrixM⪰0, and everyX∈ H +
n ,
Re
 
imm(3,1n−3)(X+M)
imm(2,1n−2)(X+M)
!
>0andRe
 
imm(2,2,1n−4)(X+M)
imm(2,1n−2)(X+M)
!
>0,

--- Page 16 ---
16 LLUIS ERIKSSON
and alongX=iyI n (y∈R\ {0}) every even coefficient ofy 2m in the boundary real part
Re

immλ(iyIn +M) imm(2,1n−2)(iyIn +M)

is nonnegative for bothb= 2shapesλ∈ {(3,1 n−3),(2,2,1 n−4)}. In contrast,b= 3overb= 2
analogues fail already onJ n: e.g., atn= 4,Re
 
imm(4)(0.5i I4 +J 4)/imm(3,1)(0.5i I4 +J 4)

≈
−0.0116<0andRe
 
imm(4)(0.01i I4 +J 4)/imm(2,2)(0.01i I4 +J 4)

≈ −2.0×104 <0.
Theorem 1.1(b) establishes positivity forb= 1 overb= 0, Theorem 1.2(a) resolves then= 3
boundary case imm (3)/imm(2,1), and Theorem 1.3(d) proves Conjecture 7.1 on the entire rank-one
cone.
Conjecture 7.2(Skew Row-Removal Ultra-Log-Concavity and theb≤3 Stability Boundary).
(a) For every partitionλ⊢n, settingb k(λ) :=
 n
k
P
µ⊢n−k, λ/µ∈Hk fµ, the sequence{b k(λ)}λ1
k=0 is
ultra-log-concave of orderλ 1:
 
bk(λ) λ1
k

!2
≥
 
bk−1(λ)  λ1
k−1

! 
bk+1(λ)  λ1
k+1

!
(1≤k≤λ 1 −1).
(Verified across all249inner triples for1≤n≤9, and holding with equality atn=λ 1 and
strictly for every rectangle(w m)via
 m+k−1
k
2
>
 m+k−2
k−1
 m+k
k+1

.)
(b) Every partitionλ⊢nwithb(λ)≤3(namely(1 n),(2,1 n−2),(3,1 n−3),(2,2,1 n−4),(4,1 n−4),
(3,2,1 n−5), and(2,2,2,1 n−6)) makesimm λ(X+M)universally multivariate Hurwitz stable
overH +
n for everyM⪰0. Since(5)and(5,1)destabilize atb(λ) = 4(Theorem 1.3(e))
and(2 5)destabilizes atb(λ) = 5(Theorem 1.4(b)),b(λ)≤3is the sharp universal stability
boundary inb(λ).
References
1. Julius Borcea and Petter Br¨ and´ en,The Lee–Yang and P´ olya–Schur programs. I. Linear operators preserving sta-
bility, Inventiones Mathematicae177(2009), no. 3, 541–569.
2. Young-Bin Choe, James G. Oxley, Alan D. Sokal, and David G. Wagner,Homogeneous multivariate polynomials
with the half-plane property, Advances in Applied Mathematics32(2004), no. 1–2, 88–187.
3. J. Sutherland Frame, Gilbert de B. Robinson, and Robert M. Thrall,The hook graphs of the symmetric groups,
Canadian Journal of Mathematics6(1954), 316–324.
4. Peter Heyfron,Immanant dominance orderings for hook partitions, Linear and Multilinear Algebra24(1988), no. 1,
65–78.
5. Roger A. Horn and Charles R. Johnson,Matrix analysis, 2nd ed., Cambridge University Press, Cambridge, 2013.
6. Adolf Hurwitz,Ueber die Bedingungen, unter welchen eine Gleichung nur Wurzeln mit negativen reellen Theilen
besitzt, Mathematische Annalen46(1895), 273–284.
7. Elliott H. Lieb,Proofs of some conjectures on permanents, Journal of Mathematics and Mechanics16(1966), no. 2,
127–134.
8. Alfred Li´ enard and Henri Chipart,Sur le signe de la partie r´ eelle des racines d’une ´ equation alg´ ebrique, Journal de
Math´ ematiques Pures et Appliqu´ ees10(1914), 291–346.
9. Dudley E. Littlewood,The theory of group characters and matrix representations of groups, 2nd ed., Oxford Uni-
versity Press, Oxford, 1950.
10. Ian G. Macdonald,Symmetric functions and Hall polynomials, 2nd ed., Oxford University Press, Oxford, 1995.
11. Morris Marden,Geometry of polynomials, 2nd ed., Mathematical Surveys, vol. 3, American Mathematical Society,
Providence, RI, 1966.
12. Issai Schur, ¨Uber endliche Gruppen und Hermitesche Formen, Mathematische Zeitschrift1(1918), no. 2–3, 184–207.
13. Richard P. Stanley,Enumerative combinatorics, vol. 2, Cambridge University Press, Cambridge, 1999.
14. John R. Stembridge,Immanants of totally positive matrices are nonnegative, Bulletin of the London Mathematical
Society23(1991), no. 5, 422–428.
15. G´ abor Szeg˝ o,¨Uber eine Eigenschaft der Exponentialreihe, Sitzungsberichte der Berliner Mathematischen Gesell-
schaft23(1924), 50–64.
Independent Researcher
Email address:editor@airr.science

