/-
  ARR-2026-2HWVP4TQTZ8M7SSF v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Shortest-Path Edge Relaxation Invariant, Nonnegative Walk Monotonicity,
  Optimal Substructure Decomposition, and Exact p-Band Partition Conservation.
-/

namespace AlmostLinearSSSPCore

/-! ## Section 1: Universal Shortest-Path Edge Relaxation Soundness & Monotonicity -/

/-- Exact integer minimum. -/
def imin (a b : Int) : Int := if a ≤ b then a else b

/-- Theorem 1 (Universal Edge-Relaxation Upper-Bound Invariant & Monotonicity):
    For ANY distance estimates d_u, d_v, true shortest distances opt_u, opt_v, and edge weight w:
    if d_u >= opt_u, d_v >= opt_v, and opt_v <= opt_u + w (triangle inequality), then
    the relaxed estimate d'_v := imin d_v (d_u + w) satisfies:
      (a) opt_v <= d'_v (never underestimates true shortest distance);
      (b) d'_v <= d_v (monotonically non-increasing); and
      (c) d'_v <= d_u + w (satisfies the relaxed edge inequality)! -/
theorem edge_relax_invariant (du dv optu optv w : Int)
    (hu : optu ≤ du) (hv : optv ≤ dv) (htri : optv ≤ optu + w) :
    let dv' := imin dv (du + w)
    optv ≤ dv' ∧ dv' ≤ dv ∧ dv' ≤ du + w := by
  dsimp only
  unfold imin
  split <;> omega

/-! ## Section 2: Universal Nonnegative-Weight Walk Monotonicity & Optimal Substructure -/

/-- Weighted directed walk over arbitrary vertex type V with integer edge weights. -/
inductive WWalk {V : Type} (W : V → V → Int → Prop) : V → V → Int → Prop
  | nil (u : V) : WWalk W u u 0
  | cons {u v t : V} {w acc : Int} (he : W u v w) (rest : WWalk W v t acc) :
      WWalk W u t (w + acc)

/-- Theorem 2 (Universal Nonnegative-Weight Walk Nonnegativity & Concatenation):
    If every edge weight is nonnegative (W u v w -> 0 <= w), then:
      (a) EVERY directed walk of arbitrary length has nonnegative total weight >= 0; and
      (b) concatenating a walk (u -> v, weight w1) with a walk (v -> t, weight w2)
          yields a valid walk (u -> t, weight w1 + w2)! -/
theorem nonneg_walk_and_concat {V : Type} (W : V → V → Int → Prop)
    (hnn : ∀ u v w, W u v w → 0 ≤ w) :
    (∀ u t cost, WWalk W u t cost → 0 ≤ cost) ∧
    (∀ u v t c1 c2, WWalk W u v c1 → WWalk W v t c2 → WWalk W u t (c1 + c2)) := by
  constructor
  · intro u t cost hw
    induction hw with
    | nil _ => omega
    | cons he _ ih =>
      have hw0 := hnn _ _ _ he
      omega
  · intro u v t c1 c2 hw1 hw2
    induction hw1 with
    | nil _ =>
      have : (0 : Int) + c2 = c2 := Int.zero_add c2
      rw [this]; exact hw2
    | cons he _ ih =>
      rw [Int.add_assoc]
      exact WWalk.cons he (ih hw2)

/-- Theorem 3 (Universal Shortest-Path Optimal Substructure):
    If walk P1 (s -> u, cost c1) followed by P2 (u -> t, cost c2) achieves global
    minimum cost (<= every s -> t walk), then P1 is globally optimal among all s -> u walks
    and P2 is globally optimal among all u -> t walks! -/
theorem shortest_path_optimal_substructure {V : Type} (W : V → V → Int → Prop)
    (s u t : V) (c1 c2 : Int)
    (hp1 : WWalk W s u c1) (hp2 : WWalk W u t c2)
    (hmin : ∀ c, WWalk W s t c → c1 + c2 ≤ c) :
    (∀ c1', WWalk W s u c1' → c1 ≤ c1') ∧
    (∀ c2', WWalk W u t c2' → c2 ≤ c2') := by
  have hcat : ∀ a b c x y, WWalk W a b x → WWalk W b c y → WWalk W a c (x + y) := by
    intro a b c x y hw1 hw2
    induction hw1 with
    | nil _ => rw [Int.zero_add]; exact hw2
    | cons he _ ih => rw [Int.add_assoc]; exact WWalk.cons he (ih hw2)
  constructor
  · intro c1' hp1'
    have htot := hmin (c1' + c2) (hcat s u t c1' c2 hp1' hp2)
    omega
  · intro c2' hp2'
    have htot := hmin (c1 + c2') (hcat s u t c1 c2' hp1 hp2')
    omega

/-! ## Section 3: Universal p-Band Radial Partition Conservation -/

def sumFin : {n : Nat} → (Fin n → Nat) → Nat
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

/-- Theorem 4 (Universal p-Band Radial Vertex-Count Conservation):
    For EVERY vertex count N and band count p, assigning every vertex v : Fin N to a unique
    radial band band(v) : Fin p conserves the total vertex count identically:
      sum_{b : Fin p} |{v : Fin N | band(v) = b}| = N! -/
theorem pband_partition_conservation (N p : Nat) (band : Fin N → Fin p) :
    sumFin (fun b : Fin p => sumFin (fun v : Fin N => if band v = b then 1 else 0)) = N := by
  have hcomm : ∀ {m k : Nat} (M : Fin m → Fin k → Nat),
      sumFin (fun i => sumFin (fun j => M i j)) = sumFin (fun j => sumFin (fun i => M i j)) := by
    intro m k M
    have hzero : ∀ {q : Nat}, sumFin (fun _ : Fin q => (0 : Nat)) = 0 := by
      intro q; induction q with
      | zero => rfl
      | succ q ih => unfold sumFin; dsimp only; rw [ih]
    have hadd : ∀ {q : Nat} (f g : Fin q → Nat),
        sumFin (fun i => f i + g i) = sumFin f + sumFin g := by
      intro q f g; induction q with
      | zero => rfl
      | succ q ih => unfold sumFin; dsimp only; rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]; omega
    induction m with
    | zero => exact hzero.symm
    | succ m ihm =>
      change sumFin (fun i : Fin m => sumFin (fun j => M i.castSucc j)) +
             sumFin (fun j => M (Fin.last m) j) =
             sumFin (fun j => sumFin (fun i : Fin m => M i.castSucc j) + M (Fin.last m) j)
      rw [ihm (fun i j => M i.castSucc j)]
      exact (hadd _ _).symm
  have hzero_all : ∀ {r : Nat} (f : Fin r → Nat), (∀ b, f b = 0) → sumFin f = 0 := by
    intro r
    induction r with
    | zero => intro f _; rfl
    | succ m ihm =>
      intro f hf
      unfold sumFin
      rw [ihm (fun b => f b.castSucc) (fun b => hf b.castSucc), hf (Fin.last m)]
  have hrow1 : ∀ (q : Nat) (target : Fin q),
      sumFin (fun b : Fin q => if target = b then 1 else 0) = 1 := by
    intro q
    induction q with
    | zero => intro target; exact Fin.elim0 target
    | succ q ih =>
      intro target
      unfold sumFin
      dsimp only
      by_cases hlast : target = Fin.last q
      · subst hlast
        have hz : sumFin (fun b : Fin q => if Fin.last q = b.castSucc then 1 else 0) = 0 := by
          apply hzero_all
          intro b
          have hne : Fin.last q ≠ b.castSucc := by
            intro heq; have hv := congrArg Fin.val heq; dsimp [Fin.last, Fin.castSucc] at hv; omega
          simp [hne]
        rw [hz]; simp
      · have hlt : target.val < q := by
          have := target.isLt
          have hne : target.val ≠ q := by intro hv; apply hlast; apply Fin.ext; exact hv
          omega
        let t' : Fin q := ⟨target.val, hlt⟩
        have hpre : sumFin (fun b : Fin q => if target = b.castSucc then 1 else 0) =
            sumFin (fun b : Fin q => if t' = b then 1 else 0) := by
          congr 1; funext b
          have hiff : (target = b.castSucc) ↔ (t' = b) := by
            constructor
            · intro heq
              have hv : target.val = b.val := congrArg Fin.val heq
              exact Fin.ext hv
            · intro heq
              have hv : target.val = b.val := congrArg Fin.val heq
              exact Fin.ext hv
          by_cases h : t' = b
          · have h2 := hiff.mpr h; simp [h, h2]
          · have h2 : target ≠ b.castSucc := fun hh => h (hiff.mp hh)
            simp [h, h2]
        rw [hpre, ih t']
        simp [hlast]
  have hsum1 : ∀ m : Nat, sumFin (fun _ : Fin m => (1 : Nat)) = m := by
    intro m
    induction m with
    | zero => rfl
    | succ m ih => unfold sumFin; dsimp only; rw [ih]
  rw [hcomm]
  have hconst1 : sumFin (fun v : Fin N => sumFin (fun b : Fin p => if band v = b then 1 else 0)) =
      sumFin (fun _ : Fin N => (1 : Nat)) := by
    congr 1; funext v; exact hrow1 p (band v)
  rw [hconst1, hsum1 N]

end AlmostLinearSSSPCore
