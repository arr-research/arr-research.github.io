import CnotHardnessV2

open CnotHardnessV2

-- Pillar 1: Real Finite Simple Graphs, Vertex Covers & Lemma 2 Reduction
#print axioms min_vertex_cover_le_pred
#print axioms lemma2_cover_lift_valid_and_even
#print axioms lemma2_clique_dominance_exact_tau
#print axioms lemma2_hamiltonian_path_in_cover

-- Pillar 2: Real F_2^d Linear Algebra, B_G^2 = I, 0-Cost Free SWAP & Clean-Ancilla Translation
#print axioms evalCNOTCircuit_reverse_inverse
#print axioms evalBG_involutive
#print axioms free_swap_zero_cost_elimination
#print axioms free_swap_clean_ancilla_to_xor_circuit

-- Pillar 3: Gate Deletion, Multi-Gate Deletion, Input Substitution & B_G -> F_G XOR Lift
#print axioms deleteGate_sound
#print axioms deleteManyGates
#print axioms substCircuit_sound
#print axioms bg_to_fg_xor_lower_bound

-- Pillar 4: Boyar-Matthews-Peralta / Pavlogiannis Lemma 3 Gate Elimination (D_XOR(F_G) = m + tau(G))
#print axioms graphEdgeCount_delVertex
#print axioms graphEdgeCount_mergeVertex
#print axioms lemma3_boyar_matthews_peralta_lower_bound
#print axioms lemma3_fg_xor_upper_bound
#print axioms lemma3_exact_dxor_fg

-- Pillar 5: Executable Lemma 4 Hamiltonian-Path CNOT Synthesis & End-to-End Theorem 5 Reduction
#print axioms lemma4_ham_path_cnot_synth
#print axioms lemma4_free_swap_ancilla_lower_bound
#print axioms theorem5_end_to_end_cnot_hardness
