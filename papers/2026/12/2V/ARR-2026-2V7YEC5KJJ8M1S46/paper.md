# A Self-Contained Unconditional Proof of $\beta(G) \le \frac{1}{40} n^2$ for Erdős Problem #128 via Self-Bootstrapping Flag Algebras and $\rho$-Coupled Two-Stage Certificates

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Identifier:** `ARR-2026-2V7YEC5KJJ8M1S46` (v1, 2026-12-04)  
**Canonical Source:** `paper.tex` / `paper.pdf`  
**Repository:** https://github.com/lluiseriksson/erdos-128-one-fortieth (`v1.1.0`)

## Abstract

Erdős's 1975 Sparse-Half Conjecture (Erdős Problem #128) asserts that every triangle-free graph $G$ on $n$ vertices contains an induced subgraph on $\lfloor n/2 \rfloor$ vertices with at most $n^2/50$ edges. We break the $n^2/40$ barrier unconditionally, proving that every finite triangle-free graph $G$ on $n \ge 1$ vertices satisfies $\beta(G) \le \frac{1}{40} n^2 = 0.0250\,n^2$, with no external dependence on Balogh–Clemen–Lidický (2021) or Razborov (2022) and no asymptotic $n \ge n_0$ threshold. The proof combines: (i) a 9-line self-bootstrapping independence and degree cap $D_{\mathrm{boot}}(T) = \frac{1-16T}{2(1-8T)}$ yielding $\alpha(W), \Delta(W) \le 3/8$ at $T = 1/40$; (ii) a 6-line exact quadratic self-bootstrapping $q$-bound $q + \frac{x(1/2-x)}{2} - 4Tx(1-x) \ge 0$ for all $x \in [3/8, 1/2]$; (iii) three sharp-on-$C_5$ neighborhood-in-$Y$ completions (`SH-Y1`–`SH-Y3`); and (iv) a $\rho$-coupled two-stage flag-algebra architecture certified by 7 exact rational certificates (751 KB gzipped) verified with zero floating-point arithmetic by an AST-audited pure-stdlib Python 3 verifier, paired with a Lean 4.31.0 formalization of all analytical bridges (zero `sorry`, standard axioms only).
