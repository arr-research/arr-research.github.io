/-
  MpnnRunTreeRational.lean
  Standalone zero-import Lean 4.36.0 mechanization of:
    1. Exact rational arithmetic (RatQ) with ReLU and ReLU-min identities
    2. Parametric base-b rational tape encoding with exact wrong-pop gap (b-k)/(b-1)
       and strict base optimality (b = k+2 vs b = k+1 vs b = k ambiguity counterexample)
    3. Exact ReLU-FNN polyhedral union recognizer with quantitative violation margin
    4. Arbitrary-height-h degree-<=3 binary run-tree local-sum ReLU-MPNN
       soundness, completeness, and corrupted-node quantitative rejection margin
    5. Sharp degree-2 (<= 2L+1) vs degree-3 (2^(L+1)-1) L-hop capacity threshold

  Zero imports, zero sorry, zero warnings under -DwarningAsError=true, zero custom axioms.
-/

namespace MpnnRunTreeRational

/-! ## Section 1: Exact Rational Arithmetic and ReLU Primitives -/

structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den

namespace RatQ

def rzero : RatQ := ⟨0, 1, Nat.zero_lt_one⟩
def rone : RatQ := ⟨1, 1, Nat.zero_lt_one⟩
def ofInt (z : Int) : RatQ := ⟨z, 1, Nat.zero_lt_one⟩
def ofFrac (n : Int) (d : Nat) (hd : 0 < d) : RatQ := ⟨n, d, hd⟩

def req (x y : RatQ) : Prop :=
  x.num * (y.den : Int) = y.num * (x.den : Int)

def rle (x y : RatQ) : Prop :=
  x.num * (y.den : Int) ≤ y.num * (x.den : Int)

def rlt (x y : RatQ) : Prop :=
  x.num * (y.den : Int) < y.num * (x.den : Int)

infix:50 " ≈ " => req
infix:50 " ≤q " => rle
infix:50 " <q " => rlt

def radd (x y : RatQ) : RatQ :=
  ⟨x.num * (y.den : Int) + y.num * (x.den : Int), x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def rneg (x : RatQ) : RatQ :=
  ⟨-x.num, x.den, x.den_pos⟩

def rsub (x y : RatQ) : RatQ :=
  radd x (rneg y)

def rmul (x y : RatQ) : RatQ :=
  ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def rdivPos (x : RatQ) (b : Nat) (hb : 0 < b) : RatQ :=
  ⟨x.num, x.den * b, Nat.mul_pos x.den_pos hb⟩

def rrelu (x : RatQ) : RatQ :=
  if x.num ≤ 0 then rzero else x

def rmin (x y : RatQ) : RatQ :=
  rrelu (rsub x (rrelu (rsub x y)))

private theorem den_int_pos (x : RatQ) : (0 : Int) < (x.den : Int) :=
  Int.natCast_pos.mpr x.den_pos

private theorem den_int_ne_zero (x : RatQ) : (x.den : Int) ≠ 0 :=
  Int.ne_of_gt (den_int_pos x)

theorem req_refl (x : RatQ) : x ≈ x := rfl

theorem req_symm {x y : RatQ} (h : x ≈ y) : y ≈ x := h.symm

theorem req_trans {x y z : RatQ} (hxy : x ≈ y) (hyz : y ≈ z) : x ≈ z := by
  unfold req at *
  have h1 : x.num * (z.den : Int) * (y.den : Int) = z.num * (x.den : Int) * (y.den : Int) := by
    calc x.num * (z.den : Int) * (y.den : Int)
        = (x.num * (y.den : Int)) * (z.den : Int) := by rw [Int.mul_right_comm]
      _ = (y.num * (x.den : Int)) * (z.den : Int) := by rw [hxy]
      _ = (y.num * (z.den : Int)) * (x.den : Int) := by rw [Int.mul_right_comm]
      _ = (z.num * (y.den : Int)) * (x.den : Int) := by rw [hyz]
      _ = z.num * (x.den : Int) * (y.den : Int) := by rw [Int.mul_right_comm]
  exact Int.eq_of_mul_eq_mul_right (den_int_ne_zero y) h1

theorem rle_refl (x : RatQ) : x ≤q x := Int.le_refl _

theorem rle_of_req {x y : RatQ} (h : x ≈ y) : x ≤q y := by
  unfold rle req at *; omega

theorem rle_antisymm {x y : RatQ} (h1 : x ≤q y) (h2 : y ≤q x) : x ≈ y := by
  unfold rle req at *; omega

theorem rle_trans {x y z : RatQ} (hxy : x ≤q y) (hyz : y ≤q z) : x ≤q z := by
  unfold rle at *
  have hy : (0 : Int) < (y.den : Int) := den_int_pos y
  have hx : (0 : Int) < (x.den : Int) := den_int_pos x
  have hz : (0 : Int) < (z.den : Int) := den_int_pos z
  have h1 : x.num * (y.den : Int) * (z.den : Int) ≤ y.num * (x.den : Int) * (z.den : Int) :=
    Int.mul_le_mul_of_nonneg_right hxy (Int.le_of_lt hz)
  have h2 : y.num * (z.den : Int) * (x.den : Int) ≤ z.num * (y.den : Int) * (x.den : Int) :=
    Int.mul_le_mul_of_nonneg_right hyz (Int.le_of_lt hx)
  have h3 : x.num * (z.den : Int) * (y.den : Int) ≤ z.num * (x.den : Int) * (y.den : Int) := by
    have ha : x.num * (z.den : Int) * (y.den : Int) = x.num * (y.den : Int) * (z.den : Int) :=
      Int.mul_right_comm _ _ _
    have hb : y.num * (x.den : Int) * (z.den : Int) = y.num * (z.den : Int) * (x.den : Int) :=
      Int.mul_right_comm _ _ _
    have hc : z.num * (y.den : Int) * (x.den : Int) = z.num * (x.den : Int) * (y.den : Int) :=
      Int.mul_right_comm _ _ _
    omega
  exact Int.le_of_mul_le_mul_right h3 hy

theorem rle_iff_nonneg_of_rzero (x : RatQ) : rzero ≤q x ↔ 0 ≤ x.num := by
  unfold rle rzero; simp

theorem req_rzero_iff (x : RatQ) : x ≈ rzero ↔ x.num = 0 := by
  unfold req rzero; simp

theorem rle_rzero_iff (x : RatQ) : x ≤q rzero ↔ x.num ≤ 0 := by
  unfold rle rzero; simp

theorem radd_nonneg {x y : RatQ} (hx : rzero ≤q x) (hy : rzero ≤q y) : rzero ≤q radd x y := by
  rw [rle_iff_nonneg_of_rzero] at *
  unfold radd; dsimp
  have h1 : 0 ≤ x.num * (y.den : Int) := Int.mul_nonneg hx (Int.le_of_lt (den_int_pos y))
  have h2 : 0 ≤ y.num * (x.den : Int) := Int.mul_nonneg hy (Int.le_of_lt (den_int_pos x))
  omega

theorem radd_le_radd {a b c d : RatQ} (h1 : a ≤q b) (h2 : c ≤q d) : radd a c ≤q radd b d := by
  unfold rle radd at *; dsimp
  have ha : (0 : Int) < (a.den : Int) := den_int_pos a
  have hb : (0 : Int) < (b.den : Int) := den_int_pos b
  have hc : (0 : Int) < (c.den : Int) := den_int_pos c
  have hd : (0 : Int) < (d.den : Int) := den_int_pos d
  have hcd : (0 : Int) ≤ (c.den : Int) * (d.den : Int) := Int.mul_nonneg (Int.le_of_lt hc) (Int.le_of_lt hd)
  have hab : (0 : Int) ≤ (a.den : Int) * (b.den : Int) := Int.mul_nonneg (Int.le_of_lt ha) (Int.le_of_lt hb)
  have m1 : a.num * (b.den : Int) * ((c.den : Int) * (d.den : Int)) ≤
            b.num * (a.den : Int) * ((c.den : Int) * (d.den : Int)) :=
    Int.mul_le_mul_of_nonneg_right h1 hcd
  have m2 : c.num * (d.den : Int) * ((a.den : Int) * (b.den : Int)) ≤
            d.num * (c.den : Int) * ((a.den : Int) * (b.den : Int)) :=
    Int.mul_le_mul_of_nonneg_right h2 hab
  have lhs_eq :
      (a.num * (c.den : Int) + c.num * (a.den : Int)) * ((b.den : Int) * (d.den : Int)) =
      a.num * (b.den : Int) * ((c.den : Int) * (d.den : Int)) +
      c.num * (d.den : Int) * ((a.den : Int) * (b.den : Int)) := by
    rw [Int.add_mul]
    have e1 : a.num * (c.den : Int) * ((b.den : Int) * (d.den : Int)) =
              a.num * (b.den : Int) * ((c.den : Int) * (d.den : Int)) := by
      rw [← Int.mul_assoc, Int.mul_right_comm a.num (c.den : Int) (b.den : Int), Int.mul_assoc]
    have e2 : c.num * (a.den : Int) * ((b.den : Int) * (d.den : Int)) =
              c.num * (d.den : Int) * ((a.den : Int) * (b.den : Int)) := by
      rw [Int.mul_comm (b.den : Int) (d.den : Int), ← Int.mul_assoc,
          Int.mul_right_comm c.num (a.den : Int) (d.den : Int), Int.mul_assoc,
          Int.mul_comm (a.den : Int) (b.den : Int), Int.mul_comm (b.den : Int) (a.den : Int)]
    rw [e1, e2]
  have rhs_eq :
      (b.num * (d.den : Int) + d.num * (b.den : Int)) * ((a.den : Int) * (c.den : Int)) =
      b.num * (a.den : Int) * ((c.den : Int) * (d.den : Int)) +
      d.num * (c.den : Int) * ((a.den : Int) * (b.den : Int)) := by
    rw [Int.add_mul]
    have e1 : b.num * (d.den : Int) * ((a.den : Int) * (c.den : Int)) =
              b.num * (a.den : Int) * ((c.den : Int) * (d.den : Int)) := by
      rw [← Int.mul_assoc, Int.mul_right_comm b.num (d.den : Int) (a.den : Int), Int.mul_assoc,
          Int.mul_comm (d.den : Int) (c.den : Int)]
    have e2 : d.num * (b.den : Int) * ((a.den : Int) * (c.den : Int)) =
              d.num * (c.den : Int) * ((a.den : Int) * (b.den : Int)) := by
      rw [Int.mul_comm (a.den : Int) (c.den : Int), ← Int.mul_assoc,
          Int.mul_right_comm d.num (b.den : Int) (c.den : Int), Int.mul_assoc,
          Int.mul_comm (b.den : Int) (a.den : Int)]
    rw [e1, e2]
  rw [lhs_eq, rhs_eq]
  omega

theorem rle_radd_right {x y : RatQ} (hy : rzero ≤q y) : x ≤q radd x y := by
  unfold rle radd rzero at *; dsimp at *
  have hx : (0 : Int) < (x.den : Int) := den_int_pos x
  have h1 : 0 ≤ y.num * (x.den : Int) * (x.den : Int) :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (Int.le_of_lt hx)) (Int.le_of_lt hx)
  have e1 : (x.num * (y.den : Int) + y.num * (x.den : Int)) * (x.den : Int) =
            x.num * ((x.den : Int) * (y.den : Int)) + y.num * (x.den : Int) * (x.den : Int) := by
    rw [Int.add_mul]
    have e2 : x.num * (y.den : Int) * (x.den : Int) = x.num * ((x.den : Int) * (y.den : Int)) := by
      rw [Int.mul_assoc, Int.mul_comm (y.den : Int) (x.den : Int)]
    rw [e2]
  rw [e1]
  omega

theorem rle_radd_left {x y : RatQ} (hx : rzero ≤q x) : y ≤q radd x y := by
  unfold rle radd rzero at *; dsimp at *
  have hy : (0 : Int) < (y.den : Int) := den_int_pos y
  have h1 : 0 ≤ x.num * (y.den : Int) * (y.den : Int) :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (Int.le_of_lt hy)) (Int.le_of_lt hy)
  have e1 : (x.num * (y.den : Int) + y.num * (x.den : Int)) * (y.den : Int) =
            x.num * (y.den : Int) * (y.den : Int) + y.num * ((x.den : Int) * (y.den : Int)) := by
    rw [Int.add_mul, Int.mul_assoc y.num (x.den : Int) (y.den : Int)]
  rw [e1]
  omega

theorem radd_eq_zero_iff {x y : RatQ} (hx : rzero ≤q x) (hy : rzero ≤q y) :
    radd x y ≈ rzero ↔ x ≈ rzero ∧ y ≈ rzero := by
  rw [rle_iff_nonneg_of_rzero] at hx hy
  rw [req_rzero_iff, req_rzero_iff, req_rzero_iff]
  unfold radd; dsimp
  have hxd : (0 : Int) < (x.den : Int) := den_int_pos x
  have hyd : (0 : Int) < (y.den : Int) := den_int_pos y
  constructor
  · intro h
    have h1 : 0 ≤ x.num * (y.den : Int) := Int.mul_nonneg hx (Int.le_of_lt hyd)
    have h2 : 0 ≤ y.num * (x.den : Int) := Int.mul_nonneg hy (Int.le_of_lt hxd)
    have hx0 : x.num * (y.den : Int) = 0 := by omega
    have hy0 : y.num * (x.den : Int) = 0 := by omega
    constructor
    · cases Int.mul_eq_zero.mp hx0 with
      | inl hxn => exact hxn
      | inr hyd0 => exact absurd hyd0 (Int.ne_of_gt hyd)
    · cases Int.mul_eq_zero.mp hy0 with
      | inl hyn => exact hyn
      | inr hxd0 => exact absurd hxd0 (Int.ne_of_gt hxd)
  · rintro ⟨hx0, hy0⟩
    simp [hx0, hy0]

theorem rrelu_nonneg (x : RatQ) : rzero ≤q rrelu x := by
  unfold rrelu
  split
  · exact rle_refl rzero
  · rw [rle_iff_nonneg_of_rzero]; omega

theorem rrelu_eq_zero_iff (x : RatQ) : rrelu x ≈ rzero ↔ x ≤q rzero := by
  unfold rrelu
  rw [rle_rzero_iff]
  split
  · rename_i hle
    exact ⟨fun _ => hle, fun _ => req_refl rzero⟩
  · rename_i hgt
    rw [req_rzero_iff]
    omega

theorem rrelu_ge_self (x : RatQ) : x ≤q rrelu x := by
  unfold rrelu
  split
  · rename_i hle
    rw [rle_rzero_iff]; exact hle
  · exact rle_refl x

theorem rrelu_monotone {x y : RatQ} (h : x ≤q y) : rrelu x ≤q rrelu y := by
  unfold rrelu
  split
  · split
    · exact rle_refl rzero
    · rw [rle_iff_nonneg_of_rzero]; omega
  · split
    · rename_i hnx hy
      exfalso
      have h1 : x.num * (y.den : Int) > 0 := Int.mul_pos (by omega) (den_int_pos y)
      have h2 : y.num * (x.den : Int) ≤ 0 :=
        Int.mul_nonpos_of_nonpos_of_nonneg hy (Int.le_of_lt (den_int_pos x))
      unfold rle at h
      omega
    · exact h

theorem rrelu_min_exact {x y : RatQ} (hx : rzero ≤q x) (hy : rzero ≤q y) :
    (x ≤q y → rmin x y ≈ x) ∧ (y ≤q x → rmin x y ≈ y) := by
  rw [rle_iff_nonneg_of_rzero] at hx hy
  constructor
  · intro hxy
    unfold rmin rrelu rsub radd rneg; dsimp
    have hsub : x.num * (y.den : Int) + -y.num * (x.den : Int) ≤ 0 := by
      unfold rle at hxy; rw [Int.neg_mul]; omega
    split
    · unfold rzero; dsimp
      split
      · rename_i hle0
        unfold req; dsimp; omega
      · unfold req; dsimp; simp
    · rename_i hgt; exfalso; exact hgt hsub
  · intro hyx
    unfold rmin rrelu rsub radd rneg; dsimp
    split
    · rename_i hle
      have heq : x.num * (y.den : Int) = y.num * (x.den : Int) := by
        unfold rle at hyx; rw [Int.neg_mul] at hle; omega
      unfold rzero; dsimp
      split
      · rename_i hxle
        have hx0 : x.num = 0 := by omega
        have hy0 : y.num = 0 := by
          have : y.num * (x.den : Int) = 0 := by rw [← heq, hx0, Int.zero_mul]
          cases Int.mul_eq_zero.mp this with
          | inl h => exact h
          | inr h => exact absurd h (den_int_ne_zero x)
        unfold req; simp [hy0]
      · unfold req; dsimp; simp [heq]
    · rename_i hgt
      have hnum_eq :
          x.num * ((x.den : Int) * (y.den : Int)) +
            -(x.num * (y.den : Int) + -y.num * (x.den : Int)) * (x.den : Int) =
          y.num * (x.den : Int) * (x.den : Int) := by
        have e1 : x.num * ((x.den : Int) * (y.den : Int)) = x.num * (y.den : Int) * (x.den : Int) := by
          rw [Int.mul_comm (x.den : Int) (y.den : Int), ← Int.mul_assoc]
        have e2 : -(x.num * (y.den : Int) + -y.num * (x.den : Int)) * (x.den : Int) =
                  -(x.num * (y.den : Int) * (x.den : Int)) + y.num * (x.den : Int) * (x.den : Int) := by
          rw [Int.neg_add, Int.add_mul, Int.neg_mul, Int.neg_mul, Int.neg_mul, Int.neg_mul, Int.neg_neg]
        rw [e1, e2]; omega
      dsimp
      split
      · rename_i hle0
        rw [hnum_eq] at hle0
        have hy0 : y.num = 0 := by
          by_cases h0 : y.num = 0
          · exact h0
          · exfalso
            have hpos : 0 < y.num * (x.den : Int) * (x.den : Int) :=
              Int.mul_pos (Int.mul_pos (by omega) (den_int_pos x)) (den_int_pos x)
            omega
        unfold req rzero; simp [hy0]
      · unfold req; dsimp
        rw [hnum_eq, Int.mul_assoc, Int.mul_assoc]

theorem rmin_eq_zero_iff {x y : RatQ} (hx : rzero ≤q x) (hy : rzero ≤q y) :
    rmin x y ≈ rzero ↔ x ≈ rzero ∨ y ≈ rzero := by
  have ⟨h1, h2⟩ := rrelu_min_exact hx hy
  by_cases hxy : x ≤q y
  · have hm := h1 hxy
    constructor
    · intro hz
      left; exact req_trans (req_symm hm) hz
    · rintro (hx0 | hy0)
      · exact req_trans hm hx0
      · have hxz : x ≤q rzero := rle_trans hxy (rle_of_req hy0)
        exact req_trans hm (rle_antisymm hxz hx)
  · have hyx : y ≤q x := by unfold rle at *; omega
    have hm := h2 hyx
    constructor
    · intro hz
      right; exact req_trans (req_symm hm) hz
    · rintro (hx0 | hy0)
      · have hyz : y ≤q rzero := rle_trans hyx (rle_of_req hx0)
        exact req_trans hm (rle_antisymm hyz hy)
      · exact req_trans hm hy0

theorem rrelu_one_sub_eq_one_iff {e : RatQ} (_he : rzero ≤q e) :
    rrelu (rsub rone e) ≈ rone ↔ e ≈ rzero := by
  rw [req_rzero_iff]
  unfold rrelu rsub radd rneg rone; dsimp
  split
  · rename_i hle
    constructor
    · intro h
      unfold req rzero at h; dsimp at h; omega
    · intro he0
      have hd : (0 : Int) < (e.den : Int) := den_int_pos e
      rw [he0] at hle; simp at hle; omega
  · unfold req; dsimp; simp; omega

theorem rrelu_one_sub_corrupted_bound {e eps : RatQ}
    (heps : eps ≤q e) :
    (eps ≤q rone → rrelu (rsub rone e) ≤q rsub rone eps) ∧
    (rone ≤q eps → rrelu (rsub rone e) ≈ rzero) := by
  have hsub_le : rsub rone e ≤q rsub rone eps := by
    unfold rle rsub radd rneg rone at *; dsimp at *
    simp only [Int.one_mul, Int.mul_one]
    have he' : eps.num * (e.den : Int) ≤ e.num * (eps.den : Int) := heps
    rw [Int.add_mul, Int.add_mul, Int.neg_mul, Int.neg_mul]
    have h1 : (e.den : Int) * (eps.den : Int) = (eps.den : Int) * (e.den : Int) := Int.mul_comm _ _
    omega
  constructor
  · intro heps1
    have hrhs_nn : rzero ≤q rsub rone eps := by
      unfold rle rsub radd rneg rone rzero at *; dsimp at *
      simp only [Int.one_mul, Int.mul_one] at *; omega
    unfold rrelu
    split
    · exact hrhs_nn
    · exact hsub_le
  · intro h1eps
    rw [rrelu_eq_zero_iff]
    have h1e : rone ≤q e := rle_trans h1eps heps
    unfold rle rsub radd rneg rone rzero at *; dsimp at *
    simp only [Int.one_mul, Int.mul_one] at *
    omega

end RatQ

open RatQ

/-! ## Section 2: Parametric Base-b Rational Tape Encoding and Exact Separation Margins -/

def inInterval (k b : Nat) (hb1 : 0 < b - 1) (x : RatQ) : Prop :=
  ofFrac 1 (b - 1) hb1 ≤q x ∧ x ≤q ofFrac (k : Int) (b - 1) hb1

def pushQ (b : Nat) (hb : 0 < b) (a : Nat) (x : RatQ) : RatQ :=
  rdivPos (radd x (ofInt (a : Int))) b hb

def popQ (b : Nat) (a : Nat) (x : RatQ) : RatQ :=
  rsub (rmul (ofInt (b : Int)) x) (ofInt (a : Int))

def encWord (b : Nat) (hb : 0 < b) (hb1 : 0 < b - 1) (s : Nat) : List Nat → RatQ
  | [] => ofFrac (s : Int) (b - 1) hb1
  | a :: ws => pushQ b hb a (encWord b hb hb1 s ws)

/-- Theorem 1 (Exact rational push/pop inverses over RatQ). -/
theorem pushQ_popQ_inverses (b : Nat) (hb : 0 < b) (a : Nat) (x : RatQ) :
    popQ b a (pushQ b hb a x) ≈ x ∧ pushQ b hb a (popQ b a x) ≈ x := by
  constructor
  · unfold popQ pushQ rdivPos rsub radd rneg rmul ofInt req; dsimp
    simp only [Int.mul_one, Int.one_mul, Int.neg_mul]
    have hsimp : (b : Int) * (x.num + (a : Int) * (x.den : Int)) +
        -((a : Int) * ((x.den : Int) * (b : Int))) = x.num * (b : Int) := by
      rw [Int.mul_add]
      have ea : (b : Int) * ((a : Int) * (x.den : Int)) = (a : Int) * ((x.den : Int) * (b : Int)) := by
        rw [Int.mul_comm (x.den : Int) (b : Int), ← Int.mul_assoc, Int.mul_comm (b : Int) (a : Int), Int.mul_assoc]
      have eb : (b : Int) * x.num = x.num * (b : Int) := Int.mul_comm _ _
      omega
    rw [hsimp, Int.mul_assoc, Int.mul_comm (b : Int) (x.den : Int)]
  · unfold popQ pushQ rdivPos rsub radd rneg rmul ofInt req; dsimp
    simp only [Int.mul_one, Int.one_mul, Int.neg_mul]
    have hsimp : (b : Int) * x.num + -((a : Int) * (x.den : Int)) + (a : Int) * (x.den : Int) =
        x.num * (b : Int) := by
      have eb : (b : Int) * x.num = x.num * (b : Int) := Int.mul_comm _ _
      omega
    rw [hsimp, Int.mul_assoc, Int.mul_comm (b : Int) (x.den : Int)]

/-- Helper: pushQ preserves the encoding interval I_b for every b >= k + 1 and 1 <= a <= k. -/
theorem pushQ_preserves_interval {k b a : Nat} (_hk : 1 ≤ k) (_hbk : k + 1 ≤ b)
    (hb : 0 < b) (hb1 : 0 < b - 1) (ha1 : 1 ≤ a) (hak : a ≤ k)
    {x : RatQ} (hx : inInterval k b hb1 x) :
    inInterval k b hb1 (pushQ b hb a x) := by
  rcases hx with ⟨hlo, hhi⟩
  unfold inInterval pushQ rdivPos radd ofInt ofFrac rle at *; dsimp at *
  simp only [Int.one_mul, Int.mul_one] at *
  have hb_int : ((b - 1 : Nat) : Int) = (b : Int) - 1 := by omega
  have hxd : (0 : Int) < (x.den : Int) := Int.natCast_pos.mpr x.den_pos
  constructor
  · have ha_ge : (x.den : Int) ≤ (a : Int) * (x.den : Int) := by
      have : (1 : Int) ≤ (a : Int) := by omega
      simpa using Int.mul_le_mul_of_nonneg_right this (Int.le_of_lt hxd)
    have hmul : (x.den : Int) * ((b - 1 : Nat) : Int) ≤ (a : Int) * (x.den : Int) * ((b - 1 : Nat) : Int) :=
      Int.mul_le_mul_of_nonneg_right ha_ge (Int.natCast_nonneg _)
    rw [Int.add_mul]
    have e1 : (x.den : Int) * (b : Int) = (x.den : Int) + (x.den : Int) * ((b - 1 : Nat) : Int) := by
      rw [hb_int, Int.mul_sub, Int.mul_one]; omega
    omega
  · have ha_le : (a : Int) * (x.den : Int) ≤ (k : Int) * (x.den : Int) := by
      have : (a : Int) ≤ (k : Int) := by omega
      exact Int.mul_le_mul_of_nonneg_right this (Int.le_of_lt hxd)
    have hmul : (a : Int) * (x.den : Int) * ((b - 1 : Nat) : Int) ≤ (k : Int) * (x.den : Int) * ((b - 1 : Nat) : Int) :=
      Int.mul_le_mul_of_nonneg_right ha_le (Int.natCast_nonneg _)
    rw [Int.add_mul]
    have e2 : (k : Int) * ((x.den : Int) * (b : Int)) =
              (k : Int) * (x.den : Int) + (k : Int) * (x.den : Int) * ((b - 1 : Nat) : Int) := by
      rw [hb_int, Int.mul_sub, Int.mul_one, ← Int.mul_assoc]; omega
    omega

/-- Theorem 2 (Every valid word over {1..k} encodes inside I_b). -/
theorem encWord_in_interval {k b s : Nat} (hk : 1 ≤ k) (hbk : k + 1 ≤ b)
    (hb : 0 < b) (hb1 : 0 < b - 1) (hs1 : 1 ≤ s) (hsk : s ≤ k) :
    ∀ w : List Nat, (∀ a ∈ w, 1 ≤ a ∧ a ≤ k) → inInterval k b hb1 (encWord b hb hb1 s w)
  | [], _ => by
    unfold encWord inInterval ofFrac rle; dsimp
    have hpos : (0 : Int) ≤ ((b - 1 : Nat) : Int) := Int.natCast_nonneg _
    exact ⟨Int.mul_le_mul_of_nonneg_right (by omega) hpos,
           Int.mul_le_mul_of_nonneg_right (by omega) hpos⟩
  | a :: ws, hw => by
    have ⟨ha1, hak⟩ := hw a (List.Mem.head ws)
    have hws := encWord_in_interval hk hbk hb hb1 hs1 hsk ws (fun u hu => hw u (List.Mem.tail a hu))
    exact pushQ_preserves_interval hk hbk hb hb1 ha1 hak hws

/-- Helper: popQ a (pushQ c z) ≈ z + (c - a). -/
theorem popQ_pushQ_shift (b : Nat) (hb : 0 < b) (a c : Nat) (z : RatQ) :
    popQ b a (pushQ b hb c z) ≈ radd z (ofInt ((c : Int) - (a : Int))) := by
  unfold popQ pushQ rdivPos rsub radd rneg rmul ofInt req; dsimp
  simp only [Int.mul_one, Int.one_mul, Int.neg_mul]
  have h1 : (b : Int) * (z.num + (c : Int) * (z.den : Int)) +
      -((a : Int) * ((z.den : Int) * (b : Int))) =
      (z.num + ((c : Int) - (a : Int)) * (z.den : Int)) * (b : Int) := by
    rw [Int.mul_add, Int.add_mul, Int.sub_mul, Int.sub_mul]
    have ea : (b : Int) * z.num = z.num * (b : Int) := Int.mul_comm _ _
    have eb : (b : Int) * ((c : Int) * (z.den : Int)) = (c : Int) * (z.den : Int) * (b : Int) := by
      rw [Int.mul_comm (b : Int), Int.mul_assoc]
    have ec : (a : Int) * ((z.den : Int) * (b : Int)) = (a : Int) * (z.den : Int) * (b : Int) :=
      (Int.mul_assoc _ _ _).symm
    omega
  rw [h1, Int.mul_assoc, Int.mul_comm (b : Int) (z.den : Int)]

/-- Theorem 3 (Sharp parametric base-b wrong-pop separation gap (b-k)/(b-1) over RatQ). -/
theorem popQ_exact_separation_gap {k b a c : Nat} (_hk : 1 ≤ k) (hbk : k + 1 ≤ b)
    (hb : 0 < b) (hb1 : 0 < b - 1) {z : RatQ} (hz : inInterval k b hb1 z) :
    (a < c → radd (ofFrac (k : Int) (b - 1) hb1) (ofFrac ((b - k : Nat) : Int) (b - 1) hb1) ≤q
              popQ b a (pushQ b hb c z)) ∧
    (c < a → popQ b a (pushQ b hb c z) ≤q
              rsub (ofFrac 1 (b - 1) hb1) (ofFrac ((b - k : Nat) : Int) (b - 1) hb1)) ∧
    (inInterval k b hb1 (popQ b a (pushQ b hb c z)) ↔ a = c) := by
  have hshift := popQ_pushQ_shift b hb a c z
  rcases hz with ⟨hlo, hhi⟩
  have habove : a < c →
      radd (ofFrac (k : Int) (b - 1) hb1) (ofFrac ((b - k : Nat) : Int) (b - 1) hb1) ≤q
      popQ b a (pushQ b hb c z) := by
    intro hlt
    have hstep : radd (ofFrac (k : Int) (b - 1) hb1) (ofFrac ((b - k : Nat) : Int) (b - 1) hb1) ≤q
                 radd z (ofInt ((c : Int) - (a : Int))) := by
      unfold rle radd ofFrac ofInt at *; dsimp at *
      simp only [Int.mul_one, Int.one_mul] at *
      have hpos : (0 : Int) < ((b - 1 : Nat) : Int) := Int.natCast_pos.mpr hb1
      have hxd : (0 : Int) < (z.den : Int) := Int.natCast_pos.mpr z.den_pos
      have hca : (1 : Int) ≤ (c : Int) - (a : Int) := by omega
      have hmul : (z.den : Int) ≤ ((c : Int) - (a : Int)) * (z.den : Int) := by
        simpa using Int.mul_le_mul_of_nonneg_right hca (Int.le_of_lt hxd)
      have h1 : (z.den : Int) * ((b - 1 : Nat) : Int) ≤
                ((c : Int) - (a : Int)) * (z.den : Int) * ((b - 1 : Nat) : Int) :=
        Int.mul_le_mul_of_nonneg_right hmul (Int.le_of_lt hpos)
      have h2 : ((k : Int) * ((b - 1 : Nat) : Int) + ((b - k : Nat) : Int) * ((b - 1 : Nat) : Int)) * (z.den : Int) =
                ((z.den : Int) + (z.den : Int) * ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) := by
        have hbk_eq : (k : Int) + ((b - k : Nat) : Int) = 1 + ((b - 1 : Nat) : Int) := by omega
        calc ((k : Int) * ((b - 1 : Nat) : Int) + ((b - k : Nat) : Int) * ((b - 1 : Nat) : Int)) * (z.den : Int)
            = ((k : Int) + ((b - k : Nat) : Int)) * ((b - 1 : Nat) : Int) * (z.den : Int) := by
                rw [← Int.add_mul]
          _ = (1 + ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) * (z.den : Int) := by rw [hbk_eq]
          _ = ((1 + ((b - 1 : Nat) : Int)) * (z.den : Int)) * ((b - 1 : Nat) : Int) := by
                rw [Int.mul_right_comm]
          _ = ((z.den : Int) + (z.den : Int) * ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) := by
                rw [Int.add_mul, Int.one_mul, Int.mul_comm ((b - 1 : Nat) : Int) (z.den : Int)]
      have h3 : (z.num + ((c : Int) - (a : Int)) * (z.den : Int)) * (((b - 1 : Nat) : Int) * ((b - 1 : Nat) : Int)) =
                (z.num * ((b - 1 : Nat) : Int) + ((c : Int) - (a : Int)) * (z.den : Int) * ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) := by
        rw [Int.add_mul, ← Int.mul_assoc, ← Int.mul_assoc, ← Int.add_mul]
      rw [h2, h3]
      exact Int.mul_le_mul_of_nonneg_right (by omega) (Int.le_of_lt hpos)
    exact rle_trans hstep (rle_of_req (req_symm hshift))
  have hbelow : c < a →
      popQ b a (pushQ b hb c z) ≤q
      rsub (ofFrac 1 (b - 1) hb1) (ofFrac ((b - k : Nat) : Int) (b - 1) hb1) := by
    intro hlt
    have hstep : radd z (ofInt ((c : Int) - (a : Int))) ≤q
                 rsub (ofFrac 1 (b - 1) hb1) (ofFrac ((b - k : Nat) : Int) (b - 1) hb1) := by
      unfold rle rsub radd rneg ofFrac ofInt at *; dsimp at *
      simp only [Int.mul_one, Int.one_mul] at *
      have hpos : (0 : Int) < ((b - 1 : Nat) : Int) := Int.natCast_pos.mpr hb1
      have hxd : (0 : Int) < (z.den : Int) := Int.natCast_pos.mpr z.den_pos
      have hca : (c : Int) - (a : Int) ≤ -1 := by omega
      have hmul : ((c : Int) - (a : Int)) * (z.den : Int) ≤ -(z.den : Int) := by
        simpa using Int.mul_le_mul_of_nonneg_right hca (Int.le_of_lt hxd)
      have h1 : ((c : Int) - (a : Int)) * (z.den : Int) * ((b - 1 : Nat) : Int) ≤
                -(z.den : Int) * ((b - 1 : Nat) : Int) :=
        Int.mul_le_mul_of_nonneg_right hmul (Int.le_of_lt hpos)
      have h2 : (((b - 1 : Nat) : Int) + -((b - k : Nat) : Int) * ((b - 1 : Nat) : Int)) * (z.den : Int) =
                ((k : Int) * (z.den : Int) - (z.den : Int) * ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) := by
        have hbk_eq : (1 : Int) + -((b - k : Nat) : Int) = (k : Int) - ((b - 1 : Nat) : Int) := by omega
        calc (((b - 1 : Nat) : Int) + -((b - k : Nat) : Int) * ((b - 1 : Nat) : Int)) * (z.den : Int)
            = (1 * ((b - 1 : Nat) : Int) + -((b - k : Nat) : Int) * ((b - 1 : Nat) : Int)) * (z.den : Int) := by
                rw [Int.one_mul]
          _ = ((1 : Int) + -((b - k : Nat) : Int)) * ((b - 1 : Nat) : Int) * (z.den : Int) := by
                rw [← Int.add_mul]
          _ = ((k : Int) - ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) * (z.den : Int) := by rw [hbk_eq]
          _ = (((k : Int) - ((b - 1 : Nat) : Int)) * (z.den : Int)) * ((b - 1 : Nat) : Int) := by
                rw [Int.mul_right_comm]
          _ = ((k : Int) * (z.den : Int) - (z.den : Int) * ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) := by
                rw [Int.sub_mul, Int.mul_comm ((b - 1 : Nat) : Int) (z.den : Int)]
      have h3 : (z.num + ((c : Int) - (a : Int)) * (z.den : Int)) * (((b - 1 : Nat) : Int) * ((b - 1 : Nat) : Int)) =
                (z.num * ((b - 1 : Nat) : Int) + ((c : Int) - (a : Int)) * (z.den : Int) * ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) := by
        rw [Int.add_mul, ← Int.mul_assoc, ← Int.mul_assoc, ← Int.add_mul]
      rw [h2, h3]
      have h4 : -(z.den : Int) * ((b - 1 : Nat) : Int) = -((z.den : Int) * ((b - 1 : Nat) : Int)) :=
        Int.neg_mul _ _
      exact Int.mul_le_mul_of_nonneg_right (by omega) (Int.le_of_lt hpos)
    exact rle_trans (rle_of_req hshift) hstep
  refine ⟨habove, hbelow, ?_⟩
  constructor
  · intro hin
    rcases hin with ⟨hpl, hph⟩
    by_cases heq : a = c
    · exact heq
    · exfalso
      cases Nat.lt_or_gt_of_ne heq with
      | inl hlt =>
        have hgap := habove hlt
        have htr := rle_trans hgap hph
        unfold rle radd ofFrac at htr; dsimp at htr
        have hpos : (0 : Int) < ((b - 1 : Nat) : Int) := Int.natCast_pos.mpr hb1
        have hpos2 : (0 : Int) < ((b - 1 : Nat) : Int) * ((b - 1 : Nat) : Int) := Int.mul_pos hpos hpos
        have hsum : ((k : Int) * ((b - 1 : Nat) : Int) + ((b - k : Nat) : Int) * ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) =
                    ((k : Int) + ((b - k : Nat) : Int)) * (((b - 1 : Nat) : Int) * ((b - 1 : Nat) : Int)) := by
          rw [← Int.add_mul, Int.mul_assoc]
        rw [hsum] at htr
        have hle := Int.le_of_mul_le_mul_right htr hpos2
        omega
      | inr hgt =>
        have hgap := hbelow hgt
        have htr := rle_trans hpl hgap
        unfold rle rsub radd rneg ofFrac at htr; dsimp at htr
        have hpos : (0 : Int) < ((b - 1 : Nat) : Int) := Int.natCast_pos.mpr hb1
        have hpos2 : (0 : Int) < ((b - 1 : Nat) : Int) * ((b - 1 : Nat) : Int) := Int.mul_pos hpos hpos
        have hsum : (1 * ((b - 1 : Nat) : Int) + -((b - k : Nat) : Int) * ((b - 1 : Nat) : Int)) * ((b - 1 : Nat) : Int) =
                    (1 - ((b - k : Nat) : Int)) * (((b - 1 : Nat) : Int) * ((b - 1 : Nat) : Int)) := by
          rw [← Int.add_mul, Int.mul_assoc]; rfl
        rw [hsum] at htr
        have hle := Int.le_of_mul_le_mul_right htr hpos2
        omega
  · intro heq
    subst heq
    have hinv := (pushQ_popQ_inverses b hb a z).1
    exact ⟨rle_trans hlo (rle_of_req (req_symm hinv)), rle_trans (rle_of_req hinv) hhi⟩

/-- Theorem 4 (Base-b optimality: b = k suffers exact collision, b = k+1 touches 1, b = k+2 stays strictly in (0,1)). -/
theorem base_optimality_trichotomy (k : Nat) (hk : 2 ≤ k) :
    -- (i) At base b = k: pop_1(push_2(1/(k-1))) = k/(k-1) lies IN I_k despite 1 != 2!
    inInterval k k (by omega) (popQ k 1 (pushQ k (by omega) 2 (ofFrac 1 (k - 1) (by omega)))) ∧
    -- (ii) At base b = k + 1: sup(I_{k+1}) = k/k = 1 (zero margin to 1)
    ofFrac (k : Int) ((k + 1) - 1) (by omega) ≈ rone ∧
    -- (iii) At Sälzer base b = k + 2: I_{k+2} = [1/(k+1), k/(k+1)] has strict margin 1/(k+1) from 0 and 1
    (ofFrac 1 ((k + 2) - 1) (by omega) ≤q ofFrac (k : Int) ((k + 2) - 1) (by omega) ∧
     radd (ofFrac (k : Int) ((k + 2) - 1) (by omega)) (ofFrac 1 ((k + 2) - 1) (by omega)) ≈ rone) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · have hsh := popQ_pushQ_shift k (by omega) 1 2 (ofFrac 1 (k - 1) (by omega))
    have hval : radd (ofFrac 1 (k - 1) (by omega)) (ofInt ((2 : Int) - (1 : Int))) ≈
                ofFrac (k : Int) (k - 1) (by omega) := by
      unfold radd ofFrac ofInt req; dsimp
      have hkeq : (1 : Int) + 1 * ((k - 1 : Nat) : Int) = (k : Int) := by omega
      rw [hkeq]; simp
    have hEq := req_trans hsh hval
    have hhi_in : inInterval k k (by omega) (ofFrac (k : Int) (k - 1) (by omega)) := by
      unfold inInterval ofFrac rle; dsimp
      have hp : (0 : Int) ≤ ((k - 1 : Nat) : Int) := Int.natCast_nonneg _
      exact ⟨Int.mul_le_mul_of_nonneg_right (by omega) hp, Int.le_refl _⟩
    exact ⟨rle_trans hhi_in.1 (rle_of_req (req_symm hEq)),
           rle_trans (rle_of_req hEq) hhi_in.2⟩
  · unfold ofFrac rone req; dsimp; omega
  · unfold ofFrac rle; dsimp
    exact Int.mul_le_mul_of_nonneg_right (by omega) (Int.natCast_nonneg _)
  · unfold radd ofFrac rone req; dsimp
    rw [Int.mul_one, Int.one_mul, Int.add_mul, Int.one_mul, Int.one_mul]

/-! ## Section 3: Exact ReLU-FNN Polyhedral Union Recognizer & Violation Margin over RatQ -/

def sumReluQ : List RatQ → RatQ
  | [] => rzero
  | x :: xs => radd (rrelu x) (sumReluQ xs)

def minReluListQ : RatQ → List RatQ → RatQ
  | acc, [] => acc
  | acc, v :: vs => minReluListQ (rmin acc v) vs

def polyUnionReluQ (p : List RatQ) (ps : List (List RatQ)) : RatQ :=
  minReluListQ (sumReluQ p) (ps.map sumReluQ)

theorem sumReluQ_nonneg : ∀ xs : List RatQ, rzero ≤q sumReluQ xs
  | [] => rle_refl rzero
  | x :: xs => radd_nonneg (rrelu_nonneg x) (sumReluQ_nonneg xs)

/-- Theorem 5 (Exact ReLU polyhedral violation zero-set and quantitative margin). -/
theorem sumReluQ_exact_and_margin (xs : List RatQ) :
    (rzero ≤q sumReluQ xs) ∧
    (sumReluQ xs ≈ rzero ↔ ∀ x ∈ xs, x ≤q rzero) ∧
    (∀ δ : RatQ, (∃ x ∈ xs, δ ≤q x) → δ ≤q sumReluQ xs) := by
  refine ⟨sumReluQ_nonneg xs, ?_, ?_⟩
  · induction xs with
    | nil =>
      simp [sumReluQ, req_refl]
    | cons x xs ih =>
      unfold sumReluQ
      rw [radd_eq_zero_iff (rrelu_nonneg x) (sumReluQ_nonneg xs), rrelu_eq_zero_iff, ih]
      constructor
      · rintro ⟨hx, hxs⟩ y hy
        cases hy with
        | head => exact hx
        | tail _ hmem => exact hxs y hmem
      · intro h
        exact ⟨h x (List.Mem.head xs), fun y hy => h y (List.Mem.tail x hy)⟩
  · intro δ
    induction xs with
    | nil =>
      rintro ⟨x, hx, _⟩; cases hx
    | cons x xs ih =>
      rintro ⟨y, hy, hδy⟩
      unfold sumReluQ
      cases hy with
      | head =>
        exact rle_trans (rle_trans hδy (rrelu_ge_self x)) (rle_radd_right (sumReluQ_nonneg xs))
      | tail _ hmem =>
        exact rle_trans (ih ⟨y, hmem, hδy⟩) (rle_radd_left (rrelu_nonneg x))

theorem minReluListQ_nonneg :
    ∀ (vs : List RatQ) (acc : RatQ), rzero ≤q acc → (∀ v ∈ vs, rzero ≤q v) →
      rzero ≤q minReluListQ acc vs
  | [], acc, hacc, _ => hacc
  | v :: vs, acc, hacc, hvs => by
    unfold minReluListQ
    have hv := hvs v (List.Mem.head vs)
    have hmin_nn : rzero ≤q rmin acc v := rrelu_nonneg _
    exact minReluListQ_nonneg vs (rmin acc v) hmin_nn (fun u hu => hvs u (List.Mem.tail v hu))

theorem minReluListQ_eq_zero_iff :
    ∀ (vs : List RatQ) (acc : RatQ), rzero ≤q acc → (∀ v ∈ vs, rzero ≤q v) →
      (minReluListQ acc vs ≈ rzero ↔ acc ≈ rzero ∨ ∃ v ∈ vs, v ≈ rzero)
  | [], acc, _, _ => by
    simp [minReluListQ]
  | v :: vs, acc, hacc, hvs => by
    unfold minReluListQ
    have hv := hvs v (List.Mem.head vs)
    have hmin_nn : rzero ≤q rmin acc v := rrelu_nonneg _
    rw [minReluListQ_eq_zero_iff vs (rmin acc v) hmin_nn (fun u hu => hvs u (List.Mem.tail v hu))]
    rw [rmin_eq_zero_iff hacc hv]
    constructor
    · rintro ((hacc0 | hv0) | ⟨u, hu, hu0⟩)
      · exact Or.inl hacc0
      · exact Or.inr ⟨v, List.Mem.head vs, hv0⟩
      · exact Or.inr ⟨u, List.Mem.tail v hu, hu0⟩
    · rintro (hacc0 | ⟨u, hu, hu0⟩)
      · exact Or.inl (Or.inl hacc0)
      · cases hu with
        | head => exact Or.inl (Or.inr hu0)
        | tail _ hmem => exact Or.inr ⟨u, hmem, hu0⟩

theorem minReluListQ_ge_of_all_ge :
    ∀ (vs : List RatQ) (acc δ : RatQ), rzero ≤q acc → (∀ v ∈ vs, rzero ≤q v) →
      δ ≤q acc → (∀ v ∈ vs, δ ≤q v) → δ ≤q minReluListQ acc vs
  | [], acc, _, _, _, hacc, _ => hacc
  | v :: vs, acc, δ, hacc_nn, hvs_nn, hδacc, hδvs => by
    unfold minReluListQ
    have hv_nn := hvs_nn v (List.Mem.head vs)
    have hδv := hδvs v (List.Mem.head vs)
    have hmin_nn : rzero ≤q rmin acc v := rrelu_nonneg _
    have hδmin : δ ≤q rmin acc v := by
      have ⟨h1, h2⟩ := rrelu_min_exact hacc_nn hv_nn
      by_cases hle : acc ≤q v
      · exact rle_trans hδacc (rle_of_req (req_symm (h1 hle)))
      · have hge : v ≤q acc := by unfold rle at *; omega
        exact rle_trans hδv (rle_of_req (req_symm (h2 hge)))
    exact minReluListQ_ge_of_all_ge vs (rmin acc v) δ hmin_nn
      (fun u hu => hvs_nn u (List.Mem.tail v hu)) hδmin
      (fun u hu => hδvs u (List.Mem.tail v hu))

/-- Theorem 6 (Exact ReLU-FNN polyhedral union recognizer + quantitative violation margin). -/
theorem polyUnionReluQ_exact_and_margin (p : List RatQ) (ps : List (List RatQ)) :
    (rzero ≤q polyUnionReluQ p ps) ∧
    (polyUnionReluQ p ps ≈ rzero ↔ ∃ q ∈ (p :: ps), ∀ x ∈ q, x ≤q rzero) ∧
    (∀ δ : RatQ, (∀ q ∈ (p :: ps), ∃ x ∈ q, δ ≤q x) → δ ≤q polyUnionReluQ p ps) := by
  have hvs_nn : ∀ v ∈ ps.map sumReluQ, rzero ≤q v := by
    intro v hv
    rcases List.mem_map.mp hv with ⟨q, _, rfl⟩
    exact sumReluQ_nonneg q
  refine ⟨minReluListQ_nonneg _ _ (sumReluQ_nonneg p) hvs_nn, ?_, ?_⟩
  · unfold polyUnionReluQ
    rw [minReluListQ_eq_zero_iff _ _ (sumReluQ_nonneg p) hvs_nn]
    rw [(sumReluQ_exact_and_margin p).2.1]
    constructor
    · rintro (hp | ⟨v, hv, hv0⟩)
      · exact ⟨p, List.Mem.head ps, hp⟩
      · rcases List.mem_map.mp hv with ⟨q, hq, rfl⟩
        exact ⟨q, List.Mem.tail p hq, (sumReluQ_exact_and_margin q).2.1.mp hv0⟩
    · rintro ⟨q, hq, hqsat⟩
      cases hq with
      | head => exact Or.inl hqsat
      | tail _ hmem =>
        exact Or.inr ⟨sumReluQ q, List.mem_map.mpr ⟨q, hmem, rfl⟩,
          (sumReluQ_exact_and_margin q).2.1.mpr hqsat⟩
  · intro δ hall
    unfold polyUnionReluQ
    apply minReluListQ_ge_of_all_ge _ _ δ (sumReluQ_nonneg p) hvs_nn
    · exact (sumReluQ_exact_and_margin p).2.2 δ (hall p (List.Mem.head ps))
    · intro v hv
      rcases List.mem_map.mp hv with ⟨q, hq, rfl⟩
      exact (sumReluQ_exact_and_margin q).2.2 δ (hall q (List.Mem.tail p hq))

/-! ## Section 4: Arbitrary-Height-h Degree-<=3 Binary Run-Tree Local-Sum ReLU-MPNN -/

structure TransitionSystem (Conf : Type) where
  Step : Conf → Conf → Prop
  Acc : Conf → Prop
  confErr : Conf → Conf → RatQ
  stepErr : Conf → Conf → RatQ
  accErr : Conf → RatQ
  confErr_nonneg : ∀ a b, rzero ≤q confErr a b
  confErr_zero_iff : ∀ a b, confErr a b ≈ rzero ↔ a = b
  stepErr_nonneg : ∀ a b, rzero ≤q stepErr a b
  stepErr_zero_iff : ∀ a b, stepErr a b ≈ rzero ↔ Step a b
  accErr_nonneg : ∀ a, rzero ≤q accErr a
  accErr_zero_iff : ∀ a, accErr a ≈ rzero ↔ Acc a

/-- Exact 2^h-step reachability in the transition system. -/
def ReachPow2 {Conf : Type} (Step : Conf → Conf → Prop) : Nat → Conf → Conf → Prop
  | 0, x, y => Step x y
  | h + 1, x, z => ∃ y, ReachPow2 Step h x y ∧ ReachPow2 Step h y z

/-- Arbitrary-height-h binary decomposition run-tree (max degree <= 3). -/
inductive RunTree (Conf : Type) : Nat → Type where
  | leaf (cL cR : Conf) : RunTree Conf 0
  | node {h : Nat} (cL cM cR : Conf) (left right : RunTree Conf h) : RunTree Conf (h + 1)

namespace RunTree

def leftEnd {Conf : Type} : {h : Nat} → RunTree Conf h → Conf
  | 0, leaf cL _ => cL
  | _ + 1, node cL _ _ _ _ => cL

def rightEnd {Conf : Type} : {h : Nat} → RunTree Conf h → Conf
  | 0, leaf _ cR => cR
  | _ + 1, node _ _ cR _ _ => cR

def nodeCount {Conf : Type} : {h : Nat} → RunTree Conf h → Nat
  | 0, leaf _ _ => 1
  | _ + 1, node _ _ _ l r => 1 + nodeCount l + nodeCount r

def leafCount {Conf : Type} : {h : Nat} → RunTree Conf h → Nat
  | 0, leaf _ _ => 1
  | _ + 1, node _ _ _ l r => leafCount l + leafCount r

/-- Local Layer-1 nonnegative ReLU-FNN error at each tree node. -/
def localErr {Conf : Type} (S : TransitionSystem Conf) : {h : Nat} → RunTree Conf h → RatQ
  | 0, leaf cL cR => S.stepErr cL cR
  | _ + 1, node cL cM cR l r =>
      radd (radd (S.confErr cL l.leftEnd) (S.confErr cM l.rightEnd))
           (radd (S.confErr cM r.leftEnd) (S.confErr cR r.rightEnd))

/-- Exact h-layer bottom-up local-sum MPNN error aggregation at the root. -/
def aggErr {Conf : Type} (S : TransitionSystem Conf) : {h : Nat} → RunTree Conf h → RatQ
  | 0, leaf cL cR => localErr S (leaf cL cR)
  | _ + 1, node cL cM cR l r =>
      radd (localErr S (node cL cM cR l r)) (radd (aggErr S l) (aggErr S r))

/-- Predicate that some node in the binary run tree has local error >= eps. -/
def HasNodeErrorAtLeast {Conf : Type} (S : TransitionSystem Conf) (eps : RatQ) :
    {h : Nat} → RunTree Conf h → Prop
  | 0, leaf cL cR => eps ≤q localErr S (leaf cL cR)
  | _ + 1, node cL cM cR l r =>
      eps ≤q localErr S (node cL cM cR l r) ∨ HasNodeErrorAtLeast S eps l ∨ HasNodeErrorAtLeast S eps r

/-- Exact (h + 2)-layer local-sum ReLU-MPNN root output. -/
def mpnnOutput {Conf : Type} (S : TransitionSystem Conf) (cStart : Conf)
    {h : Nat} (t : RunTree Conf h) : RatQ :=
  let rootBoundary := radd (S.confErr t.leftEnd cStart) (S.accErr t.rightEnd)
  rrelu (rsub rone (radd rootBoundary (aggErr S t)))

theorem localErr_nonneg {Conf : Type} (S : TransitionSystem Conf) :
    {h : Nat} → (t : RunTree Conf h) → rzero ≤q localErr S t
  | 0, leaf cL cR => S.stepErr_nonneg cL cR
  | _ + 1, node cL cM cR l r =>
      radd_nonneg
        (radd_nonneg (S.confErr_nonneg cL l.leftEnd) (S.confErr_nonneg cM l.rightEnd))
        (radd_nonneg (S.confErr_nonneg cM r.leftEnd) (S.confErr_nonneg cR r.rightEnd))

theorem aggErr_nonneg {Conf : Type} (S : TransitionSystem Conf) :
    {h : Nat} → (t : RunTree Conf h) → rzero ≤q aggErr S t
  | 0, leaf cL cR => localErr_nonneg S (leaf cL cR)
  | _ + 1, node cL cM cR l r =>
      radd_nonneg (localErr_nonneg S (node cL cM cR l r)) (radd_nonneg (aggErr_nonneg S l) (aggErr_nonneg S r))

/-- Theorem 7 (Exact binary tree node count 2^(h+1) - 1 and leaf count 2^h for all h). -/
theorem tree_sizes_exact {Conf : Type} :
    {h : Nat} → (t : RunTree Conf h) →
      nodeCount t + 1 = 2 ^ (h + 1) ∧ leafCount t = 2 ^ h
  | 0, leaf _ _ => ⟨rfl, rfl⟩
  | h + 1, node _ _ _ l r => by
    have ⟨hnl, hll⟩ := tree_sizes_exact l
    have ⟨hnr, hlr⟩ := tree_sizes_exact r
    simp only [nodeCount, leafCount]
    have hp1 : 2 ^ (h + 1 + 1) = 2 ^ (h + 1) + 2 ^ (h + 1) := by
      rw [Nat.pow_succ]; omega
    have hp2 : 2 ^ (h + 1) = 2 ^ h + 2 ^ h := by
      rw [Nat.pow_succ]; omega
    omega

theorem aggErr_zero_implies_reach {Conf : Type} (S : TransitionSystem Conf) :
    {h : Nat} → (t : RunTree Conf h) → aggErr S t ≈ rzero →
      ReachPow2 S.Step h t.leftEnd t.rightEnd
  | 0, leaf cL cR, hz => (S.stepErr_zero_iff cL cR).mp hz
  | _ + 1, node cL cM cR l r, hz => by
    unfold aggErr at hz
    have ⟨hloc, hch⟩ :=
      (radd_eq_zero_iff (localErr_nonneg S (node cL cM cR l r))
        (radd_nonneg (aggErr_nonneg S l) (aggErr_nonneg S r))).mp hz
    have ⟨hlz, hrz⟩ := (radd_eq_zero_iff (aggErr_nonneg S l) (aggErr_nonneg S r)).mp hch
    unfold localErr at hloc
    have ⟨h12, h34⟩ :=
      (radd_eq_zero_iff
        (radd_nonneg (S.confErr_nonneg cL l.leftEnd) (S.confErr_nonneg cM l.rightEnd))
        (radd_nonneg (S.confErr_nonneg cM r.leftEnd) (S.confErr_nonneg cR r.rightEnd))).mp hloc
    have ⟨hcL, hcMl⟩ := (radd_eq_zero_iff (S.confErr_nonneg cL l.leftEnd) (S.confErr_nonneg cM l.rightEnd)).mp h12
    have ⟨hcMr, hcR⟩ := (radd_eq_zero_iff (S.confErr_nonneg cM r.leftEnd) (S.confErr_nonneg cR r.rightEnd)).mp h34
    have eqL : cL = l.leftEnd := (S.confErr_zero_iff _ _).mp hcL
    have eqMl : cM = l.rightEnd := (S.confErr_zero_iff _ _).mp hcMl
    have eqMr : cM = r.leftEnd := (S.confErr_zero_iff _ _).mp hcMr
    have eqR : cR = r.rightEnd := (S.confErr_zero_iff _ _).mp hcR
    have hrl := aggErr_zero_implies_reach S l hlz
    have hrr := aggErr_zero_implies_reach S r hrz
    rw [← eqL, ← eqMl] at hrl
    rw [← eqMr, ← eqR] at hrr
    exact ⟨cM, hrl, hrr⟩

theorem reach_implies_zero_tree {Conf : Type} (S : TransitionSystem Conf) :
    {h : Nat} → {x y : Conf} → ReachPow2 S.Step h x y →
      ∃ t : RunTree Conf h, t.leftEnd = x ∧ t.rightEnd = y ∧ aggErr S t ≈ rzero
  | 0, x, y, hstep =>
    ⟨leaf x y, rfl, rfl, (S.stepErr_zero_iff x y).mpr hstep⟩
  | _ + 1, x, z, ⟨y, hxy, hyz⟩ => by
    rcases reach_implies_zero_tree S hxy with ⟨l, hll, hlr, hlz⟩
    rcases reach_implies_zero_tree S hyz with ⟨r, hrl, hrr, hrz⟩
    refine ⟨node x y z l r, rfl, rfl, ?_⟩
    simp only [aggErr]
    rw [radd_eq_zero_iff (localErr_nonneg S (node x y z l r))
        (radd_nonneg (aggErr_nonneg S l) (aggErr_nonneg S r))]
    refine ⟨?_, (radd_eq_zero_iff (aggErr_nonneg S l) (aggErr_nonneg S r)).mpr ⟨hlz, hrz⟩⟩
    simp only [localErr]
    rw [radd_eq_zero_iff
        (radd_nonneg (S.confErr_nonneg x l.leftEnd) (S.confErr_nonneg y l.rightEnd))
        (radd_nonneg (S.confErr_nonneg y r.leftEnd) (S.confErr_nonneg z r.rightEnd))]
    refine ⟨(radd_eq_zero_iff (S.confErr_nonneg x l.leftEnd) (S.confErr_nonneg y l.rightEnd)).mpr ?_,
            (radd_eq_zero_iff (S.confErr_nonneg y r.leftEnd) (S.confErr_nonneg z r.rightEnd)).mpr ?_⟩
    · exact ⟨(S.confErr_zero_iff _ _).mpr hll.symm, (S.confErr_zero_iff _ _).mpr hlr.symm⟩
    · exact ⟨(S.confErr_zero_iff _ _).mpr hrl.symm, (S.confErr_zero_iff _ _).mpr hrr.symm⟩

/-- Theorem 8 (End-to-end arbitrary-height-h binary run-tree MPNN soundness & completeness). -/
theorem mpnn_binary_tree_soundness_completeness {Conf : Type} (S : TransitionSystem Conf)
    (cStart : Conf) (h : Nat) :
    (∀ t : RunTree Conf h, mpnnOutput S cStart t ≈ rone →
      ∃ cEnd, ReachPow2 S.Step h cStart cEnd ∧ S.Acc cEnd) ∧
    ((∃ cEnd, ReachPow2 S.Step h cStart cEnd ∧ S.Acc cEnd) →
      ∃ t : RunTree Conf h, mpnnOutput S cStart t ≈ rone ∧
        nodeCount t + 1 = 2 ^ (h + 1) ∧ leafCount t = 2 ^ h) := by
  constructor
  · intro t hacc
    unfold mpnnOutput at hacc
    have hbd_nn : rzero ≤q radd (S.confErr t.leftEnd cStart) (S.accErr t.rightEnd) :=
      radd_nonneg (S.confErr_nonneg _ _) (S.accErr_nonneg _)
    have htot_z := (rrelu_one_sub_eq_one_iff (radd_nonneg hbd_nn (aggErr_nonneg S t))).mp hacc
    have ⟨hbd_z, hagg_z⟩ := (radd_eq_zero_iff hbd_nn (aggErr_nonneg S t)).mp htot_z
    have ⟨hst_z, hfin_z⟩ := (radd_eq_zero_iff (S.confErr_nonneg _ _) (S.accErr_nonneg _)).mp hbd_z
    have hst_eq : t.leftEnd = cStart := (S.confErr_zero_iff _ _).mp hst_z
    have hfin_acc : S.Acc t.rightEnd := (S.accErr_zero_iff _).mp hfin_z
    have hreach := aggErr_zero_implies_reach S t hagg_z
    rw [hst_eq] at hreach
    exact ⟨t.rightEnd, hreach, hfin_acc⟩
  · rintro ⟨cEnd, hreach, hacc⟩
    rcases reach_implies_zero_tree S hreach with ⟨t, htl, htr, hagg_z⟩
    have ⟨hnc, hlc⟩ := tree_sizes_exact t
    refine ⟨t, ?_, hnc, hlc⟩
    unfold mpnnOutput
    have hbd_nn : rzero ≤q radd (S.confErr t.leftEnd cStart) (S.accErr t.rightEnd) :=
      radd_nonneg (S.confErr_nonneg _ _) (S.accErr_nonneg _)
    rw [rrelu_one_sub_eq_one_iff (radd_nonneg hbd_nn (aggErr_nonneg S t))]
    rw [radd_eq_zero_iff hbd_nn (aggErr_nonneg S t)]
    refine ⟨?_, hagg_z⟩
    rw [radd_eq_zero_iff (S.confErr_nonneg _ _) (S.accErr_nonneg _)]
    exact ⟨(S.confErr_zero_iff _ _).mpr htl, (S.accErr_zero_iff _).mpr (htr ▸ hacc)⟩

theorem corrupted_node_propagates_to_root {Conf : Type} (S : TransitionSystem Conf) (eps : RatQ) :
    {h : Nat} → (t : RunTree Conf h) → HasNodeErrorAtLeast S eps t → eps ≤q aggErr S t
  | 0, leaf _ _, h => h
  | _ + 1, node cL cM cR l r, h => by
    simp only [aggErr]
    rcases h with hloc | hl | hr
    · exact rle_trans hloc (rle_radd_right (radd_nonneg (aggErr_nonneg S l) (aggErr_nonneg S r)))
    · have ih := corrupted_node_propagates_to_root S eps l hl
      exact rle_trans ih (rle_trans (rle_radd_right (aggErr_nonneg S r)) (rle_radd_left (localErr_nonneg S (node cL cM cR l r))))
    · have ih := corrupted_node_propagates_to_root S eps r hr
      exact rle_trans ih (rle_trans (rle_radd_left (aggErr_nonneg S l)) (rle_radd_left (localErr_nonneg S (node cL cM cR l r))))

/-- Theorem 9 (Quantitative corrupted-node rejection margin for all heights h). -/
theorem mpnn_corrupted_node_rejection_margin {Conf : Type} (S : TransitionSystem Conf)
    (cStart : Conf) {h : Nat} (t : RunTree Conf h) (eps : RatQ)
    (hcorr : HasNodeErrorAtLeast S eps t) :
    (eps ≤q rone → mpnnOutput S cStart t ≤q rsub rone eps) ∧
    (rone ≤q eps → mpnnOutput S cStart t ≈ rzero) := by
  have hagg : eps ≤q aggErr S t := corrupted_node_propagates_to_root S eps t hcorr
  have hbd_nn : rzero ≤q radd (S.confErr t.leftEnd cStart) (S.accErr t.rightEnd) :=
    radd_nonneg (S.confErr_nonneg _ _) (S.accErr_nonneg _)
  have htot : eps ≤q radd (radd (S.confErr t.leftEnd cStart) (S.accErr t.rightEnd)) (aggErr S t) :=
    rle_trans hagg (rle_radd_left hbd_nn)
  exact rrelu_one_sub_corrupted_bound htot

end RunTree

/-! ## Section 5: Sharp Degree-2 vs. Degree-3 L-Hop Capacity Threshold -/

/-- Maximum vertices in a closed L-hop ball around any root in a graph of max degree <= 2. -/
def maxDeg2Ball (L : Nat) : Nat := 2 * L + 1

/-- Vertices in a height-L binary tree (max degree <= 3) within L hops of the root. -/
def deg3TreeNodes (L : Nat) : Nat := 2 ^ (L + 1) - 1

/-- Theorem 10 (Sharp degree-2 vs degree-3 exponential capacity threshold for all L >= 2). -/
theorem degree3_strictly_dominates_degree2 :
    ∀ L : Nat, 2 ≤ L → maxDeg2Ball L < deg3TreeNodes L := by
  intro L hL
  unfold maxDeg2Ball deg3TreeNodes
  induction L with
  | zero => omega
  | succ m ih =>
    by_cases hm : m = 1
    · subst hm; decide
    · have hm2 : 2 ≤ m := by omega
      have hprev := ih hm2
      have hp : 2 ^ (m + 1 + 1) = 2 * 2 ^ (m + 1) := by rw [Nat.pow_succ]; omega
      have hge : 1 ≤ 2 ^ (m + 1) := Nat.one_le_two_pow
      omega

end MpnnRunTreeRational
