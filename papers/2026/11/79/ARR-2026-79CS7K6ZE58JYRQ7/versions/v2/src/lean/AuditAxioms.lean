import AlphaBetaContV2

open AlphaBetaContV2

-- Pillar 1: Type-safe NonEmpty GameTree, Minimax, Duality, Bounds (4 theorems)
#print axioms leafCount_pos
#print axioms minimax_bounds
#print axioms minimax_neg_duality
#print axioms minimax_swap_first_two

-- Pillar 2: Knuth-Moore 1975 Fail-Soft/Hard Soundness & Aspiration Search (4 theorems)
#print axioms knuth_moore_fail_soft_soundness
#print axioms knuth_moore_fail_hard_clamp
#print axioms abVal_full_window_exact
#print axioms aspiration_search_exact

-- Pillar 3: Genuine ReaderCont + callCC Monadic Continuation CPS Equivalence (4 theorems)
#print axioms cont_and_readerCont_monad_laws
#print axioms callCC_abort_law
#print axioms abCPS_eq_abVal
#print axioms abCPS_soundness_and_full_window

-- Pillar 4: Genuine Ply-by-Ply IsOptimalPlay, Extraction, & v1 Counterexample (3 theorems)
#print axioms isOptimalPlay_implies_followPath
#print axioms abPlay_sound_and_optimal
#print axioms v1_weak_cor2_counterexample

-- Pillar 5: Leaf-Count Bounds, Wikipedia 36->18 Cert, & Knuth-Moore Best/Worst Complexity (5 theorems)
#print axioms abCount_val_and_bounds
#print axioms wikipedia_36_leaf_kernel_certificate
#print axioms knuth_moore_critical_tree_exact_complexity
#print axioms worst_case_adversarial_tree_exact_complexity
#print axioms quadratic_best_vs_worst_separation
