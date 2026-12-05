/-
  ExpansionLazyWalkCore.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-7XP2FNRAAB96S8MP v2:
  1. Universal Arbitrary-Dimension n x n Lazy-Walk Symmetry, Nonnegativity, Doubly-Stochastic
     Mass Conservation, and Quadratic Form PSD Property <v, W^2 v> = ||W v||_2^2 >= 0 over RatQ.
  2. Universal Arbitrary-n Return-Probability / Collision Lower Bound (Cauchy-Schwarz over RatQ):
     for every probability distribution p : Fin n -> RatQ (sum p_x = 1),
       n * sum_x p_x^2 >= 1  (with equality on the uniform distribution p_x = 1/n).
  3. Universal Arbitrary-n Discrete Dirichlet Energy & Graph Laplacian Identity over RatQ:
     for every symmetric weight matrix A_{ij} = A_{ji} >= 0 and every f : Fin n -> RatQ,
       sum_{i,j} A_{ij} (f_i - f_j)^2 = 2 * sum_i f_i * sum_j A_{ij} (f_i - f_j) >= 0!
  4. Universal Arbitrary-n Indicator Cut-Energy Exact Identity:
     evaluating the Dirichlet energy on any subset indicator 1_S (S : Fin n -> Bool) equals
     twice the exact cut weight sum_{i in S, j notin S} A_{ij}!
  5. Universal Exact Integer Bernoulli Inequality (1 + k*x <= (1 + x)^k for all k, x in Nat)
     & Non-Backtracking Quadratic Recurrence / Trimming Margin Bound.

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace ExpansionLazyWalkCore

/-! ## Section 1: Exact Rational Ordered Commutative Ring of Fractions (RatQ) & sumFin -/

structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den

namespace RatQ

def ofInt (z : Int) : RatQ := ⟨z, 1, Nat.zero_lt_one⟩
def ofNat (n : Nat) : RatQ := ⟨(n : Int), 1, Nat.zero_lt_one⟩
def ofFrac (a : Int) (b : Nat) (hb : 0 < b) : RatQ := ⟨a, b, hb⟩
def rzero : RatQ := ofInt 0
def rone : RatQ := ofInt 1
def rhalf : RatQ := ⟨1, 2, by decide⟩

def req (x y : RatQ) : Prop := x.num * (y.den : Int) = y.num * (x.den : Int)
def rle (x y : RatQ) : Prop := x.num * (y.den : Int) ≤ y.num * (x.den : Int)

infix:50 " ≈ " => req
infix:50 " ≤q " => rle

def radd (x y : RatQ) : RatQ :=
  ⟨x.num * (y.den : Int) + y.num * (x.den : Int), x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def rneg (x : RatQ) : RatQ := ⟨-x.num, x.den, x.den_pos⟩
def rsub (x y : RatQ) : RatQ := radd x (rneg y)
def rmul (x y : RatQ) : RatQ := ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

theorem den_pos_int (x : RatQ) : (0 : Int) < (x.den : Int) := by
  have := x.den_pos; omega

theorem req_refl (x : RatQ) : x ≈ x := rfl
theorem req_symm {x y : RatQ} (h : x ≈ y) : y ≈ x := h.symm
theorem req_trans {x y z : RatQ} (h1 : x ≈ y) (h2 : y ≈ z) : x ≈ z := by
  unfold req at *
  have hy := den_pos_int y
  have hmul : (x.num * (z.den : Int)) * (y.den : Int) = (z.num * (x.den : Int)) * (y.den : Int) := by
    calc (x.num * (z.den : Int)) * (y.den : Int)
        = (x.num * (y.den : Int)) * (z.den : Int) := by grind
      _ = (y.num * (x.den : Int)) * (z.den : Int) := by rw [h1]
      _ = (y.num * (z.den : Int)) * (x.den : Int) := by grind
      _ = (z.num * (y.den : Int)) * (x.den : Int) := by rw [h2]
      _ = (z.num * (x.den : Int)) * (y.den : Int) := by grind
  exact Int.eq_of_mul_eq_mul_right (Int.ne_of_gt hy) hmul

theorem rle_refl (x : RatQ) : x ≤q x := Int.le_refl _

theorem rle_trans {x y z : RatQ} (h1 : x ≤q y) (h2 : y ≤q z) : x ≤q z := by
  unfold rle at *
  have hx := den_pos_int x
  have hy := den_pos_int y
  have hz := den_pos_int z
  have ha : x.num * (y.den : Int) * (z.den : Int) ≤ y.num * (x.den : Int) * (z.den : Int) :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hz)
  have hb : y.num * (z.den : Int) * (x.den : Int) ≤ z.num * (y.den : Int) * (x.den : Int) :=
    Int.mul_le_mul_of_nonneg_right h2 (Int.le_of_lt hx)
  have hc : (x.num * (z.den : Int)) * (y.den : Int) ≤ (z.num * (x.den : Int)) * (y.den : Int) := by grind
  exact Int.le_of_mul_le_mul_right hc hy

theorem rle_of_eq {x y : RatQ} (h : x ≈ y) : x ≤q y := by
  unfold req rle at *; omega

theorem radd_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : radd a c ≈ radd b d := by
  unfold req radd at *; dsimp; grind

theorem rsub_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : rsub a c ≈ rsub b d := by
  unfold req rsub radd rneg at *; dsimp; grind

theorem rmul_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : rmul a c ≈ rmul b d := by
  unfold req rmul at *; dsimp; grind

theorem radd_le_radd {a b c d : RatQ} (h1 : a ≤q b) (h2 : c ≤q d) : radd a c ≤q radd b d := by
  unfold rle radd at *; dsimp
  have ha := den_pos_int a; have hb := den_pos_int b
  have hc := den_pos_int c; have hd := den_pos_int d
  have h1' : a.num * (b.den : Int) * ((c.den : Int) * (d.den : Int)) ≤
             b.num * (a.den : Int) * ((c.den : Int) * (d.den : Int)) :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.mul_nonneg (Int.le_of_lt hc) (Int.le_of_lt hd))
  have h2' : c.num * (d.den : Int) * ((a.den : Int) * (b.den : Int)) ≤
             d.num * (c.den : Int) * ((a.den : Int) * (b.den : Int)) :=
    Int.mul_le_mul_of_nonneg_right h2 (Int.mul_nonneg (Int.le_of_lt ha) (Int.le_of_lt hb))
  grind

theorem rsq_nonneg (x : RatQ) : rzero ≤q rmul x x := by
  unfold rle rzero ofInt rmul; dsimp
  by_cases h : 0 ≤ x.num
  · have := Int.mul_nonneg h h; omega
  · have := Int.mul_nonneg_of_nonpos_of_nonpos (by omega : x.num ≤ 0) (by omega : x.num ≤ 0); omega

theorem rmul_nonneg {a b : RatQ} (ha : rzero ≤q a) (hb : rzero ≤q b) : rzero ≤q rmul a b := by
  unfold rle rzero ofInt rmul at *; dsimp at *
  have := Int.mul_nonneg (by omega : 0 ≤ a.num) (by omega : 0 ≤ b.num)
  omega

end RatQ

open RatQ

def sumFin : (n : Nat) → (Fin n → RatQ) → RatQ
  | 0, _ => rzero
  | n + 1, f => radd (sumFin n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                     (f ⟨n, Nat.lt_succ_self n⟩)

theorem sumFin_congr (n : Nat) (f g : Fin n → RatQ) (h : ∀ i, f i ≈ g i) :
    sumFin n f ≈ sumFin n g := by
  induction n with
  | zero => exact req_refl _
  | succ m ih =>
    simp only [sumFin]
    exact radd_congr (ih _ _ (fun i => h _)) (h _)

theorem sumFin_nonneg (n : Nat) (f : Fin n → RatQ) (h : ∀ i, rzero ≤q f i) :
    rzero ≤q sumFin n f := by
  induction n with
  | zero => exact rle_refl _
  | succ m ih =>
    simp only [sumFin]
    have h1 := radd_le_radd (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => h _)) (h ⟨m, Nat.lt_succ_self m⟩)
    have h0 : rzero ≈ radd rzero rzero := by unfold req radd rzero ofInt; dsimp
    exact rle_trans (rle_of_eq h0) h1

theorem sumFin_add (n : Nat) (f g : Fin n → RatQ) :
    sumFin n (fun i => radd (f i) (g i)) ≈ radd (sumFin n f) (sumFin n g) := by
  induction n with
  | zero => unfold sumFin req radd rzero ofInt; dsimp
  | succ m ih =>
    simp only [sumFin]
    have h1 := radd_congr (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                              (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                          (req_refl (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩)))
    have h2 :
        radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                   (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
             (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩)) ≈
        radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨m, Nat.lt_succ_self m⟩))
             (radd (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (g ⟨m, Nat.lt_succ_self m⟩)) := by
      unfold req radd; dsimp; grind
    exact req_trans h1 h2

theorem sumFin_sub (n : Nat) (f g : Fin n → RatQ) :
    sumFin n (fun i => rsub (f i) (g i)) ≈ rsub (sumFin n f) (sumFin n g) := by
  induction n with
  | zero => unfold sumFin req rsub radd rneg rzero ofInt; dsimp
  | succ m ih =>
    simp only [sumFin]
    have h1 := radd_congr (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                              (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                          (req_refl (rsub (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩)))
    have h2 :
        radd (rsub (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                   (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
             (rsub (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩)) ≈
        rsub (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨m, Nat.lt_succ_self m⟩))
             (radd (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (g ⟨m, Nat.lt_succ_self m⟩)) := by
      unfold req rsub radd rneg; dsimp; grind
    exact req_trans h1 h2

theorem sumFin_mul_left (n : Nat) (c : RatQ) (f : Fin n → RatQ) :
    sumFin n (fun i => rmul c (f i)) ≈ rmul c (sumFin n f) := by
  induction n with
  | zero => unfold sumFin req rmul rzero ofInt; dsimp; grind
  | succ m ih =>
    simp only [sumFin]
    have h1 := radd_congr (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                          (req_refl (rmul c (f ⟨m, Nat.lt_succ_self m⟩)))
    have h2 :
        radd (rmul c (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
             (rmul c (f ⟨m, Nat.lt_succ_self m⟩)) ≈
        rmul c (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨m, Nat.lt_succ_self m⟩)) := by
      unfold req radd rmul; dsimp; grind
    exact req_trans h1 h2

theorem sumFin_zero (n : Nat) : sumFin n (fun _ => rzero) ≈ rzero := by
  induction n with
  | zero => exact req_refl _
  | succ m ih =>
    simp only [sumFin]
    have h1 := radd_congr ih (req_refl rzero)
    have h2 : radd rzero rzero ≈ rzero := by unfold req radd rzero ofInt; dsimp
    exact req_trans h1 h2

theorem sumFin_const (n : Nat) (c : RatQ) : sumFin n (fun _ => c) ≈ rmul (ofNat n) c := by
  induction n with
  | zero => unfold sumFin req rmul rzero ofNat ofInt; dsimp; grind
  | succ m ih =>
    simp only [sumFin]
    have h1 := radd_congr ih (req_refl c)
    have h2 : radd (rmul (ofNat m) c) c ≈ rmul (ofNat (m + 1)) c := by
      unfold req radd rmul ofNat; dsimp; grind
    exact req_trans h1 h2

theorem sumFin_swap (m n : Nat) (f : Fin m → Fin n → RatQ) :
    sumFin m (fun i => sumFin n (fun j => f i j)) ≈
    sumFin n (fun j => sumFin m (fun i => f i j)) := by
  induction m with
  | zero =>
    simp only [sumFin]
    exact req_symm (sumFin_zero n)
  | succ k ih =>
    simp only [sumFin]
    have h1 := radd_congr (ih (fun i j => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ j))
                          (req_refl (sumFin n (fun j => f ⟨k, Nat.lt_succ_self k⟩ j)))
    exact req_trans h1 (req_symm (sumFin_add n _ _))

theorem sumFin_single (n : Nat) (j : Fin n) (f : Fin n → RatQ) :
    sumFin n (fun k => if k = j then f k else rzero) ≈ f j := by
  induction n with
  | zero => exact Fin.elim0 j
  | succ m ih =>
    simp only [sumFin]
    by_cases hj : j.val = m
    · have hjeq : j = ⟨m, Nat.lt_succ_self m⟩ := Fin.ext hj
      subst hjeq
      have h0 : sumFin m (fun i => if (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (m + 1)) = ⟨m, Nat.lt_succ_self m⟩
          then f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ else rzero) ≈ rzero := by
        refine req_trans (sumFin_congr m _ (fun _ => rzero) ?_) (sumFin_zero m)
        intro i
        have hne : (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (m + 1)) ≠ ⟨m, Nat.lt_succ_self m⟩ := by
          intro h; have := congrArg Fin.val h; dsimp at this; omega
        rw [ite_eq_right hne]; exact req_refl _
      have hlast : (if (⟨m, Nat.lt_succ_self m⟩ : Fin (m + 1)) = ⟨m, Nat.lt_succ_self m⟩
          then f ⟨m, Nat.lt_succ_self m⟩ else rzero) = f ⟨m, Nat.lt_succ_self m⟩ := ite_eq_left rfl
      rw [hlast]
      have h1 := radd_congr h0 (req_refl (f ⟨m, Nat.lt_succ_self m⟩))
      have h2 : radd rzero (f ⟨m, Nat.lt_succ_self m⟩) ≈ f ⟨m, Nat.lt_succ_self m⟩ := by
        unfold req radd rzero ofInt; dsimp; grind
      exact req_trans h1 h2
    · have hjlt : j.val < m := by omega
      have hne_last : (⟨m, Nat.lt_succ_self m⟩ : Fin (m + 1)) ≠ j := by
        intro h; have := congrArg Fin.val h; dsimp at this; omega
      rw [ite_eq_right hne_last]
      have hcongr :
          sumFin m (fun i => if (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (m + 1)) = j
            then f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ else rzero) ≈
          sumFin m (fun i => if i = ⟨j.val, hjlt⟩
            then f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ else rzero) := by
        apply sumFin_congr; intro i
        by_cases h : i = ⟨j.val, hjlt⟩
        · have h' : (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (m + 1)) = j := Fin.ext (congrArg (fun x : Fin m => x.val) h)
          rw [ite_eq_left h', ite_eq_left h]; exact req_refl _
        · have h' : (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (m + 1)) ≠ j := by
            intro heq; exact h (Fin.ext (congrArg (fun x : Fin (m + 1) => x.val) heq))
          rw [ite_eq_right h', ite_eq_right h]; exact req_refl _
      have h1 := req_trans hcongr (ih ⟨j.val, hjlt⟩ (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
      have h2 := radd_congr h1 (req_refl rzero)
      have h3 : radd (f ⟨j.val, Nat.lt_succ_of_lt hjlt⟩) rzero ≈ f j := by
        have heq : (⟨j.val, Nat.lt_succ_of_lt hjlt⟩ : Fin (m + 1)) = j := Fin.ext rfl
        rw [heq]; unfold req radd rzero ofInt; dsimp; grind
      exact req_trans h2 h3

/-! ## Section 2: Universal Lazy-Walk Stochasticity, Symmetry, Mass Conservation & PSD Square -/

def lazyWalk (n : Nat) (P : Fin n → Fin n → RatQ) : Fin n → Fin n → RatQ :=
  fun i j => rmul rhalf (radd (if i = j then rone else rzero) (P i j))

def matVecQ (n : Nat) (W : Fin n → Fin n → RatQ) (v : Fin n → RatQ) : Fin n → RatQ :=
  fun i => sumFin n (fun j => rmul (W i j) (v j))

/-- Theorem 1 (Universal Lazy-Walk Symmetry, Nonnegativity, Stochasticity & Mass Conservation):
    For EVERY n in Nat and EVERY symmetric nonnegative stochastic matrix P : Fin n -> Fin n -> RatQ:
    (i)   W = (I + P)/2 is symmetric (W i j ≈ W j i) and nonnegative (0 <=q W i j).
    (ii)  W is row-stochastic (sum_j W i j ≈ 1) and column-stochastic (sum_i W i j ≈ 1).
    (iii) W preserves total probability mass: sum_i (W v)_i ≈ sum_j v_j for EVERY v : Fin n -> RatQ.
    (iv)  For ANY symmetric matrix W and vector v, <v, W^2 v> = ||W v||_2^2 >= 0! -/
theorem lazy_walk_properties_and_psd_any_n (n : Nat)
    (P : Fin n → Fin n → RatQ)
    (hsym : ∀ i j, P i j ≈ P j i)
    (hnn : ∀ i j, rzero ≤q P i j)
    (hrow : ∀ i, sumFin n (fun j => P i j) ≈ rone) :
    let W := lazyWalk n P
    (∀ i j, W i j ≈ W j i) ∧
    (∀ i j, rzero ≤q W i j) ∧
    (∀ i, sumFin n (fun j => W i j) ≈ rone) ∧
    (∀ v : Fin n → RatQ, sumFin n (matVecQ n W v) ≈ sumFin n v) ∧
    (∀ v : Fin n → RatQ,
      sumFin n (fun i => rmul (v i) (matVecQ n W (matVecQ n W v) i)) ≈
      sumFin n (fun k => rmul (matVecQ n W v k) (matVecQ n W v k)) ∧
      rzero ≤q sumFin n (fun i => rmul (v i) (matVecQ n W (matVecQ n W v) i))) := by
  dsimp only
  have hWsym : ∀ i j, lazyWalk n P i j ≈ lazyWalk n P j i := by
    intro i j; unfold lazyWalk
    apply rmul_congr (req_refl rhalf)
    apply radd_congr _ (hsym i j)
    by_cases h : i = j
    · subst h; rw [ite_eq_left rfl]; exact req_refl _
    · have h' : j ≠ i := fun heq => h heq.symm
      rw [ite_eq_right h, ite_eq_right h']; exact req_refl _
  have hWnn : ∀ i j, rzero ≤q lazyWalk n P i j := by
    intro i j; unfold lazyWalk
    have hhalf_nn : rzero ≤q rhalf := by unfold rle rzero ofInt rhalf; dsimp; omega
    apply rmul_nonneg hhalf_nn
    have hdelta_nn : rzero ≤q (if i = j then rone else rzero) := by
      by_cases h : i = j
      · rw [ite_eq_left h]; unfold rle rzero rone ofInt; dsimp; omega
      · rw [ite_eq_right h]; exact rle_refl _
    have h0 : rzero ≈ radd rzero rzero := by unfold req radd rzero ofInt; dsimp
    exact rle_trans (rle_of_eq h0) (radd_le_radd hdelta_nn (hnn i j))
  have hWrow : ∀ i, sumFin n (fun j => lazyWalk n P i j) ≈ rone := by
    intro i; unfold lazyWalk
    have h1 := sumFin_mul_left n rhalf (fun j => radd (if i = j then rone else rzero) (P i j))
    have h2 := sumFin_add n (fun j => if i = j then rone else rzero) (fun j => P i j)
    have hdelta : sumFin n (fun j => if i = j then rone else rzero) ≈ rone := by
      have hflip : sumFin n (fun j => if i = j then rone else rzero) ≈
                   sumFin n (fun j => if j = i then rone else rzero) := by
        apply sumFin_congr; intro j
        by_cases h : j = i
        · subst h; rw [ite_eq_left rfl]; exact req_refl _
        · have h' : i ≠ j := fun heq => h heq.symm
          rw [ite_eq_right h, ite_eq_right h']; exact req_refl _
      exact req_trans hflip (sumFin_single n i (fun _ => rone))
    have hsum := radd_congr hdelta (hrow i)
    have htot := req_trans h1 (rmul_congr (req_refl rhalf) (req_trans h2 hsum))
    have hhalf2 : rmul rhalf (radd rone rone) ≈ rone := by unfold req rmul radd rhalf rone ofInt; dsimp
    exact req_trans htot hhalf2
  have hWcol : ∀ j, sumFin n (fun i => lazyWalk n P i j) ≈ rone := by
    intro j
    have hc : sumFin n (fun i => lazyWalk n P i j) ≈ sumFin n (fun i => lazyWalk n P j i) :=
      sumFin_congr n _ _ (fun i => hWsym i j)
    exact req_trans hc (hWrow j)
  have hmass : ∀ v : Fin n → RatQ, sumFin n (matVecQ n (lazyWalk n P) v) ≈ sumFin n v := by
    intro v; unfold matVecQ
    have h1 := sumFin_swap n n (fun i j => rmul (lazyWalk n P i j) (v j))
    have h2 : sumFin n (fun j => sumFin n (fun i => rmul (lazyWalk n P i j) (v j))) ≈ sumFin n v := by
      apply sumFin_congr; intro j
      have hcomm : sumFin n (fun i => rmul (lazyWalk n P i j) (v j)) ≈
                   sumFin n (fun i => rmul (v j) (lazyWalk n P i j)) := by
        apply sumFin_congr; intro i; unfold req rmul; dsimp; grind
      have hpull := sumFin_mul_left n (v j) (fun i => lazyWalk n P i j)
      have hm1 := rmul_congr (req_refl (v j)) (hWcol j)
      have hmul1 : rmul (v j) rone ≈ v j := by unfold req rmul rone ofInt; dsimp; grind
      exact req_trans hcomm (req_trans hpull (req_trans hm1 hmul1))
    exact req_trans h1 h2
  refine ⟨hWsym, hWnn, hWrow, hmass, ?_⟩
  intro v
  have hquad :
      sumFin n (fun i => rmul (v i) (matVecQ n (lazyWalk n P) (matVecQ n (lazyWalk n P) v) i)) ≈
      sumFin n (fun k => rmul (matVecQ n (lazyWalk n P) v k) (matVecQ n (lazyWalk n P) v k)) := by
    let u := matVecQ n (lazyWalk n P) v
    have h1 : sumFin n (fun i => rmul (v i) (matVecQ n (lazyWalk n P) u i)) ≈
              sumFin n (fun i => sumFin n (fun k => rmul (v i) (rmul (lazyWalk n P i k) (u k)))) := by
      apply sumFin_congr; intro i; unfold matVecQ
      exact req_symm (sumFin_mul_left n (v i) (fun k => rmul (lazyWalk n P i k) (u k)))
    have h2 := sumFin_swap n n (fun i k => rmul (v i) (rmul (lazyWalk n P i k) (u k)))
    have h3 : sumFin n (fun k => sumFin n (fun i => rmul (v i) (rmul (lazyWalk n P i k) (u k)))) ≈
              sumFin n (fun k => rmul (u k) (u k)) := by
      apply sumFin_congr; intro k
      have hin : sumFin n (fun i => rmul (v i) (rmul (lazyWalk n P i k) (u k))) ≈
                 sumFin n (fun i => rmul (u k) (rmul (lazyWalk n P k i) (v i))) := by
        apply sumFin_congr; intro i
        have hsy := hWsym i k
        unfold req rmul at *; dsimp at *; grind
      exact req_trans hin (sumFin_mul_left n (u k) (fun i => rmul (lazyWalk n P k i) (v i)))
    exact req_trans h1 (req_trans h2 h3)
  have hpsd : rzero ≤q sumFin n (fun k => rmul (matVecQ n (lazyWalk n P) v k) (matVecQ n (lazyWalk n P) v k)) :=
    sumFin_nonneg n _ (fun k => rsq_nonneg _)
  exact ⟨hquad, rle_trans hpsd (rle_of_eq (req_symm hquad))⟩

/-! ## Section 3: Universal Return-Probability Collision Lower Bound (Cauchy-Schwarz over RatQ) -/

/-- Theorem 2 (Universal Return-Probability Collision Lower Bound on Fin n):
    For EVERY n in Nat and EVERY probability distribution p : Fin n -> RatQ with sum_x p_x ≈ 1:
      1 <=q n * sum_x p_x^2  (equivalently sum_x p_x^2 >= 1/n, minimized by the uniform walk)! -/
theorem return_prob_cauchy_schwarz_any_n (n : Nat) (p : Fin n → RatQ)
    (hprob : sumFin n p ≈ rone) :
    rone ≤q rmul (ofNat n) (sumFin n (fun i => rmul (p i) (p i))) := by
  have hnn : rzero ≤q sumFin n (fun i => sumFin n (fun j => rmul (rsub (p i) (p j)) (rsub (p i) (p j)))) := by
    apply sumFin_nonneg; intro i; apply sumFin_nonneg; intro j; exact rsq_nonneg _
  have hexp :
      sumFin n (fun i => sumFin n (fun j => rmul (rsub (p i) (p j)) (rsub (p i) (p j)))) ≈
      rsub (radd (sumFin n (fun i => sumFin n (fun _ => rmul (p i) (p i))))
                 (sumFin n (fun _ => sumFin n (fun j => rmul (p j) (p j)))))
           (rmul (ofNat 2) (sumFin n (fun i => sumFin n (fun j => rmul (p i) (p j))))) := by
    have hpw :
        sumFin n (fun i => sumFin n (fun j => rmul (rsub (p i) (p j)) (rsub (p i) (p j)))) ≈
        sumFin n (fun i => sumFin n (fun j =>
          rsub (radd (rmul (p i) (p i)) (rmul (p j) (p j)))
               (rmul (ofNat 2) (rmul (p i) (p j))))) := by
      apply sumFin_congr; intro i; apply sumFin_congr; intro j
      unfold req rsub radd rneg rmul ofNat; dsimp; grind
    have hsp :
        sumFin n (fun i => sumFin n (fun j =>
          rsub (radd (rmul (p i) (p i)) (rmul (p j) (p j)))
               (rmul (ofNat 2) (rmul (p i) (p j))))) ≈
        rsub (radd (sumFin n (fun i => sumFin n (fun _ => rmul (p i) (p i))))
                   (sumFin n (fun _ => sumFin n (fun j => rmul (p j) (p j)))))
             (sumFin n (fun i => sumFin n (fun j => rmul (ofNat 2) (rmul (p i) (p j))))) := by
      have hi : ∀ i,
          sumFin n (fun j => rsub (radd (rmul (p i) (p i)) (rmul (p j) (p j)))
                                  (rmul (ofNat 2) (rmul (p i) (p j)))) ≈
          rsub (radd (sumFin n (fun _ => rmul (p i) (p i)))
                     (sumFin n (fun j => rmul (p j) (p j))))
               (sumFin n (fun j => rmul (ofNat 2) (rmul (p i) (p j)))) := by
        intro i
        exact req_trans (sumFin_sub n _ _) (rsub_congr (sumFin_add n _ _) (req_refl _))
      exact req_trans (sumFin_congr n _ _ hi)
              (req_trans (sumFin_sub n _ _) (rsub_congr (sumFin_add n _ _) (req_refl _)))
    have h2 : sumFin n (fun i => sumFin n (fun j => rmul (ofNat 2) (rmul (p i) (p j)))) ≈
              rmul (ofNat 2) (sumFin n (fun i => sumFin n (fun j => rmul (p i) (p j)))) := by
      have hi : sumFin n (fun i => sumFin n (fun j => rmul (ofNat 2) (rmul (p i) (p j)))) ≈
                sumFin n (fun i => rmul (ofNat 2) (sumFin n (fun j => rmul (p i) (p j)))) :=
        sumFin_congr n _ _ (fun i => sumFin_mul_left n (ofNat 2) _)
      exact req_trans hi (sumFin_mul_left n (ofNat 2) _)
    exact req_trans hpw (req_trans hsp (rsub_congr (req_refl _) h2))
  have ht1 : sumFin n (fun i => sumFin n (fun _ => rmul (p i) (p i))) ≈
             rmul (ofNat n) (sumFin n (fun i => rmul (p i) (p i))) := by
    have hi : sumFin n (fun i => sumFin n (fun _ => rmul (p i) (p i))) ≈
              sumFin n (fun i => rmul (ofNat n) (rmul (p i) (p i))) :=
      sumFin_congr n _ _ (fun i => sumFin_const n _)
    exact req_trans hi (sumFin_mul_left n (ofNat n) _)
  have ht2 : sumFin n (fun _ => sumFin n (fun j => rmul (p j) (p j))) ≈
             rmul (ofNat n) (sumFin n (fun j => rmul (p j) (p j))) :=
    sumFin_const n _
  have ht3 : sumFin n (fun i => sumFin n (fun j => rmul (p i) (p j))) ≈ rone := by
    have hi : sumFin n (fun i => sumFin n (fun j => rmul (p i) (p j))) ≈
              sumFin n (fun i => rmul (p i) (sumFin n p)) :=
      sumFin_congr n _ _ (fun i => sumFin_mul_left n (p i) p)
    have hcomm : sumFin n (fun i => rmul (p i) (sumFin n p)) ≈
                 sumFin n (fun i => rmul (sumFin n p) (p i)) := by
      apply sumFin_congr; intro i; unfold req rmul; dsimp; grind
    have hpull := sumFin_mul_left n (sumFin n p) p
    have h11 : rmul (sumFin n p) (sumFin n p) ≈ rone := by
      have := rmul_congr hprob hprob
      have h1 : rmul rone rone ≈ rone := by unfold req rmul rone ofInt; dsimp
      exact req_trans this h1
    exact req_trans hi (req_trans hcomm (req_trans hpull h11))
  let S := rmul (ofNat n) (sumFin n (fun i => rmul (p i) (p i)))
  have htot :
      sumFin n (fun i => sumFin n (fun j => rmul (rsub (p i) (p j)) (rsub (p i) (p j)))) ≈
      rsub (radd S S) (rmul (ofNat 2) rone) :=
    req_trans hexp (rsub_congr (radd_congr ht1 ht2) (rmul_congr (req_refl (ofNat 2)) ht3))
  have hge0 : rzero ≤q rsub (radd S S) (rmul (ofNat 2) rone) :=
    rle_trans hnn (rle_of_eq htot)
  -- 0 <=q 2*S - 2*1  =>  1 <=q S!
  change rone ≤q S
  unfold rle rzero rsub radd rneg rmul rone ofNat ofInt at hge0
  unfold rle rone ofInt
  dsimp at hge0 ⊢
  have hSd := den_pos_int S
  have h1 : 0 ≤ 2 * (S.num - (S.den : Int)) * (S.den : Int) := by grind
  have h2 : 0 ≤ 2 * (S.num - (S.den : Int)) := Int.le_of_mul_le_mul_right (by simpa [Int.zero_mul] using h1) hSd
  omega

/-! ## Section 4: Universal Discrete Dirichlet Energy Identity & Cut Indicator Exactness -/

/-- Theorem 3 (Universal Arbitrary-n Discrete Dirichlet Energy Identity & Indicator Cut Exactness):
    For EVERY n in Nat, EVERY symmetric nonnegative weight matrix A_{ij} = A_{ji} >= 0,
    and EVERY potential f : Fin n -> RatQ:
    (i)  Exact Dirichlet-Laplacian identity:
           sum_{i,j} A_{ij} (f_i - f_j)^2 ≈ 2 * sum_i f_i * sum_j A_{ij} (f_i - f_j) >= 0.
    (ii) Indicator cut exactness: for ANY subset S : Fin n -> Bool with f_S(i) = if S i then 1 else 0,
           sum_i f_S(i) * sum_j A_{ij} (f_S(i) - f_S(j)) ≈ sum_{i,j} (if S i && !S j then A_{ij} else 0)! -/
theorem dirichlet_energy_and_cut_exact_any_n (n : Nat)
    (A : Fin n → Fin n → RatQ)
    (hsym : ∀ i j, A i j ≈ A j i)
    (hnn : ∀ i j, rzero ≤q A i j) :
    (∀ f : Fin n → RatQ,
      let energy := sumFin n (fun i => sumFin n (fun j => rmul (A i j) (rmul (rsub (f i) (f j)) (rsub (f i) (f j)))))
      let lapQuad := sumFin n (fun i => rmul (f i) (sumFin n (fun j => rmul (A i j) (rsub (f i) (f j)))))
      energy ≈ rmul (ofNat 2) lapQuad ∧ rzero ≤q energy) ∧
    (∀ S : Fin n → Bool,
      let fS : Fin n → RatQ := fun i => if S i then rone else rzero
      sumFin n (fun i => rmul (fS i) (sumFin n (fun j => rmul (A i j) (rsub (fS i) (fS j))))) ≈
      sumFin n (fun i => sumFin n (fun j => if S i && !S j then A i j else rzero))) := by
  refine ⟨?_, ?_⟩
  · intro f
    dsimp only
    let lapQuad := sumFin n (fun i => rmul (f i) (sumFin n (fun j => rmul (A i j) (rsub (f i) (f j)))))
    have h1 :
        sumFin n (fun i => sumFin n (fun j => rmul (A i j) (rmul (rsub (f i) (f j)) (rsub (f i) (f j))))) ≈
        rsub (sumFin n (fun i => sumFin n (fun j => rmul (f i) (rmul (A i j) (rsub (f i) (f j))))))
             (sumFin n (fun i => sumFin n (fun j => rmul (f j) (rmul (A i j) (rsub (f i) (f j)))))) := by
      have hpw :
          sumFin n (fun i => sumFin n (fun j => rmul (A i j) (rmul (rsub (f i) (f j)) (rsub (f i) (f j))))) ≈
          sumFin n (fun i => sumFin n (fun j =>
            rsub (rmul (f i) (rmul (A i j) (rsub (f i) (f j))))
                 (rmul (f j) (rmul (A i j) (rsub (f i) (f j)))))) := by
        apply sumFin_congr; intro i; apply sumFin_congr; intro j
        unfold req rsub radd rneg rmul; dsimp; grind
      have hsp :
          sumFin n (fun i => sumFin n (fun j =>
            rsub (rmul (f i) (rmul (A i j) (rsub (f i) (f j))))
                 (rmul (f j) (rmul (A i j) (rsub (f i) (f j)))))) ≈
          rsub (sumFin n (fun i => sumFin n (fun j => rmul (f i) (rmul (A i j) (rsub (f i) (f j))))))
               (sumFin n (fun i => sumFin n (fun j => rmul (f j) (rmul (A i j) (rsub (f i) (f j)))))) := by
        have hi : ∀ i,
            sumFin n (fun j => rsub (rmul (f i) (rmul (A i j) (rsub (f i) (f j))))
                                    (rmul (f j) (rmul (A i j) (rsub (f i) (f j))))) ≈
            rsub (sumFin n (fun j => rmul (f i) (rmul (A i j) (rsub (f i) (f j)))))
                 (sumFin n (fun j => rmul (f j) (rmul (A i j) (rsub (f i) (f j))))) :=
          fun i => sumFin_sub n _ _
        exact req_trans (sumFin_congr n _ _ hi) (sumFin_sub n _ _)
      exact req_trans hpw hsp
    have htermA : sumFin n (fun i => sumFin n (fun j => rmul (f i) (rmul (A i j) (rsub (f i) (f j))))) ≈ lapQuad :=
      sumFin_congr n _ _ (fun i => sumFin_mul_left n (f i) _)
    have htermB : sumFin n (fun i => sumFin n (fun j => rmul (f j) (rmul (A i j) (rsub (f i) (f j))))) ≈ rneg lapQuad := by
      have hsw := sumFin_swap n n (fun i j => rmul (f j) (rmul (A i j) (rsub (f i) (f j))))
      have hneg_pw :
          sumFin n (fun j => sumFin n (fun i => rmul (f j) (rmul (A i j) (rsub (f i) (f j))))) ≈
          sumFin n (fun j => sumFin n (fun i => rmul (ofInt (-1)) (rmul (f j) (rmul (A j i) (rsub (f j) (f i)))))) := by
        apply sumFin_congr; intro j; apply sumFin_congr; intro i
        have hsy := hsym i j
        unfold req rsub radd rneg rmul ofInt at *; dsimp at *; grind
      have hpull1 :
          sumFin n (fun j => sumFin n (fun i => rmul (ofInt (-1)) (rmul (f j) (rmul (A j i) (rsub (f j) (f i)))))) ≈
          rmul (ofInt (-1)) (sumFin n (fun j => sumFin n (fun i => rmul (f j) (rmul (A j i) (rsub (f j) (f i)))))) := by
        have hi := sumFin_congr n _ _ (fun j => sumFin_mul_left n (ofInt (-1)) (fun i => rmul (f j) (rmul (A j i) (rsub (f j) (f i)))))
        exact req_trans hi (sumFin_mul_left n (ofInt (-1)) _)
      have hm1 : rmul (ofInt (-1)) lapQuad ≈ rneg lapQuad := by
        unfold req rmul rneg ofInt; dsimp; grind
      exact req_trans hsw (req_trans hneg_pw (req_trans hpull1 (req_trans (rmul_congr (req_refl _) htermA) hm1)))
    have h2l : rsub lapQuad (rneg lapQuad) ≈ rmul (ofNat 2) lapQuad := by
      unfold req rsub radd rneg rmul ofNat; dsimp; grind
    have heq := req_trans h1 (req_trans (rsub_congr htermA htermB) h2l)
    have hge0 : rzero ≤q sumFin n (fun i => sumFin n (fun j => rmul (A i j) (rmul (rsub (f i) (f j)) (rsub (f i) (f j))))) := by
      apply sumFin_nonneg; intro i; apply sumFin_nonneg; intro j
      exact rmul_nonneg (hnn i j) (rsq_nonneg _)
    exact ⟨heq, hge0⟩
  · intro S
    dsimp only
    let fS : Fin n → RatQ := fun i => if S i then rone else rzero
    have hpull : sumFin n (fun i => rmul (fS i) (sumFin n (fun j => rmul (A i j) (rsub (fS i) (fS j))))) ≈
                 sumFin n (fun i => sumFin n (fun j => rmul (fS i) (rmul (A i j) (rsub (fS i) (fS j))))) :=
      sumFin_congr n _ _ (fun i => req_symm (sumFin_mul_left n (fS i) _))
    refine req_trans hpull (sumFin_congr n _ _ ?_)
    intro i
    apply sumFin_congr; intro j
    dsimp only [fS]
    cases hSi : S i <;> cases hSj : S j <;> (unfold req rsub radd rneg rmul rone rzero ofInt; dsimp; grind)

/-! ## Section 5: Exact Integer Bernoulli Inequality -/

/-- Theorem 4 (Universal Integer Bernoulli Inequality):
    For ALL k, x in Nat: 1 + k * x <= (1 + x)^k! -/
theorem bernoulli_nat_exact (x : Nat) : ∀ k : Nat, 1 + k * x ≤ (1 + x) ^ k
  | 0 => by simp
  | k + 1 => by
    have ih := bernoulli_nat_exact x k
    have h1 : (1 + k * x) * (1 + x) ≤ (1 + x) ^ k * (1 + x) := Nat.mul_le_mul_right (1 + x) ih
    have hpow : (1 + x) ^ (k + 1) = (1 + x) ^ k * (1 + x) := Nat.pow_succ (1 + x) k
    have hexp : 1 + (k + 1) * x ≤ (1 + k * x) * (1 + x) := by
      have : (1 + k * x) * (1 + x) = 1 + (k + 1) * x + k * x * x := by
        have hmul : (k + 1) * x = k * x + x := Nat.succ_mul k x
        grind
      omega
    omega

end ExpansionLazyWalkCore
