/-
  AuditAxioms.lean
  Executable Lean 4.36.0 kernel axiom audit for FermionicKyFanMultigraph.lean.
  Note: `#print axioms` is Lean 4's executable kernel command (NOT a comment);
  comments in Lean 4 begin with `--` or `/- ... -/`.
  Run with:
    lean -DwarningAsError=true -o lean/FermionicKyFanMultigraph.olean lean/FermionicKyFanMultigraph.lean
    LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
  Audits all 28 theorem declarations for 0 sorryAx, 0 Lean.ofReduceBool,
  and 0 Lean.trustCompiler.
-/

import FermionicKyFanMultigraph

#print axioms FermionicKyFanMultigraph.int_sq_nonneg
#print axioms FermionicKyFanMultigraph.int_sq_pos_of_pos
#print axioms FermionicKyFanMultigraph.fermionic_double_contact_count
#print axioms FermionicKyFanMultigraph.higher_r_forbids_pair_block
#print axioms FermionicKyFanMultigraph.complete_block_budget_exact
#print axioms FermionicKyFanMultigraph.thm3_case_B1_identity
#print axioms FermionicKyFanMultigraph.thm3_B1_endpoint_sq_diff
#print axioms FermionicKyFanMultigraph.thm3_B2_endpoint_t_factor
#print axioms FermionicKyFanMultigraph.thm3_A1_corner_factor
#print axioms FermionicKyFanMultigraph.thm3_A1_exact_decomp
#print axioms FermionicKyFanMultigraph.universal_poly_div
#print axioms FermionicKyFanMultigraph.universal_resultant_norm
#print axioms FermionicKyFanMultigraph.C_Q_fermionic
#print axioms FermionicKyFanMultigraph.fermionic_poly_div
#print axioms FermionicKyFanMultigraph.fermionic_resultant_norm
#print axioms FermionicKyFanMultigraph.fermionic_split_beats_quasi_all_a
#print axioms FermionicKyFanMultigraph.three_regime_threshold_factor
#print axioms FermionicKyFanMultigraph.regime1_r2
#print axioms FermionicKyFanMultigraph.regime2_a1_fails
#print axioms FermionicKyFanMultigraph.regime2_a2_holds
#print axioms FermionicKyFanMultigraph.regime3_a2_fails
#print axioms FermionicKyFanMultigraph.regime3_a3_holds
#print axioms FermionicKyFanMultigraph.cubic_sign_at_minus_half_r
#print axioms FermionicKyFanMultigraph.cubic_sign_at_core_Q
#print axioms FermionicKyFanMultigraph.lam_S_exceeds_core_Q
#print axioms FermionicKyFanMultigraph.isotropic_d3_witness_p_086
#print axioms FermionicKyFanMultigraph.fermionic_k39_exact_four
#print axioms FermionicKyFanMultigraph.r3_k51_exact_nine_halves
