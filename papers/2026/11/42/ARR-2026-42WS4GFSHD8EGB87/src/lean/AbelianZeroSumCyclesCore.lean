/-!
# AbelianZeroSumCyclesCore.lean

Compact, standalone, Mathlib-free Lean 4.36.0 constructive core for Frontier F22:
  "Exact Zero-Sum Ramsey Numbers of Long Cycles, 2-Factors, and Generalized Wheels
   over Arbitrary Finite Abelian Groups via Iterated Switch-Stabilizer Descent"

Every public theorem is strictly constructive (depends only on standard core axioms
`[propext, Quot.sound]` — zero `Classical.choice`, zero `sorry`, `-DwarningAsError=true`).
-/

namespace AbelianZeroSumCycles

/-! ## Section 1: Abstract Abelian Group Structure (No Division by 2) -/

structure AbGrp (G : Type u) where
  zero : G
  add  : G → G → G
  neg  : G → G
  add_assoc : ∀ a b c : G, add (add a b) c = add a (add b c)
  add_comm  : ∀ a b : G, add a b = add b a
  zero_add  : ∀ a : G, add zero a = a
  add_left_neg : ∀ a : G, add (neg a) a = zero

namespace AbGrp

variable {G : Type u} (Γ : AbGrp G)

def sub (a b : G) : G := Γ.add a (Γ.neg b)

def smul (Γ : AbGrp G) : Nat → G → G
  | 0, _     => Γ.zero
  | n + 1, x => Γ.add x (smul Γ n x)

theorem add_zero (a : G) : Γ.add a Γ.zero = a := by
  rw [Γ.add_comm, Γ.zero_add]

theorem add_right_neg (a : G) : Γ.add a (Γ.neg a) = Γ.zero := by
  rw [Γ.add_comm, Γ.add_left_neg]

theorem add_left_comm (a b c : G) : Γ.add a (Γ.add b c) = Γ.add b (Γ.add a c) := by
  rw [← Γ.add_assoc, Γ.add_comm a b, Γ.add_assoc]

theorem add_right_comm (a b c : G) : Γ.add (Γ.add a b) c = Γ.add (Γ.add a c) b := by
  rw [Γ.add_assoc, Γ.add_comm b c, ← Γ.add_assoc]

theorem add_cancel_left {a b c : G} (h : Γ.add a b = Γ.add a c) : b = c := by
  have h1 : Γ.add (Γ.neg a) (Γ.add a b) = Γ.add (Γ.neg a) (Γ.add a c) :=
    congrArg (Γ.add (Γ.neg a)) h
  rw [← Γ.add_assoc, ← Γ.add_assoc, Γ.add_left_neg, Γ.zero_add, Γ.zero_add] at h1
  exact h1

theorem add_cancel_right {a b c : G} (h : Γ.add a c = Γ.add b c) : a = b := by
  rw [Γ.add_comm a c, Γ.add_comm b c] at h
  exact Γ.add_cancel_left h

theorem neg_neg (a : G) : Γ.neg (Γ.neg a) = a := by
  apply Γ.add_cancel_left (a := Γ.neg a)
  rw [Γ.add_right_neg, Γ.add_left_neg]

theorem neg_add (a b : G) : Γ.neg (Γ.add a b) = Γ.add (Γ.neg a) (Γ.neg b) := by
  apply Γ.add_cancel_left (a := Γ.add a b)
  rw [Γ.add_right_neg]
  symm
  calc Γ.add (Γ.add a b) (Γ.add (Γ.neg a) (Γ.neg b))
      = Γ.add (Γ.add a (Γ.neg a)) (Γ.add b (Γ.neg b)) := by
        rw [Γ.add_assoc, Γ.add_left_comm b (Γ.neg a) (Γ.neg b), ← Γ.add_assoc]
    _ = Γ.add Γ.zero Γ.zero := by rw [Γ.add_right_neg, Γ.add_right_neg]
    _ = Γ.zero := Γ.zero_add Γ.zero

theorem sub_self (a : G) : Γ.sub a a = Γ.zero := Γ.add_right_neg a

theorem sub_add_cancel (a b : G) : Γ.add (Γ.sub a b) b = a := by
  unfold sub
  rw [Γ.add_assoc, Γ.add_left_neg, Γ.add_zero]

theorem add_sub_cancel (a b : G) : Γ.sub (Γ.add a b) b = a := by
  unfold sub
  rw [Γ.add_assoc, Γ.add_right_neg, Γ.add_zero]

theorem sub_eq_iff (a b c : G) : Γ.sub a b = c ↔ a = Γ.add c b := by
  constructor
  · intro h
    rw [← h, Γ.sub_add_cancel]
  · intro h
    rw [h, Γ.add_sub_cancel]

theorem eq_sub_of_add_eq {a b c : G} (h : Γ.add a b = c) : a = Γ.sub c b := by
  rw [← h, Γ.add_sub_cancel]

theorem smul_add (n : Nat) (a b : G) :
    Γ.smul n (Γ.add a b) = Γ.add (Γ.smul n a) (Γ.smul n b) := by
  induction n with
  | zero => simp [smul, Γ.zero_add]
  | succ k ih =>
    simp only [smul]
    rw [ih]
    rw [Γ.add_assoc, Γ.add_left_comm b (Γ.smul k a) (Γ.smul k b), ← Γ.add_assoc]

theorem smul_zero (n : Nat) : Γ.smul n Γ.zero = Γ.zero := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [smul, Γ.zero_add, ih]

theorem add_smul (m n : Nat) (a : G) :
    Γ.smul (m + n) a = Γ.add (Γ.smul m a) (Γ.smul n a) := by
  induction m with
  | zero => simp [smul, Γ.zero_add]
  | succ k ih =>
    rw [Nat.succ_add]
    simp only [smul]
    rw [ih, Γ.add_assoc]

theorem mul_smul (m n : Nat) (a : G) :
    Γ.smul (m * n) a = Γ.smul m (Γ.smul n a) := by
  induction m with
  | zero => simp [smul]
  | succ k ih =>
    rw [Nat.succ_mul, Γ.add_smul, ih]
    simp only [smul]
    rw [Γ.add_comm]

def listSum (Γ : AbGrp G) : List G → G
  | []      => Γ.zero
  | x :: xs => Γ.add x (listSum Γ xs)

theorem listSum_append (l1 l2 : List G) :
    Γ.listSum (l1 ++ l2) = Γ.add (Γ.listSum l1) (Γ.listSum l2) := by
  induction l1 with
  | nil => simp [listSum, Γ.zero_add]
  | cons x xs ih => simp only [List.cons_append, listSum, ih, Γ.add_assoc]

theorem listSum_map_const (n : Nat) (c : G) (l : List α) (h : l.length = n) :
    Γ.listSum (l.map (fun _ => c)) = Γ.smul n c := by
  induction l generalizing n with
  | nil =>
    cases h
    rfl
  | cons x xs ih =>
    cases n with
    | zero => simp at h
    | succ k =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      simp only [List.map_cons, listSum, smul]
      rw [ih k h]

theorem listSum_map_add (f g : α → G) (l : List α) :
    Γ.listSum (l.map (fun x => Γ.add (f x) (g x))) =
    Γ.add (Γ.listSum (l.map f)) (Γ.listSum (l.map g)) := by
  induction l with
  | nil => simp [listSum, Γ.zero_add]
  | cons x xs ih =>
    simp only [List.map_cons, listSum]
    rw [ih]
    rw [Γ.add_assoc, Γ.add_left_comm (g x) (Γ.listSum (xs.map f)) (Γ.listSum (xs.map g)),
        ← Γ.add_assoc]

theorem listSum_map_smul (r : Nat) (f : α → G) (l : List α) :
    Γ.listSum (l.map (fun x => Γ.smul r (f x))) = Γ.smul r (Γ.listSum (l.map f)) := by
  induction l with
  | nil => simp [listSum, Γ.smul_zero]
  | cons x xs ih =>
    simp only [List.map_cons, listSum]
    rw [ih, ← Γ.smul_add]

/-! ## Section 2: Characteristic-2-Safe Switch-to-Potential Lemma (Lemma 2.1 / Theorem 1.1(b)) -/

/-- The 4-vertex switch `w(a,c) + w(b,d) - w(a,b) - w(c,d)`. -/
def switch4 (w : V → V → G) (a b c d : V) : G :=
  Γ.sub (Γ.add (w a c) (w b d)) (Γ.add (w a b) (w c d))

/-- Every potential coloring `w(x,y) = α + f(x) + f(y)` has identically zero switches. -/
theorem potential_implies_switch_zero
    {V : Type _} (α : G) (f : V → G) (a b c d : V) :
    Γ.switch4 (fun x y => Γ.add α (Γ.add (f x) (f y))) a b c d = Γ.zero := by
  unfold switch4
  have hEq :
      Γ.add (Γ.add α (Γ.add (f a) (f c))) (Γ.add α (Γ.add (f b) (f d))) =
      Γ.add (Γ.add α (Γ.add (f a) (f b))) (Γ.add α (Γ.add (f c) (f d))) := by
    calc Γ.add (Γ.add α (Γ.add (f a) (f c))) (Γ.add α (Γ.add (f b) (f d)))
        = Γ.add (Γ.add α α) (Γ.add (Γ.add (f a) (f c)) (Γ.add (f b) (f d))) := by
          rw [Γ.add_assoc, Γ.add_left_comm (Γ.add (f a) (f c)) α, ← Γ.add_assoc]
      _ = Γ.add (Γ.add α α) (Γ.add (Γ.add (f a) (f b)) (Γ.add (f c) (f d))) := by
          congr 1
          rw [Γ.add_assoc (f a), Γ.add_left_comm (f c) (f b) (f d), ← Γ.add_assoc (f a)]
      _ = Γ.add (Γ.add α (Γ.add (f a) (f b))) (Γ.add α (Γ.add (f c) (f d))) := by
          rw [Γ.add_assoc, Γ.add_left_comm α (Γ.add (f a) (f b)), ← Γ.add_assoc]
  rw [hEq, Γ.sub_self]

/-- Helper: vanishing switch implies the quadrilateral identity `w(a,c)+w(b,d) = w(a,b)+w(c,d)`. -/
theorem quad_eq_of_switch_zero {V : Type _} {w : V → V → G} {a b c d : V}
    (h : Γ.switch4 w a b c d = Γ.zero) :
    Γ.add (w a c) (w b d) = Γ.add (w a b) (w c d) := by
  unfold switch4 at h
  rw [Γ.sub_eq_iff, Γ.zero_add] at h
  exact h

/--
**Characteristic-2-Safe Switch-to-Potential Lemma (Lemma 2.1 / Theorem 1.1(b)):**
If `w` is symmetric and every ordered 4-tuple of pairwise distinct vertices has zero switch,
then fixing any three distinct anchor vertices `u0, u1, u2`, the explicit pair `(α, f)`
constructed WITHOUT dividing by 2 satisfies `w(x, y) = α + f(x) + f(y)` for ALL `x ≠ y`!
-/
theorem switch_zero_implies_potential
    {V : Type _} [DecidableEq V]
    (w : V → V → G)
    (hsym : ∀ x y : V, w x y = w y x)
    (hsw  : ∀ a b c d : V,
              a ≠ b → a ≠ c → a ≠ d → b ≠ c → b ≠ d → c ≠ d →
              Γ.switch4 w a b c d = Γ.zero)
    (u0 u1 u2 : V) (h01 : u0 ≠ u1) (h02 : u0 ≠ u2) (h12 : u1 ≠ u2) :
    ∃ (α : G) (f : V → G), ∀ x y : V, x ≠ y → w x y = Γ.add α (Γ.add (f x) (f y)) := by
  let c : G := Γ.sub (w u1 u2) (w u0 u2)
  let α : G := Γ.sub (w u0 u1) c
  let f : V → G := fun x =>
    if x = u0 then Γ.zero
    else if x = u1 then c
    else Γ.add (Γ.sub (w u0 x) (w u0 u1)) c
  refine ⟨α, f, ?_⟩
  have hDiff : ∀ x : V, x ≠ u0 → x ≠ u1 → w u1 x = Γ.add (w u0 x) c := by
    intro x hx0 hx1
    by_cases hx2 : x = u2
    · rw [hx2]
      dsimp only [c]
      rw [Γ.add_comm, Γ.sub_add_cancel]
    · have hA := Γ.quad_eq_of_switch_zero
        (hsw u0 u2 u1 x h02 h01 (Ne.symm hx0) (Ne.symm h12) (Ne.symm hx2) (Ne.symm hx1))
      have hB := Γ.quad_eq_of_switch_zero
        (hsw u0 x u1 u2 (Ne.symm hx0) h01 h02 hx1 hx2 h12)
      rw [hsym x u2] at hB
      have hEq : Γ.add (w u0 u2) (w u1 x) = Γ.add (w u0 x) (w u1 u2) := by
        rw [← hA, hB]
      apply Γ.add_cancel_left (a := w u0 u2)
      rw [hEq]
      dsimp only [c]
      rw [Γ.add_left_comm, Γ.add_comm (w u0 u2), Γ.sub_add_cancel]
  have hαc : Γ.add α c = w u0 u1 := Γ.sub_add_cancel (w u0 u1) c
  have hαf : ∀ x : V, x ≠ u0 → x ≠ u1 → Γ.add α (f x) = w u0 x := by
    intro x hx0 hx1
    have hfx : f x = Γ.add (Γ.sub (w u0 x) (w u0 u1)) c := by
      simp [f, hx0, hx1]
    rw [hfx, Γ.add_left_comm, hαc, Γ.sub_add_cancel]
  have hf0 : f u0 = Γ.zero := by simp [f]
  have hf1 : f u1 = c := by simp [f, Ne.symm h01]
  intro x y hxy
  by_cases hx0 : x = u0
  · rw [hx0] at hxy ⊢
    have hy0 : y ≠ u0 := Ne.symm hxy
    rw [hf0, Γ.zero_add]
    by_cases hy1 : y = u1
    · rw [hy1, hf1, hαc]
    · rw [hαf y hy0 hy1]
  · by_cases hy0 : y = u0
    · rw [hy0, hsym x u0, hf0, Γ.add_zero]
      by_cases hx1 : x = u1
      · rw [hx1, hf1, hαc]
      · rw [hαf x hx0 hx1]
    · by_cases hx1 : x = u1
      · rw [hx1] at hxy ⊢
        have hy1 : y ≠ u1 := Ne.symm hxy
        rw [hf1, Γ.add_left_comm, hαf y hy0 hy1, Γ.add_comm c, ← hDiff y hy0 hy1]
      · by_cases hy1 : y = u1
        · rw [hy1, hsym x u1, hf1, ← Γ.add_assoc, hαf x hx0 hx1, ← hDiff x hx0 hx1]
        · have hQ := Γ.quad_eq_of_switch_zero
            (hsw u0 x u1 y (Ne.symm hx0) h01 (Ne.symm hy0) hx1 hxy (Ne.symm hy1))
          have hfx_eq : Γ.add α (f x) = w u0 x := hαf x hx0 hx1
          have hfy_def : f y = Γ.add (Γ.sub (w u0 y) (w u0 u1)) c := by
            simp [f, hy0, hy1]
          apply Γ.add_cancel_left (a := w u0 u1)
          rw [hQ, hDiff y hy0 hy1]
          rw [← Γ.add_assoc α (f x) (f y), hfx_eq, hfy_def]
          calc Γ.add (w u0 x) (Γ.add (w u0 y) c)
              = Γ.add (w u0 x) (Γ.add (Γ.add (w u0 u1) (Γ.sub (w u0 y) (w u0 u1))) c) := by
                rw [Γ.add_comm (w u0 u1), Γ.sub_add_cancel]
            _ = Γ.add (w u0 u1) (Γ.add (w u0 x) (Γ.add (Γ.sub (w u0 y) (w u0 u1)) c)) := by
                rw [Γ.add_assoc (w u0 u1), Γ.add_left_comm (w u0 x) (w u0 u1)]

/-! ## Section 3: Cycle & 2-Factor Swap Weight-Change Identities -/

/--
Swapping `b ↔ c` in any 4-vertex segment `a - b - c - d` changes the segment weight
`w(a,b) + w(b,c) + w(c,d)` by EXACTLY `switch4 w a b c d` (assuming `w(b,c) = w(c,b)`).
Because the endpoints `a` and `d` do not move, exterior cycle edges are untouched!
-/
theorem swap_segment_weight_delta
    {V : Type _} (w : V → V → G) (hsym : ∀ x y, w x y = w y x) (a b c d : V) :
    Γ.add (Γ.add (w a c) (w c b)) (w b d) =
    Γ.add (Γ.add (Γ.add (w a b) (w b c)) (w c d)) (Γ.switch4 w a b c d) := by
  rw [hsym c b]
  unfold switch4
  have hL :
      Γ.add (Γ.add (w a c) (w b c)) (w b d) =
      Γ.add (w b c) (Γ.add (w a c) (w b d)) := by
    rw [Γ.add_comm (w a c) (w b c), Γ.add_assoc]
  have hR :
      Γ.add (Γ.add (Γ.add (w a b) (w b c)) (w c d))
        (Γ.sub (Γ.add (w a c) (w b d)) (Γ.add (w a b) (w c d))) =
      Γ.add (w b c) (Γ.add (w a c) (w b d)) := by
    have h1 : Γ.add (Γ.add (w a b) (w b c)) (w c d) =
              Γ.add (w b c) (Γ.add (w a b) (w c d)) := by
      rw [Γ.add_comm (w a b) (w b c), Γ.add_assoc]
    rw [h1, Γ.add_assoc, Γ.add_comm (Γ.add (w a b) (w c d)), Γ.sub_add_cancel]
  rw [hL, hR]

/-- Same identity for a closed 4-cycle `a - b - c - d - a` (used in `k C_4` 2-factors). -/
theorem swap_c4_weight_delta
    {V : Type _} (w : V → V → G) (hsym : ∀ x y, w x y = w y x) (a b c d : V) :
    Γ.add (Γ.add (Γ.add (w a c) (w c b)) (w b d)) (w d a) =
    Γ.add (Γ.add (Γ.add (Γ.add (w a b) (w b c)) (w c d)) (w d a)) (Γ.switch4 w a b c d) := by
  rw [Γ.swap_segment_weight_delta w hsym a b c d]
  rw [Γ.add_right_comm]

/-- Independent multi-block swaps add their switch deltas linearly. -/
theorem disjoint_swaps_sum_delta
    (base : List G) (deltas : List G) (flags : List Bool)
    (h1 : base.length = deltas.length) (h2 : deltas.length = flags.length) :
    Γ.listSum (List.zipWith (fun b df => match df.2 with | true => Γ.add b df.1 | false => b) base (deltas.zip flags)) =
    Γ.add (Γ.listSum base)
      (Γ.listSum ((deltas.zip flags).map (fun df => match df.2 with | true => df.1 | false => Γ.zero))) := by
  induction base generalizing deltas flags with
  | nil =>
    cases deltas with
    | nil =>
      cases flags with
      | nil => simp only [List.zip_nil_right, List.zipWith_nil_right, List.map_nil, listSum, Γ.zero_add]
      | cons _ _ => cases h2
    | cons _ _ => cases h1
  | cons b bs ih =>
    cases deltas with
    | nil => cases h1
    | cons d ds =>
      cases flags with
      | nil => cases h2
      | cons fl fls =>
        simp only [List.length_cons, Nat.succ.injEq] at h1 h2
        simp only [List.zip_cons_cons, List.zipWith_cons_cons, List.map_cons, listSum]
        rw [ih ds fls h1 h2]
        cases fl
        · dsimp only
          rw [Γ.zero_add, Γ.add_assoc]
        · dsimp only
          rw [Γ.add_assoc, Γ.add_left_comm d (Γ.listSum bs), ← Γ.add_assoc]

/-! ## Section 4: Cycle Potential Doubling & Generalized Wheel Hub-Cancellation -/

/-- Cyclic edge list of a vertex list `[v_0, ..., v_{m-1}]` (for `m >= 1`). -/
def cycleEdges : List V → List (V × V)
  | []      => []
  | v :: vs => (v :: vs).zip (vs ++ [v])

def cycleWeight (w : V → V → G) (cyc : List V) : G :=
  Γ.listSum ((cycleEdges cyc).map (fun e => w e.1 e.2))

theorem listSum_map_rotate (f : V → G) (v : V) (vs : List V) :
    Γ.listSum ((vs ++ [v]).map f) = Γ.listSum ((v :: vs).map f) := by
  rw [List.map_append, Γ.listSum_append]
  simp only [List.map_cons, List.map_nil, listSum, Γ.add_zero]
  rw [Γ.add_comm]

theorem zip_map_fst {A B C : Type _} (g : A → C) :
    ∀ (l1 : List A) (l2 : List B), l1.length = l2.length →
    (l1.zip l2).map (fun p => g p.1) = l1.map g
  | [], [], _ => rfl
  | x :: xs, y :: ys, h => by
    simp only [List.length_cons, Nat.succ.injEq] at h
    simp [List.zip_cons_cons, zip_map_fst g xs ys h]

theorem zip_map_snd {A B C : Type _} (g : B → C) :
    ∀ (l1 : List A) (l2 : List B), l1.length = l2.length →
    (l1.zip l2).map (fun p => g p.2) = l2.map g
  | [], [], _ => rfl
  | x :: xs, y :: ys, h => by
    simp only [List.length_cons, Nat.succ.injEq] at h
    simp [List.zip_cons_cons, zip_map_snd g xs ys h]

/--
**Cycle Potential Doubling Theorem:**
Under a potential coloring `w(x,y) = α + f(x) + f(y)`, the weight of ANY cycle `cyc`
of length `m` equals `m·α + 2·∑_{v ∈ cyc} f(v)`.
-/
theorem potential_cycle_weight_eq_two_sum
    {V : Type _} (α : G) (f : V → G) (cyc : List V) :
    Γ.cycleWeight (fun x y => Γ.add α (Γ.add (f x) (f y))) cyc =
    Γ.add (Γ.smul cyc.length α) (Γ.smul 2 (Γ.listSum (cyc.map f))) := by
  cases cyc with
  | nil =>
    simp [cycleWeight, cycleEdges, listSum, smul, Γ.zero_add]
  | cons v vs =>
    dsimp only [cycleWeight, cycleEdges]
    have hlen : (v :: vs).length = (vs ++ [v]).length := by simp
    have hziplen : ((v :: vs).zip (vs ++ [v])).length = (v :: vs).length := by
      simp [List.length_zip, hlen]
    rw [Γ.listSum_map_add (fun _ : V × V => α) (fun e : V × V => Γ.add (f e.1) (f e.2))]
    rw [Γ.listSum_map_const (v :: vs).length α _ hziplen]
    rw [Γ.listSum_map_add (fun e : V × V => f e.1) (fun e : V × V => f e.2)]
    rw [zip_map_fst f (v :: vs) (vs ++ [v]) hlen]
    rw [zip_map_snd f (v :: vs) (vs ++ [v]) hlen]
    rw [Γ.listSum_map_rotate f v vs]
    simp only [smul, Γ.add_zero]

/--
**Generalized Wheel Potential Formula (Theorem 1.6 Core):**
For `W_m(s) = C_m + K̄_s` (rim `rim` of length `m`, hubs `hubs` of length `s`),
the total weight of all rim edges plus all `m·s` hub-to-rim edges under `w(x,y) = α + f(x) + f(y)`
equals `m·(s+1)·α + (s+2)·∑_{v ∈ rim} f(v) + m·∑_{h ∈ hubs} f(h)`.
-/
def hubEdgesWeight (w : V → V → G) (hubs rim : List V) : G :=
  Γ.listSum (hubs.map (fun h => Γ.listSum (rim.map (fun v => w h v))))

def wheelWeight (w : V → V → G) (hubs rim : List V) : G :=
  Γ.add (Γ.cycleWeight w rim) (Γ.hubEdgesWeight w hubs rim)

theorem potential_hub_edges_weight
    {V : Type _} (α : G) (f : V → G) (hubs rim : List V) :
    Γ.hubEdgesWeight (fun x y => Γ.add α (Γ.add (f x) (f y))) hubs rim =
    Γ.add (Γ.smul (hubs.length * rim.length) α)
      (Γ.add (Γ.smul rim.length (Γ.listSum (hubs.map f)))
             (Γ.smul hubs.length (Γ.listSum (rim.map f)))) := by
  induction hubs with
  | nil =>
    simp [hubEdgesWeight, listSum, smul, Γ.smul_zero, Γ.zero_add]
  | cons h hs ih =>
    unfold hubEdgesWeight at ih ⊢
    simp only [List.map_cons, listSum]
    rw [ih]
    have hInner :
        Γ.listSum (rim.map (fun v => Γ.add α (Γ.add (f h) (f v)))) =
        Γ.add (Γ.smul rim.length α)
          (Γ.add (Γ.smul rim.length (f h)) (Γ.listSum (rim.map f))) := by
      rw [Γ.listSum_map_add (fun _ => α) (fun v => Γ.add (f h) (f v)) rim]
      rw [Γ.listSum_map_const rim.length α rim rfl]
      rw [Γ.listSum_map_add (fun _ => f h) f rim]
      rw [Γ.listSum_map_const rim.length (f h) rim rfl]
    rw [hInner]
    simp only [List.length_cons, Nat.succ_mul, smul]
    rw [Γ.add_smul (hs.length * rim.length) rim.length α]
    rw [Γ.smul_add rim.length (f h) (Γ.listSum (hs.map f))]
    let A := Γ.smul rim.length α
    let B := Γ.smul (hs.length * rim.length) α
    let C := Γ.smul rim.length (f h)
    let D := Γ.smul rim.length (Γ.listSum (hs.map f))
    let E := Γ.listSum (rim.map f)
    let F := Γ.smul hs.length (Γ.listSum (rim.map f))
    change Γ.add (Γ.add A (Γ.add C E)) (Γ.add B (Γ.add D F)) =
           Γ.add (Γ.add B A) (Γ.add (Γ.add C D) (Γ.add E F))
    calc Γ.add (Γ.add A (Γ.add C E)) (Γ.add B (Γ.add D F))
        = Γ.add (Γ.add A B) (Γ.add (Γ.add C E) (Γ.add D F)) := by
          rw [Γ.add_assoc, Γ.add_left_comm (Γ.add C E) B, ← Γ.add_assoc]
      _ = Γ.add (Γ.add B A) (Γ.add (Γ.add C D) (Γ.add E F)) := by
          rw [Γ.add_comm A B]
          congr 1
          rw [Γ.add_assoc C E, Γ.add_left_comm E D F, ← Γ.add_assoc C D]

theorem potential_wheel_weight
    {V : Type _} (α : G) (f : V → G) (hubs rim : List V) :
    Γ.wheelWeight (fun x y => Γ.add α (Γ.add (f x) (f y))) hubs rim =
    Γ.add (Γ.smul (rim.length * (hubs.length + 1)) α)
      (Γ.add (Γ.smul (hubs.length + 2) (Γ.listSum (rim.map f)))
             (Γ.smul rim.length (Γ.listSum (hubs.map f)))) := by
  unfold wheelWeight
  rw [Γ.potential_cycle_weight_eq_two_sum α f rim]
  rw [Γ.potential_hub_edges_weight α f hubs rim]
  have hm : rim.length * (hubs.length + 1) = rim.length + hubs.length * rim.length := by
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm rim.length hubs.length, Nat.add_comm]
  rw [hm, Γ.add_smul rim.length (hubs.length * rim.length) α]
  have hs : hubs.length + 2 = 2 + hubs.length := Nat.add_comm _ _
  rw [hs, Γ.add_smul 2 hubs.length (Γ.listSum (rim.map f))]
  let A := Γ.smul rim.length α
  let B := Γ.smul (hubs.length * rim.length) α
  let C := Γ.smul 2 (Γ.listSum (rim.map f))
  let D := Γ.smul hubs.length (Γ.listSum (rim.map f))
  let E := Γ.smul rim.length (Γ.listSum (hubs.map f))
  change Γ.add (Γ.add A C) (Γ.add B (Γ.add E D)) =
         Γ.add (Γ.add A B) (Γ.add (Γ.add C D) E)
  calc Γ.add (Γ.add A C) (Γ.add B (Γ.add E D))
      = Γ.add (Γ.add A B) (Γ.add C (Γ.add E D)) := by
        rw [Γ.add_assoc, Γ.add_left_comm C B, ← Γ.add_assoc]
    _ = Γ.add (Γ.add A B) (Γ.add (Γ.add C D) E) := by
        congr 1
        rw [Γ.add_comm E D, ← Γ.add_assoc]

/-- Whenever `exp(Γ) | m` and `exp(Γ) | (s + 2)`, every potential wheel has weight `0`! -/
theorem wheel_potential_zero_of_exp_div
    {V : Type _} (α : G) (f : V → G) (hubs rim : List V)
    (hm : ∀ x : G, Γ.smul rim.length x = Γ.zero)
    (hs : ∀ x : G, Γ.smul (hubs.length + 2) x = Γ.zero) :
    Γ.wheelWeight (fun x y => Γ.add α (Γ.add (f x) (f y))) hubs rim = Γ.zero := by
  rw [Γ.potential_wheel_weight α f hubs rim]
  rw [Γ.mul_smul, hm (Γ.smul (hubs.length + 1) α)]
  rw [hs, hm, Γ.zero_add, Γ.zero_add]

/-! ## Section 5: Stabilizer-Growth Lemma & Quotient Davenport Monotonicity -/

/-- Constructive decidable deduplication (zero `Classical.choice`). -/
def dedupDec [DecidableEq G] : List G → List G
  | [] => []
  | x :: xs =>
    let rest := dedupDec xs
    if x ∈ rest then rest else x :: rest

theorem mem_dedupDec [DecidableEq G] (x : G) :
    ∀ l : List G, x ∈ dedupDec l ↔ x ∈ l
  | [] => Iff.rfl
  | y :: ys => by
    dsimp only [dedupDec]
    split
    · rename_i hy
      constructor
      · intro hx; exact List.mem_cons_of_mem y ((mem_dedupDec x ys).mp hx)
      · intro hx
        cases hx with
        | head => exact hy
        | tail _ h => exact (mem_dedupDec x ys).mpr h
    · constructor
      · intro hx
        cases hx with
        | head => exact List.mem_cons_self ..
        | tail _ h => exact List.mem_cons_of_mem y ((mem_dedupDec x ys).mp h)
      · intro hx
        cases hx with
        | head => exact List.mem_cons_self ..
        | tail _ h => exact List.mem_cons_of_mem y ((mem_dedupDec x ys).mpr h)

/-- Constructive single-occurrence removal (zero `Classical.choice`). -/
def removeDec [DecidableEq G] (y : G) : List G → List G
  | [] => []
  | z :: zs => if z = y then zs else z :: removeDec y zs

theorem mem_removeDec_of_ne [DecidableEq G] {y z : G} (hne : z ≠ y) :
    ∀ l : List G, z ∈ l → z ∈ removeDec y l
  | [], h => nomatch h
  | w :: ws, h => by
    dsimp only [removeDec]
    split
    · rename_i hwy
      cases h with
      | head => exact absurd hwy hne
      | tail _ hw => exact hw
    · cases h with
      | head => exact List.mem_cons_self ..
      | tail _ hw => exact List.mem_cons_of_mem w (mem_removeDec_of_ne hne ws hw)

theorem length_removeDec_of_mem [DecidableEq G] {y : G} :
    ∀ l : List G, y ∈ l → (removeDec y l).length + 1 = l.length
  | [], h => nomatch h
  | w :: ws, h => by
    dsimp only [removeDec]
    split
    · rfl
    · rename_i hwy
      cases h with
      | head => exact absurd rfl hwy
      | tail _ hw =>
        have ih := length_removeDec_of_mem ws hw
        simp only [List.length_cons]
        omega

/--
**Stabilizer-Growth Lemma (Lemma 2.3 / Theorem 1.1(d) Core):**
For any duplicate-free finite subset `A ⊆ H` and `δ ∈ H` with `δ ∉ Stab_H(A)`
(witnessed by some `a ∈ A` with `a + δ ∉ A`), the deduplicated union `A ∪ (A + δ)`
has strictly larger cardinality: `|dedupDec (A ++ (A + δ))| ≥ |A| + 1`.
-/
theorem stabilizer_strict_growth [DecidableEq G]
    (A : List G) (hnd : A.Nodup) (δ : G)
    (a : G) (ha : a ∈ A) (hnot : Γ.add a δ ∉ A) :
    (dedupDec (A ++ A.map (fun x => Γ.add x δ))).length ≥ A.length + 1 := by
  let U := dedupDec (A ++ A.map (fun x => Γ.add x δ))
  have hsub : ∀ x ∈ (Γ.add a δ :: A), x ∈ U := by
    intro x hx
    rw [mem_dedupDec]
    cases hx with
    | head =>
      apply List.mem_append_right
      exact List.mem_map.mpr ⟨a, ha, rfl⟩
    | tail _ hmem =>
      exact List.mem_append_left _ hmem
  have hnd2 : (Γ.add a δ :: A).Nodup := List.nodup_cons.mpr ⟨hnot, hnd⟩
  have hcard : ∀ (L M : List G), L.Nodup → (∀ x ∈ L, x ∈ M) → L.length ≤ M.length := by
    intro L
    induction L with
    | nil => intro _ _ _; exact Nat.zero_le _
    | cons y ys ih =>
      intro M hLnd hLsub
      have hyM : y ∈ M := hLsub y (List.mem_cons_self ..)
      have hys_nd : ys.Nodup := (List.nodup_cons.mp hLnd).2
      have hynot : y ∉ ys := (List.nodup_cons.mp hLnd).1
      have hsub_er : ∀ z ∈ ys, z ∈ removeDec y M := by
        intro z hz
        have hzy : z ≠ y := fun heq => hynot (heq ▸ hz)
        exact mem_removeDec_of_ne hzy M (hLsub z (List.mem_cons_of_mem y hz))
      have hlen_er := length_removeDec_of_mem M hyM
      have hih := ih (removeDec y M) hys_nd hsub_er
      simp only [List.length_cons]
      omega
  have hle := hcard (Γ.add a δ :: A) U hnd2 hsub
  simp only [List.length_cons] at hle
  exact hle

/-- Stabilizer membership predicate `δ ∈ Stab_H(A)` defined constructively as `∀ a ∈ A, a + δ ∈ A`. -/
def inStab (A : List G) (δ : G) : Prop :=
  ∀ a ∈ A, Γ.add a δ ∈ A

/-- Constructive witness extraction from `¬ inStab Γ A δ` (zero `Classical.choice`). -/
theorem exists_not_mem_of_not_inStab [DecidableEq G] (A : List G) (δ : G)
    (hnot : ¬ Γ.inStab A δ) :
    ∃ a ∈ A, Γ.add a δ ∉ A := by
  have haux : ∀ L : List G, (¬ ∀ a ∈ L, Γ.add a δ ∈ A) → ∃ a ∈ L, Γ.add a δ ∉ A := by
    intro L
    induction L with
    | nil =>
      intro h
      exact absurd (fun _ hm => nomatch hm) h
    | cons x xs ih =>
      intro h
      by_cases hx : Γ.add x δ ∈ A
      · have hxs : ¬ ∀ a ∈ xs, Γ.add a δ ∈ A := by
          intro hall
          apply h
          intro a ha
          cases ha with
          | head => exact hx
          | tail _ hmem => exact hall a hmem
        rcases ih hxs with ⟨a, ha, hna⟩
        exact ⟨a, List.mem_cons_of_mem x ha, hna⟩
      · exact ⟨x, List.mem_cons_self .., hx⟩
  exact haux A hnot

/-- Stabilizer-Growth Lemma directly from `¬ inStab Γ A δ` (deriving the witness constructively). -/
theorem stabilizer_strict_growth_of_not_inStab [DecidableEq G]
    (A : List G) (hnd : A.Nodup) (δ : G) (hnot : ¬ Γ.inStab A δ) :
    (dedupDec (A ++ A.map (fun x => Γ.add x δ))).length ≥ A.length + 1 := by
  rcases Γ.exists_not_mem_of_not_inStab A δ hnot with ⟨a, ha, hna⟩
  exact Γ.stabilizer_strict_growth A hnd δ a ha hna

/--
**Quotient Zero-Sum Lift (Davenport Monotonicity Core):**
If `π : G → Q` is a homomorphism (`π(0)=0`, `π(a+b)=π(a)+π(b)`), then any nonempty
zero-sum subsequence in `G` projects to a nonempty zero-sum subsequence in `Q`.
Consequently, `D(Q) ≤ D(G)` whenever `π` is surjective!
-/
theorem hom_preserves_listSum
    {Q : Type _} (Δ : AbGrp Q) (π : G → Q)
    (h0 : π Γ.zero = Δ.zero)
    (hadd : ∀ a b : G, π (Γ.add a b) = Δ.add (π a) (π b))
    (l : List G) :
    π (Γ.listSum l) = Δ.listSum (l.map π) := by
  induction l with
  | nil => exact h0
  | cons x xs ih =>
    simp only [listSum, List.map_cons]
    rw [hadd, ih]

theorem quotient_zero_sum_lift
    {Q : Type _} (Δ : AbGrp Q) (π : G → Q)
    (h0 : π Γ.zero = Δ.zero)
    (hadd : ∀ a b : G, π (Γ.add a b) = Δ.add (π a) (π b))
    (sub : List G) (hsum : Γ.listSum sub = Γ.zero) :
    Δ.listSum (sub.map π) = Δ.zero := by
  rw [← Γ.hom_preserves_listSum Δ π h0 hadd sub, hsum, h0]

/-- Multi-block zero-sum concatenation used in the inductive Gao peeling argument. -/
theorem multi_block_zero_sum_append (b1 b2 : List G)
    (h1 : Γ.listSum b1 = Γ.zero) (h2 : Γ.listSum b2 = Γ.zero) :
    Γ.listSum (b1 ++ b2) = Γ.zero := by
  rw [Γ.listSum_append, h1, h2, Γ.zero_add]

/--
**Exact Potential Lower Bound Core (Theorem 1.2(i) Core):**
If `m·α = 0` and `2·∑_{v ∈ cyc} f(v) ≠ 0`, then the potential coloring `w(i,j) = α + f(i) + f(j)`
assigns nonzero weight to `cyc`.
-/
theorem potential_cycle_nonzero_of_two_sum_nonzero
    {V : Type _} (α : G) (f : V → G) (cyc : List V)
    (hα : Γ.smul cyc.length α = Γ.zero)
    (hf : Γ.smul 2 (Γ.listSum (cyc.map f)) ≠ Γ.zero) :
    Γ.cycleWeight (fun x y => Γ.add α (Γ.add (f x) (f y))) cyc ≠ Γ.zero := by
  rw [Γ.potential_cycle_weight_eq_two_sum α f cyc, hα, Γ.zero_add]
  exact hf

/--
**General 2-Torsion C_4 Gauge-Invariance Theorem:**
In ANY Abelian group `Γ`, adding `f_i + f_{i+1}` with `2·f_i = 0` to the four edges
of a 4-cycle leaves the 4-cycle weight invariant!
-/
theorem c4_two_torsion_gauge_invariant
    (a b c d f0 f1 f2 f3 : G)
    (h0 : Γ.add f0 f0 = Γ.zero) (h1 : Γ.add f1 f1 = Γ.zero)
    (h2 : Γ.add f2 f2 = Γ.zero) (h3 : Γ.add f3 f3 = Γ.zero) :
    Γ.add (Γ.add (Γ.add (Γ.add a (Γ.add f0 f1))
                        (Γ.add b (Γ.add f1 f2)))
                 (Γ.add c (Γ.add f2 f3)))
          (Γ.add d (Γ.add f3 f0)) =
    Γ.add (Γ.add (Γ.add a b) c) d := by
  have hstep : ∀ x y u v : G,
      Γ.add (Γ.add x u) (Γ.add y v) = Γ.add (Γ.add x y) (Γ.add u v) := by
    intro x y u v
    rw [Γ.add_assoc, Γ.add_left_comm u y v, ← Γ.add_assoc]
  have hpot :
      Γ.add (Γ.add (Γ.add (Γ.add f0 f1) (Γ.add f1 f2)) (Γ.add f2 f3)) (Γ.add f3 f0) = Γ.zero := by
    calc Γ.add (Γ.add (Γ.add (Γ.add f0 f1) (Γ.add f1 f2)) (Γ.add f2 f3)) (Γ.add f3 f0)
        = Γ.add (Γ.add f0 f3) (Γ.add f3 f0) := by
          rw [Γ.add_assoc f0 f1 (Γ.add f1 f2), ← Γ.add_assoc f1 f1 f2, h1, Γ.zero_add,
              Γ.add_assoc f0 f2 (Γ.add f2 f3), ← Γ.add_assoc f2 f2 f3, h2, Γ.zero_add]
      _ = Γ.add (Γ.add f0 f0) (Γ.add f3 f3) := by
          rw [Γ.add_comm f3 f0, hstep f0 f0 f3 f3]
      _ = Γ.zero := by rw [h0, h3, Γ.zero_add]
  rw [hstep a b (Γ.add f0 f1) (Γ.add f1 f2),
      hstep (Γ.add a b) c _ (Γ.add f2 f3),
      hstep (Γ.add (Γ.add a b) c) d _ (Γ.add f3 f0),
      hpot, Γ.add_zero]

/-! ## Section 6: Exact Concrete Small-k Witnesses & Exhaustive R(C_4, Z_2^2) = 5 Proof -/

/-- Exact Z_2 × Z_2 operation on Fin 4 (pure lookup table, zero Classical.choice). -/
def z22Add (a b : Fin 4) : Fin 4 :=
  match a.val, b.val with
  | 0, _ => b
  | _, 0 => a
  | 1, 1 => 0 | 1, 2 => 3 | 1, 3 => 2
  | 2, 1 => 3 | 2, 2 => 0 | 2, 3 => 1
  | 3, 1 => 2 | 3, 2 => 1 | 3, 3 => 0
  | _, _ => 0

/-- Exact Z_4 operation on Fin 4. -/
def z4Add (a b : Fin 4) : Fin 4 :=
  ⟨(a.val + b.val) % 4, Nat.mod_lt _ (by decide)⟩

def z22Grp : AbGrp (Fin 4) where
  zero := 0
  add := z22Add
  neg := id
  add_assoc := by decide
  add_comm := by decide
  zero_add := by decide
  add_left_neg := by decide

def z4Grp : AbGrp (Fin 4) where
  zero := 0
  add := z4Add
  neg := fun a => ⟨(4 - a.val) % 4, Nat.mod_lt _ (by decide)⟩
  add_assoc := by decide
  add_comm := by decide
  zero_add := by decide
  add_left_neg := by decide

/-- Gauge-invariance of C_4 sum in Z_2 × Z_2 under arbitrary vertex potentials. -/
theorem z22_c4_potential_invariant (a b c d f0 f1 f2 f3 : Fin 4) :
    z22Add (z22Add (z22Add (z22Add a (z22Add f0 f1))
                           (z22Add b (z22Add f1 f2)))
                   (z22Add c (z22Add f2 f3)))
           (z22Add d (z22Add f3 f0)) =
    z22Add (z22Add (z22Add a b) c) d := by
  have h2 : ∀ x : Fin 4, z22Grp.add x x = z22Grp.zero := by decide
  exact z22Grp.c4_two_torsion_gauge_invariant a b c d f0 f1 f2 f3 (h2 f0) (h2 f1) (h2 f2) (h2 f3)

/-- Gauge-invariance of C_4 sum in Z_4 under {0, 2}-valued vertex potentials. -/
theorem z4_c4_even_potential_invariant (a b c d : Fin 4) (p0 p1 p2 p3 : Bool) :
    let g := fun p : Bool => if p then (2 : Fin 4) else (0 : Fin 4)
    z4Add (z4Add (z4Add (z4Add a (z4Add (g p0) (g p1)))
                        (z4Add b (z4Add (g p1) (g p2))))
                 (z4Add c (z4Add (g p2) (g p3))))
          (z4Add d (z4Add (g p3) (g p0))) =
    z4Add (z4Add (z4Add a b) c) d := by
  intro g
  have h2 : ∀ p : Bool, z4Grp.add (g p) (g p) = z4Grp.zero := by decide
  exact z4Grp.c4_two_torsion_gauge_invariant a b c d (g p0) (g p1) (g p2) (g p3)
    (h2 p0) (h2 p1) (h2 p2) (h2 p3)

/-- Concrete K_4 witness proving R(C_4, Z_2^2) ≥ 5 (all C_4s have nonzero XOR sum). -/
def wK4_Z22 (i j : Fin 4) : Fin 4 :=
  let u := min i.val j.val
  let v := max i.val j.val
  if u = 1 ∧ v = 2 then 1
  else if u = 1 ∧ v = 3 then 2
  else 0

theorem k4_z22_no_zero_c4 :
    ∀ a b c d : Fin 4, a ≠ b → a ≠ c → a ≠ d → b ≠ c → b ≠ d → c ≠ d →
      z22Add (z22Add (z22Add (wK4_Z22 a b) (wK4_Z22 b c)) (wK4_Z22 c d)) (wK4_Z22 d a) ≠ 0 := by
  decide

/-- Concrete K_5 witness proving R(C_4, Z_4) ≥ 6 (all 15 C_4s have nonzero mod-4 sum). -/
def wK5_Z4 (i j : Fin 5) : Fin 4 :=
  let u := min i.val j.val
  let v := max i.val j.val
  match u, v with
  | 0, 1 => 0 | 0, 2 => 2 | 0, 3 => 3 | 0, 4 => 3
  | 1, 2 => 1 | 1, 3 => 0 | 1, 4 => 1
  | 2, 3 => 3 | 2, 4 => 2
  | 3, 4 => 2
  | _, _ => 0

theorem k5_z4_no_zero_c4 :
    ∀ a b c d : Fin 5, a ≠ b → a ≠ c → a ≠ d → b ≠ c → b ≠ d → c ≠ d →
      z4Add (z4Add (z4Add (wK5_Z4 a b) (wK5_Z4 b c)) (wK5_Z4 c d)) (wK5_Z4 d a) ≠ 0 := by
  decide

/-- Pure decidable equality on Fin 4 without BEq/Classical.choice. -/
def fin4Eq (a b : Fin 4) : Bool := Nat.beq a.val b.val

theorem eq_of_fin4Eq {a b : Fin 4} (h : fin4Eq a b = true) : a = b :=
  Fin.ext (Nat.eq_of_beq_eq_true h)

/-- Fast O(1) boolean check for the 15 4-cycles in K_5 with star at 0 gauge-fixed to 0. -/
def hasZeroC4K5Z22 (e12 e13 e14 e23 e24 e34 : Fin 4) : Bool :=
  fin4Eq e12 e13 || fin4Eq e12 e14 || fin4Eq e13 e14 ||
  fin4Eq e12 e23 || fin4Eq e12 e24 || fin4Eq e23 e24 ||
  fin4Eq e13 e23 || fin4Eq e13 e34 || fin4Eq e23 e34 ||
  fin4Eq e14 e24 || fin4Eq e14 e34 || fin4Eq e24 e34 ||
  fin4Eq (z22Add (z22Add (z22Add e12 e23) e34) e14) 0 ||
  fin4Eq (z22Add (z22Add (z22Add e12 e24) e34) e13) 0 ||
  fin4Eq (z22Add (z22Add (z22Add e13 e23) e24) e14) 0

/-- Constructive universal quantifier over Fin 4 without Classical.choice. -/
def allFin4 (p : Fin 4 → Bool) : Bool :=
  p 0 && p 1 && p 2 && p 3

theorem of_allFin4 {p : Fin 4 → Bool} (h : allFin4 p = true) (x : Fin 4) : p x = true := by
  unfold allFin4 at h
  simp only [Bool.and_eq_true] at h
  rcases h with ⟨⟨⟨h0, h1⟩, h2⟩, h3⟩
  match x with
  | ⟨0, _⟩ => exact h0
  | ⟨1, _⟩ => exact h1
  | ⟨2, _⟩ => exact h2
  | ⟨3, _⟩ => exact h3

theorem k5_z22_gauge_fixed_has_zero_c4_bool (e12 e13 e14 e23 e24 e34 : Fin 4) :
    hasZeroC4K5Z22 e12 e13 e14 e23 e24 e34 = true := by
  have hall :
      allFin4 (fun a1 => allFin4 (fun a2 => allFin4 (fun a3 =>
      allFin4 (fun a4 => allFin4 (fun a5 => allFin4 (fun a6 =>
        hasZeroC4K5Z22 a1 a2 a3 a4 a5 a6)))))) = true := rfl
  exact of_allFin4 (of_allFin4 (of_allFin4 (of_allFin4 (of_allFin4 (of_allFin4 hall e12) e13) e14) e23) e24) e34

/-- Complete kernel-certified proof that EVERY gauge-fixed Z_2^2 coloring of K_5 has a zero-sum C_4! -/
theorem k5_z22_gauge_fixed_has_zero_c4 (e12 e13 e14 e23 e24 e34 : Fin 4) :
    let w : Fin 5 → Fin 5 → Fin 4 := fun i j =>
      let u := min i.val j.val
      let v := max i.val j.val
      match u, v with
      | 1, 2 => e12 | 1, 3 => e13 | 1, 4 => e14
      | 2, 3 => e23 | 2, 4 => e24 | 3, 4 => e34
      | _, _ => 0
    ∃ a b c d : Fin 5, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      z22Add (z22Add (z22Add (w a b) (w b c)) (w c d)) (w d a) = 0 := by
  have h := k5_z22_gauge_fixed_has_zero_c4_bool e12 e13 e14 e23 e24 e34
  have hxor_self : ∀ x : Fin 4, z22Add (z22Add (z22Add 0 x) x) 0 = 0 := fun x =>
    match x with
    | ⟨0, _⟩ => rfl
    | ⟨1, _⟩ => rfl
    | ⟨2, _⟩ => rfl
    | ⟨3, _⟩ => rfl
  have hEq : ∀ x y : Fin 4, fin4Eq x y = true → x = y := fun _ _ hxy => eq_of_fin4Eq hxy
  unfold hasZeroC4K5Z22 at h
  simp only [Bool.or_eq_true] at h
  rcases h with (((((((((((((h1 | h2) | h3) | h4) | h5) | h6) | h7) | h8) | h9) | h10) | h11) | h12) | h13) | h14) | h15
  · exact ⟨0, 2, 1, 3, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h1]; exact hxor_self _⟩
  · exact ⟨0, 2, 1, 4, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h2]; exact hxor_self _⟩
  · exact ⟨0, 3, 1, 4, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h3]; exact hxor_self _⟩
  · exact ⟨0, 1, 2, 3, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h4]; exact hxor_self _⟩
  · exact ⟨0, 1, 2, 4, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h5]; exact hxor_self _⟩
  · exact ⟨0, 3, 2, 4, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h6]; exact hxor_self _⟩
  · exact ⟨0, 1, 3, 2, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h7]; exact hxor_self _⟩
  · exact ⟨0, 1, 3, 4, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h8]; exact hxor_self _⟩
  · exact ⟨0, 2, 3, 4, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h9]; exact hxor_self _⟩
  · exact ⟨0, 1, 4, 2, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h10]; exact hxor_self _⟩
  · exact ⟨0, 1, 4, 3, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h11]; exact hxor_self _⟩
  · exact ⟨0, 2, 4, 3, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; rw [hEq _ _ h12]; exact hxor_self _⟩
  · exact ⟨1, 2, 3, 4, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; exact hEq _ _ h13⟩
  · exact ⟨1, 2, 4, 3, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; exact hEq _ _ h14⟩
  · exact ⟨1, 3, 2, 4, by decide, by decide, by decide, by decide, by decide, by decide, by dsimp; exact hEq _ _ h15⟩

/--
**End-to-End Unconditional Theorem `R(C_4, Z_2^2) ≤ 5`:**
Composes vertex-potential gauge-fixing (`f(0) = 0`, `f(i) = w(0,i)`), `z22_c4_potential_invariant`,
and `k5_z22_gauge_fixed_has_zero_c4` to certify that EVERY symmetric `Z_2^2`-edge-coloring of `K_5`
contains a zero-sum `C_4` (entirely inside Lean 4, zero `Classical.choice`).
-/
theorem k5_z22_any_coloring_has_zero_c4 (w : Fin 5 → Fin 5 → Fin 4)
    (hsym : ∀ i j : Fin 5, w i j = w j i) :
    ∃ a b c d : Fin 5, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      z22Add (z22Add (z22Add (w a b) (w b c)) (w c d)) (w d a) = 0 := by
  let f : Fin 5 → Fin 4 := fun i => if i = 0 then 0 else w 0 i
  let wt : Fin 5 → Fin 5 → Fin 4 := fun i j => z22Add (w i j) (z22Add (f i) (f j))
  have hf0 : f 0 = 0 := rfl
  have hwt_match :
      ∀ i j : Fin 5, i ≠ j →
        wt i j =
          (let u := min i.val j.val
           let v := max i.val j.val
           match u, v with
           | 1, 2 => wt 1 2 | 1, 3 => wt 1 3 | 1, 4 => wt 1 4
           | 2, 3 => wt 2 3 | 2, 4 => wt 2 4 | 3, 4 => wt 3 4
           | _, _ => 0) := by
    have h0r : ∀ x : Fin 4, z22Add x 0 = x := z22Grp.add_zero
    have h0l : ∀ x : Fin 4, z22Add 0 x = x := z22Grp.zero_add
    have hself : ∀ x : Fin 4, z22Add x x = 0 := fun x => z22Grp.add_right_neg x
    have hcomm : ∀ x y : Fin 4, z22Add x y = z22Add y x := z22Grp.add_comm
    have hwt_sym : ∀ i j : Fin 5, wt i j = wt j i := by
      intro i j; dsimp only [wt]; rw [hsym i j, hcomm (f i) (f j)]
    have hwt_0 : ∀ j : Fin 5, j ≠ 0 → wt 0 j = 0 := by
      intro j hj
      dsimp only [wt, f]
      have hne : ¬ (j = 0) := hj
      rw [ite_eq_left_iff.mpr (fun h => absurd rfl h),
          ite_eq_right_iff.mpr (fun h => absurd h hne), h0l, hself]
    intro i j hij
    match i, j with
    | ⟨0, _⟩, ⟨0, _⟩ => exact absurd rfl hij
    | ⟨0, _⟩, ⟨1, _⟩ => exact hwt_0 1 (by decide)
    | ⟨0, _⟩, ⟨2, _⟩ => exact hwt_0 2 (by decide)
    | ⟨0, _⟩, ⟨3, _⟩ => exact hwt_0 3 (by decide)
    | ⟨0, _⟩, ⟨4, _⟩ => exact hwt_0 4 (by decide)
    | ⟨1, _⟩, ⟨0, _⟩ => rw [hwt_sym]; exact hwt_0 1 (by decide)
    | ⟨2, _⟩, ⟨0, _⟩ => rw [hwt_sym]; exact hwt_0 2 (by decide)
    | ⟨3, _⟩, ⟨0, _⟩ => rw [hwt_sym]; exact hwt_0 3 (by decide)
    | ⟨4, _⟩, ⟨0, _⟩ => rw [hwt_sym]; exact hwt_0 4 (by decide)
    | ⟨1, _⟩, ⟨1, _⟩ => exact absurd rfl hij
    | ⟨1, _⟩, ⟨2, _⟩ => rfl
    | ⟨1, _⟩, ⟨3, _⟩ => rfl
    | ⟨1, _⟩, ⟨4, _⟩ => rfl
    | ⟨2, _⟩, ⟨1, _⟩ => exact hwt_sym 2 1
    | ⟨2, _⟩, ⟨2, _⟩ => exact absurd rfl hij
    | ⟨2, _⟩, ⟨3, _⟩ => rfl
    | ⟨2, _⟩, ⟨4, _⟩ => rfl
    | ⟨3, _⟩, ⟨1, _⟩ => exact hwt_sym 3 1
    | ⟨3, _⟩, ⟨2, _⟩ => exact hwt_sym 3 2
    | ⟨3, _⟩, ⟨3, _⟩ => exact absurd rfl hij
    | ⟨3, _⟩, ⟨4, _⟩ => rfl
    | ⟨4, _⟩, ⟨1, _⟩ => exact hwt_sym 4 1
    | ⟨4, _⟩, ⟨2, _⟩ => exact hwt_sym 4 2
    | ⟨4, _⟩, ⟨3, _⟩ => exact hwt_sym 4 3
    | ⟨4, _⟩, ⟨4, _⟩ => exact absurd rfl hij
  rcases k5_z22_gauge_fixed_has_zero_c4 (wt 1 2) (wt 1 3) (wt 1 4) (wt 2 3) (wt 2 4) (wt 3 4) with
    ⟨a, b, c, d, hab, hac, had, hbc, hbd, hcd, hsum⟩
  refine ⟨a, b, c, d, hab, hac, had, hbc, hbd, hcd, ?_⟩
  rw [← z22_c4_potential_invariant (w a b) (w b c) (w c d) (w d a) (f a) (f b) (f c) (f d)]
  change z22Add (z22Add (z22Add (wt a b) (wt b c)) (wt c d)) (wt d a) = 0
  rw [hwt_match a b hab, hwt_match b c hbc, hwt_match c d hcd, hwt_match d a (Ne.symm had)]
  exact hsum

end AbGrp
end AbelianZeroSumCycles
