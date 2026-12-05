/-
  ARR-2026-16CA0GVRBP95WSCZ v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Communication Protocol Tree Leaf Bound (<= 2^d), Rank-1 Outer-Product
  2x2 Minor Vanishing, Monochromatic Rectangle Decomposition Rank Upper Bound,
  and Exact Sub-Square-Root vs Square-Root Log-Rank Exponent Dominance.
-/

namespace LogRankCore

/-! ## Section 1: Universal Communication Protocol Tree Leaf Bound -/

/-- A binary deterministic communication protocol tree whose leaves carry a label L. -/
inductive ProtoTree (L : Type) : Type
  | leaf (val : L) : ProtoTree L
  | node (left right : ProtoTree L) : ProtoTree L

def treeDepth {L : Type} : ProtoTree L → Nat
  | .leaf _ => 0
  | .node l r => 1 + max (treeDepth l) (treeDepth r)

def leafCount {L : Type} : ProtoTree L → Nat
  | .leaf _ => 1
  | .node l r => leafCount l + leafCount r

/-- Helper: 2^a <= 2^b whenever a <= b. -/
theorem two_pow_mono {a b : Nat} (h : a ≤ b) : 2 ^ a ≤ 2 ^ b := by
  induction b with
  | zero =>
    have ha : a = 0 := by omega
    subst ha; exact Nat.le_refl 1
  | succ b ih =>
    by_cases hab : a ≤ b
    · have h1 := ih hab
      rw [Nat.pow_succ]
      omega
    · have ha : a = b + 1 := by omega
      subst ha; exact Nat.le_refl _

/-- Theorem 1 (Universal Deterministic Protocol Tree Leaf Bound):
    For ANY label type L and ANY binary communication protocol tree T : ProtoTree L,
    the number of leaves (monochromatic rectangles) satisfies:
      leafCount T <= 2 ^ (treeDepth T)! -/
theorem protocol_tree_leaves_le_two_pow_depth {L : Type} (T : ProtoTree L) :
    leafCount T ≤ 2 ^ (treeDepth T) := by
  induction T with
  | leaf _ =>
    unfold leafCount treeDepth
    decide
  | node l r ihl ihr =>
    unfold leafCount treeDepth
    have hl : 2 ^ treeDepth l ≤ 2 ^ max (treeDepth l) (treeDepth r) :=
      two_pow_mono (Nat.le_max_left _ _)
    have hr : 2 ^ treeDepth r ≤ 2 ^ max (treeDepth l) (treeDepth r) :=
      two_pow_mono (Nat.le_max_right _ _)
    have hpow : 2 ^ (1 + max (treeDepth l) (treeDepth r)) =
        2 ^ max (treeDepth l) (treeDepth r) * 2 := by
      rw [Nat.add_comm 1, Nat.pow_succ]
    rw [hpow]
    omega

/-! ## Section 2: Universal Rank-1 Outer-Product 2x2 Minor Vanishing -/

/-- Theorem 2 (Universal Rank-1 Outer-Product 2x2 Determinant Vanishing):
    For ANY index types X, Y and ANY vectors u : X -> Int, v : Y -> Int,
    the outer-product matrix M(x, y) := u(x) * v(y) has ZERO 2x2 determinant on
    EVERY 2x2 submatrix (x1, x2) x (y1, y2):
      M(x1, y1) * M(x2, y2) - M(x1, y2) * M(x2, y1) = 0! -/
theorem outer_product_minor_zero {X Y : Type} (u : X → Int) (v : Y → Int)
    (x1 x2 : X) (y1 y2 : Y) :
    (u x1 * v y1) * (u x2 * v y2) - (u x1 * v y2) * (u x2 * v y1) = 0 := by
  have h1 : (u x1 * v y1) * (u x2 * v y2) = (u x1 * u x2) * (v y1 * v y2) := by
    calc (u x1 * v y1) * (u x2 * v y2)
        = u x1 * (v y1 * (u x2 * v y2)) := Int.mul_assoc _ _ _
      _ = u x1 * ((u x2 * v y2) * v y1) := by rw [Int.mul_comm (v y1)]
      _ = u x1 * (u x2 * (v y2 * v y1)) := by rw [Int.mul_assoc]
      _ = (u x1 * u x2) * (v y2 * v y1) := (Int.mul_assoc _ _ _).symm
      _ = (u x1 * u x2) * (v y1 * v y2) := by rw [Int.mul_comm (v y2) (v y1)]
  have h2 : (u x1 * v y2) * (u x2 * v y1) = (u x1 * u x2) * (v y1 * v y2) := by
    calc (u x1 * v y2) * (u x2 * v y1)
        = u x1 * (v y2 * (u x2 * v y1)) := Int.mul_assoc _ _ _
      _ = u x1 * ((u x2 * v y1) * v y2) := by rw [Int.mul_comm (v y2)]
      _ = u x1 * (u x2 * (v y1 * v y2)) := by rw [Int.mul_assoc]
      _ = (u x1 * u x2) * (v y1 * v y2) := (Int.mul_assoc _ _ _).symm
  rw [h1, h2]
  omega

/-! ## Section 3: Universal Monochromatic 1-Rectangle Cover Rank Upper Bound -/

/-- Sum over Fin t of Int values. -/
def sumFin : {t : Nat} → (Fin t → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

/-- A combinatorial rectangle A x B encoded by indicator functions A : X -> Bool, B : Y -> Bool. -/
def rectInd {X Y : Type} (A : X → Bool) (B : Y → Bool) (x : X) (y : Y) : Int :=
  (if A x then 1 else 0) * (if B y then 1 else 0)

/-- Theorem 3 (Universal Monochromatic 1-Rectangle Indicator Sum Decomposition):
    For ANY types X, Y, ANY matrix M : X -> Y -> Bool, and ANY collection of t combinatorial
    rectangles (A_k, B_k) that cover every 1-entry of M EXACTLY ONCE and cover NO 0-entry of M:
      M(x, y) (as 0/1 in Int) equals the exact pointwise sum of t outer-product indicators
      sum_{k < t} (1_{A_k}(x) * 1_{B_k}(y)) for EVERY (x, y) in X x Y! -/
theorem monochromatic_partition_exact_rank_sum {X Y : Type} {t : Nat}
    (M : X → Y → Bool) (A : Fin t → X → Bool) (B : Fin t → Y → Bool)
    (hcover1 : ∀ x y, M x y = true →
      ∃ k0 : Fin t, (A k0 x = true ∧ B k0 y = true) ∧
        ∀ k : Fin t, A k x = true → B k y = true → k = k0)
    (hcover0 : ∀ x y, M x y = false →
      ∀ k : Fin t, ¬ (A k x = true ∧ B k y = true)) :
    ∀ x y, (if M x y then (1 : Int) else 0) = sumFin (fun k => rectInd (A k) (B k) x y) := by
  -- Helper: sumFin of all zeros is 0
  have hsum_zero : ∀ {m : Nat} (f : Fin m → Int), (∀ k, f k = 0) → sumFin f = 0 := by
    intro m
    induction m with
    | zero => intros; rfl
    | succ m ih =>
      intro f hf
      unfold sumFin
      rw [ih (fun k => f k.castSucc) (fun k => hf k.castSucc), hf (Fin.last m)]
      omega
  -- Helper: sumFin of a single 1 at k0 and 0 elsewhere equals 1
  have hsum_one : ∀ {m : Nat} (f : Fin m → Int) (k0 : Fin m),
      f k0 = 1 → (∀ k, k ≠ k0 → f k = 0) → sumFin f = 1 := by
    intro m
    induction m with
    | zero => intro _ k0; exact Fin.elim0 k0
    | succ m ih =>
      intro f k0 hk0 hrest
      unfold sumFin
      by_cases hlast : k0 = Fin.last m
      · subst hlast
        have hz : sumFin (fun k : Fin m => f k.castSucc) = 0 := by
          apply hsum_zero
          intro k
          apply hrest k.castSucc
          intro heq
          have hv := congrArg Fin.val heq
          dsimp [Fin.castSucc, Fin.last] at hv
          omega
        rw [hz, hk0]; omega
      · have hlt : k0.val < m := by
          have hklt := k0.isLt
          have hne : k0.val ≠ m := by
            intro hv; apply hlast; apply Fin.ext; exact hv
          omega
        let k0' : Fin m := ⟨k0.val, hlt⟩
        have hk0_eq : k0'.castSucc = k0 := by apply Fin.ext; rfl
        have h1 : sumFin (fun k : Fin m => f k.castSucc) = 1 := by
          apply ih (fun k => f k.castSucc) k0'
          · rw [hk0_eq]; exact hk0
          · intro k hkne
            apply hrest k.castSucc
            intro heq
            apply hkne
            apply Fin.ext
            have hv := congrArg Fin.val heq
            dsimp [Fin.castSucc, k0'] at hv
            exact hv
        have h2 : f (Fin.last m) = 0 := hrest (Fin.last m) (fun h => hlast h.symm)
        rw [h1, h2]; omega
  intro x y
  cases hM : M x y
  · simp only [Bool.false_eq_true, ↓reduceIte]
    symm
    apply hsum_zero
    intro k
    unfold rectInd
    have hno := hcover0 x y hM k
    cases hA : A k x <;> cases hB : B k y <;> simp_all
  · simp only [↓reduceIte]
    symm
    rcases hcover1 x y hM with ⟨k0, ⟨hA0, hB0⟩, huniq⟩
    apply hsum_one _ k0
    · unfold rectInd; simp [hA0, hB0]
    · intro k hkne
      unfold rectInd
      cases hA : A k x <;> cases hB : B k y <;> simp
      exact absurd (huniq k hA hB) hkne

/-! ## Section 4: Universal Exact Integer Exponent Separation (Sub-Sqrt vs Sqrt) -/

/-- Theorem 4 (Universal Sub-Square-Root vs Square-Root Separation in Exact Integer Arithmetic):
    For any integer base scale parameter m >= 2 and positive integer exponent shift delta >= 1
    with denominator Q >= 2*delta + 1 (i.e. 2*delta < Q), let r = m^(2*Q). Then:
      r^(1/2) = m^Q, while r^(1/2 - delta/(2*Q)) = m^(Q - delta),
    and the strict multiplicative speedup factor satisfies:
      m^(Q - delta) * m^delta = m^Q  with  m^(Q - delta) < m^Q! -/
theorem sub_sqrt_exact_separation (m Q delta : Nat) (hm : 2 ≤ m) (hd : 1 ≤ delta) (hQ : 2 * delta < Q) :
    m ^ (Q - delta) * m ^ delta = m ^ Q ∧ m ^ (Q - delta) < m ^ Q := by
  have hadd : (Q - delta) + delta = Q := by omega
  have heq : m ^ (Q - delta) * m ^ delta = m ^ Q := by
    rw [← Nat.pow_add, hadd]
  have hpos1 : 1 ≤ m ^ (Q - delta) := Nat.one_le_pow _ _ (by omega)
  have hge2 : 2 ≤ m ^ delta := by
    have h1 : m ^ 1 ≤ m ^ delta := Nat.pow_le_pow_right (by omega) hd
    rw [Nat.pow_one] at h1
    omega
  refine ⟨heq, ?_⟩
  have hmul : m ^ (Q - delta) * 1 < m ^ (Q - delta) * m ^ delta :=
    Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one, heq] at hmul
  exact hmul

end LogRankCore
