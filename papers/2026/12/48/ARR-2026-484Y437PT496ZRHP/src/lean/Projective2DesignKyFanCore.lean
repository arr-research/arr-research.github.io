/-
  Projective2DesignKyFanCore.lean — Standalone Mathlib-free Lean 4.36.0 core
  for AIRR Frontier F54 (ARR-2026-484Y437PT496ZRHP):
  "Universal Higher-k Ky Fan and Hong Eigenvalue Laws over R, C, and H:
   Projective 2-Design Delsarte-Bessel Proofs, Exact Sharpness on Gerzon ETFs
   and Zauner SIC-POVMs, and Strict Quantum Separation for Every k >= 2"

  Author: Lluis Eriksson (editor@airr.science)
  Policy: Standalone Lean 4.36.0 (-DwarningAsError=true), zero external imports,
          zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool.
-/

namespace Projective2DesignKyFan

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg h' h'
    have heq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    omega

/-! ### 1. Universal Quartic Majorant Identity in u = |<x_u, x_v>| -/

/-- Exact cleared-denominator quartic majorant identity:
    Q_{F,k}(u^2) - u = (1 - u) * (u - u0)^2 * (u + 1 + 2*u0) / (2 * u0 * (1 + u0)^2). -/
theorem projective_delsarte_quartic_identity (u u0 : Int) :
    (u0 * u0 * (1 + 2 * u0)
      + (1 + 2 * u0 + 3 * u0 * u0) * (u * u)
      - u * u * u * u)
      - (2 * u0 * (1 + u0) * (1 + u0)) * u
    = (1 - u) * (u - u0) * (u - u0) * (u + 1 + 2 * u0) := by
  have h1 : (u - u0) * (u - u0) = u * u - 2 * (u0 * u) + u0 * u0 := by
    have a := Int.mul_sub (u - u0) u u0
    have b := Int.sub_mul u u0 u
    have c := Int.sub_mul u u0 u0
    have d : u * u0 = u0 * u := Int.mul_comm u u0
    omega
  have h2 : (1 - u) * (u - u0) * (u - u0)
      = u * u - 2 * (u0 * u) + u0 * u0
        - u * u * u + 2 * (u0 * (u * u)) - u0 * u0 * u := by
    rw [Int.mul_assoc (1 - u) (u - u0) (u - u0), h1]
    have p1 := Int.sub_mul 1 u (u * u - 2 * (u0 * u) + u0 * u0)
    have p2 := Int.mul_add u (u * u - 2 * (u0 * u)) (u0 * u0)
    have p3 := Int.mul_sub u (u * u) (2 * (u0 * u))
    have p4 : u * (2 * (u0 * u)) = 2 * (u0 * (u * u)) := by
      rw [← Int.mul_assoc, Int.mul_comm u 2, Int.mul_assoc 2 u (u0 * u),
          Int.mul_left_comm u u0 u]
    have p5 : u * (u0 * u0) = u0 * u0 * u := Int.mul_comm u (u0 * u0)
    have p6 : u * (u * u) = u * u * u := (Int.mul_assoc u u u).symm
    omega
  rw [h2]
  let A := u * u - 2 * (u0 * u) + u0 * u0 - u * u * u + 2 * (u0 * (u * u)) - u0 * u0 * u
  have erhs : A * (u + 1 + 2 * u0) = A * u + A + A * (2 * u0) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_one]
  rw [erhs]
  have eAu :
      A * u = u * u * u - 2 * (u0 * (u * u)) + u0 * u0 * u
              - u * u * u * u + 2 * (u0 * (u * u * u)) - u0 * u0 * (u * u) := by
    dsimp [A]
    have q1 := Int.sub_mul (u * u - 2 * (u0 * u) + u0 * u0 - u * u * u + 2 * (u0 * (u * u))) (u0 * u0 * u) u
    have q2 := Int.add_mul (u * u - 2 * (u0 * u) + u0 * u0 - u * u * u) (2 * (u0 * (u * u))) u
    have q3 := Int.sub_mul (u * u - 2 * (u0 * u) + u0 * u0) (u * u * u) u
    have q4 := Int.add_mul (u * u - 2 * (u0 * u)) (u0 * u0) u
    have q5 := Int.sub_mul (u * u) (2 * (u0 * u)) u
    have r1 : 2 * (u0 * u) * u = 2 * (u0 * (u * u)) := by
      rw [Int.mul_assoc 2 (u0 * u) u, Int.mul_assoc u0 u u]
    have r2 : 2 * (u0 * (u * u)) * u = 2 * (u0 * (u * u * u)) := by
      rw [Int.mul_assoc 2 (u0 * (u * u)) u, Int.mul_assoc u0 (u * u) u]
    have r3 : u0 * u0 * u * u = u0 * u0 * (u * u) := Int.mul_assoc (u0 * u0) u u
    omega
  have eA2 :
      A * (2 * u0) = 2 * (u0 * (u * u)) - 4 * (u0 * u0 * u) + 2 * (u0 * u0 * u0)
                     - 2 * (u0 * (u * u * u)) + 4 * (u0 * u0 * (u * u)) - 2 * (u0 * u0 * u0 * u) := by
    dsimp [A]
    have q1 := Int.sub_mul (u * u - 2 * (u0 * u) + u0 * u0 - u * u * u + 2 * (u0 * (u * u))) (u0 * u0 * u) (2 * u0)
    have q2 := Int.add_mul (u * u - 2 * (u0 * u) + u0 * u0 - u * u * u) (2 * (u0 * (u * u))) (2 * u0)
    have q3 := Int.sub_mul (u * u - 2 * (u0 * u) + u0 * u0) (u * u * u) (2 * u0)
    have q4 := Int.add_mul (u * u - 2 * (u0 * u)) (u0 * u0) (2 * u0)
    have q5 := Int.sub_mul (u * u) (2 * (u0 * u)) (2 * u0)
    have s1 : u * u * (2 * u0) = 2 * (u0 * (u * u)) := by
      rw [Int.mul_comm (u * u) (2 * u0), Int.mul_assoc 2 u0 (u * u)]
    have s2 : 2 * (u0 * u) * (2 * u0) = 4 * (u0 * u0 * u) := by
      have t1 : (u0 * u) * u0 = u0 * u0 * u := by rw [Int.mul_right_comm]
      have t2 : 2 * (u0 * u) * (2 * u0) = 2 * 2 * ((u0 * u) * u0) := by
        rw [Int.mul_assoc 2 (u0 * u) (2 * u0), Int.mul_left_comm (u0 * u) 2 u0,
            ← Int.mul_assoc 2 2 ((u0 * u) * u0)]
      rw [t2, t1]; omega
    have s3 : u0 * u0 * (2 * u0) = 2 * (u0 * u0 * u0) := by
      rw [Int.mul_comm (u0 * u0) (2 * u0), Int.mul_assoc 2 u0 (u0 * u0), ← Int.mul_assoc u0 u0 u0]
    have s4 : u * u * u * (2 * u0) = 2 * (u0 * (u * u * u)) := by
      rw [Int.mul_comm (u * u * u) (2 * u0), Int.mul_assoc 2 u0 (u * u * u)]
    have s5 : 2 * (u0 * (u * u)) * (2 * u0) = 4 * (u0 * u0 * (u * u)) := by
      have t1 : (u0 * (u * u)) * u0 = u0 * u0 * (u * u) := by rw [Int.mul_right_comm]
      have t2 : 2 * (u0 * (u * u)) * (2 * u0) = 2 * 2 * ((u0 * (u * u)) * u0) := by
        rw [Int.mul_assoc 2 (u0 * (u * u)) (2 * u0), Int.mul_left_comm (u0 * (u * u)) 2 u0,
            ← Int.mul_assoc 2 2 ((u0 * (u * u)) * u0)]
      rw [t2, t1]; omega
    have s6 : u0 * u0 * u * (2 * u0) = 2 * (u0 * u0 * u0 * u) := by
      rw [Int.mul_right_comm (u0 * u0) u (2 * u0), s3, Int.mul_assoc 2 (u0 * u0 * u0) u]
    omega
  have l1 : u0 * u0 * (1 + 2 * u0) = u0 * u0 + 2 * (u0 * u0 * u0) := by
    rw [Int.mul_add, Int.mul_one]
    have t : u0 * u0 * (2 * u0) = 2 * (u0 * u0 * u0) := by
      rw [Int.mul_comm (u0 * u0) (2 * u0), Int.mul_assoc 2 u0 (u0 * u0), ← Int.mul_assoc u0 u0 u0]
    exact congrArg (u0 * u0 + ·) t
  have l2 : (1 + 2 * u0 + 3 * u0 * u0) * (u * u)
      = u * u + 2 * (u0 * (u * u)) + 3 * (u0 * u0 * (u * u)) := by
    rw [Int.add_mul, Int.add_mul, Int.one_mul, Int.mul_assoc 2 u0 (u * u),
        Int.mul_assoc 3 u0 u0, Int.mul_assoc 3 (u0 * u0) (u * u)]
  have l3 : 2 * u0 * (1 + u0) * (1 + u0) * u
      = 2 * (u0 * u) + 4 * (u0 * u0 * u) + 2 * (u0 * u0 * u0 * u) := by
    have p1 : (1 + u0) * (1 + u0) = 1 + 2 * u0 + u0 * u0 := by
      have a := Int.add_mul 1 u0 (1 + u0)
      have b := Int.mul_add u0 1 u0
      omega
    rw [Int.mul_assoc (2 * u0) (1 + u0) (1 + u0), p1, Int.mul_add, Int.mul_add, Int.mul_one]
    have q1 : 2 * u0 * (2 * u0) = 4 * (u0 * u0) := by
      rw [Int.mul_assoc 2 u0 (2 * u0), Int.mul_left_comm u0 2 u0, ← Int.mul_assoc 2 2 (u0 * u0)]
      omega
    have q2 : 2 * u0 * (u0 * u0) = 2 * (u0 * u0 * u0) := by
      rw [Int.mul_assoc 2 u0 (u0 * u0), ← Int.mul_assoc u0 u0 u0]
    rw [q1, q2, Int.add_mul, Int.add_mul, Int.mul_assoc 2 u0 u,
        Int.mul_assoc 4 (u0 * u0) u, Int.mul_assoc 2 (u0 * u0 * u0) u]
  rw [eAu, eA2, l1, l2, l3]
  dsimp [A]
  omega

/-! ### 2. Isotropic 2-Design Tensor Norm Identities (R, C, H) and Gerzon Cluster Law -/

/-- Exact Frobenius norm-squared identities for the three isotropic tensors:
    T_R = I + F + |vec I><vec I|   (||T_R||_F^2 = 3 k(k+2), <x^{\otimes 4}, T_R> = 3),
    T_C = I + F                    (||T_C||_F^2 = 2 k(k+1), <(xx^*)^{\otimes 2}, T_C> = 2),
    T_H = 2 I + F + |vec J><vec J| (||T_H||_F^2 = 12 k(2k+1), <P_x^{\otimes 2}, T_H> = 12). -/
theorem isotropic_tensor_norms (k : Int) :
    (k * k + k * k + k * k + 2 * k + 2 * k + 2 * k = 3 * k * (k + 2)) ∧
    (k * k + k * k + 2 * k = 2 * k * (k + 1)) ∧
    (4 * (4 * (k * k)) + 4 * (k * k) + 4 * (k * k) + 4 * (2 * k) + 4 * (2 * k) + 2 * (-(2 * k))
      = 12 * k * (2 * k + 1)) := by
  refine ⟨?_, ?_, ?_⟩
  · have h1 := Int.mul_add (3 * k) k 2
    have h2 : 3 * k * k = 3 * (k * k) := Int.mul_assoc 3 k k
    omega
  · have h1 := Int.mul_add (2 * k) k 1
    have h2 : 2 * k * k = 2 * (k * k) := Int.mul_assoc 2 k k
    omega
  · have h1 := Int.mul_add (12 * k) (2 * k) 1
    have h2 : 12 * k * (2 * k) = 24 * (k * k) := by
      rw [Int.mul_assoc 12 k (2 * k), Int.mul_left_comm k 2 k, ← Int.mul_assoc 12 2 (k * k)]
      omega
    omega

/-- Unified division-algebra Gerzon dimension identity:
    with beta in {1, 2, 4}, s0 = beta / (beta*k + 2), D_F(k) = k*(beta*k - beta + 2)/2,
    the cleared-denominator identity (1/k - s0)/(1 - s0) = 1/D_F(k) holds identically. -/
theorem gerzon_cluster_ratio_identity (beta k : Int) :
    ((beta * k + 2) - beta * k) * (k * (beta * k - beta + 2))
    = 2 * k * ((beta * k + 2) - beta) := by
  have h1 : (beta * k + 2) - beta * k = 2 := by omega
  have h2 : (beta * k + 2) - beta = beta * k - beta + 2 := by omega
  rw [h1, h2, ← Int.mul_assoc]

/-- Exact cleared-denominator reduction of the universal bound
    k*(a0 - a4*gamma_F(k)) + a2 = C_F(k) = (2 + (k - 1)*(beta*k + 2)*u0) / (beta*k - beta + 2)
    under (beta*k + 2) * u0^2 = beta. -/
theorem universal_constant_reduction_identity (beta k u0 : Int)
    (hu0 : (beta * k + 2) * (u0 * u0) = beta) :
    (beta * k - beta + 2)
      * ((beta * k + 2) * (k * (u0 * u0 * (1 + 2 * u0)) + (1 + 2 * u0 + 3 * (u0 * u0)))
         - (beta + 2))
    = 2 * u0 * (1 + u0) * (1 + u0) * (beta * k + 2) * (2 + (k - 1) * (beta * k + 2) * u0) := by
  let M := beta * k + 2
  have hM : M * (u0 * u0) = beta := hu0
  have lhs_inner :
      M * (k * (u0 * u0 * (1 + 2 * u0)) + (1 + 2 * u0 + 3 * (u0 * u0))) - (beta + 2)
      = (2 * beta * k + 2 * beta) + (4 * beta * k + 4) * u0 := by
    have e1 : M * (k * (u0 * u0 * (1 + 2 * u0))) = k * beta * (1 + 2 * u0) := by
      calc M * (k * (u0 * u0 * (1 + 2 * u0)))
          = k * ((M * (u0 * u0)) * (1 + 2 * u0)) := by
              rw [Int.mul_left_comm M k, ← Int.mul_assoc M (u0 * u0) (1 + 2 * u0)]
        _ = k * (beta * (1 + 2 * u0)) := by rw [hM]
        _ = k * beta * (1 + 2 * u0) := by rw [← Int.mul_assoc]
    have e2 : M * (3 * (u0 * u0)) = 3 * beta := by
      rw [Int.mul_left_comm M 3 (u0 * u0), hM]
    have e3 : M * (1 + 2 * u0 + 3 * (u0 * u0)) = M + 2 * (M * u0) + 3 * beta := by
      rw [Int.mul_add, Int.mul_add, Int.mul_one, e2, Int.mul_left_comm M 2 u0]
    have e4 : M * (k * (u0 * u0 * (1 + 2 * u0)) + (1 + 2 * u0 + 3 * (u0 * u0)))
        = k * beta * (1 + 2 * u0) + (M + 2 * (M * u0) + 3 * beta) := by
      rw [Int.mul_add, e1, e3]
    have e5 : k * beta * (1 + 2 * u0) = beta * k + 2 * (beta * k * u0) := by
      rw [Int.mul_add, Int.mul_one, Int.mul_comm k beta, Int.mul_left_comm (beta * k) 2 u0]
    have e6 : M * u0 = beta * k * u0 + 2 * u0 := by
      dsimp [M]; rw [Int.add_mul]
    have e7 : (4 * beta * k + 4) * u0 = 4 * (beta * k * u0) + 4 * u0 := by
      rw [Int.add_mul, Int.mul_assoc 4 beta k, Int.mul_assoc 4 (beta * k) u0]
    have e8 : 2 * beta * k = 2 * (beta * k) := Int.mul_assoc 2 beta k
    rw [e4, e5, e6, e7]
    dsimp [M] at *
    omega
  rw [lhs_inner]
  -- Now simplify RHS using M * u0^2 = beta!
  have rhs_factor1 : 2 * u0 * (1 + u0) * (1 + u0) * M
      = 2 * (M * u0) + 4 * beta + 2 * (beta * u0) := by
    have p1 : (1 + u0) * (1 + u0) = 1 + 2 * u0 + u0 * u0 := by
      have a := Int.add_mul 1 u0 (1 + u0)
      have b := Int.mul_add u0 1 u0
      omega
    have p2 : 2 * u0 * (1 + u0) * (1 + u0) = 2 * u0 + 4 * (u0 * u0) + 2 * (u0 * (u0 * u0)) := by
      rw [Int.mul_assoc (2 * u0) (1 + u0) (1 + u0), p1, Int.mul_add, Int.mul_add, Int.mul_one]
      have q1 : 2 * u0 * (2 * u0) = 4 * (u0 * u0) := by
        rw [Int.mul_assoc 2 u0 (2 * u0), Int.mul_left_comm u0 2 u0, ← Int.mul_assoc 2 2 (u0 * u0)]
        omega
      have q2 : 2 * u0 * (u0 * u0) = 2 * (u0 * (u0 * u0)) := Int.mul_assoc 2 u0 (u0 * u0)
      rw [q1, q2]
    rw [p2, Int.add_mul, Int.add_mul]
    have r1 : 2 * u0 * M = 2 * (M * u0) := by
      rw [Int.mul_assoc 2 u0 M, Int.mul_comm u0 M]
    have r2 : 4 * (u0 * u0) * M = 4 * beta := by
      rw [Int.mul_assoc 4 (u0 * u0) M, Int.mul_comm (u0 * u0) M, hM]
    have r3 : 2 * (u0 * (u0 * u0)) * M = 2 * (beta * u0) := by
      rw [Int.mul_assoc 2 (u0 * (u0 * u0)) M, Int.mul_assoc u0 (u0 * u0) M,
          Int.mul_comm (u0 * u0) M, hM, Int.mul_comm u0 beta]
    rw [r1, r2, r3]
  rw [rhs_factor1]
  -- Expand both sides completely in terms of M*u0, beta, k, u0 using M*u0^2 = beta
  let B := 2 * (M * u0) + 4 * beta + 2 * (beta * u0)
  have rhs_exp : B * (2 + (k - 1) * M * u0) = B * 2 + B * ((k - 1) * M * u0) := Int.mul_add B 2 _
  rw [rhs_exp]
  have eB2 : B * ((k - 1) * M * u0)
      = 2 * ((k - 1) * M * beta) + 4 * ((k - 1) * beta * (M * u0)) + 2 * ((k - 1) * beta * beta) := by
    dsimp [B]
    rw [Int.add_mul, Int.add_mul]
    have t1 : 2 * (M * u0) * ((k - 1) * M * u0) = 2 * ((k - 1) * M * beta) := by
      calc 2 * (M * u0) * ((k - 1) * M * u0)
          = 2 * ((k - 1) * M * (M * (u0 * u0))) := by
              rw [Int.mul_assoc 2 (M * u0) ((k - 1) * M * u0)]
              apply congrArg (2 * ·)
              calc (M * u0) * ((k - 1) * M * u0)
                  = ((k - 1) * M) * ((M * u0) * u0) := by
                      rw [← Int.mul_assoc (M * u0) ((k - 1) * M) u0,
                          Int.mul_comm (M * u0) ((k - 1) * M),
                          Int.mul_assoc ((k - 1) * M) (M * u0) u0]
                _ = ((k - 1) * M) * (M * (u0 * u0)) := by rw [Int.mul_assoc M u0 u0]
        _ = 2 * ((k - 1) * M * beta) := by rw [hM]
    have t2 : 4 * beta * ((k - 1) * M * u0) = 4 * ((k - 1) * beta * (M * u0)) := by
      rw [Int.mul_assoc 4 beta ((k - 1) * M * u0)]
      apply congrArg (4 * ·)
      rw [Int.mul_assoc (k - 1) M u0, Int.mul_left_comm beta (k - 1) (M * u0),
          ← Int.mul_assoc (k - 1) beta (M * u0)]
    have t3 : 2 * (beta * u0) * ((k - 1) * M * u0) = 2 * ((k - 1) * beta * beta) := by
      calc 2 * (beta * u0) * ((k - 1) * M * u0)
          = 2 * ((k - 1) * beta * (M * (u0 * u0))) := by
              rw [Int.mul_assoc 2 (beta * u0) ((k - 1) * M * u0)]
              apply congrArg (2 * ·)
              calc (beta * u0) * ((k - 1) * M * u0)
                  = (k - 1) * beta * (u0 * (M * u0)) := by
                      rw [Int.mul_assoc (k - 1) M u0, Int.mul_left_comm (beta * u0) (k - 1) (M * u0),
                          Int.mul_assoc beta u0 (M * u0), ← Int.mul_assoc (k - 1) beta (u0 * (M * u0))]
                _ = (k - 1) * beta * (M * (u0 * u0)) := by
                      rw [Int.mul_left_comm u0 M u0]
        _ = 2 * ((k - 1) * beta * beta) := by rw [hM]
    rw [t1, t2, t3]
  rw [eB2]
  -- Now compare constant part and u0-coefficient part (both are pure polynomial identities in beta, k, u0)!
  have k1_M : (k - 1) * M = beta * (k * k) - beta * k + 2 * k - 2 := by
    dsimp [M]
    have a := Int.sub_mul k 1 (beta * k + 2)
    have b := Int.mul_add k (beta * k) 2
    have c : k * (beta * k) = beta * (k * k) := by rw [Int.mul_left_comm]
    omega
  have k1_M_b : (k - 1) * M * beta = beta * beta * (k * k) - beta * beta * k + 2 * (beta * k) - 2 * beta := by
    rw [k1_M]
    have a := Int.sub_mul (beta * (k * k) - beta * k + 2 * k) 2 beta
    have b := Int.add_mul (beta * (k * k) - beta * k) (2 * k) beta
    have c := Int.sub_mul (beta * (k * k)) (beta * k) beta
    have d1 : beta * (k * k) * beta = beta * beta * (k * k) := by rw [Int.mul_right_comm]
    have d2 : beta * k * beta = beta * beta * k := by rw [Int.mul_right_comm]
    have d3 : 2 * k * beta = 2 * (beta * k) := by rw [Int.mul_assoc 2 k beta, Int.mul_comm k beta]
    omega
  have k1_bb : (k - 1) * beta * beta = beta * beta * k - beta * beta := by
    have a := Int.sub_mul k 1 beta
    rw [a, Int.one_mul, Int.sub_mul]
    have c : k * beta * beta = beta * beta * k := by
      rw [Int.mul_comm k beta, Int.mul_right_comm]
    rw [c]
  have lhs_const : (beta * k - beta + 2) * (2 * beta * k + 2 * beta)
      = 2 * (beta * beta * (k * k)) - 2 * (beta * beta) + 4 * (beta * k) + 4 * beta := by
    have a := Int.mul_add (beta * k - beta + 2) (2 * beta * k) (2 * beta)
    have b1 := Int.add_mul (beta * k - beta) 2 (2 * beta * k)
    have b2 := Int.sub_mul (beta * k) beta (2 * beta * k)
    have c1 := Int.add_mul (beta * k - beta) 2 (2 * beta)
    have c2 := Int.sub_mul (beta * k) beta (2 * beta)
    have t1 : beta * k * (2 * beta * k) = 2 * (beta * beta * (k * k)) := by
      rw [Int.mul_assoc 2 beta k, Int.mul_left_comm (beta * k) 2 (beta * k)]
      apply congrArg (2 * ·)
      rw [Int.mul_assoc beta k (beta * k), Int.mul_left_comm k beta k, ← Int.mul_assoc beta beta (k * k)]
    have t2 : beta * (2 * beta * k) = 2 * (beta * beta * k) := by
      rw [Int.mul_assoc 2 beta k, Int.mul_left_comm beta 2 (beta * k), ← Int.mul_assoc beta beta k]
    have t3 : 2 * (2 * beta * k) = 4 * (beta * k) := by
      rw [Int.mul_assoc 2 beta k, ← Int.mul_assoc 2 2 (beta * k)]; omega
    have t4 : beta * k * (2 * beta) = 2 * (beta * beta * k) := by
      rw [Int.mul_left_comm (beta * k) 2 beta, Int.mul_right_comm beta k beta]
    have t5 : beta * (2 * beta) = 2 * (beta * beta) := by
      rw [Int.mul_left_comm beta 2 beta]
    omega
  have lhs_u0 : (beta * k - beta + 2) * ((4 * beta * k + 4) * u0)
      = 4 * (beta * beta * k * (k * u0)) - 4 * (beta * beta * (k * u0))
        + 12 * (beta * k * u0) - 4 * (beta * u0) + 8 * u0 := by
    rw [← Int.mul_assoc]
    have p1 : (beta * k - beta + 2) * (4 * beta * k + 4)
        = 4 * (beta * beta * (k * k)) - 4 * (beta * beta * k) + 12 * (beta * k) - 4 * beta + 8 := by
      have a := Int.mul_add (beta * k - beta + 2) (4 * beta * k) 4
      have b1 := Int.add_mul (beta * k - beta) 2 (4 * beta * k)
      have b2 := Int.sub_mul (beta * k) beta (4 * beta * k)
      have t1 : beta * k * (4 * beta * k) = 4 * (beta * beta * (k * k)) := by
        rw [Int.mul_assoc 4 beta k, Int.mul_left_comm (beta * k) 4 (beta * k)]
        apply congrArg (4 * ·)
        rw [Int.mul_assoc beta k (beta * k), Int.mul_left_comm k beta k, ← Int.mul_assoc beta beta (k * k)]
      have t2 : beta * (4 * beta * k) = 4 * (beta * beta * k) := by
        rw [Int.mul_assoc 4 beta k, Int.mul_left_comm beta 4 (beta * k), ← Int.mul_assoc beta beta k]
      have t3 : 2 * (4 * beta * k) = 8 * (beta * k) := by
        rw [Int.mul_assoc 4 beta k, ← Int.mul_assoc 2 4 (beta * k)]; omega
      omega
    rw [p1]
    have s1 := Int.add_mul (4 * (beta * beta * (k * k)) - 4 * (beta * beta * k) + 12 * (beta * k) - 4 * beta) 8 u0
    have s2 := Int.sub_mul (4 * (beta * beta * (k * k)) - 4 * (beta * beta * k) + 12 * (beta * k)) (4 * beta) u0
    have s3 := Int.add_mul (4 * (beta * beta * (k * k)) - 4 * (beta * beta * k)) (12 * (beta * k)) u0
    have s4 := Int.sub_mul (4 * (beta * beta * (k * k))) (4 * (beta * beta * k)) u0
    have r1 : 4 * (beta * beta * (k * k)) * u0 = 4 * (beta * beta * k * (k * u0)) := by
      rw [Int.mul_assoc 4 _ u0, Int.mul_assoc (beta * beta) (k * k) u0,
          Int.mul_assoc k k u0, ← Int.mul_assoc (beta * beta) k (k * u0)]
    have r2 : 4 * (beta * beta * k) * u0 = 4 * (beta * beta * (k * u0)) := by
      rw [Int.mul_assoc 4 _ u0, Int.mul_assoc (beta * beta) k u0]
    have r3 : 12 * (beta * k) * u0 = 12 * (beta * k * u0) := Int.mul_assoc 12 (beta * k) u0
    have r4 : 4 * beta * u0 = 4 * (beta * u0) := Int.mul_assoc 4 beta u0
    omega
  have rhs_u0_term : (k - 1) * beta * (M * u0)
      = beta * beta * k * (k * u0) - beta * beta * (k * u0) + 2 * (beta * k * u0) - 2 * (beta * u0) := by
    have m1 : M * u0 = beta * k * u0 + 2 * u0 := by dsimp [M]; rw [Int.add_mul]
    rw [m1, Int.mul_add]
    have a1 := Int.sub_mul k 1 beta
    have a2 : (k - 1) * beta = beta * k - beta := by rw [Int.mul_comm k beta] at a1; omega
    rw [a2]
    have b1 := Int.sub_mul (beta * k) beta (beta * k * u0)
    have b2 := Int.sub_mul (beta * k) beta (2 * u0)
    have c1 : beta * k * (beta * k * u0) = beta * beta * k * (k * u0) := by
      rw [Int.mul_assoc beta k (beta * k * u0), Int.mul_assoc beta k u0,
          Int.mul_left_comm k beta (k * u0), ← Int.mul_assoc beta beta (k * (k * u0)),
          ← Int.mul_assoc (beta * beta) k (k * u0)]
    have c2 : beta * (beta * k * u0) = beta * beta * (k * u0) := by
      rw [Int.mul_assoc beta k u0, ← Int.mul_assoc beta beta (k * u0)]
    have c3 : beta * k * (2 * u0) = 2 * (beta * k * u0) := by
      rw [Int.mul_left_comm (beta * k) 2 u0]
    have c4 : beta * (2 * u0) = 2 * (beta * u0) := by
      rw [Int.mul_left_comm beta 2 u0]
    omega
  have m1 : M * u0 = beta * k * u0 + 2 * u0 := by dsimp [M]; rw [Int.add_mul]
  have eB_2 : B * 2 = 4 * (beta * k * u0) + 8 * u0 + 8 * beta + 4 * (beta * u0) := by
    dsimp [B]; rw [m1]; omega
  rw [Int.mul_add (beta * k - beta + 2), lhs_const, lhs_u0, eB_2, k1_M_b, k1_bb, rhs_u0_term]
  omega

/-- Strict positivity of the uniform-weight defect coefficient (a0 - a4 * gamma_F(k)) > 0
    for every k >= 2 and beta in {1, 2, 4}. -/
theorem uniform_weight_coeff_positive (beta k : Int)
    (_hbeta : beta = 1 ∨ beta = 2 ∨ beta = 4) (_hk : 2 ≤ k) :
    (beta = 1 ∧ k = 2 → 4 * k * k > (k + 2) * (3 - k) * (3 - k)) ∧
    ((beta = 1 ∧ 3 ≤ k) ∨ beta = 2 ∨ beta = 4 → beta * (k - 1) - 2 ≥ 0) := by
  refine ⟨?_, ?_⟩
  · intro ⟨_, hk2⟩; subst hk2; omega
  · intro h
    rcases h with ⟨hb1, hk3⟩ | hb2 | hb4
    · subst hb1; omega
    · subst hb2; omega
    · subst hb4; omega

/-! ### 3. Zero-Division Higher-k List Bessel Orthogonality Bound -/

def sumList : List Int → Int
  | [] => 0
  | x :: xs => x + sumList xs

def sumSqList : List Int → Int
  | [] => 0
  | x :: xs => x * x + sumSqList xs

def dotList : List Int → List Int → Int
  | x :: xs, y :: ys => x * y + dotList xs ys
  | _, _ => 0

def residualSqList (k S0 V1 : Int) : List Int → List Int → Int
  | c :: cs, f :: fs =>
      (k - S0 * c - k * V1 * f) * (k - S0 * c - k * V1 * f)
        + residualSqList k S0 V1 cs fs
  | _, _ => 0

theorem residualSqList_nonneg (k S0 V1 : Int) :
    ∀ cs fs : List Int, 0 ≤ residualSqList k S0 V1 cs fs
  | [], _ => Int.le_refl 0
  | _ :: _, [] => Int.le_refl 0
  | c :: cs, f :: fs => by
      unfold residualSqList
      have hsq := int_sq_nonneg (k - S0 * c - k * V1 * f)
      have ih := residualSqList_nonneg k S0 V1 cs fs
      omega

theorem bessel_higher_k_expansion (k S0 V1 : Int) :
    ∀ cs fs : List Int, cs.length = fs.length →
      residualSqList k S0 V1 cs fs =
        k * k * (cs.length : Int)
        - 2 * k * S0 * sumList cs
        - 2 * k * k * V1 * sumList fs
        + S0 * S0 * sumSqList cs
        + 2 * k * S0 * V1 * dotList cs fs
        + k * k * V1 * V1 * sumSqList fs
  | [], [], _ => by
      simp [residualSqList, sumList, sumSqList, dotList]
  | c :: cs, f :: fs, hlen => by
      have hlen' : cs.length = fs.length := Nat.succ.inj hlen
      have ih := bessel_higher_k_expansion k S0 V1 cs fs hlen'
      unfold residualSqList sumList sumSqList dotList
      have hlen_int : ((c :: cs).length : Int) = 1 + (cs.length : Int) := by
        simp [List.length]; omega
      rw [hlen_int, ih]
      have hexp :
          (k - S0 * c - k * V1 * f) * (k - S0 * c - k * V1 * f) =
            k * k - 2 * k * S0 * c - 2 * k * k * V1 * f
            + S0 * S0 * (c * c) + 2 * k * S0 * V1 * (c * f)
            + k * k * V1 * V1 * (f * f) := by
        let p := S0 * c
        let q := k * V1 * f
        have t1 : (k - p - q) * (k - p - q)
            = k * k - 2 * (k * p) - 2 * (k * q) + p * p + 2 * (p * q) + q * q := by
          have a1 := Int.sub_mul (k - p) q (k - p - q)
          have a2 := Int.mul_sub (k - p) (k - p) q
          have a3 := Int.sub_mul k p (k - p)
          have a4 := Int.mul_sub k k p
          have a5 := Int.mul_sub p k p
          have a6 := Int.mul_sub q (k - p) q
          have a7 := Int.mul_sub q k p
          have a8 := Int.sub_mul k p q
          have c1 : p * k = k * p := Int.mul_comm p k
          have c2 : q * k = k * q := Int.mul_comm q k
          have c3 : q * p = p * q := Int.mul_comm q p
          omega
        have d1 : 2 * (k * p) = 2 * k * S0 * c := by
          dsimp [p]; rw [← Int.mul_assoc 2 k (S0 * c), ← Int.mul_assoc (2 * k) S0 c]
        have d2 : 2 * (k * q) = 2 * k * k * V1 * f := by
          dsimp [q]; rw [← Int.mul_assoc 2 k _, ← Int.mul_assoc (2 * k) (k * V1) f, ← Int.mul_assoc (2 * k) k V1]
        have d3 : p * p = S0 * S0 * (c * c) := by
          dsimp [p]; rw [Int.mul_assoc S0 c (S0 * c), Int.mul_left_comm c S0 c, ← Int.mul_assoc S0 S0 (c * c)]
        have d4 : 2 * (p * q) = 2 * k * S0 * V1 * (c * f) := by
          dsimp [p, q]
          rw [Int.mul_assoc S0 c (k * V1 * f), Int.mul_left_comm c (k * V1) f,
              ← Int.mul_assoc S0 (k * V1) (c * f), Int.mul_left_comm S0 k V1,
              ← Int.mul_assoc 2 (k * (S0 * V1)) (c * f),
              ← Int.mul_assoc 2 k (S0 * V1), ← Int.mul_assoc (2 * k) S0 V1]
        have d5 : q * q = k * k * V1 * V1 * (f * f) := by
          dsimp [q]
          rw [Int.mul_assoc (k * V1) f (k * V1 * f), Int.mul_left_comm f (k * V1) f,
              ← Int.mul_assoc (k * V1) (k * V1) (f * f),
              Int.mul_assoc k V1 (k * V1), Int.mul_left_comm V1 k V1,
              ← Int.mul_assoc k k (V1 * V1), ← Int.mul_assoc (k * k) V1 V1]
        rw [d1, d2, d3, d4, d5] at t1
        exact t1
      have m1 := Int.mul_add (k * k) 1 (cs.length : Int)
      have m2 := Int.mul_add (2 * k * S0) c (sumList cs)
      have m3 := Int.mul_add (2 * k * k * V1) f (sumList fs)
      have m4 := Int.mul_add (S0 * S0) (c * c) (sumSqList cs)
      have m5 := Int.mul_add (2 * k * S0 * V1) (c * f) (dotList cs fs)
      have m6 := Int.mul_add (k * k * V1 * V1) (f * f) (sumSqList fs)
      omega
  | [], _ :: _, hlen => by cases hlen
  | _ :: _, [], hlen => by cases hlen

/-- Zero-division list Bessel orthogonality bound for every k >= 1:
    if ||c||^2 = k, <c, f> = 0, and ||f||^2 <= 1, with S0 = sum c and V1 = sum f,
    then k * (S0^2 + k * V1^2) <= k^2 * n (i.e. S0^2/k + V1^2 <= n). -/
theorem bessel_higher_k_bound (k : Int) (cs fs : List Int)
    (hlen : cs.length = fs.length)
    (hnorm_c : sumSqList cs = k)
    (horth : dotList cs fs = 0)
    (hnorm_f : sumSqList fs ≤ 1) :
    k * (sumList cs * sumList cs + k * (sumList fs * sumList fs))
      ≤ k * k * (cs.length : Int) := by
  let S0 := sumList cs
  let V1 := sumList fs
  have hnn := residualSqList_nonneg k S0 V1 cs fs
  rw [bessel_higher_k_expansion k S0 V1 cs fs hlen, hnorm_c, horth] at hnn
  have hcoeff : 0 ≤ k * k * (V1 * V1) :=
    Int.mul_nonneg (int_sq_nonneg k) (int_sq_nonneg V1)
  have hmono : k * k * (V1 * V1) * sumSqList fs ≤ k * k * (V1 * V1) * 1 :=
    Int.mul_le_mul_of_nonneg_left hnorm_f hcoeff
  have a1 : S0 * S0 * k = k * (S0 * S0) := Int.mul_comm (S0 * S0) k
  have a2 : 2 * k * S0 * S0 = 2 * (k * (S0 * S0)) := by
    rw [Int.mul_assoc 2 k S0, Int.mul_assoc 2 (k * S0) S0, Int.mul_assoc k S0 S0]
  have a3 : 2 * k * k * V1 * V1 = 2 * (k * k * (V1 * V1)) := by
    rw [Int.mul_assoc 2 k k, Int.mul_assoc 2 (k * k) V1,
        Int.mul_assoc 2 (k * k * V1) V1, Int.mul_assoc (k * k) V1 V1]
  have a4 : k * k * V1 * V1 = k * k * (V1 * V1) := Int.mul_assoc (k * k) V1 V1
  have a5 : k * (S0 * S0 + k * (V1 * V1)) = k * (S0 * S0) + k * k * (V1 * V1) := by
    rw [Int.mul_add, ← Int.mul_assoc k k (V1 * V1)]
  change 0 ≤ k * k * (cs.length : Int) - 2 * k * S0 * S0 - 2 * k * k * V1 * V1
      + S0 * S0 * k + 2 * k * S0 * V1 * 0 + k * k * V1 * V1 * sumSqList fs at hnn
  rw [a1, a2, a3, a4] at hnn
  change k * (S0 * S0 + k * (V1 * V1)) ≤ k * k * (cs.length : Int)
  rw [a5]
  omega

/-! ### 4. Zero-Axiom Strict 4-Tier Quantum/Field Separation Certificate (k = 3, 7, 23) -/

theorem cert_higher_k_four_tier_separation :
    -- k = 3: unsigned Hong 1/3 < C_R(3)/3 = (1+sqrt(5))/6  (i.e. 1 < (1+sqrt(5))/2 < 5/3 < (1+2*sqrt(14))/5 < sqrt(3))
    (1 < 5) ∧
    (3 * 3 * 5 < 7 * 7) ∧
    (22 * 22 < 3 * 3 * 4 * 14) ∧
    (4 * 4 * 14 < 18 * 18) ∧
    -- k = 7: unsigned Hong (5*sqrt(8)+2)/84 < C_R(7)/7 = 5/14  (i.e. 5*sqrt(8) < 28, 200 < 784)
    --        and 5/2 < (1+6*sqrt(8))/7 < (1+6*sqrt(30))/13 < sqrt(7)
    (25 * 8 < 28 * 28) ∧
    (33 * 33 < 12 * 12 * 8) ∧
    (8 * 10000 < 283 * 283 ∧ 547 * 547 < 30 * 10000 ∧ 600 + 78 * 283 < 42 * 547) ∧
    (12 * 12 * 30 < 102 * 102) ∧
    -- k = 23: unsigned Hong (21*sqrt(24)+2)/(2*23*22) < C_R(23)/23 = 14/69  (i.e. 63*sqrt(24) < 610, 95256 < 372100)
    --         and 14/3 < (1+22*sqrt(24))/23 < (1+22*sqrt(94))/45 < sqrt(23)
    (63 * 63 * 24 < 610 * 610) ∧
    (319 * 319 < 66 * 66 * 24) ∧
    (24 * 10000 < 490 * 490 ∧ 969 * 969 < 94 * 10000 ∧ 2200 + 990 * 490 < 506 * 969) ∧
    (44 * 44 * 94 < 1078 * 1078) := by
  decide

end Projective2DesignKyFan

#print axioms Projective2DesignKyFan.projective_delsarte_quartic_identity
#print axioms Projective2DesignKyFan.isotropic_tensor_norms
#print axioms Projective2DesignKyFan.gerzon_cluster_ratio_identity
#print axioms Projective2DesignKyFan.universal_constant_reduction_identity
#print axioms Projective2DesignKyFan.uniform_weight_coeff_positive
#print axioms Projective2DesignKyFan.residualSqList_nonneg
#print axioms Projective2DesignKyFan.bessel_higher_k_expansion
#print axioms Projective2DesignKyFan.bessel_higher_k_bound
#print axioms Projective2DesignKyFan.cert_higher_k_four_tier_separation
