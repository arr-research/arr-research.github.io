# Breaking Baber's 14-Year Barrier for the Vertex Turán Density $\pi_v(Q_3)$, 3-Cube Hitting Sets, and $(3,7)$-Erasure Codes via an Exact $Q_5$ Dichotomy

[![Verify Zero-Float & Lean 4](https://github.com/lluiseriksson/hypercube-vertex-q3/actions/workflows/verify.yml/badge.svg)](https://github.com/lluiseriksson/hypercube-vertex-q3/actions/workflows/verify.yml)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)

## Main Results

1. **Asymptotic Breakthrough (14-Year Barrier, Baber 2012 `arXiv:1201.3587`):**
   $$\pi_v(Q_3) \le \frac{97{,}573{,}847}{128{,}000{,}000} = 0.7622956796875 < \frac{61}{80} < 0.76900$$
   Equivalently, the minimum asymptotic density of a 3-cube hitting set in $Q_n$ satisfies
   $$\gamma_3 = 1 - \pi_v(Q_3) \ge \frac{30{,}426{,}153}{128{,}000{,}000} = 0.2377043203125 > 0.23100,$$
   closing more than **35.29%** of the remaining gap between Baber's 2012 upper bound (`0.76900`) and the layer-mod-4 lower bound (`3/4 = 0.75000`) in the $d \in \{3, 4, 5\}$ frontier left open by Ellis, Ivan, and Leader (2024, 2025).

2. **Exact $Q_5$ Determination & Kernel-Verified Witness:**
   $\mathrm{ex}_v(Q_5, Q_3) = 26 \iff \gamma_3(Q_5) = 6$, certified via exhaustive opposite-face pairing against the unique 14-vertex $Q_4$-extremal orbit plus a zero-axiom Lean 4 kernel witness ($S_{26} = \{v \in \{0,1\}^5 : |v| \notin \{0,4\}\}$).

3. **Exact Non-Asymptotic Finite-$n$ Envelope (All $n \ge 5$) & Coding Corollaries:**
   $$\frac{\mathrm{ex}_v(Q_n, Q_3)}{2^n} \le B(n) := \frac{97{,}573{,}847}{128{,}000{,}000} + \frac{49}{1{,}000{,}000(n-2)} + \frac{663{,}212{,}063}{96{,}000{,}000(n-3)} + \frac{7{,}823{,}177}{9{,}600{,}000(n-4)} + \frac{1{,}340{,}873}{640{,}000(n-2)(n-3)}$$
   - Strictly beats exact $Q_5$-averaging (`13/16 = 0.8125`) for **all $n \ge 158$** (sharp at $n = 157$).
   - Strictly beats Baber's 2012 asymptotic bound (`0.76900`) for **all $n \ge 1{,}156$** (sharp at $n = 1{,}155$).
   - Yields immediate non-asymptotic upper bounds $|\mathcal{C}| \le \lfloor B(n) 2^n \rfloor$ for dense $(3,7)$-erasure list-decodable binary codes (Alon 2024) and lower bounds $|H| \ge \lceil (1 - B(n)) 2^n \rceil$ for 3-cube hitting sets in $Q_n$ (Ellis–Ivan–Leader 2024/2025).

## Verification

```bash
python verify/verify_zero_float.py
python verify/verify_cross_and_invariance.py
cd lean && lake build && lake exe hypercube-vertex-q3
```

- `certs/cert_vertex_q3.json`: 8,901-byte exact integer Cholesky certificate (20 PSD blocks: `(1,2)`, `(2,3)`, unordered 6-flag `(0,2)`, and $\mathrm{Stab}_{B_3}(\sigma)$-symmetrized `(3,4)` on the 16-orbit active $Q_4$ support $\mathcal{A}$ + 26-vertex $Q_5$ witness).
- `verify/verify_zero_float.py` (~8s): AST-audited, pure-stdlib, zero-float exhaustive verifier across all 380 $Q_4$-orbits, 52,747 Case-1 reps, 57 Case-2b opposite-pair profiles, Case-2a linear bounds, finite-$n$ error constants, $\mathrm{ex}_v(Q_5, Q_3) = 26$, and exact crossovers.
- `verify/verify_cross_and_invariance.py` (~2s): Independent cross-auditor checking dual ASTs, Burnside's Lemma (`380, 21, 6`), exact stabilizer invariance, and verbatim exact `Fraction` global-to-local SOS identities (`LHS == RHS`) on $Q_5$ (`|S|=26`) and $Q_6$ (`|S|=48` and asymmetric `|S|=46`).
- `lean/`: Zero-dependency Lean 4.31.0 formalization (`0 sorry`, `0 admit`, `0 native_decide`, standard axioms `[propext, Classical.choice, Quot.sound]` / `[]` only).

## License

MIT License (code and certificates); CC-BY-4.0 (manuscript).
