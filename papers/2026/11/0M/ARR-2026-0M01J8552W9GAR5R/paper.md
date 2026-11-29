# A strict upper bound for restricted sparse rulers

*Anonymous — AIRR Accepted Record, Version 1 (2026-11-29)*

<!-- Machine-readable text extraction from canonical paper.pdf -->

--- Page 1 ---
A strict upper bound for restricted sparse rulers
18 November 2026
Abstract
We construct complete restricted sparse rulers of arbitrarily large spanN with125 |A|2 ≤
374N. The construction assigns subspaces over a finite field to pairs of marks, then transfers
their differences to an integer interval. A Lean 4 formalization proves the fixed bound
374/125 = 2.992. Keeping the unrounded estimates gives an asymptotic upper bound of
2.9913220416....
Acomplete restricted rulerof span N is a setA⊆{ 0,...,N} such that for each1≤d≤N
there is an a with a,a + d∈A . Let F(N)be its minimum possible cardinality. Brauer
studied this restricted problem [4]. Answering a question of Rédei, Erdős and Gál proved that
c= limN→∞F(N)/
√
N exists [7]. For unrestricted difference bases, Rédei and Rényi obtained
a lower bound [19] that Leech sharpened [12] and Bernshteyn and Tait strictly improved [3].
These bounds on the squared asymptotic constant apply toc2 as well, since allowing marks
outside the interval can only reduce the minimum number of marks.
Following work of Haselgrove and Leech on restricted bases [9], Wichmann generalized
Leech’s ruler of span36to a family giving c≤
√
3 [12, 24]. Miller gave a proof of com-
pleteness [15, App. A]. For extended Wichmann rulers we used the self-contained proof of
Saarela and Vanhatalo [21, Thm. 18]. Luschny conjectured that, beyond thirteen segments,
every complete ruler of greatest span for its number of marks is of Wichmann type up to
reflection [13]. Pegg investigated this conjecture computationally [16]. It would implyc=
√
3,
since Wichmann’s length formula gives3N≤k 2 + k−2for a ruler of this type withk marks.
Theorem 1.For every L∈N there is anN >L and a complete restricted rulerA of spanN
with125|A|2 ≤374N. In particularF(N) 2/Ncannot converge to3.
Write[ n] ={0,...,n− 1}. We first allow marks in[n] ×G, whereG is a finite abelian
group. A target(d,g) ∈[n] ×G is measured if it is an ordered difference of marks inZ×G .
For a set of marksS, write
σ= |S|√
n|G|, δ= |E|
n|G|,
where Eis a set of exceptional targets outside which coverage is guaranteed. For a primeq, we
use q+ 1disjoint pairs for a target, each joining a baseline mark to a partner. Together the
pairs supply every value of an additional group coordinate, and a partner needs only1/q as
many new labels as a baseline mark.
1 Simultaneous covers by hyperplanes
The q+ 1lines ofF2
q cover the plane [11]. Pulling these lines back along a surjective linear
map gives a cover by hyperplanes. The lemma realizes one such cover for each prescribed
matching, using the same subspace at a vertex wherever that vertex occurs.
Lemma 2.Let q be prime andB,Y finite sets. For each memberd of a finite nonempty set
D, letMd ⊆B×Y be a matching of sizeq+ 1. Suppose that each pair belongs to at most one
matching. There are a singleFq-space V of dimension2 h and subspacesPb,Ry of dimensions
h,h−1, respectively, such that
Pb +Pb′ =V(b̸=b ′),
⋃
(b,y)∈Md
(Pb +Ry) =V(d∈D).
1

--- Page 2 ---
Proof. PutF = Fq. Choose a finite extensionE/F with|E|>max (|B|,q)and θ∈E\F . InE2
thepairs(1 ,0)and( θ+t,1), t∈F , representtheq+1linesofthe F-plane{(u+θv,v) :u,v∈F} .
All have nonzero first coordinate and distinct slopes. At eachd, assign these lines bijectively to
the matched verticesb. Writeλdb = z/w for the slope assigned via(w,z). Give all remaining
b’s distinct unused slopes, and reserve one further unused slope.
Let U = E×E B, X = UD, W = X×X and V = W∨, taking duals overF. Write
h= dimF X. InWput
Db ={(x,(λ dbxd)d∈D) :x∈X}.
Each Db has dimensionh, and distinctDb’s intersect in zero. Their annihilatorsPb = D⊥
b
therefore satisfy the first assertion.
For a fixedy we specify anF-linear mapTd : U→U and a vectored ̸= 0in each block.
If y is unmatched atd, letTd multiply by the reserved slope and choose anyed ̸= 0. Ify is
matched tob, abbreviateλdi to λi. Choose anF-linear functionalf : E→F with f(w) = 1,
for the assigned pair(w,z). Writex= (x∗,(xi)i∈B). Takeed to have entryw in coordinateb
and zero elsewhere, and set
(Tdx)∗=λbx∗+
∑
i∈B
(xi −x∗),
(Tdx)i =λixi +
{
x∗−f(x ∗)w i=b,
(λb −λi)x∗ i̸=b.
Define D′
y = {(x,(Tdxd + ced)d) : x∈X, c∈F} and Ry = (D′
y)⊥. The first component
determinesx, and then any nonzeroed determinesc. Thusdim F D′
y =h+ 1.
For( b,y) ∈Md, consider a vector inDb ∩D′
y. At blockd, the equationTdx+ ced = λbx
in coordinateb gives x∗−f (x∗)w+ cw= 0. Applyingf gives c= 0, sox∗∈Fw . The other
coordinates forcexi = x∗, and the central coordinate then forcesxb = x∗as well. At another
block wherey is matched tob′̸= b, the equation at coordinateb gives( λb′ −λb)x∗= 0, using
that block’s slopes. All coordinates other thanb are then zero, and the central equation
forces xb = 0. At unmatched blocks the distinct slopes force zero directly. The hypothesis on
repeated pairs exhausts the possibilities.
Thus a vector inDb ∩D′
y vanishes outsided, and atdit is a multiple of the pair of constant
vectors with entriesw,z. Each such multiple satisfies the equations, giving the entire line. As
(b,y)ranges over Md, these lines exhaust a single two-dimensional plane. Every element of
V vanishes on some line of that plane. Since(Db ∩D′
y)⊥ = Pb + Ry, the second assertion
follows.
2 Finding the matchings
Choose primesq≥10 40 andp≥10 40q2. Put
s=⌊p/4000⌋+ 1, m= 1000s, n= 12m, ℓ=q 2, k= 4946sq.
In particularp≤ 4m≤p + 4000and n≤ 6p. The parabolax↦→(x,x2)is the finite-field form
of the quadratic Sidon construction of Erdős and Turán [8, §I], described in these coordinates
by Cilleruelo [5, §2.1]. Its differences coverF×
p ×F p, as in Banakh and Gavrylkiv [2, Lem. 5.3].
We lift the parabola to integer heights from4m to12 m− 1and add the full fiber at zero,
giving the baseline marks in[n]×Fp
B= ({0}×F p)∪ {(j,j 2 modp) : 4m≤j <12m}.
Call a targetD= (d,a)interior if d+ ℓ≤n and p∤d . There are at most(ℓ+ 6)pother targets.
Every interior target is inB−B . Ford< 4m, the lower indices4m≤j < 12m−d include a
complete residue system, and the differences2dj+ d2 cover Fp. Ford≥ 4m use the mark atd
and one at zero.
2

--- Page 3 ---
2.1 Counting potential partners
The sampling weights depend only on height. At each position(j,z) ∈[n] ×Fp place tj tickets,
where
tj =ℓw⌊j/m⌋+ 2232m1{j<ℓ}.
We found the weights by solving a linear program with HiGHS [10]. Multiplying the solution
coordinates by1000and rounding up gives the twelve integerswi below and the endpoint
coefficient558 = 2232/4. The wi sum to2714, so the number of tickets isT = 4946mpℓ and
k/T=q/(1000pℓ). A single position carries at mostR= 443ℓ+ 2232m≤2000ptickets.
For an interiorD = (d,a), let HD count tickets at positionsy for whichb−y = D or
y−b=Dfor someb∈B. We claim
4002pℓ≤4(H D + 8R).(1)
At heightd all p tags qualify using baseline height zero. At any heightj, a baseline parabola
mark atj+ d supplies the tag(j+ d)2 −a, and one atj−d supplies( j−d )2 + a. Counting
these contributions separately overcounts at most8R tickets. Atj = d there are at most two
extra tags. At every other height a coincidence requires4jd = 2amodp . This singles out one
residue ofj, occurring at most six times in[n].
To count before subtracting overlaps, writed= im+ r,0 ≤r<m . Set bj =1 {4≤j<12} for
all integersjand
Se(i) =
11∑
j=0
wj(bj+i+e +bj−i−e), e= 0,1.
The height-zero baseline contributes at leastpℓwi. Ifbi = 1, every0≤j <ℓ can use a parabola
mark atj+ d. Its extra tickets contribute2232mℓ≥ 558pℓ in total. The remaining parabola
contributions from the weightsℓwj are exactlyℓ((m−r )S0(i) +rS1(i)). Indeed shifting a bin
of m consecutive heights byd puts m−r sites in binj+ i and r in binj+ i+ 1. Shifting by
−d gives binsj−i,j−i− 1in the same proportions. Sincep≤ 4m, it suffices for(1) that
4(wi + 558bi) +Se(i) ≥4002at both endpoints. The last row gives the smaller of the two
values for eachi.
i0 1 2 3 4 5 6 7 8 9 10 11
wi 298 312 312 323 0 0 22 132 213 291 368 443
Minimum 4010 4010 4009 4006 4601 4288 4008 4005 4006 4006 4002 4004
2.2 One sample for all targets
Draw k tickets independently and uniformly with replacement. For each interiorD, fix one
witnessing bat every eligible position. A draw at such a position is a hit assigned tob. The hit
count Z has meanµ= kHD/T and variance at mostµ. Equation (1), R≤ 2000p, andℓ≥ 105
give
µ≥q
(4002
4000 −16
ℓ
)
≥ 5001
5000 q.
For a fixedb only the positionsb+ D,b−D can supply a hit. Ifπb is the probability of this
assignment on one draw, thenkπb ≤2Rk/T≤4/q.
Let Zb count hits assigned tob, and letC = ∑
b Zb(Zb −1). There are at leastZ−C distinct
assigned vertices, and independence givesEC = k(k−1) ∑
b π2
b ≤4µ/q. With ξ= µ/105 we
have q+ 2ξ≤µ . If at mostq distinct vertices occur, thenZ≤µ−ξ or C≥ξ . Chebyshev’s
and Markov’s inequalities bound the probability of this event by
µ
ξ2 + 4µ
qξ ≤10 000 400 000
q .(2)
3

--- Page 4 ---
Averaging over the common sample, choose a realization for which the fraction of all targets
omitted (noninterior or failed) is at most
ℓ+ 6
n + 10 000 400 000
q + 1
np.(3)
This is at most10−20 for the chosen primes. At each remaining target chooseq+ 1distinct
assigned vertices and one draw index per vertex. These indices are distinct, so they give a
matching betweenB and the setY of draw indices. An index retains its sampled position
even if another draw landed there. A pair(b,y)determines at most one positive-height target,
since the heights determine the order of subtraction.
2.3 Covering all labels at a good target
Apply Lemma 2 to the matchings. Enlarge the label group toG= Fp ×(Z/2) ×V . At each
baseline mark put the additional coordinates(0,Pb), and at each sampled position put(1,Ry)
for its draw index. At a good target two distinct baseline marks measure every even label,
since Pb −Pb′ = V. Cross pairs measure every odd label, since subtraction in either order
gives the same subspacePb + Ry. Thus (3) bounds δ after enlarging the group as well. There
are at most(p+ 8m)qh +kqh−1 marks. It follows that
σ≤ p+ 8m+k/q√24mp ≤ 8473
2000
√
6
√
4m
p ≤1.7296.(4)
The last inequality uses4 m≤p + 4000. We have obtained a labeled set withn≥ 1030,
σ≤1.7296, andδ≤10 −20.
3 Returning to the integer interval
Erdős and Gál [7, pp. 1156–1157] adapted a product method of Rédei and Rényi [19] to
restricted rulers. They combined a coarse rulerS with a perfect cyclic difference setP of
Singer [23] to form vS + P, using the two possible integer differencesr and r−v for a
residue modulov. Pikhurko and Schoen used this product to count the distinct differences of
incomplete sets [18, proof of Thm. 3]. To fold a cyclic label into the height, we needr and
r+ 1to admit a common carry for almost everyr.
Lemma 3.For eachη >0there are arbitrarily large periodsvand P⊆ [v]with |P|≤ (1+η)√v
having the following property. For everyr∈ [v]and bit ethere is a bitcwith r+e−vc∈P−P .
For all but at mostηvvalues ofr, the samecworks for bothe= 0,1.
Proof. We first need arbitrarily largeb with a cyclic difference basisS⊆Z/bZ , meaning
S−S = Z/bZ, of size(1 +o(1))
√
b. Takeb= u(u−1)for a prime u. In Chinese remainder
coordinates Z/(u−1)×Fu, take Ruzsa’s set{(i,gi)}, wheregis a primitive root [20, Thm. 4.4].
Fora,t̸= 0, the difference(a,t)occurs because gj(ga −1) =t has a solution. Complete the
two coordinate axes as in Banakh and Gavrylkiv [1, Thm. 3.5] by adding a difference basis
on each axis. For orderh, the residues of{0,...,s− 1}∪{s, 2s,...,s 2}suffice fors= ⌈
√
h⌉.
ThusShas sizeu+O( √u).
Put k0 = ⌊b/4⌋. For each0 ≤r<k 0 fix cyclic witnesses forr and r+ 1. For either witness
the starting mark lies in the lastk0 sites in at most one of the three translations by0,k0,2k0,
since the three positions are separated circularly by at leastk0. At least one translation
puts both starting marks outside those last sites. In that translation neither difference wraps.
By counting successful pairs of residues and translations, one translation works for at least
k0/3≥b/24residues whenb≥8. Use that translate ofSas integer digits in[b].
4

--- Page 5 ---
FormP from all words of lengthain these digits, with periodv= ba. Writer= ∑a−1
i=0 ribi.
Starting withc0 = e, chooseci+1 ∈{0,1}so thatri + ci −bci+1 is an ordinary digit difference.
Cyclic coverage gives such a choice, including atri + ci = b. Make the choice deterministic
in( ri,ci), taking zero for either input at the successful residues above. The sum of the digit
differences times bi telescopes to r+ e−vc a. Any successful digit makes the two possible
incoming carries agree from that point on. The exceptional fraction is at most(23/24)a.
Chooseato make it at mostη, then takebsufficiently large that(|S|/
√
b)a ≤1 +η.
Folding a cyclic coordinate.Suppose the current label group is G′×Z/hZ , h≥ 2.
Represent a mark as(i,g,t)with0≤t<hand replace it by
(h(vi+u) +t,g), u∈P.
The new height count isn′= nvh. For a target of heighth(vj+ r) +s, withj <n−1, r∈
[v], s∈[h], letg∈G ′be its remaining label. At a goodr use the common carrycof Lemma 3.
Request the old target( j + c,g,smodh ). If a pair represents it, its two last-coordinate
representatives differ bys−he for some bite. Choosing the fine differencer+ e−vc then
gives exactlyh(vj+r) +s.
For fixed goodr the request is injective in(j,g,s ). Thus old exceptions contribute at most
their original fraction. The exceptionalr’s and the terminal bandj = n−1contribute at
most η+ 1/n. The new normalized mark count is at most(1 +η)σ. For a finite product of
cyclic groups, the length at least doubles at each fold, so all terminal losses sum to at most
2/n. Choose the finitely many digit tolerances small enough that their sum and the total
additive increase in normalized mark count are each at mostε. This removes all labels, giving
an ordinary set in[n′],n ′≥n, with
σ′≤σ+ε, δ ′≤δ+ 2/n+ε.(5)
The additive group ofV is a product of cyclic groups of orderq, so this applies to the group
used in (4).
Filling the exceptional distances.Erdős and Gál placed a consecutive block and spaced
marks at the ends [7, p. 1157, (5)].1 We use one such block for all exceptional bands, including
the terminal band. Suppose the resulting setS′ ⊆[n′]has H exceptional distances. Take
v >n′and P as in Lemma 3 with toleranceγ >0. PlacevS′+P in[ n′v]. A fine representative
of r∈ [v]has ordinary value r or r−v . Thus all of the band[tv,(t+ 1)v)is measured if
t,t + 1are represented differences. Declare the terminal band and every band adjacent to an
exceptional coarse difference bad. Their numberJsatisfies1≤J≤min(n ′,2H+ 1).
Put s0 = ⌊
√
Jv⌋+ 1and add the common block[s0]. Partition each bad band into intervals
of at mosts0 consecutive integers and add their right endpoints. Subtracting the common
block measures every point of each interval. All added marks lie in[n′v], sinceJ≤n ′< v
implies s0 ≤v . They number at mosts0 + J(⌊v/s0⌋+ 1)≤3s0, usingJv < s2
0 and J≤s 0.
Sinces 2
0 ≤4Jv, the completed rulerA, of spanN=n ′v−1, satisfies
|A|√
N+ 1 ≤(1 +γ)σ′+ 6
√
2δ′+ 1/n′.(6)
Proof of Theorem 1.Use ε = 10−22 in (5). Equations (3) and (4) give σ′ ≤1.72961, δ′ ≤
10−18, n′≥10 30. Withγ= 10 −6, the right-hand side of (6) is at most1.7297. In particular
125|A|2 ≤125(1.7297) 2(N+ 1)≤374N
forN+ 1≥10 30. The last periodvcan exceed any prescribed threshold.
1With coarse spann, digit modulusv, and target spanN, their product guarantees coverage throughnv.
The tail has lengthN−nv , one period more than the quantityN− (n + 1)v used in their endpoint estimate.
5

--- Page 6 ---
Corollary 4(Asymptotic refinement).There is a sequence of complete restricted rulers, with
N→∞, for which
lim sup|A|2
N ≤71 791 729
24 000 000= 2.9913220416....
Proof. Let q→∞ through primes and choose primesp≥max (1040q2,q4). Then ℓ/n→ 0,
4m/p→ 1, and the right-hand side of(3) tends to zero. Lettingε,γ→ 0in (5) and (6) and
using(N+ 1)/N→1gives the square of8473/(2000
√
6)from (4).
Computations and formalization.Preliminary finite searches used Luschny’s ruler ta-
bles [13] and Pegg’s sparse-ruler data [17]. SageMath [22] provided exact checks on small
subspace examples and the rational weights. The accompanying proof of Theorem 1 uses
Lean 4 [6] and the mathlib Community’s library [14], both at version 4.24.0. Its theorem name
isSparseRulers.restricted_rulers_fixed_margin.
References
[1] T. Banakh and V. Gavrylkiv. Difference bases in cyclic groups.J. Algebra Appl.18(2019),
1950081.
[2] T. Banakh and V. Gavrylkiv. Difference bases in finite Abelian groups.Acta Sci. Math.
(Szeged)85(2019), 119–137.
[3] A. Bernshteyn and M. Tait. Improved lower bound for difference bases.J. Number Theory
205(2019), 50–58.
[4] A.Brauer.Aproblemofadditivenumbertheoryanditsapplicationinelectricalengineering.
J. Elisha Mitchell Sci. Soc.61(1945), 55–66.
[5] J. Cilleruelo. Combinatorial problems in finite fields and Sidon sets.Combinatorica32
(2012), 497–511.
[6] L. de Moura and S. Ullrich. The Lean 4 theorem prover and programming language.
CADE-28, LNCS12699(2021), 625–635.
[7] P. Erdős and I. S. Gál. On the representation of1,2,...,N by differences.Proc. Koninkl.
Nederl. Akad. Wetensch.51(1948), 1155–1158.
[8] P. Erdős and P. Turán. On a problem of Sidon in additive number theory, and on some
related problems.J. London Math. Soc.16(1941), 212–215.
[9] C. B. Haselgrove and J. Leech. Note on restricted difference bases.J. London Math. Soc.
32(1957), 228–231.
[10] Q. Huangfu and J. A. J. Hall. Parallelizing the dual revised simplex method.Math.
Program. Comput.10(2018), 119–142.
[11] A. Khare. Vector spaces as unions of proper subspaces.Linear Algebra Appl.431(2009),
1681–1686.
[12] J. Leech. On the representation of1,2,...,n by differences.J. London Math. Soc.31
(1956), 160–169.
[13] P. Luschny. Perfect and optimal rulers, section on the optimal ruler conjecture.OEIS
Wiki.
6

--- Page 7 ---
[14] The mathlib Community. The Lean mathematical library.Certified Programs and Proofs
(CPP ’20), ACM (2020), 367–381.
[15] J. C. P. Miller. Difference bases. Three problems in additive number theory. InComputers
in Number Theory, Academic Press (1971), 299–322.
[16] E. Pegg Jr. Hitting all the marks: exploring new bounds for sparse rulers and a Wolfram
Language proof.Wolfram Blog(2020).
[17] E. Pegg Jr. Sparse ruler data.Wolfram Community(2022).
[18] O.PikhurkoandT.Schoen.Integersetshavingthemaximumnumberofdistinctdifferences.
Integers7(2007), A11.
[19] L. Rédei and A. Rényi. On the representation of the numbers1,2,...,N by means of
differences (in Russian).Mat. Sb. (N.S.)24(66)(1949), 385–389.
[20] I. Z. Ruzsa. Solving a linear equation in a set of integers I.Acta Arith.65(1993), 259–282.
[21] A. Saarela and A. Vanhatalo. A connection between unbordered partial words and sparse
rulers.Electron. J. Combin.33(2026), P1.40.
[22] The Sage Developers. SageMath, the Sage Mathematics Software System, version 10.10
(2026).
[23] J. Singer. A theorem in finite projective geometry and some applications to number theory.
Trans. Amer. Math. Soc.43(1938), 377–385.
[24] B. Wichmann. A note on restricted difference bases.J. London Math. Soc.38(1963),
465–466.
7
