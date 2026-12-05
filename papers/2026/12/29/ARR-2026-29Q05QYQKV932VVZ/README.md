# Certified Upper Bound on Turán's 5-Uniform Problem $\pi(K_6^{(5)})$

**Author:** Lluis Eriksson (`Independent Researcher, Östersund, Sweden`, `editor@airr.science`)  
**License:** MIT  

## Main Result

We establish the first strict improvement in 27 years over the Chung–Lu (1999, *JCTA* 87, Theorem 2) upper bound $\pi(K_6^{(5)}) \le (43+\sqrt{345})/80 = 0.7696771953\dots$ on Paul Turán's 1941 5-uniform complete hypergraph problem:

$$\pi\!\left(K_6^{(5)}\right) \le \frac{64{,}313{,}177{,}111}{84{,}000{,}000{,}000} \le \frac{76{,}563{,}307}{100{,}000{,}000} = 0.76563307 < \frac{43+\sqrt{345}}{80}$$

Equivalently, for Turán $(n, 6, 5)$-systems, covering designs $T(n, 6, 5) = C(n, n-5, n-6)$, and single-insertion covering codes $S(n, 6, 5)$ (via Theorem 18 of Pikhurko–Verbitsky–Zhukovskii, `arXiv:2409.06425v3`, June 2026):

$$s(6, 5) = t(6, 5) = 1 - \pi\!\left(K_6^{(5)}\right) \ge \frac{23{,}436{,}693}{100{,}000{,}000} = 0.23436693 > 0.2303228047\dots$$

### Finite-$n$ Envelope and All-$n$ Covering Design Domination

Because the certified $(3,5)$, $(2,5)$, and $(4,6)$ blocks vanish identically ($K_{35} = K_{25} = K_{46} = 0$), every $K_6^{(5)}$-free 5-uniform hypergraph $G$ on $n \ge 8$ vertices satisfies:

$$\frac{|E(G)|}{\binom{n}{5}} \le \frac{76{,}563{,}307}{100{,}000{,}000} + \frac{7{,}574}{10{,}000\,(n-6)} + \frac{358}{10{,}000\,(n-7)}$$

- Strictly beats Markström's iterated Katona–Nemetz–Simonovits / Schönheim sequence (from $T(11,6,5) \ge 98$) for **every integer $n \ge 43$** (formally proved for all $n \ge 43$ in Lean 4.31.0).
- Sharp finite-$n$ envelope thresholds (formally proved in Lean 4.31.0): `< 79/100` for all $n \ge 39$, `< 78/100` for all $n \ge 62$, `< 77/100` for all $n \ge 188$, and strictly beats Chung & Lu's (1999) **asymptotic** bound at finite $n$ for **every integer $n \ge 203$**.
- Yields universal non-asymptotic single-insertion covering code lower bounds $S(n,6,5) \ge \lceil 0.23436693\,n^5 \rceil$ for all $n \ge 1$ (e.g., $S(43,6,5) \ge 34{,}453{,}918$, $S(100,6,5) \ge 2{,}343{,}669{,}300$, $S(500,6,5) \ge 7{,}323{,}966{,}562{,}500$).

## Artifacts and Verification

- `certs/cert_turan_k6_5.json` (`166,131 B`, `SHA-256 = f6ca9c429e4fcb2031c03a543e2e218959c9d6412f0ce5f876188aaf2d7e8952`): Exact zero-float integer Cholesky certificate (common denominator $40{,}320 \times 10^8 = 4{,}032{,}000{,}000{,}000$).
- `verify/verify_zero_float.py`: AST-audited, strict-import-whitelisted, zero-float pure-stdlib verifier exhaustively checking all `888` $N=7$ orbits, exact branch-and-bound $\tau_4$, all PSD diagonals and Case-2 envelopes, all `267,578` Case-2 tuples, and all `231,505` Case-1 canonical representatives.
- `verify/verify_cross_and_invariance.py`: Second independent AST-audited zero-float verifier checking Burnside's Lemma ($N_7 = 888$), exact $S_8$-classification of $E = 45$ extremals ($5$ non-isomorphic graphs matching Markström $C(8,3,2)=11, 5$), exact $n=8$ and $n=9$ `Fraction` algebraic identities, `60/60` $S_8$-invariance, and `100/100` random Case-2 8-graphs.
- `lean/TuranK6FiveUniform/`: Zero-dependency Lean 4.31.0 formalization (`0 sorry`, `0 admit`, `0 native_decide`, standard axioms only).
- `paper/paper.tex`, `paper/references.bib`, `figures/turan_k6_5_bounds.pdf`: Complete manuscript source and vector figure.

## Reproducing All Checks

```bash
python3 -u verify/verify_zero_float.py certs/cert_turan_k6_5.json
python3 -u verify/verify_cross_and_invariance.py certs/cert_turan_k6_5.json
cd lean && lake build
```
