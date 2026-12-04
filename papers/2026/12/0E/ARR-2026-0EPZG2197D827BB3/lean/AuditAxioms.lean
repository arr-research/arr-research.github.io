/-
  AuditAxioms.lean
  Executable Lean 4.36.0 kernel axiom audit for KloostermanWignerMagic.lean.
  Note: `#print axioms` is Lean 4's executable kernel command (NOT a comment);
  comments in Lean 4 begin with `--` or `/- ... -/`.
  Run with:
    lean -DwarningAsError=true -o lean/KloostermanWignerMagic.olean lean/KloostermanWignerMagic.lean
    LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
  Audits all 21 theorem declarations for 0 sorryAx, 0 Lean.ofReduceBool,
  and 0 Lean.trustCompiler.
-/

import KloostermanWignerMagic

#print axioms KloostermanWignerMagic.int_sq_nonneg
#print axioms KloostermanWignerMagic.character_parseval_sum
#print axioms KloostermanWignerMagic.parseval_sum_pos
#print axioms KloostermanWignerMagic.phase_space_partition
#print axioms KloostermanWignerMagic.kloosterman_wigner_sum_one
#print axioms KloostermanWignerMagic.salie_fourth_moment_pos
#print axioms KloostermanWignerMagic.sato_tate_beats_haar_rational
#print axioms KloostermanWignerMagic.holder_vs_weil_denom_diff
#print axioms KloostermanWignerMagic.k_wigner_cs_discriminant
#print axioms KloostermanWignerMagic.k_wigner_cs_square_completion
#print axioms KloostermanWignerMagic.k_wigner_universal_ceiling_square
#print axioms KloostermanWignerMagic.qutrit_k1_cs_saturation
#print axioms KloostermanWignerMagic.qutrit_k3_cubic_shift
#print axioms KloostermanWignerMagic.qutrit_k5_cubic_factor
#print axioms KloostermanWignerMagic.blocking_set_complement_size
#print axioms KloostermanWignerMagic.two_axes_multiplicity_sum
#print axioms KloostermanWignerMagic.two_axes_trace_exact
#print axioms KloostermanWignerMagic.sidon_fourth_moment_count
#print axioms KloostermanWignerMagic.depolarizing_threshold_identity
#print axioms KloostermanWignerMagic.weil_below_origin_for_p_ge_7
#print axioms KloostermanWignerMagic.weil_origin_boundary_p3_p7
