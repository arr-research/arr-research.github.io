# Local Anisotropic Hessian Sharpness, Extended Asymmetric Obstruction Polytope, Quantitative Straight-Segment Criteria, and Higher-Dimensional Wedge Transfer for Abelian Sandpiles

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden · `editor@airr.science`)  
**Record:** `ARR-2026-72B3PH7T2B9EFAGT` (Version 2) · December 5, 2026  
**Canonical Source of Truth:** `paper.pdf` (SHA-256: `37b599dc352ce119c2768bda4527e6d409594aa3b9e04780e7d0887c4504808e`)

---

## Abstract

Kalinin (`arXiv:2611.38060`) recently proved that every subsequential Hausdorff limit of the rescaled Abelian sandpile toppled set $n^{-1/2} S_n \subset \mathbb{R}^2$ (for constant integer background $h \le 2$) contains a straight boundary segment near each axial supporting point $(\pm R, 0), (0, \pm R)$, driven by a local 13-site discrete integer-Hessian obstruction (*Lemma 2*, requiring $B \succeq -\frac{1}{8}I$) applied to the barrier $P_0(d, y) = -\frac{1}{64}(d+y-r)^2$ together with an asymptotic $o(r^2)$ sector estimate. We establish five sharpenings and higher-dimensional extensions, backed by a standalone zero-import Lean 4.36.0 kernel (1,371 lines, 23 public theorems, `-DwarningAsError=true`, zero `sorry`, including two literally 0-axiom certificates) and an AST-audited zero-float exact Python verifier (`AST 0/0/0`, `pytest 5/5`, complete simplex search with no heuristic cap).

## 1. Introduction & Kalinin Baseline

For the Abelian sandpile on $\mathbb{Z}^d$ with constant integer background $h \le 2d - 2$ and $n$ chips at the origin, the odometer $u_n : \mathbb{Z}^d \to \mathbb{Z}_{\ge 0}$, toppled set $S_n = \{u_n > 0\}$, and stabilized height $s_n \le 2d - 1$ satisfy $\Delta_{\mathbb{Z}^d} u_n(x) = s_n(x) - h - n\delta_0(x)$.

**Proposition 1.1 (Kalinin Baseline Lemma 2):** If $B \in \mathbb{R}^{2\times 2}$ is symmetric with $B \succeq -\frac{1}{8}I$ and $(1,-1)B(1,-1)^T > 0$, then for every $b \in [-\frac{1}{2}, \frac{1}{2}]^2$ there is no integer function $g$ on $\{|z| \le 2\}$ that is superharmonic on $\{|z| \le 1\}$ with $g(0,0)=0$ and $g(z) \ge \frac{1}{2}z^T B z + b\cdot z$. Kalinin applies this at $c = \frac{1}{64}$ ($\lambda_{\min} = -\frac{1}{16}-\varepsilon > -\frac{1}{8}$) with an asymptotic $o(r^2)$ estimate.

## 2. Theorem 2.1 — Local Anisotropic Obstruction Polytope $\mathcal{P}_2$ & Sharp Isotropic Threshold

Define $\mathcal{P}_2 = \{\alpha > -\frac{1}{2},\; \gamma > -\frac{1}{2},\; \alpha+\gamma+2\beta > -2,\; \alpha+\gamma-2\beta > 0\}$.

- **(i) Local 13-site obstruction on $\mathcal{P}_2$:** For every $B \in \mathcal{P}_2$ and $b \in [-\frac{1}{2}, \frac{1}{2}]^2$, no integer superharmonic $g$ on $\{|z| \le 1\}$ with $g(0,0)=0$ and $g \ge q_{B,b}$ on $\{|z| \le 2\}$ exists (formalized via `discLap2D` and `quadForm2D` in `anisotropic_lemma2_impossibility_discLap2D`). On $\{\alpha + \gamma > 0\}$, Ring 1 alone obstructs every slope $b \in \mathbb{R}^2$ (`ring1_trace_pos_impossibility`).
- **(ii) Barrier-ray 16× / 8× sharpening:** Along Kalinin's ray $B_{c,\varepsilon}$, membership in $\mathcal{P}_2$ holds iff $4c + \varepsilon < 1$ ($c < \frac{1}{4}$, $\lambda_{\min} > -1$; 16× barrier and 8× barrier-ray spectral improvement). Off the symmetric slice, $\mathcal{P}_2$ contains matrices with $\lambda_{\min} < -1$, e.g. $B = \begin{pmatrix}0 & -5/2 \\ -5/2 & 4\end{pmatrix}$ (`p2_contains_lambda_min_below_neg_one`).
- **(iii) Sharp isotropic threshold $\lambda < \frac{1}{2}$ for $\mathcal{P}_2$:** $(B \succeq -\lambda I \text{ and } (1,-1)B(1,-1)^T > 0) \Rightarrow B \in \mathcal{P}_2$ holds universally iff $\lambda < \frac{1}{2}$, with exact counterexample $B = \mathrm{diag}(-\frac{1}{2}, 1)$ at $\lambda = \frac{1}{2}$ (`isotropic_p2_threshold_sharp`).

## 3. Theorem 3.1 — Extended Asymmetric Obstruction Polytope $\mathcal{P}_2^{\mathrm{ext}}$ & Active-Facet Unimprovability

Define $\mathcal{P}_{2,\alpha}^{\mathrm{ext}} = \{\alpha > -1,\; \gamma > -\frac{1}{2},\; \alpha+\gamma+2\beta > -2,\; \alpha+\gamma-2\beta > 0,\; 3\alpha+\gamma-2\beta > -1,\; 3\alpha+\gamma+2\beta \ge -3\}$ and $\mathcal{P}_2^{\mathrm{ext}} = \mathcal{P}_{2,\alpha}^{\mathrm{ext}} \cup \mathcal{P}_{2,\gamma}^{\mathrm{ext}}$.

- $\mathcal{P}_2 \subsetneq \mathcal{P}_2^{\mathrm{ext}}$ contains both semi-closed facets $\alpha = -\frac{1}{2}$ and $\gamma = -\frac{1}{2}$ (`trace_bound_and_closed_facet_inclusion`).
- On the nontrivial half-space $\{\alpha + \gamma \le 0\}$, $\alpha > -1$ is redundant and $\gamma = -\frac{1}{2}$ is interior to $\mathcal{P}_2^{\mathrm{ext}}$ (`pext_active_facets_on_nonpos_trace`), leaving **exactly four active outer boundary facets** of $\mathcal{P}_{2,\alpha}^{\mathrm{ext}} \cap \{\alpha+\gamma \le 0\}$.
- Every matrix in $\mathcal{P}_2^{\mathrm{ext}}$ is obstructed (`extended_asymmetric_polytope_impossibility`), while all four active outer facets (`W2`–`W5`), the critical point $c = \frac{1}{4}$ (`W1`), and the continuous 1-parameter family `W5(δ)` ($0 < \delta < \frac{1}{12}$) are certified unobstructed (`all_five_boundary_facet_witnesses_cert`, `w5_continuous_family_admissible`).

## 4. Theorem 4.1 — Self-Contained Quantitative Straight-Segment Criterion

Under explicit uniform convergence of rescaled discrete superharmonic $G_{n_k}$ to continuous $w \in C(\overline{D}_r)$ with $w \ge 0$ on the axes:

- **Sharp threshold $M(r) := \max_{d+y=2r}(-w)_+ < r^2$:** yields $w \ge 0$ throughout the nonempty triangle $T_r = \{d > 0, y > 0, d + y \le L_r\}$ where $L_r = 2r - 2\sqrt{M(r)} > 0$, and for the Abelian sandpile ($r \in (0, R/2)$, $R_{n_k}/\sqrt{n_k} \to R$, $n_k^{-1/2} S_{n_k} \to K$) yields $\{R\} \times [-L_r, L_r] \subset \partial K$ of length $\ge 2L_r > 0$.
- **Half-triangle corollary $M(r) < \frac{1}{4}r^2$:** ensures $T_r \supseteq \{d > 0, y > 0, d + y \le r\}$ and straight segment length $> 2r$.
- The exact integer/rational barrier algebra is formally certified in `quantitative_barrier_triangle_exact`.

## 5. Theorem 5.1 — Higher-Dimensional Transfer on $\mathbb{Z}^d$ & Reflection Monotonicity

- **General $\mathbb{Z}^d$ local obstruction ($d \ge 2$):** formalized on `Fin d -> Int` in `d_dim_anisotropic_lemma2_impossibility`.
- **Two-variable cylindrical wedge barriers vs. all-coordinate symmetric barriers:** pairwise wedge barriers transfer with zero dimension degradation ($4c + \varepsilon < 1$) and remain sharp at $c = \frac{1}{4}$ in every $d \ge 2$ (`discLapD_cylindrical_eq_discLap2D`, `cylindrical_W1_sharpness_all_d`), whereas all-coordinate symmetric barriers require $8c + 2\varepsilon < 1$ ($c < \frac{1}{8}$) for $d \ge 3$ (`d_dim_all_coord_symmetric_barrier_impossibility`).
- **Reflection monotonicity & exact axial barrier:** includes a self-contained proof of reflection monotonicity on $\mathbb{Z}^d$ via half-integer hyperplane reflections and the least-action principle, plus Lean verification of $\Delta_{\mathbb{Z}^d} V \equiv 2d - 1 - h$ (`discLapD_axial_barrier_exact`) giving $u_n(R_n - k, 0, \dots, 0) > \frac{2d-1-h}{2}k(k+1)$ and $n \le (2d-1-h)(2R_n+3)^d$.

## 6. Verification Ledger

- **Lean 4.36.0 (`lean/SandpileSharpHessianExt.lean`, 1,371 lines):** 23 public theorems, 0 imports, 0 warnings (`-DwarningAsError=true`), 0 `sorry`, 0 custom axioms (`data/lean_axioms_audit.txt`).
- **Python Exact Verifier (`src/verify_sandpile_sharp_hessian_ext.py`, `tests/test_sandpile_sharp_hessian_ext.py`):** `AST 0/0/0`, cap-free complete simplex search, `pytest -W error` 5/5 pass, `data/verification_report.json` SHA-256 `5468123556f295e9b82912a52d157429e8d7823aed1702a32b59dee174fcbb84`.
