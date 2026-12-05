# Breaking Sidorenko's 44-Year $3/5$ Barrier for $\pi(K_6^{(5)-}) = \pi(H_5^5)$ and Double Covering Designs $T_2(n, 6, 5)$

[![Verify Zero-Float & Lean 4](https://github.com/lluiseriksson/turan-k6minus-5uniform/actions/workflows/verify.yml/badge.svg)](https://github.com/lluiseriksson/turan-k6minus-5uniform/actions/workflows/verify.yml)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)

## Main Results

1. **Asymptotic Turán Density Breakthrough (44-Year Barrier):**
   $$\pi(K_6^{(5)-}) = \pi(H_5^5) \le \frac{57{,}040{,}003}{96{,}000{,}000} \approx 0.59416670 < \frac{3}{5} = 0.6000$$
   (strict improvement `-0.00583330` over Sidorenko 1982 Eq. 7, raising double covering design density $t_2(6, 5) \ge 38{,}959{,}997 / 96{,}000{,}000 \approx 0.40583330 > 2/5$).
2. **Independent Exact Recovery & Kernel-Verified Witness at $n = 8$:**
   $$\mathrm{ex}(8, H_5^5) = 36 \iff T_2(8, 6, 5) = C_2(8, 3, 2) = 20$$
   (recovering the classical covering-design determination independently via $E_8 \ge 37 \implies k_{14} \ge 7$ vs. exhaustive $\max k_{14} = 6$, plus an explicit Lean-kernel-verified 36-edge simple witness).
3. **Exact Two-Term Finite-$n$ Envelope (All $n \ge 8$):**
   $$\frac{\mathrm{ex}(n, H_5^5)}{\binom{n}{5}} \le \frac{57{,}040{,}003}{96{,}000{,}000} + \frac{1{,}351{,}487}{2{,}000{,}000\,(n-6)} + \frac{1{,}623{,}433}{12{,}000{,}000\,(n-7)}$$
   - Strictly beats Markström–Thomassen (2021, Cor. 3.9) $n^5/200$ for **all $n \ge 8$**.
   - Strictly beats iterated KNS (initialized from $\mathrm{ex}(8, H_5^5) = 36$) for **all $n \ge 24$**.
   - Strictly beats Sidorenko's finite-$n$ bound $\frac{3}{5} + \frac{2}{5(n-4)}$ for **all $n \ge 79$**.
   - Drops strictly below Sidorenko's asymptotic $3/5$ barrier for **all $n \ge 146$** (all 4 all-$n$ domination theorems formally proved in Lean 4.31.0).

## Verification

```bash
python verify/verify_zero_float.py
python verify/verify_cross_and_invariance.py
cd lean && lake build && lake exe turan-k6minus-5uniform
```

- `certs/cert_turan_h5_5.json`: 7,639-byte exact integer Cholesky certificate (`R0`, `R1`, `R67` + 36-edge $n = 8$ witness; zero floats, $(3,5)$ block identically zero).
- `verify/verify_zero_float.py` & `verify/verify_cross_and_invariance.py`: Dual independent, AST-audited, strict-stdlib-only, zero-float Python verifiers.
- `lean/`: Zero-dependency Lean 4.31.0 formalization (`0 sorry`, `0 admit`, `0 native_decide`, standard axioms only).

## License

MIT License (code and certificates); CC-BY-4.0 (manuscript).
