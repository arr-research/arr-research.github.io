# Hypercube Vertex Turán Density $\pi_v(Q_4) < 17/20$ and $4$-Cube Hitting Sets $\gamma_4 > 3/20$

[![Verify Lean 4 + Zero-Float Python](https://github.com/lluiseriksson/hypercube-vertex-q4/actions/workflows/verify.yml/badge.svg)](https://github.com/lluiseriksson/hypercube-vertex-q4/actions/workflows/verify.yml)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** MIT

## Main Result

We establish the first flag-algebra lower bound on the $4$-cube hitting-set density $\gamma_4 = 1 - \pi_v(Q_4)$ and prove the exact rational theorem:

$$\pi_v(Q_4) \;\le\; \frac{2{,}175{,}888{,}163}{2{,}560{,}000{,}000} \;=\; 0.849956313671875 \;<\; \frac{17}{20} \;=\; 0.85,$$

$$\gamma_4 \;=\; 1 - \pi_v(Q_4) \;\ge\; \frac{384{,}111{,}837}{2{,}560{,}000{,}000} \;=\; 0.150043686328125 \;>\; \frac{3}{20} \;=\; 0.15.$$

### Key Corollaries
1. **Ellis–Ivan–Leader (2024, 2025) $d \in \{3,4,5\}$ Frontier:** Closes $> 40.88\%$ of the remaining gap from Rahil Baber's (2012) $\frac{1}{2}\gamma_3$ projection ($0.1155$) to the layer-mod-5 upper bound $1/5$ (and $> 33.39\%$ beyond even the unproved $1/8$ projection barrier from $\gamma_3 = 1/4$), and raises $\gamma_5 \ge \frac{1}{2}\gamma_4 > 3/40 = 0.075$.
2. **Alon–Krech–Szabó (2007) Multi-Dimensional Cascade:** $\gamma_d \ge 2^{4-d}\gamma_4$ strictly improves $\log_2(d+2)/2^{d+2}$ across all **771 consecutive dimensions $4 \le d \le 774$** (certified in Lean 4 via $(d+2)^5 < 2^{48}$).
3. **Nagy–Patkós (2026) Boolean-Lattice Chain Covers:** $\liminf_{n\to\infty} N(n, n-5)/n! \ge 384{,}111{,}837/2{,}560{,}000{,}000 > 3/20$.
4. **Alon (2024) $(4,15)$-Erasure List-Decodable Binary Codes & Non-Asymptotic Envelope:** Explicit all-$n$ envelope $B_4(n)$ strictly dominating $15/16$ ($Q_5$ avg., $n \ge 40$), $29/32$ ($Q_6$ avg., $n \ge 59$), $0.8845$ (Baber proj., $n \ge 94$), $7/8$ ($n \ge 128$), and $17/20$ ($n \ge 70{,}939$).

## Independent Verification (~1 second)

```bash
# Primary AST-audited, zero-float pure-stdlib verifier (6/6 checks, ~1s)
python verify/verify_zero_float.py

# Secondary Burnside, Stab-invariance & verbatim Fraction LHS==RHS verifier (5/5 checks, <1s)
python verify/verify_cross_and_invariance.py

# Zero-dependency Lean 4.31.0 formalization (0 sorry, standard axioms only)
cd lean && lake build && lake exe hypercube-vertex-q4
```
