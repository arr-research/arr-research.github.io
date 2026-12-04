# ARR-2026-2HD72ANWDN8ZQRZN — Six-Crown Certified Full-$Q_5$ Flag-Algebra Bounds & Hamming-Code Blowup Lower Bounds for All Six Remaining Open $d \in \{3, 4\}$ Hypercube Statistics Constants

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR Record:** `ARR-2026-2HD72ANWDN8ZQRZN` (`v1`)
- **Code & Certificate Repository (MIT):** https://github.com/lluiseriksson/hypercube-statistics-q5 (tag `v1.0.0`, commit `4c9c089`, CI GREEN `#47298804589`)

## Headline Certified Results

1. **$(3,3)$:** $\lambda(3,3) \le \frac{8{,}422{,}139}{12{,}500{,}000} = 0.67377112 < \frac{27}{40}$ (`59.56%` gap closed vs `0.6842325`, sharp $n \ge 2{,}518$).
2. **$(4,1)$:** $\lambda(4,1) \le \frac{29{,}977{,}303}{50{,}000{,}000} = 0.59954606 < \frac{3}{5}$ (vs `0.6025329`, sharp $n \ge 3{,}013$).
3. **$(4,3)$:** $\lambda(4,3) \le \frac{63{,}133{,}623}{100{,}000{,}000} = 0.63133623 < \frac{16}{25}$ (`+0.04993` vs `0.6812635`, sharp $n \ge 285$) + new $(15,11)$-Hamming lower bound $\frac{448}{1{,}125} \approx 0.39822$.
4. **$(4,5)$:** $\lambda(4,5) \le \frac{6{,}893{,}013}{10{,}000{,}000} = 0.68930130 < \frac{69}{100}$ (`47.33%` gap closed vs `0.7096421`, sharp $n \ge 1{,}140$).
5. **$(4,6)$:** $\lambda(4,6) \le \frac{85{,}089{,}103}{100{,}000{,}000} = 0.85089103 < \frac{851}{1000}$ (vs `0.8540599`, sharp $n \ge 12{,}983$) + new 3-coset $(7,4)$-Hamming lower bound $\frac{264}{343} \approx 0.76968$.
6. **$(4,7)$:** $\lambda(4,7) \le \frac{17{,}811{,}523}{25{,}000{,}000} = 0.71246092 < \frac{143}{200}$ (`+0.01458` vs `0.7270395`, sharp $n \ge 1{,}728$).

## Verification

- Two completely independently implemented, strict-import-whitelisted, zero-float pure-stdlib Python verifiers (`23.63 s` + `13.31 s`, CI GREEN `#47298804589`): `66` $Q_4$ blocks, `98` $Q_3 \to Q_4$ blocks, `584,382` Case-1 reps, `2,986` Case-2 tuples, Burnside $Q_2/Q_3/Q_4$, all lower bounds, exact $Q_6$ identity, `120/120` $\Aut(Q_5)$ invariance, `1,200/1,200` Case-2 intermediate bounds.
- Lean 4.31.0 formalization (`46` theorems, `0 sorry`, `0 admit`, `0 native_decide`, standard axioms only, CI GREEN `#47298804589`).
