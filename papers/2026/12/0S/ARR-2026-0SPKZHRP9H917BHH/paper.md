# Universal Integral Smith Normal Forms of Seidel Matrices and Two-Graphs: Modulo-4 2-Adic Trichotomy, Unconditional Twin Compression, Complete Multipartite Laws, and Paley Rigidity

- **AIRR ID:** `ARR-2026-0SPKZHRP9H917BHH` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish a comprehensive integral Smith normal form (SNF) theory for the Seidel adjacency matrix S(G) = J_n - I_n - 2 A(G) of a finite simple graph G, viewed as a switching- and complementation-invariant integral two-graph invariant. First, via an explicit 2-adic basis P = [1_n | e_2 - e_1, ..., e_n - e_1] in GL_n(Z_{(2)}) and Schur complement modulo 4, we prove a Universal Modulo-4 2-Adic Trichotomy valid for every finite simple graph G on n >= 1 vertices: all invariant factors s_1, ..., s_{n-1} are unconditionally odd, while s_n satisfies v_2(s_n) = 0 whenever n is even, v_2(s_n) = 1 identically whenever n == 3 (mod 4), and v_2(s_n) >= 2 (or s_n = 0) whenever n == 1 (mod 4); in particular, every singular Seidel matrix has order n == 1 (mod 4). Second, we prove Unconditional Global Z-Compression under Twin-Module Contraction for arbitrary mixed true/false twin blow-ups H[(m_1, eps_1), ..., (m_k, eps_k)] with N - k unit pivots over Z, yielding exact lexicographic laws for G[K_m] and G[bar{K_m}]. Third, via (+1)-augmented arrowhead reduction using gcd(m_i, 2m_i - 1) = 1 and p-adic Sherman-Morrison invariance, we derive the complete closed-form integral SNF of S(K_{m_1,...,m_k}) for all k >= 2 and arbitrary m_1, ..., m_k >= 1, proving unconditional nonsingularity (W > 0). Fourth, we prove Square-Free Conference and Paley Rigidity for all symmetric conference matrices C_{q+1} (C^2 = q I_{q+1}) and vertex-deleted representatives (including prime Paley graphs P(q)) for odd square-free q == 1 (mod 4), q >= 5, and exhibit an explicit pair of Seidel-cospectral 9-vertex two-graphs separated by SNF (diag(1^7, 41, 0) vs. diag(1^7, 9, 0)). All results are corroborated by 94 deterministic zero-float (AST-audited) exact integer checks and 20 standalone strictly constructive Lean 4.36.0 lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Seidel
Matrices
and Two-Graphs: Modulo-4 2-Adic Trichotomy,
Unconditional
Twin Compression, Complete Multipartite Laws, and
Paley Rigidity
Lluis Eriksson∗
December 4, 2026
Abstract
We establish a comprehensive integral Smith normal form (SNF) theory for the Seidel
adjacency matrix S(G) = Jn − In − 2A(G) of a ﬁnite simple graph G, viewed as a switching-
and complementation-invariant integral two-graph invariant (preserved under arbitrary Sei-
del switching S ↦→ ΣSΣ and graph complementation S(G) = −S(G)). First, via an explicit
2-adic basis P = [1n | e2 − e1, . . . , en − e1] ∈ GLn(Z(2)) and Schur complement modulo 4,
we prove a Universal Modulo-4 2-Adic Trichotomy valid for every ﬁnite simple graph G on
n ≥ 1 vertices: all invariant factors s1, . . . , sn−1 are unconditionally odd, while the largest
invariant factor sn satisﬁes v2(sn) = 0 whenever n is even, v2(sn) = 1 identically whenever
n ≡ 3 (mod 4), and v2(sn) ≥ 2 (or sn = 0) whenever n ≡ 1 (mod 4). In particular, every
singular Seidel matrix in graph theory has order n ≡ 1 (mod 4). Second, we prove Uncon-
ditional Global Z-Compression under Twin-Module Contraction: for any mixed true/false
twin blow-up G = H[(m1, ϵ1), . . . , (mk, ϵk)] over a k-vertex quotient H, all N − k internal
twin modes extract as exact unit pivots over Z with zero prime restrictions, giving S(G) ∼Z
IN −k ⊕Q(H; m, ϵ) and exact lexicographic laws S(G[Km]) ∼Z In(m−1) ⊕(mS(G)−(m−1)In)
and S(G[Km]) ∼Z In(m−1) ⊕ (mS(G) + (m − 1)In). Third, via (+1)-augmented arrowhead
reduction using gcd(mi, 2mi − 1) = 1, we derive the complete closed-form integral SNF of
S(Km1 ,...,mk ) (and its entire switching class) for all k ≥ 2 and arbitrary m1, . . . , mk ≥ 1,
proving unconditional nonsingularity (W > 0). Fourth, we prove exact Square-Free Con-
ference and Paley Rigidity: every symmetric conference matrix C of order n = q + 1 ≡ 2
(mod 4) with C 2 = qIn and q odd square-free satisﬁes SNF(C) = diag(1⊕(q+1)/2, q⊕(q+1)/2),
and for every odd square-free q ≡ 1 (mod 4) with q ≥ 5, every vertex-deleted representa-
tive S with S1q = 0 and S2 = qIq − Jq (including all prime Paley graphs P (q)) satisﬁes
SNF(S) = diag(1⊕(q+1)/2, q⊕(q−3)/2, 0). We also exhibit an explicit pair of Seidel-cospectral
9-vertex two-graphs separated by SNF(S(G)) (diag(1⊕7, 41, 0) vs. diag(1⊕7, 9, 0)). All re-
sults are corroborated by 94 deterministic zero-ﬂoat, zero true-division (ast.Div=0) exact
integer checks and 20 standalone strictly constructive Lean 4.36.0 natural-number lemmas.
MSC 2020: 05C50, 05E30, 15A21, 05C76.
Keywords: Smith normal form, Seidel matrix, two-graph, Seidel switching, twin modules,
complete multipartite graph, conference matrix, Paley graph, Lean 4 formalization.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-0SPKZHRP9H917BHH v1  [math.CO]  4 Dec 2026

1 Introduction
Introduced by van Lint and Seidel [10] in the study of equiangular lines in elliptic geometry, the
Seidel adjacency matrix of a ﬁnite simple graph G = (V, E) on n = |V | vertices is the symmetric
integer matrix
S(G) = Jn − In − 2A(G) ∈ {0, ±1}n×n, (1)
whose (u, v) entry equals 0 if u = v, −1 if {u, v} ∈ E, and +1 if u ⁄= v with {u, v} /∈ E [8,
5, 2]. Seidel switching at a vertex subset X ⊆ V replaces S(G) by ΣX S(G)ΣX , where ΣX =
diag(σ1, . . . , σn) (σv = −1 if v ∈ X, +1 otherwise) lies in GLn(Z); complementation sends
S(G) = −S(G). Equivalence classes under switching are in bijection with two-graphs on V [8].
While the Seidel spectrum is a classical two-graph invariant [8, 6], the integral Smith nor-
mal form (SNF) [9, 7] SNF(S(G)) = diag(s1, . . . , sn) (0 ≤ s1 | s2 | · · · | sn, where c⊕r de-
notes r repeated copies of c) provides a complementary arithmetic two-graph invariant: since
ΣX , −In ∈ GLn(Z), both Seidel switching and complementation preserve SNF(S(G)) identically,
and SNF(S(G)) can separate Seidel-cospectral non-switching-equivalent two-graphs (as demon-
strated explicitly in Proposition 6.1 on n = 9 vertices; cf. the cospectral switching constructions
of Abiad and Haemers [1]). While p-ranks and Smith groups of adjacency and Laplacian matri-
ces of strongly regular and Paley graphs have been studied deeply by Brouwer and van Eijl [3],
Lorenzini [7], and Chandler, Sin, and Xiang [4], structural SNF laws directly governing Sei-
del matrices under twin blow-ups, complete multipartite joins, and general modulo-4 2-adic
congruences have received far less systematic treatment.
In this paper we establish four universal laws for Seidel Smith normal forms:
1. Theorem 2.1 (Universal Modulo-4 2-Adic Trichotomy): Exact determination of
SNFZ(2) (S(G)) for every ﬁnite simple graph G, proving s1, . . . , sn−1 are always odd, v2(sn) =
0 for even n, v2(sn) = 1 for n ≡ 3 (mod 4), and v2(sn) ≥ 2 (or sn = 0) for n ≡ 1 (mod 4).
2. Theorem 3.1 (Unconditional Twin-Module & Lexicographic Compression): Global
Z-equivalence compressing any mixed true/false twin blow-up H[(m1, ϵ1), . . . , (mk, ϵk)] to a
k × k quotient matrix with N − k exact unit pivots, together with closed-form lexicographic
reductions for G[Km] and G[Km].
3. Theorem 4.1 (Complete Multipartite Seidel Law): Closed-form integral SNF of
S(Km1,...,mk ) for all k ≥ 2 and arbitrary m1, . . . , mk ≥ 1, proving strict nonsingularity
across all multipartite two-graphs.
4. Theorem 5.1 (Square-Free Conference and Paley Rigidity): Complete closed-form
SNF for all square-free symmetric conference matrices Cq+1 (C2 = qIq+1) and, for every
odd square-free q ≡ 1 (mod 4) with q ≥ 5, all vertex-deleted representatives S (S1q = 0,
S2 = qIq − Jq), including every prime Paley graph P (q).
Honest Veriﬁcation Scope. Section 6 pairs our analytical proofs with (i) a deterministic
zero-ﬂoat, zero true-division (ast.Div=0; exact integer ﬂoor division // only) Python veri-
ﬁer (verify_f111_seidel_two_graph.py) checking 94 instances (including the explicit n = 9
Seidel-cospectral pair via exact integer Faddeev–LeVerrier characteristic polynomials), and (ii) a
standalone Mathlib-free Lean 4.36.0 ﬁle (SeidelTwoGraphSNFCore.lean) certifying 20 auxiliary
natural-number parity, coprimality, dimension, and power-law lemmas strictly constructively (0
Classical.choice, 0 sorryAx). The matrix congruences, 2-adic Schur complements, and SNF
reductions are proved analytically in Sections 2–5 and veriﬁed on 94 instances in Python, not
formalized in Lean 4.
2 Universal Modulo-4 2-Adic Trichotomy
Theorem 2.1 (Switching Invariance and Universal Modulo-4 2-Adic Trichotomy). Let G be
any ﬁnite simple graph on n ≥ 1 vertices with Seidel matrix S(G) = Jn − In − 2A(G) and
2

invariant factors s1 | s2 | · · · | sn.
(i) Two-Graph Invariance: For every switching subset X ⊆ V (G), SNF(ΣX S(G)ΣX ) =
SNF(S(G)) = SNF(S(G)).
(ii) Universal 2-Adic Classiﬁcation: Every invariant factor s1, . . . , sn−1 is odd, and
SNFZ(2)
(
S(G)
)
=



In if n ≡ 0, 2 (mod 4) (v2(sn) = 0),
diag
(
1⊕(n−1), 2 ) if n ≡ 3 (mod 4) (v2(sn) = 1),
diag
(
1⊕(n−1), s(2) n ) if n ≡ 1 (mod 4) (s(2) n ∈ {0} ∪ {2e : e ≥ 2}).
(2)
In particular, S(G) is unconditionally nonsingular whenever n ⁄≡ 1 (mod 4); every singular
Seidel matrix has order n ≡ 1 (mod 4).
Proof. Part (i) is immediate because ΣX , −In ∈ GLn(Z) preserve SNF.
For (ii), reduce (1) modulo 2: S(G) ≡ Jn − In (mod 2). If n is even, then det(Jn − In) =
(−1)n−1(n−1) is odd (certiﬁed in even_order_det_odd), so det S(G) is odd, S(G) ∈ GLn(Z(2)),
and SNFZ(2) (S(G)) = In.
Assume now that n is odd. If n = 1, S(K1) = (0) satisﬁes 4 | 0. For odd n ≥ 3, deﬁne
the n × n integer matrix P := [1n | e2 − e1, . . . , en − e1]. Adding rows 2, . . . , n to row 1
shows det P = n. Because n is odd, n ∈ Z× (2), so P ∈ GLn(Z(2))! Compute the entries of
M := P T S(G)P ∈ Zn×n:
• Entry (1, 1): M1,1 = 1T n (Jn − In − 2A(G))1n = n(n − 1) − 4|E(G)|.
• Oﬀ-diagonal border entries (2 ≤ i ≤ n): since (Jn − In)1n = (n − 1)1n is orthogonal to
ei − e1,
wi−1 := M1,i = 1T n ( Jn − In − 2A(G) ) (ei − e1) = −2 ( degG(i) − degG(1) ) ∈ 2Z.
• Bottom-right (n − 1) × (n − 1) block S⊥ (2 ≤ i, j ≤ n): since (ei − e1)T Jn(ej − e1) = 0 and
(ei − e1)T In(ej − e1) = 1 + δi,j ,
(S⊥)i−1,j−1 = −(1 + δi,j ) − 2
(
Ai,j − Ai,1 − A1,j
)
≡ −(1 + δi,j ) (mod 2).
Because det
(
−(In−1 + Jn−1)
)
= (−1)n−1n = n is odd, det S⊥ is odd and therefore S⊥ ∈
GLn−1(Z(2))! Taking the exact 2-adic Schur complement of S⊥ in M =
(
M1,1 wT
w S⊥
)
over Z(2)
yields
S(G) ∼Z(2) M ∼Z(2) In−1 ⊕ (s), s := M1,1 − wT S−1 ⊥ w ∈ Z(2).
Thus s1, . . . , sn−1 are all odd. Moreover, since w ∈ 2Zn−1 and S−1 ⊥ ∈ Z(n−1)×(n−1) (2) , we have
wT S−1 ⊥ w ∈ 4Z(2), whence
s ≡ M1,1 = n(n − 1) − 4|E(G)| ≡ n(n − 1) (mod 4).
If n ≡ 3 (mod 4), then n(n − 1) ≡ 2 (mod 4) (certiﬁed in mod4_3_quadratic_form), forc-
ing v2(s) = 1 and s ⁄= 0. If n ≡ 1 (mod 4), then n(n − 1) ≡ 0 (mod 4) (certiﬁed in
mod4_1_quadratic_form), forcing 4 | s (i.e., v2(s) ≥ 2 or s = 0). This proves (2).
3 Unconditional Twin-Module and Lexicographic Compression
Given a k-vertex simple quotient graph H, positive module sizes m1, . . . , mk ≥ 1 (N = ∑k i=1 mi),
and twin-type indicators ϵi ∈ {0, 1}, let G = H[(m1, ϵ1), . . . , (mk, ϵk)] be the twin-module blow-
up obtained by replacing each vertex i ∈ V (H) with a clique Kmi of true twins (ϵi = 1) or an
independent set Kmi of false twins (ϵi = 0), with complete bipartite joins between modules i
and j iﬀ {i, j} ∈ E(H). Unlike Laplacian twin contraction (where internal twin modes produce
non-unit factors βiImi−2), for Seidel matrices every internal twin mode is a unit pivot over Z.
3

4 5 6 7 8 9 10 11 12 13 14 15
Graph order n
0
1
2
3
4
5
6
7
8
∞
2-adic valuation v2(sn(S(G)))
(a) Theorem 2.1: Universal Mod-4 2-Adic Trichotomy
n ≡ 0, 2 (mod 4): v2 = 0
n ≡ 3 (mod 4): v2 = 1
n ≡ 1 (mod 4): v2 ≥ 2 or ∞
∞ 0 1 2 3 4
SNF(C6) = (13, 53), SNF(S(P(5))) = (13, 5, 0)
∞
0
1
2
3
4
0 +1 +1 +1 +1 +1
+1 0 -1 +1 +1 -1
+1 -1 0 -1 +1 +1
+1 +1 -1 0 -1 +1
+1 +1 +1 -1 0 -1
+1 -1 +1 +1 -1 0
(b) Paley Conference Matrix C6 (C2 6 = 5I6)
Figure 1: Universal Modulo-4 2-Adic Trichotomy and Paley Conference Matrix (The-
orems 2.1 and 5.1). (a) Observed 2-adic valuation v2(sn(S(G))) across all 36 deterministic
pseudo-random graphs in Suite 1 (4 ≤ n ≤ 15), separating n ≡ 0, 2, n ≡ 3, and n ≡ 1 (mod 4)
cleanly. (b) Exact entries of the Paley conference matrix C6 (C2 6 = 5I6) whose vertex deletion
yields S(P (5)).
Theorem 3.1 (Unconditional Global Z-Compression under Twin-Module Contraction). Let
G = H[(m1, ϵ1), . . . , (mk, ϵk)] (N = ∑k i=1 mi) and set σi := 1 − 2ϵi ∈ {+1, −1} and Dm :=
diag(m1, . . . , mk).
(i) Exact k × k Quotient Reduction: Deﬁning Q(H; m, ϵ) := S(H)Dm + diag
(
σ1(m1 −
1), . . . , σk(mk − 1)
)
∈ Zk×k,
S(G) ∼Z IN −k ⊕ Q(H; m, ϵ). (3)
(ii) Lexicographic Blow-Ups (m ≥ 1): For every ﬁnite simple graph G on n ≥ 1 vertices,
S(G[Km]) ∼Z In(m−1) ⊕
(
mS(G) − (m − 1)In
)
, (4)
S(G[Km]) ∼Z In(m−1) ⊕
(
mS(G) + (m − 1)In
)
. (5)
Proof. For (i), index the vertices of module i as (i, 1), . . . , (i, mi). For i ⁄= j, the (i, j) block of
S(G) is the constant block S(H)i,j Jmi,mj ; on the diagonal block (i, i), all oﬀ-diagonal entries
equal σi and the diagonal is 0, i.e., σi(Jmi − Imi ). Within every module i having mi ≥ 2:
1. Subtract row (i, 1) from rows (i, 2), . . . , (i, mi). Every oﬀ-module entry cancels identically,
while inside module i, row (i, j) (2 ≤ j ≤ mi) becomes σieT (i,1) − σieT (i,j).
2. Add columns (i, 2), . . . , (i, mi) to column (i, 1). Each row (i, j) (2 ≤ j ≤ mi) becomes the
single unit entry −σieT (i,j), while on the representative row (i, 1), column (r, 1) becomes
mrS(H)i,r for r ⁄= i and σi(mi − 1) for r = i—precisely Q(H; m, ϵ)i,r!
3. Clear all remaining entries in columns (i, 2), . . . , (i, mi) of the representative rows using the
N − k unit pivots −σi ∈ {±1}.
This extracts IN −k over Z and leaves Q(H; m, ϵ), proving (3). Part (ii) follows immediately
by setting m1 = · · · = mn = m with ϵi ≡ 1 (σi = −1) for G[Km] and ϵi ≡ 0 (σi = +1) for
G[Km].
4 Complete Multipartite Seidel Law
Specializing Theorem 3.1 to Km1,...,mk = Kk[(m1, 0), . . . , (mk, 0)] yields a single closed-form
integral SNF valid for all k ≥ 2 and all m1, . . . , mk ≥ 1—with no 2-adic case-splitting required
4

because every ci := 2mi − 1 is odd.
Theorem 4.1 (Complete Closed-Form Seidel SNF of All Complete Multipartite Graphs). Let
k ≥ 2 and m1, . . . , mk ≥ 1 be arbitrary integers with N = ∑k i=1 mi, and set ci := 2mi − 1
(1 ≤ i ≤ k). Let d1 | d2 | · · · | dk be the invariant factors of diag(c1, . . . , ck) and deﬁne
W :=
k∑
i=1
mi
∏
j⁄=i
cj −
k∏
i=1
ci. (6)
Then W > 0 unconditionally, S(Km1,...,mk ) is always nonsingular, and
SNF
(
S(Km1,...,mk )
)
= diag
(
1⊕(N −k+1), d1, . . . , dk−2, W ∏k−2
i=1 di
)
. (7)
In particular:
• Every complete bipartite graph Km1,m2 (k = 2) satisﬁes SNF(S(Km1,m2 )) = diag(1⊕(m1+m2−1), m1+
m2 − 1).
• Every uniform complete multipartite graph Km,...,m (k ≥ 3 parts) satisﬁes
SNF
(
S(Km,...,m)
)
= diag
(
1⊕(km−k+1), (2m − 1)⊕(k−2), (2m − 1)((k − 2)m + 1) ) .
Proof. For H = Kk, S(Kk) = Ik − Jk, so Theorem 3.1(i) with ϵi = 0 (σi = +1) gives
S(Km1,...,mk ) ∼Z IN −k ⊕ Q, where
Q = (Ik − Jk)Dm + diag(m1 − 1, . . . , mk − 1) = diag(c1, . . . , ck) − 1kmT
with m = (m1, . . . , mk)T and ci = 2mi − 1. Augmenting Q by the unit pivot +1 gives
(+1) ⊕ Q ∼Z A :=


1 m1 m2 · · · mk
1 c1 0 · · · 0
1 0 c2 · · · 0
... ... ... . . . ...
1 0 0 · · · ck


(clearing column 0 of A via row 0 subtracts 1kmT from diag(c1, . . . , ck)). Expanding det A by
Schur complement of diag(c1, . . . , ck) over Q yields
det A =
(
1 −
k∑
i=1
mi
2mi − 1
) k∏
i=1
ci = −W.
Since mi 2mi−1 > 1 2 for every mi ≥ 1 and k ≥ 2, we have ∑k i=1 mi 2mi−1 > k 2 ≥ 1, so W > 0 unconditionally!
We determine SNF(A) over Z(p) for every prime p. Permute {1, . . . , k} so that 0 ≤ e1 ≤
· · · ≤ ek, where ei := vp(ci) = vp(di). Note that gcd(mi, ci) = gcd(mi, 2mi − 1) = 1 (certiﬁed in
multipartite_m_coprime_2m1). If ek = 0 (which automatically holds at p = 2, since every ci
is odd!), diag(c1, . . . , ck) ∈ GLk(Z(p)) gives SNFZ(p) (A) = diag(1⊕k, pvp(W )).
Assume now ek ≥ 1, and let e := ek have multiplicity u ≥ 1. Because p | ck and gcd(mk, ck) =
1, mk ∈ Z× (p) is a unit! Clearing row 0 using column k (pivot mk) replaces entry (k, 0) by
˜αk = 1 − m−1 k ck ≡ 1 (mod p) ∈ Z× (p); clearing column 0 using row k (pivot ˜αk) extracts two unit
pivots (1, 1) and leaves the (k − 1) × (k − 1) matrix Ri,j = ciδij + ckmj /( ˜αkmk) (1 ≤ i, j ≤ k − 1).
• If k = 2, R is 1 × 1 and | det A| = W forces SNFZ(p) (A) = diag(1, 1, pvp(W )).
5

2 4 6 8 10
Uniform part size m ≥ 1
100
101
102
Largest invariant factor smax (S(Km, … , m))
(a) Theorem 4.1: Uniform Multipartite Seidel Law
Km, … , m (k = 2 parts)
Km, … , m (k = 3 parts)
Km, … , m (k = 4 parts)
Km, … , m (k = 5 parts)
K2, 2, 2 K2, 3, 4 K3, 3, 3 K2, 5, 5 K2, 2, 5, 5 K5, 5, 5, 5
100
101
102
Invariant factor value (log scale)
9
88
20
63
117
99
(b) Theorem 4.1: Heterogeneous Multipartite Seidel Torsion
Penultimate factor dk − 2
Top factor W/
k − 2
∏
i = 1
di
Figure 2: Complete Multipartite Seidel Laws (Theorem 4.1). (a) Top invariant
factor scaling for uniform Km,...,m (k ∈ {2, 3, 4, 5}). (b) Exact penultimate (dk−2) and
top (W/ ∏k−2 i=1 di) invariant factors for heterogeneous complete multipartite graphs from
f111_exact_verification.json.
• If k ≥ 3 and u = 1, sequential elimination on i = 1, . . . , k − 1 (each ei < e) uses the fact
that the rank-1 perturbation scalar β(i) starts at β(0) = ck/( ˜αkmk) with vp(β(0)) = e and
updates at step i via the Sherman–Morrison recursion β(i) = β(i−1)(1 + β(i−1)mi/ci)−1; since
vp(β(i−1)mi/ci) = e − ei ≥ 1, the denominator is a unit ≡ 1 (mod p) in Z(p), preserving
vp(β(i)) = e inductively! Hence R(i−1) i,i = ci + β(i−1)mi ∼Z(p) pei divides all remaining
entries in row i and column i, reducing R to diag(pe1 , . . . , pek−1 ), and since the i = k
term of (6) has strictly minimal p-adic valuation ∑k−1 j=1 ej , vp(W ) = ∑k−1 j=1 ej , matching
ek−1 = vp(W ) − ∑k−2 j=1 ej .
• If k ≥ 3 and u ≥ 2, the same Sherman–Morrison invariance vp(β(i)) = e holds for all
i = 1, . . . , k − u (since ei < e), extracting pe1 , . . . , pek−u cleanly and leaving a trailing (u −
1)×(u−1) Schur complement T = diag(ck−u+1, . . . , ck−1)+β(k−u)1u−1(mk−u+1, . . . , mk−1) ∈
peZ(u−1)×(u−1) (p) . Reducing p−eT (mod p) yields an invertible diagonal matrix plus a rank-1
perturbation, hence Fp-rank ≥ u − 2; thus the ﬁrst u − 2 invariant factors of T equal pe, and
the last equals pvp(W )−
∑k−2
i=1 ei .
Cancelling the augmented (+1) pivot and combining with IN −k proves (7). The bipartite
(W = m1 +m2 −1 by bipartite_seidel_det_id) and uniform (W = (2m−1)k−1((k −2)m+ 1)
by uniform_multipartite_seidel_factor) corollaries follow directly.
5 Square-Free Conference and Paley Two-Graph Rigidity
We now prove that the quadratic identity C2 = qIn of a symmetric conference matrix—and the
induced relation S2 = qIq − Jq of its vertex-deleted regular two-graph representatives (including
all prime Paley graphs P (q))—completely determines the integral SNF whenever q is square-free.
Theorem 5.1 (Square-Free Conference and Paley Two-Graph Rigidity). Let q ≡ 1 (mod 4) be
any odd square-free positive integer.
(i) Symmetric Conference Matrices: If C ∈ {0, ±1}(q+1)×(q+1) is any symmetric confer-
ence matrix satisfying C2 = qIq+1, then
SNF(C) = diag
(
1⊕(q+1)/2, q⊕(q+1)/2
)
. (8)
6

(ii) Paley Graphs and Vertex-Deleted Conference Representatives: Assume in addi-
tion that q ≥ 5. If S ∈ {0, ±1}q×q is any symmetric Seidel matrix satisfying S1q = 0 and
S2 = qIq − Jq (in particular, S = S(P (q)) for any prime q ≡ 1 (mod 4)), then
SNF(S) = diag
(
1⊕(q+1)/2, q⊕(q−3)/2, 0 ) . (9)
More generally, any principal q×q submatrix S′ obtained by deleting one vertex from any Sei-
del switching of a symmetric conference matrix C in (i) (with q ≥ 5) is switching-equivalent
to a matrix S satisfying S1q = 0 and S2 = qIq − Jq, and therefore also satisﬁes (9).
Proof. For (i), C2 = qIq+1 implies (det C)2 = qq+1, so | det C| = q(q+1)/2. Because C ·C = qIq+1,
we have qZq+1 ⊆ C(Zq+1), so every invariant factor si of C divides q. For every prime p ∤ q,
vp(si) = 0 for all i. For every prime p | q, because q is square-free (p1 ‖ q), each vp(si) ∈ {0, 1},
and ∑q+1 i=1 vp(si) = vp(| det C|) = (q + 1)/2. By divisibility vp(s1) ≤ · · · ≤ vp(sq+1), the ﬁrst
(q + 1)/2 entries have vp(si) = 0 and the last (q + 1)/2 entries have vp(si) = 1. Gluing across
all primes p | q proves (8). (Note that for q = 1, C2 = ( 0 1 1 0 ) satisﬁes (8) trivially, while the
vertex-deleted 1 × 1 matrix S = (0) requires q ≥ 5 in (ii).)
For (ii), assume q ≥ 5 (so (q − 3)/2 ≥ 1). First recall why every prime Paley graph P (q)
(q ≡ 1 (mod 4)) satisﬁes the hypothesis [8, 2, 4]: its Seidel matrix has entries Sx,y = −χ(x − y)
where χ is the Legendre symbol on Fq (χ(0) = 0, χ(−1) = +1, ensuring symmetry). Because∑
y∈Fq χ(x−y) = 0, we have S1q = 0, and the Jacobsthal sum identity ∑ z∈Fq χ(z)χ(z +a) = −1
for a ⁄= 0 yields (S2)x,y = q −1 for x = y and −1 for x ⁄= y, i.e., S2 = qIq −Jq. Similarly, deleting
vertex 0 from any switching ΣCΣ of a conference matrix C leaves a q×q symmetric Seidel matrix
S′ with S′s = 0 and (S′)2 = qIq − ssT for some s ∈ {±1}q; switching S′ by diag(s) ∈ GLq(Z)
gives S with S1q = 0 and S2 = qIq − Jq without changing SNF. Now let S satisfy S1q = 0 and
S2 = qIq − Jq (q ≥ 5). On 1⊥ q ⊂ Rq, S2 = qI, so the eigenvalues of S are 0 (multiplicity 1) and
±√q. Since tr(S) = 0, +√q and −√q each have multiplicity (q − 1)/2. Hence rank(S) = q − 1,
and because (q − 1)/2 is even (q ≡ 1 (mod 4)), the product of all q − 1 nonzero eigenvalues of
S is (−q)(q−1)/2 = q(q−1)/2. Since S is symmetric with ker(S) = Q1q, adj(S) = cJq for a scalar
c satisfying qc = tr(adj(S)) = q(q−1)/2, giving c = q(q−3)/2 ∈ Z≥1 (certiﬁed for q = 4k + 1, k ≥ 1
in paley_pow_step). Thus every (q − 1) × (q − 1) minor of S equals ±q(q−3)/2, so the product
of the q − 1 nonzero invariant factors s1 | · · · | sq−1 is ∆q−1(S) = q(q−3)/2.
Next, let L := ker(1T q )∩Zq. Because S1q = 0, im(S) ⊆ L, and since Zq/L ∼= Z is torsion-free,
coker(S)tors ∼= L/im(S). For every v ∈ L, we have S(Sv) = S2v = qv − (1T q v)1q = qv ∈ im(S),
so q · coker(S)tors = 0! Hence every nonzero invariant factor s1, . . . , sq−1 divides q. For every
prime p | q (p1 ‖ q), each vp(si) ∈ {0, 1} and ∑q−1 i=1 vp(si) = vp(∆q−1(S)) = (q − 3)/2, forcing
(q − 3)/2 entries with vp = 1 and (q − 1) − (q − 3)/2 = (q + 1)/2 entries with vp = 0. Gluing
across all primes proves (9).
6 Cospectral Separation, Worked Examples, and Veriﬁcation
We ﬁrst substantiate the motivating claim of Section 1 by exhibiting an explicit pair of Seidel-
cospectral 9-vertex two-graphs separated by SNF(S(G)) (consistent with the modulo-4 singu-
larity rule 9 ≡ 1 (mod 4) of Theorem 2.1).
Proposition 6.1 (Cospectral Two-Graph Separation by Seidel SNF). Let G1 and G2 be the
two simple graphs on vertex set {0, 1, . . . , 8} (with vertex 0 isolated) having edge sets
E(G1) =
{
{1, 3}, {1, 6}, {1, 7}, {2, 3}, {2, 4}, {2, 5}, {2, 6},
{2, 7}, {2, 8}, {3, 7}, {3, 8}, {5, 6}, {6, 7}, {6, 8}
}
,
E(G2) =
{
{1, 3}, {1, 4}, {1, 6}, {1, 8}, {2, 8}, {3, 5},
{3, 6}, {3, 7}, {3, 8}, {5, 6}, {5, 8}, {7, 8}
}
.
7

q=5 q=13 q=17 q=29 q=37 q=41 q=53 q=61
0
10
20
30
40
50
60Invariant-factor multiplicity count
(a) Theorem 5.1(ii): Paley Graph SNF(S(P(q)))
Multiplicity of 1: (q + 1)/2
Multiplicity of q: (q − 3)/2
Nullity (0): 1
2 4 6 8 10 12
Module / fiber multiplicity m
10
20
30
40
50
60
70Matrix dimension
Theorem 3.1: ALL N − k internal twin modes
extract as exact unit pivots IN − k over ℤ
(b) Theorem 3.1: Unconditional Twin Contraction over ℤ
Ambient N = 4m (k = 4 quotient)
Ambient N = 5m (k = 5 quotient)
Ambient N = 6m (k = 6 quotient)
Figure 3: Paley Rigidity and Twin-Module Compression (Theorems 3.1 and 5.1).
(a) Exact multiplicity split (q + 1)/2, (q − 3)/2, 1 of SNF(S(P (q))) for primes q ≡ 1 (mod 4).
(b) Unconditional global Z-compression N = km → k under Seidel twin-module contraction.
Then S(G1) and S(G2) are Seidel-cospectral with identical characteristic polynomial
χ
(
S(G1); x
)
= χ
(
S(G2); x
)
= x9 − 36x7 − 16x6 + 374x5 + 288x4 − 1092x3 − 912x2 + 369x,
yet their integral Seidel Smith normal forms are strictly distinct:
SNF
(
S(G1)
)
= diag
(
1⊕7, 41, 0 ) ⁄= diag ( 1⊕7, 9, 0 ) = SNF ( S(G2) ) .
In particular, G1 and G2 represent non-isomorphic Seidel-cospectral two-graphs cleanly distin-
guished by SNF(S(G)).
Proof. Direct exact integer evaluation via the Faddeev–LeVerrier recurrence and exact Euclidean
SNF reduction (veriﬁed deterministically in Suite 6 of verify_f111_seidel_two_graph.py and
archived in f111_exact_verification.json) conﬁrms both the shared characteristic polyno-
mial (whose linear coeﬃcient is 369 = 9 · 41) and the distinct eighth invariant factors 41 ⁄= 9.
Since switching and complementation preserve SNF(S(G)) by Theorem 2.1(i), G1 and G2 lie in
distinct two-graph isomorphism classes.
Table 1 lists twelve representative Seidel and conference matrices spanning Theorems 2.1–5.1
and Proposition 6.1, veriﬁed from scratch by exact integer Euclidean SNF in verify_f111_seidel_two_graph.py.
Deterministic Zero-Float Python Veriﬁcation (94/94 Checks). The standalone script
src/python/verify_f111_seidel_two_graph.py enforces a self-AST audit (AST_FLOATS=0,
AST_DIVS=0; integer ﬂoor division // only) and veriﬁes 94 exact instances serialized to
data/f111_exact_verification.json:
• Suite 1 (36 checks, Theorem 2.1): 36 deterministic pseudo-random graphs spanning
every order 4 ≤ n ≤ 15, checking the exact modulo-4 2-adic trichotomy plus random Seidel
switchings and graph complements.
• Suite 2 (14 checks, Theorem 3.1): 5 mixed true/false twin blow-ups over
Ghouse, P4, C5, Gasym6 plus 9 lexicographic pairs G[Km], G[Km] (m ∈ {2, 3, 4}).
• Suite 3 (24 checks, Theorem 4.1): Heterogeneous and uniform complete multipartite
Seidel matrices up to K5,5,5,5 (N = 20), conﬁrming strict nonsingularity (W > 0) on every
case.
8

Table 1: Exact integral Smith normal forms SNF(S(G)) (and SNF(C14)) for
twelve showcase graphs across Theorems 2.1–5.1 and Proposition 6.1 (Suite 5 of
f111_exact_verification.json).
Graph / Matrix Theorem Order n #(1) Nontrivial invariant factors #(0)
K2,2,2 Thm. 4.1 (n ≡ 2) 6 4 3, 9 0
K2,2,5,5 Thm. 4.1 (n ≡ 2) 14 11 3, 3, 117 0
K5,5,5,5 Thm. 4.1 (n ≡ 0) 20 17 9, 9, 99 0
K1,1,1,2 Thm. 4.1 (n ≡ 1, 4 | sn) 5 4 8 0
K3,4 Thm. 4.1 (n ≡ 3, 2 ‖ sn) 7 6 6 0
Ghouse[2, 3, 1, 2, 4; 10101] Thm. 3.1(i) (Mixed twins) 12 11 381 0
C5[K3] Thm. 3.1(ii) (n ≡ 3) 15 13 41, 82 0
Paley P (13) Thm. 5.1(ii) (q = 13) 13 7 13⊕5 1
Conference C14 Thm. 5.1(i) (q = 13) 14 7 13⊕7 0
Paley P (17) Thm. 5.1(ii) (q = 17) 17 9 17⊕7 1
Cospectral G1 Prop. 6.1 (n = 9, χ shared) 9 7 41 1
Cospectral G2 Prop. 6.1 (n = 9, χ shared) 9 7 9 1
• Suite 4 (7 checks, Theorem 5.1): Paley graphs P (q) and conference matrices Cq+1 for
q ∈ {5, 13, 17, 29}, plus switched conference vertex-deletion invariance on q ∈ {5, 13, 17}.
• Suite 5 (12 checks, Table 1): Full end-to-end veriﬁcation of every row in Table 1.
• Suite 6 (1 check, Proposition 6.1): Exact integer Faddeev–LeVerrier characteristic poly-
nomial equality and distinct Euclidean SNF veriﬁcation on the Seidel-cospectral pair (G1, G2)
of order 9.
Standalone Lean 4.36.0 Constructive Core (20/20 Theorems). The Mathlib-
free ﬁle src/lean/SeidelTwoGraphSNFCore.lean compiles cleanly under lean
-DwarningAsError=true (Lean 4.36.0) with all 20 public theorems audited via #print
axioms to depend exclusively on constructive foundations ([propext, Quot.sound] or zero
axioms; zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool).
7 Concluding Remarks
Viewing SNF(S(G)) as a switching- and complementation-invariant integral two-graph invari-
ant exposes crisp structural phenomena unavailable to the Seidel spectrum alone: the univer-
sal modulo-4 2-adic obstruction (Theorem 2.1), unconditional Z-contraction of twin modules
(Theorem 3.1), exact closed-form multipartite arrowhead torsion (Theorem 4.1), square-free Pa-
ley/conference rigidity (Theorem 5.1), and explicit separation of Seidel-cospectral two-graphs
(Proposition 6.1). Open directions include classifying non-square-free Paley prime powers—both
even-exponent P (p2r) (r ≥ 1) and odd-exponent P (p2r+1) with p ≡ 1 (mod 4) and r ≥ 1 (e.g.,
q = 125), extending the adjacency/Laplacian Smith group analysis of [3, 4] to Seidel matrices—
and determining Seidel SNFs of arbitrary strongly regular two-graphs (S − ρ1I)(S − ρ2I) = 0 [6].
Data Availability and Reproducibility
All scripts (src/python/verify_f111_seidel_two_graph.py,
src/python/generate_figures.py), exact certiﬁcates (data/f111_exact_verification.json),
vector ﬁgures (figures/fig1_seidel_trichotomy_paley.pdf–
figures/fig3_paley_and_twin_compression.pdf), and the Lean 4.36.0 core
(src/lean/SeidelTwoGraphSNFCore.lean) are archived verbatim in AIRR record
ARR-2026-0SPKZHRP9H917BHH.
9

References
[1] Aida Abiad and Willem H. Haemers. Cospectral graphs and regular orthogonal matrices
of level 2. Electronic Journal of Combinatorics, 19(3):#P13, 2012.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer,
New York, 2012.
[3] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[4] David B. Chandler, Peter Sin, and Qing Xiang. The Smith and critical groups of Paley
graphs. Journal of Algebraic Combinatorics, 41(4):1013–1022, 2015.
[5] Chris Godsil and Gordon Royle. Algebraic Graph Theory, volume 207 of Graduate Texts
in Mathematics. Springer, New York, 2001.
[6] Gary R. W. Greaves. Equiangular line systems and switching classes containing regular
graphs. Linear Algebra and its Applications, 536:31–51, 2018.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[8] J. J. Seidel. A survey of two-graphs. In Colloquio Internazionale sulle Teorie Combinatorie
(Rome, 1973), Tomo I, pages 481–511. Accademia Nazionale dei Lincei, 1976.
[9] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
[10] J. H. van Lint and J. J. Seidel. Equilateral point sets in elliptic geometry. Indagationes
Mathematicae, 28(3):335–348, 1966.
10
