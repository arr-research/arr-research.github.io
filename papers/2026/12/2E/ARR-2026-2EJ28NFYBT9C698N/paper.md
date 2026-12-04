# Universal Integral Symplectic Smith Normal Forms of Skew-Adjacency Matrices and Tournaments: Odd-Pfaffian Rigidity, Transitive-Module Parity Collapse, and Paley Oriented Joins

- **AIRR ID:** `ARR-2026-2EJ28NFYBT9C698N` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We develop a structural integral symplectic Frobenius and Smith normal form (SNF) theory for skew-adjacency matrices S(G^sigma) of finite oriented graphs and tournaments over Z. First, we establish Universal Odd-Pfaffian Rigidity for every tournament T on n >= 1 vertices: rank(S(T)) = 2*floor(n/2), all invariant factors f_1 | ... | f_r are odd, SNF(S(T)) is invariant under vertex-set reversal switching, and for every odd regular tournament the cone skew-adjacency matrix C(T) = S(K_1 -> T) satisfies |Pf(C(T))| = n * prod f_i. Second, we prove a Universal Transitive-Module Parity-Collapse Theorem: for any finite oriented graph G^sigma on k vertices and transitive-tournament blow-up G^sigma[TT_{m_1}, ..., TT_{m_k}] of order N = sum m_i, an explicit 1_m-preserving congruence in GL_N(Z) decouples all even fibers into symplectic unit blocks and collapses odd fibers to a single vertex, yielding S(G^sigma[TT_{m_1},...,TT_{m_k}]) cong J_symp^{(N-|O|)/2} (+) S(G^sigma[O]) where O = {i : m_i odd}. Third, we prove an exact 2x2 symplectic border congruence J_symp (+) S(G_1^sigma -> G_2^tau) cong B(S_1, S_2) reducing oriented joins to a single-entry coupling between cone matrices C_1, C_2, yielding odd-order Pfaffian factorization, prime-local Z_{(p)} decoupling, and global unimodular decoupling. Fourth, via an explicit coupled integral inverse identity and F_p-rank count, we derive exact closed-form SNFs for square-free skew-conference matrices C_{q+1}, regular vertex-deleted conference and Paley tournaments PT(q), and oriented joins T_1 -> T_2 across shared prime divisors p | gcd(q_1, q_2) for all odd square-free q, q_1, q_2 == 3 (mod 4) (including composite q = 15). All results are checked on 105 zero-float, zero-true-division (AST-audited) exact integer instances and supported by 20 constructive scalar lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Symplectic Smith Normal Forms
of
Skew-Adjacency Matrices and Tournaments:
Odd-Pfaﬃan Rigidity,
Transitive-Module Parity Collapse, and Paley
Oriented Joins
Lluis Eriksson∗
December 4, 2026
Abstract
We establish an exact integral symplectic Smith normal form (Frobenius skew-symmetric
normal form) theory for the skew-adjacency matrix S(Gσ ) = −S(Gσ )T ∈ {0, ±1}n×n of ﬁ-
nite oriented graphs Gσ and tournaments T . Every skew-symmetric integer matrix K is
GLn(Z)-congruent to ⨁r i=1 fiJsymp ⊕ 0n−2r (Jsymp = ( 0 1 −1 0 ) , 1 ≤ f1 | · · · | fr ), with
SNF(K) = diag(f1, f1, . . . , fr , fr , 0⊕(n−2r)) and | Pf(K)| = ∏r i=1 fi when n = 2r. First, we
prove Universal Odd-Pfaﬃan Rigidity and Regular Cone-Pfaﬃan Scaling (Theorem 2.1):
for every tournament T on n ≥ 1 vertices, rank(S(T )) = 2⌊n/2⌋ unconditionally, ev-
ery nonzero symplectic invariant factor fi is odd (so | Pf(S(T ))| is odd for all even n),
reversal-switching preserves the symplectic normal form identically, and every regular tour-
nament T on odd order n satisﬁes | Pf(S(K1⃗∨T ))| = n ∏(n−1)/2 i=1 fi. Second, we prove
a Universal Transitive-Module Parity-Collapse Theorem (Theorem 3.1): for any oriented
graph Gσ on k ≥ 1 vertices and any transitive-tournament blow-up Gσ [T Tm1 , . . . , T Tmk ]
(N = ∑ mi), let O := {i : mi is odd}; then via exact GLN (Z)-symplectic congruence,
S(Gσ [T Tm1 , . . . , T Tmk ]) ∼=GLN (Z) J ⊕(N −|O|)/2 symp ⊕ S(Gσ [O]), so every even-sized transitive
ﬁber annihilates its vertex and every odd-sized ﬁber collapses to a single vertex. Third, we
establish an exact 2 × 2 Symplectic Border Congruence for arbitrary oriented joins Gσ 1 ⃗∨Gτ 2
(Theorem 4.1), yielding unconditional odd-order Pfaﬃan factorization | Pf(S(Gσ 1 ⃗∨Gτ 2 ))| =
| Pf(S(K1⃗∨Gσ 1 ))| · | Pf(S(K1⃗∨Gτ 2 ))|, prime-local decoupling at all primes not dividing one
factor’s cone Pfaﬃan, and exact global decoupling S(Gσ 1 ⃗∨Gτ 2 ) ∼=GL(Z) S(Gσ 1 ) ⊕ S(Gτ 2 ) when-
ever S(Gσ 1 ) ∈ GLn1 (Z) is unimodular. Fourth, we prove exact Square-Free Skew-Conference,
Paley Tournament, and Paley Oriented-Join Laws (Theorem 5.1) for all odd square-free
q, q1, q2 ≡ 3 (mod 4), deriving the exact closed-form SNF(S(P T (q1)⃗∨P T (q2))) via an ex-
plicit integral inverse identity for coupled skew-conference blocks. All results are corrobo-
rated by 105 deterministic zero-ﬂoat, zero true-division (ast.Div=0) exact integer checks
(including composite square-free order q = 15 = 3 · 5) and 20 standalone strictly constructive
Lean 4.36.0 natural-number lemmas.
MSC 2020: 05C50, 05C20, 15A21, 15A15.
Keywords: Smith normal form, symplectic Frobenius normal form, skew-adjacency matrix,
tournament, Pfaﬃan, transitive blow-up, oriented join, skew-conference matrix, Paley tourna-
ment, Lean 4 formalization.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-2EJ28NFYBT9C698N v1  [math.CO]  4 Dec 2026

1 Introduction
Given a ﬁnite simple graph G = (V, E) on n = |V | vertices equipped with an orientation σ of
its edges, the skew-adjacency matrix S(Gσ) ∈ {0, ±1}n×n is the skew-symmetric integer matrix
deﬁned by Su,v = +1 if u → v, Su,v = −1 if v → u, and Su,v = 0 otherwise [7, 2]. When
G = Kn, T = Kσ n is a tournament, and every oﬀ-diagonal entry of S(T ) lies in {±1} [4, 1].
Unlike symmetric graph matrices (adjacency, Laplacian, distance, and Seidel matrices), ev-
ery skew-symmetric integer matrix K = −KT ∈ Zn×n admits a canonical symplectic Frobenius
normal form under unimodular congruence [6, 8]: there exists U ∈ GLn(Z) such that
U KU T =
( r⨁
i=1
fiJsymp
)
⊕ 0n−2r, Jsymp :=
(
0 1
−1 0
)
, (1)
where 1 ≤ f1 | f2 | · · · | fr are uniquely determined positive integers (the Pfaﬃan invariant
factors of K). In particular, the ordinary Smith normal form pairs every nonzero factor,
SNF(K) = diag
(
f1, f1, f2, f2, . . . , fr, fr, 0⊕(n−2r)) ,
the rank is always even (2r), and when n = 2r is even, | Pf(K)| =
√
det K = ∏r i=1 fi. Moreover,
reversal-switching at a vertex subset X ⊆ V (reversing every arc between X and V \ X) replaces
S(Gσ) by ΣX S(Gσ)ΣX with ΣX ∈ GLn(Z), preserving (1) identically.
While skew-spectra [7, 2] and tournament ranks over ﬁelds [4] have been well studied, struc-
tural theorems governing the integral symplectic normal form (1) under blow-ups, oriented joins,
and conference/Paley constructions remain sparse. In this paper we establish four universal in-
tegral laws (Theorems 2.1, 3.1, 4.1, and 5.1) across all tournaments, transitive-module blow-ups,
oriented joins, and square-free skew-conference/Paley families.
Honest Veriﬁcation Scope. Section 6 complements our analytical proofs with (i) a de-
terministic zero-ﬂoat, zero true-division (ast.Div=0; exact integer ﬂoor division // only)
Python veriﬁer (verify_f113_skew_tournament.py) checking 105 exact instances serialized
to data/f113_exact_verification.json, and (ii) a standalone Mathlib-free Lean 4.36.0
ﬁle (SkewTournamentSNFCore.lean) certifying 20 auxiliary natural-number parity, dimension-
conservation, and Pfaﬃan-exponent lemmas strictly constructively (0 Classical.choice, 0
sorryAx). All symplectic congruences, Schur complements, and SNF reductions are proved
analytically in Sections 2–5 and veriﬁed computationally on 105 instances, not formalized in
Lean 4.
2 Universal Odd-Pfaﬃan Rigidity and Cone-Pfaﬃan Scaling
We ﬁrst lift classical mod-2 rank observations for tournaments (cf. [4]) to a complete 2-adic sym-
plectic classiﬁcation and establish an exact cofactor and cone-Pfaﬃan scaling law for arbitrary
regular tournaments.
Theorem 2.1 (Universal Odd-Pfaﬃan Rigidity and Regular Cone-Pfaﬃan Law). Let T be any
tournament on n ≥ 1 vertices with skew-adjacency matrix S(T ) ∈ {0, ±1}n×n and Pfaﬃan
invariant factors f1 | · · · | fr.
(i) Reversal-Switching Invariance: For every subset X ⊆ V (T ), ΣX S(T )ΣX has the same
symplectic normal form (1) as S(T ).
(ii) Universal Rank and 2-Adic Oddness: Always r = ⌊n/2⌋ (so rank(S(T )) = n for even
n and rank(S(T )) = n − 1 for odd n), and every Pfaﬃan invariant factor f1, . . . , f⌊n/2⌋ is
odd. In particular, | Pf(S(T ))| = ∏n/2 i=1 fi is odd for every even-order tournament T .
2

(iii) Regular Tournament Cofactor and Cone-Pfaﬃan Law: Let T be any regular tour-
nament on odd order n = 2r + 1 (S(T )1n = 0), and let K1⃗∨T denote the (n + 1)-vertex
tournament obtained by adding a source dominating all vertices of T , with skew-adjacency
matrix C(T ) :=
( 0 1T n
−1n S(T )
)
. Then every (n − 1) × (n − 1) minor of S(T ) equals ±
(∏r
i=1 fi
)2,
and
⏐⏐Pf ( C(T ) )⏐⏐ = n r∏
i=1
fi. (2)
Proof. Part (i) is immediate since ΣX ∈ GLn(Z) preserves congruence.
For (ii), if n = 1 then S(K1) = (0) has r = 0 and the claim is vacuous. Assume n ≥ 2
and reduce S(T ) modulo 2: because every oﬀ-diagonal entry is ±1 ≡ 1 (mod 2), we have
S(T ) ≡ Jn − In (mod 2). If n = 2k (k ≥ 1) is even, then det(J2k − I2k) = −(2k − 1) is odd
(certiﬁed in even_order_det_odd), so det S(T ) = Pf(S(T ))2 is odd; hence S(T ) ∈ GL2k(Z(2)),
r = k, and every fi is odd. If n = 2k + 1 (k ≥ 1) is odd, skew-symmetry forces det S(T ) = 0 (so
2r ≤ 2k), while deleting the last vertex leaves an even-order tournament T ′ on 2k ≥ 2 vertices
whose determinant is odd! Thus rankF2 (S(T )) ≥ 2k, forcing r = k and ∆2k(S(T )) = ∏k i=1 f 2 i
to be odd, so every f1, . . . , fk is odd.
For (iii), let T be regular on odd order n = 2r+1, so S(T )1n = 0. By (ii), rank(S(T )) = n−1,
so kerQ(S(T )) = Q1n. Since S(T )T = −S(T ) and n−1 is even, the adjugate matrix adj(S(T )) is
symmetric of rank 1 satisfying S(T ) adj(S(T )) = adj(S(T ))S(T ) = 0, whence adj(S(T )) = cJn
for a constant c ∈ Z. Because all (n − 1) × (n − 1) minors of S(T ) equal ±c, their greatest
common divisor is ∆n−1(S(T )) = |c|; on the other hand, SNF(S(T )) = diag(f1, f1, . . . , fr, fr, 0)
gives ∆n−1(S(T )) =
(∏r
i=1 fi
)2. Furthermore, every principal (n−1)×(n−1) minor of the skew-
symmetric matrix S(T ) is a square of a Pfaﬃan, so c = +
(∏r
i=1 fi
)2 > 0. Finally, expanding
det C(T ) = det
( 0 1T n
−1n S(T )
)
via the bordered-determinant identity det
(
0 uT
v A
)
= −uT adj(A)v
gives
Pf
(
C(T )
)2 = det C(T ) = 1T n adj ( S(T ) ) 1n = c (1T n Jn1n) = n2
( r∏
i=1
fi
)2
.
Taking positive square roots proves (2).
3 Universal Transitive-Module Parity-Collapse Theorem
Let T Tm denote the transitive tournament on m ≥ 1 vertices with skew-adjacency matrix
(S(T Tm))a,b = +1 for a < b, −1 for a > b, and 0 for a = b. Given any oriented graph Gσ
on k ≥ 1 vertices and positive integers m1, . . . , mk ≥ 1 (N = ∑k i=1 mi), the transitive-module
blow-up Gσ[T Tm1 , . . . , T Tmk ] replaces each vertex i ∈ {1, . . . , k} by a copy of T Tmi and replaces
each arc i → j of Gσ by all mimj arcs directed from the i-th ﬁber to the j-th ﬁber. Remarkably,
under exact GLN (Z)-symplectic congruence, every even ﬁber completely annihilates its vertex
and every odd ﬁber collapses to a single vertex!
Theorem 3.1 (Universal Transitive-Module Parity-Collapse Theorem). Let Gσ be any ﬁnite
oriented graph on k ≥ 1 vertices, let m1, . . . , mk ≥ 1 with N = ∑k i=1 mi, and let
O :=
{
i ∈ {1, . . . , k} : mi is odd
}
denote the subset of odd-sized ﬁbers (with Gσ[O] the induced subdigraph on O, empty if O = ∅).
Then N − |O| is even and, unconditionally over Z,
S
(
Gσ[T Tm1 , . . . , T Tmk ] ) ∼=GLN (Z) J ⊕(N −|O|)/2 symp ⊕ S ( Gσ[O] ) . (3)
In particular:
3

3 4 5 6 7 8 9 10 11 12 13 14
Tournament order n
2
4
6
8
10
12
14
Exact integral rank rank(S(T))
(a) Theorem 2.1: Universal Tournament Rank & Odd Pfaffians
Universal rank 2⌊n/2⌋
Even n: full rank n, odd |Pf(S(T))|
Odd n: rank n − 1, nullity 1, odd fi
∞ 0 1 2 3 4 5 6
SNF(C8) = (14, 74), SNF(S(PT(7))) = (14, 72, 0)
∞
0
1
2
3
4
5
6
0 +1 +1 +1 +1 +1 +1 +1
-1 0 +1 +1 -1 +1 -1 -1
-1 -1 0 +1 +1 -1 +1 -1
-1 -1 -1 0 +1 +1 -1 +1
-1 +1 -1 -1 0 +1 +1 -1
-1 -1 +1 -1 -1 0 +1 +1
-1 +1 -1 +1 -1 -1 0 +1
-1 +1 +1 -1 +1 -1 -1 0
(b) Paley Skew-Conference C8 (C2 8 = −7I8)
Figure 1: Universal Odd-Pfaﬃan Rigidity and Paley Skew-Conference Structure
(Theorems 2.1 and 5.1). (a) Exact integral rank 2⌊n/2⌋ across 36 pseudo-random tourna-
ments (3 ≤ n ≤ 14) in Suite 1, with all nonzero fi odd. (b) Bordered Paley skew-conference
matrix C8 (C2 8 = −7I8, SNF(C8) = (14, 74)).
(i) Even-Fiber Unimodularity: If every mi is even (O = ∅), then S(Gσ[T Tm1 , . . . , T Tmk ]) ∈
GLN (Z) is unconditionally unimodular (SNF = IN , | Pf | = 1) regardless of Gσ.
(ii) Odd-Fiber Invariance: If every mi is odd (O = {1, . . . , k}), then Gσ[T Tm1 , . . . , T Tmk ]
preserves all non-unit Pfaﬃan invariant factors and the nullity of S(Gσ) identically!
Proof. We ﬁrst establish an exact unimodular congruence for a single transitive tournament
Tm := S(T Tm) on {1, . . . , m} that ﬁxes the all-ones coupling vector 1m ∈ Zm identically. For
m = 1, T1 = (0) and P1 = (1); for m = 2, T2 = Jsymp ∈ GL2(Z) and P2 = I2. For any m ≥ 3,
deﬁne the unimodular matrix U ∈ GLm(Z) (det U = 1) whose action replaces row a (3 ≤ a ≤ m)
by (row a) − (row 2) + (row 1) while leaving rows 1, 2 unchanged.
• For every a ≥ 3, row a of Tm starts with (−1, −1, . . . ), row 2 starts with (−1, 0, +1, . . . , +1),
and row 1 starts with (0, +1, +1, . . . , +1), so (row a) − (row 2) + (row 1) vanishes in columns
1 and 2 and equals (Tm)a,b − 1 + 1 = (Tm)a,b in every column b ≥ 3.
• By skew-symmetry, applying U T on the right likewise clears rows 1, 2 in columns b ≥ 3 and
preserves the trailing (m − 2) × (m − 2) block Tm−2, giving
U TmU T = Jsymp ⊕ Tm−2.
• On the all-ones vector 1m, entries 1, 2 remain 1, and for every a ≥ 3 we have (U 1m)a =
1 − 1 + 1 = 1, so U 1m = 1m identically!
Iterating this congruence r = ⌊m/2⌋ times produces Pm ∈ GLm(Z) such that Pm1m = 1m
identically and
1. PmTmP T m = J ⊕r symp ∈ GL2r(Z) if m = 2r is even;
2. PmTmP T m = J ⊕r symp ⊕ (0) if m = 2r + 1 is odd.
Now apply the block-diagonal congruence P := ⨁k i=1 Pmi ∈ GLN (Z) to S := S(Gσ[T Tm1 , . . . , T Tmk ]).
Because each oﬀ-diagonal block between ﬁber i and ﬁber j is S(Gσ)i,j 1mi 1T mj and Pmi 1mi = 1mi ,
every oﬀ-diagonal block remains S(Gσ)i,j 1mi 1T mj , while each diagonal block becomes J ⊕ri symp (even
mi = 2ri) or J ⊕ri symp ⊕ (0) (odd mi = 2ri + 1), where ri := ⌊mi/2⌋.
Finally, eliminate the unimodular 2ri × 2ri diagonal block Ki := J ⊕ri symp ∈ GL2ri (Z) sequen-
tially for i = 1, . . . , k (skipping ﬁbers with mi = 1, where ri = 0). At step i, Ki is coupled to
the remaining Nrem coordinates via a rank-1 block 12ri cT (with cv = S(Gσ)i,j for coordinates v
in another ﬁber j ̸= i, and cv = 0 for the residual coordinate of ﬁber i when mi is odd). Taking
4

m = (27 )
m = (4, 2, 4, 22 , 4, 2) m = (2, 3, 2, 3, 2, 3, 2) m = (1, 2, 3, 4, 3, 2, 1) m = (37 ) m = (3, 5, 3, 1, 3, 5, 1)
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
Matrix dimension N
(a) Theorem 3.1: Transitive-Module Parity Collapse
Symplectic unit pivots N − |O| (extracted over ℤ)
Residual induced subdigraph S(PT(7)[O])
q=3 q=7 q=11 q=19 q=23 q=31 q=43 q=47
0
10
20
30
40Invariant-factor multiplicity count
(b) Theorem 5.1(ii): Paley Tournament SNF(S(PT(q)))
Multiplicity of 1: (q + 1)/2 (even)
Multiplicity of q: (q − 3)/2 (even)
Nullity (0): 1
Figure 2: Transitive-Module Parity Collapse and Paley Tournament Rigidity (The-
orems 3.1 and 5.1). (a) Exact symplectic unit extraction N − |O| vs. residual induced
subdigraph S(P T (7)[O]) across six blow-ups of P T (7). (b) Exact invariant-factor multiplicity
split ((q + 1)/2, (q − 3)/2, 1) of SNF(S(P T (q))) for primes q ≡ 3 (mod 4).
the exact integral symplectic Schur complement of Ki ∈ GL2ri (Z) decouples Ki as an exact
direct summand and adds to the remaining submatrix the perturbation
+ c
(
1T 2ri K−1 i 12ri ) cT = 0,
because K−1 i = −Ki is skew-symmetric and therefore vT K−1 i v = 0 for every v ∈ Z2ri . Hence
every oﬀ-diagonal coupling of the remaining coordinates is preserved identically! Completing
all k steps extracts ∑k i=1 ri = (N − |O|)/2 copies of Jsymp and leaves precisely S(Gσ[O]) on the
|O| odd-ﬁber residual coordinates, proving (3).
4 Universal Symplectic Border Congruence for Oriented Joins
Given two oriented graphs Gσ 1 , Gτ 2 on n1, n2 ≥ 1 vertices, their oriented join Gσ 1 ⃗∨Gτ 2 directs all
n1n2 edges from V (G1) to V (G2), giving skew-adjacency matrix
S
(
Gσ 1 ⃗∨Gτ 2 ) =
(
S(Gσ 1 ) Jn1×n2
−Jn2×n1 S(Gτ 2 )
)
.
Theorem 4.1 (Universal Oriented-Join Symplectic Augmentation and Factorization). Let Gσ 1 , Gτ 2
be any ﬁnite oriented graphs on n1, n2 ≥ 1 vertices with skew-adjacency matrices S1 = S(Gσ 1 )
and S2 = S(Gτ 2 ), and let Ci :=
(
0 1T ni
−1ni Si
)
= S(K1⃗∨Gi) (i = 1, 2).
(i) Universal 2×2 Symplectic Border Congruence: Setting E1,1 := e1eT 1 ∈ Z(n1+1)×(n2+1),
Jsymp ⊕ S
(
Gσ 1 ⃗∨Gτ 2 ) ∼=GLn1+n2+2(Z) B(S1, S2) :=
(
C1 −E1,1
ET 1,1 C2
)
. (4)
(ii) Odd-Order Pfaﬃan Factorization and Prime-Local Decoupling: Whenever n1 and
n2 are both odd, ⏐⏐Pf ( S(Gσ 1 ⃗∨Gτ 2 ) )⏐⏐ = ⏐⏐Pf(C1) ⏐⏐ · ⏐⏐Pf(C2) ⏐⏐. (5)
Moreover, for every prime p not dividing | Pf(C2)| (so C2 ∈ GLn2+1(Z(p))),
Jsymp ⊕ S
(
Gσ 1 ⃗∨Gτ 2 ) ∼=GL(Z(p)) C1 ⊕ J ⊕(n2+1)/2 symp , (6)
5

hence SNFZ(p)
(
Jsymp ⊕ S(Gσ 1 ⃗∨Gτ 2 ) ) = SNFZ(p) (C1 ⊕ In2+1), and symmetrically for every
prime p ∤ | Pf(C1)|.
(iii) Unimodular-Factor Global Decoupling: Whenever S1 ∈ GLn1 (Z) is unimodular (forc-
ing n1 = 2r even, e.g., Gσ 1 = T T2r or any even-ﬁber blow-up from Theorem 3.1(i)),
S
(
Gσ 1 ⃗∨Gτ 2 ) ∼=GLn1+n2 (Z) J ⊕n1/2 symp ⊕ S2. (7)
Proof. For (i), reorder the coordinates of B(S1, S2) by placing the two border vertices ﬁrst (with
2 × 2 block B0 :=
( 0 −1
1 0
)
∈ GL2(Z)) and (V (G1), V (G2)) last:
B(S1, S2) ∼=GL(Z)


0 −1 1T n1 0T
1 0 0T 1T n2
−1n1 0 S1 0
0 −1n2 0 S2

 .
Because B−1 0 = ( 0 1 −1 0 ) = Jsymp is integral, taking the exact integral symplectic Schur com-
plement of B0 decouples B0 ∼=GL2(Z) Jsymp and replaces the bottom-right block diag(S1, S2)
by
(
S1 0
0 S2
)
−
(
−1n1 0
0 −1n2
)(
0 1
−1 0
)(
1T n1 0
0 1T n2
)
=
(
S1 Jn1×n2
−Jn2×n1 S2
)
= S
(
Gσ 1 ⃗∨Gτ 2 ) ,
proving (4).
For (ii), assume n1, n2 are odd, so C1 and C2 have even orders n1 + 1 and n2 + 1. Note
that if det C2 ̸= 0, then taking the rational symplectic Schur complement of C2 in B(S1, S2) =(
C1 −E1,1
ET 1,1 C2
)
yields
C1 − (−E1,1)C−1 2 ET 1,1 = C1 + ( C−1 2 ) 1,1e1eT 1 = C1,
because C−1 2 is skew-symmetric and hence (C−1 2 )1,1 = 0 identically! Therefore det B(S1, S2) =
(det C1)(det C2) whenever det C2 ̸= 0; by continuity (perturbing C2 by ϵJ ⊕(n2+1)/2 symp and let-
ting ϵ → 0, or directly expanding Pf(B(S1, S2)) along row 1 and noticing that pairing bor-
der 1 with border 2 leaves the odd-order matrix S1 ⊕ S2 whose Pfaﬃan is 0), det B(S1, S2) =
(det C1)(det C2) holds unconditionally for all odd n1, n2. Since | Pf(Jsymp)| = 1, taking square
roots proves (5). Moreover, whenever p ∤ | Pf(C2)|, C2 ∈ GLn2+1(Z(p)) makes the exact same
Schur complement unimodular over Z(p), yielding B(S1, S2) ∼=GL(Z(p)) C1 ⊕ C2. Since C2 is a
skew-symmetric unimodular matrix over the PID Z(p), its symplectic Frobenius normal form
over Z(p) is C2 ∼=GL(Z(p)) J ⊕(n2+1)/2 symp , proving (6) (and since SNF(Jsymp) = I2, the stated SNFZ(p)
identity follows immediately).
For (iii), if S1 ∈ GLn1 (Z), then taking the exact integral symplectic Schur complement of S1
in S(Gσ 1 ⃗∨Gτ 2 ) =
(
S1 1n1 1T n2
−1n2 1T n1 S2
)
replaces S2 by S2 + (1T n1 S−1 1 1n1 )1n2 1T n2 = S2 because S−1 1 is
skew-symmetric (1T n1 S−1 1 1n1 = 0). Since S1 ∈ GLn1 (Z) is skew-symmetric, S1 ∼=GLn1 (Z) J ⊕n1/2 symp , proving (7).
5 Square-Free Skew-Conference, Paley Tournament, and Paley
Join Laws
For every prime q ≡ 3 (mod 4), the Paley tournament P T (q) on vertex set Fq has arc i → j iﬀ
j −i is a nonzero quadratic residue in F× q [1, 5]. Its skew-adjacency matrix S(P T (q))i,j = χ(j −i)
(χ the Legendre symbol, χ(−1) = −1) satisﬁes S1q = 0 and S2 = −qIq + Jq, and its bordered
cone Cq+1 = C(P T (q)) is a skew-conference matrix (CT = −C, Cii = 0, C2 = −qIq+1).
6

Theorem 5.1 (Square-Free Skew-Conference, Paley Tournament, and Paley Oriented-Join
Rigidity). Let q, q1, q2 ≡ 3 (mod 4) be any odd square-free positive integers (note q ≥ 3 auto-
matically).
(i) Skew-Conference Matrices: If C ∈ {0, ±1}(q+1)×(q+1) is any skew-symmetric conference
matrix (CT = −C, Cii = 0, C2 = −qIq+1), then
SNF(C) = diag
(
1⊕(q+1)/2, q⊕(q+1)/2
) (
f1 = · · · = f(q+1)/4 = 1, f(q+1)/4+1 = · · · = f(q+1)/2 = q
)
.
(8)
(ii) Paley Tournaments and Vertex-Deleted Skew-Conference Representatives: If
S ∈ {0, ±1}q×q is any skew-adjacency matrix satisfying S1q = 0 and S2 = −qIq + Jq (in
particular, S = S(P T (q)) for any prime q ≡ 3 (mod 4)), then
SNF(S) = diag
(
1⊕(q+1)/2, q⊕(q−3)/2, 0 ) . (9)
More generally, any principal q × q submatrix obtained by deleting one vertex from any
reversal-switching of C in (i) is reversal-switching-equivalent to such an S and therefore
also satisﬁes (9).
(iii) Closed-Form Oriented Join of Square-Free Paley / Skew-Conference Tourna-
ments: If S1, S2 satisfy the hypotheses of (ii) for odd square-free q1, q2 ≡ 3 (mod 4) (in
particular Si = S(P T (qi))), then
SNF
(
S(T1⃗∨T2) ) = SNF ( I(q1+q2+2)/2 ⊕ q1I(q1−3)/2 ⊕ q2I(q2−3)/2 ⊕ (q1q2)I2 ) . (10)
Proof. For (i), C2 = −qIq+1 implies det C = q(q+1)/2 (since q + 1 ≡ 0 (mod 4), det(−qIq+1) =
qq+1 and det C = Pf(C)2 ≥ 0), and qZq+1 ⊆ C(Zq+1) forces every invariant factor si | q. For
every prime p | q, square-freeness (p1 ∥ q) forces vp(si) ∈ {0, 1} with ∑q+1 i=1 vp(si) = (q + 1)/2,
uniquely forcing (q + 1)/2 entries with vp = 0 and (q + 1)/2 entries with vp = 1. Gluing across
all p | q proves (8) (and since 4 | (q + 1) by skew_conf_order_div4, both multiplicities are
even, matching symplectic pairing).
For (ii), recall that for every prime q ≡ 3 (mod 4), the Paley matrix S(P T (q))i,j = χ(j − i)
satisﬁes S1q = 0 (equal numbers of residues and nonresidues) and (S2)i,j = − ∑ t∈Fq χ(t −
i)χ(t − j) = −(q − 1) if i = j and +1 if i ̸= j (by the Jacobsthal sum and χ(−1) = −1), i.e.,
S2 = −qIq + Jq [1]. For a general skew-conference matrix C ∈ {0, ±1}(q+1)×(q+1) in (i), Cii = 0
and (C2)ii = − ∑ j̸=i C2 ij = −q force every oﬀ-diagonal entry Cij ∈ {±1}. Given any deleted
vertex v, permutation congruence moves v to index 0 without altering SNF; deleting vertex 0
from any reversal-switching ΣCΣ then leaves a q ×q skew-adjacency matrix S′ with S′s = 0 and
(S′)2 = −qIq + ssT (s ∈ {±1}q), which switches via diag(s) to S. Now let S1q = 0 and S2 =
−qIq + Jq. On 1⊥ q , S2 = −qI, so the nonzero eigenvalues of S are ±i√q, each with multiplicity
(q − 1)/2. Hence detnz(S) = q(q−1)/2, and since adj(S) = cJq has trace qc = q(q−1)/2, we obtain
c = q(q−3)/2 ∈ Z≥1 (even at q = 3, where c = 30 = 1, certiﬁed in paley_tourn_pow_step), giving
∆q−1(S) = q(q−3)/2. Letting L := ker(1T q ) ∩ Zq, we have im(S) ⊆ L, coker(S)tors ∼= L/im(S),
and for every v ∈ L, S(−Sv) = qv ∈ im(S), so q · coker(S)tors = 0 and every nonzero invariant
factor divides q. For each p | q (p1 ∥ q), ∑q−1 i=1 vp(si) = (q − 3)/2 with vp(si) ∈ {0, 1} forces
(q + 1)/2 entries with vp = 0 and (q − 3)/2 entries with vp = 1, proving (9).
For (iii), let Ci = C(Ti) (i = 1, 2), so CT i = −Ci and C2 i = −qiIqi+1. By Theorem 4.1(i),
Jsymp ⊕ S(T1⃗∨T2) ∼=GL(Z) B =
(
C1 −E1,1
ET 1,1 C2
)
. We determine SNFZ(p) (B) for every prime p:
• If p ∤ q1q2, then | Pf(S(T1⃗∨T2))| = q(q1+1)/4 1 q(q2+1)/4 2 (by (5) and (8)) is coprime to p, so
SNFZ(p) (S(T1⃗∨T2)) = Iq1+q2 .
• If p | q1 and p ∤ q2, then p ∤ | Pf(C2)|, so (6) and (8) give SNFZ(p) (S(T1⃗∨T2)) = diag(1⊕(q1+2q2−1)/2, p⊕(q1+1)/2)
(note (q1 + 1)/2 = (q1 − 3)/2 + 2, matching the p-adic valuations of (10)), and symmetrically
if p | q2, p ∤ q1.
7

PT(3) PT(7) PT(11) PT(19) PT(23)
Right factor PT(q2)
PT(3)
PT(7)
PT(11)
PT(19)
PT(23)
Left factor PT(q1)
1.0 2.2 3.6 6.9 8.6
2.2 3.4 4.8 8.1 9.9
3.6 4.8 6.2 9.5 11.3
6.9 8.1 9.5 12.8 14.6
8.6 9.9 11.3 14.6 16.3
(a) Theorem 4.1(ii): log10 |Pf(PT(q1) → PT(q2))|
PT(3)→PT(3) PT(3)→PT(7) PT(3)→PT(11) PT(7)→PT(7) PT(7)→PT(11) PT(11)→PT(11)
0
20
40
60
80
100
120Invariant factor value
9
21
33
49
77
121
(b) Theorem 5.1(iii): Paley Oriented-Join Torsion Scales
Lower torsion scale max(q1, q2) (or 1)
Top torsion factor q1q2
2
4
6
8
10
12
14
16
Figure 3: Oriented-Join Pfaﬃan Scaling and Paley Torsion (Theorems 4.1
and 5.1(iii)). (a) log10 | Pf(S(P T (q1)⃗∨P T (q2)))| across q1, q2 ∈ {3, 7, 11, 19, 23}. (b) Top
coupled symplectic pair q1q2 vs. lower torsion scale across six Paley oriented joins.
• If p | gcd(q1, q2) (so p1 ∥ q1 and p1 ∥ q2), observe ﬁrst the exact integral matrix identity
(
C1 −E1,1
ET 1,1 C2
)(
q2C1 −C1E1,1C2
C2ET 1,1C1 q1C2
)
= −q1q2 Iq1+q2+2, (11)
veriﬁed directly since C2 i = −qiI, E1,1C2ET 1,1 = (eT 1 C2e1)e1eT 1 = 0, and ET 1,1C1E1,1 =
(eT 1 C1e1)e1eT 1 = 0 (skew-symmetry of C1, C2!). Consequently q1q2 · coker(B) = 0, so ev-
ery invariant factor sj of B has vp(sj ) ∈ {0, 1, 2}. Next compute rankFp (B). Because
C2 i = −qiI ≡ 0 (mod p) and rankFp (Ci) = (qi + 1)/2 by (8), we have imFp (Ci) = kerFp (Ci).
Since Cie1 = (0, −1T qi )T ̸≡ 0 (mod p), e1 /∈ imFp (Ci) = (kerFp (Ci))⊥ (using skew-symmetry
CT i = −Ci, so imFp (Ci) = kerFp (Ci)⊥). Hence there exists v(i) ∈ kerFp (Ci) with v(i) 1 ≡ 1
(mod p), which means column 1 of Ci lies in the Fp-span of columns 2, . . . , qi + 1 of Ci:
(Ci):,1 ≡ − ∑qi+1 j=2 v(i) j (Ci):,j (mod p)! Performing the column operations adding ∑qi+1 j=2 v(i) j
times columns 2, . . . , qi + 1 of block i to column 1 of block i inside B (mod p) replaces
column 1 of block 1 by (0, +e1)T and column 1 of block 2 by (−e1, 0)T while leaving the
remaining columns of C1 and C2 (which span imFp (C1) and imFp (C2) of dimensions (q1 +1)/2
and (q2 + 1)/2) completely untouched! Because e1 /∈ imFp (C1) and e1 /∈ imFp (C2), these two
decoupled columns are linearly independent of imFp (C1) ⊕ imFp (C2), yielding
rankFp (B) = q1 + 1 2 + q2 + 1 2 + 2 = q1 + q2 + 6 2 .
Cancelling the two unit pivots of Jsymp, S(T1⃗∨T2) has exactly (q1 + q2 + 2)/2 unit pivots
(vp = 0), leaving t := (q1 + q2 − 2)/2 non-unit invariant factors each with vp ∈ {1, 2}. Their
valuations sum to vp(det S(T1⃗∨T2)) = (q1 + 1)/2 + (q2 + 1)/2 = (q1 + q2 + 2)/2 = t + 2! Since
t integers in {1, 2} sum to t + 2 if and only if exactly 2 equal 2 and t − 2 = (q1 + q2 − 6)/2
equal 1, we obtain
SNFZ(p)
(
S(T1⃗∨T2) ) = diag ( 1⊕(q1+q2+2)/2, p⊕(q1+q2−6)/2, p2, p2 ) .
Comparing p-adic valuations across all three cases matches the right-hand side of (10) at every
prime p, completing the proof.
8

Table 1: Exact integral symplectic Smith normal forms and | Pf | across Theorems 2.1–5.1
(Suite 5 of f113_exact_verification.json).
Tournament / Matrix Theorem Order n #(1) Nontrivial factors #(0) | Pf |
Paley P T (7) Thm. 5.1(ii) (q = 7) 7 4 7⊕2 1 0
Skew-Conf C8 Thm. 5.1(i) (q = 7) 8 4 7⊕4 0 49
Paley P T (11) Thm. 5.1(ii) (q = 11) 11 6 11⊕4 1 0
Skew-Conf C12 Thm. 5.1(i) (q = 11) 12 6 11⊕6 0 1331
P T (7)[T T2,...,2] Thm. 3.1(i) (O = ∅) 14 14 — 0 1
P T (7)[T T3,5,3,1,3,5,1] Thm. 3.1(ii) (|O| = 7) 21 18 7⊕2 1 0
P T (7)[T T2,3,2,3,2,3,2] Thm. 3.1 (|O| = 3) 17 16 — 1 0
P T (7)⃗∨P T (7) Thm. 5.1(iii) (q1 = q2 = 7) 14 8 7⊕4, 49⊕2 0 2401
P T (7)⃗∨P T (11) Thm. 5.1(iii) (7 ̸= 11) 18 12 11⊕2, 77⊕4 0 65219
T T4⃗∨P T (11) Thm. 4.1(iii) (unimodular) 15 10 11⊕4 1 0
6 Worked Examples and Complete Exact Veriﬁcation
Table 1 summarizes ten representative tournaments, skew-conference matrices, transitive-module
blow-ups, and oriented joins spanning Theorems 2.1–5.1, veriﬁed from scratch by exact integer
Euclidean SNF in verify_f113_skew_tournament.py.
Deterministic Zero-Float Python Veriﬁcation (105/105 Checks). The stan-
dalone script src/python/verify_f113_skew_tournament.py enforces a self-AST audit
(AST_FLOATS=0, AST_DIVS=0; integer ﬂoor division // only) and veriﬁes 105 exact instances
serialized to data/f113_exact_verification.json:
• Suite 1 (42 checks, Theorem 2.1): 36 deterministic pseudo-random tournaments across
all orders 3 ≤ n ≤ 14 (checking symplectic pairing, rank 2⌊n/2⌋, oddness of every fi, and
random reversal-switching invariance on trial 0) plus 6 regular circulant/Paley tournaments
conﬁrming (2).
• Suite 2 (14 checks, Theorem 3.1): Even-ﬁber, odd-ﬁber, and mixed transitive-module
blow-ups over P T (7), P T (11), C9(1, 3, 4, 7), and a sparse non-tournament oriented graph on
5 vertices.
• Suite 3 (22 checks, Theorem 4.1): 16 pairwise oriented joins of odd tournaments verify-
ing both (4) and (5) directly, plus 6 unimodular-factor oriented joins conﬁrming (7).
• Suite 4 (17 checks, Theorem 5.1): Paley tournaments P T (q), skew-conference matrices
Cq+1, and switched vertex deletions for primes q ∈ {3, 7, 11, 19, 23} (5 checks), all 9 pairwise
Paley oriented joins P T (q1)⃗∨P T (q2) for q1, q2 ∈ {3, 7, 11}, plus the composite square-free
order q = 15 = 3 · 5 (C16 doubled from C8, its vertex-deleted tournament T15, and composite
oriented joins T15⃗∨P T (3) and T15⃗∨P T (7), 3 checks).
• Suite 5 (10 checks, Table 1): Full end-to-end veriﬁcation of every row in Table 1.
Standalone Lean 4.36.0 Constructive Core (20/20 Theorems). The Mathlib-free ﬁle
src/lean/SkewTournamentSNFCore.lean compiles cleanly under lean -DwarningAsError=true
(Lean 4.36.0) with all 20 public theorems audited via #print axioms to depend strictly on con-
structive foundations ([propext, Quot.sound] or zero axioms; zero Classical.choice, zero
sorryAx, zero Lean.ofReduceBool).
7 Concluding Remarks
Working directly in the integral symplectic congruence category reveals crisp structural laws for
skew-adjacency matrices of oriented graphs and tournaments: universal odd-Pfaﬃan rigidity
9

(Theorem 2.1), complete vertex annihilation of even transitive ﬁbers and collapse of odd ﬁbers to
induced subdigraphs (Theorem 3.1), exact 2 × 2 symplectic border decoupling for oriented joins
(Theorem 4.1), and closed-form torsion for square-free skew-conference matrices, Paley tourna-
ments, and their oriented joins via the coupled inverse identity (11) (Theorem 5.1). Natural
open directions include classifying non-square-free Paley prime-power tournaments P T (p2r+1)
(p ≡ 3 (mod 4), r ≥ 1, e.g., q = 27, complementing [3]) and extending (10) to k-fold oriented
joins of arbitrary regular tournaments.
Data Availability and Reproducibility
All scripts (src/python/verify_f113_skew_tournament.py, src/python/generate_figures.py),
exact certiﬁcates (data/f113_exact_verification.json), vec-
tor ﬁgures (figures/fig1_odd_pfaffian_and_paley_skew.pdf–
figures/fig3_oriented_join_pfaffian.pdf), and the Lean 4.36.0 core
(src/lean/SkewTournamentSNFCore.lean) are archived verbatim in AIRR record
ARR-2026-2EJ28NFYBT9C698N.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer,
New York, 2012.
[2] Michael Cavers, Sebastian M. Cioabă, Shaun Fallat, David A. Gregory, Willem H. Haemers,
Stephen J. Kirkland, Judith J. McDonald, and Michael Tsatsomeros. Skew-adjacency ma-
trices of graphs. Linear Algebra and its Applications, 436(12):4512–4529, 2012.
[3] David B. Chandler, Peter Sin, and Qing Xiang. The Smith and critical groups of Paley
graphs. Journal of Algebraic Combinatorics, 41(4):1013–1022, 2015.
[4] Dominique de Caen. The ranks of tournament matrices. The American Mathematical
Monthly, 98(9):829–831, 1991.
[5] Chris Godsil and Gordon Royle. Algebraic Graph Theory, volume 207 of Graduate Texts in
Mathematics. Springer, New York, 2001.
[6] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[7] Bryan Shader and Wasin So. Skew spectra of oriented graphs. Electronic Journal of Com-
binatorics, 16(1):#N32, 2009.
[8] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
10
