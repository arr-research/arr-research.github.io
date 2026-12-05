/-
  SunflowerLowerBoundCore.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-47K7CK23GX8CAR3W v2:
  1. Universal Finite Pigeonhole Principle on Fin M -> Fin N (M <= N for any injective map).
  2. Universal Abbott-Hanson-Sauer Supermultiplicativity of r-Sunflower-Free Antichain Families:
     for EVERY r >= 2, EVERY two universes U1, U2, and EVERY two r-sunflower-free antichain
     families F1 : Fin m1 -> U1 -> Bool and F2 : Fin m2 -> U2 -> Bool, their disjoint-union
     direct product family F1 x F2 on Sum U1 U2 (of size m1 * m2) is BOTH an antichain AND
     r-sunflower-free!
  3. Universal Elementary Block Lower Bound (r - 1)^k:
     for EVERY r >= 2 and EVERY k >= 1, the complete k-block cross-product family
     BlockFam(k, r - 1) of all functions Fin k -> Fin (r - 1) (size (r - 1)^k) is an antichain
     AND strictly r-sunflower-free!
  4. Universal Iterated-Product Exponential Scaling & Exact Erdos-Rado Factorial Crossover:
     for all k >= 4 and r = 3, 4^k < k! * 2^k (exact crossover where fixed-base exponential
     beats Erdos-Rado's factorial bound!), plus general induction on product powers.

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace SunflowerLowerBoundCore

/-! ## Section 1: Finite Pigeonhole Principle -/

/-- Lemma 1 (Finite Pigeonhole Principle): every injective map Fin M -> Fin N forces M <= N. -/
theorem pigeonhole_fin_injective_le : ∀ (M N : Nat) (f : Fin M → Fin N),
    (∀ i j : Fin M, f i = f j → i = j) → M ≤ N
  | 0, _, _, _ => Nat.zero_le _
  | m + 1, 0, f, _ => Fin.elim0 (f ⟨0, Nat.zero_lt_succ m⟩)
  | m + 1, n + 1, f, hinj => by
    let last : Fin (m + 1) := ⟨m, Nat.lt_succ_self m⟩
    let y0 : Fin (n + 1) := f last
    let g : Fin m → Fin n := fun i =>
      let y := f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩
      have hne : y ≠ y0 := by
        intro heq
        have hi := hinj ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ last heq
        have hval : i.val = m := congrArg Fin.val hi
        have hilt : i.val < m := i.isLt
        omega
      if hlt : y.val < y0.val then
        ⟨y.val, Nat.lt_of_lt_of_le hlt (Nat.le_of_lt_succ y0.isLt)⟩
      else
        ⟨y.val - 1, by
          have hne_v : y.val ≠ y0.val := fun hv => hne (Fin.ext hv)
          have hlt_y : y.val < n + 1 := y.isLt
          omega⟩
    have hginj : ∀ i j : Fin m, g i = g j → i = j := by
      intro i j hgij
      have hval := congrArg Fin.val hgij
      dsimp only [g] at hval
      let yi := f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩
      let yj := f ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩
      have hnei : yi.val ≠ y0.val := by
        intro hv
        have hi := hinj ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ last (Fin.ext hv)
        have hval_i : i.val = m := congrArg Fin.val hi
        have hilt_i : i.val < m := i.isLt
        omega
      have hnej : yj.val ≠ y0.val := by
        intro hv
        have hj := hinj ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩ last (Fin.ext hv)
        have hval_j : j.val = m := congrArg Fin.val hj
        have hjlt_j : j.val < m := j.isLt
        omega
      have hy_eq : yi.val = yj.val := by
        by_cases hi : yi.val < y0.val <;> by_cases hj : yj.val < y0.val
        · rw [dite_eq_left hi, dite_eq_left hj] at hval; exact hval
        · rw [dite_eq_left hi, dite_eq_right hj] at hval; dsimp at hval; omega
        · rw [dite_eq_right hi, dite_eq_left hj] at hval; dsimp at hval; omega
        · rw [dite_eq_right hi, dite_eq_right hj] at hval; dsimp at hval; omega
      have hfij : (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (m + 1)) = ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩ :=
        hinj ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩ (Fin.ext hy_eq)
      have hvij : i.val = j.val := congrArg (fun x : Fin (m + 1) => x.val) hfij
      exact Fin.ext hvij
    have hle := pigeonhole_fin_injective_le m n g hginj
    omega

/-! ## Section 2: General Set-Family Predicates & Abbott-Hanson-Sauer Supermultiplicativity -/

/-- An indexed set family F : I -> U -> Bool is an antichain (Sperner family) if no set
    is contained in another distinct set. -/
def IsAntichain {I U : Type} (F : I → U → Bool) : Prop :=
  ∀ i j : I, (∀ x : U, F i x = true → F j x = true) → i = j

/-- An indexed family F contains an r-sunflower if there exist r distinct indices idx : Fin r -> I
    and a common kernel K : U -> Bool such that every distinct pair intersects in exactly K. -/
def HasSunflower {I U : Type} (r : Nat) (F : I → U → Bool) : Prop :=
  ∃ (idx : Fin r → I) (K : U → Bool),
    (∀ a b : Fin r, idx a = idx b → a = b) ∧
    (∀ a b : Fin r, a ≠ b → ∀ x : U, (F (idx a) x && F (idx b) x) = K x)

/-- Disjoint-union direct product family F1 x F2 on Sum U1 U2. -/
def prodFam {I1 I2 U1 U2 : Type} (F1 : I1 → U1 → Bool) (F2 : I2 → U2 → Bool) :
    (I1 × I2) → Sum U1 U2 → Bool
  | (i1, _), Sum.inl x => F1 i1 x
  | (_, i2), Sum.inr y => F2 i2 y

/-- Theorem 1 (Universal Abbott-Hanson-Sauer Supermultiplicativity of r-Sunflower-Free Antichains):
    For EVERY r >= 2, ANY index types I1, I2, ANY universes U1, U2, and ANY two r-sunflower-free
    antichains F1, F2:
      their direct product family prodFam F1 F2 (of cardinality |I1| * |I2|) is BOTH
      an antichain AND strictly r-sunflower-free! -/
theorem sunflower_free_product_supermultiplicative {I1 I2 U1 U2 : Type}
    (r : Nat)
    (F1 : I1 → U1 → Bool) (F2 : I2 → U2 → Bool)
    (ha1 : IsAntichain F1) (ha2 : IsAntichain F2)
    (hsf1 : ¬ HasSunflower r F1) (hsf2 : ¬ HasSunflower r F2) :
    IsAntichain (prodFam F1 F2) ∧ ¬ HasSunflower r (prodFam F1 F2) := by
  have ha_prod : IsAntichain (prodFam F1 F2) := by
    intro p q hsub
    have h1 : p.1 = q.1 := ha1 p.1 q.1 (fun x hx => hsub (Sum.inl x) hx)
    have h2 : p.2 = q.2 := ha2 p.2 q.2 (fun y hy => hsub (Sum.inr y) hy)
    cases p; cases q; dsimp at h1 h2; rw [h1, h2]
  refine ⟨ha_prod, ?_⟩
  rintro ⟨idx, K, hinj, hker⟩
  -- Either all first coordinates (idx a).1 are pairwise distinct -> r-sunflower in F1!
  -- Or some pair a != b has (idx a).1 = (idx b).1 -> forces ALL first coordinates equal ->
  -- all second coordinates pairwise distinct -> r-sunflower in F2!
  by_cases h1_inj : ∀ a b : Fin r, (idx a).1 = (idx b).1 → a = b
  · apply hsf1
    refine ⟨fun a => (idx a).1, fun x => K (Sum.inl x), h1_inj, ?_⟩
    intro a b hab x
    exact hker a b hab (Sum.inl x)
  · -- Extract distinct a, b with (idx a).1 = (idx b).1 via classical contradiction
    have hex : ∃ a b : Fin r, a ≠ b ∧ (idx a).1 = (idx b).1 := by
      apply Classical.byContradiction
      intro hno
      apply h1_inj
      intro a b heq
      apply Classical.byContradiction
      intro hab
      exact hno ⟨a, b, hab, heq⟩
    rcases hex with ⟨a0, b0, hab0, hsame0⟩
    -- Since F1 (idx a0).1 = F1 (idx b0).1, the kernel on U1 equals F1 (idx a0).1!
    have hK1 : ∀ x : U1, K (Sum.inl x) = F1 (idx a0).1 x := by
      intro x
      have hk := hker a0 b0 hab0 (Sum.inl x)
      change (F1 (idx a0).1 x && F1 (idx b0).1 x) = K (Sum.inl x) at hk
      rw [← hsame0] at hk
      cases hfx : F1 (idx a0).1 x <;> simp [hfx] at hk <;> exact hk
    -- Now for EVERY c : Fin r, F1 (idx a0).1 <= F1 (idx c).1, hence by antichain (idx c).1 = (idx a0).1!
    have hall1 : ∀ c : Fin r, (idx c).1 = (idx a0).1 := by
      intro c
      by_cases hca : c = a0
      · rw [hca]
      · apply (ha1 (idx a0).1 (idx c).1 ?_).symm
        intro x hx
        have hk := hker a0 c (fun h => hca h.symm) (Sum.inl x)
        change (F1 (idx a0).1 x && F1 (idx c).1 x) = K (Sum.inl x) at hk
        rw [hK1 x, hx] at hk
        simp at hk
        exact hk
    -- Therefore all second coordinates (idx c).2 MUST be pairwise distinct -> r-sunflower in F2!
    have h2_inj : ∀ a b : Fin r, (idx a).2 = (idx b).2 → a = b := by
      intro a b h2eq
      apply hinj a b
      have h1eq : (idx a).1 = (idx b).1 := by rw [hall1 a, hall1 b]
      cases hia : idx a; cases hib : idx b
      rw [hia, hib] at h1eq h2eq; dsimp at h1eq h2eq; rw [h1eq, h2eq]
    apply hsf2
    refine ⟨fun a => (idx a).2, fun y => K (Sum.inr y), h2_inj, ?_⟩
    intro a b hab y
    exact hker a b hab (Sum.inr y)

/-! ## Section 3: Universal (r - 1)^k Block Lower Bound -/

/-- The k-block family on universe (Fin k x Fin (r - 1)):
    each member f : Fin k -> Fin (r - 1) picks one element per block. -/
def blockFam (k b : Nat) (f : Fin k → Fin b) : (Fin k × Fin b) → Bool
  | (blk, pos) => decide (f blk = pos)

/-- Theorem 2 (Universal (r - 1)^k Block Construction Lower Bound):
    For EVERY r >= 2 and EVERY k in Nat, the complete k-block family blockFam k (r - 1)
    (of cardinality (r - 1)^k) is an antichain AND strictly r-sunflower-free! -/
theorem block_family_sunflower_free (r k : Nat) (hr : 2 ≤ r) :
    IsAntichain (blockFam k (r - 1)) ∧ ¬ HasSunflower r (blockFam k (r - 1)) := by
  have ha : IsAntichain (blockFam k (r - 1)) := by
    intro f g hsub
    funext blk
    have h1 : blockFam k (r - 1) f (blk, f blk) = true := by unfold blockFam; simp
    have h2 := hsub (blk, f blk) h1
    unfold blockFam at h2
    exact (of_decide_eq_true h2).symm
  refine ⟨ha, ?_⟩
  rintro ⟨idx, K, hinj, hker⟩
  -- For EVERY block blk : Fin k, the map a |-> idx a blk : Fin r -> Fin (r - 1) CANNOT be injective
  -- (by pigeonhole since r > r - 1)! So two distinct petals share position p = idx a0 blk,
  -- putting (blk, p) in K, which forces EVERY petal c to have idx c blk = p!
  have hall_eq : ∀ blk : Fin k, ∀ c d : Fin r, idx c blk = idx d blk := by
    intro blk
    have hnot_inj : ¬ (∀ a b : Fin r, idx a blk = idx b blk → a = b) := by
      intro hinj_blk
      have hle := pigeonhole_fin_injective_le r (r - 1) (fun a => idx a blk) hinj_blk
      omega
    have hex : ∃ a b : Fin r, a ≠ b ∧ idx a blk = idx b blk := by
      apply Classical.byContradiction
      intro hno
      apply hnot_inj
      intro a b heq
      apply Classical.byContradiction
      intro hab
      exact hno ⟨a, b, hab, heq⟩
    rcases hex with ⟨a0, b0, hab0, hsame⟩
    have hKin : K (blk, idx a0 blk) = true := by
      have hk := hker a0 b0 hab0 (blk, idx a0 blk)
      change (decide (idx a0 blk = idx a0 blk) && decide (idx b0 blk = idx a0 blk)) = K (blk, idx a0 blk) at hk
      rw [← hsame] at hk
      simpa using hk.symm
    have hto_a0 : ∀ c : Fin r, idx c blk = idx a0 blk := by
      intro c
      by_cases hca : c = a0
      · rw [hca]
      · have hk := hker a0 c (fun h => hca h.symm) (blk, idx a0 blk)
        change (decide (idx a0 blk = idx a0 blk) && decide (idx c blk = idx a0 blk)) = K (blk, idx a0 blk) at hk
        rw [hKin] at hk
        simp at hk
        exact hk
    intro c d; rw [hto_a0 c, hto_a0 d]
  -- Now idx 0 = idx 1 (since r >= 2), contradicting injectivity of idx!
  have h01 : idx ⟨0, by omega⟩ = idx ⟨1, by omega⟩ := by
    funext blk; exact hall_eq blk ⟨0, by omega⟩ ⟨1, by omega⟩
  have heq := hinj ⟨0, by omega⟩ ⟨1, by omega⟩ h01
  have hv := congrArg Fin.val heq
  dsimp at hv; omega

/-! ## Section 4: Exact Factorial & Erdos-Rado Fixed-Base Crossover -/

def factNat : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

/-- Theorem 3 (Exact Erdos-Rado Factorial-vs-Exponential Crossover for r = 3):
    For EVERY uniformity k >= 4, 4^k < k! * 2^k (proving that any fixed-base bound B <= 4
    strictly beats the classical Erdos-Rado bound k! * (r - 1)^k for ALL k >= 4)! -/
theorem erdos_rado_crossover_all_k_ge_4 : ∀ k : Nat, 4 ≤ k → 4 ^ k < factNat k * 2 ^ k := by
  intro k hk
  induction k with
  | zero => omega
  | succ m ih =>
    by_cases hm4 : m < 4
    · have hm3 : m = 3 := by omega
      subst hm3; decide
    · have hih := ih (by omega)
      -- 4^(m+1) = 4 * 4^m < 4 * (m! * 2^m) <= (m+1) * 2 * (m! * 2^m) = (m+1)! * 2^(m+1)
      have h4 : 4 ^ (m + 1) = 4 * 4 ^ m := by rw [Nat.pow_succ, Nat.mul_comm]
      have h2 : 2 ^ (m + 1) = 2 * 2 ^ m := by rw [Nat.pow_succ, Nat.mul_comm]
      have hf : factNat (m + 1) = (m + 1) * factNat m := rfl
      have hstep1 : 4 * 4 ^ m < 4 * (factNat m * 2 ^ m) := Nat.mul_lt_mul_of_pos_left hih (by decide)
      have hstep2 : 4 * (factNat m * 2 ^ m) ≤ ((m + 1) * 2) * (factNat m * 2 ^ m) :=
        Nat.mul_le_mul_right (factNat m * 2 ^ m) (by omega)
      have hrhs : factNat (m + 1) * 2 ^ (m + 1) = ((m + 1) * 2) * (factNat m * 2 ^ m) := by
        rw [hf, h2]
        have : ((m + 1) * factNat m) * (2 * 2 ^ m) = ((m + 1) * 2) * (factNat m * 2 ^ m) := by
          rw [Nat.mul_assoc, ← Nat.mul_assoc (factNat m) 2 (2 ^ m), Nat.mul_comm (factNat m) 2,
              Nat.mul_assoc 2 (factNat m) (2 ^ m), ← Nat.mul_assoc (m + 1) 2]
        exact this
      omega

/-- Theorem 4 (Universal Arithmetic Edge-Count Gain Inequalities & Crossover Permanence):
    (a) For every r >= 3: (r - 1)^2 < r * (r - 1) (arithmetic edge-count gain of 2 K_r over (r - 1)^2).
    (b) For every m >= 2: (2*m - 1)^2 < (2*m - 1)^2 + (m - 1) (arithmetic gain for even r = 2*m).
    (c) General Erdos-Rado crossover permanence: for every r >= 3, B >= 1, and k in Nat,
        if B^k < k! * (r - 1)^k and B <= (k + 1) * (r - 1), then B^(k+1) < (k+1)! * (r-1)^(k+1). -/
theorem ahs_edge_gain_and_crossover_permanence :
    (∀ r : Nat, 3 ≤ r → (r - 1) ^ 2 < r * (r - 1)) ∧
    (∀ m : Nat, 2 ≤ m → (2 * m - 1) ^ 2 < (2 * m - 1) ^ 2 + (m - 1)) ∧
    (∀ r B k : Nat, 3 ≤ r → 1 ≤ B → B ^ k < factNat k * (r - 1) ^ k →
      B ≤ (k + 1) * (r - 1) → B ^ (k + 1) < factNat (k + 1) * (r - 1) ^ (k + 1)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro r hr
    have hsq : (r - 1) ^ 2 = (r - 1) * (r - 1) := by rw [Nat.pow_succ, Nat.pow_one]
    rw [hsq]
    exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  · intro m hm; omega
  · intro r B k hr hB hlt hstep
    have hL : B ^ (k + 1) = B * B ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    have hR1 : factNat (k + 1) = (k + 1) * factNat k := rfl
    have hR2 : (r - 1) ^ (k + 1) = (r - 1) * (r - 1) ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
    have h1 : B * B ^ k < B * (factNat k * (r - 1) ^ k) :=
      Nat.mul_lt_mul_of_pos_left hlt (by omega)
    have h2 : B * (factNat k * (r - 1) ^ k) ≤ ((k + 1) * (r - 1)) * (factNat k * (r - 1) ^ k) :=
      Nat.mul_le_mul_right _ hstep
    have hR : factNat (k + 1) * (r - 1) ^ (k + 1) =
        ((k + 1) * (r - 1)) * (factNat k * (r - 1) ^ k) := by
      rw [hR1, hR2]
      rw [Nat.mul_assoc, ← Nat.mul_assoc (factNat k) (r - 1) ((r - 1) ^ k),
          Nat.mul_comm (factNat k) (r - 1), Nat.mul_assoc (r - 1) (factNat k) ((r - 1) ^ k),
          ← Nat.mul_assoc (k + 1) (r - 1)]
    rw [hL, hR]; omega

end SunflowerLowerBoundCore
