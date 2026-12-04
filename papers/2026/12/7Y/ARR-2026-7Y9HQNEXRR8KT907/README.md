# ARR-2026-7Y9HQNEXRR8KT907 — Certified Full-$Q_5$ Flag-Algebra Bound for $d = 5$ ($\pi_v(Q_5) < 23/25$, $\gamma_5 > 2/25$)

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR Record:** `ARR-2026-7Y9HQNEXRR8KT907` (`v1`)
- **Code & Certificate Repository (MIT):** https://github.com/lluiseriksson/hypercube-vertex-q5-q5 (tag `v1.0.0`, commit `4388800`)
- **Certificate SHA-256 (`certs/cert_q5_vertex_q5.json`, 38,803 bytes):** `ac3e345365df910bf18b94c36e178534e604a2c9c2342a2e87c33bbb55385966`

## Headline Certified Results

- $\lim_{n\to\infty}\pi_v(Q_n, Q_5) \le \frac{183{,}907{,}429}{200{,}000{,}000} = 0.919537145 < \frac{23}{25}$
- $\gamma_5 = \lim_{n\to\infty}\operatorname{CAN}(n-5, n, 2)/2^n \ge \frac{16{,}092{,}571}{200{,}000{,}000} = 0.080462855 > \frac{2}{25}$
- Explicit finite-$n$ lower bound valid for every $n \ge 5$, strictly exceeding $1/32$ ($n \ge 470$), $7/128$ ($n \ge 894$), $33/512$ ($n \ge 1{,}437$), $1/14$ ($n \ge 2{,}544$), $1/13$ ($n \ge 6{,}487$), and $2/25$ ($n \ge 49{,}586$).
- Dual AST-audited zero-float pure-stdlib Python verification (`16.0 s` local, `12 s` Ubuntu CI `#47251867459`) + Lean 4.31.0 formalization (`22` theorems, `0 sorry`, standard axioms only).
