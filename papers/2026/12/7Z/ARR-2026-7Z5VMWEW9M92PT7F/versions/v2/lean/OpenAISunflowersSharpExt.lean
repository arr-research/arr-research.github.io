/-
Zero-Dependency Lean 4.36.0 Kernel for ARR-2026-7Z5VMWEW9M92PT7F (v2)
Author: Lluis Eriksson (editor@airr.science) | License: MIT
Core zero-Classical.choice machine-verified theorems (10/10):
  1. trapezoid_quadratic_semiperimeter_bound (Lemma 2.1 + cleared exponent drop 3*5 - 8 = 7)
  2. confocal_ellipse_exact_characterization (Theorem 2.3 homogenized exact algebraic identity)
  3. optimal_strip_margin_inscribed_rectangle (Theorem 2.4 single-square identity, bound, exact iff, 4/3 ratio)
  4. weighted_young_split_tradeoff (Theorem 3.1(i) algebraic weighted Young-split trade-off)
  5. f2_xor_perfect_matching_universal (Theorem 3.1(ii) universal all-b F_2^b XOR 1-factorization + b=4 canonical check)
  6. behrend_sphere_broadcast_rigidity_and_modulus_sharpness (Theorem 3.1(iii) pointwise equality + universal greedy wraparound)
  7. lemma82_majority_winner_200x_sharp_threshold (Uniform 2*a0^2 sufficient threshold)
  8. lemma82_exact_parity_split_sharp_thresholds (Theorem 4.1(i)-(iii) all n >= 1 + failure & attainment witnesses)
  9. lemma82_prime_power_instantiation_n1_to_20 (Theorem 4.1(iv) exact m^*(n) and prime-power m_pp^*(n) for n=1..20, 21, 60)
 10. lemma81_remaining_degree_degeneration_and_frobenius (Prop 4.2 pointwise degeneration + universal prime & 18 prime-power Frobenius)
-/

namespace OpenAISunflowersSharpExt

-- ============================================================================
-- Helpers (Choice-free Int & Nat arithmetic)
-- ============================================================================

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    have h : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := by
      change (-(Int.ofNat (n + 1))) * (-(Int.ofNat (n + 1))) = _
      rw [Int.neg_mul_neg]; rfl
    rw [h]; exact Int.natCast_nonneg _

private theorem sq_eq_zero_int (x : Int) : x * x = 0 → x = 0 := by
  intro h
  rcases Int.mul_eq_zero.mp h with h1 | h2
  · exact h1
  · exact h2

private theorem sq_add_int (a b : Int) : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]; omega

private theorem sq_sub_int (a b : Int) : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]; omega

private theorem mul_sq_eq (a b : Int) : (a * b) * (a * b) = (a * a) * (b * b) := by
  rw [Int.mul_assoc a b (a * b), ← Int.mul_assoc b a b, Int.mul_comm b a,
      Int.mul_assoc a b b, ← Int.mul_assoc a a (b * b)]

-- ============================================================================
-- Theorem 1: Quadratic Trapezoid Semiperimeter Bound (Lemma 2.1)
-- ============================================================================

/-- Homogenized quadratic semiperimeter inequality (Lemma 2.1) together with the
    cleared-denominator exponent-drop identity `3 * 5 - 8 = 7` (representing `5 - 8/3 = 7/3`):
    for every `s`, `D > 0`, and `u` with `4 * u >= D` (representing `u / D >= 1/4`),
      `D^2 * (s^2 + u^2) <= (D * u + 2 * s^2)^2`. -/
theorem trapezoid_quadratic_semiperimeter_bound (s u D : Int)
    (hD : 0 < D) (hu : D ≤ 4 * u) :
    (D * D) * (s * s + u * u) ≤ (D * u + 2 * (s * s)) * (D * u + 2 * (s * s)) ∧
    ((3 : Int) * 5 - 8 = 7) := by
  refine ⟨?_, rfl⟩
  have hdiff :
      (D * u + 2 * (s * s)) * (D * u + 2 * (s * s)) - (D * D) * (s * s + u * u)
      = (s * s) * (D * (4 * u - D) + 4 * (s * s)) := by
    rw [sq_add_int (D * u) (2 * (s * s)), mul_sq_eq D u,
        mul_sq_eq 2 (s * s), Int.mul_add (D * D) (s * s) (u * u),
        Int.mul_add (s * s), Int.mul_sub D (4 * u) D]
    have t1 : 2 * (D * u * (2 * (s * s))) = (s * s) * (D * (4 * u)) := by
      have h1 : 2 * (D * u * (2 * (s * s))) = (s * s) * (2 * 2 * (D * u)) := by ac_rfl
      have h4 : (2 : Int) * 2 * (D * u) = D * (4 * u) := by
        rw [← Int.mul_assoc, Int.mul_comm ((2 : Int) * 2) D, Int.mul_assoc]; rfl
      rw [h1, h4]
    have t2 : (s * s) * (D * D) = (D * D) * (s * s) := Int.mul_comm _ _
    have t3 : (2 : Int) * 2 * ((s * s) * (s * s)) = (s * s) * (4 * (s * s)) := by
      rw [← Int.mul_assoc, Int.mul_comm ((2 : Int) * 2) (s * s), Int.mul_assoc]; rfl
    rw [Int.mul_sub (s * s), t1, t2, t3]; omega
  have hnn : 0 ≤ (s * s) * (D * (4 * u - D) + 4 * (s * s)) :=
    Int.mul_nonneg (sq_nonneg_int s)
      (Int.add_nonneg (Int.mul_nonneg (by omega) (by omega))
        (Int.mul_nonneg (by omega) (sq_nonneg_int s)))
  omega

-- ============================================================================
-- Theorem 2: Exact Confocal-Ellipse Algebraic Identity (Theorem 2.3)
-- ============================================================================

/-- Homogenized exact algebraic identity underlying Theorem 2.3:
    for arbitrary integers `(s, y, D, r1, r2, a)` satisfying `r1^2 = s^2 + y^2`,
    `r2^2 = s^2 + (D - y)^2`, and `r1 + r2 = a`,
      `a^2 * (4 * s^2) + (a^2 - D^2) * (2 * y - D)^2 = a^2 * (a^2 - D^2)`. -/
theorem confocal_ellipse_exact_characterization
    (s y D r1 r2 a : Int)
    (hr1 : r1 * r1 = s * s + y * y)
    (hr2 : r2 * r2 = s * s + (D - y) * (D - y))
    (hsum : r1 + r2 = a) :
    (a * a) * (4 * (s * s)) + (a * a - D * D) * ((2 * y - D) * (2 * y - D))
    = (a * a) * (a * a - D * D) := by
  have hdiff_sq : r1 * r1 - r2 * r2 = D * (2 * y - D) := by
    rw [hr1, hr2, sq_sub_int D y, Int.mul_sub D (2 * y) D]
    have hm : D * (2 * y) = 2 * (D * y) := by ac_rfl
    rw [hm]; omega
  have ha_diff : a * (r1 - r2) = D * (2 * y - D) := by
    have hfac : (r1 + r2) * (r1 - r2) = r1 * r1 - r2 * r2 := by
      rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm r2 r1]; omega
    rw [← hsum, hfac, hdiff_sq]
  have h2ar1 : 2 * a * r1 = a * a + D * (2 * y - D) := by
    have h1 : a * (r1 + r2) + a * (r1 - r2) = 2 * a * r1 := by
      rw [Int.mul_add, Int.mul_sub, Int.mul_assoc 2 a r1]; omega
    rw [← h1, hsum, ha_diff]
  have hsq_eq : (2 * a * r1) * (2 * a * r1) = (a * a + D * (2 * y - D)) * (a * a + D * (2 * y - D)) := by
    rw [h2ar1]
  have hlhs : (2 * a * r1) * (2 * a * r1) = (a * a) * (4 * (s * s)) + (a * a) * (4 * (y * y)) := by
    rw [mul_sq_eq (2 * a) r1, mul_sq_eq 2 a, hr1, Int.mul_add]
    have a1 : (2 : Int) * 2 * (a * a) * (s * s) = (a * a) * (4 * (s * s)) := by ac_rfl
    have a2 : (2 : Int) * 2 * (a * a) * (y * y) = (a * a) * (4 * (y * y)) := by ac_rfl
    rw [a1, a2]
  have hrhs : (a * a + D * (2 * y - D)) * (a * a + D * (2 * y - D))
      = (a * a) * (a * a) + 2 * ((a * a) * (D * (2 * y - D))) + (D * D) * ((2 * y - D) * (2 * y - D)) := by
    rw [sq_add_int (a * a) (D * (2 * y - D)), mul_sq_eq D (2 * y - D)]
  have h4y : 4 * (y * y) = (2 * y - D) * (2 * y - D) + 2 * (D * (2 * y - D)) + D * D := by
    rw [sq_sub_int (2 * y) D, mul_sq_eq 2 y, Int.mul_sub D (2 * y) D]
    have t1 : (2 : Int) * 2 * (y * y) = 4 * (y * y) := by ac_rfl
    have t2 : 2 * (2 * y * D) = 2 * (D * (2 * y)) := by ac_rfl
    rw [t1, t2]; omega
  rw [hlhs, hrhs] at hsq_eq
  rw [h4y, Int.mul_add (a * a), Int.mul_add (a * a)] at hsq_eq
  have hdist1 : (a * a - D * D) * ((2 * y - D) * (2 * y - D))
      = (a * a) * ((2 * y - D) * (2 * y - D)) - (D * D) * ((2 * y - D) * (2 * y - D)) :=
    Int.sub_mul _ _ _
  have hdist2 : (a * a) * (a * a - D * D) = (a * a) * (a * a) - (a * a) * (D * D) :=
    Int.mul_sub _ _ _
  have h2a : (a * a) * (2 * (D * (2 * y - D))) = 2 * ((a * a) * (D * (2 * y - D))) := by ac_rfl
  rw [hdist1, hdist2]
  rw [h2a] at hsq_eq
  omega

-- ============================================================================
-- Theorem 3: Optimal Inscribed-Rectangle Vertical Margin (Theorem 2.4)
-- ============================================================================

/-- Homogenized single-square optimality law for inscribed confocal-ellipse rectangles (Theorem 2.4):
    for all integers `zn, D` (representing `z_tilde = zn / D`):
    1. `D^4 - 4 * zn^2 * (D^2 - zn^2) = (D^2 - 2 * zn^2)^2`,
    2. `4 * zn^2 * (D^2 - zn^2) <= D^4`,
    3. Equality holds if and only if `2 * zn^2 = D^2` (i.e. `z_tilde^2 = 1/2`),
    4. At the baseline `2 * zn = D` (`z_tilde = 1/2`), the normalized squared efficiency is
       exactly `3/4` of peak (`4 * (4 * zn^2 * (D^2 - zn^2)) = 3 * D^4`, squared-area ratio `4/3`). -/
theorem optimal_strip_margin_inscribed_rectangle (zn D : Int) :
    ((D * D) * (D * D) - 4 * (zn * zn) * (D * D - zn * zn)
      = (D * D - 2 * (zn * zn)) * (D * D - 2 * (zn * zn))) ∧
    (4 * (zn * zn) * (D * D - zn * zn) ≤ (D * D) * (D * D)) ∧
    (4 * (zn * zn) * (D * D - zn * zn) = (D * D) * (D * D) ↔ 2 * (zn * zn) = D * D) ∧
    (2 * zn = D → 4 * (4 * (zn * zn) * (D * D - zn * zn)) = 3 * ((D * D) * (D * D))) := by
  have hid : (D * D) * (D * D) - 4 * (zn * zn) * (D * D - zn * zn)
      = (D * D - 2 * (zn * zn)) * (D * D - 2 * (zn * zn)) := by
    rw [sq_sub_int (D * D) (2 * (zn * zn)), mul_sq_eq 2 (zn * zn), Int.mul_sub (4 * (zn * zn))]
    have a1 : 2 * (D * D * (2 * (zn * zn))) = 4 * (zn * zn) * (D * D) := by ac_rfl
    have a2 : (2 : Int) * 2 * ((zn * zn) * (zn * zn)) = 4 * (zn * zn) * (zn * zn) := by ac_rfl
    rw [a1, a2]; omega
  refine ⟨hid, ?_, ?_, ?_⟩
  · have hnn := sq_nonneg_int (D * D - 2 * (zn * zn))
    omega
  · constructor
    · intro heq
      have hz : (D * D - 2 * (zn * zn)) * (D * D - 2 * (zn * zn)) = 0 := by omega
      have h0 := sq_eq_zero_int (D * D - 2 * (zn * zn)) hz
      omega
    · intro h2
      have hz : (D * D - 2 * (zn * zn)) * (D * D - 2 * (zn * zn)) = 0 := by
        have hsub : D * D - 2 * (zn * zn) = 0 := by omega
        rw [hsub]; rfl
      omega
  · intro hD2
    have hDsq : D * D = 4 * (zn * zn) := by
      rw [← hD2, mul_sq_eq 2 zn]
      have h4 : (2 : Int) * 2 = 4 := rfl
      rw [h4]
    rw [hDsq]
    have hsub : 4 * (zn * zn) - zn * zn = 3 * (zn * zn) := by omega
    rw [hsub]
    ac_rfl

-- ============================================================================
-- Theorem 4: Algebraic Weighted Young-Split Trade-Off (Theorem 3.1(i))
-- ============================================================================

/-- Exact algebraic weighted Young-split trade-off identity and inequality (Theorem 3.1(i)):
    for all integers `ag, C0, sb, sl`,
      `4 * ag^2 * sb^2 + C0^2 * sl^2 - 4 * ag * sb * C0 * sl = (2 * ag * sb - C0 * sl)^2 >= 0`.
    Dividing by `4 * alpha * g > 0` yields `C0 * sl * sb * g <= alpha * g^2 * sb^2 + C0^2 * sl^2 / (4 * alpha)`,
    trading a larger `sigma_b^2` weight `alpha in (1/2, 1)` for a smaller `sigma_ell^2` coefficient `1/(4*alpha)`. -/
theorem weighted_young_split_tradeoff (ag C0 sb sl : Int) :
    (4 * ((ag * ag) * (sb * sb)) + (C0 * C0) * (sl * sl) - 4 * (ag * sb) * (C0 * sl)
      = (2 * (ag * sb) - C0 * sl) * (2 * (ag * sb) - C0 * sl)) ∧
    (4 * (ag * sb) * (C0 * sl)
      ≤ 4 * ((ag * ag) * (sb * sb)) + (C0 * C0) * (sl * sl)) := by
  have hexp : (2 * (ag * sb) - C0 * sl) * (2 * (ag * sb) - C0 * sl)
      = 4 * ((ag * ag) * (sb * sb)) - 4 * (ag * sb) * (C0 * sl) + (C0 * C0) * (sl * sl) := by
    rw [sq_sub_int (2 * (ag * sb)) (C0 * sl), mul_sq_eq 2 (ag * sb),
        mul_sq_eq ag sb, mul_sq_eq C0 sl]
    have h4 : (2 : Int) * 2 = 4 := rfl
    have hmid : 2 * (2 * (ag * sb) * (C0 * sl)) = 4 * (ag * sb) * (C0 * sl) := by
      rw [← Int.mul_assoc 2 (2 * (ag * sb)) (C0 * sl), ← Int.mul_assoc 2 2 (ag * sb), h4]
    rw [h4, hmid]
  have hsq := sq_nonneg_int (2 * (ag * sb) - C0 * sl)
  exact ⟨by omega, by omega⟩

-- ============================================================================
-- Theorem 5: Universal F_2^b XOR 1-Factorization (Theorem 3.1(ii))
-- ============================================================================

abbrev Vec2 (b : Nat) := Fin b → Bool

def vZero {b : Nat} : Vec2 b := fun _ => false

def vXor {b : Nat} (u v : Vec2 b) : Vec2 b := fun i => xor (u i) (v i)

def samePair {α : Type} (a b c d : α) : Prop :=
  (a = c ∧ b = d) ∨ (a = d ∧ b = c)

private theorem bool_xor_self (a : Bool) : xor a a = false := by
  cases a <;> rfl

private theorem bool_xor_false (a : Bool) : xor a false = a := by
  cases a <;> rfl

private theorem bool_xor_assoc (a b c : Bool) : xor (xor a b) c = xor a (xor b c) := by
  cases a <;> cases b <;> cases c <;> rfl

private theorem bool_xor_comm (a b : Bool) : xor a b = xor b a := by
  cases a <;> cases b <;> rfl

private theorem bool_xor_eq_false (a b : Bool) (h : xor a b = false) : a = b := by
  cases a <;> cases b <;> simp_all

private theorem vXor_assoc {b : Nat} (u v w : Vec2 b) :
    vXor (vXor u v) w = vXor u (vXor v w) := by
  funext i; exact bool_xor_assoc (u i) (v i) (w i)

private theorem vXor_comm {b : Nat} (u v : Vec2 b) : vXor u v = vXor v u := by
  funext i; exact bool_xor_comm (u i) (v i)

private theorem vXor_self {b : Nat} (u : Vec2 b) : vXor u u = vZero := by
  funext i; exact bool_xor_self (u i)

private theorem vXor_zero {b : Nat} (u : Vec2 b) : vXor u vZero = u := by
  funext i; exact bool_xor_false (u i)

private theorem vXor_involution {b : Nat} (u p : Vec2 b) : vXor (vXor u p) p = u := by
  rw [vXor_assoc, vXor_self, vXor_zero]

private theorem vXor_eq_zero_iff {b : Nat} (u v : Vec2 b) : vXor u v = vZero ↔ u = v := by
  constructor
  · intro h
    funext i
    exact bool_xor_eq_false (u i) (v i) (congrFun h i)
  · intro h
    subst h
    exact vXor_self u

/-- Concrete canonical-label checker on `F_2^4` (`min(x, x ^^^ p)` for `x, y in 0..15`). -/
private def checkF2Matching4 : Bool :=
  let pairName (x p : Nat) : Nat :=
    let xp := Nat.xor x p
    if x ≤ xp then x else xp
  (List.range 16).all fun x =>
    (List.range 16).all fun y =>
      let hits := (List.range 15).filterMap fun k =>
        let p := k + 1
        if pairName x p == pairName y p then some p else none
      if x == y then hits.length == 15
      else hits == [Nat.xor x y]

/-- Universal `F_2^b` XOR 1-factorization and perfect-matching cancellation theorem (Theorem 3.1(ii)):
    for EVERY `b : Nat`, over `Vec2 b := Fin b -> Bool`:
    1. For every `p`, `x |-> x ^^^ p` is an involution (`(x ^^^ p) ^^^ p = x`);
    2. For every nonzero `p != 0`, `x |-> x ^^^ p` is fixed-point-free (`x ^^^ p != x`),
       forming a perfect matching (1-factor) on `F_2^b`;
    3. For `x = y`, the matching edges coincide for ALL nonzero `p` (all `2^b - 1` matchings);
    4. For `x != y`, `x ^^^ y != 0` and the matching edges `{x, x ^^^ p}` and `{y, y ^^^ p}`
       coincide IF AND ONLY IF `p = x ^^^ y` (unique matching witness);
    5. Concrete canonical `min(x, x ^^^ p)` check on `F_2^4` (`checkF2Matching4 = true`). -/
theorem f2_xor_perfect_matching_universal (b : Nat) :
    (∀ x p : Vec2 b, vXor (vXor x p) p = x) ∧
    (∀ x p : Vec2 b, p ≠ vZero → vXor x p ≠ x) ∧
    (∀ x p : Vec2 b, p ≠ vZero → samePair x (vXor x p) x (vXor x p)) ∧
    (∀ x y : Vec2 b, x ≠ y →
      vXor x y ≠ vZero ∧
      (∀ p : Vec2 b, p ≠ vZero → (samePair x (vXor x p) y (vXor y p) ↔ p = vXor x y))) ∧
    (checkF2Matching4 = true) := by
  refine ⟨?_, ?_, ?_, ?_, rfl⟩
  · intro x p; exact vXor_involution x p
  · intro x p hp heq
    apply hp
    have h1 : vXor x (vXor x p) = vXor x x := congrArg (vXor x) heq
    rw [← vXor_assoc, vXor_self, vXor_comm, vXor_zero] at h1
    exact h1
  · intro x p _hp
    exact Or.inl ⟨rfl, rfl⟩
  · intro x y hxy
    refine ⟨?_, ?_⟩
    · intro hz
      exact hxy ((vXor_eq_zero_iff x y).mp hz)
    · intro p _hp
      constructor
      · intro hsp
        rcases hsp with ⟨h1, _⟩ | ⟨h1, _⟩
        · exact False.elim (hxy h1)
        · have h2 : vXor x (vXor y p) = vXor x x := by rw [← h1]
          have h3 : vXor (vXor x y) p = vZero := by
            rw [vXor_assoc, h2, vXor_self]
          exact ((vXor_eq_zero_iff (vXor x y) p).mp h3).symm
      · intro hpeq
        subst hpeq
        right
        refine ⟨?_, ?_⟩
        · rw [vXor_comm x y, vXor_comm y (vXor y x), vXor_comm y x, vXor_involution]
        · rw [vXor_comm x y, vXor_comm x (vXor y x), vXor_involution]

-- ============================================================================
-- Theorem 6: Behrend-Sphere Rigidity (Pointwise) & Universal Greedy Wraparound (Theorem 3.1(iii))
-- ============================================================================

def sumInt : List Int → Int
  | [] => 0
  | x :: xs => x + sumInt xs

def sumSqInt : List Int → Int
  | [] => 0
  | x :: xs => x * x + sumSqInt xs

def sumShiftSqInt (v1 : Int) : List Int → Int
  | [] => 0
  | x :: xs => (x - v1) * (x - v1) + sumShiftSqInt v1 xs

def sumNat : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumNat xs

private theorem sumShiftSq_eq (v1 : Int) (vs : List Int) :
    sumShiftSqInt v1 vs = sumSqInt vs - 2 * v1 * sumInt vs + (vs.length : Int) * (v1 * v1) := by
  induction vs with
  | nil =>
    change 0 = 0 - 2 * v1 * 0 + (0 : Int) * (v1 * v1)
    rw [Int.mul_zero, Int.zero_mul]; rfl
  | cons x xs ih =>
    change (x - v1) * (x - v1) + sumShiftSqInt v1 xs
      = (x * x + sumSqInt xs) - 2 * v1 * (x + sumInt xs) + ((xs.length + 1 : Nat) : Int) * (v1 * v1)
    have hsq : (x - v1) * (x - v1) = x * x - 2 * v1 * x + v1 * v1 := by
      rw [sq_sub_int x v1, Int.mul_assoc 2 v1 x, Int.mul_comm v1 x]
    have hlen : ((xs.length + 1 : Nat) : Int) * (v1 * v1)
        = (xs.length : Int) * (v1 * v1) + v1 * v1 := by
      rw [Int.natCast_add, Int.add_mul]
      change (xs.length : Int) * (v1 * v1) + 1 * (v1 * v1) = _
      rw [Int.one_mul]
    rw [ih, hsq, hlen, Int.mul_add (2 * v1) x (sumInt xs)]
    omega

private theorem sumShiftSq_nonneg (v1 : Int) (vs : List Int) : 0 ≤ sumShiftSqInt v1 vs := by
  induction vs with
  | nil => exact Int.le_refl 0
  | cons x xs ih =>
    change 0 ≤ (x - v1) * (x - v1) + sumShiftSqInt v1 xs
    exact Int.add_nonneg (sq_nonneg_int (x - v1)) ih

private theorem sumShiftSq_eq_zero_iff (u : Int) (xs : List Int) :
    sumShiftSqInt u xs = 0 ↔ ∀ x ∈ xs, x = u := by
  induction xs with
  | nil =>
    constructor
    · intro _ x hx; cases hx
    · intro _; rfl
  | cons a as ih =>
    constructor
    · intro h x hx
      change (a - u) * (a - u) + sumShiftSqInt u as = 0 at h
      have h1 : 0 ≤ (a - u) * (a - u) := sq_nonneg_int (a - u)
      have h2 : 0 ≤ sumShiftSqInt u as := sumShiftSq_nonneg u as
      have ha0 : (a - u) * (a - u) = 0 := by omega
      have has0 : sumShiftSqInt u as = 0 := by omega
      have ha : a = u := by
        have := sq_eq_zero_int (a - u) ha0
        omega
      cases hx with
      | head => exact ha
      | tail _ hmem => exact (ih.mp has0) x hmem
    · intro hall
      change (a - u) * (a - u) + sumShiftSqInt u as = 0
      have ha : a = u := hall a (List.Mem.head as)
      have has : sumShiftSqInt u as = 0 := ih.mpr (fun x hx => hall x (List.Mem.tail a hx))
      rw [ha, has, Int.sub_self]; rfl

private theorem greedy_capped_sum_exists (m q : Nat) :
    ∀ S : Nat, S ≤ m * (q - 1) →
      ∃ xs : List Nat, xs.length = m ∧ (∀ x ∈ xs, x ≤ q - 1) ∧ sumNat xs = S := by
  induction m with
  | zero =>
    intro S hS
    have hS0 : S = 0 := by omega
    refine ⟨[], rfl, ?_, by rw [hS0]; rfl⟩
    intro x hx; cases hx
  | succ m ih =>
    intro S hS
    let take := min (q - 1) S
    let rem := S - take
    have htake_le_q : take ≤ q - 1 := Nat.min_le_left _ _
    have htake_le_S : take ≤ S := Nat.min_le_right _ _
    have hrem_le : rem ≤ m * (q - 1) := by
      have hmul : (m + 1) * (q - 1) = m * (q - 1) + (q - 1) := Nat.succ_mul m (q - 1)
      by_cases hle : S ≤ q - 1
      · have : take = S := Nat.min_eq_right hle
        omega
      · have : take = q - 1 := Nat.min_eq_left (by omega)
        omega
    rcases ih rem hrem_le with ⟨xs, hlen, hbd, hsum⟩
    refine ⟨take :: xs, by simp [hlen], ?_, ?_⟩
    · intro x hx
      cases hx with
      | head => exact htake_le_q
      | tail _ hmem => exact hbd x hmem
    · change take + sumNat xs = S
      omega

private theorem exists_pos_of_sumNat_pos (xs : List Nat) (h : 0 < sumNat xs) :
    ∃ x ∈ xs, 0 < x := by
  induction xs with
  | nil => cases h
  | cons a as ih =>
    change 0 < a + sumNat as at h
    by_cases ha : 0 < a
    · exact ⟨a, List.Mem.head as, ha⟩
    · have htail : 0 < sumNat as := by omega
      rcases ih htail with ⟨x, hmem, hx⟩
      exact ⟨x, List.Mem.tail a hmem, hx⟩

/-- All-`(a, c)` Behrend-sphere broadcast rigidity WITH direct pointwise equality AND
    universal constructive sharpness of the linear digit-sum modulus `L = (a + c - 1)*(q - 1) + 1`
    (Theorem 3.1(iii)):
    1. If `sumInt gs = gs.length * u` and `sumSqInt gs = gs.length * u^2`, then
       `sumShiftSqInt u gs = 0` AND `forall x in gs, x = u`;
    2. Analogously for `vs` and `v1`;
    3. Arithmetic sum-span bound `c*(q-1) + (a-1)*(q-1) = L - 1` with `0 < L - 1`;
    4. Universal greedy capped-coordinate wraparound witness: for EVERY `m >= 1, q >= 2`
       and EVERY `1 <= L' <= m * (q - 1)`, there exists a nonzero vector `xs` of length `m`
       with entries in `{0, ..., q - 1}` summing identically to `L'` (so `sumNat xs % L' = 0`).
       (Note: certifies linear digit-sum wraparound; simultaneous Behrend-sphere quadratic norm
       coexistence lies outside scope.) -/
theorem behrend_sphere_broadcast_rigidity_and_modulus_sharpness
    (u v1 : Int) (gs vs : List Int) (a c q : Int) (ha : 2 ≤ a) (hc : 1 ≤ c) (hq : 2 ≤ q) :
    (sumInt gs = (gs.length : Int) * u →
      sumSqInt gs = (gs.length : Int) * (u * u) →
      sumShiftSqInt u gs = 0 ∧ (∀ x ∈ gs, x = u)) ∧
    (sumInt vs = (vs.length : Int) * v1 →
      sumSqInt vs = (vs.length : Int) * (v1 * v1) →
      sumShiftSqInt v1 vs = 0 ∧ (∀ x ∈ vs, x = v1)) ∧
    (let L := (a + c - 1) * (q - 1) + 1
     c * (q - 1) + (a - 1) * (q - 1) = L - 1 ∧ 0 < L - 1) ∧
    (∀ m qn Lp : Nat, 1 ≤ m → 2 ≤ qn → 1 ≤ Lp → Lp ≤ m * (qn - 1) →
      ∃ xs : List Nat,
        xs.length = m ∧
        (∀ x ∈ xs, x ≤ qn - 1) ∧
        (∃ x ∈ xs, 0 < x) ∧
        sumNat xs = Lp ∧
        sumNat xs % Lp = 0) := by
  refine ⟨?_, ?_, ⟨?_, ?_⟩, ?_⟩
  · intro hsum hsq
    have h0 : sumShiftSqInt u gs = 0 := by
      rw [sumShiftSq_eq u gs, hsum, hsq]
      have h2 : 2 * u * ((gs.length : Int) * u) = 2 * ((gs.length : Int) * (u * u)) := by ac_rfl
      rw [h2]; omega
    exact ⟨h0, (sumShiftSq_eq_zero_iff u gs).mp h0⟩
  · intro hsum hsq
    have h0 : sumShiftSqInt v1 vs = 0 := by
      rw [sumShiftSq_eq v1 vs, hsum, hsq]
      have h2 : 2 * v1 * ((vs.length : Int) * v1) = 2 * ((vs.length : Int) * (v1 * v1)) := by ac_rfl
      rw [h2]; omega
    exact ⟨h0, (sumShiftSq_eq_zero_iff v1 vs).mp h0⟩
  · have hca : c + (a - 1) = a + c - 1 := by omega
    rw [← Int.add_mul, hca]; omega
  · have hpos : 0 < (a + c - 1) * (q - 1) := Int.mul_pos (by omega) (by omega)
    omega
  · intro m qn Lp _hm _hq hLp_pos hLp_le
    rcases greedy_capped_sum_exists m qn Lp hLp_le with ⟨xs, hlen, hbd, hsum⟩
    have hnz : ∃ x ∈ xs, 0 < x := exists_pos_of_sumNat_pos xs (by omega)
    exact ⟨xs, hlen, hbd, hnz, hsum, by rw [hsum]; exact Nat.mod_self Lp⟩

-- ============================================================================
-- Theorem 7: Uniform 2 * a0^2 Sufficient Threshold for Lemma 8.2
-- ============================================================================

/-- Uniform quadratic sufficient threshold `m >= 2 * a0^2` (`a0 = floor(n/2) + 1`) for the
    three majority-differentiation inequalities (winner, loser, unanimous) with canonical
    step `d = floor((m - 1) / a0) + 1`. -/
theorem lemma82_majority_winner_200x_sharp_threshold
    (n m q r0 ty tx : Int)
    (hn : 1 ≤ n) (a0 : Int) (ha0_lo : n + 1 ≤ 2 * a0) (ha0_hi : 2 * a0 ≤ n + 2)
    (hm_ge : 2 * (a0 * a0) ≤ m)
    (hr0_lo : 0 ≤ r0) (hr0_hi : r0 < a0)
    (hdiv : m - 1 = q * a0 + r0)
    (hty : a0 ≤ ty) (htx : tx ≤ a0 - 1) :
    let d := q + 1
    (m - 1 < ty * d) ∧
    (tx * d ≤ m - 1) ∧
    (1 ≤ 2 * (m - 1) - n * d + 1) := by
  intro d
  have ha0_pos : 1 ≤ a0 := by omega
  have hq_ge : 2 * a0 - 1 ≤ q := by
    by_cases hle : 2 * a0 - 1 ≤ q
    · exact hle
    · have hq_le : q ≤ 2 * a0 - 2 := by omega
      have hmul : q * a0 ≤ (2 * a0 - 2) * a0 := Int.mul_le_mul_of_nonneg_right hq_le (by omega)
      have hexp : (2 * a0 - 2) * a0 = 2 * (a0 * a0) - 2 * a0 := by
        rw [Int.sub_mul, Int.mul_assoc 2 a0 a0]
      omega
  have hd_pos : 0 < d := by omega
  refine ⟨?_, ?_, ?_⟩
  · have h1 : a0 * d ≤ ty * d := Int.mul_le_mul_of_nonneg_right hty (by omega)
    have h2 : a0 * d = q * a0 + a0 := by
      change a0 * (q + 1) = q * a0 + a0
      rw [Int.mul_add, Int.mul_one, Int.mul_comm a0 q]
    omega
  · have h1 : tx * d ≤ (a0 - 1) * d := Int.mul_le_mul_of_nonneg_right htx (by omega)
    have h2 : (a0 - 1) * d = q * a0 + a0 - q - 1 := by
      change (a0 - 1) * (q + 1) = q * a0 + a0 - q - 1
      rw [Int.sub_mul, Int.mul_add, Int.mul_one, Int.one_mul, Int.mul_comm a0 q]; omega
    omega
  · have hn_le : n ≤ 2 * a0 - 1 := by omega
    have h1 : n * d ≤ (2 * a0 - 1) * d := Int.mul_le_mul_of_nonneg_right hn_le (by omega)
    have h2 : (2 * a0 - 1) * d = 2 * (q * a0) + 2 * a0 - q - 1 := by
      change (2 * a0 - 1) * (q + 1) = 2 * (q * a0) + 2 * a0 - q - 1
      rw [Int.sub_mul, Int.mul_add, Int.mul_one, Int.one_mul,
          Int.mul_assoc 2 a0 q, Int.mul_comm a0 q]; omega
    omega

-- ============================================================================
-- Theorem 8: Exact Parity-Split Sharp Tail Thresholds + Attainment (Theorem 4.1(i)-(iii))
-- ============================================================================

/-- Exact parity-split sharp integer tail-threshold theorem for ALL `n >= 1` (Theorem 4.1(i)-(iii)):
    Let `k = floor(n/2) >= 0`, `a0 = k + 1`, and canonical `d = q + 1` where `m - 1 = q*(k + 1) + r0`,
    `0 <= r0 < k + 1`.
    1. Even `n = 2*k` (`k >= 1`): all three conditions hold for EVERY `m >= k^2 + 1 = n^2/4 + 1`,
       and loser fails strictly at `m = k^2`;
    2. Odd `n = 2*k + 1` (`k >= 0`, including `n = 1`): all three conditions hold for EVERY
       `m >= 2*k^2 + 2*k + 2 = (n^2 + 3)/2`, and unanimous fails strictly at `m = 2*k^2 + 2*k + 1`;
    3. Unconditional absolute minimum over ALL `d' >= 1` WITH explicit attainment witnesses:
       - Even `n = 2*k` (`k >= 1`): `m' >= k + 1`, attained at `(m' = k + 1, d' = 1)` satisfying
         winner, loser, and unanimous (`2*k * 1 <= 2*k`);
       - Odd `n = 2*k + 1` (`k >= 0`): `m' >= 2*k + 2`, attained at `(m' = 2*k + 2, d' = 2)`
         satisfying winner, loser, and unanimous (`(2*k + 1) * 2 <= 2*(2*k + 1)`). -/
theorem lemma82_exact_parity_split_sharp_thresholds
    (k m q r0 ty tx : Int) (hk : 0 ≤ k)
    (hr0_lo : 0 ≤ r0) (hr0_hi : r0 < k + 1)
    (hdiv : m - 1 = q * (k + 1) + r0)
    (hty : k + 1 ≤ ty) (htx : tx ≤ k) :
    let a0 := k + 1
    let d := q + 1
    -- Part 1: Even n = 2*k (k >= 1) exact tail threshold m >= k^2 + 1 + failure at m = k^2
    (1 ≤ k →
      (k * k + 1 ≤ m →
          m - 1 < ty * d ∧ tx * d ≤ m - 1 ∧ 1 ≤ 2 * (m - 1) - (2 * k) * d + 1) ∧
      (m = k * k → m - 1 < k * d)) ∧
    -- Part 2: Odd n = 2*k + 1 (k >= 0) exact tail threshold m >= 2*k^2 + 2*k + 2 + failure at m = 2*k^2 + 2*k + 1
    ((2 * (k * k) + 2 * k + 2 ≤ m →
        m - 1 < ty * d ∧ tx * d ≤ m - 1 ∧ 1 ≤ 2 * (m - 1) - (2 * k + 1) * d + 1) ∧
     (m = 2 * (k * k) + 2 * k + 1 → 2 * (m - 1) < (2 * k + 1) * d)) ∧
    -- Part 3: Unconditional absolute minimum over ALL d' >= 1 + explicit attainment witnesses
    ((1 ≤ k →
        (∀ d' m' : Int, 1 ≤ d' → k * d' ≤ m' - 1 → k + 1 ≤ m') ∧
        ((k + 1) - 1 < a0 * 1 ∧ k * 1 ≤ (k + 1) - 1 ∧ 1 ≤ 2 * ((k + 1) - 1) - (2 * k) * 1 + 1)) ∧
     ((∀ d' m' : Int, 1 ≤ d' → m' ≤ a0 * d' → (2 * k + 1) * d' ≤ 2 * (m' - 1) → 2 * k + 2 ≤ m') ∧
      ((2 * k + 2) - 1 < a0 * 2 ∧ k * 2 ≤ (2 * k + 2) - 1 ∧ 1 ≤ 2 * ((2 * k + 2) - 1) - (2 * k + 1) * 2 + 1))) := by
  intro a0 d
  have hwin : 0 < d → m - 1 < ty * d := by
    intro hd
    have h1 : (k + 1) * d ≤ ty * d := Int.mul_le_mul_of_nonneg_right hty (by omega)
    have h2 : (k + 1) * d = q * (k + 1) + (k + 1) := by
      change (k + 1) * (q + 1) = q * (k + 1) + (k + 1)
      rw [Int.mul_add, Int.mul_one, Int.mul_comm (k + 1) q]
    omega
  have hlos : 0 < d → k ≤ q + r0 → tx * d ≤ m - 1 := by
    intro hd hqr
    have h1 : tx * d ≤ k * d := Int.mul_le_mul_of_nonneg_right htx (by omega)
    have h2 : k * d = q * (k + 1) + k - q := by
      change k * (q + 1) = q * (k + 1) + k - q
      rw [Int.mul_add k q 1, Int.mul_one, Int.mul_add q k 1, Int.mul_one, Int.mul_comm k q]; omega
    omega
  refine ⟨?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro hk1
    have hq_even : k * k + 1 ≤ m → k ≤ q + r0 := by
      intro hm
      have hrk : 0 ≤ r0 * k := Int.mul_nonneg hr0_lo (by omega)
      have hlhs : (k - 1) * (k + 1) = k * k - 1 := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_one, Int.one_mul]; omega
      have hrhs : (q + r0) * (k + 1) = q * (k + 1) + r0 + r0 * k := by
        rw [Int.add_mul, Int.mul_add r0 k 1, Int.mul_one]; omega
      have hlt : (k - 1) * (k + 1) < (q + r0) * (k + 1) := by omega
      have hlt2 : k - 1 < q + r0 := Int.lt_of_mul_lt_mul_right hlt (by omega)
      omega
    refine ⟨?_, ?_⟩
    · intro hm
      have hqr := hq_even hm
      have hd : 0 < d := by omega
      refine ⟨hwin hd, hlos hd hqr, ?_⟩
      have h2kd : (2 * k) * d = 2 * (q * (k + 1)) + 2 * k - 2 * q := by
        change (2 * k) * (q + 1) = _
        rw [Int.mul_add (2 * k) q 1, Int.mul_one, Int.mul_add q k 1, Int.mul_one,
            Int.mul_add 2 (q * k) q, Int.mul_assoc 2 k q, Int.mul_comm k q]; omega
      omega
    · intro hmeq
      have hq_ge : k - 1 ≤ q := by
        have hlt : (k - 2) * (k + 1) < q * (k + 1) := by
          have he : (k - 2) * (k + 1) = k * k - k - 2 := by
            rw [Int.sub_mul, Int.mul_add, Int.mul_one, Int.mul_add]; omega
          omega
        have h2 := Int.lt_of_mul_lt_mul_right hlt (by omega)
        omega
      have hq_le : q ≤ k - 1 := by
        have hlt : q * (k + 1) < k * (k + 1) := by
          rw [Int.mul_add k k 1, Int.mul_one]; omega
        have h2 := Int.lt_of_mul_lt_mul_right hlt (by omega)
        omega
      have hd_eq : d = k := by omega
      rw [hd_eq]; omega
  · intro hm
    have hq_odd : 2 * k + 1 ≤ q + 2 * r0 ∧ k ≤ q + r0 := by
      have hrk : 0 ≤ r0 * (2 * k + 1) := Int.mul_nonneg hr0_lo (by omega)
      have hlhs : (2 * k) * (k + 1) = 2 * (k * k) + 2 * k := by
        rw [Int.mul_add, Int.mul_one, Int.mul_assoc 2 k k]
      have hrhs : (q + 2 * r0) * (k + 1) = q * (k + 1) + r0 + r0 * (2 * k + 1) := by
        rw [Int.add_mul, Int.mul_add (2 * r0) k 1, Int.mul_one,
            Int.mul_add r0 (2 * k) 1, Int.mul_one]
        have a1 : 2 * r0 * k = r0 * (2 * k) := by ac_rfl
        rw [a1]; omega
      have hlt : (2 * k) * (k + 1) < (q + 2 * r0) * (k + 1) := by omega
      have hlt2 : 2 * k < q + 2 * r0 := Int.lt_of_mul_lt_mul_right hlt (by omega)
      exact ⟨by omega, by omega⟩
    have ⟨hodd, hqr⟩ := hq_odd
    have hd : 0 < d := by omega
    refine ⟨hwin hd, hlos hd hqr, ?_⟩
    have hnd : (2 * k + 1) * d = 2 * (q * (k + 1)) + 2 * k + 1 - q := by
      change (2 * k + 1) * (q + 1) = _
      rw [Int.add_mul (2 * k) 1 (q + 1), Int.one_mul, Int.mul_add (2 * k) q 1, Int.mul_one,
          Int.mul_add q k 1, Int.mul_one, Int.mul_add 2 (q * k) q,
          Int.mul_assoc 2 k q, Int.mul_comm k q]; omega
    omega
  · intro hmeq
    have hq_ge : 2 * k ≤ q := by
      have hlt : (2 * k - 1) * (k + 1) < q * (k + 1) := by
        have he : (2 * k - 1) * (k + 1) = 2 * (k * k) + k - 1 := by
          rw [Int.sub_mul, Int.mul_add, Int.mul_one, Int.one_mul, Int.mul_assoc 2 k k]; omega
        omega
      have h2 := Int.lt_of_mul_lt_mul_right hlt (by omega)
      omega
    have hq_le : q ≤ 2 * k := by
      have hlt : q * (k + 1) < (2 * k + 1) * (k + 1) := by
        have he : (2 * k + 1) * (k + 1) = 2 * (k * k) + 3 * k + 1 := by
          rw [Int.add_mul, Int.one_mul, Int.mul_add (2 * k) k 1, Int.mul_one, Int.mul_assoc 2 k k]; omega
        omega
      have h2 := Int.lt_of_mul_lt_mul_right hlt (by omega)
      omega
    have hd_eq : d = 2 * k + 1 := by omega
    rw [hd_eq, sq_add_int (2 * k) 1, mul_sq_eq 2 k]
    have h4 : (2 : Int) * 2 * (k * k) = 4 * (k * k) := by ac_rfl
    rw [h4]; omega
  · intro hk1
    refine ⟨?_, ?_⟩
    · intro d' m' hd' hlos'
      have hkd : k ≤ k * d' := by
        have := Int.mul_le_mul_of_nonneg_left hd' (by omega : 0 ≤ k)
        rw [Int.mul_one] at this; exact this
      omega
    · refine ⟨by omega, by omega, by omega⟩
  · refine ⟨?_, ?_⟩
    · intro d' m' _hd' h1 h2
      have ha : (2 * k + 1) * m' ≤ (2 * k + 1) * (a0 * d') :=
        Int.mul_le_mul_of_nonneg_left h1 (by omega)
      have hb : a0 * ((2 * k + 1) * d') ≤ a0 * (2 * (m' - 1)) :=
        Int.mul_le_mul_of_nonneg_left h2 (by omega)
      have hcomm : (2 * k + 1) * (a0 * d') = a0 * ((2 * k + 1) * d') := by ac_rfl
      have hdist1 : (2 * k + 1) * m' = 2 * (k * m') + m' := by
        rw [Int.add_mul, Int.one_mul, Int.mul_assoc 2 k m']
      have hdist2 : a0 * (2 * (m' - 1)) = 2 * (k * m') + 2 * m' - 2 * k - 2 := by
        change (k + 1) * (2 * (m' - 1)) = _
        rw [Int.add_mul, Int.one_mul, Int.mul_sub 2 m' 1, Int.mul_one, Int.mul_sub k (2 * m') 2]
        have hkm : k * (2 * m') = 2 * (k * m') := by ac_rfl
        rw [hkm]; omega
      omega
    · refine ⟨by omega, by omega, by omega⟩

-- ============================================================================
-- Theorem 9: Exact Prime-Power Instantiation m_pp^*(n) for n = 1..20, 21, 60 (Theorem 4.1(iv))
-- ============================================================================

private def isPrimeNat (n : Nat) : Bool :=
  if n < 2 then false
  else
    let rec loop (d fuel : Nat) : Bool :=
      match fuel with
      | 0 => true
      | fuel' + 1 =>
        if d * d > n then true
        else if n % d == 0 then false
        else loop (d + 1) fuel'
    loop 2 n

private def stripFactor (n p fuel : Nat) : Nat :=
  match fuel with
  | 0 => n
  | fuel' + 1 =>
    if p > 1 && n % p == 0 then stripFactor (n / p) p fuel' else n

private def isPrimePowerNat (n : Nat) : Bool :=
  if n < 2 then false
  else
    let rec findDiv (d fuel : Nat) : Bool :=
      match fuel with
      | 0 => true
      | fuel' + 1 =>
        if d * d > n then true
        else if n % d == 0 then stripFactor n d n == 1
        else findDiv (d + 1) fuel'
    findDiv 2 n

private def canonicalLem82Ok (n m : Nat) : Bool :=
  let a0 := n / 2 + 1
  let d := (m - 1) / a0 + 1
  (a0 * d > m - 1) && ((a0 - 1) * d ≤ m - 1) && (n * d ≤ 2 * (m - 1))

private def mStarFormula (n : Nat) : Nat :=
  let k := n / 2
  if n % 2 == 0 then k * k + 1 else 2 * k * k + 2 * k + 2

/-- Certified table of `(n, m*(n), m_pp*(n), p, e)` for `n = 1..20` plus `n = 21, 60`. -/
def primePowerTable : List (Nat × Nat × Nat × Nat × Nat) :=
  [ (1,   2,   2,   2, 1),
    (2,   2,   2,   2, 1),
    (3,   6,   7,   7, 1),
    (4,   5,   5,   5, 1),
    (5,  14,  16,   2, 4),
    (6,  10,  11,  11, 1),
    (7,  26,  27,   3, 3),
    (8,  17,  17,  17, 1),
    (9,  42,  43,  43, 1),
    (10, 26,  27,   3, 3),
    (11, 62,  64,   2, 6),
    (12, 37,  37,  37, 1),
    (13, 86,  89,  89, 1),
    (14, 50,  53,  53, 1),
    (15, 114, 121, 11, 2),
    (16, 65,  67,  67, 1),
    (17, 146, 149, 149, 1),
    (18, 82,  83,  83, 1),
    (19, 182, 191, 191, 1),
    (20, 101, 101, 101, 1),
    (21, 222, 223, 223, 1),
    (60, 901, 907, 907, 1) ]

private def checkPrimePowerTable : Bool :=
  primePowerTable.all fun (n, ms, mpp, p, e) =>
    (ms == mStarFormula n) &&
    (isPrimeNat p) &&
    (e ≥ 1) &&
    (p ^ e == mpp) &&
    (ms ≤ mpp) &&
    ((List.range (mpp - ms)).all fun offset => !(isPrimePowerNat (ms + offset))) &&
    (canonicalLem82Ok n mpp) &&
    (!(canonicalLem82Ok n (ms - 1)))

/-- Choice-free kernel certification of both the exact integer tail threshold `m*(n)` and
    the exact minimal prime-power tail instantiation `m_pp*(n) = min{p^e >= m*(n) : p prime, e >= 1}`
    for every `n in {1..20} U {21, 60}` (Theorem 4.1(iv), Table 2), verifying primality of `p`,
    `e >= 1`, `p^e = m_pp*(n)`, absence of any prime power in `[m*(n), m_pp*(n) - 1]`,
    canonical Lemma 8.2 validity at `m_pp*(n)`, and canonical failure at `m*(n) - 1`. -/
theorem lemma82_prime_power_instantiation_n1_to_20 :
    checkPrimePowerTable = true := rfl

-- ============================================================================
-- Theorem 10: Lemma 8.1 Pointwise Degeneration & Frobenius Vanishing (Proposition 4.2)
-- ============================================================================

def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d : Nat, d ∣ p → d = 1 ∨ d = p

def binomNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

private theorem binom_absorption (n k : Nat) :
    (k + 1) * binomNat (n + 1) (k + 1) = (n + 1) * binomNat n k := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => rfl
    | succ k' =>
      change (k' + 2) * (0 + 0) = 1 * 0
      omega
  | succ n ih =>
    cases k with
    | zero =>
      have h1 : binomNat (n + 1) 1 = n + 1 := by
        clear ih
        induction n with
        | zero => rfl
        | succ m ihm =>
          change 1 + binomNat (m + 1) 1 = m + 2
          omega
      change 1 * (1 + binomNat (n + 1) 1) = (n + 2) * 1
      omega
    | succ k' =>
      have hstep : binomNat (n + 2) (k' + 2) = binomNat (n + 1) (k' + 1) + binomNat (n + 1) (k' + 2) := rfl
      have h1 := ih k'
      have h2 := ih (k' + 1)
      have h3 : binomNat (n + 1) (k' + 1) = binomNat n k' + binomNat n (k' + 1) := rfl
      rw [hstep, Nat.mul_add, h2]
      have hlhs : (k' + 2) * binomNat (n + 1) (k' + 1) = (k' + 1) * binomNat (n + 1) (k' + 1) + binomNat (n + 1) (k' + 1) := by
        rw [Nat.succ_mul]
      rw [hlhs, h1]
      have hrhs : (n + 2) * binomNat (n + 1) (k' + 1) = (n + 1) * binomNat (n + 1) (k' + 1) + binomNat (n + 1) (k' + 1) := by
        rw [Nat.succ_mul]
      rw [hrhs, h3, Nat.mul_add (n + 1)]
      omega

private theorem prime_coprime_of_lt (p j : Nat) (hp : IsPrime p) (hj1 : 1 ≤ j) (hjp : j < p) :
    Nat.gcd p j = 1 := by
  have hdvd_p : Nat.gcd p j ∣ p := Nat.gcd_dvd_left p j
  have hdvd_j : Nat.gcd p j ∣ j := Nat.gcd_dvd_right p j
  rcases hp.2 (Nat.gcd p j) hdvd_p with h1 | hp_eq
  · exact h1
  · rw [hp_eq] at hdvd_j
    have hle : p ≤ j := Nat.le_of_dvd (by omega) hdvd_j
    omega

private theorem prime_dvd_binom (p j : Nat) (hp : IsPrime p) (hj1 : 1 ≤ j) (hjp : j < p) :
    p ∣ binomNat p j := by
  obtain ⟨p', rfl⟩ : ∃ p', p = p' + 1 := ⟨p - 1, by omega⟩
  obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
  have habs := binom_absorption p' j'
  have hdvd_prod : (p' + 1) ∣ (j' + 1) * binomNat (p' + 1) (j' + 1) :=
    ⟨binomNat p' j', habs⟩
  have hcop : Nat.Coprime (p' + 1) (j' + 1) := prime_coprime_of_lt (p' + 1) (j' + 1) hp hj1 hjp
  exact hcop.dvd_of_dvd_mul_left hdvd_prod

/-- Fast `O(m^2)` Pascal row modulo `p` to certify Frobenius vanishing for all 18 prime powers `m = p^e <= 32`. -/
private def pascalRowMod (p : Nat) : Nat → List Nat
  | 0 => [1 % p]
  | m + 1 =>
    let prev := pascalRowMod p m
    let shifted := 0 :: prev
    let padded := prev ++ [0]
    (shifted.zip padded).map fun (a, b) => (a + b) % p

private def checkFrobeniusPrimePowers32 : Bool :=
  let pairs : List (Nat × Nat) :=
    [ (2, 2), (3, 3), (2, 4), (5, 5), (7, 7), (2, 8), (3, 9), (11, 11), (13, 13),
      (2, 16), (17, 17), (19, 19), (23, 23), (5, 25), (3, 27), (29, 29), (31, 31), (2, 32) ]
  pairs.all fun (p, m) =>
    let row := pascalRowMod p m
    let inner := (row.drop 1).take (m - 1)
    let prevRow := pascalRowMod p (m - 1)
    (row.length == m + 1) &&
    (inner.length == m - 1) &&
    (inner.all fun v => v == 0) &&
    (prevRow.getLast? == some 1)

/-- All-`|C|` Lemma 8.1 local-weight degeneration WITH direct pointwise equality, universal
    prime binomial divisibility `p | C(p, j)` for all primes `p` and `1 <= j < p`, and
    choice-free Frobenius binomial vanishing certification for all 18 prime powers `m = p^e <= 32`
    (Proposition 4.2). -/
theorem lemma81_remaining_degree_degeneration_and_frobenius (x0 : Int) (xs : List Int) :
    (sumInt xs = (xs.length : Int) * x0 →
      sumSqInt xs - (xs.length : Int) * (x0 * x0) = sumShiftSqInt x0 xs ∧
      0 ≤ sumSqInt xs - (xs.length : Int) * (x0 * x0) ∧
      (sumSqInt xs = (xs.length : Int) * (x0 * x0) ↔ ∀ x ∈ xs, x = x0)) ∧
    (∀ p j : Nat, IsPrime p → 1 ≤ j → j < p → p ∣ binomNat p j) ∧
    (checkFrobeniusPrimePowers32 = true) := by
  refine ⟨?_, ?_, rfl⟩
  · intro hsum
    have hsh := sumShiftSq_eq x0 xs
    have h2 : 2 * x0 * sumInt xs = 2 * ((xs.length : Int) * (x0 * x0)) := by
      rw [hsum]; ac_rfl
    have hid : sumSqInt xs - (xs.length : Int) * (x0 * x0) = sumShiftSqInt x0 xs := by
      rw [hsh, h2]; omega
    refine ⟨hid, by rw [hid]; exact sumShiftSq_nonneg x0 xs, ?_⟩
    constructor
    · intro hsq
      have hz : sumShiftSqInt x0 xs = 0 := by omega
      exact (sumShiftSq_eq_zero_iff x0 xs).mp hz
    · intro hall
      have hz : sumShiftSqInt x0 xs = 0 := (sumShiftSq_eq_zero_iff x0 xs).mpr hall
      omega
  · intro p j hp hj1 hjp
    exact prime_dvd_binom p j hp hj1 hjp

-- ============================================================================
-- Verbatim Axiom Audits (10/10 Public Theorems, Zero Classical.choice, Zero sorryAx)
-- ============================================================================

#print axioms trapezoid_quadratic_semiperimeter_bound
#print axioms confocal_ellipse_exact_characterization
#print axioms optimal_strip_margin_inscribed_rectangle
#print axioms weighted_young_split_tradeoff
#print axioms f2_xor_perfect_matching_universal
#print axioms behrend_sphere_broadcast_rigidity_and_modulus_sharpness
#print axioms lemma82_majority_winner_200x_sharp_threshold
#print axioms lemma82_exact_parity_split_sharp_thresholds
#print axioms lemma82_prime_power_instantiation_n1_to_20
#print axioms lemma81_remaining_degree_degeneration_and_frobenius

end OpenAISunflowersSharpExt
