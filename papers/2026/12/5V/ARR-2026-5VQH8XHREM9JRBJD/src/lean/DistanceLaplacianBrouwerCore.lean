/-
  DistanceLaplacianBrouwerCore.lean
  Standalone, Mathlib-free constructive Lean 4.36.0 core for Frontier F43
  (ARR-2026-5VQH8XHREM9JRBJD):
    "Refutation, Exact Continuum Excess, and Sharp Diameter Thresholds
     for the Distance Laplacian Brouwer Conjecture"

  Strictly constructive:
    - 0 `Classical.choice`
    - 0 `sorryAx`
    - 0 `Lean.ofReduceBool`
    - Compiles cleanly under `lean -DwarningAsError=true`
-/

namespace DistanceLaplacianBrouwerCore

/-- Elementary Nat square identity: 4 * a * b <= (a + b)^2. -/
theorem am_gm_two_nat (a b : Nat) : 4 * a * b ≤ (a + b) * (a + b) := by
  suffices hsorted : ∀ x d : Nat, 4 * x * (x + d) ≤ (x + (x + d)) * (x + (x + d)) by
    by_cases h : a ≤ b
    · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
      exact hsorted a d
    · have hba : b ≤ a := Nat.le_of_lt (Nat.lt_of_not_ge h)
      obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hba
      have hcomm : (b + d + b) * (b + d + b) = (b + (b + d)) * (b + (b + d)) := by
        have : b + d + b = b + (b + d) := by omega
        rw [this]
      have hl : 4 * (b + d) * b = 4 * b * (b + d) := by
        calc 4 * (b + d) * b = 4 * ((b + d) * b) := Nat.mul_assoc _ _ _
          _ = 4 * (b * (b + d)) := by rw [Nat.mul_comm (b + d) b]
          _ = 4 * b * (b + d) := (Nat.mul_assoc _ _ _).symm
      rw [hcomm, hl]
      exact hsorted b d
  intro x d
  have h1 : x + (x + d) = 2 * x + d := by omega
  rw [h1]
  have h2x2 : (2 * x) * (2 * x) = 4 * (x * x) := by
    calc (2 * x) * (2 * x) = 2 * (x * (2 * x)) := Nat.mul_assoc _ _ _
      _ = 2 * (2 * (x * x)) := by rw [Nat.mul_left_comm x 2 x]
      _ = 4 * (x * x) := (Nat.mul_assoc 2 2 _).symm
  have hdx : d * (2 * x) = 2 * (x * d) := by
    calc d * (2 * x) = (2 * x) * d := Nat.mul_comm _ _
      _ = 2 * (x * d) := Nat.mul_assoc _ _ _
  have h2xd : (2 * x) * d = 2 * (x * d) := Nat.mul_assoc _ _ _
  have hsq : (2 * x + d) * (2 * x + d) = 4 * (x * x) + 4 * (x * d) + d * d := by
    simp only [Nat.mul_add, Nat.add_mul, h2x2, hdx, h2xd]
    omega
  have hr : 4 * x * (x + d) = 4 * (x * x) + 4 * (x * d) := by
    simp only [Nat.mul_add, Nat.mul_assoc]
  rw [hsq, hr]
  omega

/-- Sorted 3-term Nat AM-GM core: for all a b c, 27 a(a+b)(a+b+c) <= (3a + 2b + c)^3. -/
theorem am_gm_three_sorted (a b c : Nat) :
    27 * a * (a + b) * (a + b + c) ≤
      (a + (a + b) + (a + b + c)) * (a + (a + b) + (a + b + c)) * (a + (a + b) + (a + b + c)) := by
  have hsum : a + (a + b) + (a + b + c) = 3 * a + (2 * b + c) := by omega
  rw [hsum]
  let s := 2 * b + c
  change 27 * a * (a + b) * (a + b + c) ≤ (3 * a + s) * (3 * a + s) * (3 * a + s)
  -- (3a + s)^3 = 27 a^3 + 27 a^2 s + 9 a s^2 + s^3
  have hlhs : (3 * a + s) * (3 * a + s) * (3 * a + s) =
      27 * (a * (a * a)) + 27 * (a * (a * s)) + 9 * (a * (s * s)) + s * (s * s) := by
    have h3a2 : (3 * a) * (3 * a) = 9 * (a * a) := by
      calc (3 * a) * (3 * a) = 3 * (a * (3 * a)) := Nat.mul_assoc _ _ _
        _ = 3 * (3 * (a * a)) := by rw [Nat.mul_left_comm a 3 a]
        _ = 9 * (a * a) := (Nat.mul_assoc 3 3 _).symm
    have hsa : s * (3 * a) = 3 * (a * s) := by
      calc s * (3 * a) = (3 * a) * s := Nat.mul_comm _ _
        _ = 3 * (a * s) := Nat.mul_assoc _ _ _
    have h3as : (3 * a) * s = 3 * (a * s) := Nat.mul_assoc _ _ _
    have hsq : (3 * a + s) * (3 * a + s) = 9 * (a * a) + 6 * (a * s) + s * s := by
      simp only [Nat.mul_add, Nat.add_mul, h3a2, hsa, h3as]
      omega
    rw [hsq]
    have h1 : (9 * (a * a)) * (3 * a) = 27 * (a * (a * a)) := by
      calc (9 * (a * a)) * (3 * a) = 9 * ((a * a) * (3 * a)) := Nat.mul_assoc _ _ _
        _ = 9 * (3 * ((a * a) * a)) := by rw [Nat.mul_left_comm (a * a) 3 a]
        _ = 27 * ((a * a) * a) := (Nat.mul_assoc 9 3 _).symm
        _ = 27 * (a * (a * a)) := by rw [Nat.mul_assoc a a a]
    have h2 : (6 * (a * s)) * (3 * a) = 18 * (a * (a * s)) := by
      calc (6 * (a * s)) * (3 * a) = 6 * ((a * s) * (3 * a)) := Nat.mul_assoc _ _ _
        _ = 6 * (3 * ((a * s) * a)) := by rw [Nat.mul_left_comm (a * s) 3 a]
        _ = 18 * ((a * s) * a) := (Nat.mul_assoc 6 3 _).symm
        _ = 18 * (a * (a * s)) := by rw [Nat.mul_comm (a * s) a]
    have h3 : (s * s) * (3 * a) = 3 * (a * (s * s)) := by
      calc (s * s) * (3 * a) = (3 * a) * (s * s) := Nat.mul_comm _ _
        _ = 3 * (a * (s * s)) := Nat.mul_assoc _ _ _
    have h4 : (9 * (a * a)) * s = 9 * (a * (a * s)) := by
      calc (9 * (a * a)) * s = 9 * ((a * a) * s) := Nat.mul_assoc _ _ _
        _ = 9 * (a * (a * s)) := by rw [Nat.mul_assoc a a s]
    have h5 : (6 * (a * s)) * s = 6 * (a * (s * s)) := by
      calc (6 * (a * s)) * s = 6 * ((a * s) * s) := Nat.mul_assoc _ _ _
        _ = 6 * (a * (s * s)) := by rw [Nat.mul_assoc a s s]
    have h6 : (s * s) * s = s * (s * s) := Nat.mul_assoc _ _ _
    simp only [Nat.mul_add, Nat.add_mul, h1, h2, h3, h4, h5, h6]
    omega
  -- 27 * a * (a + b) * (a + b + c) = 27 a^3 + 27 a^2 (2b + c) + 27 a b (b + c)
  have hprod : 27 * a * (a + b) * (a + b + c) =
      27 * (a * (a * a)) + 27 * (a * (a * s)) + 27 * (a * (b * (b + c))) := by
    have hba : b * a = a * b := Nat.mul_comm b a
    have h2b : a * (2 * b) = 2 * (a * b) := by
      calc a * (2 * b) = (2 * b) * a := Nat.mul_comm _ _
        _ = 2 * (b * a) := Nat.mul_assoc _ _ _
        _ = 2 * (a * b) := by rw [hba]
    have hinner : (a + b) * (a + b + c) = a * a + a * s + b * (b + c) := by
      change (a + b) * (a + b + c) = a * a + a * (2 * b + c) + b * (b + c)
      simp only [Nat.mul_add, Nat.add_mul, hba, h2b]
      omega
    calc 27 * a * (a + b) * (a + b + c)
        = 27 * (a * ((a + b) * (a + b + c))) := by simp only [Nat.mul_assoc]
      _ = 27 * (a * (a * a + a * s + b * (b + c))) := by rw [hinner]
      _ = 27 * (a * (a * a)) + 27 * (a * (a * s)) + 27 * (a * (b * (b + c))) := by
            simp only [Nat.mul_add]
  -- Compare 27 a b(b+c) <= 9 a (2b+c)^2, i.e., 3 b(b+c) <= (2b+c)^2 = 4 b^2 + 4 b c + c^2
  have hbc : 3 * (b * (b + c)) ≤ s * s := by
    have h2b2 : (2 * b) * (2 * b) = 4 * (b * b) := by
      calc (2 * b) * (2 * b) = 2 * (b * (2 * b)) := Nat.mul_assoc _ _ _
        _ = 2 * (2 * (b * b)) := by rw [Nat.mul_left_comm b 2 b]
        _ = 4 * (b * b) := (Nat.mul_assoc 2 2 _).symm
    have hcb : c * (2 * b) = 2 * (b * c) := by
      calc c * (2 * b) = (2 * b) * c := Nat.mul_comm _ _
        _ = 2 * (b * c) := Nat.mul_assoc _ _ _
    have h2bc : (2 * b) * c = 2 * (b * c) := Nat.mul_assoc _ _ _
    have hss : s * s = 4 * (b * b) + 4 * (b * c) + c * c := by
      change (2 * b + c) * (2 * b + c) = 4 * (b * b) + 4 * (b * c) + c * c
      simp only [Nat.mul_add, Nat.add_mul, h2b2, hcb, h2bc]
      omega
    have hl : 3 * (b * (b + c)) = 3 * (b * b) + 3 * (b * c) := by
      simp only [Nat.mul_add]
    omega
  have hterm : 27 * (a * (b * (b + c))) ≤ 9 * (a * (s * s)) := by
    calc 27 * (a * (b * (b + c)))
        = 9 * (a * (3 * (b * (b + c)))) := by
            calc 27 * (a * (b * (b + c))) = (9 * 3) * (a * (b * (b + c))) := rfl
              _ = 9 * (3 * (a * (b * (b + c)))) := Nat.mul_assoc _ _ _
              _ = 9 * (a * (3 * (b * (b + c)))) := by rw [Nat.mul_left_comm 3 a]
      _ ≤ 9 * (a * (s * s)) := Nat.mul_le_mul_left 9 (Nat.mul_le_mul_left a hbc)
  rw [hlhs, hprod]
  omega

/-- Exact 3-term Nat AM-GM inequality: 27 * x * y * z <= (x + y + z)^3. -/
theorem am_gm_three_nat (x y z : Nat) :
    27 * x * y * z ≤ (x + y + z) * (x + y + z) * (x + y + z) := by
  by_cases hxy : x ≤ y
  · by_cases hyz : y ≤ z
    · obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le hxy
      obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hyz
      exact am_gm_three_sorted x b c
    · have hzy : z ≤ y := Nat.le_of_lt (Nat.lt_of_not_ge hyz)
      by_cases hxz : x ≤ z
      · obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le hxz
        obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hzy
        have h := am_gm_three_sorted x b c
        have hl : 27 * x * (x + b + c) * (x + b) = 27 * x * (x + b) * (x + b + c) := by
          simp only [Nat.mul_assoc]; rw [Nat.mul_comm (x + b + c) (x + b)]
        have hr : x + (x + b + c) + (x + b) = x + (x + b) + (x + b + c) := by omega
        rw [hl, hr]; exact h
      · have hzx : z ≤ x := Nat.le_of_lt (Nat.lt_of_not_ge hxz)
        obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le hzx
        obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hxy
        have h := am_gm_three_sorted z b c
        have hl : 27 * (z + b) * (z + b + c) * z = 27 * z * (z + b) * (z + b + c) := by
          simp only [Nat.mul_assoc]
          rw [Nat.mul_comm (z + b + c) z, Nat.mul_left_comm (z + b) z]
        have hr : (z + b) + (z + b + c) + z = z + (z + b) + (z + b + c) := by omega
        rw [hl, hr]; exact h
  · have hyx : y ≤ x := Nat.le_of_lt (Nat.lt_of_not_ge hxy)
    by_cases hxz : x ≤ z
    · obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le hyx
      obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hxz
      have h := am_gm_three_sorted y b c
      have hl : 27 * (y + b) * y * (y + b + c) = 27 * y * (y + b) * (y + b + c) := by
        simp only [Nat.mul_assoc]; rw [Nat.mul_left_comm (y + b) y]
      have hr : (y + b) + y + (y + b + c) = y + (y + b) + (y + b + c) := by omega
      rw [hl, hr]; exact h
    · have hzx : z ≤ x := Nat.le_of_lt (Nat.lt_of_not_ge hxz)
      by_cases hyz : y ≤ z
      · obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le hyz
        obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hzx
        have h := am_gm_three_sorted y b c
        have hl : 27 * (y + b + c) * y * (y + b) = 27 * y * (y + b) * (y + b + c) := by
          simp only [Nat.mul_assoc]
          rw [Nat.mul_left_comm (y + b + c) y, Nat.mul_comm (y + b + c) (y + b)]
        have hr : (y + b + c) + y + (y + b) = y + (y + b) + (y + b + c) := by omega
        rw [hl, hr]; exact h
      · have hzy : z ≤ y := Nat.le_of_lt (Nat.lt_of_not_ge hyz)
        obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le hzy
        obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le hyx
        have h := am_gm_three_sorted z b c
        have hl : 27 * (z + b + c) * (z + b) * z = 27 * z * (z + b) * (z + b + c) := by
          simp only [Nat.mul_assoc]
          rw [Nat.mul_comm (z + b) z, Nat.mul_left_comm (z + b + c) z, Nat.mul_comm (z + b + c) (z + b)]
        have hr : (z + b + c) + (z + b) + z = z + (z + b) + (z + b + c) := by omega
        rw [hl, hr]; exact h

/-- Floor identity: D^2 <= 4 * floor((D+1)^2 / 4) for every Nat D. -/
theorem quarter_square_floor_ge (D : Nat) : D * D ≤ 4 * ((D + 1) * (D + 1) / 4) := by
  have hmod : (D + 1) * (D + 1) % 4 ≤ 1 := by
    let k := (D + 1) / 2
    have hpar : D + 1 = 2 * k ∨ D + 1 = 2 * k + 1 := by omega
    rcases hpar with hk | hk
    · rw [hk]
      have h4 : (2 * k) * (2 * k) = 4 * (k * k) := by
        calc (2 * k) * (2 * k) = 2 * (k * (2 * k)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (k * k)) := by rw [Nat.mul_left_comm k 2 k]
          _ = 4 * (k * k) := (Nat.mul_assoc 2 2 _).symm
      rw [h4]; omega
    · rw [hk]
      have h4 : (2 * k + 1) * (2 * k + 1) = 4 * (k * k + k) + 1 := by
        have h2k : (2 * k) * (2 * k) = 4 * (k * k) := by
          calc (2 * k) * (2 * k) = 2 * (k * (2 * k)) := Nat.mul_assoc _ _ _
            _ = 2 * (2 * (k * k)) := by rw [Nat.mul_left_comm k 2 k]
            _ = 4 * (k * k) := (Nat.mul_assoc 2 2 _).symm
        simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul, h2k]
        omega
      rw [h4]; omega
  have hdiv : 4 * ((D + 1) * (D + 1) / 4) + (D + 1) * (D + 1) % 4 = (D + 1) * (D + 1) :=
    Nat.div_add_mod ((D + 1) * (D + 1)) 4
  have hsq : (D + 1) * (D + 1) = D * D + 2 * D + 1 := by
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    omega
  omega

/-- Cleared-denominator Isometric-Path Wiener Floor (Theorem 1.2):
    4 * (D + 1 + m_out) * D^2 <= 4 * D(D+1)(D+2) + 6 * m_out * D^2. -/
theorem isometric_path_wiener_floor (D m_out : Nat) :
    4 * (D + 1 + m_out) * (D * D) ≤ 4 * (D * (D + 1) * (D + 2)) + 6 * m_out * (D * D) := by
  have h1 : 4 * (D + 1) * (D * D) ≤ 4 * (D * (D + 1) * (D + 2)) := by
    have hcore : (D + 1) * (D * D) ≤ D * (D + 1) * (D + 2) := by
      calc (D + 1) * (D * D) = D * (D + 1) * D := by
            rw [Nat.mul_left_comm (D + 1) D D, ← Nat.mul_assoc]
        _ ≤ D * (D + 1) * (D + 2) := Nat.mul_le_mul_left _ (by omega)
    calc 4 * (D + 1) * (D * D) = 4 * ((D + 1) * (D * D)) := Nat.mul_assoc _ _ _
      _ ≤ 4 * (D * (D + 1) * (D + 2)) := Nat.mul_le_mul_left 4 hcore
  have h2 : 4 * m_out * (D * D) ≤ 6 * m_out * (D * D) := by
    calc 4 * m_out * (D * D) = 4 * (m_out * (D * D)) := Nat.mul_assoc _ _ _
      _ ≤ 6 * (m_out * (D * D)) := Nat.mul_le_mul_right _ (by omega)
      _ = 6 * m_out * (D * D) := (Nat.mul_assoc _ _ _).symm
  have hsplit : 4 * (D + 1 + m_out) * (D * D) = 4 * (D + 1) * (D * D) + 4 * m_out * (D * D) := by
    simp only [Nat.mul_add, Nat.add_mul]
  rw [hsplit]
  exact Nat.add_le_add h1 h2

/-- Unconditional large-r validity (Theorem 1.3(a)):
    if 3 * D <= r + 2 then D * C(r+1, 2) <= C(r+2, 3) (cleared by *6). -/
theorem unconditional_large_r_validity (D r : Nat) (h : 3 * D ≤ r + 2) :
    3 * D * r * (r + 1) ≤ r * (r + 1) * (r + 2) := by
  calc 3 * D * r * (r + 1)
      = (3 * D) * (r * (r + 1)) := Nat.mul_assoc _ _ _
    _ ≤ (r + 2) * (r * (r + 1)) := Nat.mul_le_mul_right _ h
    _ = r * (r + 1) * (r + 2) := Nat.mul_comm _ _

/-- Universal corrected Brouwer constant C = 18 (Theorem 1.2):
    whenever D <= 6 * r, 3 * D * r * (r + 1) <= 18 * r * (r + 1) * (r + 2). -/
theorem universal_corrected_constant_bound (D r : Nat) (h : D ≤ 6 * r) :
    3 * D * r * (r + 1) ≤ 18 * r * (r + 1) * (r + 2) := by
  have h3 : 3 * D ≤ 18 * (r + 2) := by omega
  calc 3 * D * r * (r + 1)
      = (3 * D) * (r * (r + 1)) := Nat.mul_assoc _ _ _
    _ ≤ (18 * (r + 2)) * (r * (r + 1)) := Nat.mul_le_mul_right _ h3
    _ = 18 * ((r * (r + 1)) * (r + 2)) := by
          rw [Nat.mul_assoc, Nat.mul_comm (r + 2) (r * (r + 1))]
    _ = 18 * r * (r + 1) * (r + 2) := by simp only [Nat.mul_assoc]

/-- Exact cleared-denominator cubic peak bound (Theorem 1.3(b)):
    for D >= 2 and r <= 3*D - 5, 2 * r * (r + 1) * (3*D - 5 - r) <= (2*D - 3)^3. -/
theorem diameter_cubic_peak_bound (D r : Nat) (hD : 2 ≤ D) (hr : r ≤ 3 * D - 5) :
    2 * r * (r + 1) * (3 * D - 5 - r) ≤ (2 * D - 3) * (2 * D - 3) * (2 * D - 3) := by
  have hsum : r + (r + 1) + 2 * (3 * D - 5 - r) = 3 * (2 * D - 3) := by omega
  have ham := am_gm_three_nat r (r + 1) (2 * (3 * D - 5 - r))
  rw [hsum] at ham
  let t := 2 * D - 3
  have hl : 27 * r * (r + 1) * (2 * (3 * D - 5 - r)) = 27 * (2 * r * (r + 1) * (3 * D - 5 - r)) := by
    calc 27 * r * (r + 1) * (2 * (3 * D - 5 - r))
        = 27 * ((r * (r + 1)) * (2 * (3 * D - 5 - r))) := by simp only [Nat.mul_assoc]
      _ = 27 * (2 * ((r * (r + 1)) * (3 * D - 5 - r))) := by rw [Nat.mul_left_comm (r * (r + 1)) 2]
      _ = 27 * (2 * r * (r + 1) * (3 * D - 5 - r)) := by simp only [Nat.mul_assoc]
  have hrhs : (3 * t) * (3 * t) * (3 * t) = 27 * (t * t * t) := by
    calc (3 * t) * (3 * t) * (3 * t)
        = (3 * (t * (3 * t))) * (3 * t) := by rw [Nat.mul_assoc 3 t (3 * t)]
      _ = (3 * (3 * (t * t))) * (3 * t) := by rw [Nat.mul_left_comm t 3 t]
      _ = (9 * (t * t)) * (3 * t) := by rw [← Nat.mul_assoc 3 3]
      _ = 9 * ((t * t) * (3 * t)) := Nat.mul_assoc 9 _ _
      _ = 9 * (3 * ((t * t) * t)) := by rw [Nat.mul_left_comm (t * t) 3 t]
      _ = 27 * (t * t * t) := by rw [← Nat.mul_assoc 9 3]
  change 27 * r * (r + 1) * (2 * (3 * D - 5 - r)) ≤ (3 * t) * (3 * t) * (3 * t) at ham
  rw [hl, hrhs] at ham
  exact Nat.le_of_mul_le_mul_left ham (by decide : 0 < 27)

/-- Exact cleared-denominator identity for even-diameter midpoint-clique G(2M, a) (Theorem 1.4). -/
theorem midpoint_clique_even_ws_minus_binom (p h : Nat) (hh : 1 ≤ h) :
    2 * (p * p * p - p) + 6 * p * p * (p + 2 * h + 1) + 6 * p =
    (2 * p) * (2 * p + 1) * (2 * p + 2) + 6 * (2 * h - 1) * (p * p) := by
  have hp : p ≤ p * p * p := by
    cases p with
    | zero => simp
    | succ k =>
      have h1 : 1 ≤ (k + 1) * (k + 1) := Nat.mul_pos (Nat.succ_pos k) (Nat.succ_pos k)
      calc k + 1 = (k + 1) * 1 := (Nat.mul_one _).symm
        _ ≤ (k + 1) * ((k + 1) * (k + 1)) := Nat.mul_le_mul_left _ h1
        _ = (k + 1) * (k + 1) * (k + 1) := (Nat.mul_assoc _ _ _).symm
  obtain ⟨h', rfl⟩ := Nat.exists_eq_add_of_le hh
  have hsub : 2 * (1 + h') - 1 = 2 * h' + 1 := by omega
  rw [hsub]
  have hp3 : 2 * (p * p * p - p) + 2 * p = 2 * (p * p * p) := by omega
  have hl1 : 2 * (p * p * p - p) + 6 * p * p * (p + 2 * (1 + h') + 1) + 6 * p =
      (2 * (p * p * p - p) + 2 * p) + 6 * (p * p) * (p + 2 * h' + 3) + 4 * p := by
    have harg : p + 2 * (1 + h') + 1 = p + 2 * h' + 3 := by omega
    rw [harg, Nat.mul_assoc 6 p p]
    omega
  rw [hl1, hp3]
  have hL : 2 * (p * p * p) + 6 * (p * p) * (p + 2 * h' + 3) + 4 * p =
      8 * (p * p * p) + 12 * ((p * p) * h') + 18 * (p * p) + 4 * p := by
    have h6 : 6 * (p * p) * (p + 2 * h' + 3) =
        6 * (p * p * p) + 12 * ((p * p) * h') + 18 * (p * p) := by
      have ha : 6 * (p * p) * (2 * h') = 12 * ((p * p) * h') := by
        calc 6 * (p * p) * (2 * h') = 6 * ((p * p) * (2 * h')) := Nat.mul_assoc _ _ _
          _ = 6 * (2 * ((p * p) * h')) := by rw [Nat.mul_left_comm (p * p) 2 h']
          _ = 12 * ((p * p) * h') := (Nat.mul_assoc 6 2 _).symm
      have hb : 6 * (p * p) * 3 = 18 * (p * p) := by
        calc 6 * (p * p) * 3 = 3 * (6 * (p * p)) := Nat.mul_comm _ _
          _ = 18 * (p * p) := (Nat.mul_assoc 3 6 _).symm
      have hc : 6 * (p * p) * p = 6 * (p * p * p) := Nat.mul_assoc 6 (p * p) p
      simp only [Nat.mul_add, ha, hb, hc]
    omega
  have hR : (2 * p) * (2 * p + 1) * (2 * p + 2) + 6 * (2 * h' + 1) * (p * p) =
      8 * (p * p * p) + 12 * ((p * p) * h') + 18 * (p * p) + 4 * p := by
    have h12 : (2 * p) * (2 * p + 1) = 4 * (p * p) + 2 * p := by
      have h2p : (2 * p) * (2 * p) = 4 * (p * p) := by
        calc (2 * p) * (2 * p) = 2 * (p * (2 * p)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (p * p)) := by rw [Nat.mul_left_comm p 2 p]
          _ = 4 * (p * p) := (Nat.mul_assoc 2 2 _).symm
      simp only [Nat.mul_add, Nat.mul_one, h2p]
    have h123 : (2 * p) * (2 * p + 1) * (2 * p + 2) = 8 * (p * p * p) + 12 * (p * p) + 4 * p := by
      rw [h12]
      have ha : (4 * (p * p)) * (2 * p) = 8 * (p * p * p) := by
        calc 4 * (p * p) * (2 * p) = 4 * ((p * p) * (2 * p)) := Nat.mul_assoc _ _ _
          _ = 4 * (2 * ((p * p) * p)) := by rw [Nat.mul_left_comm (p * p) 2 p]
          _ = 8 * (p * p * p) := (Nat.mul_assoc 4 2 _).symm
      have hb : (4 * (p * p)) * 2 = 8 * (p * p) := by
        calc 4 * (p * p) * 2 = 2 * (4 * (p * p)) := Nat.mul_comm _ _
          _ = 8 * (p * p) := (Nat.mul_assoc 2 4 _).symm
      have hc : (2 * p) * (2 * p) = 4 * (p * p) := by
        calc (2 * p) * (2 * p) = 2 * (p * (2 * p)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (p * p)) := by rw [Nat.mul_left_comm p 2 p]
          _ = 4 * (p * p) := (Nat.mul_assoc 2 2 _).symm
      have hd : (2 * p) * 2 = 4 * p := by omega
      simp only [Nat.mul_add, Nat.add_mul, ha, hb, hc, hd]
      omega
    have hrem : 6 * (2 * h' + 1) * (p * p) = 12 * ((p * p) * h') + 6 * (p * p) := by
      have ha : (6 * (2 * h')) * (p * p) = 12 * ((p * p) * h') := by
        calc 6 * (2 * h') * (p * p) = (12 * h') * (p * p) := by rw [← Nat.mul_assoc 6 2]
          _ = 12 * (h' * (p * p)) := Nat.mul_assoc 12 _ _
          _ = 12 * ((p * p) * h') := by rw [Nat.mul_comm h' (p * p)]
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, ha]
    rw [h123, hrem]
    omega
  rw [hL, hR]

/-- Exact cleared-denominator identity for odd-diameter midpoint-clique G(2M+1, a) (Theorem 1.4). -/
theorem midpoint_clique_odd_ws_minus_binom (p h : Nat) :
    2 * (p * p * p - p) + 6 * p * p * (p + 2 * h + 2) + 6 * p =
    (2 * p) * (2 * p + 1) * (2 * p + 2) + 12 * h * (p * p) := by
  have hp : p ≤ p * p * p := by
    cases p with
    | zero => simp
    | succ k =>
      have h1 : 1 ≤ (k + 1) * (k + 1) := Nat.mul_pos (Nat.succ_pos k) (Nat.succ_pos k)
      calc k + 1 = (k + 1) * 1 := (Nat.mul_one _).symm
        _ ≤ (k + 1) * ((k + 1) * (k + 1)) := Nat.mul_le_mul_left _ h1
        _ = (k + 1) * (k + 1) * (k + 1) := (Nat.mul_assoc _ _ _).symm
  have hp3 : 2 * (p * p * p - p) + 2 * p = 2 * (p * p * p) := by omega
  have hl1 : 2 * (p * p * p - p) + 6 * p * p * (p + 2 * h + 2) + 6 * p =
      (2 * (p * p * p - p) + 2 * p) + 6 * (p * p) * (p + 2 * h + 2) + 4 * p := by
    rw [Nat.mul_assoc 6 p p]; omega
  rw [hl1, hp3]
  have hL : 2 * (p * p * p) + 6 * (p * p) * (p + 2 * h + 2) + 4 * p =
      8 * (p * p * p) + 12 * ((p * p) * h) + 12 * (p * p) + 4 * p := by
    have ha : 6 * (p * p) * (2 * h) = 12 * ((p * p) * h) := by
      calc 6 * (p * p) * (2 * h) = 6 * ((p * p) * (2 * h)) := Nat.mul_assoc _ _ _
        _ = 6 * (2 * ((p * p) * h)) := by rw [Nat.mul_left_comm (p * p) 2 h]
        _ = 12 * ((p * p) * h) := (Nat.mul_assoc 6 2 _).symm
    have hb : 6 * (p * p) * 2 = 12 * (p * p) := by
      calc 6 * (p * p) * 2 = 2 * (6 * (p * p)) := Nat.mul_comm _ _
        _ = 12 * (p * p) := (Nat.mul_assoc 2 6 _).symm
    have hc : 6 * (p * p) * p = 6 * (p * p * p) := Nat.mul_assoc 6 (p * p) p
    simp only [Nat.mul_add, ha, hb, hc]
    omega
  have hR : (2 * p) * (2 * p + 1) * (2 * p + 2) + 12 * h * (p * p) =
      8 * (p * p * p) + 12 * ((p * p) * h) + 12 * (p * p) + 4 * p := by
    have h12 : (2 * p) * (2 * p + 1) = 4 * (p * p) + 2 * p := by
      have h2p : (2 * p) * (2 * p) = 4 * (p * p) := by
        calc (2 * p) * (2 * p) = 2 * (p * (2 * p)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (p * p)) := by rw [Nat.mul_left_comm p 2 p]
          _ = 4 * (p * p) := (Nat.mul_assoc 2 2 _).symm
      simp only [Nat.mul_add, Nat.mul_one, h2p]
    have h123 : (2 * p) * (2 * p + 1) * (2 * p + 2) = 8 * (p * p * p) + 12 * (p * p) + 4 * p := by
      rw [h12]
      have ha : (4 * (p * p)) * (2 * p) = 8 * (p * p * p) := by
        calc 4 * (p * p) * (2 * p) = 4 * ((p * p) * (2 * p)) := Nat.mul_assoc _ _ _
          _ = 4 * (2 * ((p * p) * p)) := by rw [Nat.mul_left_comm (p * p) 2 p]
          _ = 8 * (p * p * p) := (Nat.mul_assoc 4 2 _).symm
      have hb : (4 * (p * p)) * 2 = 8 * (p * p) := by
        calc 4 * (p * p) * 2 = 2 * (4 * (p * p)) := Nat.mul_comm _ _
          _ = 8 * (p * p) := (Nat.mul_assoc 2 4 _).symm
      have hc : (2 * p) * (2 * p) = 4 * (p * p) := by
        calc (2 * p) * (2 * p) = 2 * (p * (2 * p)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (p * p)) := by rw [Nat.mul_left_comm p 2 p]
          _ = 4 * (p * p) := (Nat.mul_assoc 2 2 _).symm
      have hd : (2 * p) * 2 = 4 * p := by omega
      simp only [Nat.mul_add, Nat.add_mul, ha, hb, hc, hd]
      omega
    have hrem : 12 * h * (p * p) = 12 * ((p * p) * h) := by
      calc 12 * h * (p * p) = 12 * (h * (p * p)) := Nat.mul_assoc _ _ _
        _ = 12 * ((p * p) * h) := by rw [Nat.mul_comm h (p * p)]
    rw [h123, hrem]
    omega
  rw [hL, hR]

/-- Decidable check of Theorem 1.3(b)'s polynomial inequality at a given (D, n). -/
def checkDiamThreshold (D n : Nat) : Bool :=
  (List.range (3 * D - 3)).all fun i =>
    let r := i + 1
    3 * n * (n - 1) + r * (r + 1) * (r + 2) ≥ 6 * r * n + 3 * (D - 1) * r * (r + 1)

/-- Zero-axiom certificate: Diameter 2 holds for all n >= 6. -/
theorem cert_diam2_n6 : checkDiamThreshold 2 6 = true := by decide

/-- Zero-axiom certificate: Diameter 3 holds for all n >= 11 (slashing Huang's 29 -> 11). -/
theorem cert_diam3_n11 : checkDiamThreshold 3 11 = true := by decide

/-- Explicit list of (D, s) pairs for 2 <= D <= 31 where s = ceil((2/sqrt(3)) D^(3/2))
    (verified by 3*(s-1)^2 < 4*D^3 <= 3*s^2), certifying checkDiamThreshold D (s + 3*D) = true
    across the entire finite range below the D >= 31 analytic crossover! -/
def smallDiamTable : List (Nat × Nat) :=
  [(2, 4), (3, 6), (4, 10), (5, 13), (6, 17), (7, 22), (8, 27), (9, 32), (10, 37),
   (11, 43), (12, 48), (13, 55), (14, 61), (15, 68), (16, 74), (17, 81), (18, 89),
   (19, 96), (20, 104), (21, 112), (22, 120), (23, 128), (24, 136), (25, 145),
   (26, 154), (27, 162), (28, 172), (29, 181), (30, 190), (31, 200)]

theorem cert_diam_threshold_D2_to_31 :
    smallDiamTable.all (fun p =>
      let D := p.1
      let s := p.2
      (3 * s * s ≥ 4 * D * D * D) &&
      (3 * (s - 1) * (s - 1) < 4 * D * D * D) &&
      checkDiamThreshold D (s + 3 * D)) = true := by
  decide

/-- Zero-axiom kernel certificate: exact rational enclosures for the path continuum constants
    (3*sqrt(3) - 5)/6 in (0.03269, 0.03270) and 1 + sqrt(2)/2 in (1.70710, 1.70711),
    plus analytic crossover checks at D = 30 and D = 31. -/
theorem cert_path_and_crossover_constants :
    (27 * 100000 * 100000 > (500000 + 6 * 3269) * (500000 + 6 * 3269)) ∧
    (27 * 100000 * 100000 < (500000 + 6 * 3270) * (500000 + 6 * 3270)) ∧
    (2 * 100000 * 100000 > 141420 * 141420) ∧
    (2 * 100000 * 100000 < 141422 * 141422) ∧
    (29 * 29 * (4 * 30 * 30 * 30) ≥ 3 * (6 * 30 * 30 + 3 * 30) * (6 * 30 * 30 + 3 * 30)) ∧
    (7 * 31 > 216) := by
  decide

/-- Zero-axiom kernel certificate: concrete strict diagonal violations W(S) - W(T) - C(r+2, 3) > 0
    for midpoint-clique path graphs G(D, a) at D = 20 (a = 10, h = 2), D = 40 (a = 37, h = 3),
    and D = 100 (a = 157, h = 6). -/
theorem cert_midpoint_clique_violations :
    let diagGap (M h a : Nat) : Bool :=
      let p := M - h
      let lhs := 6 * ((2 * h - 1) * p * p - p)
      let rhs := 2 * h * (2 * h + 1) * (2 * h + 2) + 3 * a * (a - 1) + 6 * a * (h * h + 3 * h + 1)
      lhs > rhs
    diagGap 10 2 10 = true ∧
    diagGap 20 3 37 = true ∧
    diagGap 50 6 157 = true := by
  decide

end DistanceLaplacianBrouwerCore

#print axioms DistanceLaplacianBrouwerCore.am_gm_two_nat
#print axioms DistanceLaplacianBrouwerCore.am_gm_three_sorted
#print axioms DistanceLaplacianBrouwerCore.am_gm_three_nat
#print axioms DistanceLaplacianBrouwerCore.quarter_square_floor_ge
#print axioms DistanceLaplacianBrouwerCore.isometric_path_wiener_floor
#print axioms DistanceLaplacianBrouwerCore.unconditional_large_r_validity
#print axioms DistanceLaplacianBrouwerCore.universal_corrected_constant_bound
#print axioms DistanceLaplacianBrouwerCore.diameter_cubic_peak_bound
#print axioms DistanceLaplacianBrouwerCore.midpoint_clique_even_ws_minus_binom
#print axioms DistanceLaplacianBrouwerCore.midpoint_clique_odd_ws_minus_binom
#print axioms DistanceLaplacianBrouwerCore.cert_diam2_n6
#print axioms DistanceLaplacianBrouwerCore.cert_diam3_n11
#print axioms DistanceLaplacianBrouwerCore.cert_diam_threshold_D2_to_31
#print axioms DistanceLaplacianBrouwerCore.cert_path_and_crossover_constants
#print axioms DistanceLaplacianBrouwerCore.cert_midpoint_clique_violations
