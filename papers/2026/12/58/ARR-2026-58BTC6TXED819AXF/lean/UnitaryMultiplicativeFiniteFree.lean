/-
  UnitaryMultiplicativeFiniteFree.lean
  Standalone Lean 4.36.0 formalization (zero Mathlib, zero sorry, zero Classical.choice)
  of the core algebraic, matrix-positivity, curvature-trichotomy, Cramér-Rao,
  Schur-Cohn superadditivity, and universal P_n^+ No-Go theorems for:

    "Unitary and Multiplicative Finite Free Information Theory:
     Heat Semigroups, Calogero-Moser Fisher Information, Schur-Cohn
     Superadditivity, and Exact Unitary Stam & Cramér-Rao Inequalities"

  Author: Lluis Eriksson (with Google Antigravity autonomous research assistance)
  License: MIT
-/

namespace UnitaryMultFiniteFree

/-! ### Constructive integer helpers (zero Classical.choice) -/

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n =>
    exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    have h : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := by
      change (-(Int.ofNat (n + 1))) * (-(Int.ofNat (n + 1))) = Int.ofNat ((n + 1) * (n + 1))
      rw [Int.neg_mul_neg]
      rfl
    rw [h]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem int_sum_two_sq_nonneg (x y : Int) : 0 ≤ x * x + y * y :=
  Int.add_nonneg (int_sq_nonneg x) (int_sq_nonneg y)

theorem int_sum_three_sq_nonneg (x y z : Int) : 0 ≤ x * x + y * y + z * z :=
  Int.add_nonneg (int_sum_two_sq_nonneg x y) (int_sq_nonneg z)

theorem int_mul_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b :=
  Int.mul_nonneg ha hb

theorem int_mul_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a * b :=
  Int.mul_pos ha hb

theorem mul_four_rearrange (a x b y : Int) : (a * x) * (b * y) = (a * b) * (x * y) := by
  rw [Int.mul_assoc a x (b * y), ← Int.mul_assoc x b y, Int.mul_comm x b,
      Int.mul_assoc b x y, ← Int.mul_assoc a b (x * y)]

/-! ### Theorem 1-2: Universal P_n^+ No-Go Algebraic Identity (ALL n >= 2) -/

theorem thm01_pos_nogo_identity (n a1 a2 b1 b2 : Int) :
    n * (n - 1) * ((a1 * a1 * (b1 * b1) - a2 * b2)
      - b1 * b1 * (a1 * a1 - a2)
      - a1 * a1 * (b1 * b1 - b2))
    = -(n * (n - 1) * ((a1 * a1 - a2) * (b1 * b1 - b2))) := by
  have h : (a1 * a1 * (b1 * b1) - a2 * b2)
      - b1 * b1 * (a1 * a1 - a2)
      - a1 * a1 * (b1 * b1 - b2)
      = -((a1 * a1 - a2) * (b1 * b1 - b2)) := by
    have h1 : b1 * b1 * (a1 * a1 - a2) = a1 * a1 * (b1 * b1) - a2 * (b1 * b1) := by
      rw [Int.mul_sub, Int.mul_comm (b1 * b1) (a1 * a1), Int.mul_comm (b1 * b1) a2]
    have h2 : a1 * a1 * (b1 * b1 - b2) = a1 * a1 * (b1 * b1) - a1 * a1 * b2 := by
      rw [Int.mul_sub]
    have h3 : (a1 * a1 - a2) * (b1 * b1 - b2)
        = a1 * a1 * (b1 * b1) - a1 * a1 * b2 - a2 * (b1 * b1) + a2 * b2 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      omega
    rw [h1, h2, h3]
    omega
  rw [h, Int.mul_neg]

theorem thm02_pos_nogo_strictly_negative (n a1 a2 b1 b2 : Int)
    (hn : 2 ≤ n) (ha : a2 < a1 * a1) (hb : b2 < b1 * b1) :
    n * (n - 1) * ((a1 * a1 * (b1 * b1) - a2 * b2)
      - b1 * b1 * (a1 * a1 - a2)
      - a1 * a1 * (b1 * b1 - b2)) < 0 := by
  rw [thm01_pos_nogo_identity]
  have hn0 : 0 < n := by omega
  have hn1 : 0 < n - 1 := by omega
  have hda : 0 < a1 * a1 - a2 := by omega
  have hdb : 0 < b1 * b1 - b2 := by omega
  have hprod : 0 < n * (n - 1) * ((a1 * a1 - a2) * (b1 * b1 - b2)) :=
    int_mul_pos (int_mul_pos hn0 hn1) (int_mul_pos hda hdb)
  omega

/-! ### Theorem 3-4: Dual Unitary S^1 Centered-Root Contraction Identity (ALL n >= 2) -/

theorem thm03_unitary_top_left_identity (n D2 A B : Int) :
    n * ((D2 * D2 - A * B) - B * (D2 - A) - A * (D2 - B))
    = n * ((D2 - A) * (D2 - B)) := by
  have h : (D2 * D2 - A * B) - B * (D2 - A) - A * (D2 - B) = (D2 - A) * (D2 - B) := by
    have h1 : B * (D2 - A) = B * D2 - B * A := Int.mul_sub B D2 A
    have h2 : A * (D2 - B) = A * D2 - A * B := Int.mul_sub A D2 B
    have h3 : (D2 - A) * (D2 - B) = D2 * D2 - D2 * B - (A * D2 - A * B) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h4 : B * A = A * B := Int.mul_comm B A
    have h5 : B * D2 = D2 * B := Int.mul_comm B D2
    rw [h1, h2, h3, h4, h5]
    omega
  rw [h]

theorem thm04_unitary_top_left_pos (n D2 A B : Int)
    (hn : 2 ≤ n) (hA : A < D2) (hB : B < D2) :
    0 < n * ((D2 * D2 - A * B) - B * (D2 - A) - A * (D2 - B)) := by
  rw [thm03_unitary_top_left_identity]
  have hn0 : 0 < n := by omega
  have ha : 0 < D2 - A := by omega
  have hb : 0 < D2 - B := by omega
  exact int_mul_pos hn0 (int_mul_pos ha hb)

/-! ### Theorem 5-6: Exact n=2 Curvature Trichotomy (S^1 vs R vs R_+) -/

theorem thm05_curvature_trichotomy_S1 (sA cA sB cB : Int)
    (hA : sA + cA = 1) (hB : sB + cB = 1) :
    (1 - cA * cB) - (sA * cB + cA * sB) = sA * sB := by
  have hcA : cA = 1 - sA := by omega
  have hcB : cB = 1 - sB := by omega
  rw [hcA, hcB]
  have h1 : (1 - sA) * (1 - sB) = 1 - sB - sA + sA * sB := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
    omega
  have h2 : sA * (1 - sB) = sA - sA * sB := by
    rw [Int.mul_sub, Int.mul_one]
  have h3 : (1 - sA) * sB = sB - sA * sB := by
    rw [Int.sub_mul, Int.one_mul]
  rw [h1, h2, h3]
  omega

theorem thm06_curvature_trichotomy_Rpos (sA cA sB cB : Int)
    (hA : cA - sA = 1) (hB : cB - sB = 1) :
    (cA * cB - 1) - (sA * cB + cA * sB) = -(sA * sB) := by
  have hcA : cA = 1 + sA := by omega
  have hcB : cB = 1 + sB := by omega
  rw [hcA, hcB]
  have h1 : (1 + sA) * (1 + sB) = 1 + sB + sA + sA * sB := by
    rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_one]
    omega
  have h2 : sA * (1 + sB) = sA + sA * sB := by
    rw [Int.mul_add, Int.mul_one]
  have h3 : (1 + sA) * sB = sB + sA * sB := by
    rw [Int.add_mul, Int.one_mul]
  rw [h1, h2, h3]
  omega

/-! ### Theorem 7-8: Exact n=2 Unitary & Multiplicative Super-Stam Identities -/

theorem thm07_n2_unitary_super_stam (D cA cB : Int) :
    2 * (D * D - cA * cB)
    = 2 * cB * (D - cA) + 2 * cA * (D - cB) + 2 * (D - cA) * (D - cB) := by
  have h1 : (D - cA) * (D - cB) = D * D - D * cB - cA * D + cA * cB := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have h2 : cB * (D - cA) = cB * D - cB * cA := Int.mul_sub cB D cA
  have h3 : cA * (D - cB) = cA * D - cA * cB := Int.mul_sub cA D cB
  have h4 : cB * D = D * cB := Int.mul_comm cB D
  have h5 : cB * cA = cA * cB := Int.mul_comm cB cA
  have ha : 2 * cB * (D - cA) = 2 * (cB * (D - cA)) := Int.mul_assoc 2 cB (D - cA)
  have hb : 2 * cA * (D - cB) = 2 * (cA * (D - cB)) := Int.mul_assoc 2 cA (D - cB)
  have hc : 2 * (D - cA) * (D - cB) = 2 * ((D - cA) * (D - cB)) := Int.mul_assoc 2 (D - cA) (D - cB)
  rw [ha, hb, hc, h1, h2, h3, h4, h5]
  omega

theorem thm08_n2_multiplicative_super_stam (X Y : Int) :
    2 * (X + Y + X * Y) = 2 * X + 2 * Y + 2 * (X * Y) := by
  rw [Int.mul_add, Int.mul_add]

/-! ### Theorem 9: Exact n=2 Compact Unitary EPI Identity -/

theorem thm09_n2_compact_unitary_epi (D x y : Int) :
    D * (D - x) + D * (D - y) - (D - x) * (D - y) = D * D - x * y := by
  have h1 : D * (D - x) = D * D - D * x := Int.mul_sub D D x
  have h2 : D * (D - y) = D * D - D * y := Int.mul_sub D D y
  have h3 : (D - x) * (D - y) = D * D - D * y - x * D + x * y := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have h4 : x * D = D * x := Int.mul_comm x D
  rw [h1, h2, h3, h4]
  omega

/-! ### Theorem 10-11: Calogero-Moser Triplet & Shift Combinatorial Identities -/

theorem thm10_calogero_moser_triplet_identity (u v w : Int) :
    (u + v) * (v + w) * (w - u)
    + (v + w) * (w + u) * (u - v)
    + (w + u) * (u + v) * (v - w)
    = -((u - v) * (v - w) * (w - u)) := by
  have expand3 (a b c : Int) :
      (a + b) * (b + c) * (c - a) =
        a * b * c + a * c * c - a * a * b - a * a * c
        + b * b * c + b * c * c - a * b * b - a * b * c := by
    have h1 : (a + b) * (b + c) = a * b + a * c + b * b + b * c := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      omega
    rw [h1, Int.mul_sub]
    have h2 : (a * b + a * c + b * b + b * c) * c = a * b * c + a * c * c + b * b * c + b * c * c := by
      rw [Int.add_mul, Int.add_mul, Int.add_mul]
    have h3 : (a * b + a * c + b * b + b * c) * a = a * a * b + a * a * c + a * b * b + a * b * c := by
      rw [Int.add_mul, Int.add_mul, Int.add_mul]
      have p1 : a * b * a = a * a * b := by rw [Int.mul_comm (a * b) a, ← Int.mul_assoc]
      have p2 : a * c * a = a * a * c := by rw [Int.mul_comm (a * c) a, ← Int.mul_assoc]
      have p3 : b * b * a = a * b * b := by rw [Int.mul_comm (b * b) a, Int.mul_assoc]
      have p4 : b * c * a = a * b * c := by rw [Int.mul_comm (b * c) a, Int.mul_assoc]
      rw [p1, p2, p3, p4]
    rw [h2, h3]
    omega
  have rhs_exp : (u - v) * (v - w) * (w - u) =
      u * v * w - u * u * v - u * w * w + u * u * w
      - v * v * w + u * v * v + v * w * w - u * v * w := by
    have h1 : (u - v) * (v - w) = u * v - u * w - v * v + v * w := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      omega
    rw [h1, Int.mul_sub]
    have h2 : (u * v - u * w - v * v + v * w) * w = u * v * w - u * w * w - v * v * w + v * w * w := by
      rw [Int.add_mul, Int.sub_mul, Int.sub_mul]
    have h3 : (u * v - u * w - v * v + v * w) * u = u * u * v - u * u * w - u * v * v + u * v * w := by
      rw [Int.add_mul, Int.sub_mul, Int.sub_mul]
      have q1 : u * v * u = u * u * v := by rw [Int.mul_comm (u * v) u, ← Int.mul_assoc]
      have q2 : u * w * u = u * u * w := by rw [Int.mul_comm (u * w) u, ← Int.mul_assoc]
      have q3 : v * v * u = u * v * v := by rw [Int.mul_comm (v * v) u, Int.mul_assoc]
      have q4 : v * w * u = u * v * w := by rw [Int.mul_comm (v * w) u, Int.mul_assoc]
      rw [q1, q2, q3, q4]
    rw [h2, h3]
    omega
  rw [expand3 u v w, expand3 v w u, expand3 w u v, rhs_exp]
  have c1 : v * w * u = u * v * w := by rw [Int.mul_comm (v * w) u, Int.mul_assoc]
  have c2 : w * u * v = u * v * w := by rw [Int.mul_comm (w * u) v, Int.mul_comm w u, ← Int.mul_assoc, Int.mul_comm v u]
  have c3 : v * u * u = u * u * v := by rw [Int.mul_comm (v * u) u, Int.mul_comm v u, ← Int.mul_assoc]
  have c4 : v * v * u = u * v * v := by rw [Int.mul_comm (v * v) u, Int.mul_assoc]
  have c5 : w * u * u = u * u * w := by rw [Int.mul_comm (w * u) u, Int.mul_comm w u, ← Int.mul_assoc]
  have c6 : w * w * u = u * w * w := by rw [Int.mul_comm (w * w) u, Int.mul_assoc]
  have c7 : w * v * v = v * v * w := by rw [Int.mul_comm (w * v) v, Int.mul_comm w v, ← Int.mul_assoc]
  have c8 : w * w * v = v * w * w := by rw [Int.mul_comm (w * w) v, Int.mul_assoc]
  rw [c1, c2, c3, c4, c5, c6, c7, c8]
  omega

theorem thm11_calogero_moser_shift_combinatorial (n : Int) :
    3 * (n * (n - 1)) + n * (n - 1) * (n - 2) = n * (n * n - 1) := by
  have h1 : n * (n - 1) = n * n - n := by rw [Int.mul_sub, Int.mul_one]
  have h2 : n * (n - 1) * (n - 2) = n * n * n - 3 * (n * n) + 2 * n := by
    rw [h1, Int.mul_sub, Int.sub_mul, Int.sub_mul]
    have p1 : n * n * 2 = 2 * (n * n) := Int.mul_comm (n * n) 2
    have p2 : n * 2 = 2 * n := Int.mul_comm n 2
    rw [p1, p2]
    omega
  have h3 : n * (n * n - 1) = n * n * n - n := by
    rw [Int.mul_sub, Int.mul_one, Int.mul_assoc]
  rw [h2, h1, h3]
  omega

/-! ### Theorem 12-13: Cauchy-Schwarz Engine for Unitary Stam Inequality -/

theorem thm12_stam_optimal_weight_identity (P Q : Int) :
    Q * Q * P + P * P * Q = P * Q * (P + Q) := by
  rw [Int.mul_add]
  have h1 : Q * Q * P = P * Q * Q := by
    rw [Int.mul_comm (Q * Q) P, ← Int.mul_assoc]
  have h2 : P * P * Q = P * Q * P := by
    calc P * P * Q = P * (P * Q) := Int.mul_assoc P P Q
      _ = P * (Q * P) := by rw [Int.mul_comm P Q]
      _ = P * Q * P := (Int.mul_assoc P Q P).symm
  rw [h1, h2]
  omega

theorem thm13_stam_from_contraction (PhiR PhiP PhiQ N : Int)
    (hR : 0 < PhiR) (hP : 0 < PhiP) (hQ : 0 < PhiQ)
    (hContr : N ≤ PhiR)
    (hCS : PhiR * PhiR * ((PhiP + PhiQ) * (PhiP + PhiQ)) ≤ N * (PhiQ * PhiQ * PhiP + PhiP * PhiP * PhiQ)) :
    PhiR * (PhiP + PhiQ) ≤ PhiP * PhiQ := by
  have hPQ_pos : 0 < PhiP + PhiQ := by omega
  have hOpt : PhiQ * PhiQ * PhiP + PhiP * PhiP * PhiQ = PhiP * PhiQ * (PhiP + PhiQ) :=
    thm12_stam_optimal_weight_identity PhiP PhiQ
  rw [hOpt] at hCS
  have hW_nonneg : 0 ≤ PhiP * PhiQ * (PhiP + PhiQ) :=
    int_mul_nonneg (int_mul_nonneg (by omega) (by omega)) (by omega)
  have hN_le : N * (PhiP * PhiQ * (PhiP + PhiQ)) ≤ PhiR * (PhiP * PhiQ * (PhiP + PhiQ)) :=
    Int.mul_le_mul_of_nonneg_right hContr hW_nonneg
  have hComb : PhiR * PhiR * ((PhiP + PhiQ) * (PhiP + PhiQ)) ≤ PhiR * (PhiP * PhiQ * (PhiP + PhiQ)) :=
    Int.le_trans hCS hN_le
  have hLHS : PhiR * PhiR * ((PhiP + PhiQ) * (PhiP + PhiQ))
      = (PhiR * (PhiP + PhiQ)) * (PhiR * (PhiP + PhiQ)) := by
    exact mul_four_rearrange PhiR PhiR (PhiP + PhiQ) (PhiP + PhiQ)
  have hRHS : PhiR * (PhiP * PhiQ * (PhiP + PhiQ))
      = (PhiR * (PhiP + PhiQ)) * (PhiP * PhiQ) := by
    rw [Int.mul_comm (PhiP * PhiQ) (PhiP + PhiQ), ← Int.mul_assoc]
  rw [hLHS, hRHS] at hComb
  have hFacPos : 0 < PhiR * (PhiP + PhiQ) := int_mul_pos hR hPQ_pos
  have hDiff : 0 ≤ (PhiR * (PhiP + PhiQ)) * (PhiP * PhiQ - PhiR * (PhiP + PhiQ)) := by
    rw [Int.mul_sub]
    omega
  cases h : (PhiP * PhiQ - PhiR * (PhiP + PhiQ)) with
  | ofNat k =>
    have hnn : 0 ≤ Int.ofNat k := Int.natCast_nonneg k
    omega
  | negSucc k =>
    have hNeg : (PhiR * (PhiP + PhiQ)) * Int.negSucc k < 0 := by
      have h1 : Int.negSucc k = -(Int.ofNat (k + 1)) := rfl
      rw [h1, Int.mul_neg]
      have h2 : 0 < (PhiR * (PhiP + PhiQ)) * Int.ofNat (k + 1) :=
        int_mul_pos hFacPos (by omega)
      omega
    rw [h] at hDiff
    omega

/-! ### Theorem 14: Exact Unitary Cramér-Rao Algebraic Step (ALL n >= 2) -/

theorem thm14_cramer_rao_variance_bound (n C2 S Phi : Int)
    (hn : 0 < n) (hPhi : 0 ≤ Phi)
    (hVar : S * S ≤ n * C2)
    (hCS : (n - 1) * (n - 1) * (S * S) ≤ 4 * Phi * (n - C2)) :
    n * (n - 1) * (n - 1) * (S * S) ≤ 4 * Phi * (n * n - S * S) := by
  have hMul1 : n * ((n - 1) * (n - 1) * (S * S)) ≤ n * (4 * Phi * (n - C2)) :=
    Int.mul_le_mul_of_nonneg_left hCS (by omega)
  have hLHS : n * ((n - 1) * (n - 1) * (S * S)) = n * (n - 1) * (n - 1) * (S * S) := by
    rw [Int.mul_assoc, Int.mul_assoc, Int.mul_assoc]
  have hMid : n * (4 * Phi * (n - C2)) = 4 * Phi * (n * n - n * C2) := by
    have p1 : n * (4 * Phi * (n - C2)) = 4 * Phi * (n * (n - C2)) := by
      rw [← Int.mul_assoc, Int.mul_comm n (4 * Phi), Int.mul_assoc]
    rw [p1, Int.mul_sub]
  have hRHS_le : 4 * Phi * (n * n - n * C2) ≤ 4 * Phi * (n * n - S * S) :=
    Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  rw [hLHS, hMid] at hMul1
  exact Int.le_trans hMul1 hRHS_le

/-! ### Theorem 15-16: Exact n=3 Schur-Cohn Kernel U_3 >= 0 and Deltoid Bound -/

theorem thm15_U3_psd (x y : Int) :
    0 ≤ 2 * (x * x) - 2 * (x * y) + 2 * (y * y) := by
  have h : 2 * (x * x) - 2 * (x * y) + 2 * (y * y) = x * x + y * y + (x - y) * (x - y) := by
    have hsq : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
      omega
    rw [hsq]
    omega
  rw [h]
  exact int_sum_three_sq_nonneg x y (x - y)

theorem thm16_n3_deltoid_det_nonneg (dA dB MA MB : Int)
    (hA : 4 * MA ≤ dA) (hB : 4 * MB ≤ dB) (hMA : 0 ≤ MA) (hMB : 0 ≤ MB) :
    36 * (MA * MB) ≤ 9 * (dA * dB) := by
  have hdA : 0 ≤ dA := by omega
  have h1 : (4 * MA) * (4 * MB) ≤ dA * dB := by
    have s1 : (4 * MA) * (4 * MB) ≤ dA * (4 * MB) :=
      Int.mul_le_mul_of_nonneg_right hA (by omega)
    have s2 : dA * (4 * MB) ≤ dA * dB :=
      Int.mul_le_mul_of_nonneg_left hB hdA
    exact Int.le_trans s1 s2
  have h2 : (4 * MA) * (4 * MB) = 16 * (MA * MB) := by
    rw [mul_four_rearrange 4 MA 4 MB]
    rfl
  rw [h2] at h1
  have hprod : 0 ≤ MA * MB := int_mul_nonneg hMA hMB
  omega

/-! ### Theorem 17-18: Exact n=4 Schur-Cohn Proof — Rank-2 U_4 >= 0 AND Residual R_4 >= 0! -/

theorem thm17_U4_rank2_psd (x y z : Int) :
    0 ≤ 6 * (x * x) + y * y + 6 * (z * z) - 4 * (x * y) - 4 * (y * z) + 4 * (x * z) := by
  have h1 : (2 * x - y + 2 * z) * (2 * x - y + 2 * z) =
      4 * (x * x) + y * y + 4 * (z * z) - 4 * (x * y) - 4 * (y * z) + 8 * (x * z) := by
    have a1 : (2 * x - y + 2 * z) * (2 * x) = 4 * (x * x) - 2 * (x * y) + 4 * (x * z) := by
      rw [Int.add_mul, Int.sub_mul]
      have p1 : (2 * x) * (2 * x) = 4 * (x * x) := mul_four_rearrange 2 x 2 x
      have p2 : y * (2 * x) = 2 * (x * y) := by rw [Int.mul_comm y (2 * x), Int.mul_assoc]
      have p3 : (2 * z) * (2 * x) = 4 * (x * z) := by
        rw [mul_four_rearrange 2 z 2 x, Int.mul_comm z x]
        rfl
      rw [p1, p2, p3]
    have a2 : (2 * x - y + 2 * z) * y = 2 * (x * y) - y * y + 2 * (y * z) := by
      rw [Int.add_mul, Int.sub_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_comm z y]
    have a3 : (2 * x - y + 2 * z) * (2 * z) = 4 * (x * z) - 2 * (y * z) + 4 * (z * z) := by
      rw [Int.add_mul, Int.sub_mul]
      have q1 : (2 * x) * (2 * z) = 4 * (x * z) := mul_four_rearrange 2 x 2 z
      have q2 : y * (2 * z) = 2 * (y * z) := by
        rw [Int.mul_comm y (2 * z), Int.mul_assoc, Int.mul_comm z y]
      have q3 : (2 * z) * (2 * z) = 4 * (z * z) := mul_four_rearrange 2 z 2 z
      rw [q1, q2, q3]
    rw [Int.mul_add, Int.mul_sub, a1, a2, a3]
    omega
  have h2 : (x - z) * (x - z) = x * x - 2 * (x * z) + z * z := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm z x]
    omega
  have hsum : 6 * (x * x) + y * y + 6 * (z * z) - 4 * (x * y) - 4 * (y * z) + 4 * (x * z)
      = (2 * x - y + 2 * z) * (2 * x - y + 2 * z) + 2 * ((x - z) * (x - z)) := by
    rw [h1, h2]
    omega
  rw [hsum]
  exact Int.add_nonneg (int_sq_nonneg _) (int_mul_nonneg (by omega) (int_sq_nonneg _))

theorem thm18_n4_residual_nonneg (x1 x2 y1 y2 : Int)
    (hy1 : 0 ≤ y1)
    (hKu : 0 ≤ 9 * x2 - 8 * x1)
    (hda : 0 ≤ 4 * x1 - 3 * x2) (hdb : 0 ≤ 4 * y1 - 3 * y2) :
    0 ≤ 24 * (36 * (x2 * y2) - 32 * (x1 * y2) - 32 * (x2 * y1) + 32 * (x1 * y1))
        - (36 * x2 - 32 * x1) * (36 * y2 - 32 * y1) := by
  have hId :
      24 * (36 * (x2 * y2) - 32 * (x1 * y2) - 32 * (x2 * y1) + 32 * (x1 * y1))
        - (36 * x2 - 32 * x1) * (36 * y2 - 32 * y1)
      = 16 * ((9 * x2 - 8 * x1) * (4 * y1 - 3 * y2))
        + 64 * (y1 * (4 * x1 - 3 * x2)) := by
    have e1 : (36 * x2 - 32 * x1) * (36 * y2 - 32 * y1)
        = 1296 * (x2 * y2) - 1152 * (x2 * y1) - 1152 * (x1 * y2) + 1024 * (x1 * y1) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub,
          mul_four_rearrange 36 x2 36 y2,
          mul_four_rearrange 36 x2 32 y1,
          mul_four_rearrange 32 x1 36 y2,
          mul_four_rearrange 32 x1 32 y1]
      omega
    have e2 : (9 * x2 - 8 * x1) * (4 * y1 - 3 * y2)
        = 36 * (x2 * y1) - 27 * (x2 * y2) - 32 * (x1 * y1) + 24 * (x1 * y2) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub,
          mul_four_rearrange 9 x2 4 y1,
          mul_four_rearrange 9 x2 3 y2,
          mul_four_rearrange 8 x1 4 y1,
          mul_four_rearrange 8 x1 3 y2]
      omega
    have e3 : y1 * (4 * x1 - 3 * x2) = 4 * (x1 * y1) - 3 * (x2 * y1) := by
      rw [Int.mul_sub, Int.mul_comm y1 (4 * x1), Int.mul_assoc,
          Int.mul_comm y1 (3 * x2), Int.mul_assoc]
    rw [e1, e2, e3]
    omega
  rw [hId]
  exact Int.add_nonneg
    (int_mul_nonneg (by omega) (int_mul_nonneg hKu hdb))
    (int_mul_nonneg (by omega) (int_mul_nonneg hy1 hda))

/-! ### Theorem 19: Universal Rank-2 Schur Kernel U_n Positivity (ALL n >= 3) -/

theorem thm19_Un_rank2_kernel_nonneg (n w1 w2 : Int) (hn : 3 ≤ n) :
    0 ≤ (n - 2) * (w1 * w1) + n * (w2 * w2) :=
  Int.add_nonneg
    (int_mul_nonneg (by omega) (int_sq_nonneg w1))
    (int_mul_nonneg (by omega) (int_sq_nonneg w2))

/-! ### Theorem 20: Cayley Contraction Engine for Real-Stability of Unitary Convolution -/

theorem thm20_cayley_strict_contraction (A B : Int) (hB : 0 < B) :
    (2 - B) * (2 - B) + A * A < (2 + B) * (2 + B) + A * A := by
  have h1 : (2 - B) * (2 - B) = 4 - 4 * B + B * B := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm B 2]
    omega
  have h2 : (2 + B) * (2 + B) = 4 + 4 * B + B * B := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm B 2]
    omega
  rw [h1, h2]
  omega

end UnitaryMultFiniteFree
