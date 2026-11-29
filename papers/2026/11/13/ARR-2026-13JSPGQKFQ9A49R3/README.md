# ARR-2026-13JSPGQKFQ9A49R3 (v1)

**Title:** Exact Multilinear Birkhoff-Hopf Contraction, Sharp Z-Eigenvalue Pitchfork Thresholds, Collatz-Wielandt Duality, and Hypergraph Sinkhorn Scaling for Nonnegative Tensors  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (13 pages, SHA-256: `45011fefd742cc1a336db5ae0a9001341209bf30277bfaeee31985e1b539b24d`)  
**Verification Repository:** https://github.com/lluiseriksson/tensor-perron-frobenius-scaling (`v1.0.1`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.2 (Multilinear Birkhoff-Hopf & Z-Pitchfork):** 100 random tensors (300 map evaluations) had 0.0 violations of nonlinear and H-contraction bounds; Z-pitchfork separation matched R* to 1.78e-15 across m=3,4,5.
- **Theorem 3.1 (Collatz-Wielandt Contraction & Perturbation Stability):** 75 tensors had 0.0 violations across bracket contraction, Banach Hilbert certificates, and multiplicative spectral/eigenvector perturbation bounds.
- **Theorems 4.1 & 5.1 (Variational H-Radius, m-th-Root Sinkhorn Descent & 2-Marginal Floor):** 60 symmetric tensors matched variational H-radius to 7.11e-14, had 0.0 KL-descent or floor violations, matched local Sinkhorn Jacobian spectral radius to 1.79e-10, and attained -1/(m-1) on complete m-partite hypergraphs to 2.22e-16.
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_tensor_pf.py`.
