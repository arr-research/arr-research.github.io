/-
  AuditAxioms.lean
  Executable Lean 4.36.0 kernel axiom audit for SignedSimplicialBrouwer.lean.
  Note: `#print axioms` is Lean 4's executable kernel command (NOT a comment).
  Run with:
    lean -DwarningAsError=true -o lean/SignedSimplicialBrouwer.olean lean/SignedSimplicialBrouwer.lean
    LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
  Audits all 18 theorem declarations for 0 sorryAx, 0 Lean.ofReduceBool,
  and 0 Lean.trustCompiler.
-/

import SignedSimplicialBrouwer

#print axioms SignedSimplicialBrouwer.cone_brouwer_excess_formula
#print axioms SignedSimplicialBrouwer.cone_brouwer_k2
#print axioms SignedSimplicialBrouwer.linearity_binom_ineq
#print axioms SignedSimplicialBrouwer.intersecting_cs_square_completion
#print axioms SignedSimplicialBrouwer.tetrahedron_cs_radicand
#print axioms SignedSimplicialBrouwer.tetrahedron_k2_trichotomy
#print axioms SignedSimplicialBrouwer.three_part_seidel_trace
#print axioms SignedSimplicialBrouwer.three_part_seidel_beats_cone
#print axioms SignedSimplicialBrouwer.u4_blowup_trace
#print axioms SignedSimplicialBrouwer.three_tier_slope_hierarchy
#print axioms SignedSimplicialBrouwer.bush_hadamard_mult_and_trace
#print axioms SignedSimplicialBrouwer.bush_hadamard_excess
#print axioms SignedSimplicialBrouwer.bush_hadamard_vs_cone_margin
#print axioms SignedSimplicialBrouwer.bush_d1_threshold
#print axioms SignedSimplicialBrouwer.fano_k2_cubic_lower_cert
#print axioms SignedSimplicialBrouwer.fano_k3_beats_cone_strictly
#print axioms SignedSimplicialBrouwer.fano_k3_trace
#print axioms SignedSimplicialBrouwer.pg2_signless_k1_saturation
