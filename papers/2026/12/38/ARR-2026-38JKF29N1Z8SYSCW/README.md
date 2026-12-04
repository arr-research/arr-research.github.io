# ARR-2026-38JKF29N1Z8SYSCW — Finite-Dimensional Quantum Sub-Riemannian Curvature Collapse to -infinity, the Sharp Dimensional Phase Transition (d = 2, 3, 4, >= 5) of Non-Commutative Entropic Ricci Curvature, and Non-Commutative Berger-Sphere Sum-of-Squares Recovery

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Canonical PDF:** `paper.pdf` (298499 bytes, SHA-256 `8699eac2d46fe7b762a3c3be0a989943afcaee8a6860f918684ba8882acdb49a`)
- **Companion MIT Repository:** https://github.com/lluiseriksson/quantum-subriemannian-ricci-collapse (`v1.0.2`, commit `740198e4066e5d0c1a311bfb1c1610b9436ed197`)
- **Verification:**
  1. `lean -DwarningAsError=true -o QuantumSubRiemannianCollapse.olean lean/QuantumSubRiemannianCollapse.lean && LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean` (21 audited theorems, 0 `sorry`, standard axioms only)
  2. `python python/verify_zero_float.py` (AST zero-float audit + 5/5 symbolic suites)
  3. `python python/verify_cm_direct_m2.py` (unitary `[U_s, X]` gradient-flow audit + 80-digit `mpmath` Daleckii-Krein Carlen-Maas Hessian on $M_4\otimes M_2$, $M_3\otimes M_2$, $M_5\otimes M_2$)
