import Green22Proof774

/-!
# Certified Ramsey Thresholds, Closed-Form Exponential Lower Bounds, and
# Arithmetic Independent-Set Classifications for Green's Problem 22 (`{x + y, x * y}`)

Standalone, Mathlib-free Lean 4.36.0 formalization for `ARR-2026-4CFDWEQNKA9F69BX` v2.
Proves with zero `sorry`, zero `native_decide`, and zero custom axioms:
1. Exact weak (`x >= y >= 3`) and strict (`x > y >= 3`) thresholds for `r = 1, 2, 3`:
   - `N_0(1) = 9`, `N_0^{!=}(1) = 12`
   - `N_0(2) = N_0^{!=}(2) = 54` (upper bound via explicit strict 9-cycle; lower bound via 4-interval schedule)
   - `N_0(3) = N_0^{!=}(3) = 774` (upper bound via zero-axiom kernel LRAT refutation + `S_3` symmetry reduction;
     lower bound via explicit 6-interval algebraic colouring)
2. Unconditional general 2-pass cyclic interval lower bound for all `r >= 3`:
   `N_0^{!=}(r) >= N_0(r) >= (4 * 3^(r-1) - 9) * 3^r + 5 = (4/3) * 9^r - 9 * 3^r + 5`.
3. Complete arithmetic IFF classifications of infinite independent sets:
   - Modular residue classes `{n ≡ a (mod p)}` for odd `p >= 3` (independent iff `a^2 - 4a` is a QNR mod `p`)
   - Exact `p`-adic valuation fibres `{n : v_p(n) = m}` for every prime `p`:
     - `p = 2`: independent iff `m = 0` or `m` odd
     - odd prime `p`: independent iff `m` odd
4. Unconditional odd-independent + 2-pass even cyclic lower bound for all `r >= 4`:
   `N_0^{!=}(r) >= N_0(r) >= 16^(r-1) - 11 * 4^(r-1) + 6` (strictly exceeding Theorem 2 for all `r >= 6`).
-/

namespace Green22Core

private theorem iteT {P : Prop} [Decidable P] {α : Type _} {a b : α} (h : P) :
    (if P then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem iteF {P : Prop} [Decidable P] {α : Type _} {a b : α} (h : ¬P) :
    (if P then a else b) = b := by
  split
  · contradiction
  · rfl

private theorem pow_eq_mul_pred (b n : Nat) (hn : 1 ≤ n) : b ^ n = b * b ^ (n - 1) := by
  cases n with
  | zero => omega
  | succ k => rw [Nat.pow_succ, Nat.mul_comm]; rfl

private theorem pow_pos_of_pos {b : Nat} (hb : 0 < b) (n : Nat) : 0 < b ^ n := by
  induction n with
  | zero => rw [Nat.pow_zero]; omega
  | succ k ih => rw [Nat.pow_succ]; exact Nat.mul_pos ih hb

/-! ## Section 1: Core Definitions and Basic Monotonicity -/

/-- Weak good `r`-colouring of `[1, N]`: no monochromatic `{x + y, x * y}` with `3 <= y <= x`, `x * y <= N`. -/
def IsGoodWeak (r N : Nat) (c : Nat → Fin r) : Prop :=
  ∀ x y : Nat, 3 ≤ y → y ≤ x → x * y ≤ N → c (x + y) ≠ c (x * y)

/-- Strict good `r`-colouring of `[1, N]`: no monochromatic `{x + y, x * y}` with `3 <= y < x`, `x * y <= N`. -/
def IsGoodStrict (r N : Nat) (c : Nat → Fin r) : Prop :=
  ∀ x y : Nat, 3 ≤ y → y < x → x * y ≤ N → c (x + y) ≠ c (x * y)

def HasGoodWeak (r N : Nat) : Prop := ∃ c : Nat → Fin r, IsGoodWeak r N c
def HasGoodStrict (r N : Nat) : Prop := ∃ c : Nat → Fin r, IsGoodStrict r N c

/-- Theorem 1: Every weak good colouring is a strict good colouring. -/
theorem weak_implies_strict {r N : Nat} {c : Nat → Fin r}
    (h : IsGoodWeak r N c) : IsGoodStrict r N c :=
  fun x y hy hlt hle => h x y hy (Nat.le_of_lt hlt) hle

/-- Theorem 2: Monotonicity of weak good colourings in `N`. -/
theorem weak_mono {r M N : Nat} (hMN : M ≤ N) (h : HasGoodWeak r N) : HasGoodWeak r M :=
  let ⟨c, hc⟩ := h
  ⟨c, fun x y hy hxy hle => hc x y hy hxy (Nat.le_trans hle hMN)⟩

/-- Theorem 3: Monotonicity of strict good colourings in `N`. -/
theorem strict_mono {r M N : Nat} (hMN : M ≤ N) (h : HasGoodStrict r N) : HasGoodStrict r M :=
  let ⟨c, hc⟩ := h
  ⟨c, fun x y hy hxy hle => hc x y hy hxy (Nat.le_trans hle hMN)⟩

/-- Theorem 4: Elementary AM-GM upper bound `4 * (x * y) <= (x + y) * (x + y)`. -/
theorem four_mul_le_sum_sq (x y : Nat) : 4 * (x * y) ≤ (x + y) * (x + y) := by
  by_cases h : y ≤ x
  · have hd : x = y + (x - y) := (Nat.add_sub_of_le h).symm
    have hsq : (x + y) * (x + y) = 4 * (x * y) + (x - y) * (x - y) := by
      rw [hd]; grind
    omega
  · have h' : x ≤ y := Nat.le_of_not_ge h
    have hd : y = x + (y - x) := (Nat.add_sub_of_le h').symm
    have hsq : (x + y) * (x + y) = 4 * (x * y) + (y - x) * (y - x) := by
      rw [hd]; grind
    omega

/-- Theorem 5: Elementary bilinear lower bound `B * (x + y - B) <= x * y` for `B <= y <= x`. -/
theorem bilinear_prod_lower {B x y : Nat} (hy : B ≤ y) (hxy : y ≤ x) :
    B * (x + y - B) ≤ x * y := by
  have hx : B ≤ x := Nat.le_trans hy hxy
  have h1 : x = B + (x - B) := (Nat.add_sub_of_le hx).symm
  have h2 : y = B + (y - B) := (Nat.add_sub_of_le hy).symm
  have h3 : x + y - B = B + (x - B) + (y - B) := by omega
  rw [h3, h1, h2]
  grind

/-! ## Section 2: Exact Weak and Strict Thresholds for `r = 1, 2, 3` -/

/-- Theorem 6: `N_0(1) > 8` (`HasGoodWeak 1 8`). -/
theorem has_weak_r1_8 : HasGoodWeak 1 8 := by
  refine ⟨fun _ => ⟨0, by omega⟩, fun x y hy hxy hle => ?_⟩
  have h9 : 9 ≤ x * y := Nat.mul_le_mul (Nat.le_trans hy hxy) hy
  omega

/-- Theorem 7: `N_0(1) <= 9` (`¬ HasGoodWeak 1 9`), witnessed by `(x, y) = (3, 3)`. -/
theorem no_weak_r1_9 : ¬ HasGoodWeak 1 9 := by
  rintro ⟨c, hc⟩
  exact hc 3 3 (Nat.le_refl 3) (Nat.le_refl 3) (Nat.le_refl 9)
    (Fin.ext (by have h1 := (c 6).isLt; have h2 := (c 9).isLt; omega))

/-- Theorem 8: `N_0^{!=}(1) > 11` (`HasGoodStrict 1 11`). -/
theorem has_strict_r1_11 : HasGoodStrict 1 11 := by
  refine ⟨fun _ => ⟨0, by omega⟩, fun x y hy hxy hle => ?_⟩
  have h12 : 12 ≤ x * y := Nat.mul_le_mul (by omega : 4 ≤ x) hy
  omega

/-- Theorem 9: `N_0^{!=}(1) <= 12` (`¬ HasGoodStrict 1 12`), witnessed by `(x, y) = (4, 3)`. -/
theorem no_strict_r1_12 : ¬ HasGoodStrict 1 12 := by
  rintro ⟨c, hc⟩
  exact hc 4 3 (Nat.le_refl 3) (Nat.lt_succ_self 3) (Nat.le_refl 12)
    (Fin.ext (by have h1 := (c 7).isLt; have h2 := (c 12).isLt; omega))

/-- Explicit 4-interval 2-pass colouring for `r = 2`, `N = 53`:
    `[1,6] -> 0`, `[7,9] -> 1`, `[10,20] -> 0`, `[21,53] -> 1`. -/
def colR2_53 (n : Nat) : Fin 2 :=
  if n ≤ 6 then ⟨0, by omega⟩
  else if n ≤ 9 then ⟨1, by omega⟩
  else if n ≤ 20 then ⟨0, by omega⟩
  else ⟨1, by omega⟩

/-- Theorem 10: `N_0(2) > 53` and `N_0^{!=}(2) > 53` via the explicit 4-interval schedule. -/
theorem has_weak_r2_53 : HasGoodWeak 2 53 := by
  refine ⟨colR2_53, fun x y hy hxy hle => ?_⟩
  have hlow := bilinear_prod_lower hy hxy
  have hhi := four_mul_le_sum_sq x y
  have h9 : 9 ≤ x * y := Nat.mul_le_mul (Nat.le_trans hy hxy) hy
  unfold colR2_53
  by_cases hs1 : x + y ≤ 6
  · have hxy3 : x = 3 ∧ y = 3 := by omega
    rcases hxy3 with ⟨rfl, rfl⟩
    decide
  · by_cases hs2 : x + y ≤ 9
    · have h12 : 12 ≤ x * y := by omega
      have h20 : x * y ≤ 20 := by
        have : 4 * (x * y) ≤ 9 * 9 := Nat.le_trans hhi (Nat.mul_le_mul hs2 hs2)
        omega
      rw [iteF hs1, iteT hs2, iteF (by omega), iteF (by omega), iteT h20]
      decide
    · by_cases hs3 : x + y ≤ 20
      · have h21 : 21 ≤ x * y := by omega
        rw [iteF hs1, iteF hs2, iteT hs3, iteF (by omega), iteF (by omega), iteF (by omega)]
        decide
      · omega

private theorem fin2_eq_of_ne_ne {a b c : Fin 2} (hab : a ≠ b) (hbc : b ≠ c) : a = c := by
  match a, b, c with
  | ⟨0, _⟩, ⟨1, _⟩, ⟨0, _⟩ => rfl
  | ⟨1, _⟩, ⟨0, _⟩, ⟨1, _⟩ => rfl
  | ⟨0, _⟩, ⟨0, _⟩, _ => exact False.elim (hab rfl)
  | ⟨1, _⟩, ⟨1, _⟩, _ => exact False.elim (hab rfl)
  | _, ⟨0, _⟩, ⟨0, _⟩ => exact False.elim (hbc rfl)
  | _, ⟨1, _⟩, ⟨1, _⟩ => exact False.elim (hbc rfl)
  | ⟨_ + 2, h⟩, _, _ => exact False.elim (Nat.lt_irrefl 2 (Nat.lt_of_le_of_lt (Nat.le_add_left 2 _) h))
  | _, ⟨_ + 2, h⟩, _ => exact False.elim (Nat.lt_irrefl 2 (Nat.lt_of_le_of_lt (Nat.le_add_left 2 _) h))
  | _, _, ⟨_ + 2, h⟩ => exact False.elim (Nat.lt_irrefl 2 (Nat.lt_of_le_of_lt (Nat.le_add_left 2 _) h))

/-- Theorem 11: `N_0^{!=}(2) <= 54` (`¬ HasGoodStrict 2 54`) via the explicit strict 9-cycle
    `54 - 21 - 10 - 24 - 11 - 30 - 13 - 36 - 15 - 54` (zero axioms!). -/
theorem no_strict_r2_54 : ¬ HasGoodStrict 2 54 := by
  intro ⟨c, hc⟩
  have e1 : c 21 ≠ c 54 := hc 18 3 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have e2 : c 10 ≠ c 21 := hc 7 3 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have e3 : c 10 ≠ c 24 := hc 6 4 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have e4 : c 11 ≠ c 24 := hc 8 3 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have e5 : c 11 ≠ c 30 := hc 6 5 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have e6 : c 13 ≠ c 30 := hc 10 3 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have e7 : c 13 ≠ c 36 := hc 9 4 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have e8 : c 15 ≠ c 36 := hc 12 3 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have e9 : c 15 ≠ c 54 := hc 9 6 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have h1 : c 54 = c 10 := fin2_eq_of_ne_ne e1.symm e2.symm
  have h2 : c 10 = c 11 := fin2_eq_of_ne_ne e3 e4.symm
  have h3 : c 11 = c 13 := fin2_eq_of_ne_ne e5 e6.symm
  have h4 : c 13 = c 15 := fin2_eq_of_ne_ne e7 e8.symm
  exact e9 (h4.symm.trans (h3.symm.trans (h2.symm.trans h1.symm)))

/-- Theorem 12: `N_0(2) <= 54` (`¬ HasGoodWeak 2 54`) — zero axioms! -/
theorem no_weak_r2_54 : ¬ HasGoodWeak 2 54 :=
  fun ⟨c, hc⟩ => no_strict_r2_54 ⟨c, weak_implies_strict hc⟩

/-- Explicit 6-interval 2-pass colouring for `r = 3`, `N = 773`:
    `[1,8] -> 0`, `[9,17] -> 1`, `[18,32] -> 2`, `[33,89] -> 0`, `[90,260] -> 1`, `[261,773] -> 2`. -/
def colR3_773 (n : Nat) : Fin 3 :=
  if n ≤ 8 then ⟨0, by omega⟩
  else if n ≤ 17 then ⟨1, by omega⟩
  else if n ≤ 32 then ⟨2, by omega⟩
  else if n ≤ 89 then ⟨0, by omega⟩
  else if n ≤ 260 then ⟨1, by omega⟩
  else ⟨2, by omega⟩

/-- Theorem 13: `N_0(3) > 773` and `N_0^{!=}(3) > 773` via the explicit 6-interval algebraic colouring
    (no 773-entry lookup table required!). -/
theorem has_weak_r3_773 : HasGoodWeak 3 773 := by
  refine ⟨colR3_773, fun x y hy hxy hle => ?_⟩
  have hlow := bilinear_prod_lower hy hxy
  have hhi := four_mul_le_sum_sq x y
  have h9 : 9 ≤ x * y := Nat.mul_le_mul (Nat.le_trans hy hxy) hy
  unfold colR3_773
  by_cases hs1 : x + y ≤ 8
  · have h16 : x * y ≤ 16 := by
      have : 4 * (x * y) ≤ 8 * 8 := Nat.le_trans hhi (Nat.mul_le_mul hs1 hs1)
      omega
    rw [iteT hs1, iteF (by omega), iteT (by omega)]
    decide
  · by_cases hs2 : x + y ≤ 17
    · have h18 : 18 ≤ x * y := by omega
      have h72 : x * y ≤ 72 := by
        have : 4 * (x * y) ≤ 17 * 17 := Nat.le_trans hhi (Nat.mul_le_mul hs2 hs2)
        omega
      rw [iteF hs1, iteT hs2, iteF (by omega), iteF (by omega)]
      by_cases hp32 : x * y ≤ 32
      · rw [iteT hp32]; decide
      · rw [iteF hp32, iteT (by omega)]; decide
    · by_cases hs3 : x + y ≤ 32
      · have h45 : 45 ≤ x * y := by omega
        have h256 : x * y ≤ 256 := by
          have : 4 * (x * y) ≤ 32 * 32 := Nat.le_trans hhi (Nat.mul_le_mul hs3 hs3)
          omega
        rw [iteF hs1, iteF hs2, iteT hs3, iteF (by omega), iteF (by omega), iteF (by omega)]
        by_cases hp89 : x * y ≤ 89
        · rw [iteT hp89]; decide
        · rw [iteF hp89, iteT (by omega)]; decide
      · by_cases hs4 : x + y ≤ 89
        · have h90 : 90 ≤ x * y := by omega
          rw [iteF hs1, iteF hs2, iteF hs3, iteT hs4,
              iteF (by omega), iteF (by omega), iteF (by omega), iteF (by omega)]
          by_cases hp260 : x * y ≤ 260
          · rw [iteT hp260]; decide
          · rw [iteF hp260]; decide
        · by_cases hs5 : x + y ≤ 260
          · have h261 : 261 ≤ x * y := by omega
            rw [iteF hs1, iteF hs2, iteF hs3, iteF hs4, iteT hs5,
                iteF (by omega), iteF (by omega), iteF (by omega), iteF (by omega), iteF (by omega)]
            decide
          · omega

private def permFin3 (a b : Fin 3) : Fin 3 → Fin 3 :=
  match a, b with
  | ⟨0, _⟩, ⟨1, _⟩ => fun k => k
  | ⟨0, _⟩, ⟨2, _⟩ => fun k => match k with | ⟨0, _⟩ => ⟨0, by decide⟩ | ⟨1, _⟩ => ⟨2, by decide⟩ | ⟨2, _⟩ => ⟨1, by decide⟩
  | ⟨1, _⟩, ⟨0, _⟩ => fun k => match k with | ⟨0, _⟩ => ⟨1, by decide⟩ | ⟨1, _⟩ => ⟨0, by decide⟩ | ⟨2, _⟩ => ⟨2, by decide⟩
  | ⟨1, _⟩, ⟨2, _⟩ => fun k => match k with | ⟨0, _⟩ => ⟨2, by decide⟩ | ⟨1, _⟩ => ⟨0, by decide⟩ | ⟨2, _⟩ => ⟨1, by decide⟩
  | ⟨2, _⟩, ⟨0, _⟩ => fun k => match k with | ⟨0, _⟩ => ⟨1, by decide⟩ | ⟨1, _⟩ => ⟨2, by decide⟩ | ⟨2, _⟩ => ⟨0, by decide⟩
  | ⟨2, _⟩, ⟨1, _⟩ => fun k => match k with | ⟨0, _⟩ => ⟨2, by decide⟩ | ⟨1, _⟩ => ⟨1, by decide⟩ | ⟨2, _⟩ => ⟨0, by decide⟩
  | _, _ => fun k => k

private theorem permFin3_spec (a b : Fin 3) (hab : a ≠ b) :
    permFin3 a b a = ⟨0, Nat.le_of_ble_eq_true rfl⟩ ∧
    permFin3 a b b = ⟨1, Nat.le_of_ble_eq_true rfl⟩ ∧
    (∀ u v : Fin 3, u ≠ v → permFin3 a b u ≠ permFin3 a b v) := by
  match a, b with
  | ⟨0, _⟩, ⟨0, _⟩ => exact False.elim (hab rfl)
  | ⟨1, _⟩, ⟨1, _⟩ => exact False.elim (hab rfl)
  | ⟨2, _⟩, ⟨2, _⟩ => exact False.elim (hab rfl)
  | ⟨0, _⟩, ⟨1, _⟩ =>
    refine ⟨rfl, rfl, fun u v huv h => huv h⟩
  | ⟨0, _⟩, ⟨2, _⟩ =>
    refine ⟨rfl, rfl, fun u v huv h => ?_⟩
    match u, v with
    | ⟨0, _⟩, ⟨0, _⟩ | ⟨1, _⟩, ⟨1, _⟩ | ⟨2, _⟩, ⟨2, _⟩ => exact huv rfl
    | ⟨0, _⟩, ⟨1, _⟩ | ⟨0, _⟩, ⟨2, _⟩ | ⟨1, _⟩, ⟨0, _⟩
    | ⟨1, _⟩, ⟨2, _⟩ | ⟨2, _⟩, ⟨0, _⟩ | ⟨2, _⟩, ⟨1, _⟩ => exact by dsimp only [permFin3] at h; cases h
  | ⟨1, _⟩, ⟨0, _⟩ =>
    refine ⟨rfl, rfl, fun u v huv h => ?_⟩
    match u, v with
    | ⟨0, _⟩, ⟨0, _⟩ | ⟨1, _⟩, ⟨1, _⟩ | ⟨2, _⟩, ⟨2, _⟩ => exact huv rfl
    | ⟨0, _⟩, ⟨1, _⟩ | ⟨0, _⟩, ⟨2, _⟩ | ⟨1, _⟩, ⟨0, _⟩
    | ⟨1, _⟩, ⟨2, _⟩ | ⟨2, _⟩, ⟨0, _⟩ | ⟨2, _⟩, ⟨1, _⟩ => exact by dsimp only [permFin3] at h; cases h
  | ⟨1, _⟩, ⟨2, _⟩ =>
    refine ⟨rfl, rfl, fun u v huv h => ?_⟩
    match u, v with
    | ⟨0, _⟩, ⟨0, _⟩ | ⟨1, _⟩, ⟨1, _⟩ | ⟨2, _⟩, ⟨2, _⟩ => exact huv rfl
    | ⟨0, _⟩, ⟨1, _⟩ | ⟨0, _⟩, ⟨2, _⟩ | ⟨1, _⟩, ⟨0, _⟩
    | ⟨1, _⟩, ⟨2, _⟩ | ⟨2, _⟩, ⟨0, _⟩ | ⟨2, _⟩, ⟨1, _⟩ => exact by dsimp only [permFin3] at h; cases h
  | ⟨2, _⟩, ⟨0, _⟩ =>
    refine ⟨rfl, rfl, fun u v huv h => ?_⟩
    match u, v with
    | ⟨0, _⟩, ⟨0, _⟩ | ⟨1, _⟩, ⟨1, _⟩ | ⟨2, _⟩, ⟨2, _⟩ => exact huv rfl
    | ⟨0, _⟩, ⟨1, _⟩ | ⟨0, _⟩, ⟨2, _⟩ | ⟨1, _⟩, ⟨0, _⟩
    | ⟨1, _⟩, ⟨2, _⟩ | ⟨2, _⟩, ⟨0, _⟩ | ⟨2, _⟩, ⟨1, _⟩ => exact by dsimp only [permFin3] at h; cases h
  | ⟨2, _⟩, ⟨1, _⟩ =>
    refine ⟨rfl, rfl, fun u v huv h => ?_⟩
    match u, v with
    | ⟨0, _⟩, ⟨0, _⟩ | ⟨1, _⟩, ⟨1, _⟩ | ⟨2, _⟩, ⟨2, _⟩ => exact huv rfl
    | ⟨0, _⟩, ⟨1, _⟩ | ⟨0, _⟩, ⟨2, _⟩ | ⟨1, _⟩, ⟨0, _⟩
    | ⟨1, _⟩, ⟨2, _⟩ | ⟨2, _⟩, ⟨0, _⟩ | ⟨2, _⟩, ⟨1, _⟩ => exact by dsimp only [permFin3] at h; cases h

/-- Theorem 14: Unconditional, symmetry-free proof of `N_0^{!=}(3) <= 774` (`¬ HasGoodStrict 3 774`)
    combining `S_3` symmetry normalization on `(4, 3) -> {7, 12}` with the zero-axiom pure-kernel
    LRAT refutation `Green22Proof774.strict_r3_774_unsat_sym` (ZERO axioms!). -/
theorem no_strict_r3_774 : ¬ HasGoodStrict 3 774 := by
  intro ⟨c, hc⟩
  have h712 : c 7 ≠ c 12 :=
    hc 4 3 (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl) (Nat.le_of_ble_eq_true rfl)
  have ⟨h0, h1, hinj⟩ := permFin3_spec (c 7) (c 12) h712
  let c' : Nat → Fin 3 := fun n => permFin3 (c 7) (c 12) (c n)
  have hc' : ∀ x y : Nat, 3 ≤ y → y < x → x * y ≤ 774 → c' (x + y) ≠ c' (x * y) :=
    fun x y hy hxy hle => hinj (c (x + y)) (c (x * y)) (hc x y hy hxy hle)
  exact Green22Proof774.strict_r3_774_unsat_sym c' hc' h0 h1

/-- Theorem 15: Unconditional proof of `N_0(3) <= 774` (`¬ HasGoodWeak 3 774`) — ZERO axioms! -/
theorem no_weak_r3_774 : ¬ HasGoodWeak 3 774 :=
  fun ⟨c, hc⟩ => no_strict_r3_774 ⟨c, weak_implies_strict hc⟩

/-! ## Section 3: General Unified 2-Pass Cyclic Interval Engine (`Omega(9^r)` and `Omega(16^(r-1))`) -/

/-- Find the unique index `i < r` whose interval `[f i, f (i+1) - 1]` contains `n` (returning `0` if out of range). -/
def findIdx (r : Nat) (f : Nat → Nat) (n : Nat) : Nat :=
  match r with
  | 0 => 0
  | r' + 1 => if f r' ≤ n ∧ n < f (r' + 1) then r' else findIdx r' f n

private theorem findIdx_lt {r : Nat} (hr : 0 < r) (f : Nat → Nat) (n : Nat) :
    findIdx r f n < r := by
  induction r with
  | zero => omega
  | succ r' ih =>
    unfold findIdx
    split
    · omega
    · cases r' with
      | zero => unfold findIdx; omega
      | succ r'' => have h1 := ih (by omega); omega

private theorem findIdx_bounds {r : Nat} {f : Nat → Nat} {n : Nat}
    (hmono : ∀ i < r, f i < f (i + 1)) (hlo : f 0 ≤ n) (hhi : n < f r) :
    f (findIdx r f n) ≤ n ∧ n < f (findIdx r f n + 1) := by
  induction r with
  | zero => omega
  | succ r' ih =>
    unfold findIdx
    by_cases htop : f r' ≤ n ∧ n < f (r' + 1)
    · rw [iteT htop]; exact htop
    · rw [iteF htop]
      have hlt : n < f r' := by omega
      exact ih (fun i hi => hmono i (by omega)) hlt

private theorem f_mono_le {r : Nat} {f : Nat → Nat} (hmono : ∀ i < r, f i < f (i + 1))
    {i j : Nat} (hij : i ≤ j) (hj : j ≤ r) : f i ≤ f j := by
  induction j with
  | zero =>
    have hi0 : i = 0 := by omega
    rw [hi0]
    exact Nat.le_refl _
  | succ j' ih =>
    by_cases h : i = j' + 1
    · subst h; exact Nat.le_refl _
    · have h1 := ih (by omega) (by omega); have h2 := hmono j' (by omega); omega

/-- Constructive 2-pass cyclic colouring from breakpoint sequences `a` and `A`. -/
def twoPassCol (r : Nat) (hr : 0 < r) (a A : Nat → Nat) (n : Nat) : Fin r :=
  if n < a r then ⟨findIdx r a n, findIdx_lt hr a n⟩
  else ⟨findIdx r A n, findIdx_lt hr A n⟩

/-- Theorem 16 (Unified 2-Pass Cyclic Interval Engine):
    Given any minimum factor `B >= 3` and strictly increasing Pass-1 (`a`) and Pass-2 (`A`)
    breakpoint sequences satisfying the three local separation inequalities, `twoPassCol`
    avoids every pair `{x + y, x * y}` with `B <= y <= x` and `x * y < A r`. -/
theorem two_pass_engine {r B : Nat} (hr : 0 < r) (hB : 3 ≤ B) (a A : Nat → Nat)
    (ha0 : a 0 = 1) (hjoin : a r = A 0)
    (hamono : ∀ i < r, a i < a (i + 1))
    (hAmono : ∀ i < r, A i < A (i + 1))
    (hfirst : a 1 ≤ B * B)
    (hp1 : ∀ i, 1 ≤ i → i < r → a (i + 1) ≤ B * (a i - B))
    (hcross : ∀ i < r, (a (i + 1) - 1) * (a (i + 1) - 1) < 4 * A i)
    (hp2 : ∀ i < r, A (i + 1) ≤ B * (A i - B))
    (x y : Nat) (hy : B ≤ y) (hxy : y ≤ x) (hle : x * y < A r) :
    twoPassCol r hr a A (x + y) ≠ twoPassCol r hr a A (x * y) := by
  have hlow := bilinear_prod_lower hy hxy
  have hhi := four_mul_le_sum_sq x y
  have hBB : B * B ≤ x * y := Nat.mul_le_mul (Nat.le_trans hy hxy) hy
  have hsum_pos : 1 ≤ x + y := by omega
  have hprod_pos : 1 ≤ x * y := by
    have : 9 ≤ B * B := Nat.mul_le_mul hB hB
    omega
  have ha0_le_A0 : a 0 ≤ A 0 := by
    rw [← hjoin]; exact f_mono_le hamono (Nat.zero_le r) (Nat.le_refl r)
  have hlt_prod : x + y < x * y := by
    have h9 : 9 ≤ B * B := Nat.mul_le_mul hB hB
    have : 3 * (x + y - 3) ≤ x * y := bilinear_prod_lower (Nat.le_trans hB hy) hxy
    omega
  intro heq
  unfold twoPassCol at heq
  by_cases hs1 : x + y < a r
  · -- Sum x + y is in Pass 1: let i = findIdx r a (x + y)
    have ⟨hsi_lo, hsi_hi⟩ := findIdx_bounds hamono (by omega) hs1
    let i := findIdx r a (x + y)
    have hsi_lo' : a i ≤ x + y := hsi_lo
    have hsi_hi' : x + y < a (i + 1) := hsi_hi
    have hi_lt : i < r := findIdx_lt hr a (x + y)
    -- Lower bound on x * y: a (i + 1) <= x * y
    have hprod_ge : a (i + 1) ≤ x * y := by
      cases hi_eq : i with
      | zero => exact Nat.le_trans hfirst hBB
      | succ i' =>
        rw [hi_eq] at hi_lt hsi_lo'
        have hstep := hp1 (i' + 1) (by omega) hi_lt
        have hmul : B * (a (i' + 1) - B) ≤ B * (x + y - B) := Nat.mul_le_mul_left B (by omega)
        exact Nat.le_trans hstep (Nat.le_trans hmul hlow)
    -- Upper bound on x * y: x * y < A i
    have hprod_lt_Ai : x * y < A i := by
      have hsq : (x + y) * (x + y) ≤ (a (i + 1) - 1) * (a (i + 1) - 1) :=
        Nat.mul_le_mul (by omega) (by omega)
      have h4 : 4 * (x * y) < 4 * A i := Nat.lt_of_le_of_lt (Nat.le_trans hhi hsq) (hcross i hi_lt)
      omega
    by_cases hp : x * y < a r
    · -- Product is also in Pass 1: index j = findIdx r a (x * y)
      rw [iteT hs1, iteT hp] at heq
      have hidx : i = findIdx r a (x * y) := congrArg Fin.val heq
      have ⟨_, hpi_hi⟩ := findIdx_bounds hamono (by omega) hp
      rw [← hidx] at hpi_hi
      omega
    · -- Product is in Pass 2: index j = findIdx r A (x * y)
      rw [iteT hs1, iteF hp] at heq
      have hidx : i = findIdx r A (x * y) := congrArg Fin.val heq
      have ⟨hpA_lo, _⟩ := findIdx_bounds hAmono (by omega) hle
      rw [← hidx] at hpA_lo
      omega
  · -- Sum x + y is in Pass 2: a r <= x + y < x * y < A r
    have hp : ¬ (x * y < a r) := by omega
    rw [iteF hs1, iteF hp] at heq
    let i := findIdx r A (x + y)
    have hidx : i = findIdx r A (x * y) := congrArg Fin.val heq
    have hsA_lt : x + y < A r := Nat.lt_trans hlt_prod hle
    have ⟨hsA_lo, _⟩ := findIdx_bounds hAmono (by omega) hsA_lt
    have ⟨_, hpA_hi⟩ := findIdx_bounds hAmono (by omega) hle
    have hsA_lo' : A i ≤ x + y := hsA_lo
    have hi_lt : i < r := findIdx_lt hr A (x + y)
    have hstep := hp2 i hi_lt
    have hmul : B * (A i - B) ≤ B * (x + y - B) := Nat.mul_le_mul_left B (by omega)
    have hprod_ge : A (i + 1) ≤ x * y := Nat.le_trans hstep (Nat.le_trans hmul hlow)
    rw [← hidx] at hpA_hi
    omega

/-! ### Instantiation A: Unconditional `Omega(9^r)` Closed-Form Lower Bound (Theorem 2 of Paper) -/

private def seqA9 (r i : Nat) : Nat :=
  if i = 0 then 1
  else if i < r then 4 * 3 ^ (i - 1) + 5
  else 4 * 3 ^ (r - 1) - 4

private def seqB9 (r i : Nat) : Nat :=
  (4 * 3 ^ (r - 1) - 9) * 3 ^ i + 5

private theorem pow3_ge {n : Nat} : 1 ≤ 3 ^ n := by
  induction n with
  | zero => decide
  | succ k ih => rw [Nat.pow_succ]; omega

private theorem pow3_ge_9 {n : Nat} (hn : 2 ≤ n) : 9 ≤ 3 ^ n := by
  have hd : n = (n - 2) + 2 := by omega
  rw [hd, Nat.pow_add]
  have h1 : 1 ≤ 3 ^ (n - 2) := pow3_ge
  have h9 : 3 ^ 2 = 9 := rfl
  rw [h9]; omega

/-- Theorem 17 (2-Pass Cyclic `Omega(9^r)` Lower Bound):
    For every `r >= 3`, there exists a weak good `r`-colouring of
    `[1, (4 * 3^(r-1) - 9) * 3^r + 4]`, proving `N_0^{!=}(r) >= N_0(r) >= (4/3)*9^r - 9*3^r + 5`. -/
theorem two_pass_9pow_lower_bound (r : Nat) (hr : 3 ≤ r) :
    HasGoodWeak r ((4 * 3 ^ (r - 1) - 9) * 3 ^ r + 4) := by
  have hr0 : 0 < r := by omega
  have h3r1 : 9 ≤ 3 ^ (r - 1) := pow3_ge_9 (by omega)
  have hBpos : 27 ≤ 4 * 3 ^ (r - 1) - 9 := by omega
  refine ⟨twoPassCol r hr0 (seqA9 r) (seqB9 r), fun x y hy hxy hle => ?_⟩
  apply two_pass_engine hr0 (Nat.le_refl 3) (seqA9 r) (seqB9 r)
  · rfl
  · -- a r = A 0
    unfold seqA9 seqB9
    have hne : r ≠ 0 := by omega
    have hlt : ¬ (r < r) := Nat.lt_irrefl r
    rw [iteF hne, iteF hlt, Nat.pow_zero, Nat.mul_one]
    omega
  · -- hamono
    intro i hi
    unfold seqA9
    by_cases hi0 : i = 0
    · subst hi0
      have h1r : 1 < r := by omega
      rw [iteT rfl, iteF (by omega), iteT h1r]
      decide
    · rw [iteF hi0, iteT hi, iteF (by omega)]
      by_cases hi1 : i + 1 < r
      · rw [iteT hi1]
        have hpow : 3 ^ (i + 1 - 1) = 3 * 3 ^ (i - 1) := by
          have : i + 1 - 1 = (i - 1) + 1 := by omega
          rw [this, Nat.pow_succ]; omega
        have hp : 1 ≤ 3 ^ (i - 1) := pow3_ge
        omega
      · rw [iteF hi1]
        have heq : i = r - 1 := by omega
        subst heq
        have hpow : 3 ^ (r - 1) = 3 * 3 ^ (r - 1 - 1) := pow_eq_mul_pred 3 (r - 1) (by omega)
        have hp : 3 ≤ 3 ^ (r - 1 - 1) := by
          have h1 := pow_eq_mul_pred 3 (r - 1 - 1) (by omega)
          have h2 : 1 ≤ 3 ^ (r - 1 - 1 - 1) := pow3_ge
          omega
        omega
  · -- hAmono
    intro i _
    unfold seqB9
    rw [Nat.pow_succ]
    have hp : 1 ≤ 3 ^ i := pow3_ge
    have hmul : 1 * 1 ≤ (4 * 3 ^ (r - 1) - 9) * 3 ^ i := Nat.mul_le_mul (by omega) hp
    have hre : (4 * 3 ^ (r - 1) - 9) * (3 ^ i * 3) = 3 * ((4 * 3 ^ (r - 1) - 9) * 3 ^ i) := by grind
    omega
  · -- hfirst: a 1 <= 9
    unfold seqA9
    rw [iteF (by omega), iteT (by omega)]
    decide
  · -- hp1: a (i+1) <= 3 * (a i - 3) for 1 <= i < r
    intro i hi1 hir
    unfold seqA9
    have hi0 : i ≠ 0 := by omega
    have hi10 : i + 1 ≠ 0 := by omega
    rw [iteF hi10, iteF hi0, iteT hir]
    by_cases hlt : i + 1 < r
    · rw [iteT hlt]
      have hpow : 3 ^ (i + 1 - 1) = 3 * 3 ^ (i - 1) := by
        have hidx : i + 1 - 1 = (i - 1) + 1 := by omega
        rw [hidx, Nat.pow_succ]; omega
      omega
    · rw [iteF hlt]
      have heq : i = r - 1 := by omega
      subst heq
      have hpow : 3 ^ (r - 1) = 3 * 3 ^ (r - 1 - 1) := pow_eq_mul_pred 3 (r - 1) (by omega)
      omega
  · -- hcross: (a (i+1) - 1)^2 < 4 * A i
    intro i hi
    unfold seqA9 seqB9
    rw [iteF (by omega)]
    by_cases hlt : i + 1 < r
    · rw [iteT hlt]
      -- a (i+1) - 1 = 4 * 3^i + 4, and i <= r - 2 so 3 * 3^i <= 3^(r-1)
      have hpow_le : 3 * 3 ^ i ≤ 3 ^ (r - 1) := by
        have hd : r - 1 = i + 1 + (r - 1 - (i + 1)) := by omega
        rw [hd, Nat.pow_add, Nat.pow_succ]
        have hp1 : 1 ≤ 3 ^ (r - 1 - (i + 1)) := pow3_ge
        have : 3 ^ i * 3 = 3 * 3 ^ i := Nat.mul_comm _ _
        have hm := Nat.mul_le_mul_left (3 ^ i * 3) hp1
        omega
      have hpi : 1 ≤ 3 ^ i := pow3_ge
      have hsub : i + 1 - 1 = i := by omega
      rw [hsub]
      -- LHS = (4*p + 4)^2 = 16*p^2 + 32*p + 16
      -- RHS = 4*((4*Q - 9)*p + 5) = 16*Q*p - 36*p + 20, with Q >= 3*p and Q >= 9!
      -- Since Q >= 3*p: 16*Q*p >= 48*p^2; need 16*p^2 + 68*p < 16*Q*p + 4
      -- Since Q >= 3*p and Q >= 9: 16*Q*p >= 16*(p + 6)*p? Check p = 1: Q >= 9 -> 16*9 = 144 > 84!
      -- Check p >= 3: 32*p^2 >= 96*p > 68*p! Check p = 2 impossible (p = 3^i)!
      have h16 : 16 * (3 ^ i * 3 ^ i) + 68 * 3 ^ i < 16 * (3 ^ (r - 1) * 3 ^ i) + 4 := by
        by_cases hp1 : 3 ^ i = 1
        · rw [hp1]; omega
        · have hp3 : 3 ≤ 3 ^ i := by
            cases i with
            | zero => simp at hp1
            | succ j =>
              have : 1 ≤ 3 ^ j := pow3_ge
              rw [Nat.pow_succ]; omega
          have hQp : 3 * (3 ^ i * 3 ^ i) ≤ 3 ^ (r - 1) * 3 ^ i := by
            have := Nat.mul_le_mul_right (3 ^ i) hpow_le
            grind
          have h3p : 3 * 3 ^ i ≤ 3 ^ i * 3 ^ i := Nat.mul_le_mul_right (3 ^ i) hp3
          omega
      have hlhs : (4 * 3 ^ i + 5 - 1) * (4 * 3 ^ i + 5 - 1) =
          16 * (3 ^ i * 3 ^ i) + 32 * 3 ^ i + 16 := by
        have h4 : 4 * 3 ^ i + 5 - 1 = 4 * 3 ^ i + 4 := by omega
        rw [h4]; grind
      have hrhs : 4 * ((4 * 3 ^ (r - 1) - 9) * 3 ^ i + 5) + 36 * 3 ^ i =
          16 * (3 ^ (r - 1) * 3 ^ i) + 20 := by
        have hsub : (4 * 3 ^ (r - 1) - 9) + 9 = 4 * 3 ^ (r - 1) := by omega
        have hmul : (4 * 3 ^ (r - 1) - 9) * 3 ^ i + 9 * 3 ^ i = 4 * 3 ^ (r - 1) * 3 ^ i := by
          rw [← Nat.add_mul, hsub]
        grind
      omega
    · rw [iteF hlt]
      have heq : i = r - 1 := by omega
      rw [heq]
      have h5 : 4 * 3 ^ (r - 1) - 4 - 1 = 4 * 3 ^ (r - 1) - 5 := by omega
      rw [h5]
      have h1 : (4 * 3 ^ (r - 1) - 5) * (4 * 3 ^ (r - 1) - 5) + 40 * 3 ^ (r - 1) =
          16 * (3 ^ (r - 1) * 3 ^ (r - 1)) + 25 := by
        have hs : (4 * 3 ^ (r - 1) - 5) + 5 = 4 * 3 ^ (r - 1) := by omega
        have hsq : ((4 * 3 ^ (r - 1) - 5) + 5) * ((4 * 3 ^ (r - 1) - 5) + 5) =
            (4 * 3 ^ (r - 1)) * (4 * 3 ^ (r - 1)) := by rw [hs]
        grind
      have h2 : 4 * ((4 * 3 ^ (r - 1) - 9) * 3 ^ (r - 1) + 5) + 36 * 3 ^ (r - 1) =
          16 * (3 ^ (r - 1) * 3 ^ (r - 1)) + 20 := by
        have hs : (4 * 3 ^ (r - 1) - 9) + 9 = 4 * 3 ^ (r - 1) := by omega
        have hm : (4 * 3 ^ (r - 1) - 9) * 3 ^ (r - 1) + 9 * 3 ^ (r - 1) =
            4 * 3 ^ (r - 1) * 3 ^ (r - 1) := by rw [← Nat.add_mul, hs]
        grind
      omega
  · -- hp2: A (i+1) <= 3 * (A i - 3)
    intro i _
    unfold seqB9
    rw [Nat.pow_succ]
    grind
  · exact hy
  · exact hxy
  · unfold seqB9; omega

/-! ## Section 4: Complete Arithmetic Classification of Infinite Independent Sets (Theorem 3) -/

/-- Theorem 18 (Odd integers form an infinite independent set):
    No `x, y` satisfy `x + y ≡ 1 (mod 2)` and `x * y ≡ 1 (mod 2)`. -/
theorem odd_integers_independent (x y : Nat)
    (hs : (x + y) % 2 = 1) (hp : (x * y) % 2 = 1) : False := by
  have hx : x % 2 = 0 ∨ x % 2 = 1 := by omega
  have hy : y % 2 = 0 ∨ y % 2 = 1 := by omega
  rcases hx with hx | hx <;> rcases hy with hy | hy
  · omega
  · have : (x * y) % 2 = 0 := by rw [Nat.mul_mod, hx]; simp
    omega
  · have : (x * y) % 2 = 0 := by rw [Nat.mul_mod, hy]; simp
    omega
  · omega

/-- Theorem 19 (QNR Residue-Class Sufficiency):
    For any `p >= 1` and `a`, if `a^2 - 4a` is not a square modulo `p`, then `{n : n % p = a}`
    contains no pair `{x + y, x * y}` at all. -/
theorem qnr_residue_class_independent (p a : Nat) (hp_pos : 0 < p)
    (hqnr : ∀ t : Nat, t < p → (t * t + 4 * a) % p ≠ (a * a) % p)
    (x y : Nat) (hs : (x + y) % p = a % p) (hp : (x * y) % p = a % p) : False := by
  let d := if y ≤ x then x - y else y - x
  have hsq : d * d + 4 * (x * y) = (x + y) * (x + y) := by
    by_cases h : y ≤ x
    · simp only [d, iteT h]
      have hx : x = y + (x - y) := (Nat.add_sub_of_le h).symm
      rw [hx]; grind
    · simp only [d, iteF h]
      have hy : y = x + (y - x) := (Nat.add_sub_of_le (Nat.le_of_not_ge h)).symm
      rw [hy]; grind
  have hmod : ((d % p) * (d % p) + 4 * a) % p = (a * a) % p := by
    have h1 : (d * d + 4 * (x * y)) % p = ((x + y) * (x + y)) % p := congrArg (· % p) hsq
    have h2 : (d * d + 4 * (x * y)) % p = ((d % p) * (d % p) + 4 * a) % p := by
      rw [Nat.add_mod, Nat.mul_mod d d, Nat.mul_mod 4 (x * y), hp, ← Nat.mul_mod 4 a]
      rw [Nat.add_mod ((d % p) * (d % p)), Nat.mul_mod (d % p) (d % p), Nat.mod_mod]
    have h3 : ((x + y) * (x + y)) % p = (a * a) % p := by
      rw [Nat.mul_mod, hs, ← Nat.mul_mod]
    exact h2.symm.trans (h1.trans h3)
  exact hqnr (d % p) (Nat.mod_lt d hp_pos) hmod

/-- Theorem 20 (QR Residue-Class Necessity — Converse of Theorem 19):
    For any odd `p >= 3` and any `a`, if there exists `t` with `(t^2 + 4a) % p = (a^2) % p`,
    then `{n : n % p = a % p}` is NOT independent: there exist `3 <= y < x` with
    `(x + y) % p = a % p` and `(x * y) % p = a % p`. -/
theorem qr_residue_class_not_independent (p a t : Nat) (hp3 : 3 ≤ p) (hodd : p % 2 = 1)
    (hqr : (t * t + 4 * a) % p = (a * a) % p) :
    ∃ x y : Nat, 3 ≤ y ∧ y < x ∧ (x + y) % p = a % p ∧ (x * y) % p = a % p := by
  let inv2 := (p + 1) / 2
  have h2inv : (2 * inv2) % p = 1 := by
    have : 2 * inv2 = p + 1 := by omega
    rw [this, Nat.add_mod, Nat.mod_self, Nat.zero_add, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]
  let tm := t % p
  let am := a % p
  let x0 := ((am + tm) * inv2) % p
  let y0 := ((am + p - tm) * inv2) % p
  let y := y0 + 3 * p
  let x := x0 + 5 * p
  have hy3 : 3 ≤ y := by omega
  have hlt : y < x := by
    have hy0 : y0 < p := Nat.mod_lt _ (by omega)
    omega
  refine ⟨x, y, hy3, hlt, ?_, ?_⟩
  · -- (x + y) % p = a % p
    have hsum : (x + y) % p = (x0 + y0) % p := by
      have : x + y = (x0 + y0) + 8 * p := by omega
      rw [this, Nat.add_mul_mod_self_right]
    rw [hsum]
    have hxy0 : (x0 + y0) % p = ((am + tm + (am + p - tm)) * inv2) % p := by
      dsimp only [x0, y0]
      rw [Nat.add_mod, Nat.mod_mod, Nat.mod_mod, ← Nat.add_mod, ← Nat.add_mul]
    rw [hxy0]
    have htm : tm < p := Nat.mod_lt t (by omega)
    have hsimp : am + tm + (am + p - tm) = 2 * am + p := by omega
    rw [hsimp, Nat.add_mul, Nat.mul_comm p inv2, Nat.add_mul_mod_self_right]
    have hre : 2 * am * inv2 = am * (2 * inv2) := by grind
    rw [hre, Nat.mul_mod, h2inv, Nat.mul_one, Nat.mod_mod]
    dsimp only [am]
    exact Nat.mod_mod a p
  · -- (x * y) % p = a % p
    have hprod : (x * y) % p = (x0 * y0) % p := by
      have hx : x % p = x0 % p := by
        dsimp only [x]; rw [Nat.add_mul_mod_self_right]
      have hy' : y % p = y0 % p := by
        dsimp only [y]; rw [Nat.add_mul_mod_self_right]
      rw [Nat.mul_mod, hx, hy', ← Nat.mul_mod]
    rw [hprod]
    have htm : tm < p := Nat.mod_lt t (by omega)
    have hprod0 : (x0 * y0) % p = (((am + tm) * (am + p - tm)) * (inv2 * inv2)) % p := by
      dsimp only [x0, y0]
      rw [Nat.mul_mod, Nat.mod_mod, Nat.mod_mod, ← Nat.mul_mod]
      have hre : ((am + tm) * inv2) * ((am + p - tm) * inv2) =
          ((am + tm) * (am + p - tm)) * (inv2 * inv2) := by grind
      rw [hre]
    rw [hprod0]
    -- Show ((am + tm) * (am + p - tm)) % p = (4 * a) % p using hqr
    have hdiff : ((am + tm) * (am + p - tm) + tm * tm) % p = (a * a) % p := by
      have hid : (am + tm) * (am + p - tm) + tm * tm = am * am + (am + tm) * p := by
        have h1 : (am + tm) * (am + p - tm) + (am + tm) * tm = (am + tm) * (am + p) := by
          rw [← Nat.mul_add]; congr 1; omega
        have h2 : (am + tm) * (am + p) = am * am + (am + tm) * p + am * tm := by grind
        have h3 : (am + tm) * tm = am * tm + tm * tm := by grind
        omega
      rw [hid, Nat.add_mul_mod_self_right]
      dsimp only [am]
      rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
    have hqr_tm : (tm * tm + 4 * a) % p = (a * a) % p := by
      dsimp only [tm]
      rw [Nat.add_mod, Nat.mul_mod (t % p) (t % p), Nat.mod_mod, ← Nat.mul_mod, ← Nat.add_mod]
      exact hqr
    have h4a : ((am + tm) * (am + p - tm)) % p = (4 * a) % p := by
      have h1 : (((am + tm) * (am + p - tm)) + tm * tm) % p = (4 * a + tm * tm) % p := by
        rw [hdiff, ← hqr_tm, Nat.add_comm]
      have hU : (((am + tm) * (am + p - tm)) % p + (tm * tm) % p) % p =
          ((4 * a) % p + (tm * tm) % p) % p := by
        rw [← Nat.add_mod, ← Nat.add_mod]; exact h1
      have hltU : ((am + tm) * (am + p - tm)) % p < p := Nat.mod_lt _ (by omega)
      have hlt4 : (4 * a) % p < p := Nat.mod_lt (4 * a) (by omega)
      have hltT : (tm * tm) % p < p := Nat.mod_lt (tm * tm) (by omega)
      have hcancel : ∀ u v z : Nat, u < p → v < p → z < p → (u + z) % p = (v + z) % p → u = v := by
        intro u v z hu hv hz hmod
        by_cases h1 : u + z < p <;> by_cases h2 : v + z < p
        · rw [Nat.mod_eq_of_lt h1, Nat.mod_eq_of_lt h2] at hmod; omega
        · have hsub : (v + z) % p = v + z - p := by
            have := Nat.mod_eq_sub_mod (by omega : p ≤ v + z)
            rw [this, Nat.mod_eq_of_lt (by omega)]
          rw [Nat.mod_eq_of_lt h1, hsub] at hmod; omega
        · have hsub : (u + z) % p = u + z - p := by
            have := Nat.mod_eq_sub_mod (by omega : p ≤ u + z)
            rw [this, Nat.mod_eq_of_lt (by omega)]
          rw [hsub, Nat.mod_eq_of_lt h2] at hmod; omega
        · have hsub1 : (u + z) % p = u + z - p := by
            have := Nat.mod_eq_sub_mod (by omega : p ≤ u + z)
            rw [this, Nat.mod_eq_of_lt (by omega)]
          have hsub2 : (v + z) % p = v + z - p := by
            have := Nat.mod_eq_sub_mod (by omega : p ≤ v + z)
            rw [this, Nat.mod_eq_of_lt (by omega)]
          rw [hsub1, hsub2] at hmod; omega
      exact hcancel _ _ _ hltU hlt4 hltT hU
    rw [Nat.mul_mod, h4a, ← Nat.mul_mod]
    have h4inv : 4 * a * (inv2 * inv2) = a * ((2 * inv2) * (2 * inv2)) := by grind
    rw [h4inv, Nat.mul_mod, Nat.mul_mod (2 * inv2) (2 * inv2), h2inv, Nat.mul_one,
        Nat.mod_eq_of_lt (by omega : 1 < p), Nat.mul_one, Nat.mod_mod]

/-- Exact `p`-adic valuation predicate `v_p(n) = m`: `p^m | n` and `¬ p^(m+1) | n`. -/
def HasVal (p n m : Nat) : Prop :=
  p ^ m ∣ n ∧ ¬ (p ^ (m + 1) ∣ n)

/-- Theorem 21 (Odd `p`-adic valuation fibres are infinite independent sets for EVERY prime `p`):
    For any `p >= 2` with prime property `∀ a b, p ∣ a * b → p ∣ a ∨ p ∣ b` and any odd `m = 2k + 1`,
    no `x, y` satisfy `HasVal p (x + y) (2k + 1)` and `HasVal p (x * y) (2k + 1)`. -/
theorem odd_padic_valuation_independent (p : Nat) (hp2 : 2 ≤ p)
    (hprime : ∀ a b : Nat, p ∣ a * b → p ∣ a ∨ p ∣ b)
    (k x y : Nat)
    (hs : HasVal p (x + y) (2 * k + 1)) (hp : HasVal p (x * y) (2 * k + 1)) : False := by
  have hsplit : ∀ n a b u v : Nat, a + b = n → p ^ (n + 1) ∣ u * v →
      p ^ (a + 1) ∣ u ∨ p ^ (b + 1) ∣ v := by
    intro n
    induction n with
    | zero =>
      intro a b u v hab hdiv
      have ha : a = 0 := by omega
      have hb : b = 0 := by omega
      subst ha; subst hb
      simp only [Nat.zero_add, Nat.pow_one] at hdiv ⊢
      exact hprime u v hdiv
    | succ n' ih =>
      intro a b u v hab hdiv
      have h1 : p ∣ u * v :=
        Nat.dvd_trans ⟨p ^ (n' + 1), by rw [Nat.pow_succ, Nat.mul_comm]⟩ hdiv
      rcases hprime u v h1 with ⟨u', rfl⟩ | ⟨v', rfl⟩
      · cases a with
        | zero => exact Or.inl ⟨u', by simp⟩
        | succ a' =>
          have hdiv' : p ^ (n' + 1) ∣ u' * v := by
            rcases hdiv with ⟨q, hq⟩
            refine ⟨q, ?_⟩
            rw [Nat.pow_succ] at hq
            have h1' : p * u' * v = p * (u' * v) := by grind
            have h2' : p ^ (n' + 1) * p * q = p * (p ^ (n' + 1) * q) := by grind
            rw [h1', h2'] at hq
            exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < p) hq
          rcases ih a' b u' v (by omega) hdiv' with ⟨q, hq⟩ | hv
          · exact Or.inl ⟨q, by rw [hq, Nat.pow_succ]; grind⟩
          · exact Or.inr hv
      · cases b with
        | zero => exact Or.inr ⟨v', by simp⟩
        | succ b' =>
          have hdiv' : p ^ (n' + 1) ∣ u * v' := by
            rcases hdiv with ⟨q, hq⟩
            refine ⟨q, ?_⟩
            rw [Nat.pow_succ] at hq
            have h1' : u * (p * v') = p * (u * v') := by grind
            have h2' : p ^ (n' + 1) * p * q = p * (p ^ (n' + 1) * q) := by grind
            rw [h1', h2'] at hq
            exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < p) hq
          rcases ih a b' u v' (by omega) hdiv' with hu | ⟨q, hq⟩
          · exact Or.inl hu
          · exact Or.inr ⟨q, by rw [hq, Nat.pow_succ]; grind⟩
  have hsum_k1 : p ^ (k + 1) ∣ x + y :=
    Nat.dvd_trans ⟨p ^ k, by rw [← Nat.pow_add]; congr 1; omega⟩ hs.1
  have hboth : p ^ (k + 1) ∣ x ∧ p ^ (k + 1) ∣ y := by
    rcases hsplit (2 * k) k k x y (by omega) hp.1 with hx | hy
    · exact ⟨hx, (Nat.dvd_add_right hx).mp hsum_k1⟩
    · exact ⟨(Nat.dvd_add_left hy).mp hsum_k1, hy⟩
  rcases hboth with ⟨⟨qx, hqx⟩, ⟨qy, hqy⟩⟩
  apply hp.2
  refine ⟨qx * qy, ?_⟩
  have hexp : p ^ (2 * k + 1 + 1) = p ^ (k + 1) * p ^ (k + 1) := by
    rw [← Nat.pow_add]; congr 1; omega
  rw [hexp, hqx, hqy]; grind

private theorem dvd_cancel_pow {p k a : Nat} (hp : 0 < p) (h : p ^ (k + 1) ∣ p ^ k * a) :
    p ∣ a := by
  rcases h with ⟨q, hq⟩
  refine ⟨q, ?_⟩
  have hp0 : 0 < p ^ k := pow_pos_of_pos (by omega) _
  rw [Nat.pow_succ] at hq
  have hre : p ^ k * p * q = p ^ k * (p * q) := by grind
  rw [hre] at hq
  exact Nat.eq_of_mul_eq_mul_left hp0 hq

/-- Theorem 22 (Even `p`-adic valuation fibres are NOT independent — Converse of Theorem 21):
    (a) For `p = 2` and any even `m = 2k >= 2` (`k >= 1`), `(x, y) = (2^k * (5 * 2^k - 3), 2^k * 3)`
        satisfies `3 <= y < x` and `HasVal 2 (x + y) (2k)` and `HasVal 2 (x * y) (2k)`.
    (b) For any odd prime `p >= 3` and `m = 0`, `(x, y) = (2p + 1, p + 1)` satisfies `3 <= y < x`,
        `HasVal p (x + y) 0`, and `HasVal p (x * y) 0`.
    (c) For any odd prime `p >= 3` and even `m = 2k >= 2` (`k >= 1`), `(x, y) = (p^k * (2 * p^k - 1), p^k)`
        satisfies `3 <= y < x`, `HasVal p (x + y) (2k)`, and `HasVal p (x * y) (2k)`. -/
theorem even_2adic_not_independent (k : Nat) (hk : 1 ≤ k) :
    ∃ x y : Nat, 3 ≤ y ∧ y < x ∧ HasVal 2 (x + y) (2 * k) ∧ HasVal 2 (x * y) (2 * k) := by
  have h2k : 2 ≤ 2 ^ k := by
    have hd : k = (k - 1) + 1 := by omega
    rw [hd, Nat.pow_succ]
    have : 1 ≤ 2 ^ (k - 1) := pow_pos_of_pos (by omega) _
    omega
  let y := 2 ^ k * 3
  let x := 2 ^ k * (5 * 2 ^ k - 3)
  refine ⟨x, y, by omega, ?_, ?_, ?_⟩
  · dsimp only [x, y]
    have hlt : 3 < 5 * 2 ^ k - 3 := by omega
    exact Nat.mul_lt_mul_of_pos_left hlt (by omega)
  · constructor
    · refine ⟨5, ?_⟩
      dsimp only [x, y]
      have hsum : 2 ^ k * (5 * 2 ^ k - 3) + 2 ^ k * 3 = 2 ^ k * (5 * 2 ^ k) := by
        rw [← Nat.mul_add]; congr 1; omega
      have hpow : 2 ^ (2 * k) = 2 ^ k * 2 ^ k := by rw [← Nat.pow_add]; congr 1; omega
      rw [hsum, hpow]; grind
    · intro hdiv
      have hsum : x + y = 2 ^ (2 * k) * 5 := by
        dsimp only [x, y]
        have h1 : 2 ^ k * (5 * 2 ^ k - 3) + 2 ^ k * 3 = 2 ^ k * (5 * 2 ^ k) := by
          rw [← Nat.mul_add]; congr 1; omega
        have hpow : 2 ^ (2 * k) = 2 ^ k * 2 ^ k := by rw [← Nat.pow_add]; congr 1; omega
        rw [h1, hpow]; grind
      rw [hsum] at hdiv
      have h25 : 2 ∣ 5 := dvd_cancel_pow (by omega) hdiv
      rcases h25 with ⟨q, hq⟩; omega
  · constructor
    · refine ⟨(5 * 2 ^ k - 3) * 3, ?_⟩
      dsimp only [x, y]
      have hpow : 2 ^ (2 * k) = 2 ^ k * 2 ^ k := by rw [← Nat.pow_add]; congr 1; omega
      rw [hpow]; grind
    · intro hdiv
      have hprod : x * y = 2 ^ (2 * k) * ((5 * 2 ^ k - 3) * 3) := by
        dsimp only [x, y]
        have hpow : 2 ^ (2 * k) = 2 ^ k * 2 ^ k := by rw [← Nat.pow_add]; congr 1; omega
        rw [hpow]; grind
      rw [hprod] at hdiv
      have h2odd : 2 ∣ (5 * 2 ^ k - 3) * 3 := dvd_cancel_pow (by omega) hdiv
      rcases h2odd with ⟨q, hq⟩
      have heven : 2 ∣ 2 ^ k := by
        have hd : k = (k - 1) + 1 := by omega
        rw [hd, Nat.pow_succ]; exact ⟨2 ^ (k - 1), by grind⟩
      rcases heven with ⟨t, ht⟩
      rw [ht] at hq
      omega

theorem even_oddprime_val0_not_independent (p : Nat) (hp3 : 3 ≤ p) (hodd : p % 2 = 1) :
    ∃ x y : Nat, 3 ≤ y ∧ y < x ∧ HasVal p (x + y) 0 ∧ HasVal p (x * y) 0 := by
  refine ⟨2 * p + 1, p + 1, by omega, by omega, ?_, ?_⟩
  · constructor
    · exact ⟨2 * p + 1 + (p + 1), by simp⟩
    · rintro ⟨q, hq⟩
      simp only [Nat.zero_add, Nat.pow_one] at hq
      have hmod : (3 * p + 2) % p = 2 := by
        rw [Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]
      have : (2 * p + 1 + (p + 1)) % p = 0 := by rw [hq]; exact Nat.mul_mod_right p q
      have h3 : 2 * p + 1 + (p + 1) = 3 * p + 2 := by omega
      rw [h3, hmod] at this
      omega
  · constructor
    · exact ⟨(2 * p + 1) * (p + 1), by simp⟩
    · rintro ⟨q, hq⟩
      simp only [Nat.zero_add, Nat.pow_one] at hq
      have hexp : (2 * p + 1) * (p + 1) = (2 * p + 3) * p + 1 := by grind
      have hmod1 : ((2 * p + 3) * p + 1) % p = 1 := by
        rw [Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]
      have hmod0 : ((2 * p + 1) * (p + 1)) % p = 0 := by rw [hq]; exact Nat.mul_mod_right p q
      rw [hexp, hmod1] at hmod0
      omega

theorem even_oddprime_pos_not_independent (p k : Nat) (hp3 : 3 ≤ p) (hodd : p % 2 = 1) (hk : 1 ≤ k) :
    ∃ x y : Nat, 3 ≤ y ∧ y < x ∧ HasVal p (x + y) (2 * k) ∧ HasVal p (x * y) (2 * k) := by
  have hpk : 3 ≤ p ^ k := by
    have hd : k = (k - 1) + 1 := by omega
    rw [hd, Nat.pow_succ]
    have : 1 ≤ p ^ (k - 1) := pow_pos_of_pos (by omega) _
    have hm := Nat.mul_le_mul this hp3
    omega
  let y := p ^ k
  let x := p ^ k * (2 * p ^ k - 1)
  refine ⟨x, y, hpk, ?_, ?_, ?_⟩
  · dsimp only [x, y]
    have hlt : 1 < 2 * p ^ k - 1 := by omega
    have hm := Nat.mul_lt_mul_of_pos_left hlt (by omega : 0 < p ^ k)
    omega
  · constructor
    · refine ⟨2, ?_⟩
      dsimp only [x, y]
      have hsum : p ^ k * (2 * p ^ k - 1) + p ^ k = p ^ k * (2 * p ^ k) := by
        have h1 : p ^ k * (2 * p ^ k - 1) + p ^ k * 1 = p ^ k * ((2 * p ^ k - 1) + 1) := (Nat.mul_add _ _ _).symm
        rw [Nat.mul_one] at h1
        rw [h1]; congr 1; omega
      have hpow : p ^ (2 * k) = p ^ k * p ^ k := by rw [← Nat.pow_add]; congr 1; omega
      rw [hsum, hpow]; grind
    · intro hdiv
      have hsum : x + y = p ^ (2 * k) * 2 := by
        dsimp only [x, y]
        have h1 : p ^ k * (2 * p ^ k - 1) + p ^ k * 1 = p ^ k * ((2 * p ^ k - 1) + 1) := (Nat.mul_add _ _ _).symm
        rw [Nat.mul_one] at h1
        have hpow : p ^ (2 * k) = p ^ k * p ^ k := by rw [← Nat.pow_add]; congr 1; omega
        rw [h1, hpow]; have : 2 * p ^ k - 1 + 1 = 2 * p ^ k := by omega
        rw [this]; grind
      rw [hsum] at hdiv
      have hp2 : p ∣ 2 := dvd_cancel_pow (by omega) hdiv
      rcases hp2 with ⟨q, hq⟩
      cases q with
      | zero => omega
      | succ q' => have : p * (q' + 1) = p * q' + p := Nat.mul_succ p q'; omega
  · constructor
    · refine ⟨2 * p ^ k - 1, ?_⟩
      dsimp only [x, y]
      have hpow : p ^ (2 * k) = p ^ k * p ^ k := by rw [← Nat.pow_add]; congr 1; omega
      rw [hpow]; grind
    · intro hdiv
      have hprod : x * y = p ^ (2 * k) * (2 * p ^ k - 1) := by
        dsimp only [x, y]
        have hpow : p ^ (2 * k) = p ^ k * p ^ k := by rw [← Nat.pow_add]; congr 1; omega
        rw [hpow]; grind
      rw [hprod] at hdiv
      have hpd : p ∣ 2 * p ^ k - 1 := dvd_cancel_pow (by omega) hdiv
      have hp_pk : p ∣ p ^ k := by
        have hd : k = (k - 1) + 1 := by omega
        rw [hd, Nat.pow_succ]; exact ⟨p ^ (k - 1), by grind⟩
      have hp_2pk : p ∣ 2 * p ^ k := Nat.dvd_trans hp_pk ⟨2, by grind⟩
      have hp1 : p ∣ 1 := by
        rcases hpd with ⟨q1, hq1⟩
        rcases hp_2pk with ⟨q2, hq2⟩
        have hsub : 1 = p * (q2 - q1) := by
          have : p * q1 + 1 = p * q2 := by omega
          have hq : q1 < q2 := by
            by_cases hc : q1 < q2
            · exact hc
            · have : p * q2 ≤ p * q1 := Nat.mul_le_mul_left p (Nat.le_of_not_gt hc)
              omega
          have : p * (q2 - q1) = p * q2 - p * q1 := Nat.mul_sub_left_distrib p q2 q1
          omega
        exact ⟨q2 - q1, hsub⟩
      rcases hp1 with ⟨q, hq⟩
      cases q with
      | zero => omega
      | succ q' => have : p * (q' + 1) = p * q' + p := Nat.mul_succ p q'; omega

/-! ## Section 5: Odd-Independent + 2-Pass Even Cyclic Lower Bound (`Omega(16^(r-1))`, Theorem 4) -/

private def seqA16 (m i : Nat) : Nat :=
  if i = 0 then 1
  else if i < m then 4 ^ i + 6
  else 4 ^ m - 5

private def seqB16 (m i : Nat) : Nat :=
  (4 ^ m - 11) * 4 ^ i + 6

private theorem pow4_ge {n : Nat} : 1 ≤ 4 ^ n := by
  induction n with
  | zero => decide
  | succ k ih => rw [Nat.pow_succ]; omega

private theorem pow4_ge_64 {n : Nat} (hn : 3 ≤ n) : 64 ≤ 4 ^ n := by
  have hd : n = (n - 3) + 3 := by omega
  rw [hd, Nat.pow_add]
  have h1 : 1 ≤ 4 ^ (n - 3) := pow4_ge
  have h64 : 4 ^ 3 = 64 := rfl
  rw [h64]; omega

/-- Colouring combining Colour 0 (all odd integers) with `m = r - 1` colours running the
    2-pass even cyclic schedule on all even integers. -/
def oddEvenCol (m : Nat) (hm : 0 < m) (n : Nat) : Fin (m + 1) :=
  if n % 2 = 1 then ⟨0, by omega⟩
  else
    let c := twoPassCol m hm (seqA16 m) (seqB16 m) n
    ⟨c.val + 1, by omega⟩

/-- Theorem 22 (Odd-Independent + 2-Pass Even `Omega(16^(r-1))` Lower Bound):
    For every `r = m + 1 >= 4` (`m >= 3`), reserving colour 0 for all odd integers forces
    every monochromatic even pair `{x + y, x * y}` to have `x, y` both even (`>= 4`),
    yielding `N_0^{!=}(r) >= N_0(r) >= 16^(r-1) - 11 * 4^(r-1) + 6`. -/
theorem odd_plus_two_pass_16pow_lower_bound (m : Nat) (hm : 3 ≤ m) :
    HasGoodWeak (m + 1) ((4 ^ m - 11) * 4 ^ m + 5) := by
  have hm0 : 0 < m := by omega
  have h4m : 64 ≤ 4 ^ m := pow4_ge_64 hm
  refine ⟨oddEvenCol m hm0, fun x y hy hxy hle => ?_⟩
  unfold oddEvenCol
  by_cases hso : (x + y) % 2 = 1
  · by_cases hpo : (x * y) % 2 = 1
    · exact False.elim (odd_integers_independent x y hso hpo)
    · rw [iteT hso, iteF hpo]; intro h; cases h
  · by_cases hpo : (x * y) % 2 = 1
    · rw [iteF hso, iteT hpo]; intro h; cases h
    · -- Both x + y and x * y are EVEN => both x and y are EVEN => y >= 4!
      rw [iteF hso, iteF hpo]
      have hy_even : y % 2 = 0 := by
        have hx01 : x % 2 = 0 ∨ x % 2 = 1 := by omega
        have hy01 : y % 2 = 0 ∨ y % 2 = 1 := by omega
        rcases hx01 with hx0 | hx1 <;> rcases hy01 with hy0 | hy1
        · exact hy0
        · omega
        · omega
        · have : (x * y) % 2 = 1 := by rw [Nat.mul_mod, hx1, hy1]
          omega
      have hy4 : 4 ≤ y := by omega
      intro heq
      have hsub : twoPassCol m hm0 (seqA16 m) (seqB16 m) (x + y) =
          twoPassCol m hm0 (seqA16 m) (seqB16 m) (x * y) := by
        apply Fin.ext
        have hval := congrArg Fin.val heq
        dsimp only at hval
        omega
      apply two_pass_engine hm0 (by decide : 3 ≤ 4) (seqA16 m) (seqB16 m)
        rfl ?_ ?_ ?_ ?_ ?_ ?_ ?_ x y hy4 hxy (by unfold seqB16; omega) hsub
      · -- a m = A 0
        unfold seqA16 seqB16
        rw [iteF (by omega), iteF (Nat.lt_irrefl m), Nat.pow_zero, Nat.mul_one]
        omega
      · -- hamono
        intro i hi
        unfold seqA16
        by_cases hi0 : i = 0
        · subst hi0
          rw [iteT rfl, iteF (by omega), iteT (by omega)]
          decide
        · rw [iteF hi0, iteT hi, iteF (by omega)]
          by_cases hlt : i + 1 < m
          · rw [iteT hlt, Nat.pow_succ]
            have hp : 1 ≤ 4 ^ i := pow4_ge
            omega
          · rw [iteF hlt]
            have heq' : i = m - 1 := by omega
            subst heq'
            have hpow : 4 ^ m = 4 * 4 ^ (m - 1) := pow_eq_mul_pred 4 m (by omega)
            have hp : 16 ≤ 4 ^ (m - 1) := by omega
            omega
      · -- hAmono
        intro i _
        unfold seqB16
        rw [Nat.pow_succ]
        have hp : 1 ≤ 4 ^ i := pow4_ge
        have hmul : 1 * 1 ≤ (4 ^ m - 11) * 4 ^ i := Nat.mul_le_mul (by omega) hp
        have hre : (4 ^ m - 11) * (4 ^ i * 4) = 4 * ((4 ^ m - 11) * 4 ^ i) := by grind
        omega
      · -- hfirst: a 1 <= 16
        unfold seqA16
        rw [iteF (by omega), iteT (by omega)]
        decide
      · -- hp1: a (i+1) <= 4 * (a i - 4) for 1 <= i < m
        intro i hi1 him
        unfold seqA16
        have hi0 : i ≠ 0 := by omega
        have hi10 : i + 1 ≠ 0 := by omega
        rw [iteF hi10, iteF hi0, iteT him]
        by_cases hlt : i + 1 < m
        · rw [iteT hlt, Nat.pow_succ]; omega
        · rw [iteF hlt]
          have heq' : i = m - 1 := by omega
          subst heq'
          have hpow : 4 ^ m = 4 * 4 ^ (m - 1) := pow_eq_mul_pred 4 m (by omega)
          omega
      · -- hcross: (a (i+1) - 1)^2 < 4 * A i
        intro i hi
        unfold seqA16 seqB16
        rw [iteF (by omega)]
        by_cases hlt : i + 1 < m
        · rw [iteT hlt]
          -- a (i+1) - 1 = 4^(i+1) + 5 = 4*p + 5 where p = 4^i
          -- Q = 4^m >= 4 * (4*p) = 16*p and Q >= 64!
          have hpow_le : 16 * 4 ^ i ≤ 4 ^ m := by
            have hd : m = i + 2 + (m - (i + 2)) := by omega
            rw [hd, Nat.pow_add, Nat.pow_succ, Nat.pow_succ]
            have hp1 : 1 ≤ 4 ^ (m - (i + 2)) := pow4_ge
            have hm1 := Nat.mul_le_mul_left (4 ^ i * 4 * 4) hp1
            omega
          have hpi : 1 ≤ 4 ^ i := pow4_ge
          rw [Nat.pow_succ]
          have h1 : 16 * (4 ^ i * 4 ^ i) ≤ 4 ^ m * 4 ^ i := by
            have := Nat.mul_le_mul_right (4 ^ i) hpow_le; grind
          have h2 : 64 * 4 ^ i ≤ 4 ^ m * 4 ^ i := Nat.mul_le_mul_right (4 ^ i) h4m
          have hlhs : (4 ^ i * 4 + 6 - 1) * (4 ^ i * 4 + 6 - 1) =
              16 * (4 ^ i * 4 ^ i) + 40 * 4 ^ i + 25 := by
            have h5 : 4 ^ i * 4 + 6 - 1 = 4 * 4 ^ i + 5 := by omega
            rw [h5]; grind
          have hrhs : 4 * ((4 ^ m - 11) * 4 ^ i + 6) + 44 * 4 ^ i = 4 * (4 ^ m * 4 ^ i) + 24 := by
            have hs : (4 ^ m - 11) + 11 = 4 ^ m := by omega
            have hm : (4 ^ m - 11) * 4 ^ i + 11 * 4 ^ i = 4 ^ m * 4 ^ i := by rw [← Nat.add_mul, hs]
            grind
          omega
        · rw [iteF hlt]
          have heq' : i = m - 1 := by omega
          rw [heq']
          have h6 : 4 ^ m - 5 - 1 = 4 ^ m - 6 := by omega
          rw [h6]
          have hpow : 4 * 4 ^ (m - 1) = 4 ^ m := (pow_eq_mul_pred 4 m (by omega)).symm
          have h1 : (4 ^ m - 6) * (4 ^ m - 6) + 12 * 4 ^ m = 4 ^ m * 4 ^ m + 36 := by
            have hs : (4 ^ m - 6) + 6 = 4 ^ m := by omega
            have hsq : ((4 ^ m - 6) + 6) * ((4 ^ m - 6) + 6) = 4 ^ m * 4 ^ m := by rw [hs]
            grind
          have h2 : 4 * ((4 ^ m - 11) * 4 ^ (m - 1) + 6) + 11 * 4 ^ m = 4 ^ m * 4 ^ m + 24 := by
            have hre : 4 * ((4 ^ m - 11) * 4 ^ (m - 1)) = (4 ^ m - 11) * (4 * 4 ^ (m - 1)) := by grind
            have hs : (4 ^ m - 11) + 11 = 4 ^ m := by omega
            have hm : (4 ^ m - 11) * 4 ^ m + 11 * 4 ^ m = 4 ^ m * 4 ^ m := by rw [← Nat.add_mul, hs]
            rw [Nat.mul_add, hre, hpow]
            omega
          omega
      · -- hp2: A (i+1) <= 4 * (A i - 4)
        intro i _
        unfold seqB16
        rw [Nat.pow_succ]
        grind

end Green22Core
