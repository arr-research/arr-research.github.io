/-
Standalone Zero-Import, Zero-Classical.choice Lean 4.36.0 Formalization
for ARR-2026-59VXCW9R859V9BZS (v2):
"Incidence-Weight Perturbation Bounds, Squarefree-Modulus CRT Zero-Band Pascal
Grid Complexity, Mixed Rotation Phase Transitions, and Low-Order Zarankiewicz Audits"

Author: Lluis Eriksson (editor@airr.science)
License: MIT

Zero external dependencies (`lean -DwarningAsError=true`, 0 `sorry`, 0 `Classical.choice`).
Public theorem suite (29 audited theorems, 1:1 mapped to Sections 2-5 of the paper):
  Section 1 (Paper Sec. 2): Finite-grid bipartite incidence double-counting, single/multi-hit
    partition, general q-ary & binary perturbation bounds, strict improvement over Prop. 3,
    and universal sharpness for d = 2, 3 across all N >= 3 plus finite kernel witness cert.
  Section 2 (Paper Sec. 3): Full Lucas's theorem on `binom`, iterated base-p^D Lucas split,
    three-band digit isolation, unconditional zero-band isolation identity on `binom`,
    universal prime carry-slot evaluation on `binom`, general coprime CRT bijection,
    arbitrary-length pairwise-coprime CRT, and 0-axiom prime/M=6 kernel certificates.
  Section 3 (Paper Sec. 4): Mixed rotation subcritical identity & strict drop, resonant
    cut-point collapse mod q, universal resonant endpoint collapse for all q >= 2 & U <= Z/qZ,
    and 0-axiom exhaustive resonant sub-saturation certificate for q=7, c=2, n=3.
  Section 4 (Paper Sec. 5): DSS extension inequality, weighted DSS Pascal recurrence,
    first-principles bipartite cherry double-counting, Nat Cauchy-Schwarz, complete K_{2,2}-free
    KST theorem, falling-product KST bound, universal z(3,3;2,2) <= 6 and z(4,4;2,2) <= 9
    upper bounds, and 0-axiom witness/exhaustive certificate for q = 2, 3, 4.
-/

namespace GridComplexitySharpExt

/-! ## Section 0: Core Combinatorial & Arithmetic Definitions -/

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def sumRange (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumRange f n + f n

def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

private theorem dvd_mul_left_of_dvd (a b c : Nat) (h : a ∣ c) : a ∣ b * c := by
  rcases h with ⟨k, hk⟩
  exact ⟨b * k, by rw [hk, Nat.mul_left_comm]⟩

private theorem binom_eq_zero_of_lt : ∀ n k : Nat, n < k → binom n k = 0
  | 0, 0, h => by omega
  | 0, _ + 1, _ => rfl
  | _ + 1, 0, h => by omega
  | n + 1, k + 1, h => by
    simp [binom, binom_eq_zero_of_lt n k (by omega), binom_eq_zero_of_lt n (k + 1) (by omega)]

private theorem binom_self : ∀ n : Nat, binom n n = 1
  | 0 => rfl
  | n + 1 => by
    simp [binom, binom_self n, binom_eq_zero_of_lt n (n + 1) (by omega)]

private theorem binom_pos_of_le : ∀ n k : Nat, k ≤ n → 1 ≤ binom n k
  | 0, 0, _ => by simp [binom]
  | 0, _ + 1, h => by omega
  | n + 1, 0, _ => by simp [binom]
  | n + 1, k + 1, h => by
    have ih := binom_pos_of_le n k (by omega)
    simp [binom]
    omega

private theorem binom_one : ∀ n : Nat, binom n 1 = n
  | 0 => rfl
  | n + 1 => by simp [binom, binom_one n]; omega

private theorem binom_two_mul_two : ∀ n : Nat, 2 * binom n 2 = n * (n - 1)
  | 0 => rfl
  | 1 => rfl
  | n + 2 => by
    have ih := binom_two_mul_two (n + 1)
    have h1 : binom (n + 2) 2 = binom (n + 1) 1 + binom (n + 1) 2 := rfl
    rw [h1, binom_one, Nat.mul_add, ih]
    have hsub1 : n + 1 - 1 = n := by omega
    have hsub2 : n + 2 - 1 = n + 1 := by omega
    rw [hsub1, hsub2]
    calc 2 * (n + 1) + (n + 1) * n
        = (n + 1) * 2 + (n + 1) * n := by rw [Nat.mul_comm 2 (n + 1)]
      _ = (n + 1) * (2 + n) := (Nat.mul_add (n + 1) 2 n).symm
      _ = (n + 2) * (n + 1) := by rw [Nat.add_comm 2 n, Nat.mul_comm]

private theorem binom_absorption : ∀ n k : Nat, (k + 1) * binom (n + 1) (k + 1) = (n + 1) * binom n k
  | 0, 0 => rfl
  | 0, k + 1 => by simp [binom]
  | n + 1, 0 => by simp [binom, binom_one]; omega
  | n + 1, k + 1 => by
    have ih1 := binom_absorption n k
    have ih2 := binom_absorption n (k + 1)
    have hstep : binom (n + 2) (k + 2) = binom (n + 1) (k + 1) + binom (n + 1) (k + 2) := rfl
    rw [hstep, Nat.mul_add, ih2]
    have hmul : (k + 2) * binom (n + 1) (k + 1) =
        (k + 1) * binom (n + 1) (k + 1) + binom (n + 1) (k + 1) := by
      calc (k + 2) * binom (n + 1) (k + 1)
          = ((k + 1) + 1) * binom (n + 1) (k + 1) := rfl
        _ = (k + 1) * binom (n + 1) (k + 1) + 1 * binom (n + 1) (k + 1) := Nat.add_mul _ _ _
        _ = (k + 1) * binom (n + 1) (k + 1) + binom (n + 1) (k + 1) := by rw [Nat.one_mul]
    rw [hmul, ih1]
    have hrhs : (n + 2) * binom (n + 1) (k + 1) =
        (n + 1) * binom (n + 1) (k + 1) + binom (n + 1) (k + 1) := by
      calc (n + 2) * binom (n + 1) (k + 1)
          = ((n + 1) + 1) * binom (n + 1) (k + 1) := rfl
        _ = (n + 1) * binom (n + 1) (k + 1) + 1 * binom (n + 1) (k + 1) := Nat.add_mul _ _ _
        _ = (n + 1) * binom (n + 1) (k + 1) + binom (n + 1) (k + 1) := by rw [Nat.one_mul]
    rw [hrhs]
    have hpas : binom (n + 1) (k + 1) = binom n k + binom n (k + 1) := rfl
    rw [hpas, Nat.mul_add]
    omega

private theorem sumRange_add (f g : Nat → Nat) :
    ∀ n, sumRange (fun i => f i + g i) n = sumRange f n + sumRange g n
  | 0 => rfl
  | n + 1 => by simp [sumRange, sumRange_add f g n]; omega

private theorem sumRange_mul_left (c : Nat) (f : Nat → Nat) :
    ∀ n, sumRange (fun i => c * f i) n = c * sumRange f n
  | 0 => by simp [sumRange]
  | n + 1 => by simp [sumRange, sumRange_mul_left c f n, Nat.mul_add]

private theorem sumRange_le (f g : Nat → Nat) (n : Nat)
    (h : ∀ i, i < n → f i ≤ g i) : sumRange f n ≤ sumRange g n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ n ih =>
    simp only [sumRange]
    exact Nat.add_le_add (ih (fun i hi => h i (by omega))) (h n (by omega))

private theorem sumRange_const (c : Nat) : ∀ n, sumRange (fun _ => c) n = n * c
  | 0 => by simp [sumRange]
  | n + 1 => by simp [sumRange, sumRange_const c n, Nat.add_mul, Nat.one_mul]

private theorem sumRange_ext (f g : Nat → Nat) (n : Nat)
    (h : ∀ i, i < n → f i = g i) : sumRange f n = sumRange g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumRange, ih (fun i hi => h i (by omega)), h n (by omega)]

private theorem sumRange_dvd (p : Nat) (f : Nat → Nat) (n : Nat)
    (h : ∀ i, i < n → p ∣ f i) : p ∣ sumRange f n := by
  induction n with
  | zero => exact Nat.dvd_zero p
  | succ n ih =>
    simp only [sumRange]
    exact Nat.dvd_add (ih (fun i hi => h i (by omega))) (h n (by omega))

private theorem sumRange_succ_shift (f : Nat → Nat) :
    ∀ n, sumRange f (n + 1) = f 0 + sumRange (fun i => f (i + 1)) n
  | 0 => by simp [sumRange]
  | n + 1 => by
    have ih := sumRange_succ_shift f n
    have hL : sumRange f (n + 2) = sumRange f (n + 1) + f (n + 1) := rfl
    have hR : sumRange (fun i => f (i + 1)) (n + 1) =
        sumRange (fun i => f (i + 1)) n + f (n + 1) := rfl
    rw [hL, hR, ih]
    omega

private theorem sumRange_zero_all (f : Nat → Nat) (n : Nat)
    (h : ∀ i, i < n → f i = 0) : sumRange f n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sumRange, ih (fun i hi => h i (by omega)), h n (by omega)]

private theorem sumRange_split (A B : Nat) (f : Nat → Nat) :
    sumRange f (A + B) = sumRange f A + sumRange (fun i => f (A + i)) B := by
  induction B with
  | zero => simp [sumRange]
  | succ B ih =>
    have h1 : A + (B + 1) = (A + B) + 1 := by omega
    rw [h1]
    simp only [sumRange, ih]
    omega

/-! ## Section 1: Sharp Incidence-Weight Perturbation Bounds (Paper Section 2) -/

def hitCount {α β : Type} (Δ : List β) (hits : α → β → Bool) (z : α) : Nat :=
  (Δ.filter (fun x => hits z x)).length

def coverCount {α β : Type} (Z : List α) (hits : α → β → Bool) (x : β) : Nat :=
  (Z.filter (fun z => hits z x)).length

def isMultiHit (c : Nat) : Bool :=
  match c with
  | 0 => false
  | 1 => false
  | _ + 2 => true

private theorem list_sum_map_add {α : Type} (xs : List α) (f g : α → Nat) :
    (xs.map (fun x => f x + g x)).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => rfl
  | cons a tl ih => simp [List.map, List.sum_cons, ih]; omega

private theorem hitCount_cons {α β : Type} (x : β) (Δ : List β) (hits : α → β → Bool) (z : α) :
    hitCount (x :: Δ) hits z = (if hits z x then 1 else 0) + hitCount Δ hits z := by
  unfold hitCount
  cases h : hits z x <;> simp [List.filter, h] <;> omega

private theorem coverCount_eq_sum_indicator {α β : Type} (Z : List α) (hits : α → β → Bool) (x : β) :
    coverCount Z hits x = (Z.map (fun z => if hits z x then 1 else 0)).sum := by
  unfold coverCount
  induction Z with
  | nil => rfl
  | cons z tl ih =>
    cases h : hits z x <;> simp [List.filter, List.map, List.sum_cons, h, ih] <;> omega

/-- Exact finite-grid bipartite incidence double-counting identity:
    summing `hitCount Δ hits z` over translates `z ∈ Z` equals summing
    `coverCount Z hits x` over defect sites `x ∈ Δ`. -/
theorem bipartite_incidence_double_count {α β : Type}
    (Z : List α) (Δ : List β) (hits : α → β → Bool) :
    (Z.map (hitCount Δ hits)).sum = (Δ.map (coverCount Z hits)).sum := by
  induction Δ with
  | nil =>
    have hz : ∀ z, hitCount ([] : List β) hits z = 0 := fun _ => rfl
    have h0 : (Z.map (hitCount ([] : List β) hits)).sum = 0 := by
      induction Z with
      | nil => rfl
      | cons z tl ih => simp [List.map, List.sum_cons, hz, ih]
    simpa using h0
  | cons x tl ih =>
    have hstep : (Z.map (hitCount (x :: tl) hits)).sum =
        (Z.map (fun z => (if hits z x then 1 else 0) + hitCount tl hits z)).sum := by
      congr 1
      apply List.map_congr_left
      intro z _
      exact hitCount_cons x tl hits z
    rw [hstep, list_sum_map_add, ← coverCount_eq_sum_indicator, ih]
    rfl

private theorem list_sum_le_mul {α : Type} (xs : List α) (f : α → Nat) (B : Nat)
    (h : ∀ x ∈ xs, f x ≤ B) : (xs.map f).sum ≤ xs.length * B := by
  induction xs with
  | nil => simp
  | cons x tl ih =>
    simp only [List.map, List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    have hx : f x ≤ B := h x (List.Mem.head tl)
    have htl : (tl.map f).sum ≤ tl.length * B :=
      ih (fun y hy => h y (List.Mem.tail x hy))
    omega

/-- Single-hit vs. multi-hit partition inequality over any finite list of translates `Z`. -/
theorem single_multi_hit_partition_bound {α β : Type}
    (Z : List α) (Δ : List β) (hits : α → β → Bool) :
    (Z.filter (fun z => hitCount Δ hits z == 1)).length +
    2 * (Z.filter (fun z => isMultiHit (hitCount Δ hits z))).length ≤
    (Z.map (hitCount Δ hits)).sum := by
  induction Z with
  | nil => simp
  | cons z tl ih =>
    simp only [List.filter, List.map, List.sum_cons]
    cases hc : hitCount Δ hits z with
    | zero =>
      have h1 : (0 == 1) = false := rfl
      have h2 : isMultiHit 0 = false := rfl
      rw [h1, h2]
      dsimp only
      omega
    | succ c' =>
      cases c' with
      | zero =>
        have h1 : (1 == 1) = true := rfl
        have h2 : isMultiHit 1 = false := rfl
        rw [h1, h2]
        simp only [List.length_cons]
        omega
      | succ c'' =>
        have h1 : (c'' + 2 == 1) = false := by cases c'' <;> rfl
        have h2 : isMultiHit (c'' + 2) = true := rfl
        rw [h1, h2]
        simp only [List.length_cons]
        omega

/-- Genuine finite-grid incidence-weight perturbation bound (Theorem 2.1(i)):
    derives `2 * (m1 + r) <= |Δ| * N + C` directly from finite-grid double-counting
    and cover bound `coverCount Z hits x <= N` for all `x ∈ Δ`. -/
theorem perturbation_finite_grid_bound {α β : Type}
    (Z : List α) (Δ : List β) (hits : α → β → Bool) (N C m1 r : Nat)
    (hcover : ∀ x ∈ Δ, coverCount Z hits x ≤ N)
    (hm1_le_z1 : m1 ≤ (Z.filter (fun z => hitCount Δ hits z == 1)).length)
    (hm1_le_C : m1 ≤ C)
    (hr_le_z2 : r ≤ (Z.filter (fun z => isMultiHit (hitCount Δ hits z))).length) :
    2 * (m1 + r) ≤ Δ.length * N + C ∧ m1 + r ≤ (Δ.length * N + C) / 2 := by
  have hpart := single_multi_hit_partition_bound Z Δ hits
  have hdc := bipartite_incidence_double_count Z Δ hits
  have hcov := list_sum_le_mul Δ (coverCount Z hits) N hcover
  have h2 : 2 * (m1 + r) ≤ Δ.length * N + C := by omega
  exact ⟨h2, by omega⟩

theorem binary_constant_perturbation_sharp
    (d N m1 n1 r : Nat)
    (hm1_le_n1 : m1 ≤ n1)
    (hm1_le_N : m1 ≤ N)
    (hinc : n1 + 2 * r ≤ d * N) :
    2 * (m1 + r) ≤ (d + 1) * N ∧ 1 + (m1 + r) ≤ 1 + ((d + 1) * N) / 2 := by
  have h1 : (d + 1) * N = d * N + N := by rw [Nat.add_mul, Nat.one_mul]
  have h2 : 2 * (m1 + r) ≤ (d + 1) * N := by omega
  exact ⟨h2, by omega⟩

theorem binary_perturbation_beats_prop3
    (d N : Nat) (hd : 2 ≤ d) (hN : 1 ≤ N) :
    1 + ((d + 1) * N) / 2 < 1 + d * N := by
  have h1 : (d + 1) * N = d * N + N := by rw [Nat.add_mul, Nat.one_mul]
  have h2 : N < d * N := by
    have hlt : 1 < d := by omega
    have hmul : 1 * N < d * N := Nat.mul_lt_mul_of_pos_right hlt (by omega)
    simpa [Nat.one_mul] using hmul
  omega

/-- Universal sharpness for `d = 2` across ALL `N >= 3` on `E = {0, ..., N - 1} × {0}`:
    with defect set `Δ_2 = {(N, 0), (N + N/2, 0)}`, the explicit `N + N/2 = (3*N)/2`
    translates `z ∈ {1, ..., N + N/2}` produce pairwise distinct nonempty binary patterns. -/
def patD2 (N z e : Nat) : Bool :=
  (z + e == N) || (z + e == N + N / 2)

private theorem natBeq_eq_true : ∀ a b : Nat, (a == b) = true → a = b
  | 0, 0, _ => rfl
  | 0, _ + 1, h => Bool.noConfusion h
  | _ + 1, 0, h => Bool.noConfusion h
  | a + 1, b + 1, h => congrArg Nat.succ (natBeq_eq_true a b h)

private theorem natBeq_refl : ∀ a : Nat, (a == a) = true
  | 0 => rfl
  | a + 1 => natBeq_refl a

private theorem natBeq_of_eq {a b : Nat} (h : a = b) : (a == b) = true := by
  rw [h]; exact natBeq_refl b

private theorem natBeq_eq_false_of_ne (a b : Nat) (h : a ≠ b) : (a == b) = false := by
  cases hb : (a == b) with
  | false => rfl
  | true => exact absurd (natBeq_eq_true a b hb) h

private theorem div_lt_of_lt_mul_c (a b c : Nat) (h : a < c * b) : a / c < b := by
  cases Nat.lt_or_ge (a / c) b with
  | inl hlt => exact hlt
  | inr hge =>
    have hmul : c * b ≤ c * (a / c) := Nat.mul_le_mul_left c hge
    have hdm : c * (a / c) + a % c = a := Nat.div_add_mod a c
    omega

private theorem patD2_true_iff (N z e : Nat) :
    patD2 N z e = true ↔ z + e = N ∨ z + e = N + N / 2 := by
  unfold patD2
  cases h1 : (z + e == N) <;> cases h2 : (z + e == N + N / 2)
  · constructor
    · intro h; exact Bool.noConfusion h
    · rintro (heq | heq)
      · rw [natBeq_of_eq heq] at h1; exact Bool.noConfusion h1
      · rw [natBeq_of_eq heq] at h2; exact Bool.noConfusion h2
  · exact ⟨fun _ => Or.inr (natBeq_eq_true _ _ h2), fun _ => rfl⟩
  · exact ⟨fun _ => Or.inl (natBeq_eq_true _ _ h1), fun _ => rfl⟩
  · exact ⟨fun _ => Or.inl (natBeq_eq_true _ _ h1), fun _ => rfl⟩

private theorem patD2_false_of_ne (N z e : Nat) (h1 : z + e ≠ N) (h2 : z + e ≠ N + N / 2) :
    patD2 N z e = false := by
  cases h : patD2 N z e with
  | false => rfl
  | true =>
    rcases (patD2_true_iff N z e).mp h with heq | heq
    · exact absurd heq h1
    · exact absurd heq h2

theorem perturbation_d2_sharp_all_N (N : Nat) (hN : 3 ≤ N) :
    (N + N / 2 = (3 * N) / 2) ∧
    (∀ z, 1 ≤ z → z ≤ N + N / 2 → ∃ e, e < N ∧ patD2 N z e = true) ∧
    (∀ z1 z2, 1 ≤ z1 → z1 ≤ N + N / 2 → 1 ≤ z2 → z2 ≤ N + N / 2 → z1 ≠ z2 →
      ∃ e, e < N ∧ patD2 N z1 e ≠ patD2 N z2 e) := by
  refine ⟨by omega, ?_, ?_⟩
  · intro z hz1 hz2
    cases Nat.lt_or_ge N z with
    | inr h =>
      refine ⟨N - z, by omega, (patD2_true_iff N z (N - z)).mpr (Or.inl (by omega))⟩
    | inl h =>
      refine ⟨N + N / 2 - z, by omega, (patD2_true_iff N z (N + N / 2 - z)).mpr (Or.inr (by omega))⟩
  · intro z1 z2 hz1a hz1b hz2a hz2b hne
    suffices hlt : ∀ a b, 1 ≤ a → a < b → b ≤ N + N / 2 →
        ∃ e, e < N ∧ patD2 N a e ≠ patD2 N b e by
      cases Nat.lt_or_gt_of_ne hne with
      | inl h => exact hlt z1 z2 hz1a h hz2b
      | inr h =>
        rcases hlt z2 z1 hz2a h hz1b with ⟨e, he, hdiff⟩
        exact ⟨e, he, fun heq => hdiff heq.symm⟩
    intro a b ha hab hb
    cases Nat.lt_or_ge (N / 2) a with
    | inl ha_hi =>
      refine ⟨N + N / 2 - a, by omega, ?_⟩
      rw [(patD2_true_iff N a (N + N / 2 - a)).mpr (Or.inr (by omega))]
      rw [patD2_false_of_ne N b (N + N / 2 - a) (by omega) (by omega)]
      exact Bool.noConfusion
    | inr ha_lo =>
      cases Nat.decEq (b + (N - a)) (N + N / 2) with
      | isTrue hb_hit =>
        refine ⟨N - b, by omega, ?_⟩
        rw [patD2_false_of_ne N a (N - b) (by omega) (by omega)]
        rw [(patD2_true_iff N b (N - b)).mpr (Or.inl (by omega))]
        exact Bool.noConfusion
      | isFalse hb_hit =>
        refine ⟨N - a, by omega, ?_⟩
        rw [(patD2_true_iff N a (N - a)).mpr (Or.inl (by omega))]
        rw [patD2_false_of_ne N b (N - a) (by omega) (by omega)]
        exact Bool.noConfusion

/-- Universal sharpness for `d = 3` across ALL `N >= 3` on `E = {0, ..., N - 1} × {0}`:
    with defect set `Δ_3 = {(N, 0), (N + 1, 0), (2*N, 0)}`, the explicit `2*N = (4*N)/2`
    translates `z ∈ {1, ..., 2*N}` produce pairwise distinct nonempty binary patterns. -/
def patD3 (N z e : Nat) : Bool :=
  (z + e == N) || (z + e == N + 1) || (z + e == 2 * N)

private theorem patD3_true_iff (N z e : Nat) :
    patD3 N z e = true ↔ z + e = N ∨ z + e = N + 1 ∨ z + e = 2 * N := by
  unfold patD3
  cases h1 : (z + e == N) <;> cases h2 : (z + e == N + 1) <;> cases h3 : (z + e == 2 * N)
  · constructor
    · intro h; exact Bool.noConfusion h
    · rintro (heq | heq | heq)
      · rw [natBeq_of_eq heq] at h1; exact Bool.noConfusion h1
      · rw [natBeq_of_eq heq] at h2; exact Bool.noConfusion h2
      · rw [natBeq_of_eq heq] at h3; exact Bool.noConfusion h3
  · exact ⟨fun _ => Or.inr (Or.inr (natBeq_eq_true _ _ h3)), fun _ => rfl⟩
  · exact ⟨fun _ => Or.inr (Or.inl (natBeq_eq_true _ _ h2)), fun _ => rfl⟩
  · exact ⟨fun _ => Or.inr (Or.inl (natBeq_eq_true _ _ h2)), fun _ => rfl⟩
  · exact ⟨fun _ => Or.inl (natBeq_eq_true _ _ h1), fun _ => rfl⟩
  · exact ⟨fun _ => Or.inl (natBeq_eq_true _ _ h1), fun _ => rfl⟩
  · exact ⟨fun _ => Or.inl (natBeq_eq_true _ _ h1), fun _ => rfl⟩
  · exact ⟨fun _ => Or.inl (natBeq_eq_true _ _ h1), fun _ => rfl⟩

private theorem patD3_false_of_ne (N z e : Nat)
    (h1 : z + e ≠ N) (h2 : z + e ≠ N + 1) (h3 : z + e ≠ 2 * N) :
    patD3 N z e = false := by
  cases h : patD3 N z e with
  | false => rfl
  | true =>
    rcases (patD3_true_iff N z e).mp h with heq | heq | heq
    · exact absurd heq h1
    · exact absurd heq h2
    · exact absurd heq h3

theorem perturbation_d3_sharp_all_N (N : Nat) (hN : 3 ≤ N) :
    (2 * N = (4 * N) / 2) ∧
    (∀ z, 1 ≤ z → z ≤ 2 * N → ∃ e, e < N ∧ patD3 N z e = true) ∧
    (∀ z1 z2, 1 ≤ z1 → z1 ≤ 2 * N → 1 ≤ z2 → z2 ≤ 2 * N → z1 ≠ z2 →
      ∃ e, e < N ∧ patD3 N z1 e ≠ patD3 N z2 e) := by
  refine ⟨by omega, ?_, ?_⟩
  · intro z hz1 hz2
    cases Nat.lt_or_ge N z with
    | inr h =>
      refine ⟨N - z, by omega, (patD3_true_iff N z (N - z)).mpr (Or.inl (by omega))⟩
    | inl h =>
      refine ⟨2 * N - z, by omega, (patD3_true_iff N z (2 * N - z)).mpr (Or.inr (Or.inr (by omega)))⟩
  · intro z1 z2 hz1a hz1b hz2a hz2b hne
    suffices hlt : ∀ a b, 1 ≤ a → a < b → b ≤ 2 * N →
        ∃ e, e < N ∧ patD3 N a e ≠ patD3 N b e by
      cases Nat.lt_or_gt_of_ne hne with
      | inl h => exact hlt z1 z2 hz1a h hz2b
      | inr h =>
        rcases hlt z2 z1 hz2a h hz1b with ⟨e, he, hdiff⟩
        exact ⟨e, he, fun heq => hdiff heq.symm⟩
    intro a b ha hab hb
    cases Nat.lt_or_ge a (N + 1) with
    | inr ha_hi =>
      refine ⟨2 * N - a, by omega, ?_⟩
      rw [(patD3_true_iff N a (2 * N - a)).mpr (Or.inr (Or.inr (by omega)))]
      rw [patD3_false_of_ne N b (2 * N - a) (by omega) (by omega) (by omega)]
      exact Bool.noConfusion
    | inl ha_lo =>
      cases Nat.decEq a 1 with
      | isTrue ha1 =>
        cases Nat.lt_or_ge N b with
        | inr hb1 =>
          refine ⟨N - b, by omega, ?_⟩
          rw [patD3_false_of_ne N a (N - b) (by omega) (by omega) (by omega)]
          rw [(patD3_true_iff N b (N - b)).mpr (Or.inl (by omega))]
          exact Bool.noConfusion
        | inl hb1 =>
          cases Nat.decEq b (N + 1) with
          | isTrue hb2 =>
            refine ⟨0, by omega, ?_⟩
            rw [patD3_false_of_ne N a 0 (by omega) (by omega) (by omega)]
            rw [(patD3_true_iff N b 0).mpr (Or.inr (Or.inl (by omega)))]
            exact Bool.noConfusion
          | isFalse hb2 =>
            refine ⟨2 * N - b, by omega, ?_⟩
            rw [patD3_false_of_ne N a (2 * N - b) (by omega) (by omega) (by omega)]
            rw [(patD3_true_iff N b (2 * N - b)).mpr (Or.inr (Or.inr (by omega)))]
            exact Bool.noConfusion
      | isFalse ha1 =>
        cases Nat.decEq (b + (N + 1 - a)) (2 * N) with
        | isTrue hb_eq =>
          refine ⟨N - a, by omega, ?_⟩
          rw [(patD3_true_iff N a (N - a)).mpr (Or.inl (by omega))]
          rw [patD3_false_of_ne N b (N - a) (by omega) (by omega) (by omega)]
          exact Bool.noConfusion
        | isFalse hb_eq =>
          refine ⟨N + 1 - a, by omega, ?_⟩
          rw [(patD3_true_iff N a (N + 1 - a)).mpr (Or.inr (Or.inl (by omega)))]
          rw [patD3_false_of_ne N b (N + 1 - a) (by omega) (by omega) (by omega)]
          exact Bool.noConfusion

def memNat : Nat → List Nat → Bool
  | _, [] => false
  | x, y :: ys => if x == y then true else memNat x ys

def insertUniqueMask : Nat → List Nat → List Nat
  | m, [] => [m]
  | m, x :: xs => if m == x then x :: xs else x :: insertUniqueMask m xs

def patMask (shift : Nat) (D : List Nat) : Nat → Nat
  | 0 => 0
  | k + 1 =>
    let rest := patMask shift D k
    if memNat (shift + k) D then rest + (2 ^ k) else rest

def countNonemptyPatterns (N maxShift : Nat) (D_shifted : List Nat) : Nat :=
  let rec loop : Nat → List Nat → List Nat
    | 0, acc => acc
    | s + 1, acc =>
      let m := patMask s D_shifted N
      let acc' := if m == 0 then acc else insertUniqueMask m acc
      loop s acc'
  (loop (maxShift + 1) []).length

def checkPerturbationSharpWitnesses : Bool :=
  (countNonemptyPatterns 4 10 [4, 6] == 6) &&
  (countNonemptyPatterns 6 15 [6, 9] == 9) &&
  (countNonemptyPatterns 5 15 [5, 6, 10] == 10) &&
  (countNonemptyPatterns 6 18 [6, 7, 12] == 12)

theorem perturbation_d2_d3_sharpness_cert :
    checkPerturbationSharpWitnesses = true := rfl

/-! ## Section 2: Full Lucas's Theorem, Zero-Band Isolation, Carry Slots, and CRT (Paper Section 3) -/

private theorem euclid_coprime_dvd (p a b : Nat)
    (hcop : Nat.gcd p a = 1) (hdvd : p ∣ a * b) : p ∣ b := by
  have h1 : p ∣ p * b := Nat.dvd_mul_right p b
  have h2 : p ∣ Nat.gcd (p * b) (a * b) := Nat.dvd_gcd h1 hdvd
  have h3 : Nat.gcd (p * b) (a * b) = Nat.gcd p a * b := by
    rw [Nat.mul_comm p b, Nat.mul_comm a b, Nat.gcd_mul_left, Nat.mul_comm]
  rw [h3, hcop, Nat.one_mul] at h2
  exact h2

private theorem prime_coprime_of_lt (p k : Nat) (hp : IsPrime p) (hk0 : 0 < k) (hkp : k < p) :
    Nat.gcd p k = 1 := by
  have hdvd : Nat.gcd p k ∣ p := Nat.gcd_dvd_left p k
  cases hp.2 (Nat.gcd p k) hdvd with
  | inl h1 => exact h1
  | inr hp_eq =>
    have hdk : Nat.gcd p k ∣ k := Nat.gcd_dvd_right p k
    rw [hp_eq] at hdk
    have hle : p ≤ k := Nat.le_of_dvd hk0 hdk
    omega

private theorem prime_dvd_binom (p k : Nat) (hp : IsPrime p) (hk0 : 0 < k) (hkp : k < p) :
    p ∣ binom p k := by
  cases k with
  | zero => omega
  | succ k' =>
    cases p with
    | zero => exact absurd hp.1 (by omega)
    | succ p' =>
      have habs : (k' + 1) * binom (p' + 1) (k' + 1) = (p' + 1) * binom p' k' :=
        binom_absorption p' k'
      have hdvd : (p' + 1) ∣ (k' + 1) * binom (p' + 1) (k' + 1) := by
        rw [habs]
        exact Nat.dvd_mul_right (p' + 1) _
      have hcop : Nat.gcd (p' + 1) (k' + 1) = 1 := prime_coprime_of_lt (p' + 1) (k' + 1) hp hk0 hkp
      exact euclid_coprime_dvd (p' + 1) (k' + 1) (binom (p' + 1) (k' + 1)) hcop hdvd

private theorem chu_vandermonde (m : Nat) :
    ∀ n k : Nat, binom (m + n) k = sumRange (fun j => binom m j * binom n (k - j)) (k + 1) := by
  intro n
  induction n with
  | zero =>
    intro k
    have hsum : sumRange (fun j => binom m j * binom 0 (k - j)) (k + 1) =
        sumRange (fun j => binom m j * binom 0 (k - j)) k + binom m k * binom 0 (k - k) := rfl
    rw [hsum]
    have hz : sumRange (fun j => binom m j * binom 0 (k - j)) k = 0 := by
      apply sumRange_zero_all
      intro j hj
      cases hsub : k - j with
      | zero => omega
      | succ d => simp [binom]
    rw [hz, Nat.zero_add, Nat.sub_self]
    simp [binom]
  | succ n ih =>
    intro k
    cases k with
    | zero => simp [binom, sumRange]
    | succ k' =>
      have hpas : binom (m + (n + 1)) (k' + 1) = binom (m + n) k' + binom (m + n) (k' + 1) := rfl
      rw [hpas, ih k', ih (k' + 1)]
      have hsplit2 :
          sumRange (fun j => binom m j * binom n (k' + 1 - j)) (k' + 2) =
          sumRange (fun j => binom m j * binom n (k' + 1 - j)) (k' + 1) +
          binom m (k' + 1) * binom n 0 := by
        change sumRange (fun j => binom m j * binom n (k' + 1 - j)) (k' + 1) +
          binom m (k' + 1) * binom n (k' + 1 - (k' + 1)) = _
        rw [Nat.sub_self]
      have hsplitR :
          sumRange (fun j => binom m j * binom (n + 1) (k' + 1 - j)) (k' + 2) =
          sumRange (fun j => binom m j * binom (n + 1) (k' + 1 - j)) (k' + 1) +
          binom m (k' + 1) * binom (n + 1) 0 := by
        change sumRange (fun j => binom m j * binom (n + 1) (k' + 1 - j)) (k' + 1) +
          binom m (k' + 1) * binom (n + 1) (k' + 1 - (k' + 1)) = _
        rw [Nat.sub_self]
      have hcomb :
          sumRange (fun j => binom m j * binom n (k' - j)) (k' + 1) +
          sumRange (fun j => binom m j * binom n (k' + 1 - j)) (k' + 1) =
          sumRange (fun j => binom m j * binom (n + 1) (k' + 1 - j)) (k' + 1) := by
        rw [← sumRange_add]
        apply sumRange_ext
        intro j hj
        have hsub : k' + 1 - j = (k' - j) + 1 := by omega
        rw [hsub]
        simp [binom, Nat.mul_add]
      rw [hsplit2, hsplitR, ← Nat.add_assoc, hcomb]
      simp [binom]

private theorem binom_add_prime_mod_lt (p m k : Nat) (hp : IsPrime p) (hk : k < p) :
    binom (m + p) k % p = binom m k % p := by
  rw [chu_vandermonde m p k]
  have hsplit : sumRange (fun j => binom m j * binom p (k - j)) (k + 1) =
      sumRange (fun j => binom m j * binom p (k - j)) k + binom m k * binom p (k - k) := rfl
  rw [hsplit, Nat.sub_self]
  have hdvd : p ∣ sumRange (fun j => binom m j * binom p (k - j)) k := by
    apply sumRange_dvd
    intro j hj
    exact dvd_mul_left_of_dvd p (binom m j) (binom p (k - j))
      (prime_dvd_binom p (k - j) hp (by omega) (by omega))
  rcases hdvd with ⟨q, hq⟩
  rw [hq]
  simp only [binom, Nat.mul_one]
  rw [Nat.mul_add_mod]

private theorem binom_add_prime_mod_ge (p m k : Nat) (hp : IsPrime p) (hk : p ≤ k) :
    binom (m + p) k % p = (binom m k + binom m (k - p)) % p := by
  rw [chu_vandermonde m p k]
  let f := fun j => binom m j * binom p (k - j)
  have h1 : sumRange f (k + 1) = sumRange f k + f k := rfl
  have hk_eq : k = (k - p) + p := by omega
  have h2 : sumRange f k = sumRange f (k - p) + sumRange (fun i => f ((k - p) + i)) p := by
    calc sumRange f k
        = sumRange f ((k - p) + p) := by rw [← hk_eq]
      _ = sumRange f (k - p) + sumRange (fun i => f ((k - p) + i)) p := sumRange_split (k - p) p f
  have hlow : sumRange f (k - p) = 0 := by
    apply sumRange_zero_all
    intro j hj
    change binom m j * binom p (k - j) = 0
    rw [binom_eq_zero_of_lt p (k - j) (by omega), Nat.mul_zero]
  have hp_pos : p = (p - 1) + 1 := by have := hp.1; omega
  have hmid : sumRange (fun i => f ((k - p) + i)) p =
      f (k - p) + sumRange (fun i => f ((k - p) + (i + 1))) (p - 1) := by
    calc sumRange (fun i => f ((k - p) + i)) p
        = sumRange (fun i => f ((k - p) + i)) ((p - 1) + 1) := by rw [← hp_pos]
      _ = f ((k - p) + 0) + sumRange (fun i => f ((k - p) + (i + 1))) (p - 1) :=
          sumRange_succ_shift (fun i => f ((k - p) + i)) (p - 1)
      _ = f (k - p) + sumRange (fun i => f ((k - p) + (i + 1))) (p - 1) := by rw [Nat.add_zero]
  have hdvd : p ∣ sumRange (fun i => f ((k - p) + (i + 1))) (p - 1) := by
    apply sumRange_dvd
    intro i hi
    change p ∣ binom m ((k - p) + (i + 1)) * binom p (k - ((k - p) + (i + 1)))
    exact dvd_mul_left_of_dvd p _ _
      (prime_dvd_binom p (k - ((k - p) + (i + 1))) hp (by omega) (by omega))
  have hfk : f k = binom m k := by
    change binom m k * binom p (k - k) = binom m k
    rw [Nat.sub_self]; simp [binom]
  have hfkp : f (k - p) = binom m (k - p) := by
    change binom m (k - p) * binom p (k - (k - p)) = binom m (k - p)
    have hsub : k - (k - p) = p := by omega
    rw [hsub, binom_self, Nat.mul_one]
  change sumRange f (k + 1) % p = (binom m k + binom m (k - p)) % p
  rw [h1, h2, hlow, Nat.zero_add, hmid, hfk, hfkp]
  rcases hdvd with ⟨q, hq⟩
  rw [hq]
  have hrearr : binom m (k - p) + p * q + binom m k = p * q + (binom m k + binom m (k - p)) := by omega
  rw [hrearr, Nat.mul_add_mod]

/-- Full Lucas's Theorem (base-`p` single-digit step) proved directly on `binom` for every prime `p`. -/
theorem lucas_step (p : Nat) (hp : IsPrime p) :
    ∀ a b r s : Nat, r < p → s < p →
      binom (a * p + r) (b * p + s) % p = (binom a b * binom r s) % p := by
  intro a
  induction a with
  | zero =>
    intro b r s hr hs
    cases b with
    | zero => simp [binom]
    | succ b' =>
      have hlt : 0 * p + r < (b' + 1) * p + s := by
        have hp2 := hp.1
        have : p ≤ (b' + 1) * p := Nat.le_mul_of_pos_left p (by omega)
        omega
      rw [binom_eq_zero_of_lt _ _ hlt]
      simp [binom]
  | succ a ih =>
    intro b r s hr hs
    have hadd : (a + 1) * p + r = (a * p + r) + p := by rw [Nat.add_mul, Nat.one_mul]; omega
    rw [hadd]
    cases b with
    | zero =>
      simp only [Nat.zero_mul, Nat.zero_add]
      rw [binom_add_prime_mod_lt p (a * p + r) s hp hs]
      have hih := ih 0 r s hr hs
      simp only [Nat.zero_mul, Nat.zero_add, binom, Nat.one_mul] at hih ⊢
      exact hih
    | succ b' =>
      have hge : p ≤ (b' + 1) * p + s := by
        have : p ≤ (b' + 1) * p := Nat.le_mul_of_pos_left p (by omega)
        omega
      rw [binom_add_prime_mod_ge p (a * p + r) ((b' + 1) * p + s) hp hge]
      have hsub : (b' + 1) * p + s - p = b' * p + s := by
        rw [Nat.add_mul, Nat.one_mul]; omega
      rw [hsub]
      rw [Nat.add_mod, ih (b' + 1) r s hr hs, ih b' r s hr hs, ← Nat.add_mod]
      have hfact : binom a (b' + 1) * binom r s + binom a b' * binom r s =
          binom (a + 1) (b' + 1) * binom r s := by
        have hpas : binom (a + 1) (b' + 1) = binom a b' + binom a (b' + 1) := rfl
        rw [hpas, Nat.add_mul]; omega
      rw [hfact]

/-- Iterated Lucas's Theorem at any base-`p^D` split for every prime `p`. -/
theorem lucas_pow_split (p : Nat) (hp : IsPrime p) :
    ∀ D qx rx qy ry : Nat, rx < p ^ D → ry < p ^ D →
      binom (qx * p ^ D + rx) (qy * p ^ D + ry) % p = (binom qx qy * binom rx ry) % p := by
  intro D
  induction D with
  | zero =>
    intro qx rx qy ry hrx hry
    have hrx0 : rx = 0 := by simp at hrx; omega
    have hry0 : ry = 0 := by simp at hry; omega
    subst hrx0; subst hry0
    simp [binom]
  | succ D ih =>
    intro qx rx qy ry hrx hry
    have hp_pos : 0 < p := by have := hp.1; omega
    have hrx_div : rx / p < p ^ D := by
      have h : rx < p ^ D * p := by simpa [Nat.pow_succ] using hrx
      exact div_lt_of_lt_mul_c rx (p ^ D) p (by rw [Nat.mul_comm]; exact h)
    have hry_div : ry / p < p ^ D := by
      have h : ry < p ^ D * p := by simpa [Nat.pow_succ] using hry
      exact div_lt_of_lt_mul_c ry (p ^ D) p (by rw [Nat.mul_comm]; exact h)
    have hrx_eq : qx * p ^ (D + 1) + rx = (qx * p ^ D + rx / p) * p + rx % p := by
      rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.add_mul]
      have hdm := Nat.div_add_mod rx p
      rw [Nat.mul_comm p (rx / p)] at hdm
      omega
    have hry_eq : qy * p ^ (D + 1) + ry = (qy * p ^ D + ry / p) * p + ry % p := by
      rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.add_mul]
      have hdm := Nat.div_add_mod ry p
      rw [Nat.mul_comm p (ry / p)] at hdm
      omega
    rw [hrx_eq, hry_eq, lucas_step p hp _ _ _ _ (Nat.mod_lt rx hp_pos) (Nat.mod_lt ry hp_pos)]
    rw [Nat.mul_mod, ih qx (rx / p) qy (ry / p) hrx_div hry_div, ← Nat.mul_mod]
    have hrx_split : rx = (rx / p) * p + rx % p := by
      have hdm := Nat.div_add_mod rx p; rw [Nat.mul_comm p (rx / p)] at hdm; exact hdm.symm
    have hry_split : ry = (ry / p) * p + ry % p := by
      have hdm := Nat.div_add_mod ry p; rw [Nat.mul_comm p (ry / p)] at hdm; exact hdm.symm
    have hlow : binom rx ry % p = (binom (rx / p) (ry / p) * binom (rx % p) (ry % p)) % p := by
      calc binom rx ry % p
          = binom ((rx / p) * p + rx % p) ((ry / p) * p + ry % p) % p := by
              rw [← hrx_split, ← hry_split]
        _ = (binom (rx / p) (ry / p) * binom (rx % p) (ry % p)) % p :=
              lucas_step p hp (rx / p) (ry / p) (rx % p) (ry % p)
                (Nat.mod_lt rx hp_pos) (Nat.mod_lt ry hp_pos)
    rw [Nat.mul_assoc, Nat.mul_mod (binom qx qy), ← hlow, ← Nat.mul_mod]

/-- Three-band base-`p` digit vanishing for arbitrary integer `p >= 2` and `D <= E`. -/
theorem crt_zero_band_digit_isolation (p D E k a qx y : Nat)
    (hp : 2 ≤ p) (ha : a < p ^ D) (hy : y < p ^ E) :
    ((D ≤ k ∧ k < E) → ((a + p ^ E * qx) / p ^ k) % p = 0) ∧
    (E ≤ k → (y / p ^ k) % p = 0) := by
  have hp_pos : 0 < p := by omega
  have hpow_pos : ∀ m, 0 < p ^ m := fun m => Nat.pow_pos hp_pos
  constructor
  · rintro ⟨hDk, hkE⟩
    have hpk_pos : 0 < p ^ k := hpow_pos k
    have ha_lt_pk : a < p ^ k := Nat.lt_of_lt_of_le ha (Nat.pow_le_pow_right hp_pos hDk)
    have hE_split : E = k + (E - k) := by omega
    have hpE : p ^ E = p ^ k * p ^ (E - k) :=
      (congrArg (p ^ ·) hE_split).trans (Nat.pow_add p k (E - k))
    have hdiv : (a + p ^ E * qx) / p ^ k = p ^ (E - k) * qx := by
      rw [hpE, Nat.mul_assoc, Nat.add_mul_div_left _ _ hpk_pos, Nat.div_eq_of_lt ha_lt_pk, Nat.zero_add]
    rw [hdiv]
    have hEk_pos : E - k = (E - k - 1) + 1 := by omega
    have hpEk : p ^ (E - k) = p ^ (E - k - 1) * p :=
      (congrArg (p ^ ·) hEk_pos).trans (Nat.pow_succ p (E - k - 1))
    rw [hpEk, Nat.mul_assoc, Nat.mul_left_comm]
    exact Nat.mul_mod_right p _
  · intro hEk
    have hy_lt : y < p ^ k := Nat.lt_of_lt_of_le hy (Nat.pow_le_pow_right hp_pos hEk)
    rw [Nat.div_eq_of_lt hy_lt]
    exact Nat.zero_mod p

/-- Unconditional CRT Zero-Band Isolation Identity (Theorem 3.1(i)) proved directly on `binom`:
    for EVERY prime `p`, `D <= E`, `a < p^D`, `qx`, and `y < p^E`,
    `binom ((a + p^E * qx) + y) (a + p^E * qx) % p = binom (a + y % p^D) a % p`. -/
theorem pascal_zero_band_isolation_mod_p (p D E a qx y : Nat)
    (hp : IsPrime p) (hDE : D ≤ E) (ha : a < p ^ D) (hy : y < p ^ E) :
    binom ((a + p ^ E * qx) + y) (a + p ^ E * qx) % p =
    binom (a + y % p ^ D) a % p := by
  have hp_pos : 0 < p := by have := hp.1; omega
  have hpD_pos : 0 < p ^ D := Nat.pow_pos hp_pos
  have hE_split : E = D + (E - D) := by omega
  have hpE : p ^ E = p ^ (E - D) * p ^ D := by
    rw [Nat.mul_comm, ← Nat.pow_add, ← hE_split]
  have hy_split : y = (y / p ^ D) * p ^ D + y % p ^ D := by
    have h := Nat.div_add_mod y (p ^ D)
    rw [Nat.mul_comm (p ^ D) (y / p ^ D)] at h
    exact h.symm
  have hyq_lt : y / p ^ D < p ^ (E - D) := by
    rw [hpE] at hy
    exact div_lt_of_lt_mul_c y (p ^ (E - D)) (p ^ D) (by rw [Nat.mul_comm]; exact hy)
  have hy0_lt : y % p ^ D < p ^ D := Nat.mod_lt y hpD_pos
  have hx_eq : a + p ^ E * qx = (qx * p ^ (E - D)) * p ^ D + a := by
    rw [hpE, Nat.mul_comm (p ^ (E - D)) (p ^ D), Nat.mul_assoc,
        Nat.mul_comm (p ^ D) (p ^ (E - D) * qx), Nat.mul_comm (p ^ (E - D)) qx, Nat.add_comm]
  cases Nat.lt_or_ge (a + y % p ^ D) (p ^ D) with
  | inl hcarry =>
    have hxy_eq : (a + p ^ E * qx) + y = (qx * p ^ (E - D) + y / p ^ D) * p ^ D + (a + y % p ^ D) := by
      calc (a + p ^ E * qx) + y
          = ((qx * p ^ (E - D)) * p ^ D + a) + ((y / p ^ D) * p ^ D + y % p ^ D) := by
              rw [hx_eq, ← hy_split]
        _ = (qx * p ^ (E - D)) * p ^ D + (y / p ^ D) * p ^ D + (a + y % p ^ D) := by omega
        _ = (qx * p ^ (E - D) + y / p ^ D) * p ^ D + (a + y % p ^ D) := by rw [← Nat.add_mul]
    rw [hxy_eq, hx_eq, lucas_pow_split p hp D _ _ _ _ hcarry ha]
    have htop : binom (qx * p ^ (E - D) + y / p ^ D) (qx * p ^ (E - D) + 0) % p = 1 % p := by
      rw [lucas_pow_split p hp (E - D) qx (y / p ^ D) qx 0 hyq_lt (Nat.pow_pos hp_pos)]
      rw [binom_self qx, binom, Nat.one_mul]
    rw [Nat.add_zero] at htop
    rw [Nat.mul_mod, htop, ← Nat.mul_mod, Nat.one_mul]
  | inr hcarry =>
    let r := a + y % p ^ D - p ^ D
    have hr_lt_a : r < a := by omega
    have hr_lt_pD : r < p ^ D := by omega
    have hxy_eq : (a + p ^ E * qx) + y =
        (qx * p ^ (E - D) + y / p ^ D + 1) * p ^ D + r := by
      have hexp : (qx * p ^ (E - D) + y / p ^ D + 1) * p ^ D =
          (qx * p ^ (E - D)) * p ^ D + (y / p ^ D) * p ^ D + p ^ D := by
        rw [Nat.add_mul, Nat.add_mul, Nat.one_mul]
      calc (a + p ^ E * qx) + y
          = ((qx * p ^ (E - D)) * p ^ D + a) + ((y / p ^ D) * p ^ D + y % p ^ D) := by
              rw [hx_eq, ← hy_split]
        _ = (qx * p ^ (E - D)) * p ^ D + (y / p ^ D) * p ^ D + p ^ D + r := by omega
        _ = (qx * p ^ (E - D) + y / p ^ D + 1) * p ^ D + r := by rw [← hexp]
    have hrhs_eq : a + y % p ^ D = 1 * p ^ D + r := by omega
    have ha_eq : a = 0 * p ^ D + a := by simp
    have hL : binom ((a + p ^ E * qx) + y) (a + p ^ E * qx) % p = 0 := by
      rw [hxy_eq, hx_eq, lucas_pow_split p hp D _ _ _ _ hr_lt_pD ha]
      rw [binom_eq_zero_of_lt r a hr_lt_a, Nat.mul_zero, Nat.zero_mod]
    have hR : binom (a + y % p ^ D) a % p = 0 := by
      calc binom (a + y % p ^ D) a % p
          = binom (1 * p ^ D + r) (0 * p ^ D + a) % p := by rw [← hrhs_eq, ← ha_eq]
        _ = (binom 1 0 * binom r a) % p := lucas_pow_split p hp D 1 r 0 a hr_lt_pD ha
        _ = 0 := by rw [binom_eq_zero_of_lt r a hr_lt_a, Nat.mul_zero, Nat.zero_mod]
    rw [hL, hR]

/-- Universal prime carry-slot evaluation directly on `binom` for EVERY prime `p`:
    a single 2-digit carry slot `(slotX, slotY)` evaluates `binom (slotX + slotY) slotX % p`
    to `(yDigit + 1) % p` if and only if `rowMatch ∧ colMatch ∧ trig`, and to `1` otherwise. -/
def slotX (p : Nat) (rowMatch trig : Bool) : Nat :=
  (if rowMatch then 1 else 0) + (if trig then p - 1 else 0)

def slotY (p : Nat) (colMatch : Bool) (yDigit : Nat) : Nat :=
  (if colMatch then yDigit else 0) * p

theorem carry_slot_lucas_eval (p yDigit : Nat) (hp : IsPrime p)
    (rowMatch colMatch trig : Bool) :
    binom (slotX p rowMatch trig + slotY p colMatch yDigit) (slotX p rowMatch trig) % p =
    (if rowMatch && colMatch && trig then (yDigit + 1) % p else 1) := by
  have hp2 := hp.1
  cases rowMatch <;> cases colMatch <;> cases trig
  · simp [slotX, slotY, binom, Nat.mod_eq_of_lt (by omega : 1 < p)]
  · simp only [slotX, slotY, Bool.false_eq_true, ↓reduceIte, Nat.zero_add, Nat.zero_mul,
               Nat.add_zero, Bool.false_and]
    rw [binom_self]; exact Nat.mod_eq_of_lt (by omega)
  · simp [slotX, slotY, binom, Nat.mod_eq_of_lt (by omega : 1 < p)]
  · simp only [slotX, slotY, Bool.false_eq_true, ↓reduceIte, Nat.zero_add, Bool.false_and]
    have h1 : p - 1 + yDigit * p = yDigit * p + (p - 1) := Nat.add_comm _ _
    have h2 : p - 1 = 0 * p + (p - 1) := by simp
    calc binom (p - 1 + yDigit * p) (p - 1) % p
        = binom (yDigit * p + (p - 1)) (0 * p + (p - 1)) % p := by rw [h1, ← h2]
      _ = (binom yDigit 0 * binom (p - 1) (p - 1)) % p :=
          lucas_step p hp yDigit 0 (p - 1) (p - 1) (by omega) (by omega)
      _ = 1 := by rw [binom_self, binom, Nat.one_mul]; exact Nat.mod_eq_of_lt (by omega)
  · simp only [slotX, slotY, Bool.false_eq_true, ↓reduceIte, Nat.add_zero, Nat.zero_mul,
               Bool.and_false]
    rw [binom_self]; exact Nat.mod_eq_of_lt (by omega)
  · simp only [slotX, slotY, Bool.false_eq_true, ↓reduceIte, Nat.zero_mul, Nat.add_zero,
               Bool.and_false, Bool.false_and]
    have h1 : 1 + (p - 1) = p := by omega
    rw [h1, binom_self]; exact Nat.mod_eq_of_lt (by omega)
  · simp only [slotX, slotY, Bool.false_eq_true, ↓reduceIte, Nat.add_zero, Bool.and_false]
    have h1 : 1 + yDigit * p = yDigit * p + 1 := Nat.add_comm _ _
    have h2 : (1 : Nat) = 0 * p + 1 := by simp
    calc binom (1 + yDigit * p) 1 % p
        = binom (yDigit * p + 1) (0 * p + 1) % p := by rw [h1, ← h2]
      _ = (binom yDigit 0 * binom 1 1) % p :=
          lucas_step p hp yDigit 0 1 1 (by omega) (by omega)
      _ = 1 := by rw [binom_self, binom, Nat.one_mul]; exact Nat.mod_eq_of_lt (by omega)
  · simp only [slotX, slotY, ↓reduceIte, Bool.and_true]
    have h1 : 1 + (p - 1) = p := by omega
    have h2 : p + yDigit * p = (yDigit + 1) * p + 0 := by rw [Nat.add_mul, Nat.one_mul]; omega
    have h3 : p = 1 * p + 0 := by simp
    calc binom (1 + (p - 1) + yDigit * p) (1 + (p - 1)) % p
        = binom ((yDigit + 1) * p + 0) (1 * p + 0) % p := by rw [h1, h2, ← h3]
      _ = (binom (yDigit + 1) 1 * binom 0 0) % p :=
          lucas_step p hp (yDigit + 1) 1 0 0 (by omega) (by omega)
      _ = (yDigit + 1) % p := by rw [binom_one, binom, Nat.mul_one]

/-! ### General Coprime Chinese Remainder Theorem (2-modulus & arbitrary pairwise-coprime list) -/

private theorem exists_mod_inv_of_coprime :
    ∀ n m : Nat, 1 ≤ n → Nat.gcd m n = 1 → ∃ u, (u * m) % n = 1 % n := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro m hn hcop
    if hn1 : n = 1 then
      subst hn1; exact ⟨0, by simp⟩
    else
      have hn2 : 2 ≤ n := by omega
      let r := m % n
      have hgcd_r : Nat.gcd n r = 1 := by
        have h := Nat.gcd_rec n m
        rw [Nat.gcd_comm] at hcop
        rw [h, Nat.gcd_comm] at hcop
        exact hcop
      have hr_lt : r < n := Nat.mod_lt m (by omega)
      have hr_pos : 0 < r := by
        cases Nat.eq_zero_or_pos r with
        | inl hr0 =>
          rw [hr0, Nat.gcd_zero_right] at hgcd_r
          omega
        | inr hpos => exact hpos
      if hr1 : r = 1 then
        refine ⟨1, ?_⟩
        rw [Nat.one_mul]
        change r = 1 % n
        rw [hr1, Nat.mod_eq_of_lt (by omega)]
      else
        have hr2 : 2 ≤ r := by omega
        rcases ih r hr_lt n (by omega) hgcd_r with ⟨v, hv⟩
        rw [Nat.mod_eq_of_lt (by omega : 1 < r)] at hv
        have hbez : r * ((v * n) / r) + 1 = v * n := by
          have hdm := Nat.div_add_mod (v * n) r
          rw [hv] at hdm
          exact hdm
        generalize (v * n) / r = k at hbez
        let u := n - k % n
        have hk_lt : k % n < n := Nat.mod_lt k (by omega)
        have hkey : v * n + u * r = (r * (k / n) + r) * n + 1 := by
          have hk_eq : k = n * (k / n) + k % n := (Nat.div_add_mod k n).symm
          have hu_add : k % n + u = n := by omega
          calc v * n + u * r
              = r * k + 1 + u * r := by rw [← hbez]
            _ = r * (n * (k / n) + k % n) + u * r + 1 := by
                have h1 : r * k = r * (n * (k / n) + k % n) := congrArg (r * ·) hk_eq
                rw [h1]; omega
            _ = r * (n * (k / n)) + (r * (k % n) + u * r) + 1 := by rw [Nat.mul_add]; omega
            _ = r * (k / n) * n + r * (k % n + u) + 1 := by
                rw [Nat.mul_comm u r, ← Nat.mul_add r (k % n) u]
                rw [Nat.mul_comm n (k / n), Nat.mul_assoc]
            _ = r * (k / n) * n + r * n + 1 := by rw [hu_add]
            _ = (r * (k / n) + r) * n + 1 := by rw [Nat.add_mul]
        have hur : (u * r) % n = 1 % n := by
          have hL : (v * n + u * r) % n = (u * r) % n := by
            rw [Nat.mul_comm v n, Nat.mul_add_mod]
          have hR : ((r * (k / n) + r) * n + 1) % n = 1 % n := by
            rw [Nat.mul_comm _ n, Nat.mul_add_mod]
          rw [← hL, hkey, hR]
        refine ⟨u, ?_⟩
        have hmr : (u * m) % n = (u * r) % n := by
          calc (u * m) % n
              = ((u % n) * (m % n)) % n := Nat.mul_mod u m n
            _ = ((u % n) * (r % n)) % n := by
                have hrr : r % n = r := Nat.mod_eq_of_lt hr_lt
                rw [hrr]
            _ = (u * r) % n := (Nat.mul_mod u r n).symm
        rw [hmr]
        exact hur

/-- Genuine 2-modulus Chinese Remainder Theorem bijection for ALL coprime `m, n >= 1`:
    proves BOTH injectivity (uniqueness mod `m * n`) and constructive surjectivity. -/
theorem crt_bijection_coprime (m n : Nat) (hm : 1 ≤ m) (hn : 1 ≤ n) (hcop : Nat.gcd m n = 1) :
    (∀ x y, x < m * n → y < m * n → x % m = y % m → x % n = y % n → x = y) ∧
    (∀ r1 r2, r1 < m → r2 < n → ∃ x, x < m * n ∧ x % m = r1 ∧ x % n = r2) := by
  constructor
  · intro x y hx hy hxm hxn
    suffices hle : ∀ a b, a ≤ b → b < m * n → a % m = b % m → a % n = b % n → a = b by
      cases Nat.le_total x y with
      | inl h => exact hle x y h hy hxm hxn
      | inr h => exact (hle y x h hx hxm.symm hxn.symm).symm
    intro a b hab hb ham han
    have hdm : m ∣ b - a := by
      have ha : a = m * (a / m) + a % m := (Nat.div_add_mod a m).symm
      have hbq : b = m * (b / m) + b % m := (Nat.div_add_mod b m).symm
      have hdiv : a / m ≤ b / m := Nat.div_le_div_right hab
      refine ⟨b / m - a / m, ?_⟩
      rw [Nat.mul_sub_left_distrib]
      omega
    have hdn : n ∣ b - a := by
      have ha : a = n * (a / n) + a % n := (Nat.div_add_mod a n).symm
      have hbq : b = n * (b / n) + b % n := (Nat.div_add_mod b n).symm
      have hdiv : a / n ≤ b / n := Nat.div_le_div_right hab
      refine ⟨b / n - a / n, ?_⟩
      rw [Nat.mul_sub_left_distrib]
      omega
    rcases hdm with ⟨q, hq⟩
    have hn_q : n ∣ q := by
      rw [hq] at hdn
      have hcop' : Nat.gcd n m = 1 := by rw [Nat.gcd_comm]; exact hcop
      exact euclid_coprime_dvd n m q hcop' hdn
    rcases hn_q with ⟨t, ht⟩
    have hba : b - a = m * n * t := by rw [hq, ht, ← Nat.mul_assoc]
    have hlt : b - a < m * n := by omega
    cases t with
    | zero => rw [Nat.mul_zero] at hba; omega
    | succ t' =>
      have hge : m * n ≤ m * n * (t' + 1) := Nat.le_mul_of_pos_right (m * n) (by omega)
      omega
  · intro r1 r2 hr1 hr2
    rcases exists_mod_inv_of_coprime n m hn hcop with ⟨u, hu⟩
    rcases exists_mod_inv_of_coprime m n hm (by rw [Nat.gcd_comm]; exact hcop) with ⟨v, hv⟩
    let raw := r1 * (v * n) + r2 * (u * m)
    let x := raw % (m * n)
    have hmn_pos : 0 < m * n := Nat.mul_pos (by omega) (by omega)
    refine ⟨x, Nat.mod_lt raw hmn_pos, ?_, ?_⟩
    · have hmod_m : x % m = raw % m := Nat.mod_mod_of_dvd raw (Nat.dvd_mul_right m n)
      rw [hmod_m]
      have h1 : (r2 * (u * m)) % m = 0 := by
        rw [← Nat.mul_assoc, Nat.mul_mod_left]
      rw [Nat.add_mod, h1, Nat.add_zero, Nat.mod_mod]
      rw [Nat.mul_mod, hv, ← Nat.mul_mod, Nat.mul_one, Nat.mod_eq_of_lt hr1]
    · have hmod_n : x % n = raw % n := Nat.mod_mod_of_dvd raw (Nat.dvd_mul_left n m)
      rw [hmod_n]
      have h1 : (r1 * (v * n)) % n = 0 := by
        rw [← Nat.mul_assoc, Nat.mul_mod_left]
      rw [Nat.add_mod, h1, Nat.zero_add, Nat.mod_mod]
      rw [Nat.mul_mod, hu, ← Nat.mul_mod, Nat.mul_one, Nat.mod_eq_of_lt hr2]

def listProd : List Nat → Nat
  | [] => 1
  | m :: ms => m * listProd ms

def PairwiseCoprime : List Nat → Prop
  | [] => True
  | m :: ms => (∀ n ∈ ms, Nat.gcd m n = 1) ∧ PairwiseCoprime ms

private theorem coprime_mul_right (a b c : Nat)
    (hab : Nat.gcd a b = 1) (hac : Nat.gcd a c = 1) : Nat.gcd a (b * c) = 1 := by
  let g := Nat.gcd a (b * c)
  have hga : g ∣ a := Nat.gcd_dvd_left a (b * c)
  have hgbc : g ∣ b * c := Nat.gcd_dvd_right a (b * c)
  have hcop_gb : Nat.gcd g b = 1 := by
    have h1 : Nat.gcd g b ∣ a := Nat.dvd_trans (Nat.gcd_dvd_left g b) hga
    have h2 : Nat.gcd g b ∣ b := Nat.gcd_dvd_right g b
    have h3 : Nat.gcd g b ∣ Nat.gcd a b := Nat.dvd_gcd h1 h2
    rw [hab] at h3
    exact Nat.dvd_one.mp h3
  have hgc : g ∣ c := euclid_coprime_dvd g b c hcop_gb hgbc
  have hgac : g ∣ Nat.gcd a c := Nat.dvd_gcd hga hgc
  rw [hac] at hgac
  exact Nat.dvd_one.mp hgac

private theorem coprime_listProd (m : Nat) (ms : List Nat)
    (h : ∀ n ∈ ms, Nat.gcd m n = 1) : Nat.gcd m (listProd ms) = 1 := by
  induction ms with
  | nil => exact Nat.gcd_one_right m
  | cons a tl ih =>
    simp only [listProd]
    exact coprime_mul_right m a (listProd tl)
      (h a (List.Mem.head tl))
      (ih (fun n hn => h n (List.Mem.tail a hn)))

private theorem listProd_pos (ms : List Nat) (h : ∀ m ∈ ms, 1 ≤ m) : 1 ≤ listProd ms := by
  induction ms with
  | nil => exact Nat.le_refl 1
  | cons a tl ih =>
    simp only [listProd]
    exact Nat.mul_pos (h a (List.Mem.head tl)) (ih (fun n hn => h n (List.Mem.tail a hn)))

private theorem dvd_listProd (x : Nat) (xs : List Nat) (h : x ∈ xs) : x ∣ listProd xs := by
  induction xs with
  | nil => nomatch h
  | cons a tl ih =>
    simp only [listProd]
    cases h with
    | head _ => exact Nat.dvd_mul_right x (listProd tl)
    | tail _ htl => exact dvd_mul_left_of_dvd x a (listProd tl) (ih htl)

/-- General arbitrary-length pairwise-coprime CRT existence and uniqueness over `List (Nat × Nat)`:
    formalizes multi-prime assembly for arbitrary squarefree `M = p_1 ... p_s`. -/
theorem crt_list_exists_unique :
    ∀ (sys : List (Nat × Nat)),
      (∀ p ∈ sys, 1 ≤ p.2) →
      PairwiseCoprime (sys.map Prod.snd) →
      ∃ x, x < listProd (sys.map Prod.snd) ∧
        (∀ p ∈ sys, x % p.2 = p.1 % p.2) ∧
        (∀ y, y < listProd (sys.map Prod.snd) → (∀ p ∈ sys, y % p.2 = p.1 % p.2) → y = x)
  | [], _, _ =>
    Exists.intro 0 (And.intro Nat.zero_lt_one (And.intro (fun _ h => nomatch h) (fun y hy _ => by change y < 1 at hy; omega)))
  | (r, m) :: rest, hpos, hpc => by
    have hm : 1 ≤ m := hpos (r, m) (List.Mem.head rest)
    have hpos_rest : ∀ p ∈ rest, 1 ≤ p.2 := fun p hp => hpos p (List.Mem.tail (r, m) hp)
    have hpc_head : ∀ n ∈ rest.map Prod.snd, Nat.gcd m n = 1 := hpc.1
    have hpc_rest : PairwiseCoprime (rest.map Prod.snd) := hpc.2
    rcases crt_list_exists_unique rest hpos_rest hpc_rest with ⟨x_rest, hx_lt, hx_sat, hx_uniq⟩
    let M_rest := listProd (rest.map Prod.snd)
    have hM_pos : 1 ≤ M_rest := listProd_pos (rest.map Prod.snd) (by
      intro n hn
      rcases List.mem_map.mp hn with ⟨p, hp, rfl⟩
      exact hpos_rest p hp)
    have hcop : Nat.gcd m M_rest = 1 := coprime_listProd m (rest.map Prod.snd) hpc_head
    have hcrt := crt_bijection_coprime m M_rest hm hM_pos hcop
    rcases hcrt.2 (r % m) x_rest (Nat.mod_lt r (by omega)) hx_lt with ⟨x, hx_bound, hxm, hxM⟩
    refine ⟨x, hx_bound, ?_, ?_⟩
    · intro p hp
      cases hp with
      | head _ => exact hxm
      | tail _ hp' =>
        have hdvd : p.2 ∣ M_rest := dvd_listProd p.2 (rest.map Prod.snd) (List.mem_map.mpr ⟨p, hp', rfl⟩)
        rw [← Nat.mod_mod_of_dvd x hdvd, hxM]
        exact hx_sat p hp'
    · intro y hy_bound hy_sat
      have hym : y % m = x % m := by
        rw [hxm]; exact hy_sat (r, m) (List.Mem.head rest)
      have hyM : y % M_rest = x % M_rest := by
        rw [hxM]
        apply hx_uniq (y % M_rest) (Nat.mod_lt y (by omega))
        intro p hp'
        have hdvd : p.2 ∣ M_rest := dvd_listProd p.2 (rest.map Prod.snd) (List.mem_map.mpr ⟨p, hp', rfl⟩)
        rw [Nat.mod_mod_of_dvd y hdvd]
        exact hy_sat p (List.Mem.tail (r, m) hp')
      exact hcrt.1 y x hy_bound hx_bound hym hyM

def lucasCarryFactor (p carry yDigit : Nat) : Nat :=
  if carry == 0 then 1
  else if yDigit + 1 < p then yDigit + 1
  else 0

def remNat (p : Nat) : Nat → Nat → Nat
  | 0, x => x
  | fuel + 1, x => if x < p then x else remNat p fuel (x - p)

def lucasProdMod (p : Nat) : List (Nat × Nat) → Nat
  | [] => 1
  | (c, y) :: rest =>
    let f := lucasCarryFactor p c y
    let r := lucasProdMod p rest
    remNat p (f * r + 1) (f * r)

def explicitCarrySlots (p b : Nat) : Nat → List (Nat × Nat)
  | 0 => []
  | k + 1 =>
    let yDigit := k + 1
    let trig :=
      if b == 0 then (if yDigit + 1 == p then 1 else 0)
      else if b == 1 then 0
      else (if yDigit + 1 == b then 1 else 0)
    (trig, yDigit) :: explicitCarrySlots p b k

def checkExplicitGadgetForPrime (p : Nat) : Bool :=
  let rec loop : Nat → Bool
    | 0 => true
    | b + 1 => (lucasProdMod p (explicitCarrySlots p b (p - 1)) == b) && loop b
  loop p

def checkPrimRootTable (p : Nat) (yDigits : List Nat) (encodings : List (Nat × List Nat)) : Bool :=
  let rec loop : List (Nat × List Nat) → Bool
    | [] => true
    | (b, carries) :: rest => (lucasProdMod p (List.zip carries yDigits) == b) && loop rest
  loop encodings

def checkPascalModPGadgets : Bool :=
  checkExplicitGadgetForPrime 2 &&
  checkExplicitGadgetForPrime 3 &&
  checkExplicitGadgetForPrime 5 &&
  checkExplicitGadgetForPrime 7 &&
  checkExplicitGadgetForPrime 11 &&
  checkExplicitGadgetForPrime 13 &&
  checkPrimRootTable 5 [1, 3, 4]
    [(0, [0,0,1]), (1, [0,0,0]), (2, [1,0,0]), (3, [1,1,0]), (4, [0,1,0])] &&
  checkPrimRootTable 7 [2, 1, 3, 6]
    [(0, [0,0,0,1]), (1, [0,0,0,0]), (2, [0,1,0,0]), (3, [1,0,0,0]),
     (4, [0,0,1,0]), (5, [1,0,1,0]), (6, [1,1,0,0])] &&
  checkPrimRootTable 11 [1, 3, 4, 2, 10]
    [(0, [0,0,0,0,1]), (1, [0,0,0,0,0]), (2, [1,0,0,0,0]), (3, [0,0,0,1,0]),
     (4, [0,1,0,0,0]), (5, [0,0,1,0,0]), (6, [1,0,0,1,0]), (7, [1,1,1,0,0]),
     (8, [1,1,0,0,0]), (9, [0,1,1,0,0]), (10, [1,0,1,0,0])]

theorem pascal_mod_p_gadgets_cert :
    checkPascalModPGadgets = true := rfl

def checkPascalMod6CRTZeroBand : Bool :=
  let rec checkRes : Nat → Bool
    | 0 => true
    | b + 1 =>
      let r2 := remNat 2 (b + 1) b
      let r3 := remNat 3 (b + 1) b
      let g2 := lucasProdMod 2 (explicitCarrySlots 2 r2 1)
      let g3 := lucasProdMod 3 (explicitCarrySlots 3 r3 2)
      let rec6 := remNat 6 (3 * g2 + 4 * g3 + 1) (3 * g2 + 4 * g3)
      (g2 == r2) && (g3 == r3) && (rec6 == b) && checkRes b
  checkRes 6 &&
  (2 ^ 8 * 3 ^ 16 < 2 ^ 34) &&
  (2 ^ 8 * 3 ^ 16 < 3 ^ 22)

theorem pascal_mod_6_crt_zero_band_bijection_cert :
    checkPascalMod6CRTZeroBand = true := rfl

/-! ## Section 3: Mixed Rotation Phase Transitions & Resonant Sub-Saturation (Paper Section 4) -/

theorem mixed_rotation_subcritical_identity
    (m r : Nat) (hm : 1 ≤ m) (hr : 1 ≤ r) :
    2 * m * r - (r - 1) = (2 * m - 1) * r + 1 := by
  have h1 : (2 * m - 1) * r + r = 2 * m * r := by
    calc (2 * m - 1) * r + r
        = (2 * m - 1) * r + 1 * r := by rw [Nat.one_mul]
      _ = (2 * m - 1 + 1) * r := (Nat.add_mul (2 * m - 1) 1 r).symm
      _ = (2 * m) * r := by rw [Nat.sub_add_cancel (by omega)]
  omega

theorem mixed_rotation_strict_drop
    (m r c : Nat) (hm : 1 ≤ m) (hr : 2 ≤ r) (hc : r ≤ c) :
    2 * m * r - (c - 1) ≤ (2 * m - 1) * r + 1 ∧ (2 * m - 1) * r + 1 < 2 * m * r := by
  have hid := mixed_rotation_subcritical_identity m r hm (by omega)
  have hsub_le : 2 * m * r - (c - 1) ≤ 2 * m * r - (r - 1) :=
    Nat.sub_le_sub_left (by omega : r - 1 ≤ c - 1) (2 * m * r)
  have hle : 2 * m * r - (c - 1) ≤ (2 * m - 1) * r + 1 := by rw [← hid]; exact hsub_le
  have hge_r : r ≤ 2 * m * r := by
    have hmul : 1 * r ≤ (2 * m) * r := Nat.mul_le_mul_right r (by omega)
    simpa [Nat.one_mul] using hmul
  have hlt : 2 * m * r - (r - 1) < 2 * m * r := by omega
  rw [hid] at hlt
  exact ⟨hle, hlt⟩

private theorem add_mod_sub_of_ge (a b q : Nat) (ha : a < q) (hb : b < q) (hge : q ≤ a + b) :
    (a + b) % q = a + b - q := by
  have heq : a + b = q + (a + b - q) := by omega
  calc (a + b) % q
      = (q + (a + b - q)) % q := by rw [← heq]
    _ = (a + b - q) % q := Nat.add_mod_left q (a + b - q)
    _ = a + b - q := Nat.mod_eq_of_lt (by omega)

/-- Resonant cut-point collapse mod `q` (Theorem 4.1(ii)):
    for every `q >= 1` and `c`, shifting by `c mod q` is a bijection on `{0, ..., q - 1}`,
    so `{c - j mod q : j < q}` coincides with `{-j mod q : j < q}` (collapsing `2q` cut-points to `q`). -/
theorem resonant_cutpoint_collapse_mod_q (q c : Nat) (hq : 1 ≤ q) :
    (∀ x y, x < q → y < q → (x + c) % q = (y + c) % q → x = y) ∧
    (∀ y, y < q → ∃ x, x < q ∧ (x + c) % q = y) := by
  constructor
  · intro x y hx hy heq
    let r := c % q
    have hr : r < q := Nat.mod_lt c (by omega)
    have hx' : (x + r) % q = (y + r) % q := by
      have h1 : (x + c) % q = (x + r) % q := by rw [Nat.add_mod, Nat.add_mod x r, Nat.mod_mod]
      have h2 : (y + c) % q = (y + r) % q := by rw [Nat.add_mod, Nat.add_mod y r, Nat.mod_mod]
      omega
    cases Nat.lt_or_ge (x + r) q with
    | inl h1 =>
      cases Nat.lt_or_ge (y + r) q with
      | inl h2 => rw [Nat.mod_eq_of_lt h1, Nat.mod_eq_of_lt h2] at hx'; omega
      | inr h2 => rw [Nat.mod_eq_of_lt h1, add_mod_sub_of_ge y r q hy hr h2] at hx'; omega
    | inr h1 =>
      cases Nat.lt_or_ge (y + r) q with
      | inl h2 => rw [add_mod_sub_of_ge x r q hx hr h1, Nat.mod_eq_of_lt h2] at hx'; omega
      | inr h2 => rw [add_mod_sub_of_ge x r q hx hr h1, add_mod_sub_of_ge y r q hy hr h2] at hx'; omega
  · intro y hy
    let r := c % q
    have hr : r < q := Nat.mod_lt c (by omega)
    let x := (y + (q - r)) % q
    refine ⟨x, Nat.mod_lt _ (by omega), ?_⟩
    rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
    have hc_eq : (y + (q - r) + c) % q = (y + (q - r) + r) % q := by
      rw [Nat.add_mod, Nat.add_mod (y + (q - r)) r, Nat.mod_mod]
    rw [hc_eq]
    have hsum : y + (q - r) + r = q + y := by omega
    rw [hsum, Nat.add_mod_left, Nat.mod_eq_of_lt hy]

/-- Universal Resonant Endpoint Collapse (Theorem 4.1(iii), first bullet):
    For ALL `q >= 2` and ALL duplicate-free `U : List Nat` with elements `< q`,
    every cyclic shift at `c = 1` yields either one of `U.length` pairwise distinct
    weight-1 vectors or `0^U`, and `c = q - 1` produces the exact same equivalence classes. -/
def resVecC1 (q k : Nat) (U : List Nat) : List Bool :=
  U.map (fun u => (k + u) % q == 0)

def resVecCm1 (q k : Nat) (U : List Nat) : List Bool :=
  U.map (fun u => decide ((k + u) % q < q - 1))

private theorem mod_eq_zero_iff_eq (q k u : Nat) (hk : k < q) (hu : u < q) :
    (k + u) % q = 0 ↔ k = (q - u) % q := by
  constructor
  · intro h
    if hu0 : u = 0 then
      subst hu0
      rw [Nat.add_zero, Nat.mod_eq_of_lt hk] at h
      rw [Nat.sub_zero, Nat.mod_self]; exact h
    else
      cases Nat.lt_or_ge (k + u) q with
      | inl hltq =>
        rw [Nat.mod_eq_of_lt hltq] at h; omega
      | inr hge =>
        rw [add_mod_sub_of_ge k u q hk hu hge] at h
        rw [Nat.mod_eq_of_lt (by omega : q - u < q)]
        omega
  · intro h
    rw [h]
    if hu0 : u = 0 then
      subst hu0; simp
    else
      rw [Nat.mod_eq_of_lt (by omega : q - u < q)]
      have hsum : q - u + u = q := by omega
      rw [hsum, Nat.mod_self]

private theorem neg_mod_inj (q u1 u2 : Nat) (hu1 : u1 < q) (hu2 : u2 < q)
    (heq : (q - u1) % q = (q - u2) % q) : u1 = u2 := by
  if h10 : u1 = 0 then
    if h20 : u2 = 0 then omega
    else
      rw [h10, Nat.sub_zero, Nat.mod_self, Nat.mod_eq_of_lt (by omega)] at heq; omega
  else
    if h20 : u2 = 0 then
      rw [h20, Nat.sub_zero, Nat.mod_self, Nat.mod_eq_of_lt (by omega)] at heq; omega
    else
      rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at heq; omega

private theorem list_map_eq_at {α β : Type} (f g : α → β) (xs : List α)
    (h : xs.map f = xs.map g) : ∀ x ∈ xs, f x = g x := by
  induction xs with
  | nil => intro _ hx; nomatch hx
  | cons a tl ih =>
    simp only [List.map, List.cons.injEq] at h
    intro x hx
    cases hx with
    | head _ => exact h.1
    | tail _ htl => exact ih h.2 x htl

theorem resonant_endpoint_collapse_exact (q : Nat) (U : List Nat)
    (hq : 2 ≤ q) (hU : ∀ u ∈ U, u < q) :
    (∀ k, k < q →
      (∃ u ∈ U, resVecC1 q k U = U.map (fun v => v == u)) ∨
      resVecC1 q k U = U.map (fun _ => false)) ∧
    (∀ u1 ∈ U, ∀ u2 ∈ U, u1 ≠ u2 →
      resVecC1 q ((q - u1) % q) U ≠ resVecC1 q ((q - u2) % q) U) ∧
    (∀ u ∈ U, resVecC1 q ((q - u) % q) U ≠ U.map (fun _ => false)) ∧
    (∀ k1 k2, k1 < q → k2 < q →
      (resVecCm1 q k1 U = resVecCm1 q k2 U ↔
       resVecC1 q ((k1 + 1) % q) U = resVecC1 q ((k2 + 1) % q) U)) ∧
    (2 ≤ U.length → U.length + 2 ≤ q → min (U.length + 1) q < min (2 * U.length) q) := by
  refine ⟨?_, ?_, ?_, ?_, fun _ _ => by omega⟩
  · intro k hk
    -- Constructive decision: check whether `(q - k) % q ∈ U` via `List.any`!
    let target := (q - k) % q
    have htarget_lt : target < q := Nat.mod_lt _ (by omega)
    have htarget_eq : (q - target) % q = k := by
      if hk0 : k = 0 then
        have ht0 : target = 0 := by
          change (q - k) % q = 0; rw [hk0, Nat.sub_zero, Nat.mod_self]
        rw [ht0, hk0, Nat.sub_zero, Nat.mod_self]
      else
        have ht_val : target = q - k := by
          change (q - k) % q = q - k; exact Nat.mod_eq_of_lt (by omega)
        rw [ht_val]
        have hsub : q - (q - k) = k := by omega
        rw [hsub, Nat.mod_eq_of_lt hk]
    cases hmem : U.any (fun u => u == target) with
    | true =>
      have hex : ∃ u ∈ U, u = target := by
        rcases List.any_eq_true.mp hmem with ⟨u, huU, hbeq⟩
        exact ⟨u, huU, natBeq_eq_true u target hbeq⟩
      rcases hex with ⟨u, huU, hut⟩
      left
      refine ⟨u, huU, ?_⟩
      unfold resVecC1
      apply List.map_congr_left
      intro v hvU
      cases Nat.decEq v u with
      | isTrue hvu =>
        subst hvu
        have h0 : (k + v) % q = 0 := (mod_eq_zero_iff_eq q k v hk (hU v hvU)).mpr (by rw [hut, htarget_eq])
        rw [natBeq_of_eq h0, natBeq_refl]
      | isFalse hvu =>
        have hne : (k + v) % q ≠ 0 := by
          intro h0
          have hkv := (mod_eq_zero_iff_eq q k v hk (hU v hvU)).mp h0
          have heq_m : (q - u) % q = (q - v) % q := by rw [hut, htarget_eq, hkv]
          exact hvu (neg_mod_inj q u v (hU u huU) (hU v hvU) heq_m).symm
        have hbf1 : ((k + v) % q == 0) = false := natBeq_eq_false_of_ne _ _ hne
        have hbf2 : (v == u) = false := natBeq_eq_false_of_ne _ _ hvu
        rw [hbf1, hbf2]
    | false =>
      right
      unfold resVecC1
      apply List.map_congr_left
      intro v hvU
      have hne : (k + v) % q ≠ 0 := by
        intro h0
        have hkv := (mod_eq_zero_iff_eq q k v hk (hU v hvU)).mp h0
        have hvt : v = target := neg_mod_inj q v target (hU v hvU) htarget_lt (by rw [htarget_eq, ← hkv])
        have hany : U.any (fun u => u == target) = true :=
          List.any_eq_true.mpr ⟨v, hvU, natBeq_of_eq hvt⟩
        rw [hmem] at hany
        exact Bool.noConfusion hany
      exact natBeq_eq_false_of_ne _ _ hne
  · intro u1 hu1 u2 hu2 hne heq
    have h1 := list_map_eq_at _ _ U heq u1 hu1
    have hlt1 : (q - u1) % q < q := Nat.mod_lt _ (by omega)
    have hlt2 : (q - u2) % q < q := Nat.mod_lt _ (by omega)
    have htrue : ((q - u1) % q + u1) % q = 0 :=
      (mod_eq_zero_iff_eq q ((q - u1) % q) u1 hlt1 (hU u1 hu1)).mpr rfl
    have hfalse : ((q - u2) % q + u1) % q ≠ 0 := by
      intro h0
      have h := (mod_eq_zero_iff_eq q ((q - u2) % q) u1 hlt2 (hU u1 hu1)).mp h0
      exact hne (neg_mod_inj q u1 u2 (hU u1 hu1) (hU u2 hu2) h.symm)
    rw [natBeq_of_eq htrue, natBeq_eq_false_of_ne _ _ hfalse] at h1
    exact Bool.noConfusion h1
  · intro u hu heq
    have h1 := list_map_eq_at _ _ U heq u hu
    have hlt : (q - u) % q < q := Nat.mod_lt _ (by omega)
    have htrue : ((q - u) % q + u) % q = 0 :=
      (mod_eq_zero_iff_eq q ((q - u) % q) u hlt (hU u hu)).mpr rfl
    rw [natBeq_of_eq htrue] at h1
    exact Bool.noConfusion h1
  · intro k1 k2 hk1 hk2
    have hdrop : ∀ a b, (a % q + b) % q = (a + b) % q := fun a b => by
      rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
    have hbit : ∀ k u, decide ((k + u) % q < q - 1) = !(((k + 1) % q + u) % q == 0) := by
      intro k u
      have hmod_eq : ((k + 1) % q + u) % q = ((k + u) % q + 1) % q := by
        rw [hdrop, show k + 1 + u = k + u + 1 by omega, ← hdrop]
      rw [hmod_eq]
      have hlt : (k + u) % q < q := Nat.mod_lt _ (by omega)
      cases Nat.decEq ((k + u) % q) (q - 1) with
      | isTrue hlast =>
        have hsum : (k + u) % q + 1 = q := by omega
        rw [hsum, Nat.mod_self]
        have hnot : ¬ ((k + u) % q < q - 1) := by omega
        rw [decide_eq_false hnot, natBeq_refl]
        rfl
      | isFalse hlast =>
        have hlt2 : (k + u) % q < q - 1 := by omega
        have hlt3 : (k + u) % q + 1 < q := by omega
        rw [Nat.mod_eq_of_lt hlt3, decide_eq_true hlt2, natBeq_eq_false_of_ne _ _ (by omega)]
        rfl
    have hmap_eq : ∀ (f g : Nat → Bool) (xs : List Nat),
        (xs.map (fun x => !f x) = xs.map (fun x => !g x)) ↔ (xs.map f = xs.map g) := by
      intro f g xs
      induction xs with
      | nil => simp
      | cons a tl ih =>
        simp only [List.map, List.cons.injEq]
        constructor
        · rintro ⟨h1, h2⟩
          refine ⟨?_, ih.mp h2⟩
          cases hfa : f a <;> cases hga : g a <;> rw [hfa, hga] at h1 <;> first | rfl | exact Bool.noConfusion h1
        · rintro ⟨h1, h2⟩
          exact ⟨by rw [h1], ih.mpr h2⟩
    unfold resVecCm1 resVecC1
    have h1 : U.map (fun u => decide ((k1 + u) % q < q - 1)) =
        U.map (fun u => !(((k1 + 1) % q + u) % q == 0)) :=
      List.map_congr_left (fun u _ => hbit k1 u)
    have h2 : U.map (fun u => decide ((k2 + u) % q < q - 1)) =
        U.map (fun u => !(((k2 + 1) % q + u) % q == 0)) :=
      List.map_congr_left (fun u _ => hbit k2 u)
    rw [h1, h2]
    exact hmap_eq _ _ U

def resonantPatMask (q c k : Nat) : List Nat → Nat
  | [] => 0
  | u :: us =>
    let rest := resonantPatMask q c k us
    let pos := remNat q (k + u + 1) (k + u)
    if pos < c then 2 * rest + 1 else 2 * rest

def countResonantPats (q c : Nat) (U : List Nat) : Nat :=
  let rec loop : Nat → List Nat → List Nat
    | 0, acc => acc
    | k + 1, acc => loop k (insertUniqueMask (resonantPatMask q c k U) acc)
  (loop q []).length

def checkResonantSubsaturation : Bool :=
  let rec loopU2 (u0 u1 : Nat) : Nat → Bool
    | 0 => true
    | u2 + 1 =>
      let ok := if u1 < u2 then countResonantPats 7 2 [u0, u1, u2] ≤ 5 else true
      ok && loopU2 u0 u1 u2
  let rec loopU1 (u0 : Nat) : Nat → Bool
    | 0 => true
    | u1 + 1 =>
      let ok := if u0 < u1 then loopU2 u0 u1 7 else true
      ok && loopU1 u0 u1
  let rec loopU0 : Nat → Bool
    | 0 => true
    | u0 + 1 => loopU1 u0 7 && loopU0 u0
  let rec loop5B (u0 : Nat) : Nat → Bool
    | 0 => true
    | u1 + 1 =>
      let ok := if u0 < u1 then countResonantPats 5 1 [u0, u1] ≤ 3 else true
      ok && loop5B u0 u1
  let rec loop5A : Nat → Bool
    | 0 => true
    | u0 + 1 => loop5B u0 5 && loop5A u0
  loopU0 7 && (countResonantPats 7 2 [0, 1, 4] == 5) &&
  loop5A 5 && (countResonantPats 5 1 [0, 1] == 3)

theorem resonant_subsaturation_q7_c2_n3_cert :
    checkResonantSubsaturation = true := rfl

/-! ## Section 4: First-Principles KST Theorem, DSS Recurrence, and Zarankiewicz Audit (Paper Section 5) -/

theorem dss_extension_ineq (t d : Nat) (hd : 1 ≤ d) :
    t ≤ (d - 1) + binom t d := by
  induction t with
  | zero => omega
  | succ t' ih =>
    cases Nat.lt_or_ge (t' + 1) d with
    | inl _ => omega
    | inr _ =>
      cases Nat.lt_or_ge t' d with
      | inl _ =>
        have heq : t' + 1 = d := by omega
        rw [heq, binom_self d]; omega
      | inr _ =>
        have hstep : binom (t' + 1) d = binom t' (d - 1) + binom t' d := by
          cases d with
          | zero => omega
          | succ _ => rfl
        have hpos : 1 ≤ binom t' (d - 1) := binom_pos_of_le t' (d - 1) (by omega)
        rw [hstep]; omega

def dssTerm (M j b d1 : Nat) : Nat :=
  if j ≤ M then binom M j * (b ^ j) * (d1 ^ (M - j)) else 0

def dssSum (M b d1 : Nat) : Nat → Nat
  | 0 => dssTerm M 0 b d1
  | v + 1 => dssSum M b d1 v + dssTerm M (v + 1) b d1

private theorem dssTerm_step (M j b d1 : Nat) :
    dssTerm (M + 1) (j + 1) b d1 =
    d1 * dssTerm M (j + 1) b d1 + b * dssTerm M j b d1 := by
  unfold dssTerm
  cases Nat.lt_or_ge M j with
  | inl _ =>
    have h1 : ¬ (j + 1 ≤ M + 1) := by omega
    have h2 : ¬ (j + 1 ≤ M) := by omega
    have h3 : ¬ (j ≤ M) := by omega
    simp [h1, h2, h3]
  | inr hle =>
    have h1 : j + 1 ≤ M + 1 := by omega
    cases Nat.lt_or_ge j M with
    | inl _ =>
      have h2 : j + 1 ≤ M := by omega
      have hsub1 : M + 1 - (j + 1) = M - j := by omega
      have hsub2 : M - j = (M - (j + 1)) + 1 := by omega
      simp only [h1, h2, hle, ↓reduceIte, binom, hsub1]
      have hpow_d1 : d1 ^ (M - j) = d1 * d1 ^ (M - (j + 1)) := by
        rw [hsub2, Nat.pow_succ, Nat.mul_comm]
      have hpow_b : b ^ (j + 1) = b * b ^ j := by rw [Nat.pow_succ, Nat.mul_comm]
      calc (binom M j + binom M (j + 1)) * b ^ (j + 1) * d1 ^ (M - j)
          = binom M j * b ^ (j + 1) * d1 ^ (M - j) +
            binom M (j + 1) * b ^ (j + 1) * d1 ^ (M - j) := by rw [Nat.add_mul, Nat.add_mul]
        _ = binom M (j + 1) * b ^ (j + 1) * (d1 * d1 ^ (M - (j + 1))) +
            binom M j * (b * b ^ j) * d1 ^ (M - j) := by rw [hpow_d1, hpow_b, Nat.add_comm]
        _ = d1 * (binom M (j + 1) * b ^ (j + 1) * d1 ^ (M - (j + 1))) +
            b * (binom M j * b ^ j * d1 ^ (M - j)) := by
              have ha : binom M (j + 1) * b ^ (j + 1) * (d1 * d1 ^ (M - (j + 1))) =
                        d1 * (binom M (j + 1) * b ^ (j + 1) * d1 ^ (M - (j + 1))) := by
                rw [← Nat.mul_assoc, Nat.mul_comm (binom M (j + 1) * b ^ (j + 1)) d1, Nat.mul_assoc]
              have hb : binom M j * (b * b ^ j) * d1 ^ (M - j) =
                        b * (binom M j * b ^ j * d1 ^ (M - j)) := by
                rw [← Nat.mul_assoc, Nat.mul_comm (binom M j) b, Nat.mul_assoc, Nat.mul_assoc,
                    ← Nat.mul_assoc (binom M j) (b ^ j)]
              rw [ha, hb]
    | inr _ =>
      have heq : j = M := by omega
      have h2 : ¬ (j + 1 ≤ M) := by omega
      subst heq
      simp only [h1, h2, Nat.le_refl, ↓reduceIte, binom]
      have hzero : binom j (j + 1) = 0 := binom_eq_zero_of_lt j (j + 1) (by omega)
      have hsub1 : j + 1 - (j + 1) = 0 := by omega
      have hsub2 : j - j = 0 := by omega
      rw [hzero, Nat.add_zero, hsub1, hsub2, Nat.pow_zero, Nat.mul_one, Nat.mul_one,
          Nat.mul_zero, Nat.zero_add, Nat.pow_succ]
      rw [Nat.mul_comm (b ^ j) b, ← Nat.mul_assoc, Nat.mul_comm (binom j j) b, Nat.mul_assoc]

theorem dss_pascal_recurrence (M v b d1 : Nat) :
    dssSum (M + 1) b d1 (v + 1) =
    d1 * dssSum M b d1 (v + 1) + b * dssSum M b d1 v := by
  induction v with
  | zero =>
    simp only [dssSum]
    have h0 : dssTerm (M + 1) 0 b d1 = d1 * dssTerm M 0 b d1 := by
      unfold dssTerm; simp [binom, Nat.pow_succ, Nat.mul_comm]
    have h1 := dssTerm_step M 0 b d1
    rw [h0, h1, Nat.mul_add]; omega
  | succ v' ih =>
    change dssSum (M + 1) b d1 (v' + 1) + dssTerm (M + 1) (v' + 1 + 1) b d1 =
           d1 * (dssSum M b d1 (v' + 1) + dssTerm M (v' + 1 + 1) b d1) +
           b * (dssSum M b d1 v' + dssTerm M (v' + 1) b d1)
    rw [ih, dssTerm_step M (v' + 1) b d1, Nat.mul_add, Nat.mul_add]; omega

/-! ### Genuine Bipartite Adjacency Matrix KST Theorem (First Principles) -/

def rowDeg (n : Nat) (row : Nat → Bool) : Nat :=
  sumRange (fun j => if row j then 1 else 0) n

def edgeCount (m n : Nat) (A : Nat → Nat → Bool) : Nat :=
  sumRange (fun i => rowDeg n (A i)) m

def colCommonDeg (m : Nat) (A : Nat → Nat → Bool) (j1 j2 : Nat) : Nat :=
  sumRange (fun i => if A i j1 && A i j2 then 1 else 0) m

def pairSum (n : Nat) (g : Nat → Nat → Nat) : Nat :=
  sumRange (fun j2 => sumRange (fun j1 => g j1 j2) j2) n

private theorem row_cherries_eq_pairSum (row : Nat → Bool) :
    ∀ n, binom (rowDeg n row) 2 =
         pairSum n (fun j1 j2 => if row j1 && row j2 then 1 else 0) := by
  intro n
  induction n with
  | zero => simp [rowDeg, pairSum, sumRange, binom]
  | succ n ih =>
    simp only [rowDeg, pairSum, sumRange] at ih ⊢
    cases hr : row n
    · simp only [Bool.and_false, Bool.false_eq_true, ↓reduceIte, Nat.add_zero]
      have hz : sumRange (fun _ => 0) n = 0 := sumRange_zero_all _ n (fun _ _ => rfl)
      rw [hz, Nat.add_zero]
      exact ih
    · simp only [Bool.and_true, ↓reduceIte]
      have hpas : binom (sumRange (fun j => if row j then 1 else 0) n + 1) 2 =
          binom (sumRange (fun j => if row j then 1 else 0) n) 1 +
          binom (sumRange (fun j => if row j then 1 else 0) n) 2 := rfl
      rw [hpas, binom_one, ih, Nat.add_comm]

/-- Genuine bipartite KST cherry double-counting identity over an arbitrary `m × n`
    boolean adjacency matrix `A`:
    `∑_{i < m} binom (rowDeg n (A i)) 2 = ∑_{0 <= j1 < j2 < n} colCommonDeg m A j1 j2`. -/
theorem bipartite_cherry_double_count (m n : Nat) (A : Nat → Nat → Bool) :
    sumRange (fun i => binom (rowDeg n (A i)) 2) m =
    pairSum n (colCommonDeg m A) := by
  induction m with
  | zero =>
    simp only [sumRange]
    symm
    unfold pairSum colCommonDeg
    apply sumRange_zero_all
    intro j2 _
    apply sumRange_zero_all
    intro j1 _
    rfl
  | succ m ih =>
    simp only [sumRange]
    rw [ih, row_cherries_eq_pairSum (A m) n]
    unfold pairSum
    rw [← sumRange_add]
    apply sumRange_ext
    intro j2 _
    rw [← sumRange_add]
    apply sumRange_ext
    intro j1 _
    rfl

private theorem pairSum_ones : ∀ n, pairSum n (fun _ _ => 1) = binom n 2
  | 0 => rfl
  | n + 1 => by
    have ih := pairSum_ones n
    unfold pairSum at ih ⊢
    simp only [sumRange]
    rw [ih, sumRange_const, Nat.mul_one]
    have hpas : binom (n + 1) 2 = binom n 1 + binom n 2 := rfl
    rw [hpas, binom_one, Nat.add_comm]

private theorem two_mul_le_sq_add_sq (a b : Nat) : 2 * a * b ≤ a * a + b * b := by
  cases Nat.le_total a b with
  | inl h =>
    let d := b - a
    have hb : b = a + d := by omega
    rw [hb]
    have h1 : 2 * a * (a + d) = 2 * (a * a) + 2 * (a * d) := by
      rw [Nat.mul_add, Nat.mul_assoc, Nat.mul_assoc]
    have h2 : a * a + (a + d) * (a + d) = 2 * (a * a) + 2 * (a * d) + d * d := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm d a]
      omega
    omega
  | inr h =>
    let d := a - b
    have ha : a = b + d := by omega
    rw [ha]
    have h1 : 2 * (b + d) * b = 2 * (b * b) + 2 * (d * b) := by
      rw [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_assoc]
    have h2 : (b + d) * (b + d) + b * b = 2 * (b * b) + 2 * (d * b) + d * d := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm b d]
      omega
    omega

private theorem cauchy_schwarz_nat (f : Nat → Nat) :
    ∀ m, sumRange f m * sumRange f m ≤ m * sumRange (fun i => f i * f i) m
  | 0 => by simp [sumRange]
  | m + 1 => by
    have ih := cauchy_schwarz_nat f m
    have hcross : 2 * f m * sumRange f m ≤ m * (f m * f m) + sumRange (fun i => f i * f i) m := by
      have h1 : 2 * f m * sumRange f m = sumRange (fun i => 2 * f m * f i) m :=
        (sumRange_mul_left (2 * f m) f m).symm
      have h2 : m * (f m * f m) + sumRange (fun i => f i * f i) m =
          sumRange (fun i => f m * f m + f i * f i) m := by
        rw [sumRange_add, sumRange_const]
      rw [h1, h2]
      exact sumRange_le _ _ m (fun i _ => two_mul_le_sq_add_sq (f m) (f i))
    have hL : (sumRange f m + f m) * (sumRange f m + f m) =
        sumRange f m * sumRange f m + 2 * f m * sumRange f m + f m * f m := by
      have h2x : 2 * f m * sumRange f m = f m * sumRange f m + f m * sumRange f m := by
        rw [Nat.two_mul, Nat.add_mul]
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm (sumRange f m) (f m), h2x]
      omega
    have hR : (m + 1) * (sumRange (fun i => f i * f i) m + f m * f m) =
        m * sumRange (fun i => f i * f i) m + (m * (f m * f m) + sumRange (fun i => f i * f i) m) +
        f m * f m := by
      rw [Nat.add_mul, Nat.mul_add, Nat.one_mul]
      omega
    change (sumRange f m + f m) * (sumRange f m + f m) ≤
           (m + 1) * (sumRange (fun i => f i * f i) m + f m * f m)
    rw [hL, hR]
    omega

/-- Complete first-principles Kővári–Sós–Turán theorem for `K_{2,2}`-free bipartite graphs:
    if `colCommonDeg m A j1 j2 <= 1` for all `0 <= j1 < j2 < n`, then
    `e * (e - m) <= m * n * (n - 1)` where `e = edgeCount m n A`. -/
theorem kst_k22_free_edge_bound (m n : Nat) (A : Nat → Nat → Bool)
    (hc4 : ∀ j1 j2, j1 < j2 → j2 < n → colCommonDeg m A j1 j2 ≤ 1) :
    edgeCount m n A * (edgeCount m n A - m) ≤ m * n * (n - 1) := by
  have hcher : sumRange (fun i => binom (rowDeg n (A i)) 2) m ≤ binom n 2 := by
    rw [bipartite_cherry_double_count m n A, ← pairSum_ones n]
    unfold pairSum
    apply sumRange_le
    intro j2 hj2
    apply sumRange_le
    intro j1 hj1
    exact hc4 j1 j2 hj1 hj2
  have hsq : 2 * sumRange (fun i => binom (rowDeg n (A i)) 2) m + edgeCount m n A =
      sumRange (fun i => rowDeg n (A i) * rowDeg n (A i)) m := by
    unfold edgeCount
    rw [← sumRange_mul_left, ← sumRange_add]
    apply sumRange_ext
    intro i _
    rw [binom_two_mul_two (rowDeg n (A i))]
    cases hd : rowDeg n (A i) with
    | zero => simp
    | succ k =>
      have hsub : k + 1 - 1 = k := by omega
      rw [hsub, Nat.mul_succ]
  have hcs : edgeCount m n A * edgeCount m n A ≤
      m * sumRange (fun i => rowDeg n (A i) * rowDeg n (A i)) m :=
    cauchy_schwarz_nat (fun i => rowDeg n (A i)) m
  rw [← hsq, Nat.mul_add] at hcs
  have h2b : 2 * sumRange (fun i => binom (rowDeg n (A i)) 2) m ≤ n * (n - 1) := by
    have h1 := Nat.mul_le_mul_left 2 hcher
    rw [binom_two_mul_two n] at h1
    exact h1
  have hm2b : m * (2 * sumRange (fun i => binom (rowDeg n (A i)) 2) m) ≤ m * n * (n - 1) := by
    rw [Nat.mul_assoc]
    exact Nat.mul_le_mul_left m h2b
  cases Nat.lt_or_ge m (edgeCount m n A) with
  | inr hem =>
    have hz : edgeCount m n A - m = 0 := by omega
    rw [hz, Nat.mul_zero]
    exact Nat.zero_le _
  | inl hem =>
    have hmul_sub : edgeCount m n A * (edgeCount m n A - m) + m * edgeCount m n A =
        edgeCount m n A * edgeCount m n A := by
      rw [Nat.mul_comm m (edgeCount m n A), ← Nat.mul_add, Nat.sub_add_cancel (by omega)]
    omega

def kstFallingProd (e k : Nat) : Nat → Nat
  | 0 => 1
  | j + 1 => kstFallingProd e k j * (e - j * k)

private theorem kst_pow_le_falling (e k : Nat) :
    ∀ t r : Nat, t ≤ r → (e - (r - 1) * k) ^ t ≤ kstFallingProd e k t
  | 0, _, _ => by simp [kstFallingProd]
  | t + 1, r, htr => by
    have ih := kst_pow_le_falling e k t r (by omega)
    have hfac : e - (r - 1) * k ≤ e - t * k := by
      have hmul : t * k ≤ (r - 1) * k := Nat.mul_le_mul_right k (by omega)
      omega
    simp only [Nat.pow_succ, kstFallingProd]
    exact Nat.mul_le_mul ih hfac

theorem kst_explicit_integer_bound (e k r : Nat)
    (hfall : kstFallingProd e k r ≤ (r - 1) * k ^ (2 * r - 1)) :
    (e - (r - 1) * k) ^ r ≤ (r - 1) * k ^ (2 * r - 1) :=
  Nat.le_trans (kst_pow_le_falling e k r r (Nat.le_refl r)) hfall

/-- Universal upper bounds `z(3, 3; 2, 2) <= 6` and `z(4, 4; 2, 2) <= 9`
    derived directly from our first-principles `kst_k22_free_edge_bound` theorem
    (zero exhaustive search). -/
theorem zarankiewicz_3x3_4x4_upper_bounds :
    (∀ A : Nat → Nat → Bool,
      (∀ j1 j2, j1 < j2 → j2 < 3 → colCommonDeg 3 A j1 j2 ≤ 1) →
      edgeCount 3 3 A ≤ 6) ∧
    (∀ A : Nat → Nat → Bool,
      (∀ j1 j2, j1 < j2 → j2 < 4 → colCommonDeg 4 A j1 j2 ≤ 1) →
      edgeCount 4 4 A ≤ 9) := by
  constructor
  · intro A hc4
    have hb := kst_k22_free_edge_bound 3 3 A hc4
    cases Nat.lt_or_ge 6 (edgeCount 3 3 A) with
    | inr hle => exact hle
    | inl hgt =>
      have hmul : 7 * (7 - 3) ≤ edgeCount 3 3 A * (edgeCount 3 3 A - 3) :=
        Nat.mul_le_mul (by omega) (by omega)
      omega
  · intro A hc4
    have hb := kst_k22_free_edge_bound 4 4 A hc4
    cases Nat.lt_or_ge 9 (edgeCount 4 4 A) with
    | inr hle => exact hle
    | inl hgt =>
      have hmul : 10 * (10 - 4) ≤ edgeCount 4 4 A * (edgeCount 4 4 A - 4) :=
        Nat.mul_le_mul (by omega) (by omega)
      omega

def rowBit (row : Nat) (col : Nat) : Bool :=
  match row, col with
  | 1, 0 => true | 3, 0 => true | 5, 0 => true | 7, 0 => true
  | 2, 1 => true | 3, 1 => true | 6, 1 => true | 7, 1 => true
  | 4, 2 => true | 5, 2 => true | 6, 2 => true | 7, 2 => true
  | _, _ => false

def rowPop : Nat → Nat
  | 0 => 0 | 1 => 1 | 2 => 1 | 3 => 2 | 4 => 1 | 5 => 2 | 6 => 2 | 7 => 3 | _ => 0

def pairCommonGe2 (a b : Nat) : Bool :=
  let c0 := if rowBit a 0 && rowBit b 0 then 1 else 0
  let c1 := if rowBit a 1 && rowBit b 1 then 1 else 0
  let c2 := if rowBit a 2 && rowBit b 2 then 1 else 0
  2 ≤ c0 + c1 + c2

def hasK22Rows (r0 r1 r2 : Nat) : Bool :=
  pairCommonGe2 r0 r1 || pairCommonGe2 r0 r2 || pairCommonGe2 r1 r2

-- 9-edge C_4-free 4x4 witness: rows {0,1,2}, {0,3}, {1,3}, {2,3}
def wit4x4 (i j : Nat) : Bool :=
  match i, j with
  | 0, 0 => true | 0, 1 => true | 0, 2 => true
  | 1, 0 => true | 1, 3 => true
  | 2, 1 => true | 2, 3 => true
  | 3, 2 => true | 3, 3 => true
  | _, _ => false

def checkZarankiewicz3x3And4x4 : Bool :=
  let rec loop2 (r0 r1 : Nat) : Nat → Bool
    | 0 => true
    | r2 + 1 =>
      let ok := if 7 ≤ rowPop r0 + rowPop r1 + rowPop r2 then hasK22Rows r0 r1 r2 else true
      ok && loop2 r0 r1 r2
  let rec loop1 (r0 : Nat) : Nat → Bool
    | 0 => true
    | r1 + 1 => loop2 r0 r1 8 && loop1 r0 r1
  let rec loop0 : Nat → Bool
    | 0 => true
    | r0 + 1 => loop1 r0 8 && loop0 r0
  let check4C4Free : Bool :=
    (colCommonDeg 4 wit4x4 0 1 ≤ 1) && (colCommonDeg 4 wit4x4 0 2 ≤ 1) &&
    (colCommonDeg 4 wit4x4 0 3 ≤ 1) && (colCommonDeg 4 wit4x4 1 2 ≤ 1) &&
    (colCommonDeg 4 wit4x4 1 3 ≤ 1) && (colCommonDeg 4 wit4x4 2 3 ≤ 1)
  loop0 8 &&
  (rowPop 3 + rowPop 5 + rowPop 6 == 6) &&
  (!(hasK22Rows 3 5 6)) &&
  (dssSum 2 1 1 1 == 3) &&
  (dssSum 2 3 1 1 == 7) &&
  (dssSum 2 6 1 1 == 13) &&
  (edgeCount 4 4 wit4x4 == 9) &&
  check4C4Free

theorem zarankiewicz_3x3_4x4_witness_and_exhaust_cert :
    checkZarankiewicz3x3And4x4 = true := rfl

end GridComplexitySharpExt

#print axioms GridComplexitySharpExt.bipartite_incidence_double_count
#print axioms GridComplexitySharpExt.single_multi_hit_partition_bound
#print axioms GridComplexitySharpExt.perturbation_finite_grid_bound
#print axioms GridComplexitySharpExt.binary_constant_perturbation_sharp
#print axioms GridComplexitySharpExt.binary_perturbation_beats_prop3
#print axioms GridComplexitySharpExt.perturbation_d2_sharp_all_N
#print axioms GridComplexitySharpExt.perturbation_d3_sharp_all_N
#print axioms GridComplexitySharpExt.perturbation_d2_d3_sharpness_cert
#print axioms GridComplexitySharpExt.lucas_step
#print axioms GridComplexitySharpExt.lucas_pow_split
#print axioms GridComplexitySharpExt.crt_zero_band_digit_isolation
#print axioms GridComplexitySharpExt.pascal_zero_band_isolation_mod_p
#print axioms GridComplexitySharpExt.carry_slot_lucas_eval
#print axioms GridComplexitySharpExt.crt_bijection_coprime
#print axioms GridComplexitySharpExt.crt_list_exists_unique
#print axioms GridComplexitySharpExt.pascal_mod_p_gadgets_cert
#print axioms GridComplexitySharpExt.pascal_mod_6_crt_zero_band_bijection_cert
#print axioms GridComplexitySharpExt.mixed_rotation_subcritical_identity
#print axioms GridComplexitySharpExt.mixed_rotation_strict_drop
#print axioms GridComplexitySharpExt.resonant_cutpoint_collapse_mod_q
#print axioms GridComplexitySharpExt.resonant_endpoint_collapse_exact
#print axioms GridComplexitySharpExt.resonant_subsaturation_q7_c2_n3_cert
#print axioms GridComplexitySharpExt.dss_extension_ineq
#print axioms GridComplexitySharpExt.dss_pascal_recurrence
#print axioms GridComplexitySharpExt.bipartite_cherry_double_count
#print axioms GridComplexitySharpExt.kst_k22_free_edge_bound
#print axioms GridComplexitySharpExt.kst_explicit_integer_bound
#print axioms GridComplexitySharpExt.zarankiewicz_3x3_4x4_upper_bounds
#print axioms GridComplexitySharpExt.zarankiewicz_3x3_4x4_witness_and_exhaust_cert
