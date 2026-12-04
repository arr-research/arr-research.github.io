import CartierLaurentV2

open CartierLaurentV2

-- Pillar 1: Arbitrary Prime Field F_p, Binomial Divisibility, Freshman's Dream, Fermat & Field Inverse
#print axioms isPrime_divisors
#print axioms isPrime_of_dvd_all
#print axioms prime_dvd_binom
#print axioms fp_freshman_dream
#print axioms fp_fermat_little
#print axioms fp_mul_inv_eq_one

-- Pillar 2: Formal Laurent Polynomial Ring F_p[t, t⁻¹], Frobenius f^p, Leibniz Derivative & Residue
#print axioms lMul_comm
#print axioms lMul_add
#print axioms lMul_assoc
#print axioms lPow_prime_eq_lFrob
#print axioms lDeriv_leibniz
#print axioms lDeriv_ker_iff_frob
#print axioms lRes_deriv_eq_zero

-- Pillar 3: Characteristic-p Cartier Operator C_p, Exact Sequence, Pole Contraction & Stabilization
#print axioms lCartier_linear
#print axioms lCartier_projection
#print axioms lCartier_deriv_eq_zero
#print axioms lCartier_ker_iff_im_deriv
#print axioms lCartier_surjective
#print axioms lCartierIter_res_invariant
#print axioms lCartier_pole_contraction
#print axioms lCartierIter_simple_pole_stabilization
#print axioms lCartier_fixed_point_simple_pole

-- Pillar 4: Arbitrary-Dimension d x d F_p Matrices, Cartier Matrix Projection & Residue-Pin Eigenvectors
#print axioms lCartier_matVec_projection
#print axioms residue_pin_eigenvector_invariance
#print axioms laurent_pole_cancellation_leading_pin

-- Pillar 5: Tight Super-Polynomial Crossover Inequality
#print axioms superpoly_crossover_exact
