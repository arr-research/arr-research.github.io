# Breaking the 4/5 Barrier for Punctured 4-Cubes (`Q_4 \ v`)

Exact rational flag-algebra certificate, dual independent AST-audited zero-float Python verifiers, and zero-dependency Lean 4.31.0 formalization for:

$$\frac{3}{4} \;\le\; \pi_v(Q_4 \setminus v) \;\le\; \frac{1{,}010{,}040{,}779}{1{,}280{,}000{,}000} = 0.78909435859375 \;<\; \frac{79}{100} \;<\; \frac{4}{5} \;\le\; \pi_v(Q_4)$$

equivalently for the 2-hitting constant $\gamma_4^{(2)} = 1 - \pi_v(Q_4 \setminus v)$:

$$\gamma_4 \;\le\; \frac{1}{5} \;<\; \frac{21}{100} \;<\; \frac{269{,}959{,}221}{1{,}280{,}000{,}000} = 0.21090564140625 \;\le\; \gamma_4^{(2)} \;\le\; \frac{1}{4}$$

and the explicit all-$n$ finite-dimension envelope $B_4^-(n)$ ($n \ge 5$) with sharp crossovers:
- $B_4^-(n) < 7/8$ for all $n \ge 78$ (sharp at $n = 77$),
- $B_4^-(n) < 4/5$ for all $n \ge 592$ (sharp at $n = 591$),
- $B_4^-(n) < 79/100$ for all $n \ge 7086$ (sharp at $n = 7085$).

## Quick Verification

```bash
# 1. Primary AST-audited zero-float exhaustive verifier (~0.9 s, Python 3.12 stdlib only)
python3 verify/verify_zero_float.py

# 2. Independent cross-verifier & verbatim Fraction global-to-local SOS identity audit (~0.4 s)
python3 verify/verify_cross_and_invariance.py

# 3. Zero-dependency Lean 4.31.0 formalization (~1.1 s, 0 sorry, 0 native_decide, standard axioms only)
cd lean && lake build && lake exe punctured-q4-vertex
```

## Verification Scope

- **`verify/verify_zero_float.py`** (6/6 checks): Self-AST audit (zero `float`/`complex`, zero `/`, stdlib only), recursive JSON int guard, from-scratch $B_4$/$B_3$/$B_2$ orbit enumeration ($400$ $(Q_4 \setminus v)$-free $Q_4$ orbits, $65{,}519$ masks), exact integer Gram matrices $L L^\top$, Case-2a, exhaustive Case-2b ($81$ profiles), exhaustive Case-1 ($506$ adjacent-pair orbits, $126{,}018$ valid $Q_5$ reps), and exact sharp finite-$n$ constants.
- **`verify/verify_cross_and_invariance.py`** (5/5 checks): Independent Burnside counts, mod-$4$ layer witness on $Q_4 \dots Q_7$, $\mathrm{Stab}_{B_3}$-equivariance on all $8$ $Q_{34}$ blocks and zero support on all $384$ non-active $Q_4$ orbits, independent Case-2a and Case-2b ($81$ profiles) re-verification, and verbatim exact `Fraction` global-to-local SOS identity `LHS == RHS` (`diff == 0`) on $Q_5$, $Q_5^{\text{asym}}$, $Q_6$, and $Q_6^{\text{asym}}$.
- **`lean/PuncturedQ4/DualityAndBounds.lean`**: Zero-dependency Lean 4.31.0 formal proof of exact $65{,}519$ count, all-$n$ mod-$4$ ($\ge 2$ hits, $\ge 3/4$ density) and mod-$5$ ($\ge 1$ hit, fails $2$-hitting at residue $0$) theorems, PSD-by-construction `dotInt_self_nonneg`, exact rational reductions, strict $4/5$ and $79/100$ separation, $21.81\%$ gap closure, and universal all-$n$ monotonicity + sharp crossovers for $B_4^-(n)$.

## Author & License

Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden. Released under the MIT License.
