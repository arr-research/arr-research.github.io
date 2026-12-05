import GridNoGoV2

open GridNoGoV2

-- Pillar 1: SimpleGraph NoGo Rules, Liberties, Symmetries & Disjoint Union (6 theorems)
#print axioms emptyBoard_isLegal
#print axioms fullBoard_never_legal
#print axioms legalMove_decreases_emptyCount
#print axioms legalMove_color_symmetry
#print axioms legalMove_iso_equivariance
#print axioms disjointUnion_legality_factorization

-- Pillar 2: Normal & Misere Semantics & Infinite-Family Mirror-Pairing Theorem (5 theorems)
#print axioms outcome_fuel_invariance
#print axioms normal_terminal_loses_and_misere_terminal_wins
#print axioms outcome_color_symmetry
#print axioms mirror_pairing_second_player_wins_normal
#print axioms normal_vs_misere_exact_separation_p2

-- Pillar 3: Repaired Checkerboard Reserve, Necessity Cex, Linear Margin & B2CL (5 theorems)
#print axioms checkerboard_reserve_no_exterior_liberty_cap
#print axioms checkerboard_reserve_exterior_liberty_counterexample
#print axioms coins_lava_exact_linear_margin
#print axioms coins_lava_strict_linearity
#print axioms b2cl_and_or_gate_characterization

-- Pillar 4: Kernel-Certified Concrete Normal & Misere Outcomes (All 4 Polarities)
#print axioms p3_normal_and_misere_exact
#print axioms k3_normal_and_misere_exact
#print axioms p4_normal_and_misere_exact
#print axioms c4_normal_and_misere_exact
