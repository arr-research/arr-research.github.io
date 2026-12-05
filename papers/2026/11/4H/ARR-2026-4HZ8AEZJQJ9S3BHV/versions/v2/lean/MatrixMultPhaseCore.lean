/-
  ARR-2026-4HZ8AEZJQJ9S3BHV v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal 2x2 Strassen 7-Multiplication Bilinear Identity, Exact-Rational Harmonic-Reciprocal
  Saturation & AM-GM Phase-Transition Bounds, and Rational Irreducibility of 8e^2 - 40e + 49
  via Constructive Irrationality of sqrt(2).
-/

namespace MatrixMultPhaseCore

/-! ## Section 1: Exact 2x2 Matrix Multiplication and Strassen's 7-Product Identity -/

/-- Exact integer 2x2 matrix [[a, b], [c, d]]. -/
structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int

/-- Standard 8-multiplication 2x2 matrix product. -/
def matMul (A B : Mat2) : Mat2 :=
  ⟨A.a * B.a + A.b * B.c, A.a * B.b + A.b * B.d,
   A.c * B.a + A.d * B.c, A.c * B.b + A.d * B.d⟩

/-- Strassen's 7-multiplication 2x2 bilinear algorithm (Strassen 1969). -/
def strassenMul (A B : Mat2) : Mat2 :=
  let m1 := (A.a + A.d) * (B.a + B.d)
  let m2 := (A.c + A.d) * B.a
  let m3 := A.a * (B.b - B.d)
  let m4 := A.d * (B.c - B.a)
  let m5 := (A.a + A.b) * B.d
  let m6 := (A.c - A.a) * (B.a + B.b)
  let m7 := (A.b - A.d) * (B.c + B.d)
  ⟨m1 + m4 - m5 + m7, m3 + m5, m2 + m4, m1 - m2 + m3 + m6⟩

/-- Theorem 1 (Universal Strassen 7-Multiplication Identity):
    For ALL integer 2x2 matrices A, B, Strassen's 7-product bilinear scheme equals
    the standard 8-product matrix multiplication identically! -/
theorem strassen_2x2_exact (A B : Mat2) : strassenMul A B = matMul A B := by
  unfold strassenMul matMul
  have h11 : (A.a + A.d) * (B.a + B.d) + A.d * (B.c - B.a) - (A.a + A.b) * B.d +
      (A.b - A.d) * (B.c + B.d) = A.a * B.a + A.b * B.c := by
    simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub]
    omega
  have h12 : A.a * (B.b - B.d) + (A.a + A.b) * B.d = A.a * B.b + A.b * B.d := by
    simp only [Int.add_mul, Int.mul_sub]
    omega
  have h21 : (A.c + A.d) * B.a + A.d * (B.c - B.a) = A.c * B.a + A.d * B.c := by
    simp only [Int.add_mul, Int.mul_sub]
    omega
  have h22' : (A.a + A.d) * (B.a + B.d) - (A.c + A.d) * B.a + A.a * (B.b - B.d) +
      (A.c - A.a) * (B.a + B.b) = A.c * B.b + A.d * B.d := by
    simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub]
    omega
  dsimp only
  rw [h11, h12, h21, h22']

/-! ## Section 2: Exact Positive Rational (PosRat) Harmonic-Reciprocal & AM-GM Phase Bounds -/

/-- Exact strictly positive rational num / den with num > 0 and den > 0. -/
structure PosRat where
  num : Int
  den : Int
  num_pos : 0 < num
  den_pos : 0 < den

/-- Exact rational ordering a/b <= c/d iff a*d <= c*b (for positive denominators). -/
def PosRat.le (x y : PosRat) : Prop :=
  x.num * y.den ≤ y.num * x.den

/-- Exact rational addition x + y. -/
def PosRat.add (x y : PosRat) : PosRat :=
  ⟨x.num * y.den + y.num * x.den, x.den * y.den,
   Int.add_pos (Int.mul_pos x.num_pos y.den_pos) (Int.mul_pos y.num_pos x.den_pos),
   Int.mul_pos x.den_pos y.den_pos⟩

/-- Exact rational reciprocal 1 / x. -/
def PosRat.inv (x : PosRat) : PosRat :=
  ⟨x.den, x.num, x.den_pos, x.num_pos⟩

/-- Exact rational product x * y. -/
def PosRat.mul (x y : PosRat) : PosRat :=
  ⟨x.num * y.num, x.den * y.den,
   Int.mul_pos x.num_pos y.num_pos, Int.mul_pos x.den_pos y.den_pos⟩

/-- Exact rational integer embedding for k > 0. -/
def PosRat.ofPos (k : Int) (hk : 0 < k) : PosRat :=
  ⟨k, 1, hk, by omega⟩

theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have h2 : 0 ≤ -z := by omega
    have h3 := Int.mul_nonneg h2 h2
    rw [Int.neg_mul_neg] at h3
    exact h3

private theorem cancel_pos_le {c a b : Int} (hc : 0 < c) (h : c * a ≤ c * b) : a ≤ b := by
  by_cases hab : a ≤ b
  · exact hab
  · have hlt : b < a := by omega
    have hmul : c * b < c * a := Int.mul_lt_mul_of_pos_left hlt hc
    omega

/-- Theorem 2 (Universal Exact-Rational Harmonic-Reciprocal Saturation Equivalence):
    For ALL strictly positive rationals x, y, z in PosRat:
      1/x + 1/y <= 1/z  iff  (x + y) * z <= x * y!
    (Genuinely uses positivity of x, y, z over PosRat!) -/
theorem rat_harmonic_reciprocal_iff (x y z : PosRat) :
    PosRat.le (PosRat.add (PosRat.inv x) (PosRat.inv y)) (PosRat.inv z) ↔
      PosRat.le (PosRat.mul (PosRat.add x y) z) (PosRat.mul x y) := by
  unfold PosRat.le PosRat.add PosRat.inv PosRat.mul
  dsimp only
  have hx := x.num_pos
  have hy := y.num_pos
  have hz := z.num_pos
  have hxd := x.den_pos
  have hyd := y.den_pos
  have hzd := z.den_pos
  have hlhs : (x.den * y.num + y.den * x.num) * z.num =
      (x.num * y.den + y.num * x.den) * z.num := by
    rw [Int.mul_comm x.den y.num, Int.mul_comm y.den x.num, Int.add_comm]
  have hrhs : z.den * (x.num * y.num) = x.num * y.num * z.den := by
    rw [Int.mul_comm z.den (x.num * y.num)]
  have hL : (x.num * y.den + y.num * x.den) * z.num * (x.den * y.den) =
      (x.den * y.den) * ((x.den * y.num + y.den * x.num) * z.num) := by
    rw [hlhs, Int.mul_comm]
  have hR : x.num * y.num * (x.den * y.den * z.den) =
      (x.den * y.den) * (z.den * (x.num * y.num)) := by
    rw [hrhs]
    simp only [Int.mul_assoc, Int.mul_left_comm]
  have hc : 0 < x.den * y.den := Int.mul_pos hxd hyd
  constructor
  · intro h
    rw [hL, hR]
    exact Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt hc)
  · intro h
    rw [hL, hR] at h
    exact cancel_pos_le hc h

/-- Theorem 3 (Universal Exact-Rational AM-GM Quadratic Phase-Transition Floor):
    For ALL strictly positive rationals r = p / q in PosRat:
      (r + 1/2)^2 / r >= 2  (equivalently (2*r + 1)^2 / (4*r) >= 2),
    with exact equality iff r = 1/2 (i.e. 2*p = q)!
    Covers both self-attention phase beta = p/q and 2D PEPS ratio kappa = 4*r = 2*beta! -/
theorem rat_amgm_phase_floor (r : PosRat) :
    let twoR := PosRat.mul (PosRat.ofPos 2 (by omega)) r
    let numSq := PosRat.mul (PosRat.add twoR (PosRat.ofPos 1 (by omega)))
                            (PosRat.add twoR (PosRat.ofPos 1 (by omega)))
    let den4R := PosRat.mul (PosRat.ofPos 4 (by omega)) r
    PosRat.le (PosRat.ofPos 2 (by omega)) (PosRat.mul numSq (PosRat.inv den4R)) ∧
    ((2 * r.num + r.den) * (2 * r.num + r.den) - 8 * (r.num * r.den) =
      (2 * r.num - r.den) * (2 * r.num - r.den)) ∧
    ((2 * r.num - r.den) * (2 * r.num - r.den) = 0 ↔ 2 * r.num = r.den) := by
  have hid : (2 * r.num + r.den) * (2 * r.num + r.den) - 8 * (r.num * r.den) =
      (2 * r.num - r.den) * (2 * r.num - r.den) := by
    have h1 : (2 * r.num + r.den) * (2 * r.num + r.den) =
        4 * (r.num * r.num) + 4 * (r.num * r.den) + r.den * r.den := by
      simp only [Int.add_mul, Int.mul_add]
      have a1 : 2 * r.num * (2 * r.num) = 4 * (r.num * r.num) := by
        calc 2 * r.num * (2 * r.num) = 2 * (r.num * (2 * r.num)) := Int.mul_assoc _ _ _
          _ = 2 * (2 * (r.num * r.num)) := by rw [← Int.mul_assoc r.num 2 r.num, Int.mul_comm r.num 2, Int.mul_assoc]
          _ = 4 * (r.num * r.num) := by rw [← Int.mul_assoc]; rfl
      have a2 : r.den * (2 * r.num) = 2 * (r.num * r.den) := by
        rw [Int.mul_comm r.den (2 * r.num), Int.mul_assoc]
      have a3 : 2 * r.num * r.den = 2 * (r.num * r.den) := Int.mul_assoc 2 r.num r.den
      rw [a1, a2, a3]; omega
    have h2 : (2 * r.num - r.den) * (2 * r.num - r.den) =
        4 * (r.num * r.num) - 4 * (r.num * r.den) + r.den * r.den := by
      simp only [Int.sub_mul, Int.mul_sub]
      have a1 : 2 * r.num * (2 * r.num) = 4 * (r.num * r.num) := by
        calc 2 * r.num * (2 * r.num) = 2 * (r.num * (2 * r.num)) := Int.mul_assoc _ _ _
          _ = 2 * (2 * (r.num * r.num)) := by rw [← Int.mul_assoc r.num 2 r.num, Int.mul_comm r.num 2, Int.mul_assoc]
          _ = 4 * (r.num * r.num) := by rw [← Int.mul_assoc]; rfl
      have a2 : r.den * (2 * r.num) = 2 * (r.num * r.den) := by
        rw [Int.mul_comm r.den (2 * r.num), Int.mul_assoc]
      have a3 : 2 * r.num * r.den = 2 * (r.num * r.den) := Int.mul_assoc 2 r.num r.den
      rw [a1, a2, a3]; omega
    rw [h1, h2]; omega
  have hnn : 0 ≤ (2 * r.num - r.den) * (2 * r.num - r.den) := sq_nonneg _
  have hge : 8 * (r.num * r.den) ≤ (2 * r.num + r.den) * (2 * r.num + r.den) := by omega
  refine ⟨?_, hid, ?_⟩
  · unfold PosRat.le PosRat.mul PosRat.add PosRat.ofPos PosRat.inv
    dsimp only
    simp only [Int.one_mul, Int.mul_one]
    have hL : 2 * (r.den * r.den * (4 * r.num)) = r.den * (8 * (r.num * r.den)) := by
      have h1 : 2 * (r.den * r.den * (4 * r.num)) = (2 * 4) * (r.den * (r.num * r.den)) := by
        simp only [Int.mul_assoc]
        rw [Int.mul_left_comm r.den 4 r.num, Int.mul_left_comm r.den 4 (r.den * r.num),
            Int.mul_comm r.den r.num]
      have h2 : (2 * 4 : Int) = 8 := rfl
      rw [h1, h2]; simp only [Int.mul_left_comm]
    have hR : (2 * r.num + r.den) * (2 * r.num + r.den) * r.den =
        r.den * ((2 * r.num + r.den) * (2 * r.num + r.den)) := Int.mul_comm _ _
    rw [hL, hR]
    exact Int.mul_le_mul_of_nonneg_left hge (Int.le_of_lt r.den_pos)
  · constructor
    · intro hz
      by_cases h0 : 2 * r.num - r.den = 0
      · omega
      · by_cases hp : 0 < 2 * r.num - r.den
        · have := Int.mul_pos hp hp; omega
        · have hn : 0 < -(2 * r.num - r.den) := by omega
          have h := Int.mul_pos hn hn; rw [Int.neg_mul_neg] at h; omega
    · intro heq
      have : 2 * r.num - r.den = 0 := by omega
      rw [this]; rfl

/-! ## Section 3: Constructive Irrationality of sqrt(2) & Irreducibility of 8e^2 - 40e + 49 over Q -/

/-- Constructive strong-induction irrationality of sqrt(2) on Nat:
    There are NO natural numbers a, b with b > 0 and a^2 = 2 * b^2! -/
theorem sqrt2_irrational_nat : ∀ (b a : Nat), 0 < b → a * a ≠ 2 * (b * b) := by
  intro b
  -- Strong induction via helper on bound B >= b
  have hstrong : ∀ (B b a : Nat), b ≤ B → 0 < b → a * a ≠ 2 * (b * b) := by
    intro B
    induction B with
    | zero => intro b _ hle hpos; omega
    | succ B ih =>
      intro b a hle hpos heq
      -- a*a is even => a is even: write a = 2 * a'
      have ha_even : a % 2 = 0 := by
        have hmod : (a * a) % 2 = 0 := by rw [heq]; omega
        have h1 : (a * a) % 2 = (a % 2) * (a % 2) % 2 := Nat.mul_mod a a 2
        rcases Nat.mod_two_eq_zero_or_one a with ha0 | ha1
        · exact ha0
        · rw [ha1] at h1; omega
      let a' := a / 2
      have ha_eq : a = 2 * a' := by omega
      have hb_sq : b * b = 2 * (a' * a') := by
        rw [ha_eq] at heq
        have h4 : (2 * a') * (2 * a') = 4 * (a' * a') := by
          calc (2 * a') * (2 * a') = 2 * (a' * (2 * a')) := Nat.mul_assoc _ _ _
            _ = 2 * (2 * (a' * a')) := by rw [← Nat.mul_assoc a' 2 a', Nat.mul_comm a' 2, Nat.mul_assoc]
            _ = 4 * (a' * a') := by rw [← Nat.mul_assoc]
        omega
      -- b*b is even => b is even: write b = 2 * b'
      have hb_even : b % 2 = 0 := by
        have hmod : (b * b) % 2 = 0 := by rw [hb_sq]; omega
        have h1 : (b * b) % 2 = (b % 2) * (b % 2) % 2 := Nat.mul_mod b b 2
        rcases Nat.mod_two_eq_zero_or_one b with hb0 | hb1
        · exact hb0
        · rw [hb1] at h1; omega
      let b' := b / 2
      have hb_eq : b = 2 * b' := by omega
      have ha'_sq : a' * a' = 2 * (b' * b') := by
        rw [hb_eq] at hb_sq
        have h4 : (2 * b') * (2 * b') = 4 * (b' * b') := by
          calc (2 * b') * (2 * b') = 2 * (b' * (2 * b')) := Nat.mul_assoc _ _ _
            _ = 2 * (2 * (b' * b')) := by rw [← Nat.mul_assoc b' 2 b', Nat.mul_comm b' 2, Nat.mul_assoc]
            _ = 4 * (b' * b') := by rw [← Nat.mul_assoc]
        omega
      have hb'_pos : 0 < b' := by omega
      have hb'_le : b' ≤ B := by omega
      exact ih b' a' hb'_le hb'_pos ha'_sq
  intro a hpos
  exact hstrong b b a (Nat.le_refl b) hpos

/-- Integer version: for ALL p, q : Int with q > 0, p^2 != 2 * q^2. -/
theorem sqrt2_irrational_int (p q : Int) (hq : 0 < q) : p * p ≠ 2 * (q * q) := by
  intro heq
  let a : Nat := p.natAbs
  let b : Nat := q.natAbs
  have hb_pos : 0 < b := by
    have : (b : Int) = q := Int.natAbs_of_nonneg (by omega)
    omega
  have ha_sq : (a * a : Nat) = (p * p).natAbs := by
    simpa [a] using (Int.natAbs_mul p p).symm
  have hb_sq : (b * b : Nat) = (q * q).natAbs := by
    simpa [b] using (Int.natAbs_mul q q).symm
  have hnat : a * a = 2 * (b * b) := by
    have h1 : (p * p).natAbs = (2 * (q * q)).natAbs := congrArg Int.natAbs heq
    rw [Int.natAbs_mul 2 (q * q)] at h1
    have h2 : (2 : Int).natAbs = 2 := rfl
    rw [h2, ← ha_sq, ← hb_sq] at h1
    exact h1
  exact sqrt2_irrational_nat b a hb_pos hnat

/-- Theorem 4 (Universal Rational Irreducibility of the Dominance Phase Polynomial 8e^2 - 40e + 49):
    (a) Exact completing-the-square identity: 2 * (8*p^2 - 40*p*q + 49*q^2) = (4*p - 10*q)^2 - 2*q^2;
    (b) Consequently, 8*e^2 - 40*e + 49 has NO rational root e = p / q (q > 0), proving
        irreducibility of the quadratic polynomial 8*e^2 - 40*e + 49 over Q! -/
theorem dominance_poly_irreducible_over_Q (p q : Int) (hq : 0 < q) :
    (2 * (8 * (p * p) - 40 * (p * q) + 49 * (q * q)) =
      (4 * p - 10 * q) * (4 * p - 10 * q) - 2 * (q * q)) ∧
    (8 * (p * p) - 40 * (p * q) + 49 * (q * q) ≠ 0) := by
  have hid : 2 * (8 * (p * p) - 40 * (p * q) + 49 * (q * q)) =
      (4 * p - 10 * q) * (4 * p - 10 * q) - 2 * (q * q) := by
    simp only [Int.sub_mul, Int.mul_sub]
    have t1 : 4 * p * (4 * p) = 16 * (p * p) := by
      calc 4 * p * (4 * p) = 4 * (p * (4 * p)) := Int.mul_assoc _ _ _
        _ = 4 * (4 * (p * p)) := by rw [← Int.mul_assoc p 4 p, Int.mul_comm p 4, Int.mul_assoc]
        _ = 16 * (p * p) := by rw [← Int.mul_assoc]; rfl
    have t2 : 4 * p * (10 * q) = 40 * (p * q) := by
      calc 4 * p * (10 * q) = 4 * (p * (10 * q)) := Int.mul_assoc _ _ _
        _ = 4 * (10 * (p * q)) := by rw [← Int.mul_assoc p 10 q, Int.mul_comm p 10, Int.mul_assoc]
        _ = 40 * (p * q) := by rw [← Int.mul_assoc]; rfl
    have t3 : 10 * q * (4 * p) = 40 * (p * q) := by
      rw [Int.mul_comm (10 * q) (4 * p)]; exact t2
    have t4 : 10 * q * (10 * q) = 100 * (q * q) := by
      calc 10 * q * (10 * q) = 10 * (q * (10 * q)) := Int.mul_assoc _ _ _
        _ = 10 * (10 * (q * q)) := by rw [← Int.mul_assoc q 10 q, Int.mul_comm q 10, Int.mul_assoc]
        _ = 100 * (q * q) := by rw [← Int.mul_assoc]; rfl
    rw [t1, t2, t3, t4]; omega
  refine ⟨hid, ?_⟩
  intro hzero
  have hsq : (4 * p - 10 * q) * (4 * p - 10 * q) = 2 * (q * q) := by omega
  exact sqrt2_irrational_int (4 * p - 10 * q) q hq hsq

end MatrixMultPhaseCore
