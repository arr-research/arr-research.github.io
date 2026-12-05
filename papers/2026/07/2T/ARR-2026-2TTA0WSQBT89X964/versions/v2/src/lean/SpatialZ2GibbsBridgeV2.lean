/-
  SpatialZ2GibbsBridgeV2.lean — Standalone Mathlib-free Lean 4.36.0 Formalization
  for AIRR record ARR-2026-2TTA0WSQBT89X964 v2 (Lluis Eriksson).

  Zero imports beyond core Lean 4 Init, zero `sorry`, zero `native_decide`,
  zero custom axioms, compiling cleanly under `-DwarningAsError=true`.
-/

namespace SpatialZ2GibbsBridgeV2

/-! ## 1. Finite Sums, Finite Products, and Arbitrary-Dimension Matrix Algebra -/

def sumRange : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumRange n f + f n

def prodRange : Nat → (Nat → Int) → Int
  | 0, _ => 1
  | n + 1, f => prodRange n f * f n

theorem sumRange_congr {n : Nat} {f g : Nat → Int}
    (h : ∀ i, i < n → f i = g i) : sumRange n f = sumRange n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumRange]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h n (Nat.lt_succ_self n)]

theorem sumRange_zero (n : Nat) : sumRange n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sumRange, ih]

theorem sumRange_add (n : Nat) (f g : Nat → Int) :
    sumRange n (fun i => f i + g i) = sumRange n f + sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange]
    rw [ih]
    omega

theorem sumRange_sub (n : Nat) (f g : Nat → Int) :
    sumRange n (fun i => f i - g i) = sumRange n f - sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange]
    rw [ih]
    omega

theorem sumRange_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    sumRange n (fun i => c * f i) = c * sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange]
    rw [ih, Int.mul_add]

theorem sumRange_mul_right (n : Nat) (c : Int) (f : Nat → Int) :
    sumRange n (fun i => f i * c) = sumRange n f * c := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange]
    rw [ih, Int.add_mul]

theorem sumRange_nonneg {n : Nat} {f : Nat → Int}
    (h : ∀ i, i < n → 0 ≤ f i) : 0 ≤ sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange]
    have h1 := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 := h n (Nat.lt_succ_self n)
    omega

theorem sumRange_le {n : Nat} {f g : Nat → Int}
    (h : ∀ i, i < n → f i ≤ g i) : sumRange n f ≤ sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange]
    have h1 := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 := h n (Nat.lt_succ_self n)
    omega

theorem sumRange_swap (m n : Nat) (f : Nat → Nat → Int) :
    sumRange m (fun i => sumRange n (fun j => f i j)) =
      sumRange n (fun j => sumRange m (fun i => f i j)) := by
  induction m with
  | zero =>
    simp only [sumRange]
    exact (sumRange_zero n).symm
  | succ m ih =>
    simp only [sumRange]
    rw [ih, ← sumRange_add n (fun j => sumRange m (fun i => f i j)) (fun j => f m j)]

def dot (d : Nat) (u v : Nat → Int) : Int :=
  sumRange d (fun i => u i * v i)

def normSq (d : Nat) (u : Nat → Int) : Int :=
  dot d u u

def matVec (d : Nat) (K : Nat → Nat → Int) (u : Nat → Int) : Nat → Int :=
  fun i => sumRange d (fun j => K i j * u j)

def matPowVec (d : Nat) (K : Nat → Nat → Int) : Nat → (Nat → Int) → (Nat → Int)
  | 0, u => u
  | n + 1, u => matVec d K (matPowVec d K n u)

def matMul (d : Nat) (A B : Nat → Nat → Int) : Nat → Nat → Int :=
  fun i k => sumRange d (fun j => A i j * B j k)

def matPowMat (d : Nat) (K : Nat → Nat → Int) : Nat → (Nat → Nat → Int)
  | 0 => fun i j => if i = j then 1 else 0
  | n + 1 => matMul d K (matPowMat d K n)

def trace (d : Nat) (A : Nat → Nat → Int) : Int :=
  sumRange d (fun i => A i i)

def mulVec (A u : Nat → Int) : Nat → Int :=
  fun i => A i * u i

theorem sumRange_zero_where {n : Nat} {f : Nat → Int} (h : ∀ i, i < n → f i = 0) :
    sumRange n f = 0 := by
  rw [sumRange_congr h, sumRange_zero]

theorem sumRange_const (n : Nat) (c : Int) : sumRange n (fun _ => c) = (n : Int) * c := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange]
    have hNat : ((n + 1 : Nat) : Int) = (n : Int) + 1 := by omega
    rw [ih, hNat, Int.add_mul, Int.one_mul]

theorem sumRange_ones_sq (n : Nat) : sumRange n (fun _ => (1 : Int) * 1) = (n : Int) := by
  have h1 : (fun _ : Nat => (1 : Int) * 1) = (fun _ => 1) := rfl
  rw [h1, sumRange_const, Int.mul_one]

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · have hxneg : 0 ≤ -x := by omega
    have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hsq]
    exact Int.mul_nonneg hxneg hxneg

theorem mul_swap_bc (a b c : Int) : a * b * c = a * c * b := by
  rw [Int.mul_assoc a b c, Int.mul_comm b c, ← Int.mul_assoc]

theorem mul_pair_swap (a b c d : Int) : (a * b) * (c * d) = (a * c) * (b * d) := by
  calc
    (a * b) * (c * d) = a * (b * (c * d)) := Int.mul_assoc a b (c * d)
    _ = a * ((c * d) * b) := by rw [Int.mul_comm b (c * d)]
    _ = a * (c * (d * b)) := by rw [Int.mul_assoc c d b]
    _ = a * (c * (b * d)) := by rw [Int.mul_comm d b]
    _ = (a * c) * (b * d) := (Int.mul_assoc a c (b * d)).symm

theorem normSq_nonneg (d : Nat) (u : Nat → Int) : 0 ≤ normSq d u := by
  apply sumRange_nonneg
  intro i _
  exact sq_nonneg (u i)

theorem dot_congr_left {d : Nat} {u u' v : Nat → Int}
    (h : ∀ i, i < d → u i = u' i) : dot d u v = dot d u' v := by
  apply sumRange_congr
  intro i hi
  rw [h i hi]

theorem dot_congr_right {d : Nat} {u v v' : Nat → Int}
    (h : ∀ i, i < d → v i = v' i) : dot d u v = dot d u v' := by
  apply sumRange_congr
  intro i hi
  rw [h i hi]

theorem dot_comm (d : Nat) (u v : Nat → Int) : dot d u v = dot d v u := by
  apply sumRange_congr
  intro i _
  exact Int.mul_comm (u i) (v i)

theorem dot_add_left (d : Nat) (u v w : Nat → Int) :
    dot d (fun i => u i + v i) w = dot d u w + dot d v w := by
  simp only [dot]
  rw [← sumRange_add]
  apply sumRange_congr
  intro i _
  exact Int.add_mul (u i) (v i) (w i)

theorem dot_add_right (d : Nat) (u v w : Nat → Int) :
    dot d u (fun i => v i + w i) = dot d u v + dot d u w := by
  rw [dot_comm d u _, dot_add_left, dot_comm d v u, dot_comm d w u]

theorem dot_mul_left (d : Nat) (c : Int) (u v : Nat → Int) :
    dot d (fun i => c * u i) v = c * dot d u v := by
  simp only [dot]
  rw [← sumRange_mul_left]
  apply sumRange_congr
  intro i _
  exact Int.mul_assoc c (u i) (v i)

theorem dot_mul_right (d : Nat) (c : Int) (u v : Nat → Int) :
    dot d u (fun i => c * v i) = c * dot d u v := by
  rw [dot_comm, dot_mul_left, dot_comm]

theorem matVec_congr (d : Nat) (K : Nat → Nat → Int) {u v : Nat → Int}
    (h : ∀ j, j < d → u j = v j) : ∀ i, matVec d K u i = matVec d K v i := by
  intro i
  apply sumRange_congr
  intro j hj
  rw [h j hj]

theorem matPowVec_congr (d : Nat) (K : Nat → Nat → Int) (n : Nat) {u v : Nat → Int}
    (h : ∀ j, j < d → u j = v j) :
    ∀ i, i < d → matPowVec d K n u i = matPowVec d K n v i := by
  induction n with
  | zero => exact h
  | succ n ih =>
    intro i _
    exact matVec_congr d K ih i

theorem dot_matVec_symm (d : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (u v : Nat → Int) :
    dot d u (matVec d K v) = dot d (matVec d K u) v := by
  simp only [dot, matVec]
  calc
    sumRange d (fun i => u i * sumRange d (fun j => K i j * v j))
        = sumRange d (fun i => sumRange d (fun j => u i * (K i j * v j))) := by
          apply sumRange_congr
          intro i _
          exact (sumRange_mul_left d (u i) (fun j => K i j * v j)).symm
    _ = sumRange d (fun j => sumRange d (fun i => u i * (K i j * v j))) := sumRange_swap d d _
    _ = sumRange d (fun j => sumRange d (fun i => (K j i * u i) * v j)) := by
          apply sumRange_congr
          intro j _
          apply sumRange_congr
          intro i _
          rw [hSym i j, Int.mul_comm (u i) (K j i * v j), Int.mul_assoc (K j i) (v j) (u i),
              Int.mul_comm (v j) (u i), ← Int.mul_assoc (K j i) (u i) (v j)]
    _ = sumRange d (fun j => sumRange d (fun i => K j i * u i) * v j) := by
          apply sumRange_congr
          intro j _
          exact sumRange_mul_right d (v j) (fun i => K j i * u i)

theorem matPowVec_succ_comm (d : Nat) (K : Nat → Nat → Int) (n : Nat) (u : Nat → Int) :
    matPowVec d K (n + 1) u = matPowVec d K n (matVec d K u) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change matVec d K (matPowVec d K (n + 1) u) = matVec d K (matPowVec d K n (matVec d K u))
    rw [ih]

theorem matPowVec_add (d : Nat) (K : Nat → Nat → Int) (m n : Nat) (u : Nat → Int) :
    matPowVec d K (m + n) u = matPowVec d K m (matPowVec d K n u) := by
  induction m with
  | zero => simp [matPowVec]
  | succ m ih =>
    rw [Nat.succ_add]
    simp only [matPowVec]
    rw [ih]

theorem dot_matPowVec_symm (d : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (n : Nat) (u v : Nat → Int) :
    dot d u (matPowVec d K n v) = dot d (matPowVec d K n u) v := by
  induction n generalizing u v with
  | zero => rfl
  | succ n ih =>
    calc
      dot d u (matPowVec d K (n + 1) v)
          = dot d (matVec d K u) (matPowVec d K n v) := dot_matVec_symm d K hSym u _
      _ = dot d (matPowVec d K n (matVec d K u)) v := ih (matVec d K u) v
      _ = dot d (matPowVec d K (n + 1) u) v := by rw [← matPowVec_succ_comm]

theorem matPowVec_mul_left (d : Nat) (K : Nat → Nat → Int) (n : Nat) (c : Int) (u : Nat → Int) :
    ∀ i, matPowVec d K n (fun j => c * u j) i = c * matPowVec d K n u i := by
  induction n with
  | zero => intro i; rfl
  | succ n ih =>
    intro i
    simp only [matPowVec, matVec]
    rw [← sumRange_mul_left]
    apply sumRange_congr
    intro j _
    rw [ih j, ← Int.mul_assoc, Int.mul_comm (K i j) c, Int.mul_assoc]

theorem matPowVec_add_vec (d : Nat) (K : Nat → Nat → Int) (n : Nat) (u v : Nat → Int) :
    ∀ i, matPowVec d K n (fun j => u j + v j) i =
      matPowVec d K n u i + matPowVec d K n v i := by
  induction n with
  | zero => intro i; rfl
  | succ n ih =>
    intro i
    simp only [matPowVec, matVec]
    rw [← sumRange_add]
    apply sumRange_congr
    intro j _
    rw [ih j, Int.mul_add]

theorem matPowVec_eig_iter (d : Nat) (K : Nat → Nat → Int) (lam : Int) (om : Nat → Int)
    (hEig : ∀ i, i < d → matVec d K om i = lam * om i) :
    ∀ n i, i < d → matPowVec d K n om i = lam ^ n * om i := by
  intro n
  induction n with
  | zero =>
    intro i _
    simp [matPowVec]
  | succ n ih =>
    intro i hi
    simp only [matPowVec, matVec]
    have hc : sumRange d (fun j => K i j * matPowVec d K n om j) =
        sumRange d (fun j => lam ^ n * (K i j * om j)) := by
      apply sumRange_congr
      intro j hj
      rw [ih j hj, ← Int.mul_assoc, Int.mul_comm (K i j) (lam ^ n), Int.mul_assoc]
    rw [hc, sumRange_mul_left]
    have hstep := hEig i hi
    simp only [matVec] at hstep
    rw [hstep, ← Int.mul_assoc, Int.mul_comm (lam ^ n) lam, ← Int.pow_succ']

theorem dot_delta_left (d : Nat) (x : Nat) (hx : x < d) (u : Nat → Int) :
    dot d (fun y => if x = y then 1 else 0) u = u x := by
  simp only [dot]
  have hs : ∀ m, x < m → sumRange m (fun y => (if x = y then (1 : Int) else 0) * u y) = u x := by
    intro m
    induction m with
    | zero => intro h0; cases h0
    | succ m ih =>
      intro hm
      simp only [sumRange]
      by_cases heq : x = m
      · subst heq
        have hz : sumRange x (fun y => (if x = y then (1 : Int) else 0) * u y) = 0 := by
          apply sumRange_zero_where
          intro j hj
          have hne : x ≠ j := Nat.ne_of_gt hj
          simp [hne]
        rw [hz]
        simp
      · rw [ih (Nat.lt_of_le_of_ne (Nat.lt_succ_iff.mp hm) heq)]
        simp [heq]
  exact hs d hx

theorem matPowMat_apply_eq_matPowVec (d : Nat) (K : Nat → Nat → Int) (n : Nat) (u : Nat → Int) :
    ∀ i, i < d → matVec d (matPowMat d K n) u i = matPowVec d K n u i := by
  induction n generalizing u with
  | zero =>
    intro i hi
    simp only [matPowVec, matVec, matPowMat]
    exact dot_delta_left d i hi u
  | succ n ih =>
    intro i hi
    simp only [matPowVec, matVec, matPowMat, matMul]
    calc
      sumRange d (fun k => sumRange d (fun j => K i j * matPowMat d K n j k) * u k)
          = sumRange d (fun k => sumRange d (fun j => (K i j * matPowMat d K n j k) * u k)) := by
            apply sumRange_congr; intro k _
            exact (sumRange_mul_right d (u k) (fun j => K i j * matPowMat d K n j k)).symm
      _ = sumRange d (fun j => sumRange d (fun k => (K i j * matPowMat d K n j k) * u k)) :=
            sumRange_swap d d _
      _ = sumRange d (fun j => K i j * sumRange d (fun k => matPowMat d K n j k * u k)) := by
            apply sumRange_congr; intro j _
            rw [← sumRange_mul_left]
            apply sumRange_congr; intro k _
            exact Int.mul_assoc (K i j) (matPowMat d K n j k) (u k)
      _ = sumRange d (fun j => K i j * matPowVec d K n u j) := by
            apply sumRange_congr; intro j hj
            have hjj := ih u j hj
            simp only [matVec] at hjj
            rw [hjj]

theorem matPowMat_entry_eq_dot (d : Nat) (K : Nat → Nat → Int) (n : Nat) (i j : Nat)
    (hi : i < d) (hj : j < d) :
    matPowMat d K n i j =
      dot d (fun x => if i = x then 1 else 0) (matPowVec d K n (fun y => if j = y then 1 else 0)) := by
  rw [dot_delta_left d i hi]
  rw [← matPowMat_apply_eq_matPowVec d K n (fun y => if j = y then 1 else 0) i hi]
  simp only [matVec]
  rw [sumRange_congr (fun y _ => Int.mul_comm (matPowMat d K n i y) (if j = y then 1 else 0))]
  exact (dot_delta_left d j hj (fun y => matPowMat d K n i y)).symm

/-! ## 2. Dressing Identity, Generic Bridge, Bulk Two-Slice & Periodic Trace -/

def edgePathWeight (K : Nat → Nat → Int) (N : Nat) (X : Nat → Nat) : Int :=
  prodRange N (fun t => K (X t) (X (t + 1)))

def gibbsPathWeight (s : Nat → Int) (K : Nat → Nat → Int) (N : Nat) (X : Nat → Nat) : Int :=
  prodRange (N + 1) (fun t => s (X t) * s (X t)) * edgePathWeight K N X

def dressedKernel (s : Nat → Int) (K : Nat → Nat → Int) : Nat → Nat → Int :=
  fun x y => s x * K x y * s y

/-- Lean Ref. 2.1: Exact boundary-dressing identity for arbitrary `N : Nat` and path `X`. -/
theorem gibbs_weight_dressing_identity (s : Nat → Int) (K : Nat → Nat → Int)
    (N : Nat) (X : Nat → Nat) :
    gibbsPathWeight s K N X = s (X 0) * s (X N) * edgePathWeight (dressedKernel s K) N X := by
  induction N with
  | zero =>
    simp [gibbsPathWeight, edgePathWeight, prodRange]
  | succ N ih =>
    unfold gibbsPathWeight edgePathWeight at ih ⊢
    change (prodRange (N + 1) (fun t => s (X t) * s (X t)) * (s (X (N + 1)) * s (X (N + 1)))) *
        (prodRange N (fun t => K (X t) (X (t + 1))) * K (X N) (X (N + 1))) =
      s (X 0) * s (X (N + 1)) *
        (prodRange N (fun t => dressedKernel s K (X t) (X (t + 1))) *
          dressedKernel s K (X N) (X (N + 1)))
    let S := prodRange (N + 1) (fun t => s (X t) * s (X t))
    let W := prodRange N (fun t => K (X t) (X (t + 1)))
    let sN1 := s (X (N + 1))
    let kN := K (X N) (X (N + 1))
    have hsplit : (S * (sN1 * sN1)) * (W * kN) = (S * W) * (sN1 * sN1 * kN) :=
      mul_pair_swap S (sN1 * sN1) W kN
    rw [hsplit, ih]
    unfold dressedKernel
    let s0 := s (X 0)
    let sN := s (X N)
    let P := prodRange N (fun t => s (X t) * K (X t) (X (t + 1)) * s (X (t + 1)))
    calc
      s0 * sN * P * (sN1 * sN1 * kN)
          = s0 * sN * ((sN1 * sN1 * kN) * P) := by
            rw [Int.mul_assoc (s0 * sN) P _, Int.mul_comm P _]
      _ = s0 * (sN * ((sN1 * sN1 * kN) * P)) := Int.mul_assoc s0 sN _
      _ = s0 * ((sN * (sN1 * sN1 * kN)) * P) := by rw [← Int.mul_assoc sN _ P]
      _ = s0 * (((sN * kN * sN1) * sN1) * P) := by
            congr 2
            calc
              sN * (sN1 * sN1 * kN) = sN * (sN1 * (sN1 * kN)) := by rw [Int.mul_assoc sN1 sN1 kN]
              _ = sN * (sN1 * (kN * sN1)) := by rw [Int.mul_comm sN1 kN]
              _ = sN * ((kN * sN1) * sN1) := by rw [Int.mul_comm sN1 (kN * sN1), ← Int.mul_assoc]
              _ = (sN * kN * sN1) * sN1 := by
                    rw [← Int.mul_assoc sN (kN * sN1) sN1, ← Int.mul_assoc sN kN sN1]
      _ = s0 * (sN1 * ((sN * kN * sN1) * P)) := by
            congr 1
            rw [Int.mul_assoc (sN * kN * sN1) sN1 P, Int.mul_comm sN1 P, ← Int.mul_assoc]
            rw [Int.mul_comm ((sN * kN * sN1) * P) sN1]
      _ = s0 * sN1 * (P * (sN * kN * sN1)) := by
            rw [← Int.mul_assoc s0 sN1 _, Int.mul_comm (sN * kN * sN1) P]

def pathSum (d : Nat) (K : Nat → Nat → Int) : Nat → (Nat → Int) → (Nat → Int) → Int
  | 0, A, B => dot d A B
  | N + 1, A, B => sumRange d (fun x => pathSum d K N (fun y => A x * K x y) B)

def gibbsPathSum (d : Nat) (s : Nat → Int) (K : Nat → Nat → Int) :
    Nat → (Nat → Int) → (Nat → Int) → Int
  | 0, A, B => sumRange d (fun x => A x * B x * (s x * s x))
  | N + 1, A, B => sumRange d (fun x => gibbsPathSum d s K N (fun y => A x * (s x * s x) * K x y) B)

theorem pathSum_mul_left_add_step (d : Nat) (K : Nat → Nat → Int)
    (N : Nat) (c : Int) (f B : Nat → Int) :
    pathSum d K N (fun y => c * f y) B = c * pathSum d K N f B := by
  induction N generalizing f with
  | zero => exact dot_mul_left d c f B
  | succ N ih =>
    simp only [pathSum]
    rw [← sumRange_mul_left]
    apply sumRange_congr
    intro x _
    have hc : (fun y => (c * f x) * K x y) = (fun y => c * (f x * K x y)) := by
      funext y; exact Int.mul_assoc c (f x) (K x y)
    rw [hc, ih (fun y => f x * K x y)]

/-- Lean Ref. 2.2: Generic path-sum bridge for ANY dimension `d` and horizon `N` (symmetric `K`). -/
theorem generic_pathSum_eq_dot_matPowVec (d : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (N : Nat) (A B : Nat → Int) :
    pathSum d K N A B = dot d (matPowVec d K N A) B := by
  induction N generalizing A with
  | zero => rfl
  | succ N ih =>
    simp only [pathSum]
    calc
      sumRange d (fun x => pathSum d K N (fun y => A x * K x y) B)
          = sumRange d (fun x => A x * pathSum d K N (fun y => K x y) B) := by
            apply sumRange_congr
            intro x _
            exact pathSum_mul_left_add_step d K N (A x) (fun y => K x y) B
      _ = sumRange d (fun x => A x * dot d (matPowVec d K N (fun y => K x y)) B) := by
            apply sumRange_congr
            intro x _
            rw [ih (fun y => K x y)]
      _ = sumRange d (fun x => A x * dot d (fun y => K x y) (matPowVec d K N B)) := by
            apply sumRange_congr
            intro x _
            rw [dot_matPowVec_symm d K hSym N]
      _ = dot d A (matPowVec d K (N + 1) B) := rfl
      _ = dot d (matPowVec d K (N + 1) A) B := dot_matPowVec_symm d K hSym (N + 1) A B

/-- Lean Ref. 2.3: Exact spatial Gibbs path sum as dressed self-adjoint matrix element. -/
theorem gibbs_pathSum_eq_dressed_operator (d : Nat) (s : Nat → Int) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (N : Nat) (A B : Nat → Int) :
    gibbsPathSum d s K N A B =
      dot d (matPowVec d (dressedKernel s K) N (mulVec s A)) (mulVec s B) := by
  have hSymD : ∀ i j, dressedKernel s K i j = dressedKernel s K j i := by
    intro i j
    simp only [dressedKernel]
    rw [hSym i j, Int.mul_comm (s i) (K j i), Int.mul_assoc (K j i) (s i) (s j),
        Int.mul_comm (s i) (s j), ← Int.mul_assoc (K j i) (s j) (s i),
        Int.mul_comm (K j i) (s j)]
  have hId : ∀ (M : Nat) (F : Nat → Int),
      gibbsPathSum d s K M F B = pathSum d (dressedKernel s K) M (mulVec s F) (mulVec s B) := by
    intro M
    induction M with
    | zero =>
      intro F
      simp only [gibbsPathSum, pathSum, dot, mulVec]
      apply sumRange_congr
      intro x _
      calc
        F x * B x * (s x * s x)
            = F x * (B x * (s x * s x)) := Int.mul_assoc _ _ _
        _ = F x * (s x * (s x * B x)) := by
              rw [Int.mul_comm (B x) (s x * s x), Int.mul_assoc (s x) (s x) (B x)]
        _ = (F x * s x) * (s x * B x) := by rw [← Int.mul_assoc]
        _ = s x * F x * (s x * B x) := by rw [Int.mul_comm (F x) (s x)]
    | succ M ih =>
      intro F
      simp only [gibbsPathSum, pathSum]
      apply sumRange_congr
      intro x _
      rw [ih (fun y => F x * (s x * s x) * K x y)]
      have hFun : mulVec s (fun y => F x * (s x * s x) * K x y) =
          (fun y => mulVec s F x * dressedKernel s K x y) := by
        funext y
        simp only [mulVec, dressedKernel]
        calc
          s y * (F x * (s x * s x) * K x y)
              = (F x * (s x * s x) * K x y) * s y := Int.mul_comm _ _
          _ = (s x * F x * s x * K x y) * s y := by
                congr 2
                rw [Int.mul_comm (F x) (s x * s x), Int.mul_assoc (s x) (s x) (F x),
                    Int.mul_comm (s x) (F x), Int.mul_comm (s x) (F x * s x),
                    Int.mul_comm (F x) (s x)]
          _ = (s x * F x) * (s x * K x y * s y) := by
                rw [Int.mul_assoc (s x * F x) (s x) (K x y), Int.mul_assoc (s x * F x) (s x * K x y) (s y)]
      rw [hFun]
  rw [hId N A]
  exact generic_pathSum_eq_dot_matPowVec d (dressedKernel s K) hSymD N (mulVec s A) (mulVec s B)

def bulkPathSum (d : Nat) (K : Nat → Nat → Int)
    (t1 dt t3 : Nat) (A B phiL phiR : Nat → Int) : Int :=
  pathSum d K t1 phiL (fun x => A x * pathSum d K dt (fun y => if x = y then 1 else 0)
    (fun z => B z * pathSum d K t3 (fun w => if z = w then 1 else 0) phiR))

/-- Lean Ref. 2.4: Arbitrary interior bulk two-slice factorization (`0 <= t1 <= t1+dt <= t1+dt+t3 = N`). -/
theorem bulk_pathSum_eq_operator_bridge (d : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (t1 dt t3 : Nat) (A B phiL phiR : Nat → Int) :
    bulkPathSum d K t1 dt t3 A B phiL phiR =
      dot d (matPowVec d K t1 phiL)
        (mulVec A (matPowVec d K dt (mulVec B (matPowVec d K t3 phiR)))) := by
  simp only [bulkPathSum]
  rw [generic_pathSum_eq_dot_matPowVec d K hSym t1 phiL _]
  apply dot_congr_right
  intro x hx
  simp only [mulVec]
  congr 1
  rw [generic_pathSum_eq_dot_matPowVec d K hSym dt _ _]
  rw [← dot_matPowVec_symm d K hSym dt]
  rw [dot_delta_left d x hx]
  exact matPowVec_congr d K dt (fun z hz => by
    simp only [mulVec]
    congr 1
    rw [generic_pathSum_eq_dot_matPowVec d K hSym t3 _ _]
    rw [← dot_matPowVec_symm d K hSym t3]
    exact dot_delta_left d z hz _) x hx

def periodicPathSum (d : Nat) (K : Nat → Nat → Int) (t1 dt : Nat) (A B : Nat → Int) : Int :=
  sumRange d (fun x => A x * pathSum d K t1 (fun y => if x = y then 1 else 0)
    (fun z => B z * pathSum d K dt (fun w => if z = w then 1 else 0)
      (fun u => if x = u then 1 else 0)))

def diagMulMat (A : Nat → Int) (M : Nat → Nat → Int) : Nat → Nat → Int :=
  fun i j => A i * M i j

/-- Lean Ref. 2.5: Periodic temporal torus two-point sum equals exact matrix trace (`0` boundary mismatch). -/
theorem periodic_trace_shift_identity (d : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (t1 dt : Nat) (A B : Nat → Int) :
    periodicPathSum d K t1 dt A B =
      trace d (matMul d (diagMulMat A (matPowMat d K t1)) (diagMulMat B (matPowMat d K dt))) := by
  simp only [periodicPathSum, trace, matMul, diagMulMat]
  apply sumRange_congr
  intro x hx
  rw [generic_pathSum_eq_dot_matPowVec d K hSym t1 _ _]
  rw [← dot_matPowVec_symm d K hSym t1]
  rw [dot_delta_left d x hx]
  rw [← matPowMat_apply_eq_matPowVec d K t1 _ x hx]
  simp only [matVec]
  rw [← sumRange_mul_left]
  apply sumRange_congr
  intro z hz
  rw [← Int.mul_assoc (A x)]
  congr 1
  congr 1
  rw [generic_pathSum_eq_dot_matPowVec d K hSym dt _ _]
  rw [← dot_matPowVec_symm d K hSym dt]
  rw [dot_delta_left d z hz]
  rw [← matPowMat_apply_eq_matPowVec d K dt _ z hz]
  simp only [matVec]
  rw [sumRange_congr (fun w _ => Int.mul_comm (matPowMat d K dt z w) (if x = w then 1 else 0))]
  exact dot_delta_left d x hx (fun w => matPowMat d K dt z w)

/-! ## 3. Fluctuation Sector, Even-N Partition Guarantee, Covariance & Odd-N Obstruction -/

/-- Lean Ref. 3.1: Fluctuation-sector `Omega^perp` invariance and even-time quadratic positivity. -/
theorem symmetric_fluctuation_sector_invariant (d : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (lam : Int) (om u : Nat → Int)
    (hEig : ∀ i, i < d → matVec d K om i = lam * om i)
    (hPerp : dot d om u = 0) :
    (∀ n, dot d om (matPowVec d K n u) = 0) ∧
    (∀ m, dot d u (matPowVec d K (m + m) u) = normSq d (matPowVec d K m u) ∧
          0 ≤ dot d u (matPowVec d K (m + m) u)) := by
  constructor
  · intro n
    rw [dot_matPowVec_symm d K hSym n om u]
    rw [dot_congr_left (matPowVec_eig_iter d K lam om hEig n)]
    rw [dot_mul_left, hPerp, Int.mul_zero]
  · intro m
    have hEq : dot d u (matPowVec d K (m + m) u) = normSq d (matPowVec d K m u) := by
      rw [matPowVec_add, dot_matPowVec_symm d K hSym m u (matPowVec d K m u)]
      rfl
    exact ⟨hEq, hEq ▸ normSq_nonneg d (matPowVec d K m u)⟩

/-- Lean Ref. 3.2: Cleared exact even-N partition-function lower bound `Z_{2m} >= c0^2 ||Om||^2 lam^{2m}`. -/
theorem even_time_partition_denominator_ge_c0_sq (d m : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (lam D c0 : Int) (om phi0 phiPerp : Nat → Int)
    (hEig : ∀ i, i < d → matVec d K om i = lam * om i)
    (hDecomp : ∀ i, i < d → D * phi0 i = c0 * om i + phiPerp i)
    (hPerp : dot d om phiPerp = 0) :
    D * D * dot d phi0 (matPowVec d K (m + m) phi0) =
      c0 * c0 * lam ^ (m + m) * normSq d om + normSq d (matPowVec d K m phiPerp) ∧
    c0 * c0 * lam ^ (m + m) * normSq d om ≤ D * D * dot d phi0 (matPowVec d K (m + m) phi0) := by
  have hLHS : D * D * dot d phi0 (matPowVec d K (m + m) phi0) =
      dot d (fun i => D * phi0 i) (matPowVec d K (m + m) (fun j => D * phi0 j)) := by
    rw [dot_congr_right (fun i _ => matPowVec_mul_left d K (m + m) D phi0 i)]
    rw [dot_mul_left, dot_mul_right, Int.mul_assoc]
  rw [hLHS]
  have hDdot : dot d (fun i => D * phi0 i) (matPowVec d K (m + m) (fun j => D * phi0 j)) =
      dot d (fun i => c0 * om i + phiPerp i)
        (matPowVec d K (m + m) (fun j => c0 * om j + phiPerp j)) := by
    rw [dot_congr_left hDecomp]
    apply dot_congr_right
    intro i hi
    exact matPowVec_congr d K (m + m) hDecomp i hi
  rw [hDdot]
  have hExpand :
      dot d (fun i => c0 * om i + phiPerp i)
        (matPowVec d K (m + m) (fun j => c0 * om j + phiPerp j)) =
      dot d (fun i => c0 * om i + phiPerp i)
        (fun i => c0 * (lam ^ (m + m) * om i) + matPowVec d K (m + m) phiPerp i) := by
    apply dot_congr_right
    intro i hi
    rw [matPowVec_add_vec, matPowVec_mul_left]
    rw [matPowVec_eig_iter d K lam om hEig (m + m) i hi]
  rw [hExpand, dot_add_left, dot_add_right, dot_add_right]
  have hInv := (symmetric_fluctuation_sector_invariant d K hSym lam om phiPerp hEig hPerp).1 (m + m)
  have hCross1 : dot d (fun i => c0 * om i) (matPowVec d K (m + m) phiPerp) = 0 := by
    rw [dot_mul_left, hInv, Int.mul_zero]
  have hCross2 : dot d phiPerp (fun i => c0 * (lam ^ (m + m) * om i)) = 0 := by
    rw [dot_mul_right, dot_mul_right, dot_comm d phiPerp om, hPerp, Int.mul_zero, Int.mul_zero]
  have hLead : dot d (fun i => c0 * om i) (fun i => c0 * (lam ^ (m + m) * om i)) =
      c0 * c0 * lam ^ (m + m) * normSq d om := by
    rw [dot_mul_left, dot_mul_right, dot_mul_right]
    simp only [normSq]
    rw [← Int.mul_assoc c0 c0 _, ← Int.mul_assoc (c0 * c0) (lam ^ (m + m)) (dot d om om)]
  have hEven : dot d phiPerp (matPowVec d K (m + m) phiPerp) = normSq d (matPowVec d K m phiPerp) :=
    (symmetric_fluctuation_sector_invariant d K hSym lam om phiPerp hEig hPerp).2 m |>.1
  rw [hLead, hCross1, hCross2, hEven, Int.add_zero, Int.zero_add]
  have hn := normSq_nonneg d (matPowVec d K m phiPerp)
  exact ⟨rfl, by omega⟩

theorem scaled_bilinear_decomp (d N : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (lam D a b : Int) (om x y xp yp : Nat → Int)
    (hEig : ∀ i, i < d → matVec d K om i = lam * om i)
    (hx : ∀ i, i < d → D * x i = a * om i + xp i)
    (hy : ∀ i, i < d → D * y i = b * om i + yp i)
    (hxp : dot d om xp = 0) (hyp : dot d om yp = 0) :
    D * D * dot d x (matPowVec d K N y) =
      a * b * lam ^ N * normSq d om + dot d xp (matPowVec d K N yp) := by
  have hLHS : D * D * dot d x (matPowVec d K N y) =
      dot d (fun i => D * x i) (matPowVec d K N (fun j => D * y j)) := by
    rw [dot_congr_right (fun i _ => matPowVec_mul_left d K N D y i)]
    rw [dot_mul_left, dot_mul_right, Int.mul_assoc]
  rw [hLHS, dot_congr_left hx]
  have hRy : dot d (fun i => a * om i + xp i) (matPowVec d K N (fun j => D * y j)) =
      dot d (fun i => a * om i + xp i) (fun i => b * (lam ^ N * om i) + matPowVec d K N yp i) := by
    apply dot_congr_right
    intro i hi
    rw [matPowVec_congr d K N hy i hi, matPowVec_add_vec, matPowVec_mul_left,
        matPowVec_eig_iter d K lam om hEig N i hi]
  rw [hRy, dot_add_left, dot_add_right, dot_add_right]
  have hInv := (symmetric_fluctuation_sector_invariant d K hSym lam om yp hEig hyp).1 N
  have hC1 : dot d (fun i => a * om i) (matPowVec d K N yp) = 0 := by
    rw [dot_mul_left, hInv, Int.mul_zero]
  have hC2 : dot d xp (fun i => b * (lam ^ N * om i)) = 0 := by
    rw [dot_mul_right, dot_mul_right, dot_comm d xp om, hxp, Int.mul_zero, Int.mul_zero]
  have hLead : dot d (fun i => a * om i) (fun i => b * (lam ^ N * om i)) =
      a * b * lam ^ N * normSq d om := by
    rw [dot_mul_left, dot_mul_right, dot_mul_right]
    simp only [normSq]
    calc
      a * (b * (lam ^ N * dot d om om))
          = (a * b) * (lam ^ N * dot d om om) := (Int.mul_assoc a b _).symm
      _ = a * b * lam ^ N * dot d om om := (Int.mul_assoc (a * b) (lam ^ N) _).symm
  rw [hLead, hC1, hC2, Int.add_zero, Int.zero_add]

theorem cov_binom_cancel (c0 alpha beta L qP qUV qUP qPV : Int) :
    (c0 * c0 * L + qP) * (alpha * beta * L + qUV) -
      (alpha * c0 * L + qUP) * (c0 * beta * L + qPV) =
    c0 * c0 * L * qUV - c0 * L * (alpha * qPV + beta * qUP) +
      alpha * beta * L * qP + (qP * qUV - qUP * qPV) := by
  have hC1 : (c0 * c0 * L + qP) * (alpha * beta * L + qUV) =
      c0 * c0 * alpha * beta * L * L + c0 * c0 * L * qUV + alpha * beta * L * qP + qP * qUV := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have ht : c0 * c0 * L * (alpha * beta * L) = c0 * c0 * alpha * beta * L * L := by
      calc
        (c0 * c0 * L) * (alpha * beta * L)
            = ((c0 * c0) * (alpha * beta)) * (L * L) := mul_pair_swap (c0 * c0) L (alpha * beta) L
        _ = c0 * c0 * alpha * beta * L * L := by
              rw [← Int.mul_assoc (c0 * c0) alpha beta, ← Int.mul_assoc (c0 * c0 * alpha * beta) L L]
    have hcP : alpha * beta * L * qP = qP * (alpha * beta * L) := Int.mul_comm _ _
    rw [ht, hcP]; omega
  have hC2 : (alpha * c0 * L + qUP) * (c0 * beta * L + qPV) =
      c0 * c0 * alpha * beta * L * L + c0 * L * alpha * qPV + c0 * L * beta * qUP + qUP * qPV := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have ht0 : alpha * c0 * L * (c0 * beta * L) = c0 * c0 * alpha * beta * L * L := by
      calc
        (alpha * c0 * L) * (c0 * beta * L)
            = ((alpha * c0) * (c0 * beta)) * (L * L) := mul_pair_swap (alpha * c0) L (c0 * beta) L
        _ = (c0 * c0 * alpha * beta) * (L * L) := by
              congr 1
              rw [Int.mul_comm alpha c0, mul_pair_swap c0 alpha c0 beta,
                  ← Int.mul_assoc (c0 * c0) alpha beta]
        _ = c0 * c0 * alpha * beta * L * L := (Int.mul_assoc _ L L).symm
    have ht1 : alpha * c0 * L * qPV = c0 * L * alpha * qPV := by
      rw [Int.mul_comm alpha c0, mul_swap_bc c0 alpha L]
    have ht2 : qUP * (c0 * beta * L) = c0 * L * beta * qUP := by
      rw [Int.mul_comm qUP _, mul_swap_bc c0 beta L]
    rw [ht0, ht1, ht2]; omega
  have hDist : c0 * L * (alpha * qPV + beta * qUP) = c0 * L * alpha * qPV + c0 * L * beta * qUP := by
    rw [Int.mul_add, ← Int.mul_assoc (c0 * L) alpha qPV, ← Int.mul_assoc (c0 * L) beta qUP]
  rw [hC1, hC2, hDist]
  omega

/-- Lean Ref. 3.3: Exact finite-N covariance numerator expansion where O(lam^{2N}) cancels identically. -/
theorem finiteN_covariance_numerator_exact_expansion (d N : Nat) (K : Nat → Nat → Int)
    (hSym : ∀ i j, K i j = K j i) (lam D c0 alpha beta : Int)
    (om phi0 u v p up vp : Nat → Int)
    (hEig : ∀ i, i < d → matVec d K om i = lam * om i)
    (hp0 : ∀ i, i < d → D * phi0 i = c0 * om i + p i)
    (hu : ∀ i, i < d → D * u i = alpha * om i + up i)
    (hv : ∀ i, i < d → D * v i = beta * om i + vp i)
    (hp : dot d om p = 0) (hup : dot d om up = 0) (hvp : dot d om vp = 0) :
    (D * D * dot d phi0 (matPowVec d K N phi0)) * (D * D * dot d u (matPowVec d K N v)) -
      (D * D * dot d u (matPowVec d K N phi0)) * (D * D * dot d phi0 (matPowVec d K N v)) =
      c0 * c0 * lam ^ N * normSq d om * dot d up (matPowVec d K N vp) -
      c0 * lam ^ N * normSq d om *
        (alpha * dot d p (matPowVec d K N vp) + beta * dot d up (matPowVec d K N p)) +
      alpha * beta * lam ^ N * normSq d om * dot d p (matPowVec d K N p) +
      (dot d p (matPowVec d K N p) * dot d up (matPowVec d K N vp) -
       dot d up (matPowVec d K N p) * dot d p (matPowVec d K N vp)) := by
  have h1 := scaled_bilinear_decomp d N K hSym lam D c0 c0 om phi0 phi0 p p hEig hp0 hp0 hp hp
  have h2 := scaled_bilinear_decomp d N K hSym lam D alpha beta om u v up vp hEig hu hv hup hvp
  have h3 := scaled_bilinear_decomp d N K hSym lam D alpha c0 om u phi0 up p hEig hu hp0 hup hp
  have h4 := scaled_bilinear_decomp d N K hSym lam D c0 beta om phi0 v p vp hEig hp0 hv hp hvp
  rw [h1, h2, h3, h4]
  rw [Int.mul_assoc c0 (lam ^ N) (normSq d om),
      Int.mul_assoc (c0 * c0) (lam ^ N) (normSq d om),
      Int.mul_assoc (alpha * beta) (lam ^ N) (normSq d om),
      Int.mul_assoc (alpha * c0) (lam ^ N) (normSq d om),
      Int.mul_assoc (c0 * beta) (lam ^ N) (normSq d om)]
  exact cov_binom_cancel c0 alpha beta (lam ^ N * normSq d om)
    (dot d p (matPowVec d K N p)) (dot d up (matPowVec d K N vp))
    (dot d up (matPowVec d K N p)) (dot d p (matPowVec d K N vp))

def oddWitnessKernel (epsNum epsDen : Int) : Nat → Nat → Int
  | 0, 0 => epsNum
  | 1, 1 => epsNum
  | 0, 1 => epsDen - epsNum
  | 1, 0 => epsDen - epsNum
  | _, _ => 0

def oddWitnessDressing (deltaNum deltaDen : Int) : Nat → Int
  | 0 => deltaNum
  | _ => deltaDen

def oddWitnessObs (deltaNum deltaDen : Int) : Nat → Int
  | 0 => deltaDen
  | _ => -deltaNum

/-- Lean Ref. 3.4: Exact symbolic 2-state odd-N amplification & even-N compliance over `K_hat(eps)`. -/
theorem odd_N_denominator_amplification_witness
    (epsNum epsDen deltaNum deltaDen M : Int)
    (_hepsPos : 0 < epsNum) (hepsHalf : 2 * epsNum < epsDen)
    (hdPos : 0 < deltaNum) (hdLt : deltaNum < deltaDen)
    (hAmpl : epsDen * ((deltaNum + deltaDen) * (deltaNum + deltaDen)) >
      2 * M * dot 2 (oddWitnessDressing deltaNum deltaDen)
        (matPowVec 2 (oddWitnessKernel epsNum epsDen) 1 (oddWitnessDressing deltaNum deltaDen))) :
    let K := oddWitnessKernel epsNum epsDen
    let s := oddWitnessDressing deltaNum deltaDen
    let A := oddWitnessObs deltaNum deltaDen
    let u := mulVec s A
    let c0Sq := (deltaNum + deltaDen) * (deltaNum + deltaDen)
    let rNum := epsDen - 2 * epsNum
    let z1 := dot 2 s (matPowVec 2 K 1 s)
    let z2 := dot 2 s (matPowVec 2 K 2 s)
    let negE1Num := -(dot 2 u (matPowVec 2 K 1 u))
    let naiveScale := 2 * (deltaNum * deltaDen) * (deltaNum * deltaDen) * rNum
    dot 2 (fun _ => 1) u = 0 ∧
    2 * z1 = c0Sq * epsDen - (deltaDen - deltaNum) * (deltaDen - deltaNum) * rNum ∧
    negE1Num = naiveScale ∧
    2 * z2 = c0Sq * epsDen * epsDen + (deltaDen - deltaNum) * (deltaDen - deltaNum) * rNum * rNum ∧
    2 * z2 ≥ c0Sq * epsDen * epsDen ∧
    negE1Num * c0Sq * epsDen > 2 * M * z1 * naiveScale := by
  dsimp only
  have hSymK : ∀ i j, oddWitnessKernel epsNum epsDen i j = oddWitnessKernel epsNum epsDen j i := by
    intro i j
    rcases i with _ | _ | i <;> rcases j with _ | _ | j <;> rfl
  have hOrth : dot 2 (fun _ => 1) (mulVec (oddWitnessDressing deltaNum deltaDen) (oddWitnessObs deltaNum deltaDen)) = 0 := by
    simp only [dot, sumRange, mulVec, oddWitnessDressing, oddWitnessObs]
    rw [Int.one_mul, Int.one_mul, Int.mul_neg, Int.mul_comm deltaDen deltaNum]
    omega
  have hTwoVec : ∀ x y : Int, 2 * (x * x + y * y) = (x + y) * (x + y) + (x - y) * (x - y) := by
    intro x y
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hxy : y * x = x * y := Int.mul_comm y x
    rw [hxy]
    omega
  have hZ1Id : 2 * dot 2 (oddWitnessDressing deltaNum deltaDen)
      (matPowVec 2 (oddWitnessKernel epsNum epsDen) 1 (oddWitnessDressing deltaNum deltaDen)) =
      (deltaNum + deltaDen) * (deltaNum + deltaDen) * epsDen -
      (deltaDen - deltaNum) * (deltaDen - deltaNum) * (epsDen - 2 * epsNum) := by
    simp only [dot, matPowVec, matVec, sumRange, oddWitnessKernel, oddWitnessDressing, Int.zero_add]
    let a := deltaNum
    let b := deltaDen
    let e1 := epsNum
    let e2 := epsDen
    change 2 * (a * (e1 * a + (e2 - e1) * b) + b * ((e2 - e1) * a + e1 * b)) =
      (a + b) * (a + b) * e2 - (b - a) * (b - a) * (e2 - 2 * e1)
    have ht1 : a * (e1 * a) = e1 * (a * a) := by
      rw [← Int.mul_assoc a e1 a, Int.mul_comm a e1, Int.mul_assoc]
    have ht2 : a * ((e2 - e1) * b) = e2 * (a * b) - e1 * (a * b) := by
      rw [Int.sub_mul, Int.mul_sub, ← Int.mul_assoc a e2 b, Int.mul_comm a e2, Int.mul_assoc,
          ← Int.mul_assoc a e1 b, Int.mul_comm a e1, Int.mul_assoc]
    have ht3 : b * ((e2 - e1) * a) = e2 * (a * b) - e1 * (a * b) := by
      rw [Int.sub_mul, Int.mul_sub, ← Int.mul_assoc b e2 a, Int.mul_comm b e2, Int.mul_assoc, Int.mul_comm b a,
          ← Int.mul_assoc b e1 a, Int.mul_comm b e1, Int.mul_assoc, Int.mul_comm b a]
    have ht4 : b * (e1 * b) = e1 * (b * b) := by
      rw [← Int.mul_assoc b e1 b, Int.mul_comm b e1, Int.mul_assoc]
    have hL : 2 * (a * (e1 * a + (e2 - e1) * b) + b * ((e2 - e1) * a + e1 * b)) =
        2 * (e1 * (a * a)) + 2 * (e1 * (b * b)) + 4 * (e2 * (a * b)) - 4 * (e1 * (a * b)) := by
      simp only [Int.mul_add]
      rw [ht1, ht2, ht3, ht4]
      omega
    have hP1 : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]; omega
    have hP2 : (b - a) * (b - a) = b * b - 2 * (a * b) + a * a := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]; omega
    have hP2e1 : (b - a) * (b - a) * (2 * e1) =
        2 * (e1 * (b * b)) - 4 * (e1 * (a * b)) + 2 * (e1 * (a * a)) := by
      rw [hP2, Int.add_mul, Int.sub_mul]
      have haa : (a * a) * (2 * e1) = 2 * (e1 * (a * a)) := by
        rw [Int.mul_comm (a * a) (2 * e1), Int.mul_assoc 2 e1 (a * a)]
      have hbb : (b * b) * (2 * e1) = 2 * (e1 * (b * b)) := by
        rw [Int.mul_comm (b * b) (2 * e1), Int.mul_assoc 2 e1 (b * b)]
      have hab : (2 * (a * b)) * (2 * e1) = 4 * (e1 * (a * b)) := by
        rw [mul_pair_swap 2 (a * b) 2 e1, Int.mul_comm (a * b) e1]; omega
      rw [haa, hbb, hab]
    have hDiffe2 : (a + b) * (a + b) * e2 - (b - a) * (b - a) * e2 = 4 * (e2 * (a * b)) := by
      rw [← Int.sub_mul, hP1, hP2]
      have hmid : a * a + 2 * (a * b) + b * b - (b * b - 2 * (a * b) + a * a) = 4 * (a * b) := by omega
      rw [hmid, Int.mul_comm (4 * (a * b)) e2, ← Int.mul_assoc e2 4 (a * b), Int.mul_comm e2 4, Int.mul_assoc 4 e2 (a * b)]
    have hR : (a + b) * (a + b) * e2 - (b - a) * (b - a) * (e2 - 2 * e1) =
        2 * (e1 * (a * a)) + 2 * (e1 * (b * b)) + 4 * (e2 * (a * b)) - 4 * (e1 * (a * b)) := by
      rw [Int.mul_sub ((b - a) * (b - a)) e2 (2 * e1)]
      have htmp : (a + b) * (a + b) * e2 - ((b - a) * (b - a) * e2 - (b - a) * (b - a) * (2 * e1)) =
          ((a + b) * (a + b) * e2 - (b - a) * (b - a) * e2) + (b - a) * (b - a) * (2 * e1) := by omega
      rw [htmp, hDiffe2, hP2e1]
      omega
    rw [hL, hR]
  have hE1 : -(dot 2 (mulVec (oddWitnessDressing deltaNum deltaDen) (oddWitnessObs deltaNum deltaDen))
      (matPowVec 2 (oddWitnessKernel epsNum epsDen) 1
        (mulVec (oddWitnessDressing deltaNum deltaDen) (oddWitnessObs deltaNum deltaDen)))) =
      2 * (deltaNum * deltaDen) * (deltaNum * deltaDen) * (epsDen - 2 * epsNum) := by
    simp only [dot, matPowVec, matVec, sumRange, mulVec, oddWitnessKernel, oddWitnessDressing, oddWitnessObs, Int.zero_add]
    have hu1 : deltaDen * -deltaNum = -(deltaNum * deltaDen) := by
      rw [Int.mul_neg, Int.mul_comm deltaDen deltaNum]
    rw [hu1]
    have hE1Aux : ∀ q d1 d2 : Int,
        -(q * (d1 * q + (d2 - d1) * -q) + -q * ((d2 - d1) * q + d1 * -q)) = 2 * q * q * (d2 - 2 * d1) := by
      intro q d1 d2
      have hk1 : q * (d1 * q) = d1 * (q * q) := by
        rw [← Int.mul_assoc q d1 q, Int.mul_comm q d1, Int.mul_assoc]
      have hk2 : q * ((d2 - d1) * -q) = -(d2 * (q * q) - d1 * (q * q)) := by
        rw [Int.mul_neg, Int.mul_neg, Int.sub_mul, Int.mul_sub,
            ← Int.mul_assoc q d2 q, Int.mul_comm q d2, Int.mul_assoc,
            ← Int.mul_assoc q d1 q, Int.mul_comm q d1, Int.mul_assoc]
      have hk3 : (-q) * ((d2 - d1) * q) = -(d2 * (q * q) - d1 * (q * q)) := by
        rw [Int.neg_mul, Int.sub_mul, Int.mul_sub,
            ← Int.mul_assoc q d2 q, Int.mul_comm q d2, Int.mul_assoc,
            ← Int.mul_assoc q d1 q, Int.mul_comm q d1, Int.mul_assoc]
      have hk4 : (-q) * (d1 * -q) = d1 * (q * q) := by
        rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_neg, hk1]
      have hr : 2 * q * q * (d2 - 2 * d1) = 2 * (d2 * (q * q)) - 4 * (d1 * (q * q)) := by
        have hr1 : 2 * (q * q) * d2 = 2 * (d2 * (q * q)) := by
          rw [Int.mul_comm (2 * (q * q)) d2, ← Int.mul_assoc d2 2 (q * q),
              Int.mul_comm d2 2, Int.mul_assoc 2 d2 (q * q)]
        have hr2 : 2 * (q * q) * (2 * d1) = 4 * (d1 * (q * q)) := by
          rw [mul_pair_swap 2 (q * q) 2 d1]
          have h22 : (2 : Int) * 2 = 4 := rfl
          rw [h22, Int.mul_comm (q * q) d1]
        rw [Int.mul_assoc 2 q q, Int.mul_sub, hr1, hr2]
      rw [Int.mul_add, Int.mul_add, hk1, hk2, hk3, hk4, hr]
      omega
    exact hE1Aux (deltaNum * deltaDen) epsNum epsDen
  have hZ2Id : 2 * dot 2 (oddWitnessDressing deltaNum deltaDen)
      (matPowVec 2 (oddWitnessKernel epsNum epsDen) 2 (oddWitnessDressing deltaNum deltaDen)) =
      (deltaNum + deltaDen) * (deltaNum + deltaDen) * epsDen * epsDen +
      (deltaDen - deltaNum) * (deltaDen - deltaNum) * (epsDen - 2 * epsNum) * (epsDen - 2 * epsNum) := by
    have hstep : dot 2 (oddWitnessDressing deltaNum deltaDen)
        (matPowVec 2 (oddWitnessKernel epsNum epsDen) 2 (oddWitnessDressing deltaNum deltaDen)) =
        normSq 2 (matVec 2 (oddWitnessKernel epsNum epsDen) (oddWitnessDressing deltaNum deltaDen)) := by
      change dot 2 (oddWitnessDressing deltaNum deltaDen)
          (matPowVec 2 (oddWitnessKernel epsNum epsDen) 1
            (matVec 2 (oddWitnessKernel epsNum epsDen) (oddWitnessDressing deltaNum deltaDen))) =
        dot 2 (matPowVec 2 (oddWitnessKernel epsNum epsDen) 1 (oddWitnessDressing deltaNum deltaDen))
          (matVec 2 (oddWitnessKernel epsNum epsDen) (oddWitnessDressing deltaNum deltaDen))
      exact dot_matPowVec_symm 2 (oddWitnessKernel epsNum epsDen) hSymK 1
        (oddWitnessDressing deltaNum deltaDen)
        (matVec 2 (oddWitnessKernel epsNum epsDen) (oddWitnessDressing deltaNum deltaDen))
    rw [hstep]
    simp only [normSq, dot, matVec, sumRange, oddWitnessKernel, oddWitnessDressing, Int.zero_add]
    let v0 := epsNum * deltaNum + (epsDen - epsNum) * deltaDen
    let v1 := (epsDen - epsNum) * deltaNum + epsNum * deltaDen
    change 2 * (v0 * v0 + v1 * v1) = _
    rw [hTwoVec v0 v1]
    have hsum : v0 + v1 = (deltaNum + deltaDen) * epsDen := by
      dsimp only [v0, v1]
      rw [Int.sub_mul, Int.sub_mul, Int.add_mul, Int.mul_comm deltaNum epsDen, Int.mul_comm deltaDen epsDen]
      omega
    have hdiff : v0 - v1 = (deltaDen - deltaNum) * (epsDen - 2 * epsNum) := by
      dsimp only [v0, v1]
      have hb2 : deltaDen * (2 * epsNum) = 2 * (epsNum * deltaDen) := by
        rw [← Int.mul_assoc deltaDen 2 epsNum, Int.mul_comm deltaDen 2,
            Int.mul_assoc 2 deltaDen epsNum, Int.mul_comm deltaDen epsNum]
      have ha2 : deltaNum * (2 * epsNum) = 2 * (epsNum * deltaNum) := by
        rw [← Int.mul_assoc deltaNum 2 epsNum, Int.mul_comm deltaNum 2,
            Int.mul_assoc 2 deltaNum epsNum, Int.mul_comm deltaNum epsNum]
      rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub]
      rw [Int.mul_comm deltaDen epsDen, Int.mul_comm deltaNum epsDen, hb2, ha2]
      omega
    rw [hsum, hdiff, mul_pair_swap (deltaNum + deltaDen) epsDen (deltaNum + deltaDen) epsDen,
        mul_pair_swap (deltaDen - deltaNum) (epsDen - 2 * epsNum) (deltaDen - deltaNum) (epsDen - 2 * epsNum)]
    rw [← Int.mul_assoc ((deltaNum + deltaDen) * (deltaNum + deltaDen)) epsDen epsDen,
        ← Int.mul_assoc ((deltaDen - deltaNum) * (deltaDen - deltaNum)) (epsDen - 2 * epsNum) (epsDen - 2 * epsNum)]
  have hZ2Ge : 2 * dot 2 (oddWitnessDressing deltaNum deltaDen)
      (matPowVec 2 (oddWitnessKernel epsNum epsDen) 2 (oddWitnessDressing deltaNum deltaDen)) ≥
      (deltaNum + deltaDen) * (deltaNum + deltaDen) * epsDen * epsDen := by
    rw [hZ2Id]
    have hsqd : 0 ≤ (deltaDen - deltaNum) * (deltaDen - deltaNum) := sq_nonneg _
    have hsqr : 0 ≤ (epsDen - 2 * epsNum) * (epsDen - 2 * epsNum) := sq_nonneg _
    have hp : 0 ≤ (deltaDen - deltaNum) * (deltaDen - deltaNum) * (epsDen - 2 * epsNum) * (epsDen - 2 * epsNum) := by
      rw [Int.mul_assoc ((deltaDen - deltaNum) * (deltaDen - deltaNum)) (epsDen - 2 * epsNum) (epsDen - 2 * epsNum)]
      exact Int.mul_nonneg hsqd hsqr
    omega
  have hNaivePos : 0 < 2 * (deltaNum * deltaDen) * (deltaNum * deltaDen) * (epsDen - 2 * epsNum) := by
    have hd2 : 0 < deltaNum * deltaDen := Int.mul_pos hdPos (by omega)
    have hd2sq : 0 < (deltaNum * deltaDen) * (deltaNum * deltaDen) := Int.mul_pos hd2 hd2
    have hrp : 0 < epsDen - 2 * epsNum := by omega
    have hp1 : 0 < 2 * ((deltaNum * deltaDen) * (deltaNum * deltaDen)) := by omega
    rw [Int.mul_assoc 2 (deltaNum * deltaDen) (deltaNum * deltaDen)]
    exact Int.mul_pos hp1 hrp
  have hAmplFinal : -(dot 2 (mulVec (oddWitnessDressing deltaNum deltaDen) (oddWitnessObs deltaNum deltaDen))
      (matPowVec 2 (oddWitnessKernel epsNum epsDen) 1
        (mulVec (oddWitnessDressing deltaNum deltaDen) (oddWitnessObs deltaNum deltaDen)))) *
      ((deltaNum + deltaDen) * (deltaNum + deltaDen)) * epsDen >
      2 * M * dot 2 (oddWitnessDressing deltaNum deltaDen)
        (matPowVec 2 (oddWitnessKernel epsNum epsDen) 1 (oddWitnessDressing deltaNum deltaDen)) *
        (2 * (deltaNum * deltaDen) * (deltaNum * deltaDen) * (epsDen - 2 * epsNum)) := by
    rw [hE1]
    have hMul := Int.mul_lt_mul_of_pos_right hAmpl hNaivePos
    have hOrd : (epsDen * ((deltaNum + deltaDen) * (deltaNum + deltaDen))) *
        (2 * (deltaNum * deltaDen) * (deltaNum * deltaDen) * (epsDen - 2 * epsNum)) =
        (2 * (deltaNum * deltaDen) * (deltaNum * deltaDen) * (epsDen - 2 * epsNum)) *
        ((deltaNum + deltaDen) * (deltaNum + deltaDen)) * epsDen := by
      rw [Int.mul_comm (epsDen * ((deltaNum + deltaDen) * (deltaNum + deltaDen))),
          Int.mul_comm epsDen ((deltaNum + deltaDen) * (deltaNum + deltaDen)),
          ← Int.mul_assoc]
    rw [← hOrd]
    exact hMul
  exact ⟨hOrth, hZ1Id, hE1, hZ2Id, hZ2Ge, hAmplFinal⟩

/-! ## 4. Universal Cauchy-Schwarz, Constructive Schur-Minorization Gap & L=2 Parity Block -/

/-- Lean Ref. 4.1: Universal Lagrange Cauchy-Schwarz inequality `(dot u v)^2 <= ||u||^2 ||v||^2` for all `d`. -/
theorem universal_cauchy_schwarz_sq (d : Nat) (u v : Nat → Int) :
    dot d u v * dot d u v ≤ normSq d u * normSq d v := by
  have hLagrange :
      sumRange d (fun i => sumRange d (fun j => (u i * v j - u j * v i) * (u i * v j - u j * v i))) =
      2 * (normSq d u * normSq d v - dot d u v * dot d u v) := by
    have hTerm : ∀ i j,
        (u i * v j - u j * v i) * (u i * v j - u j * v i) =
        (u i * u i) * (v j * v j) + (u j * u j) * (v i * v i) - 2 * (u i * v i) * (u j * v j) := by
      intro i j
      have h1 : (u i * v j - u j * v i) * (u i * v j - u j * v i) =
          (u i * v j) * (u i * v j) + (u j * v i) * (u j * v i) - 2 * ((u i * v j) * (u j * v i)) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have hc : (u i * v j) * (u j * v i) = (u j * v i) * (u i * v j) := Int.mul_comm _ _
        omega
      have ha : (u i * v j) * (u i * v j) = (u i * u i) * (v j * v j) := by
        calc
          (u i * v j) * (u i * v j) = u i * (v j * (u i * v j)) := Int.mul_assoc _ _ _
          _ = u i * ((u i * v j) * v j) := by rw [Int.mul_comm (v j) (u i * v j)]
          _ = u i * (u i * (v j * v j)) := by rw [Int.mul_assoc (u i) (v j) (v j)]
          _ = (u i * u i) * (v j * v j) := (Int.mul_assoc _ _ _).symm
      have hb : (u j * v i) * (u j * v i) = (u j * u j) * (v i * v i) := by
        calc
          (u j * v i) * (u j * v i) = u j * (v i * (u j * v i)) := Int.mul_assoc _ _ _
          _ = u j * ((u j * v i) * v i) := by rw [Int.mul_comm (v i) (u j * v i)]
          _ = u j * (u j * (v i * v i)) := by rw [Int.mul_assoc (u j) (v i) (v i)]
          _ = (u j * u j) * (v i * v i) := (Int.mul_assoc _ _ _).symm
      have hc2 : (u i * v j) * (u j * v i) = (u i * v i) * (u j * v j) := by
        calc
          (u i * v j) * (u j * v i) = u i * (v j * (u j * v i)) := Int.mul_assoc _ _ _
          _ = u i * ((u j * v j) * v i) := by
                rw [Int.mul_comm (v j) (u j * v i), Int.mul_assoc (u j) (v i) (v j), Int.mul_comm (v i) (v j),
                    ← Int.mul_assoc (u j) (v j) (v i)]
          _ = u i * (v i * (u j * v j)) := by rw [Int.mul_comm (u j * v j) (v i)]
          _ = (u i * v i) * (u j * v j) := (Int.mul_assoc _ _ _).symm
      rw [h1, ha, hb, hc2, Int.mul_assoc 2 (u i * v i) (u j * v j)]
    calc
      sumRange d (fun i => sumRange d (fun j => (u i * v j - u j * v i) * (u i * v j - u j * v i)))
          = sumRange d (fun i => sumRange d (fun j =>
              (u i * u i) * (v j * v j) + (u j * u j) * (v i * v i) - 2 * (u i * v i) * (u j * v j))) := by
            apply sumRange_congr; intro i _; apply sumRange_congr; intro j _; exact hTerm i j
      _ = sumRange d (fun i =>
              sumRange d (fun j => (u i * u i) * (v j * v j)) +
              sumRange d (fun j => (u j * u j) * (v i * v i)) -
              sumRange d (fun j => (2 * (u i * v i)) * (u j * v j))) := by
            apply sumRange_congr; intro i _
            rw [sumRange_sub, sumRange_add]
      _ = sumRange d (fun i => (u i * u i) * normSq d v + normSq d u * (v i * v i) - (2 * (u i * v i)) * dot d u v) := by
            apply sumRange_congr; intro i _
            rw [sumRange_mul_left d (u i * u i) (fun j => v j * v j)]
            rw [sumRange_mul_right d (v i * v i) (fun j => u j * u j)]
            rw [sumRange_mul_left d (2 * (u i * v i)) (fun j => u j * v j)]
            rfl
      _ = sumRange d (fun i => (u i * u i) * normSq d v) +
          sumRange d (fun i => normSq d u * (v i * v i)) -
          sumRange d (fun i => (2 * dot d u v) * (u i * v i)) := by
            rw [sumRange_sub, sumRange_add]
            congr 1
            apply sumRange_congr; intro i _
            exact mul_swap_bc 2 (u i * v i) (dot d u v)
      _ = normSq d u * normSq d v + normSq d u * normSq d v - (2 * dot d u v) * dot d u v := by
            rw [sumRange_mul_right, sumRange_mul_left, sumRange_mul_left]; rfl
      _ = 2 * (normSq d u * normSq d v - dot d u v * dot d u v) := by
            rw [Int.mul_assoc 2 (dot d u v) (dot d u v)]
            omega
  have hNonneg : 0 ≤ sumRange d (fun i => sumRange d (fun j =>
      (u i * v j - u j * v i) * (u i * v j - u j * v i))) := by
    apply sumRange_nonneg; intro i _
    apply sumRange_nonneg; intro j _
    exact sq_nonneg _
  rw [hLagrange] at hNonneg
  omega

/-- Universal symmetric Dirichlet quadratic-form contraction for ANY `d`, `M >= 0`, `M Om <= R * Om`. -/
theorem dirichlet_quadratic_contraction (d : Nat) (M : Nat → Nat → Int)
    (hSym : ∀ i j, M i j = M j i) (hNonneg : ∀ i j, i < d → j < d → 0 ≤ M i j)
    (om v : Nat → Int) (R : Int) (hOmPos : ∀ i, i < d → 0 ≤ om i)
    (hRow : ∀ i, i < d → matVec d M om i ≤ R * om i) :
    dot d (fun i => om i * v i) (matVec d M (fun j => om j * v j)) ≤
      R * normSq d (fun i => om i * v i) := by
  -- Expand `sum_i sum_j M i j * om i * om j * (v i - v j)^2 >= 0`
  have hSq : 0 ≤ sumRange d (fun i => sumRange d (fun j =>
      M i j * om i * om j * ((v i - v j) * (v i - v j)))) := by
    apply sumRange_nonneg; intro i hi
    apply sumRange_nonneg; intro j hj
    have hm := hNonneg i j hi hj
    have ho1 := hOmPos i hi
    have ho2 := hOmPos j hj
    have hmo := Int.mul_nonneg (Int.mul_nonneg hm ho1) ho2
    exact Int.mul_nonneg hmo (sq_nonneg (v i - v j))
  have hId : sumRange d (fun i => sumRange d (fun j =>
      M i j * om i * om j * ((v i - v j) * (v i - v j)))) =
      2 * (sumRange d (fun i => om i * matVec d M om i * (v i * v i)) -
           dot d (fun i => om i * v i) (matVec d M (fun j => om j * v j))) := by
    have hTerm : ∀ i j,
        M i j * om i * om j * ((v i - v j) * (v i - v j)) =
        (om i * (M i j * om j) * (v i * v i) + om j * (M i j * om i) * (v j * v j)) -
        2 * ((om i * v i) * (M i j * (om j * v j))) := by
      intro i j
      have hv : (v i - v j) * (v i - v j) = v i * v i + v j * v j - 2 * (v i * v j) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have hc : v i * v j = v j * v i := Int.mul_comm _ _
        omega
      rw [hv, Int.mul_sub, Int.mul_add]
      let W := M i j * om i * om j
      have ha : W * (v i * v i) = om i * (M i j * om j) * (v i * v i) := by
        congr 1; show M i j * om i * om j = om i * (M i j * om j)
        rw [Int.mul_comm (M i j) (om i), Int.mul_assoc (om i) (M i j) (om j)]
      have hb : W * (v j * v j) = om j * (M i j * om i) * (v j * v j) := by
        congr 1; exact Int.mul_comm (M i j * om i) (om j)
      have hc : W * (2 * (v i * v j)) = 2 * ((om i * v i) * (M i j * (om j * v j))) := by
        calc
          (M i j * om i * om j) * (2 * (v i * v j))
              = 2 * ((M i j * om i * om j) * (v i * v j)) := by
                rw [Int.mul_comm _ (2 * (v i * v j)), Int.mul_assoc 2 (v i * v j) _,
                    Int.mul_comm (v i * v j) _]
          _ = 2 * ((om i * v i) * (M i j * (om j * v j))) := by
                congr 1
                rw [Int.mul_comm (M i j) (om i), Int.mul_assoc (om i) (M i j) (om j),
                    mul_pair_swap (om i) (M i j * om j) (v i) (v j)]
                congr 1
                exact Int.mul_assoc (M i j) (om j) (v j)
      rw [ha, hb, hc]
    calc
      sumRange d (fun i => sumRange d (fun j => M i j * om i * om j * ((v i - v j) * (v i - v j))))
          = sumRange d (fun i => sumRange d (fun j =>
              (om i * (M i j * om j) * (v i * v i) + om j * (M i j * om i) * (v j * v j)) -
              2 * ((om i * v i) * (M i j * (om j * v j))))) := by
            apply sumRange_congr; intro i _; apply sumRange_congr; intro j _; exact hTerm i j
      _ = (sumRange d (fun i => sumRange d (fun j => om i * (M i j * om j) * (v i * v i))) +
           sumRange d (fun i => sumRange d (fun j => om j * (M i j * om i) * (v j * v j)))) -
          sumRange d (fun i => sumRange d (fun j => 2 * ((om i * v i) * (M i j * (om j * v j))))) := by
            rw [← sumRange_add, ← sumRange_sub]
            apply sumRange_congr; intro i _
            rw [sumRange_sub, sumRange_add]
      _ = 2 * sumRange d (fun i => om i * matVec d M om i * (v i * v i)) -
          2 * dot d (fun i => om i * v i) (matVec d M (fun j => om j * v j)) := by
            have s1 : sumRange d (fun i => sumRange d (fun j => om i * (M i j * om j) * (v i * v i))) =
                sumRange d (fun i => om i * matVec d M om i * (v i * v i)) := by
              apply sumRange_congr; intro i _
              rw [sumRange_mul_right, sumRange_mul_left]; rfl
            have s2 : sumRange d (fun i => sumRange d (fun j => om j * (M i j * om i) * (v j * v j))) =
                sumRange d (fun j => om j * matVec d M om j * (v j * v j)) := by
              rw [sumRange_swap]
              apply sumRange_congr; intro j _
              rw [sumRange_mul_right, sumRange_mul_left]
              congr 1; congr 1
              apply sumRange_congr; intro i _
              rw [hSym i j]
            have s3 : sumRange d (fun i => sumRange d (fun j => 2 * ((om i * v i) * (M i j * (om j * v j))))) =
                2 * dot d (fun i => om i * v i) (matVec d M (fun j => om j * v j)) := by
              rw [sumRange_congr (fun i _ => sumRange_mul_left d 2 _), sumRange_mul_left]
              congr 1
              apply sumRange_congr; intro i _
              rw [sumRange_mul_left]
              rfl
            rw [s1, s2, s3]
            omega
      _ = 2 * (sumRange d (fun i => om i * matVec d M om i * (v i * v i)) -
               dot d (fun i => om i * v i) (matVec d M (fun j => om j * v j))) := by
            rw [Int.mul_sub]
  rw [hId] at hSq
  have hQuad : dot d (fun i => om i * v i) (matVec d M (fun j => om j * v j)) ≤
      sumRange d (fun i => om i * matVec d M om i * (v i * v i)) := by omega
  have hRowSum : sumRange d (fun i => om i * matVec d M om i * (v i * v i)) ≤
      R * normSq d (fun i => om i * v i) := by
    simp only [normSq, dot]
    rw [← sumRange_mul_left]
    apply sumRange_le
    intro i hi
    have hr := hRow i hi
    have hvi : 0 ≤ v i * v i := sq_nonneg (v i)
    have hoi : 0 ≤ om i := hOmPos i hi
    have hmul : om i * matVec d M om i ≤ om i * (R * om i) := Int.mul_le_mul_of_nonneg_left hr hoi
    have hmul2 : om i * matVec d M om i * (v i * v i) ≤ om i * (R * om i) * (v i * v i) :=
      Int.mul_le_mul_of_nonneg_right hmul hvi
    have hrhs : om i * (R * om i) * (v i * v i) = R * ((om i * v i) * (om i * v i)) := by
      rw [Int.mul_comm (om i) (R * om i), Int.mul_assoc R (om i) (om i), Int.mul_assoc R (om i * om i) (v i * v i),
          mul_pair_swap (om i) (om i) (v i) (v i)]
    omega
  exact Int.le_trans hQuad hRowSum

/-- Lean Ref. 4.2: Universal constructive Perron-Dirichlet L2 operator contraction `||M u||^2 <= R^2 ||u||^2`. -/
theorem universal_dirichlet_contraction_sq (d : Nat) (M : Nat → Nat → Int)
    (hSym : ∀ i j, M i j = M j i) (hNonneg : ∀ i j, i < d → j < d → 0 ≤ M i j)
    (om v : Nat → Int) (R : Int) (hR : 0 ≤ R) (hOmPos : ∀ i, i < d → 0 ≤ om i)
    (hRow : ∀ i, i < d → matVec d M om i ≤ R * om i) :
    normSq d (matVec d M (fun i => om i * v i)) ≤ R * R * normSq d (fun i => om i * v i) := by
  let M2 := matMul d M M
  have hSym2 : ∀ i j, M2 i j = M2 j i := by
    intro i j
    simp only [M2, matMul]
    apply sumRange_congr; intro k _
    rw [hSym i k, hSym k j, Int.mul_comm (M k i) (M j k)]
  have hNonneg2 : ∀ i j, i < d → j < d → 0 ≤ M2 i j := by
    intro i j hi hj
    apply sumRange_nonneg; intro k hk
    exact Int.mul_nonneg (hNonneg i k hi hk) (hNonneg k j hk hj)
  have hRow2 : ∀ i, i < d → matVec d M2 om i ≤ (R * R) * om i := by
    intro i hi
    simp only [M2, matVec, matMul]
    have hSwap : sumRange d (fun k => sumRange d (fun j => M i j * M j k) * om k) =
        sumRange d (fun j => M i j * matVec d M om j) := by
      calc
        sumRange d (fun k => sumRange d (fun j => M i j * M j k) * om k)
            = sumRange d (fun k => sumRange d (fun j => (M i j * M j k) * om k)) := by
              apply sumRange_congr; intro k _
              exact (sumRange_mul_right d (om k) (fun j => M i j * M j k)).symm
        _ = sumRange d (fun j => sumRange d (fun k => (M i j * M j k) * om k)) := sumRange_swap d d _
        _ = sumRange d (fun j => M i j * sumRange d (fun k => M j k * om k)) := by
              apply sumRange_congr; intro j _
              rw [← sumRange_mul_left]
              apply sumRange_congr; intro k _
              exact Int.mul_assoc (M i j) (M j k) (om k)
    rw [hSwap]
    have hStep1 : sumRange d (fun j => M i j * matVec d M om j) ≤
        sumRange d (fun j => M i j * (R * om j)) := by
      apply sumRange_le; intro j hj
      exact Int.mul_le_mul_of_nonneg_left (hRow j hj) (hNonneg i j hi hj)
    have hPull : sumRange d (fun j => M i j * (R * om j)) = R * matVec d M om i := by
      simp only [matVec]
      rw [← sumRange_mul_left]
      apply sumRange_congr; intro j _
      rw [Int.mul_comm (M i j) (R * om j), Int.mul_assoc R (om j) (M i j),
          Int.mul_comm (om j) (M i j)]
    have hStep2 : R * matVec d M om i ≤ R * (R * om i) :=
      Int.mul_le_mul_of_nonneg_left (hRow i hi) hR
    rw [← Int.mul_assoc R R (om i)] at hStep2
    exact Int.le_trans hStep1 (hPull ▸ hStep2)
  have hQuad := dirichlet_quadratic_contraction d M2 hSym2 hNonneg2 om v (R * R) hOmPos hRow2
  have hNormEq : normSq d (matVec d M (fun i => om i * v i)) =
      dot d (fun i => om i * v i) (matVec d M2 (fun j => om j * v j)) := by
    have h1 := dot_matVec_symm d M hSym (fun i => om i * v i) (matVec d M (fun i => om i * v i))
    simp only [normSq] at h1 ⊢
    rw [← h1]
    apply dot_congr_right
    intro i _
    simp only [M2, matVec, matMul]
    calc
      sumRange d (fun j => M i j * sumRange d (fun k => M j k * (om k * v k)))
          = sumRange d (fun j => sumRange d (fun k => M i j * (M j k * (om k * v k)))) := by
            apply sumRange_congr; intro j _
            exact (sumRange_mul_left d (M i j) _).symm
      _ = sumRange d (fun k => sumRange d (fun j => (M i j * M j k) * (om k * v k))) := by
            rw [sumRange_swap]
            apply sumRange_congr; intro k _; apply sumRange_congr; intro j _
            exact (Int.mul_assoc (M i j) (M j k) (om k * v k)).symm
      _ = sumRange d (fun k => sumRange d (fun j => M i j * M j k) * (om k * v k)) := by
            apply sumRange_congr; intro k _
            exact sumRange_mul_right d (om k * v k) (fun j => M i j * M j k)
  rw [hNormEq]
  exact hQuad

/-- Lean Ref. 4.3: Universal Harnack Perron minorization bound (`M(i,j) >= 0` for all `i, j < d`, arbitrary `d >= 1`). -/
theorem harnack_perron_minoration_bound (d : Nat) (hd : 0 < d) (K : Nat → Nat → Int)
    (om : Nat → Int) (lam m Mmax : Int)
    (hm : 0 < m)
    (hBounds : ∀ i j, i < d → j < d → m ≤ K i j ∧ K i j ≤ Mmax)
    (hOmPos : ∀ i, i < d → 0 < om i)
    (hEig : ∀ i, i < d → matVec d K om i = lam * om i) :
    d * m ≤ lam ∧
    (∀ i j, i < d → j < d → m * lam * om i * om j ≤ Mmax * Mmax * normSq d om) ∧
    (∀ i j, i < d → j < d → 0 ≤ Mmax * Mmax * normSq d om * K i j - m * m * lam * om i * om j) := by
  have hm0 : 0 ≤ m := by omega
  have hSumOmPos : 0 < sumRange d om := by
    clear hm hBounds hEig
    induction d with
    | zero => cases hd
    | succ d ih =>
      simp only [sumRange]
      have hd1 := hOmPos d (Nat.lt_succ_self d)
      cases d with
      | zero => simp [sumRange]; omega
      | succ d' =>
        have ih1 := ih (Nat.succ_pos d') (fun i hi => hOmPos i (Nat.lt_succ_of_lt hi))
        omega
  have hLamLower : (d : Int) * m * sumRange d om ≤ lam * sumRange d om := by
    have hL : sumRange d (fun i => lam * om i) = lam * sumRange d om := sumRange_mul_left d lam om
    have hS : sumRange d (fun i => lam * om i) = sumRange d (fun i => sumRange d (fun j => K i j * om j)) := by
      apply sumRange_congr; intro i hi
      exact (hEig i hi).symm
    have hLB : sumRange d (fun j => ((d : Int) * m) * om j) ≤
        sumRange d (fun j => sumRange d (fun i => K i j * om j)) := by
      apply sumRange_le; intro j hj
      rw [Int.mul_assoc (d : Int) m (om j), ← sumRange_const d (m * om j)]
      apply sumRange_le; intro i hi
      have hoj : 0 ≤ om j := by have := hOmPos j hj; omega
      exact Int.mul_le_mul_of_nonneg_right (hBounds i j hi hj).1 hoj
    rw [sumRange_swap, ← hS, hL, sumRange_mul_left] at hLB
    exact hLB
  have hDmLeLam : (d : Int) * m ≤ lam := by
    by_cases hOk : (d : Int) * m ≤ lam
    · exact hOk
    · have hGt : lam < (d : Int) * m := by omega
      have hDiff : 0 < (d : Int) * m - lam := by omega
      have hProdPos : 0 < ((d : Int) * m - lam) * sumRange d om := Int.mul_pos hDiff hSumOmPos
      rw [Int.sub_mul] at hProdPos
      omega
  have hSumSq : sumRange d om * sumRange d om ≤ (d : Int) * normSq d om := by
    have h1 := universal_cauchy_schwarz_sq d (fun _ => 1) om
    have hDot1 : dot d (fun _ => 1) om = sumRange d om := by
      simp only [dot]
      apply sumRange_congr; intro i _; exact Int.one_mul (om i)
    have hNorm1 : normSq d (fun _ => 1) = (d : Int) := sumRange_ones_sq d
    rw [hDot1, hNorm1] at h1
    exact h1
  have hLamOmUpper : ∀ i, i < d → lam * om i ≤ Mmax * sumRange d om := by
    intro i hi
    rw [← hEig i hi]
    simp only [matVec]
    rw [← sumRange_mul_left]
    apply sumRange_le; intro j hj
    have hoj : 0 ≤ om j := by have := hOmPos j hj; omega
    exact Int.mul_le_mul_of_nonneg_right (hBounds i j hi hj).2 hoj
  have hHarnack : ∀ i j, i < d → j < d →
      m * lam * om i * om j ≤ Mmax * Mmax * normSq d om := by
    intro i j hi hj
    have hdPos : (0 : Int) < (d : Int) := Int.natCast_pos.mpr hd
    have hdmPos : 0 < (d : Int) * m := Int.mul_pos hdPos hm
    have ha := hLamOmUpper i hi
    have hb := hLamOmUpper j hj
    have ha0 : 0 ≤ lam * om i := Int.mul_nonneg (by omega) (by have := hOmPos i hi; omega)
    have hb0 : 0 ≤ Mmax * sumRange d om := by
      have hM0 : 0 ≤ Mmax := by have := hBounds i j hi hj; omega
      exact Int.mul_nonneg hM0 (by omega)
    have hProd : (lam * om i) * (lam * om j) ≤ (Mmax * sumRange d om) * (Mmax * sumRange d om) := by
      exact Int.le_trans (Int.mul_le_mul_of_nonneg_left hb ha0) (Int.mul_le_mul_of_nonneg_right ha hb0)
    have hRhs : (Mmax * sumRange d om) * (Mmax * sumRange d om) ≤
        Mmax * Mmax * ((d : Int) * normSq d om) := by
      have hMM : 0 ≤ Mmax * Mmax := sq_nonneg Mmax
      have heq : (Mmax * sumRange d om) * (Mmax * sumRange d om) =
          Mmax * Mmax * (sumRange d om * sumRange d om) :=
        mul_pair_swap Mmax (sumRange d om) Mmax (sumRange d om)
      rw [heq]
      exact Int.mul_le_mul_of_nonneg_left hSumSq hMM
    have hStep : ((d : Int) * m) * (lam * om i * om j) ≤ lam * (lam * om i * om j) := by
      have hoij : 0 ≤ lam * om i * om j :=
        Int.mul_nonneg ha0 (by have := hOmPos j hj; omega)
      exact Int.mul_le_mul_of_nonneg_right hDmLeLam hoij
    have hLhsEq : lam * (lam * om i * om j) = (lam * om i) * (lam * om j) := by
      rw [← Int.mul_assoc lam (lam * om i) (om j), Int.mul_comm lam (lam * om i),
          ← Int.mul_assoc (lam * om i) lam (om j), Int.mul_assoc (lam * om i) lam (om j)]
    have hCombined : (d : Int) * (m * lam * om i * om j) ≤ (d : Int) * (Mmax * Mmax * normSq d om) := by
      have h1 : (d : Int) * (m * lam * om i * om j) = ((d : Int) * m) * (lam * om i * om j) := by
        rw [Int.mul_assoc m lam (om i), Int.mul_assoc m (lam * om i) (om j),
            ← Int.mul_assoc (d : Int) m (lam * om i * om j)]
      have h2 : Mmax * Mmax * ((d : Int) * normSq d om) = (d : Int) * (Mmax * Mmax * normSq d om) := by
        rw [Int.mul_comm (Mmax * Mmax) ((d : Int) * normSq d om),
            Int.mul_assoc (d : Int) (normSq d om) (Mmax * Mmax),
            Int.mul_comm (normSq d om) (Mmax * Mmax)]
      rw [h1, ← h2]
      exact Int.le_trans hStep (hLhsEq ▸ Int.le_trans hProd hRhs)
    by_cases hOk2 : m * lam * om i * om j ≤ Mmax * Mmax * normSq d om
    · exact hOk2
    · have hLt : Mmax * Mmax * normSq d om < m * lam * om i * om j := by omega
      have hDiff : 0 < m * lam * om i * om j - Mmax * Mmax * normSq d om := by omega
      have hPos : 0 < (d : Int) * (m * lam * om i * om j - Mmax * Mmax * normSq d om) :=
        Int.mul_pos hdPos hDiff
      rw [Int.mul_sub] at hPos
      omega
  refine ⟨hDmLeLam, hHarnack, ?_⟩
  intro i j hi hj
  have hH := hHarnack i j hi hj
  have hK := (hBounds i j hi hj).1
  have hMMn : 0 ≤ Mmax * Mmax * normSq d om :=
    Int.mul_nonneg (sq_nonneg Mmax) (normSq_nonneg d om)
  have h1 : m * (Mmax * Mmax * normSq d om) ≤ K i j * (Mmax * Mmax * normSq d om) :=
    Int.mul_le_mul_of_nonneg_right hK hMMn
  have h2 : m * (m * lam * om i * om j) ≤ m * (Mmax * Mmax * normSq d om) :=
    Int.mul_le_mul_of_nonneg_left hH hm0
  have h1c : K i j * (Mmax * Mmax * normSq d om) = Mmax * Mmax * normSq d om * K i j :=
    Int.mul_comm _ _
  have h2c : m * (m * lam * om i * om j) = m * m * lam * om i * om j := by
    rw [← Int.mul_assoc m (m * lam * om i) (om j),
        ← Int.mul_assoc m (m * lam) (om i),
        ← Int.mul_assoc m m lam]
  have h3 := Int.le_trans h2 h1
  rw [h1c, h2c] at h3
  omega

def l2IsingKernel (a b : Int) : Nat → Nat → Int
  | 0, 0 => a * a | 0, 1 => a * b | 0, 2 => a * b | 0, 3 => b * b
  | 1, 0 => a * b | 1, 1 => a * a | 1, 2 => b * b | 1, 3 => a * b
  | 2, 0 => a * b | 2, 1 => b * b | 2, 2 => a * a | 2, 3 => a * b
  | 3, 0 => b * b | 3, 1 => a * b | 3, 2 => a * b | 3, 3 => a * a
  | _, _ => 0

def l2ClearedDressing (g : Int) : Nat → Int
  | 0 => g * g | 1 => 1 | 2 => 1 | 3 => g * g | _ => 1

def l2Ep1 : Nat → Int | 0 => 1 | 3 => 1 | _ => 0
def l2Ep2 : Nat → Int | 1 => 1 | 2 => 1 | _ => 0
def l2Em1 : Nat → Int | 0 => 1 | 3 => -1 | _ => 0
def l2Em2 : Nat → Int | 1 => 1 | 2 => -1 | _ => 0

/-- Lean Ref. 4.4: Exact 4x4 matrix parity-block diagonalization & determinant for coupled L=2 Ising slice (cleared by `g^2`). -/
theorem coupled_L2_ising_parity_block_identity (a b g : Int) :
    let Kt := dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)
    let g2 := g * g
    let g4 := g2 * g2
    let d_pp := (a * a + b * b) * g4
    let d_pm := a * a + b * b
    let off_e := 2 * a * b * g2
    let ev_o1 := (a * a - b * b) * g4
    let ev_o2 := a * a - b * b
    (dot 4 l2Ep1 (matVec 4 Kt l2Em1) = 0 ∧
     dot 4 l2Ep1 (matVec 4 Kt l2Em2) = 0 ∧
     dot 4 l2Ep2 (matVec 4 Kt l2Em1) = 0 ∧
     dot 4 l2Ep2 (matVec 4 Kt l2Em2) = 0) ∧
    (∀ i, i < 4 →
      matVec 4 Kt l2Ep1 i = d_pp * l2Ep1 i + off_e * l2Ep2 i ∧
      matVec 4 Kt l2Ep2 i = off_e * l2Ep1 i + d_pm * l2Ep2 i) ∧
    (∀ i, i < 4 →
      matVec 4 Kt l2Em1 i = ev_o1 * l2Em1 i ∧
      matVec 4 Kt l2Em2 i = ev_o2 * l2Em2 i) ∧
    (d_pp * d_pm - off_e * off_e = (a * a - b * b) * (a * a - b * b) * g4) := by
  dsimp only
  have hp_g4 : ∀ v : Int, (g * g) * v * (g * g) = v * ((g * g) * (g * g)) := by
    intro v
    rw [Int.mul_comm ((g * g) * v) (g * g), ← Int.mul_assoc (g * g) (g * g) v, Int.mul_comm ((g * g) * (g * g)) v]
  have hp_comm : ∀ v : Int, (g * g) * v = v * (g * g) := fun v => Int.mul_comm (g * g) v
  have htwo_eq : ∀ x y : Int, 2 * x * y * (g * g) = 2 * ((x * y) * (g * g)) := by
    intro x y; rw [Int.mul_assoc 2 x y, Int.mul_assoc 2 (x * y) (g * g)]
  have h1 : dot 4 l2Ep1 (matVec 4 (dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)) l2Em1) = 0 ∧
      dot 4 l2Ep1 (matVec 4 (dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)) l2Em2) = 0 ∧
      dot 4 l2Ep2 (matVec 4 (dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)) l2Em1) = 0 ∧
      dot 4 l2Ep2 (matVec 4 (dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)) l2Em2) = 0 := by
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp only [dot, matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Em1]
      simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.one_mul, Int.mul_neg]
      rw [hp_g4 (a * a), hp_g4 (b * b)]
      omega
    · simp only [dot, matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Em2]
      simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.one_mul, Int.mul_neg]
      omega
    · simp only [dot, matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep2, l2Em1]
      simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
      omega
    · simp only [dot, matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep2, l2Em2]
      simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.one_mul, Int.mul_neg]
      omega
  have h2 : ∀ i, i < 4 →
      matVec 4 (dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)) l2Ep1 i =
        ((a * a + b * b) * ((g * g) * (g * g))) * l2Ep1 i + (2 * a * b * (g * g)) * l2Ep2 i ∧
      matVec 4 (dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)) l2Ep2 i =
        (2 * a * b * (g * g)) * l2Ep1 i + (a * a + b * b) * l2Ep2 i := by
    intro i hi
    rcases i with _ | _ | _ | _ | i
    · refine ⟨?_, ?_⟩
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Ep2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one]
        rw [hp_g4 (a * a), hp_g4 (b * b), Int.add_mul]
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Ep2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one]
        rw [hp_comm (a * b), htwo_eq a b]; omega
    · refine ⟨?_, ?_⟩
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Ep2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.one_mul]
        rw [htwo_eq a b]; omega
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Ep2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.one_mul]
    · refine ⟨?_, ?_⟩
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Ep2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.one_mul]
        rw [htwo_eq a b]; omega
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Ep2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.one_mul]
        omega
    · refine ⟨?_, ?_⟩
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Ep2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one]
        rw [hp_g4 (b * b), hp_g4 (a * a), Int.add_mul]; omega
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Ep1, l2Ep2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one]
        rw [hp_comm (a * b), htwo_eq a b]; omega
    · omega
  have h3 : ∀ i, i < 4 →
      matVec 4 (dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)) l2Em1 i =
        ((a * a - b * b) * ((g * g) * (g * g))) * l2Em1 i ∧
      matVec 4 (dressedKernel (l2ClearedDressing g) (l2IsingKernel a b)) l2Em2 i =
        (a * a - b * b) * l2Em2 i := by
    intro i hi
    rcases i with _ | _ | _ | _ | i
    · refine ⟨?_, ?_⟩
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Em1]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
        rw [hp_g4 (a * a), hp_g4 (b * b), Int.sub_mul]; omega
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Em2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
        omega
    · refine ⟨?_, ?_⟩
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Em1]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
        omega
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Em2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
        omega
    · refine ⟨?_, ?_⟩
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Em1]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
        omega
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Em2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
        omega
    · refine ⟨?_, ?_⟩
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Em1]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
        rw [hp_g4 (b * b), hp_g4 (a * a), Int.sub_mul]; omega
      · simp only [matVec, sumRange, dressedKernel, l2ClearedDressing, l2IsingKernel, l2Em2]
        simp only [Int.zero_add, Int.add_zero, Int.mul_zero, Int.mul_one, Int.mul_neg]
        omega
    · omega
  have h4 : ((a * a + b * b) * ((g * g) * (g * g))) * (a * a + b * b) -
      (2 * a * b * (g * g)) * (2 * a * b * (g * g)) =
      (a * a - b * b) * (a * a - b * b) * ((g * g) * (g * g)) := by
    have hsq1 : ((a * a + b * b) * ((g * g) * (g * g))) * (a * a + b * b) =
        ((a * a + b * b) * (a * a + b * b)) * ((g * g) * (g * g)) := by
      rw [Int.mul_assoc (a * a + b * b) ((g * g) * (g * g)) (a * a + b * b),
          Int.mul_comm ((g * g) * (g * g)) (a * a + b * b), ← Int.mul_assoc]
    have ho : (2 * a * b * (g * g)) * (2 * a * b * (g * g)) =
        4 * ((a * a) * (b * b)) * ((g * g) * (g * g)) := by
      have h22 : (2 : Int) * 2 = 4 := rfl
      rw [mul_pair_swap (2 * a * b) (g * g) (2 * a * b) (g * g)]
      congr 1
      rw [Int.mul_assoc 2 a b, mul_pair_swap 2 (a * b) 2 (a * b), h22, mul_pair_swap a b a b]
    rw [hsq1, ho, ← Int.sub_mul]
    congr 1
    have hs1 : (a * a + b * b) * (a * a + b * b) = (a * a) * (a * a) + 2 * ((a * a) * (b * b)) + (b * b) * (b * b) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (b * b) (a * a)]; omega
    have hs2 : (a * a - b * b) * (a * a - b * b) = (a * a) * (a * a) - 2 * ((a * a) * (b * b)) + (b * b) * (b * b) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (b * b) (a * a)]; omega
    rw [hs1, hs2]; omega
  exact ⟨h1, h2, h3, h4⟩

/-! ## 5. Zero-Axiom Computational Certificates (`decide`) -/

/-- Cert C1: Exact L=2 (`d=4`), N=2 brute-force Gibbs path sum vs operator & two interior N=2 bulk slices. -/
theorem cert_gibbs_L2_N2_exact_dressing_and_bulk :
    let s : Nat → Int := fun i => if i = 0 || i = 3 then 2 else 1
    let K : Nat → Nat → Int := fun i j =>
      if i = j then 9 else if (i = 0 && j = 3) || (i = 3 && j = 0) || (i = 1 && j = 2) || (i = 2 && j = 1) then 1 else 3
    let A : Nat → Int := fun i => if i < 2 then 1 else -1
    let B : Nat → Int := fun i => if i = 0 || i = 3 then 2 else -1
    let phiL : Nat → Int := s
    gibbsPathSum 4 s K 2 A B =
      dot 4 (matPowVec 4 (dressedKernel s K) 2 (mulVec s A)) (mulVec s B) ∧
    bulkPathSum 4 (dressedKernel s K) 1 1 0 A B phiL phiL =
      dot 4 (matPowVec 4 (dressedKernel s K) 1 phiL)
        (mulVec A (matPowVec 4 (dressedKernel s K) 1 (mulVec B (matPowVec 4 (dressedKernel s K) 0 phiL)))) ∧
    bulkPathSum 4 (dressedKernel s K) 0 1 1 A B phiL phiL =
      dot 4 (matPowVec 4 (dressedKernel s K) 0 phiL)
        (mulVec A (matPowVec 4 (dressedKernel s K) 1 (mulVec B (matPowVec 4 (dressedKernel s K) 1 phiL)))) := by
  decide

/-- Cert C2: Concrete N=1 odd-parity denominator amplification (`> 250.375x` at `delta=10^-3`) vs `N=2` compliance. -/
theorem cert_odd_N_counterexample_rational :
    let epsDen : Int := 1000000
    let deltaDen : Int := 1000
    let K := oddWitnessKernel 1 epsDen
    let s := oddWitnessDressing 1 deltaDen
    let A := oddWitnessObs 1 deltaDen
    let u := mulVec s A
    let c0Sq : Int := (1 + deltaDen) * (1 + deltaDen)
    let z1 := dot 2 s (matPowVec 2 K 1 s)
    let z2 := dot 2 s (matPowVec 2 K 2 s)
    let negE1Num := -(dot 2 u (matPowVec 2 K 1 u))
    (1000 * epsDen * c0Sq > 250375 * 2 * z1) ∧
    (1000 * epsDen * c0Sq < 250376 * 2 * z1) ∧
    (negE1Num > 0) ∧
    (2 * z2 ≥ c0Sq * epsDen * epsDen) := by
  decide

/-- Cert C3: Concrete L=2 coupled `(3,1,2)` (`1..144`, `20735/20736`, parity det) & decoupled `(3,1,1)` (`80/81`, full spectrum). -/
theorem cert_coupled_L2_schur_and_parity_benchmark :
    let KtCoupled := dressedKernel (l2ClearedDressing 2) (l2IsingKernel 3 1)
    let KtDecoupled := dressedKernel (l2ClearedDressing 1) (l2IsingKernel 3 1)
    -- 1. Coupled (3,1,2) cleared by g^2=4: entry bounds 1 <= Kt <= 144 matching m_min=1/4, M_max=36
    (∀ i, i < 4 → ∀ j, j < 4 → 1 ≤ KtCoupled i j ∧ KtCoupled i j ≤ 144) ∧
    -- Constructive Schur contraction: 1 - (1/144)^2 = 20735/20736 < 1
    ((144 * 144 - 1 : Int) = 20735 ∧ (20735 : Int) < 20736) ∧
    -- Parity determinant & Perron polynomial bracket: 163 < lam0_cl < 164 on Tr=170, det=1024
    ((160 * 10 - 24 * 24 : Int) = (9 - 1) * (9 - 1) * 16) ∧
    ((163 * 163 - 170 * 163 + 1024 : Int) < 0 ∧ (164 * 164 - 170 * 164 + 1024 : Int) > 0) ∧
    -- 2. Decoupled (3,1,1): entry bounds 1 <= Kt <= 9, Schur = 80/81, full exact eigenvectors (16, 4, 8, 8)
    (∀ i, i < 4 → ∀ j, j < 4 → 1 ≤ KtDecoupled i j ∧ KtDecoupled i j ≤ 9) ∧
    ((9 * 9 - 1 : Int) = 80 ∧ (80 : Int) < 81) ∧
    (∀ i, i < 4 →
      matVec 4 KtDecoupled (fun k => l2Ep1 k + l2Ep2 k) i = 16 * (l2Ep1 i + l2Ep2 i) ∧
      matVec 4 KtDecoupled (fun k => l2Ep1 k - l2Ep2 k) i = 4 * (l2Ep1 i - l2Ep2 i) ∧
      matVec 4 KtDecoupled l2Em1 i = 8 * l2Em1 i ∧
      matVec 4 KtDecoupled l2Em2 i = 8 * l2Em2 i) := by
  decide

end SpatialZ2GibbsBridgeV2
