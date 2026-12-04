# Complete Classification of Skew-Zero-Forcing Realizable Projective Geometries PG(n, q), Self-Contained Proof of the Campbell-Na-Pfeil U_{2,q} Theorem, and Affine Geometry Repairs

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-6J2TM0H6MF9RJB8W` (`v1`)  
**Date:** 2026-12-04

## Abstract

Hall, Oxford, Pfeil, and Taylor (arXiv:2612.01917) classified the skew-zero-forcing (SZF) realizable affine geometries $\AG(n, q)$ ($n \ge 1$) as $(n, q) \in \{(1,2), (1,3), (1,4), (1,5), (2,2)\}$, relying on an unpublished characterization of uniform matroids $U_{2,q}$ due to Campbell, Na, and Pfeil (cited via~), and posed the classification of SZF-realizable projective geometries $\PG(n, q)$ as an open problem. In this paper we deliver three main results. First, we repair Lemma~4.3 of~: for $\AG(n, 2)$, Lemma~4.3's written bound omits a translation factor $2^{n-2}$ (yielding $7 \le 8$ at $\AG(3, 2)$ and failing to rule it out), and we restore the exact $4$-point affine $2$-plane count $c_3(\AG(n,2)) = 2^{n-2}(2^n-1)(2^{n-1}-1)/3 > 2^n$ for all $n \ge 3$ ($14 > 8$ at $n = 3$); for $\AG(n, q)$ with $n \ge 2$ and prime power $q \ge 3$, we apply a simple-matroid $3$-neighborhood covering lemma to replace Lemma~4.5's hyperplane induction with the standalone single-step line-excess inequality $L(\AG(n,q)) = q^{n-1}(q^n-1)/(q-1) > q^n$. Second, we give the first self-contained proof of the Campbell--Na--Pfeil $U_{2,q$ theorem}: for $q \ge 2$, $U_{2,q}$ is SZF-realizable iff $q \le 6$, via $\overline{K_2}$, loopy cycles $C_3^\circ\text{--}C_5^\circ$, an explicit $6$-vertex loopy graph $G_{2,6}$ ($4$ loops) realizing $U_{2,6}$, a sharp Steiner triple system $\STS(7)$ closure obstruction ruling out $U_{2,7}$, and Sch\"onheim's bound $S(q) > q$ for all $q \ge 8$. Third, we completely resolve the projective geometry classification: for $n \ge 1$ and prime power $q \ge 2$, $\PG(n, q)$ is SZF-realizable if and only if $(n, q) \in \{(1,2), (1,3), (1,4), (1,5), (2,2)\}$, constructing the Fano plane $\PG(2,2) = F_7$ via its planar $\F_2^3$ dot-product polarity graph ($3$ loops on weight-$2$ vectors) and eliminating all $\PG(2, q)$ ($q \ge 3$) and $\PG(n, q)$ ($n \ge 3, q \ge 2$) via $3$-neighborhood line excess. All supporting divisibility and counting inequalities together with exhaustive full-$2^n$-subset matroid closure certificates for all seven realizable geometries are verified in standalone zero-Classical.choice Lean~4.36.0 ($7/7$ theorems) and a pure-$\Z$ Python verifier (AST\_AUDIT = (0,0,0)).

## Verification Artifacts

- Standalone Lean 4.36.0 formalization: `lean/SZFAffineProjective.lean` (standalone Lean 4.36.0, 0 sorry, 0 Classical.choice)
- Deterministic pure-Python AST-audited zero-float verifier: `src/verify_szf_affine_projective.py` + `tests/test_szf_affine_projective.py` (AST 0/0/0, exact zero-float pytest)
- SHA-256-sealed JSON certificate ledger: data/verification_report.json
