/-!
# Matrix-Level Exact-Q Linear Programming Trichotomy, Complete Staircase Circuit-Imbalance
# Classification (`kappa(H_n(M)) = M^(n-1)`), Pivoted `LDL^T` Convex QP / Monotone LCP,
# and General Multi-Value Mean-Payoff Game Infinite-Play Soundness

Standalone, Mathlib-free Lean 4.36.0 formalization for `ARR-2026-297ZKYBZJ79WXA18` v2.
Zero `sorry`, zero `native_decide`, zero custom axioms.

Upgrades v1's scalar/Z-list kernel into a genuine matrix-level exact-Q formalization:
1. Exact rational field arithmetic `Q` (`num : Int`, `den : Int`, `0 < den`), `Vec n := Fin n -> Q`,
   `Mat m n := Fin m -> Fin n -> Q`, and full matrix-transpose associativity `(A^T y) · x = y · (A x)`.
2. Matrix-level LP weak duality, strong duality, strict complementarity disjoint support partition,
   unconditional trichotomy mutual exclusivity (Opt vs Ray, Feas vs Farkas), and diagonal price-rescaling.
3. Exact Staircase LP unique strict optimality + COMPLETE classification of ALL support-minimal circuits
   in `ker(H_n(M))` (`H_n(M) = [L_n(M) | I_n]`) + exact circuit imbalance `kappa(H_n(M)) = M^(n-1)`
   for every `n >= 2`, `M >= 1`.
4. Matrix-level pivoted `LDL^T` PSD soundness (`Q = P^T L D L^T P, D >= 0 -> v^T Q v >= 0`),
   exact-Q convex QP KKT global optimality, and TRUE matrix-level monotone LCP (`M, q`, `d^T M d >= 0`)
   global optimality & variational inequality.
5. General multi-value deterministic turn-based Mean-Payoff Games with vertex-dependent value vector
   `nu : Fin V -> Q`, proving finite-state value stabilization (`countAbove <= V`), infinite-play `liminf >= nu(v_0)`
   and `limsup <= nu(v_0)` bounds, and global saddle-value uniqueness `nu_1 = nu_2`.
-/

namespace CertifiedOptimizationV2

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

private theorem diteT {P : Prop} [Decidable P] {α : Type _} {a : P → α} {b : ¬P → α} (h : P) :
    (if hp : P then a hp else b hp) = a h := by
  split
  · rfl
  · contradiction

private theorem diteF {P : Prop} [Decidable P] {α : Type _} {a : P → α} {b : ¬P → α} (h : ¬P) :
    (if hp : P then a hp else b hp) = b h := by
  split
  · contradiction
  · rfl

/-! ## Section 1: Exact Rational Field `Q` and Exact Vector/Matrix Algebra -/

structure Q where
  num : Int
  den : Int
  den_pos : 0 < den

namespace Q

def zero : Q := ⟨0, 1, by decide⟩
def one : Q := ⟨1, 1, by decide⟩
def ofInt (z : Int) : Q := ⟨z, 1, by decide⟩
def ofNat (n : Nat) : Q := ⟨(n : Int), 1, by decide⟩

def add (a b : Q) : Q :=
  ⟨a.num * b.den + b.num * a.den, a.den * b.den, Int.mul_pos a.den_pos b.den_pos⟩

def neg (a : Q) : Q := ⟨-a.num, a.den, a.den_pos⟩

def sub (a b : Q) : Q := add a (neg b)

def mul (a b : Q) : Q :=
  ⟨a.num * b.num, a.den * b.den, Int.mul_pos a.den_pos b.den_pos⟩

def abs (a : Q) : Q :=
  ⟨if 0 ≤ a.num then a.num else -a.num, a.den, a.den_pos⟩

def inv (a : Q) (hpos : 0 < a.num) : Q := ⟨a.den, a.num, hpos⟩

def eqv (a b : Q) : Prop := a.num * b.den = b.num * a.den
def le (a b : Q) : Prop := a.num * b.den ≤ b.num * a.den
def lt (a b : Q) : Prop := a.num * b.den < b.num * a.den

infix:50 " ≈ " => eqv
infixl:65 " +q " => add
infixl:65 " -q " => sub
infixl:70 " *q " => mul
infix:50 " ≤q " => le
infix:50 " <q " => lt

theorem eqv_refl (a : Q) : a ≈ a := rfl

theorem eqv_symm {a b : Q} (h : a ≈ b) : b ≈ a := h.symm

theorem eqv_trans {a b c : Q} (hab : a ≈ b) (hbc : b ≈ c) : a ≈ c := by
  unfold eqv at *
  have h1 : (a.num * c.den) * b.den = (c.num * a.den) * b.den := by
    have : a.num * b.den * c.den = b.num * a.den * c.den := congrArg (· * c.den) hab
    have : b.num * c.den * a.den = c.num * b.den * a.den := congrArg (· * a.den) hbc
    grind
  have hb : b.den ≠ 0 := by have := b.den_pos; omega
  exact Int.eq_of_mul_eq_mul_right hb h1

theorem le_refl (a : Q) : a ≤q a := Int.le_refl _

theorem le_trans {a b c : Q} (hab : a ≤q b) (hbc : b ≤q c) : a ≤q c := by
  unfold le at *
  have hb : 0 < b.den := b.den_pos
  have hc : 0 < c.den := c.den_pos
  have ha : 0 < a.den := a.den_pos
  have h1 : a.num * b.den * c.den ≤ b.num * a.den * c.den := Int.mul_le_mul_of_nonneg_right hab (by omega)
  have h2 : b.num * c.den * a.den ≤ c.num * b.den * a.den := Int.mul_le_mul_of_nonneg_right hbc (by omega)
  have h3 : (a.num * c.den) * b.den ≤ (c.num * a.den) * b.den := by grind
  exact Int.le_of_mul_le_mul_right h3 hb

theorem le_of_eqv {a b : Q} (h : a ≈ b) : a ≤q b := by unfold eqv le at *; omega

theorem le_of_lt {a b : Q} (h : a <q b) : a ≤q b := by unfold lt le at *; omega

theorem eqv_of_le_le {a b : Q} (h1 : a ≤q b) (h2 : b ≤q a) : a ≈ b := by
  unfold eqv le at *; omega

theorem not_lt_of_le {a b : Q} (h : b ≤q a) (hlt : a <q b) : False := by
  unfold le lt at *; omega

theorem lt_of_le_of_lt {a b c : Q} (h1 : a ≤q b) (h2 : b <q c) : a <q c := by
  unfold le lt at *
  have ha : 0 < a.den := a.den_pos
  have hb : 0 < b.den := b.den_pos
  have hc : 0 < c.den := c.den_pos
  have m1 : a.num * b.den * c.den ≤ b.num * a.den * c.den := Int.mul_le_mul_of_nonneg_right h1 (by omega)
  have m2 : b.num * c.den * a.den < c.num * b.den * a.den := Int.mul_lt_mul_of_pos_right h2 ha
  have m3 : (a.num * c.den) * b.den < (c.num * a.den) * b.den := by grind
  exact Int.lt_of_mul_lt_mul_right m3 (by omega)

theorem lt_of_lt_of_le {a b c : Q} (h1 : a <q b) (h2 : b ≤q c) : a <q c := by
  unfold le lt at *
  have ha : 0 < a.den := a.den_pos
  have hb : 0 < b.den := b.den_pos
  have hc : 0 < c.den := c.den_pos
  have m1 : a.num * b.den * c.den < b.num * a.den * c.den := Int.mul_lt_mul_of_pos_right h1 hc
  have m2 : b.num * c.den * a.den ≤ c.num * b.den * a.den := Int.mul_le_mul_of_nonneg_right h2 (by omega)
  have m3 : (a.num * c.den) * b.den < (c.num * a.den) * b.den := by grind
  exact Int.lt_of_mul_lt_mul_right m3 (by omega)

theorem eqv_zero_iff (a : Q) : (a ≈ zero) ↔ a.num = 0 := by
  unfold eqv zero; dsimp only; omega

theorem nonneg_iff (a : Q) : (zero ≤q a) ↔ 0 ≤ a.num := by
  unfold le zero; dsimp only; omega

theorem pos_iff (a : Q) : (zero <q a) ↔ 0 < a.num := by
  unfold lt zero; dsimp only; omega

theorem add_comm (a b : Q) : a +q b ≈ b +q a := by
  unfold eqv add; dsimp only; grind

theorem add_assoc (a b c : Q) : (a +q b) +q c ≈ a +q (b +q c) := by
  unfold eqv add; dsimp only; grind

theorem add_zero (a : Q) : a +q zero ≈ a := by
  unfold eqv add zero; dsimp only; grind

theorem zero_add (a : Q) : zero +q a ≈ a := by
  unfold eqv add zero; dsimp only; grind

theorem add_neg_self (a : Q) : a +q neg a ≈ zero := by
  unfold eqv add neg zero; dsimp only; grind

theorem mul_comm (a b : Q) : a *q b ≈ b *q a := by
  unfold eqv mul; dsimp only; grind

theorem mul_assoc (a b c : Q) : (a *q b) *q c ≈ a *q (b *q c) := by
  unfold eqv mul; dsimp only; grind

theorem mul_one (a : Q) : a *q one ≈ a := by
  unfold eqv mul one; dsimp only; grind

theorem one_mul (a : Q) : one *q a ≈ a := by
  unfold eqv mul one; dsimp only; grind

theorem mul_zero (a : Q) : a *q zero ≈ zero := by
  unfold eqv mul zero; dsimp only; grind

theorem zero_mul (a : Q) : zero *q a ≈ zero := by
  unfold eqv mul zero; dsimp only; grind

theorem mul_add (a b c : Q) : a *q (b +q c) ≈ (a *q b) +q (a *q c) := by
  unfold eqv mul add; dsimp only; grind

theorem add_mul (a b c : Q) : (a +q b) *q c ≈ (a *q c) +q (b *q c) := by
  unfold eqv mul add; dsimp only; grind

theorem add_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈ a2) (hb : b1 ≈ b2) : a1 +q b1 ≈ a2 +q b2 := by
  unfold eqv add at *; dsimp only
  have h1 : a1.num * b1.den * (a2.den * b2.den) = a2.num * b2.den * (a1.den * b1.den) := by grind
  have h2 : b1.num * a1.den * (a2.den * b2.den) = b2.num * a2.den * (a1.den * b1.den) := by grind
  grind

theorem sub_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈ a2) (hb : b1 ≈ b2) : a1 -q b1 ≈ a2 -q b2 := by
  unfold sub neg eqv add at *; dsimp only
  have h1 : a1.num * b1.den * (a2.den * b2.den) = a2.num * b2.den * (a1.den * b1.den) := by grind
  have h2 : b1.num * a1.den * (a2.den * b2.den) = b2.num * a2.den * (a1.den * b1.den) := by grind
  grind

theorem mul_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈ a2) (hb : b1 ≈ b2) : a1 *q b1 ≈ a2 *q b2 := by
  unfold eqv mul at *; dsimp only; grind

theorem add_le_add {a1 a2 b1 b2 : Q} (ha : a1 ≤q a2) (hb : b1 ≤q b2) : a1 +q b1 ≤q a2 +q b2 := by
  unfold le add at *; dsimp only
  have ha1 := a1.den_pos; have ha2 := a2.den_pos; have hb1 := b1.den_pos; have hb2 := b2.den_pos
  have m1 : a1.num * a2.den * (b1.den * b2.den) ≤ a2.num * a1.den * (b1.den * b2.den) :=
    Int.mul_le_mul_of_nonneg_right ha (Int.mul_nonneg (by omega) (by omega))
  have m2 : b1.num * b2.den * (a1.den * a2.den) ≤ b2.num * b1.den * (a1.den * a2.den) :=
    Int.mul_le_mul_of_nonneg_right hb (Int.mul_nonneg (by omega) (by omega))
  grind

theorem sub_nonneg_iff (a b : Q) : (zero ≤q (b -q a)) ↔ a ≤q b := by
  unfold le sub add neg zero; dsimp only; grind

theorem mul_nonneg {a b : Q} (ha : zero ≤q a) (hb : zero ≤q b) : zero ≤q (a *q b) := by
  unfold le mul zero at *; dsimp only at *
  have ha' : 0 ≤ a.num := by omega
  have hb' : 0 ≤ b.num := by omega
  have hm := Int.mul_nonneg ha' hb'
  omega

theorem mul_pos {a b : Q} (ha : zero <q a) (hb : zero <q b) : zero <q (a *q b) := by
  unfold lt mul zero at *; dsimp only at *
  have ha' : 0 < a.num := by omega
  have hb' : 0 < b.num := by omega
  have hm := Int.mul_pos ha' hb'
  omega

theorem sq_nonneg (a : Q) : zero ≤q (a *q a) := by
  unfold le mul zero; dsimp only
  by_cases h : 0 ≤ a.num
  · have := Int.mul_nonneg h h; omega
  · have h' : 0 ≤ -a.num := by omega
    have := Int.mul_nonneg h' h'
    have heq : (-a.num) * (-a.num) = a.num * a.num := by grind
    omega

theorem mul_le_mul_of_nonneg_left {c a b : Q} (hc : zero ≤q c) (hab : a ≤q b) :
    c *q a ≤q c *q b := by
  unfold le mul zero at *; dsimp only at *
  have hc' : 0 ≤ c.num := by omega
  have hd : 0 ≤ c.den := by have := c.den_pos; omega
  have hm := Int.mul_le_mul_of_nonneg_left hab (Int.mul_nonneg hc' hd)
  grind

theorem le_of_eqv_left {a b c : Q} (hab : a ≈ b) (hbc : b ≤q c) : a ≤q c :=
  le_trans (le_of_eqv hab) hbc

theorem le_of_eqv_right {a b c : Q} (hab : a ≤q b) (hbc : b ≈ c) : a ≤q c :=
  le_trans hab (le_of_eqv hbc)

theorem eqv_mul_inv (a : Q) (hp : 0 < a.num) : a *q inv a hp ≈ one := by
  unfold eqv mul inv one; dsimp only; grind

theorem half_eq_div2 (a : Q) :
    (⟨1, 2, by decide⟩ : Q) *q (a +q a) ≈ a := by
  unfold eqv mul add; dsimp only; grind

end Q

open Q

/-! ### Exact Vector and Matrix Algebra over `Q` -/

abbrev Vec (n : Nat) := Fin n → Q
abbrev Mat (m n : Nat) := Fin m → Fin n → Q

/-- Exact recursive sum `∑_{i=0}^{n-1} f(i)` over `Q`. -/
def sumFin : (n : Nat) → (Fin n → Q) → Q
  | 0, _ => Q.zero
  | n + 1, f => sumFin n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) +q f ⟨n, Nat.lt_succ_self n⟩

def dot {n : Nat} (u v : Vec n) : Q := sumFin n (fun i => u i *q v i)

def vecAdd {n : Nat} (u v : Vec n) : Vec n := fun i => u i +q v i
def vecSub {n : Nat} (u v : Vec n) : Vec n := fun i => u i -q v i
def vecScale {n : Nat} (c : Q) (u : Vec n) : Vec n := fun i => c *q u i
def vecLe {n : Nat} (u v : Vec n) : Prop := ∀ i : Fin n, u i ≤q v i
def vecNonneg {n : Nat} (u : Vec n) : Prop := ∀ i : Fin n, Q.zero ≤q u i
def vecEqv {n : Nat} (u v : Vec n) : Prop := ∀ i : Fin n, u i ≈ v i

def matVec {m n : Nat} (A : Mat m n) (x : Vec n) : Vec m :=
  fun i => dot (A i) x

def matT {m n : Nat} (A : Mat m n) : Mat n m :=
  fun j i => A i j

def quadForm {n : Nat} (M : Mat n n) (x : Vec n) : Q :=
  dot x (matVec M x)

theorem sumFin_congr {n : Nat} {f g : Fin n → Q} (h : ∀ i, f i ≈ g i) :
    sumFin n f ≈ sumFin n g := by
  induction n with
  | zero => exact Q.eqv_refl _
  | succ k ih =>
    unfold sumFin
    exact Q.add_congr (ih (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (h ⟨k, Nat.lt_succ_self k⟩)

theorem sumFin_zero (n : Nat) : sumFin n (fun _ => Q.zero) ≈ Q.zero := by
  induction n with
  | zero => exact Q.eqv_refl _
  | succ k ih =>
    unfold sumFin
    exact Q.eqv_trans (Q.add_congr ih (Q.eqv_refl _)) (Q.add_zero _)

theorem sumFin_add {n : Nat} (f g : Fin n → Q) :
    sumFin n (fun i => f i +q g i) ≈ sumFin n f +q sumFin n g := by
  induction n with
  | zero => exact (Q.add_zero _).symm
  | succ k ih =>
    unfold sumFin
    have h1 := Q.add_congr (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                               (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                           (Q.eqv_refl (f ⟨k, Nat.lt_succ_self k⟩ +q g ⟨k, Nat.lt_succ_self k⟩))
    have hre : ∀ a b c d : Q, (a +q b) +q (c +q d) ≈ (a +q c) +q (b +q d) := by
      intro a b c d; unfold Q.eqv Q.add; dsimp only; grind
    exact Q.eqv_trans h1 (hre _ _ _ _)

theorem sumFin_sub {n : Nat} (f g : Fin n → Q) :
    sumFin n (fun i => f i -q g i) ≈ sumFin n f -q sumFin n g := by
  induction n with
  | zero => unfold sumFin Q.sub Q.add Q.neg Q.eqv Q.zero; dsimp only; rfl
  | succ k ih =>
    unfold sumFin
    have h1 := Q.add_congr (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                               (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                           (Q.eqv_refl (f ⟨k, Nat.lt_succ_self k⟩ -q g ⟨k, Nat.lt_succ_self k⟩))
    have hre : ∀ a b c d : Q, (a -q b) +q (c -q d) ≈ (a +q c) -q (b +q d) := by
      intro a b c d; unfold Q.eqv Q.sub Q.add Q.neg; dsimp only; grind
    exact Q.eqv_trans h1 (hre _ _ _ _)

theorem sumFin_mul_left {n : Nat} (c : Q) (f : Fin n → Q) :
    c *q sumFin n f ≈ sumFin n (fun i => c *q f i) := by
  induction n with
  | zero => exact Q.mul_zero c
  | succ k ih =>
    unfold sumFin
    exact Q.eqv_trans (Q.mul_add _ _ _)
      (Q.add_congr (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (Q.eqv_refl _))

theorem sumFin_mul_right {n : Nat} (f : Fin n → Q) (c : Q) :
    sumFin n f *q c ≈ sumFin n (fun i => f i *q c) := by
  induction n with
  | zero => exact Q.zero_mul c
  | succ k ih =>
    unfold sumFin
    exact Q.eqv_trans (Q.add_mul _ _ _)
      (Q.add_congr (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (Q.eqv_refl _))

theorem sumFin_swap {m n : Nat} (f : Fin m → Fin n → Q) :
    sumFin m (fun i => sumFin n (fun j => f i j)) ≈
    sumFin n (fun j => sumFin m (fun i => f i j)) := by
  induction m with
  | zero =>
    change Q.zero ≈ sumFin n (fun _ => Q.zero)
    exact (sumFin_zero n).symm
  | succ k ih =>
    change (sumFin k (fun i => sumFin n (fun j => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ j)) +q
            sumFin n (fun j => f ⟨k, Nat.lt_succ_self k⟩ j)) ≈
           sumFin n (fun j => sumFin k (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ j) +q f ⟨k, Nat.lt_succ_self k⟩ j)
    have h1 := Q.add_congr (ih (fun i j => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ j))
                           (Q.eqv_refl (sumFin n (fun j => f ⟨k, Nat.lt_succ_self k⟩ j)))
    exact Q.eqv_trans h1 (sumFin_add (fun j => sumFin k (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ j))
                                     (fun j => f ⟨k, Nat.lt_succ_self k⟩ j)).symm

theorem sumFin_nonneg {n : Nat} {f : Fin n → Q} (h : ∀ i, Q.zero ≤q f i) :
    Q.zero ≤q sumFin n f := by
  induction n with
  | zero => exact Q.le_refl _
  | succ k ih =>
    unfold sumFin
    have h1 := ih (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    have h2 := h ⟨k, Nat.lt_succ_self k⟩
    exact Q.le_of_eqv_left (Q.add_zero Q.zero).symm (Q.add_le_add h1 h2)

theorem sumFin_le_sumFin {n : Nat} {f g : Fin n → Q} (h : ∀ i, f i ≤q g i) :
    sumFin n f ≤q sumFin n g := by
  induction n with
  | zero => exact Q.le_refl _
  | succ k ih =>
    unfold sumFin
    exact Q.add_le_add (ih (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (h ⟨k, Nat.lt_succ_self k⟩)

theorem sumFin_eq_zero_of_nonneg {n : Nat} {f : Fin n → Q}
    (hnn : ∀ i, Q.zero ≤q f i) (hsum : sumFin n f ≈ Q.zero) : ∀ i, f i ≈ Q.zero := by
  induction n with
  | zero => intro i; exact False.elim (Nat.not_lt_zero i.val i.isLt)
  | succ k ih =>
    unfold sumFin at hsum
    let s := sumFin k (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    let t := f ⟨k, Nat.lt_succ_self k⟩
    have hs : Q.zero ≤q s := sumFin_nonneg (fun i => hnn ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    have ht : Q.zero ≤q t := hnn ⟨k, Nat.lt_succ_self k⟩
    have hsum' : s +q t ≈ Q.zero := hsum
    have hst : s ≈ Q.zero ∧ t ≈ Q.zero := by
      simp only [Q.le, Q.eqv, Q.add, Q.zero] at hs ht hsum'
      have hsd := s.den_pos; have htd := t.den_pos
      have hs0 : 0 ≤ s.num := by omega
      have ht0 : 0 ≤ t.num := by omega
      have h1 : 0 ≤ s.num * t.den := Int.mul_nonneg hs0 (by omega)
      have h2 : 0 ≤ t.num * s.den := Int.mul_nonneg ht0 (by omega)
      have hzero : s.num * t.den + t.num * s.den = 0 := by omega
      have hs_mul : s.num * t.den = 0 := by omega
      have ht_mul : t.num * s.den = 0 := by omega
      have hs_eq : s.num = 0 := by
        rcases Int.mul_eq_zero.mp hs_mul with h | h
        · exact h
        · omega
      have ht_eq : t.num = 0 := by
        rcases Int.mul_eq_zero.mp ht_mul with h | h
        · exact h
        · omega
      exact ⟨by simp only [Q.eqv, Q.zero]; omega, by simp only [Q.eqv, Q.zero]; omega⟩
    intro i
    by_cases hi : i.val < k
    · have := ih (fun j => hnn ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩) hst.1 ⟨i.val, hi⟩
      exact this
    · have hval : i.val = k := by have := i.isLt; omega
      have heq : i = ⟨k, Nat.lt_succ_self k⟩ := Fin.ext hval
      rw [heq]; exact hst.2

theorem dot_comm {n : Nat} (u v : Vec n) : dot u v ≈ dot v u :=
  sumFin_congr (fun i => Q.mul_comm (u i) (v i))

theorem dot_congr {n : Nat} {u1 u2 v1 v2 : Vec n}
    (hu : vecEqv u1 u2) (hv : vecEqv v1 v2) : dot u1 v1 ≈ dot u2 v2 :=
  sumFin_congr (fun i => Q.mul_congr (hu i) (hv i))

theorem dot_add_right {n : Nat} (u v w : Vec n) :
    dot u (vecAdd v w) ≈ dot u v +q dot u w :=
  Q.eqv_trans (sumFin_congr (fun i => Q.mul_add (u i) (v i) (w i))) (sumFin_add _ _)

theorem dot_sub_right {n : Nat} (u v w : Vec n) :
    dot u (vecSub v w) ≈ dot u v -q dot u w := by
  unfold dot vecSub
  have h1 : sumFin n (fun i => u i *q (v i -q w i)) ≈ sumFin n (fun i => u i *q v i -q u i *q w i) :=
    sumFin_congr (fun i => by unfold Q.eqv Q.mul Q.sub Q.add Q.neg; dsimp only; grind)
  exact Q.eqv_trans h1 (sumFin_sub _ _)

theorem dot_sub_left {n : Nat} (u v w : Vec n) :
    dot (vecSub u v) w ≈ dot u w -q dot v w :=
  Q.eqv_trans (dot_comm _ _) (Q.eqv_trans (dot_sub_right _ _ _)
    (Q.sub_congr (dot_comm _ _) (dot_comm _ _)))

theorem dot_nonneg {n : Nat} {u v : Vec n} (hu : vecNonneg u) (hv : vecNonneg v) :
    Q.zero ≤q dot u v :=
  sumFin_nonneg (fun i => Q.mul_nonneg (hu i) (hv i))

/-! ## Section 2: Matrix-Transpose Associativity and Matrix-Level LP Trichotomy -/

/-- Theorem 1 (Matrix-Transpose Bilinear Associativity over `Q`):
    For all `m, n`, `A : Mat m n`, `x : Vec n`, `y : Vec m`, `(A^T y) · x = y · (A x)`. -/
theorem mat_transpose_dot_assoc {m n : Nat} (A : Mat m n) (x : Vec n) (y : Vec m) :
    dot (matVec (matT A) y) x ≈ dot y (matVec A x) := by
  unfold dot matVec matT
  have h1 : sumFin n (fun j => sumFin m (fun i => A i j *q y i) *q x j) ≈
      sumFin n (fun j => sumFin m (fun i => (A i j *q y i) *q x j)) :=
    sumFin_congr (fun j => sumFin_mul_right _ (x j))
  have h2 := sumFin_swap (fun (j : Fin n) (i : Fin m) => (A i j *q y i) *q x j)
  have h3 : sumFin m (fun i => sumFin n (fun j => (A i j *q y i) *q x j)) ≈
      sumFin m (fun i => sumFin n (fun j => y i *q (A i j *q x j))) :=
    sumFin_congr (fun i => sumFin_congr (fun j => by unfold Q.eqv Q.mul; dsimp only; grind))
  have h4 : sumFin m (fun i => y i *q sumFin n (fun j => A i j *q x j)) ≈
      sumFin m (fun i => sumFin n (fun j => y i *q (A i j *q x j))) :=
    sumFin_congr (fun i => sumFin_mul_left (y i) _)
  exact Q.eqv_trans h1 (Q.eqv_trans h2 (Q.eqv_trans h3 h4.symm))

/-- Theorem 2 (Matrix-Level Exact-Q LP Weak Duality):
    If `A x <= b`, `y >= 0`, and `A^T y = c`, then `c · x <= b · y`. -/
theorem lp_weak_duality {m n : Nat} (A : Mat m n) (b : Vec m) (c : Vec n)
    (x : Vec n) (y : Vec m)
    (hprimal : vecLe (matVec A x) b) (hy : vecNonneg y) (hdual : vecEqv (matVec (matT A) y) c) :
    dot c x ≤q dot b y := by
  have hs : vecNonneg (vecSub b (matVec A x)) := fun i => (Q.sub_nonneg_iff _ _).mpr (hprimal i)
  have hnn : Q.zero ≤q dot y (vecSub b (matVec A x)) := dot_nonneg hy hs
  have hdiff : dot y (vecSub b (matVec A x)) ≈ dot b y -q dot c x := by
    have h1 := dot_sub_right y b (matVec A x)
    have h2 := dot_comm y b
    have h3 := Q.eqv_trans (mat_transpose_dot_assoc A x y).symm (dot_congr hdual (fun _ => Q.eqv_refl _))
    exact Q.eqv_trans h1 (Q.sub_congr h2 h3)
  exact (Q.sub_nonneg_iff _ _).mp (Q.le_of_eqv_right hnn hdiff)

/-- Theorem 3 (Matrix-Level Exact-Q LP Strong Optimality):
    Any primal-dual feasible `(x*, y*)` with `(b - A x*) · y* = 0` is globally optimal over `Q`. -/
theorem lp_strong_duality_opt {m n : Nat} (A : Mat m n) (b : Vec m) (c : Vec n)
    (xs : Vec n) (ys : Vec m)
    (_hps : vecLe (matVec A xs) b) (hys : vecNonneg ys)
    (hds : vecEqv (matVec (matT A) ys) c)
    (hcs : dot (vecSub b (matVec A xs)) ys ≈ Q.zero)
    (x : Vec n) (hpx : vecLe (matVec A x) b) :
    dot c x ≤q dot c xs := by
  have hweak := lp_weak_duality A b c x ys hpx hys hds
  have heq : dot b ys ≈ dot c xs := by
    have h1 : dot b ys -q dot c xs ≈ Q.zero := by
      have ha := dot_sub_left b (matVec A xs) ys
      have hb : dot (matVec A xs) ys ≈ dot c xs :=
        Q.eqv_trans (dot_comm _ _)
          (Q.eqv_trans (mat_transpose_dot_assoc A xs ys).symm
            (dot_congr hds (fun _ => Q.eqv_refl _)))
      exact Q.eqv_trans (Q.sub_congr (Q.eqv_refl _) hb.symm) (Q.eqv_trans ha.symm hcs)
    simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.zero] at h1 ⊢; grind
  exact Q.le_of_eqv_right hweak heq

/-- Theorem 4 (Exact Strict-Complementarity Disjoint Partition):
    If `s* >= 0`, `y* >= 0`, `s* · y* = 0`, and `s*_i + y*_i > 0` for every `i`, then
    every coordinate satisfies `(s*_i > 0 ∧ y*_i = 0) ∨ (s*_i = 0 ∧ y*_i > 0)` exclusively. -/
theorem lp_strict_complementarity_partition {m : Nat} (s y : Vec m)
    (hs : vecNonneg s) (hy : vecNonneg y)
    (hcs : dot s y ≈ Q.zero) (hstrict : ∀ i, Q.zero <q (s i +q y i)) :
    ∀ i : Fin m, (Q.zero <q s i ∧ y i ≈ Q.zero) ∨ (s i ≈ Q.zero ∧ Q.zero <q y i) := by
  have hprod_zero := sumFin_eq_zero_of_nonneg (fun i => Q.mul_nonneg (hs i) (hy i)) hcs
  intro i
  have hsi := (Q.nonneg_iff (s i)).mp (hs i)
  have hyi := (Q.nonneg_iff (y i)).mp (hy i)
  have hpi := (Q.eqv_zero_iff (s i *q y i)).mp (hprod_zero i)
  have hsum := (Q.pos_iff (s i +q y i)).mp (hstrict i)
  simp only [Q.mul] at hpi
  simp only [Q.add] at hsum
  have hsd := (s i).den_pos; have hyd := (y i).den_pos
  rcases Int.mul_eq_zero.mp hpi with hs0 | hy0
  · refine Or.inr ⟨(Q.eqv_zero_iff _).mpr hs0, (Q.pos_iff _).mpr ?_⟩
    rw [hs0] at hsum
    have : (0 : Int) < (y i).num * (s i).den := by omega
    by_cases hypos : 0 < (y i).num
    · exact hypos
    · have : (y i).num * (s i).den ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
      omega
  · refine Or.inl ⟨(Q.pos_iff _).mpr ?_, (Q.eqv_zero_iff _).mpr hy0⟩
    rw [hy0] at hsum
    have : (0 : Int) < (s i).num * (y i).den := by omega
    by_cases hspos : 0 < (s i).num
    · exact hspos
    · have : (s i).num * (y i).den ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
      omega

/-- Theorem 5 (Matrix-Level Trichotomy Exclusivity I: Dual Feasibility vs Improving Ray):
    If `y >= 0`, `A^T y = c`, and `A r <= 0`, then `c · r <= 0` (no improving ray `c · r > 0`). -/
theorem lp_trichotomy_excl_opt_ray {m n : Nat} (A : Mat m n) (c r : Vec n) (y : Vec m)
    (hy : vecNonneg y) (hdual : vecEqv (matVec (matT A) y) c)
    (hray : vecLe (matVec A r) (fun _ => Q.zero))
    (himp : Q.zero <q dot c r) : False := by
  have hle := lp_weak_duality A (fun _ => Q.zero) c r y hray hy hdual
  have hzero : dot (fun _ : Fin m => Q.zero) y ≈ Q.zero :=
    Q.eqv_trans (sumFin_congr (fun i => Q.zero_mul (y i))) (sumFin_zero m)
  exact Q.not_lt_of_le (Q.le_of_eqv_right hle hzero) himp

/-- Theorem 6 (Matrix-Level Trichotomy Exclusivity II: Primal Feasibility vs Farkas Witness):
    If `A x <= b`, `y >= 0`, and `A^T y = 0`, then `b · y >= 0` (no Farkas witness `b · y < 0`). -/
theorem lp_trichotomy_excl_feas_farkas {m n : Nat} (A : Mat m n) (b : Vec m) (x : Vec n) (y : Vec m)
    (hprimal : vecLe (matVec A x) b) (hy : vecNonneg y)
    (hnull : vecEqv (matVec (matT A) y) (fun _ => Q.zero))
    (hfarkas : dot b y <q Q.zero) : False := by
  have hle := lp_weak_duality A b (fun _ => Q.zero) x y hprimal hy hnull
  have hzero : dot (fun _ : Fin n => Q.zero) x ≈ Q.zero :=
    Q.eqv_trans (sumFin_congr (fun i => Q.zero_mul (x i))) (sumFin_zero n)
  exact Q.not_lt_of_le (Q.le_of_eqv_left hzero.symm hle) hfarkas

/-- Theorem 7 (Exact Diagonal Price-Rescaling Orthogonality Invariance over `Q`):
    For any positive scaling `d_i > 0`, `⟨D u, D^{-1} v⟩ = ⟨u, v⟩` identically over `Q`. -/
theorem diagonal_price_rescaling_invariance {m : Nat} (d u v : Vec m)
    (hd : ∀ i, 0 < (d i).num) :
    dot (fun i => d i *q u i) (fun i => Q.inv (d i) (hd i) *q v i) ≈ dot u v := by
  apply sumFin_congr
  intro i
  have h1 : (d i *q u i) *q (Q.inv (d i) (hd i) *q v i) ≈
      (d i *q Q.inv (d i) (hd i)) *q (u i *q v i) := by
    unfold Q.eqv Q.mul Q.inv; dsimp only; grind
  exact Q.eqv_trans h1 (Q.eqv_trans (Q.mul_congr (Q.eqv_mul_inv (d i) (hd i)) (Q.eqv_refl _)) (Q.one_mul _))

/-! ## Section 3: Exact Staircase LP Optimality & Complete Circuit Classification (`kappa(H_n(M)) = M^(n-1)`) -/

/-- Exact integer power `M^k` lifted into `Q`. -/
def qPow (M : Nat) (k : Nat) : Q := Q.ofNat (M ^ k)

private theorem qPow_zero (M : Nat) : qPow M 0 ≈ Q.one := by
  unfold qPow Q.ofNat Q.one Q.eqv; dsimp only; simp

private theorem qPow_succ (M k : Nat) : qPow M (k + 1) ≈ Q.ofNat M *q qPow M k := by
  unfold qPow Q.ofNat Q.mul Q.eqv; dsimp only
  have h : ((M ^ (k + 1) : Nat) : Int) = (M : Int) * ((M ^ k : Nat) : Int) := by
    rw [Nat.pow_succ, Nat.mul_comm]; rfl
  rw [h]; grind

private theorem qPow_pos {M : Nat} (hM : 1 ≤ M) (k : Nat) : Q.zero <q qPow M k := by
  unfold qPow Q.ofNat Q.lt Q.zero; dsimp only
  have h1 : 1 ≤ M ^ k := by
    induction k with
    | zero => exact Nat.le_refl 1
    | succ j ih =>
      rw [Nat.pow_succ]
      have hm := Nat.mul_le_mul ih hM
      omega
  omega

private theorem qPow_mono {M : Nat} (hM : 1 ≤ M) {a b : Nat} (hab : a ≤ b) :
    qPow M a ≤q qPow M b := by
  unfold qPow Q.ofNat Q.le; dsimp only
  have hpow : M ^ a ≤ M ^ b := by
    have hd : b = a + (b - a) := by omega
    rw [hd, Nat.pow_add]
    have h1 : 1 ≤ M ^ (b - a) := by
      have haux : ∀ t : Nat, 1 ≤ M ^ t := by
        intro t
        induction t with
        | zero => exact Nat.le_refl 1
        | succ j ih =>
          rw [Nat.pow_succ]
          have hm := Nat.mul_le_mul ih hM
          omega
      exact haux (b - a)
    have hm := Nat.mul_le_mul_left (M ^ a) h1
    omega
  omega

private theorem qAbs_nonneg (a : Q) : Q.zero ≤q Q.abs a := by
  unfold Q.abs Q.le Q.zero; dsimp only
  split <;> omega

private theorem qAbs_pos_of_ne_zero {a : Q} (h : ¬ (a ≈ Q.zero)) : Q.zero <q Q.abs a := by
  unfold Q.abs Q.lt Q.zero Q.eqv at *; dsimp only at *
  split <;> omega

private theorem qAbs_neg (a : Q) : Q.abs (Q.neg a) ≈ Q.abs a := by
  unfold Q.abs Q.neg Q.eqv; dsimp only
  split <;> split <;> grind

private theorem qAbs_mul_nonneg {c : Q} (hc : Q.zero ≤q c) (a : Q) :
    Q.abs (c *q a) ≈ c *q Q.abs a := by
  unfold Q.abs Q.mul Q.le Q.zero Q.eqv at *; dsimp only at *
  have hc0 : 0 ≤ c.num := by omega
  split
  · split
    · rfl
    · have : c.num * a.num ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hc0 (by omega)
      have hz : c.num * a.num = 0 := by omega
      grind
  · split
    · have : 0 ≤ c.num * a.num := Int.mul_nonneg hc0 (by omega)
      omega
    · grind

private theorem q_ne_zero_mul {a b : Q} (ha : ¬ (a ≈ Q.zero)) (hb : ¬ (b ≈ Q.zero)) :
    ¬ (a *q b ≈ Q.zero) := by
  unfold Q.eqv Q.mul Q.zero at *; dsimp only at *
  intro h
  rcases Int.mul_eq_zero.mp (by omega : a.num * b.num = 0) with h1 | h2
  · exact ha (by omega)
  · exact hb (by omega)

/-- Theorem 8 (Exact Staircase LP Unique Strictly Complementary Optimum for all `n >= 2, M >= 2`):
    For `x_0 <= 1` and `x_j <= M * x_{j-1}` (`1 <= j < n`), `x*_j = M^j` attains the unique
    global maximum `x_{n-1} <= M^(n-1)`, paired with strictly complementary dual `y*_j = M^(n-1-j)`. -/
theorem staircase_lp_unique_strict_opt (n M : Nat) (hn : 2 ≤ n) (hM : 2 ≤ M) :
    (∀ x : Vec n, x ⟨0, by omega⟩ ≤q Q.one →
      (∀ (j : Nat) (hj : j + 1 < n), x ⟨j + 1, hj⟩ ≤q Q.ofNat M *q x ⟨j, by omega⟩) →
      (∀ j : Fin n, x j ≤q qPow M j.val) ∧
      (x ⟨n - 1, by omega⟩ ≈ qPow M (n - 1) → ∀ j : Fin n, x j ≈ qPow M j.val)) ∧
    (∀ j : Fin n,
      (if h : j.val + 1 < n then
        qPow M (n - 1 - j.val) -q Q.ofNat M *q qPow M (n - 1 - (j.val + 1)) ≈ Q.zero
       else
        qPow M (n - 1 - j.val) ≈ Q.one)) := by
  constructor
  · intro x hx0 hstep
    have hle : ∀ (k : Nat) (hk : k < n), x ⟨k, hk⟩ ≤q qPow M k := by
      intro k
      induction k with
      | zero =>
        intro hk
        exact Q.le_of_eqv_right hx0 (qPow_zero M).symm
      | succ k' ih =>
        intro hk
        have h1 := hstep k' hk
        have hMnn : Q.zero ≤q Q.ofNat M := by simp only [Q.ofNat, Q.le, Q.zero]; omega
        have h2 := Q.mul_le_mul_of_nonneg_left hMnn (ih (by omega))
        exact Q.le_of_eqv_right (Q.le_trans h1 h2) (qPow_succ M k').symm
    refine ⟨fun j => hle j.val j.isLt, fun hopt => ?_⟩
    -- Backward uniqueness: if x_{k+1} ≈ M^{k+1}, then M * x_k >= x_{k+1} ≈ M * M^k => x_k ≈ M^k!
    have hback : ∀ (d : Nat) (hd : d < n), x ⟨n - 1 - d, by omega⟩ ≈ qPow M (n - 1 - d) := by
      intro d
      induction d with
      | zero => intro _; simpa using hopt
      | succ d' ih =>
        intro hd
        have hprev : x ⟨n - 1 - d', by omega⟩ ≈ qPow M (n - 1 - d') := ih (by omega)
        have hidx : (n - 1 - (d' + 1)) + 1 = n - 1 - d' := by omega
        have hst : x ⟨n - 1 - d', by omega⟩ ≤q Q.ofNat M *q x ⟨n - 1 - (d' + 1), by omega⟩ := by
          have := hstep (n - 1 - (d' + 1)) (by omega)
          have hfin : (⟨n - 1 - (d' + 1) + 1, by omega⟩ : Fin n) = ⟨n - 1 - d', by omega⟩ := Fin.ext hidx
          rw [hfin] at this
          exact this
        have hpow_eq : qPow M (n - 1 - d') ≈ Q.ofNat M *q qPow M (n - 1 - (d' + 1)) := by
          rw [← hidx]; exact qPow_succ M (n - 1 - (d' + 1))
        have hmul_le : Q.ofNat M *q qPow M (n - 1 - (d' + 1)) ≤q Q.ofNat M *q x ⟨n - 1 - (d' + 1), by omega⟩ :=
          Q.le_of_eqv_left (Q.eqv_trans hpow_eq.symm hprev.symm) hst
        have hge : qPow M (n - 1 - (d' + 1)) ≤q x ⟨n - 1 - (d' + 1), by omega⟩ := by
          simp only [Q.ofNat, Q.le, Q.mul] at hmul_le ⊢
          have hMpos : (0 : Int) < (M : Int) := by omega
          simp only [Int.one_mul, Int.mul_assoc] at hmul_le
          exact Int.le_of_mul_le_mul_left hmul_le hMpos
        exact Q.eqv_of_le_le (hle (n - 1 - (d' + 1)) (by omega)) hge
    intro j
    have hjlt : j.val < n := j.isLt
    have hd : n - 1 - j.val < n := by omega
    have hfin : (⟨n - 1 - (n - 1 - j.val), by omega⟩ : Fin n) = j := Fin.ext (by show n - 1 - (n - 1 - j.val) = j.val; omega)
    have hres := hback (n - 1 - j.val) hd
    rw [hfin] at hres
    have heq : n - 1 - (n - 1 - j.val) = j.val := by omega
    rw [heq] at hres
    exact hres
  · intro j
    by_cases hj : j.val + 1 < n
    · rw [diteT hj]
      have hidx : n - 1 - j.val = (n - 1 - (j.val + 1)) + 1 := by omega
      have hp := qPow_succ M (n - 1 - (j.val + 1))
      rw [← hidx] at hp
      simp only [Q.sub, Q.add, Q.neg, Q.eqv, Q.zero] at hp ⊢; grind
    · rw [diteF hj]
      have h0 : n - 1 - j.val = 0 := by have := j.isLt; omega
      rw [h0]; exact qPow_zero M

/-- Kernel predicate for the standard-form `n × 2n` staircase matrix `H_n(M) = [L_n(M) | I_n]`:
    `u_0 + v_0 = 0`, and `u_j - M * u_{j-1} + v_j = 0` for `1 <= j < n`. -/
def InStaircaseKer (n M : Nat) (u v : Vec n) : Prop :=
  ∀ j : Fin n,
    if h : j.val = 0 then
      u j +q v j ≈ Q.zero
    else
      (u j -q (Q.ofNat M *q u ⟨j.val - 1, by omega⟩)) +q v j ≈ Q.zero

/-- Support-minimal nonzero kernel vector (elementary vector / circuit) of `H_n(M)`. -/
def IsStaircaseCircuit (n M : Nat) (u v : Vec n) : Prop :=
  InStaircaseKer n M u v ∧
  (∃ j : Fin n, ¬ (u j ≈ Q.zero) ∨ ¬ (v j ≈ Q.zero)) ∧
  (∀ u' v' : Vec n, InStaircaseKer n M u' v' →
    (∀ j : Fin n, (u j ≈ Q.zero → u' j ≈ Q.zero) ∧ (v j ≈ Q.zero → v' j ≈ Q.zero)) →
    (∃ j : Fin n, ¬ (u' j ≈ Q.zero) ∨ ¬ (v' j ≈ Q.zero)) →
    (∀ j : Fin n, (u' j ≈ Q.zero → u j ≈ Q.zero) ∧ (v' j ≈ Q.zero → v j ≈ Q.zero)))

/-- Canonical block circuit supported on `[p, q]` with scale `c`. -/
def blockU (n M p q : Nat) (c : Q) : Vec n :=
  fun j => if p ≤ j.val ∧ j.val ≤ q then c *q qPow M (j.val - p) else Q.zero

def blockV (n M p q : Nat) (c : Q) : Vec n :=
  fun j =>
    if j.val = p then Q.neg c
    else if j.val = q + 1 then c *q qPow M (q + 1 - p)
    else Q.zero

private theorem block_in_ker (n M p q : Nat) (hpq : p ≤ q) (_hqn : q < n) (c : Q) :
    InStaircaseKer n M (blockU n M p q c) (blockV n M p q c) := by
  intro j
  by_cases hj0 : j.val = 0
  · rw [diteT hj0]
    unfold blockU blockV
    by_cases hp0 : p = 0
    · have h1 : p ≤ j.val ∧ j.val ≤ q := by omega
      have h2 : j.val = p := by omega
      rw [iteT h1, iteT h2]
      have h0 : j.val - p = 0 := by omega
      rw [h0]
      exact Q.eqv_trans (Q.add_congr (Q.eqv_trans (Q.mul_congr (Q.eqv_refl c) (qPow_zero M)) (Q.mul_one c)) (Q.eqv_refl _))
        (Q.add_neg_self c)
    · have h1 : ¬ (p ≤ j.val ∧ j.val ≤ q) := by omega
      have h2 : ¬ (j.val = p) := by omega
      have h3 : ¬ (j.val = q + 1) := by omega
      rw [iteF h1, iteF h2, iteF h3]
      exact Q.add_zero Q.zero
  · rw [diteF hj0]
    unfold blockU blockV
    by_cases hlt : j.val < p
    · have h1 : ¬ (p ≤ j.val ∧ j.val ≤ q) := by omega
      have h2 : ¬ (p ≤ j.val - 1 ∧ j.val - 1 ≤ q) := by omega
      have h3 : ¬ (j.val = p) := by omega
      have h4 : ¬ (j.val = q + 1) := by omega
      rw [iteF h1, iteF h2, iteF h3, iteF h4]
      simp only [Q.sub, Q.add, Q.neg, Q.mul, Q.eqv, Q.zero]; rfl
    · by_cases heqp : j.val = p
      · have h1 : p ≤ j.val ∧ j.val ≤ q := by omega
        have h2 : ¬ (p ≤ j.val - 1 ∧ j.val - 1 ≤ q) := by omega
        rw [iteT h1, iteF h2, iteT heqp]
        have h0 : j.val - p = 0 := by omega
        rw [h0]
        simp only [qPow, Q.ofNat, Q.sub, Q.add, Q.neg, Q.mul, Q.eqv, Q.zero]; grind
      · by_cases hmid : j.val ≤ q
        · have h1 : p ≤ j.val ∧ j.val ≤ q := by omega
          have h2 : p ≤ j.val - 1 ∧ j.val - 1 ≤ q := by omega
          have h3 : ¬ (j.val = p) := by omega
          have h4 : ¬ (j.val = q + 1) := by omega
          rw [iteT h1, iteT h2, iteF h3, iteF h4]
          have hidx : j.val - p = (j.val - 1 - p) + 1 := by omega
          have hp := qPow_succ M (j.val - 1 - p)
          rw [← hidx] at hp
          have hmul : c *q qPow M (j.val - p) ≈ Q.ofNat M *q (c *q qPow M (j.val - 1 - p)) := by
            have h1' := Q.mul_congr (Q.eqv_refl c) hp
            have h2' : c *q (Q.ofNat M *q qPow M (j.val - 1 - p)) ≈
                Q.ofNat M *q (c *q qPow M (j.val - 1 - p)) := by
              simp only [Q.eqv, Q.mul]; grind
            exact Q.eqv_trans h1' h2'
          simp only [Q.sub, Q.add, Q.neg, Q.eqv, Q.zero] at hmul ⊢; grind
        · by_cases hq1 : j.val = q + 1
          · have h1 : ¬ (p ≤ j.val ∧ j.val ≤ q) := by omega
            have h2 : p ≤ j.val - 1 ∧ j.val - 1 ≤ q := by omega
            have h3 : ¬ (j.val = p) := by omega
            rw [iteF h1, iteT h2, iteF h3, iteT hq1]
            have hidx : q + 1 - p = (j.val - 1 - p) + 1 := by omega
            have hp := qPow_succ M (j.val - 1 - p)
            rw [← hidx] at hp
            have hmul : c *q qPow M (q + 1 - p) ≈ Q.ofNat M *q (c *q qPow M (j.val - 1 - p)) := by
              have h1' := Q.mul_congr (Q.eqv_refl c) hp
              have h2' : c *q (Q.ofNat M *q qPow M (j.val - 1 - p)) ≈
                  Q.ofNat M *q (c *q qPow M (j.val - 1 - p)) := by
                simp only [Q.eqv, Q.mul]; grind
              exact Q.eqv_trans h1' h2'
            simp only [Q.sub, Q.add, Q.neg, Q.eqv, Q.zero] at hmul ⊢; grind
          · have h1 : ¬ (p ≤ j.val ∧ j.val ≤ q) := by omega
            have h2 : ¬ (p ≤ j.val - 1 ∧ j.val - 1 ≤ q) := by omega
            have h3 : ¬ (j.val = p) := by omega
            have h4 : ¬ (j.val = q + 1) := by omega
            rw [iteF h1, iteF h2, iteF h3, iteF h4]
            simp only [Q.sub, Q.add, Q.neg, Q.mul, Q.eqv, Q.zero]; rfl

/-- Helper: find the smallest index `< n` where `P` holds (given existence). -/
private theorem exists_min_fin {n : Nat} {P : Fin n → Prop} [DecidablePred P]
    (hex : ∃ j : Fin n, P j) :
    ∃ p : Fin n, P p ∧ ∀ j : Fin n, j.val < p.val → ¬ P j := by
  have haux : ∀ k : Nat, k ≤ n → (∃ j : Fin n, j.val < k ∧ P j) →
      ∃ p : Fin n, P p ∧ ∀ j : Fin n, j.val < p.val → ¬ P j := by
    intro k
    induction k with
    | zero => intro _ ⟨j, hj, _⟩; omega
    | succ k' ih =>
      intro hk ⟨j, hj, hPj⟩
      by_cases hless : ∃ j' : Fin n, j'.val < k' ∧ P j'
      · exact ih (by omega) hless
      · refine ⟨⟨k', by omega⟩, ?_, ?_⟩
        · have heq : j = ⟨k', by omega⟩ := by
            apply Fin.ext
            show j.val = k'
            by_cases hlt : j.val < k'
            · exact False.elim (hless ⟨j, hlt, hPj⟩)
            · omega
          rw [← heq]; exact hPj
        · intro j' hj' hPj'
          exact hless ⟨j', hj', hPj'⟩
  rcases hex with ⟨j, hPj⟩
  exact haux n (Nat.le_refl n) ⟨j, j.isLt, hPj⟩

/-- Helper: given `P p`, find the maximal `q >= p` such that `P` holds on the entire block `[p, q]`. -/
private theorem exists_max_block {n : Nat} {P : Fin n → Prop} [DecidablePred P]
    (p : Fin n) (hPp : P p) :
    ∃ q : Fin n, p.val ≤ q.val ∧
      (∀ j : Fin n, p.val ≤ j.val → j.val ≤ q.val → P j) ∧
      (∀ hq1 : q.val + 1 < n, ¬ P ⟨q.val + 1, hq1⟩) := by
  have haux : ∀ d : Nat, p.val + d < n →
      (∀ j : Fin n, p.val ≤ j.val → j.val ≤ p.val + d → P j) →
      ∃ q : Fin n, p.val + d ≤ q.val ∧
        (∀ j : Fin n, p.val ≤ j.val → j.val ≤ q.val → P j) ∧
        (∀ hq1 : q.val + 1 < n, ¬ P ⟨q.val + 1, hq1⟩) := by
    intro d
    -- Strong downward induction on remaining room `r = n - 1 - (p + d)`
    have hrem : ∀ r d : Nat, n - 1 - (p.val + d) = r → p.val + d < n →
        (∀ j : Fin n, p.val ≤ j.val → j.val ≤ p.val + d → P j) →
        ∃ q : Fin n, p.val + d ≤ q.val ∧
          (∀ j : Fin n, p.val ≤ j.val → j.val ≤ q.val → P j) ∧
          (∀ hq1 : q.val + 1 < n, ¬ P ⟨q.val + 1, hq1⟩) := by
      intro r
      induction r with
      | zero =>
        intro d hr hd hall
        refine ⟨⟨p.val + d, hd⟩, Nat.le_refl _, hall, fun hq1 => by exfalso; have hq1' : p.val + d + 1 < n := hq1; omega⟩
      | succ r' ih =>
        intro d hr hd hall
        have hnext_lt : p.val + d + 1 < n := by omega
        by_cases hnext : P ⟨p.val + d + 1, hnext_lt⟩
        · have hall' : ∀ j : Fin n, p.val ≤ j.val → j.val ≤ p.val + (d + 1) → P j := by
            intro j hj1 hj2
            by_cases hle : j.val ≤ p.val + d
            · exact hall j hj1 hle
            · have heq : j = ⟨p.val + d + 1, hnext_lt⟩ := Fin.ext (by show j.val = p.val + d + 1; omega)
              rw [heq]; exact hnext
          rcases ih (d + 1) (by omega) (by omega) hall' with ⟨q, hq1, hq2, hq3⟩
          exact ⟨q, by omega, hq2, hq3⟩
        · refine ⟨⟨p.val + d, hd⟩, Nat.le_refl _, hall, fun hq1 => ?_⟩
          exact hnext
    exact fun hd hall => hrem (n - 1 - (p.val + d)) d rfl hd hall
  rcases haux 0 (by have := p.isLt; omega) (fun j hj1 hj2 => by
    have heq : j = p := Fin.ext (by omega)
    rw [heq]; exact hPp) with ⟨q, hq1, hq2, hq3⟩
  exact ⟨q, by omega, hq2, hq3⟩

private instance (a b : Q) : Decidable (a ≈ b) :=
  inferInstanceAs (Decidable (a.num * b.den = b.num * a.den))

/-- Theorem 9 (Complete Classification of ALL Circuits of the Staircase Matrix `H_n(M)`):
    For every `n >= 2`, `M >= 1`, and EVERY circuit `(u, v)` of `H_n(M) = [L_n(M) | I_n]`,
    there exist unique endpoints `0 <= p <= q < n` and nonzero `c = u_p` such that
    `(u, v) ≈ (blockU n M p q c, blockV n M p q c)`. -/
theorem staircase_circuit_complete_classification (n M : Nat) (hM : 1 ≤ M)
    (u v : Vec n) (hcirc : IsStaircaseCircuit n M u v) :
    ∃ (p q : Fin n), p.val ≤ q.val ∧ ¬ (u p ≈ Q.zero) ∧
      vecEqv u (blockU n M p.val q.val (u p)) ∧
      vecEqv v (blockV n M p.val q.val (u p)) := by
  rcases hcirc with ⟨hker, hnz, hmin⟩
  -- Step 1: u cannot be identically zero (else hker forces v = 0)
  have hu_nz : ∃ j : Fin n, ¬ (u j ≈ Q.zero) := by
    by_cases h : ∃ j : Fin n, ¬ (u j ≈ Q.zero)
    · exact h
    · exfalso
      have hu0 : ∀ j : Fin n, u j ≈ Q.zero := by
        intro j
        by_cases h' : u j ≈ Q.zero
        · exact h'
        · exact False.elim (h ⟨j, h'⟩)
      rcases hnz with ⟨j, hj | hj⟩
      · exact hj (hu0 j)
      · have hkj := hker j
        by_cases hj0 : j.val = 0
        · rw [diteT hj0] at hkj
          have hu := hu0 j
          simp only [Q.eqv, Q.add, Q.zero] at hu hkj
          have h1 : (u j).num = 0 := by omega
          rw [h1] at hkj
          have hd : (u j).den ≠ 0 := by have := (u j).den_pos; omega
          have h2 : (v j).num * (u j).den = 0 := by omega
          rcases Int.mul_eq_zero.mp h2 with hv0 | hu_d
          · exact hj (by simp only [Q.eqv, Q.zero]; omega)
          · exact hd hu_d
        · rw [diteF hj0] at hkj
          have hu1 := hu0 j
          have hu2 := hu0 ⟨j.val - 1, by omega⟩
          simp only [Q.eqv, Q.add, Q.sub, Q.neg, Q.mul, Q.ofNat, Q.zero] at hu1 hu2 hkj
          have h1 : (u j).num = 0 := by omega
          have h2 : (u ⟨j.val - 1, by omega⟩).num = 0 := by omega
          rw [h1, h2] at hkj
          have hd : (u j).den * (1 * (u ⟨j.val - 1, by omega⟩).den) ≠ 0 := by
            have h1' := (u j).den_pos; have h2' := (u ⟨j.val - 1, by omega⟩).den_pos
            have h3' := Int.mul_pos h1' h2'
            rw [Int.one_mul]; omega
          have h3 : (v j).num * ((u j).den * (1 * (u ⟨j.val - 1, by omega⟩).den)) = 0 := by
            simp only [Int.zero_mul, Int.mul_zero, Int.zero_add, Int.add_zero, Int.neg_zero] at hkj
            omega
          rcases Int.mul_eq_zero.mp h3 with hv0 | hden
          · exact hj (by simp only [Q.eqv, Q.zero]; omega)
          · exact hd hden
  -- Step 2: Pick minimal p with u_p != 0 and maximal contiguous block [p, q]
  rcases exists_min_fin (P := fun j : Fin n => ¬ (u j ≈ Q.zero)) hu_nz with ⟨p, hup, hp_min⟩
  rcases exists_max_block (P := fun j : Fin n => ¬ (u j ≈ Q.zero)) p hup with ⟨q, hpq, hblk, hq_end⟩
  let u' := blockU n M p.val q.val (u p)
  let v' := blockV n M p.val q.val (u p)
  have hker' : InStaircaseKer n M u' v' := block_in_ker n M p.val q.val hpq q.isLt (u p)
  -- Step 3: Show supp(u', v') ⊆ supp(u, v)
  have hsupp : ∀ j : Fin n, (u j ≈ Q.zero → u' j ≈ Q.zero) ∧ (v j ≈ Q.zero → v' j ≈ Q.zero) := by
    intro j
    constructor
    · intro huj0
      dsimp only [u']; unfold blockU
      by_cases hmem : p.val ≤ j.val ∧ j.val ≤ q.val
      · exact False.elim (hblk j hmem.1 hmem.2 huj0)
      · rw [iteF hmem]; exact Q.eqv_refl _
    · intro hvj0
      dsimp only [v']; unfold blockV
      by_cases hjp : j.val = p.val
      · -- At j = p: u_p != 0 and (p = 0 or u_{p-1} = 0), so hker forces v_p = -u_p != 0!
        exfalso
        have hkj := hker j
        have heq_p : j = p := Fin.ext hjp
        rw [heq_p] at hkj hvj0
        by_cases hp0 : p.val = 0
        · rw [diteT hp0] at hkj
          have hv0 : (v p).num = 0 := (Q.eqv_zero_iff _).mp hvj0
          unfold Q.eqv Q.add Q.zero at hkj; dsimp only at hkj
          rw [hv0] at hkj
          have h1 : (u p).num * (v p).den = 0 := by omega
          rcases Int.mul_eq_zero.mp h1 with hu0 | hvd
          · exact hup ((Q.eqv_zero_iff _).mpr hu0)
          · have := (v p).den_pos; omega
        · rw [diteF hp0] at hkj
          have hprev0 : u ⟨p.val - 1, by have := p.isLt; omega⟩ ≈ Q.zero := by
            by_cases h : u ⟨p.val - 1, by have := p.isLt; omega⟩ ≈ Q.zero
            · exact h
            · exact False.elim (hp_min ⟨p.val - 1, by have := p.isLt; omega⟩ (by show p.val - 1 < p.val; omega) h)
          have h1 : (u ⟨p.val - 1, by have := p.isLt; omega⟩).num = 0 := (Q.eqv_zero_iff _).mp hprev0
          have h2 : (v p).num = 0 := (Q.eqv_zero_iff _).mp hvj0
          simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.mul, Q.ofNat, Q.zero] at hkj
          rw [h1, h2] at hkj
          have hd : (1 * (u ⟨p.val - 1, by have := p.isLt; omega⟩).den) * (v p).den ≠ 0 := by
            have hp1 := Int.mul_pos (u ⟨p.val - 1, by have := p.isLt; omega⟩).den_pos (v p).den_pos
            rw [Int.one_mul]; omega
          have h3 : (u p).num * ((1 * (u ⟨p.val - 1, by have := p.isLt; omega⟩).den) * (v p).den) = 0 := by
            simp only [Int.zero_mul, Int.mul_zero, Int.add_zero, Int.neg_zero] at hkj
            grind
          rcases Int.mul_eq_zero.mp h3 with hu0 | hdn
          · exact hup ((Q.eqv_zero_iff _).mpr hu0)
          · exact hd hdn
      · by_cases hjq1 : j.val = q.val + 1
        · -- At j = q + 1: u_q != 0 and u_{q+1} = 0, so hker forces v_{q+1} = M * u_q != 0!
          exfalso
          have hkj := hker j
          rw [diteF (by omega : j.val ≠ 0)] at hkj
          have huj0 : u j ≈ Q.zero := by
            by_cases h : u j ≈ Q.zero
            · exact h
            · have hfin : j = ⟨q.val + 1, by have := j.isLt; omega⟩ := Fin.ext hjq1
              rw [hfin] at h
              exact False.elim (hq_end (by have := j.isLt; omega) h)
          have huq_nz : ¬ (u q ≈ Q.zero) := hblk q hpq (Nat.le_refl _)
          have hprev_eq : (⟨j.val - 1, by have := j.isLt; omega⟩ : Fin n) = q := Fin.ext (by show j.val - 1 = q.val; omega)
          rw [hprev_eq] at hkj
          have h1 : (u j).num = 0 := (Q.eqv_zero_iff _).mp huj0
          have h2 : (v j).num = 0 := (Q.eqv_zero_iff _).mp hvj0
          simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.mul, Q.ofNat, Q.zero] at hkj
          rw [h1, h2] at hkj
          have hd : ((M : Int) * (u j).den * (v j).den) ≠ 0 := by
            have hMpos : (0 : Int) < (M : Int) := by omega
            have := Int.mul_pos (Int.mul_pos hMpos (u j).den_pos) (v j).den_pos
            omega
          have h3 : (u q).num * ((M : Int) * (u j).den * (v j).den) = 0 := by grind
          rcases Int.mul_eq_zero.mp h3 with hu0 | hdn
          · exact huq_nz ((Q.eqv_zero_iff _).mpr hu0)
          · exact hd hdn
        · rw [iteF hjp, iteF hjq1]; exact Q.eqv_refl _
  have hnz' : ∃ j : Fin n, ¬ (u' j ≈ Q.zero) ∨ ¬ (v' j ≈ Q.zero) := by
    refine ⟨p, Or.inl ?_⟩
    dsimp only [u']; unfold blockU
    have hmem : p.val ≤ p.val ∧ p.val ≤ q.val := ⟨Nat.le_refl _, hpq⟩
    rw [iteT hmem]
    have h0 : p.val - p.val = 0 := by omega
    rw [h0]
    intro h
    exact hup (Q.eqv_trans (Q.eqv_trans (Q.mul_one (u p)).symm
      (Q.mul_congr (Q.eqv_refl _) (qPow_zero M).symm)) h)
  -- Step 4: By circuit minimality, supp(u, v) = supp(u', v')!
  have hsupp_eq := hmin u' v' hker' hsupp hnz'
  -- Step 5: Deduce u = u' inductively on [p, q] (and 0 outside), hence v = v'!
  have hu_eq_in : ∀ (d : Nat) (hd : p.val + d ≤ q.val),
      u ⟨p.val + d, by omega⟩ ≈ u p *q qPow M d := by
    intro d
    induction d with
    | zero =>
      intro _
      have hfin : (⟨p.val + 0, by have := p.isLt; omega⟩ : Fin n) = p := Fin.ext (by show p.val + 0 = p.val; omega)
      rw [hfin]
      exact Q.eqv_trans (Q.mul_one (u p)).symm (Q.mul_congr (Q.eqv_refl _) (qPow_zero M).symm)
    | succ d' ih =>
      intro hd
      have hqlt : q.val < n := q.isLt
      let idx : Fin n := ⟨p.val + d' + 1, by omega⟩
      have hv_idx0 : v idx ≈ Q.zero := by
        apply (hsupp_eq idx).2
        dsimp only [v', idx]; unfold blockV
        rw [iteF (by show p.val + d' + 1 ≠ p.val; omega), iteF (by show p.val + d' + 1 ≠ q.val + 1; omega)]
        exact Q.eqv_refl _
      have hkj := hker idx
      have hidx_nz : idx.val ≠ 0 := by show p.val + d' + 1 ≠ 0; omega
      rw [diteF hidx_nz] at hkj
      have hprev_fin : (⟨idx.val - 1, by show p.val + d' + 1 - 1 < n; omega⟩ : Fin n) = ⟨p.val + d', by omega⟩ :=
        Fin.ext (by show p.val + d' + 1 - 1 = p.val + d'; omega)
      rw [hprev_fin] at hkj
      have hu_step : u idx ≈ Q.ofNat M *q u ⟨p.val + d', by omega⟩ := by
        have hv0 : (v idx).num = 0 := (Q.eqv_zero_iff _).mp hv_idx0
        simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.zero] at hkj ⊢
        rw [hv0] at hkj
        have hd_pos : (0 : Int) < (v idx).den := (v idx).den_pos
        have h1 : ((u idx).num * (Q.ofNat M *q u ⟨p.val + d', by omega⟩).den +
            -(Q.ofNat M *q u ⟨p.val + d', by omega⟩).num * (u idx).den) * (v idx).den = 0 := by grind
        rcases Int.mul_eq_zero.mp h1 with hl | hr
        · grind
        · omega
      have hih := ih (by omega)
      have h1 := Q.eqv_trans hu_step (Q.mul_congr (Q.eqv_refl _) hih)
      have h2 : Q.ofNat M *q (u p *q qPow M d') ≈ u p *q qPow M (d' + 1) := by
        have ha : Q.ofNat M *q (u p *q qPow M d') ≈ u p *q (Q.ofNat M *q qPow M d') := by
          unfold Q.eqv Q.mul; dsimp only; grind
        exact Q.eqv_trans ha (Q.mul_congr (Q.eqv_refl _) (qPow_succ M d').symm)
      exact Q.eqv_trans h1 h2
  have hu_eq : vecEqv u u' := by
    intro j
    dsimp only [u']; unfold blockU
    by_cases hmem : p.val ≤ j.val ∧ j.val ≤ q.val
    · rw [iteT hmem]
      have hfin : (⟨p.val + (j.val - p.val), by have := j.isLt; omega⟩ : Fin n) = j :=
        Fin.ext (by show p.val + (j.val - p.val) = j.val; omega)
      have h := hu_eq_in (j.val - p.val) (by omega)
      rw [hfin] at h; exact h
    · rw [iteF hmem]
      apply (hsupp_eq j).1
      dsimp only [u']; unfold blockU
      rw [iteF hmem]; exact Q.eqv_refl _
  have hv_eq : vecEqv v v' := by
    intro j
    have hk1 := hker j
    have hk2 := hker' j
    by_cases hj0 : j.val = 0
    · rw [diteT hj0] at hk1 hk2
      have huj := hu_eq j
      have hsum : u j +q v j ≈ u' j +q v' j := Q.eqv_trans hk1 hk2.symm
      -- u j ≈ u' j and u j + v j ≈ u' j + v' j => v j ≈ v' j
      have h1 : (u j +q v j) -q u j ≈ (u' j +q v' j) -q u' j := Q.sub_congr hsum huj
      have h2 : ∀ a b : Q, (a +q b) -q a ≈ b := fun a b => by
        unfold Q.eqv Q.sub Q.add Q.neg; dsimp only; grind
      exact Q.eqv_trans (h2 (u j) (v j)).symm (Q.eqv_trans h1 (h2 (u' j) (v' j)))
    · rw [diteF hj0] at hk1 hk2
      have hdiff : u j -q Q.ofNat M *q u ⟨j.val - 1, by omega⟩ ≈
          u' j -q Q.ofNat M *q u' ⟨j.val - 1, by omega⟩ :=
        Q.sub_congr (hu_eq j) (Q.mul_congr (Q.eqv_refl _) (hu_eq ⟨j.val - 1, by omega⟩))
      have hsum := Q.eqv_trans hk1 hk2.symm
      have h1 := Q.sub_congr hsum hdiff
      have h2 : ∀ a b : Q, (a +q b) -q a ≈ b := fun a b => by
        unfold Q.eqv Q.sub Q.add Q.neg; dsimp only; grind
      exact Q.eqv_trans (h2 _ _).symm (Q.eqv_trans h1 (h2 _ _))
  exact ⟨p, q, hpq, hup, hu_eq, hv_eq⟩

/-- Theorem 9b (Converse: Every Canonical Interval Vector `[p, q]` Is a Genuine Circuit of `H_n(M)`):
    For every `n, M >= 1`, `0 <= p <= q < n`, and nonzero `c : Q`, `(blockU n M p q c, blockV n M p q c)`
    is a support-minimal circuit of `H_n(M)`. Combined with Theorem 9, this yields an exact IFF
    characterization of all `C(n+1, 2)` projective circuits of `H_n(M)`. -/
theorem staircase_block_is_circuit (n M p q : Nat) (hM : 1 ≤ M) (hpq : p ≤ q) (hqn : q < n)
    (c : Q) (hc : ¬ (c ≈ Q.zero)) :
    IsStaircaseCircuit n M (blockU n M p q c) (blockV n M p q c) := by
  refine ⟨block_in_ker n M p q hpq hqn c, ?_, ?_⟩
  · refine ⟨⟨p, by omega⟩, Or.inl ?_⟩
    unfold blockU
    have hmem : p ≤ p ∧ p ≤ q := ⟨Nat.le_refl _, hpq⟩
    rw [iteT hmem]
    have h0 : p - p = 0 := Nat.sub_self p
    rw [h0]
    intro h
    exact hc (Q.eqv_trans (Q.eqv_trans (Q.mul_one c).symm (Q.mul_congr (Q.eqv_refl c) (qPow_zero M).symm)) h)
  · intro u' v' hker' hsupp hnz'
    have hu'_out : ∀ j : Fin n, ¬ (p ≤ j.val ∧ j.val ≤ q) → u' j ≈ Q.zero := by
      intro j hout
      apply (hsupp j).1
      unfold blockU; rw [iteF hout]; exact Q.eqv_refl _
    have hv'_out : ∀ j : Fin n, j.val ≠ p → j.val ≠ q + 1 → v' j ≈ Q.zero := by
      intro j hjp hjq1
      apply (hsupp j).2
      unfold blockV; rw [iteF hjp, iteF hjq1]; exact Q.eqv_refl _
    have hu'_pow : ∀ (d : Nat) (hd : p + d ≤ q), u' ⟨p + d, by omega⟩ ≈ u' ⟨p, by omega⟩ *q qPow M d := by
      intro d
      induction d with
      | zero =>
        intro _
        have hfin : (⟨p + 0, by omega⟩ : Fin n) = ⟨p, by omega⟩ := Fin.ext (by show p + 0 = p; omega)
        rw [hfin]
        exact Q.eqv_trans (Q.mul_one _).symm (Q.mul_congr (Q.eqv_refl _) (qPow_zero M).symm)
      | succ d' ih =>
        intro hd
        let idx : Fin n := ⟨p + d' + 1, by omega⟩
        have hidx_nz : idx.val ≠ 0 := by show p + d' + 1 ≠ 0; omega
        have hv0_eqv : v' idx ≈ Q.zero :=
          hv'_out idx (by show p + d' + 1 ≠ p; omega) (by show p + d' + 1 ≠ q + 1; omega)
        have hkj := hker' idx
        rw [diteF hidx_nz] at hkj
        have hprev_eq : (⟨idx.val - 1, by show p + d' + 1 - 1 < n; omega⟩ : Fin n) = ⟨p + d', by omega⟩ :=
          Fin.ext (by show p + d' + 1 - 1 = p + d'; omega)
        rw [hprev_eq] at hkj
        have hstep : u' idx ≈ Q.ofNat M *q u' ⟨p + d', by omega⟩ := by
          have hv0 : (v' idx).num = 0 := (Q.eqv_zero_iff _).mp hv0_eqv
          simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.zero] at hkj ⊢
          rw [hv0] at hkj
          have hd_pos := (v' idx).den_pos
          have h1 : ((u' idx).num * (Q.ofNat M *q u' ⟨p + d', by omega⟩).den +
              -(Q.ofNat M *q u' ⟨p + d', by omega⟩).num * (u' idx).den) * (v' idx).den = 0 := by grind
          rcases Int.mul_eq_zero.mp h1 with hl | hr <;> grind
        have h1 := Q.eqv_trans hstep (Q.mul_congr (Q.eqv_refl _) (ih (by omega)))
        have h2 : Q.ofNat M *q (u' ⟨p, by omega⟩ *q qPow M d') ≈ u' ⟨p, by omega⟩ *q qPow M (d' + 1) := by
          have ha : Q.ofNat M *q (u' ⟨p, by omega⟩ *q qPow M d') ≈
              u' ⟨p, by omega⟩ *q (Q.ofNat M *q qPow M d') := by simp only [Q.eqv, Q.mul]; grind
          exact Q.eqv_trans ha (Q.mul_congr (Q.eqv_refl _) (qPow_succ M d').symm)
        exact Q.eqv_trans h1 h2
    have hv'_p : v' ⟨p, by omega⟩ ≈ Q.neg (u' ⟨p, by omega⟩) := by
      have hkp := hker' ⟨p, by omega⟩
      by_cases hp0 : p = 0
      · rw [diteT hp0] at hkp
        simp only [Q.eqv, Q.add, Q.neg, Q.zero] at hkp ⊢; grind
      · rw [diteF hp0] at hkp
        have hprev0 : u' ⟨p - 1, by omega⟩ ≈ Q.zero := hu'_out ⟨p - 1, by omega⟩ (by show ¬ (p ≤ p - 1 ∧ p - 1 ≤ q); omega)
        have h1 : (u' ⟨p - 1, by omega⟩).num = 0 := (Q.eqv_zero_iff _).mp hprev0
        simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.mul, Q.ofNat, Q.zero] at hkp ⊢
        rw [h1] at hkp
        have hden : (u' ⟨p - 1, by omega⟩).den ≠ 0 := by have := (u' ⟨p - 1, by omega⟩).den_pos; omega
        have hmul : ((v' ⟨p, by omega⟩).num * (u' ⟨p, by omega⟩).den +
            (u' ⟨p, by omega⟩).num * (v' ⟨p, by omega⟩).den) * (u' ⟨p - 1, by omega⟩).den = 0 := by
          simp only [Int.zero_mul, Int.mul_zero, Int.add_zero, Int.neg_zero] at hkp
          grind
        rcases Int.mul_eq_zero.mp hmul with hl | hr
        · grind
        · exact False.elim (hden hr)
    have hv'_q1 : ∀ hq1 : q + 1 < n, v' ⟨q + 1, hq1⟩ ≈ Q.ofNat M *q u' ⟨q, by omega⟩ := by
      intro hq1
      have hkq := hker' ⟨q + 1, hq1⟩
      rw [diteF (by show q + 1 ≠ 0; omega)] at hkq
      have hprev_eq : (⟨(q + 1) - 1, by omega⟩ : Fin n) = ⟨q, by omega⟩ := Fin.ext (by show q + 1 - 1 = q; omega)
      rw [hprev_eq] at hkq
      have huq1_0 : u' ⟨q + 1, hq1⟩ ≈ Q.zero := hu'_out ⟨q + 1, hq1⟩ (by show ¬ (p ≤ q + 1 ∧ q + 1 ≤ q); omega)
      have h1 : (u' ⟨q + 1, hq1⟩).num = 0 := (Q.eqv_zero_iff _).mp huq1_0
      simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.zero] at hkq ⊢
      rw [h1] at hkq
      have hden : (u' ⟨q + 1, hq1⟩).den ≠ 0 := by have := (u' ⟨q + 1, hq1⟩).den_pos; omega
      have hmul : ((v' ⟨q + 1, hq1⟩).num * (Q.ofNat M *q u' ⟨q, by omega⟩).den -
          (Q.ofNat M *q u' ⟨q, by omega⟩).num * (v' ⟨q + 1, hq1⟩).den) * (u' ⟨q + 1, hq1⟩).den = 0 := by
        simp only [Int.zero_mul, Int.zero_add] at hkq
        grind
      rcases Int.mul_eq_zero.mp hmul with hl | hr
      · grind
      · exact False.elim (hden hr)
    have hu'_p_nz : ¬ (u' ⟨p, by omega⟩ ≈ Q.zero) := by
      intro h0
      have hu_all0 : ∀ j : Fin n, u' j ≈ Q.zero := by
        intro j
        by_cases hmem : p ≤ j.val ∧ j.val ≤ q
        · have hfin : (⟨p + (j.val - p), by have := j.isLt; omega⟩ : Fin n) = j :=
            Fin.ext (by show p + (j.val - p) = j.val; omega)
          have hpow := hu'_pow (j.val - p) (by omega)
          rw [hfin] at hpow
          exact Q.eqv_trans hpow (Q.eqv_trans (Q.mul_congr h0 (Q.eqv_refl _)) (Q.zero_mul _))
        · exact hu'_out j hmem
      rcases hnz' with ⟨j, hj | hj⟩
      · exact hj (hu_all0 j)
      · by_cases hjp : j.val = p
        · have hfin : j = ⟨p, by omega⟩ := Fin.ext hjp
          rw [hfin] at hj
          have hv0' : v' ⟨p, by omega⟩ ≈ Q.zero := by
            have hp0' := hv'_p
            simp only [Q.eqv, Q.neg, Q.zero] at h0 hp0' ⊢
            have hu0 : (u' ⟨p, by omega⟩).num = 0 := by omega
            rw [hu0] at hp0'
            have hmul : (v' ⟨p, by omega⟩).num * (u' ⟨p, by omega⟩).den = 0 := by
              simp only [Int.neg_zero, Int.zero_mul] at hp0'; exact hp0'
            rcases Int.mul_eq_zero.mp hmul with hv0 | hd0
            · omega
            · have := (u' ⟨p, by omega⟩).den_pos; omega
          exact hj hv0'
        · by_cases hjq1 : j.val = q + 1
          · have hq1 : q + 1 < n := by have := j.isLt; omega
            have hfin : j = ⟨q + 1, hq1⟩ := Fin.ext hjq1
            rw [hfin] at hj
            exact hj (Q.eqv_trans (hv'_q1 hq1)
              (Q.eqv_trans (Q.mul_congr (Q.eqv_refl _) (hu_all0 ⟨q, by omega⟩)) (Q.mul_zero _)))
          · exact hj (hv'_out j hjp hjq1)
    intro j
    constructor
    · intro hu'j0
      unfold blockU
      by_cases hmem : p ≤ j.val ∧ j.val ≤ q
      · exfalso
        have hfin : (⟨p + (j.val - p), by have := j.isLt; omega⟩ : Fin n) = j :=
          Fin.ext (by show p + (j.val - p) = j.val; omega)
        have hpow := hu'_pow (j.val - p) (by omega)
        rw [hfin] at hpow
        have hnz_pow : ¬ (qPow M (j.val - p) ≈ Q.zero) := by
          have hp := qPow_pos hM (j.val - p)
          simp only [Q.lt, Q.eqv, Q.zero] at hp ⊢; omega
        exact q_ne_zero_mul hu'_p_nz hnz_pow (Q.eqv_trans hpow.symm hu'j0)
      · rw [iteF hmem]; exact Q.eqv_refl _
    · intro hv'j0
      unfold blockV
      by_cases hjp : j.val = p
      · exfalso
        have hfin : j = ⟨p, by omega⟩ := Fin.ext hjp
        rw [hfin] at hv'j0
        have h1 := Q.eqv_trans hv'_p.symm hv'j0
        simp only [Q.eqv, Q.neg, Q.zero] at h1
        exact hu'_p_nz ((Q.eqv_zero_iff _).mpr (by omega))
      · by_cases hjq1 : j.val = q + 1
        · exfalso
          have hq1 : q + 1 < n := by have := j.isLt; omega
          have hfin : j = ⟨q + 1, hq1⟩ := Fin.ext hjq1
          rw [hfin] at hv'j0
          have huq_nz : ¬ (u' ⟨q, by omega⟩ ≈ Q.zero) := by
            intro hq0
            have hpow := hu'_pow (q - p) (by omega)
            have hfinq : (⟨p + (q - p), by omega⟩ : Fin n) = ⟨q, by omega⟩ := Fin.ext (by show p + (q - p) = q; omega)
            rw [hfinq] at hpow
            have hnz_pow : ¬ (qPow M (q - p) ≈ Q.zero) := by
              have hp := qPow_pos hM (q - p)
              simp only [Q.lt, Q.eqv, Q.zero] at hp ⊢; omega
            exact q_ne_zero_mul hu'_p_nz hnz_pow (Q.eqv_trans hpow.symm hq0)
          have hM_nz : ¬ (Q.ofNat M ≈ Q.zero) := by
            simp only [Q.ofNat, Q.eqv, Q.zero]; omega
          exact q_ne_zero_mul hM_nz huq_nz (Q.eqv_trans (hv'_q1 hq1).symm hv'j0)
        · rw [iteF hjp, iteF hjq1]; exact Q.eqv_refl _

/-- Theorem 9c (Projective Distinctness of Canonical Interval Circuits):
    Distinct intervals `[p1, q1] ≠ [p2, q2]` yield projectively distinct circuits (in fact distinct `u`-supports):
    if `blockU n M p1 q1 c1 ≈ blockU n M p2 q2 c2` with `c1 ≠ 0, c2 ≠ 0, M >= 1`, then `p1 = p2 ∧ q1 = q2`. -/
theorem staircase_blocks_projectively_distinct (n M p1 q1 p2 q2 : Nat) (hM : 1 ≤ M)
    (hpq1 : p1 ≤ q1) (hqn1 : q1 < n) (hpq2 : p2 ≤ q2) (hqn2 : q2 < n)
    (c1 c2 : Q) (hc1 : ¬ (c1 ≈ Q.zero)) (hc2 : ¬ (c2 ≈ Q.zero))
    (heq : vecEqv (blockU n M p1 q1 c1) (blockU n M p2 q2 c2)) :
    p1 = p2 ∧ q1 = q2 := by
  have hmem_nz : ∀ p q : Nat, ∀ c : Q, ¬ (c ≈ Q.zero) → ∀ j : Fin n,
      (p ≤ j.val ∧ j.val ≤ q) → ¬ (blockU n M p q c j ≈ Q.zero) := by
    intro p q c hc j hmem
    unfold blockU; rw [iteT hmem]
    have hpow_nz : ¬ (qPow M (j.val - p) ≈ Q.zero) := by
      have hp := qPow_pos hM (j.val - p)
      simp only [Q.lt, Q.eqv, Q.zero] at hp ⊢; omega
    exact q_ne_zero_mul hc hpow_nz
  have hmem_iff : ∀ j : Fin n, (p1 ≤ j.val ∧ j.val ≤ q1) ↔ (p2 ≤ j.val ∧ j.val ≤ q2) := by
    intro j
    constructor
    · intro h1
      by_cases h2 : p2 ≤ j.val ∧ j.val ≤ q2
      · exact h2
      · exfalso
        have hzero : blockU n M p2 q2 c2 j ≈ Q.zero := by unfold blockU; rw [iteF h2]; exact Q.eqv_refl _
        exact hmem_nz p1 q1 c1 hc1 j h1 (Q.eqv_trans (heq j) hzero)
    · intro h2
      by_cases h1 : p1 ≤ j.val ∧ j.val ≤ q1
      · exact h1
      · exfalso
        have hzero : blockU n M p1 q1 c1 j ≈ Q.zero := by unfold blockU; rw [iteF h1]; exact Q.eqv_refl _
        exact hmem_nz p2 q2 c2 hc2 j h2 (Q.eqv_trans (heq j).symm hzero)
  have h1 : p2 ≤ p1 ∧ p1 ≤ q2 := (hmem_iff ⟨p1, by omega⟩).mp ⟨Nat.le_refl _, hpq1⟩
  have h2 : p2 ≤ q1 ∧ q1 ≤ q2 := (hmem_iff ⟨q1, hqn1⟩).mp ⟨hpq1, Nat.le_refl _⟩
  have h3 : p1 ≤ p2 ∧ p2 ≤ q1 := (hmem_iff ⟨p2, by omega⟩).mpr ⟨Nat.le_refl _, hpq2⟩
  have h4 : p1 ≤ q2 ∧ q2 ≤ q1 := (hmem_iff ⟨q2, hqn2⟩).mpr ⟨hpq2, Nat.le_refl _⟩
  exact ⟨by omega, by omega⟩

/-- Helper: `Q.abs` respects equivalence `a ≈ b -> |a| ≈ |b|`. -/
private theorem qAbs_congr {a b : Q} (h : a ≈ b) : Q.abs a ≈ Q.abs b := by
  simp only [Q.abs, Q.eqv] at h ⊢
  have ha := a.den_pos; have hb := b.den_pos
  split <;> split
  · exact h
  · have h1 : 0 ≤ a.num * b.den := Int.mul_nonneg (by omega) (by omega)
    have h2 : b.num * a.den < 0 := Int.mul_neg_of_neg_of_pos (by omega) ha
    omega
  · have h1 : a.num * b.den < 0 := Int.mul_neg_of_neg_of_pos (by omega) hb
    have h2 : 0 ≤ b.num * a.den := Int.mul_nonneg (by omega) (by omega)
    omega
  · grind

/-- Theorem 10 (Exact Staircase Circuit-Imbalance Upper Bound `kappa(H_n(M)) <= M^(n-1)`):
    For EVERY `n >= 2`, `M >= 1`, EVERY circuit `(u, v)` of `H_n(M)`, and EVERY pair of nonzero
    entries `a, b` of `(u, v)`, `|a| <= M^(n-1) * |b|`. -/
theorem staircase_circuit_imbalance_upper (n M : Nat) (hn : 2 ≤ n) (hM : 1 ≤ M)
    (u v : Vec n) (hcirc : IsStaircaseCircuit n M u v)
    (a b : Q)
    (ha : (∃ i : Fin n, a ≈ u i) ∨ (∃ i : Fin n, a ≈ v i))
    (hb : (∃ j : Fin n, b ≈ u j) ∨ (∃ j : Fin n, b ≈ v j))
    (hbnz : ¬ (b ≈ Q.zero)) :
    Q.abs a ≤q qPow M (n - 1) *q Q.abs b := by
  rcases staircase_circuit_complete_classification n M hM u v hcirc with ⟨p, q, hpq, hup, hu_eq, hv_eq⟩
  have hchar : ∀ z : Q, ((∃ i : Fin n, z ≈ u i) ∨ (∃ i : Fin n, z ≈ v i)) →
      (z ≈ Q.zero) ∨ (∃ k : Nat, k ≤ n - 1 ∧ Q.abs z ≈ qPow M k *q Q.abs (u p)) := by
    intro z hz
    rcases hz with ⟨i, hi⟩ | ⟨i, hi⟩
    · have hui := Q.eqv_trans hi (hu_eq i)
      unfold blockU at hui
      by_cases hmem : p.val ≤ i.val ∧ i.val ≤ q.val
      · rw [iteT hmem] at hui
        refine Or.inr ⟨i.val - p.val, by have := q.isLt; omega, ?_⟩
        have h1 := qAbs_congr (Q.eqv_trans hui (Q.mul_comm _ _))
        exact Q.eqv_trans h1 (qAbs_mul_nonneg (Q.le_of_lt (qPow_pos hM _)) (u p))
      · rw [iteF hmem] at hui; exact Or.inl hui
    · have hvi := Q.eqv_trans hi (hv_eq i)
      unfold blockV at hvi
      by_cases hip : i.val = p.val
      · rw [iteT hip] at hvi
        refine Or.inr ⟨0, by omega, ?_⟩
        have h1 := Q.eqv_trans (qAbs_congr hvi) (qAbs_neg (u p))
        exact Q.eqv_trans h1 (Q.eqv_trans (Q.one_mul _).symm (Q.mul_congr (qPow_zero M).symm (Q.eqv_refl _)))
      · by_cases hiq1 : i.val = q.val + 1
        · rw [iteF hip, iteT hiq1] at hvi
          refine Or.inr ⟨q.val + 1 - p.val, by have := i.isLt; omega, ?_⟩
          have h1 := qAbs_congr (Q.eqv_trans hvi (Q.mul_comm _ _))
          exact Q.eqv_trans h1 (qAbs_mul_nonneg (Q.le_of_lt (qPow_pos hM _)) (u p))
        · rw [iteF hip, iteF hiq1] at hvi; exact Or.inl hvi
  have hb_char : ∃ kb : Nat, kb ≤ n - 1 ∧ Q.abs b ≈ qPow M kb *q Q.abs (u p) := by
    rcases hchar b hb with hb0 | hbk
    · exact False.elim (hbnz hb0)
    · exact hbk
  rcases hb_char with ⟨kb, _, hbeq⟩
  have hup_nn : Q.zero ≤q Q.abs (u p) := qAbs_nonneg (u p)
  have h1_le_b : Q.abs (u p) ≤q Q.abs b := by
    have hpow1 : Q.one ≤q qPow M kb := Q.le_of_eqv_left (qPow_zero M).symm (qPow_mono hM (Nat.zero_le kb))
    have hm : Q.one *q Q.abs (u p) ≤q qPow M kb *q Q.abs (u p) := by
      simp only [Q.le, Q.mul, Q.one, Q.zero] at hpow1 hup_nn ⊢
      have hm1 := Int.mul_le_mul_of_nonneg_right hpow1 (by omega : (0 : Int) ≤ (Q.abs (u p)).num)
      have hdpos := (Q.abs (u p)).den_pos
      have hm2 := Int.mul_le_mul_of_nonneg_right hm1 (by omega : (0 : Int) ≤ (Q.abs (u p)).den)
      grind
    exact Q.le_of_eqv_left (Q.one_mul _).symm (Q.le_of_eqv_right hm hbeq.symm)
  rcases hchar a ha with ha0 | ⟨ka, hka, haeq⟩
  · have ha_abs0 : Q.abs a ≈ Q.zero := by
      simp only [Q.abs, Q.eqv, Q.zero] at ha0 ⊢
      have : a.num = 0 := by omega
      rw [this]; rw [iteT (Int.le_refl 0)]; simp
    exact Q.le_of_eqv_left ha_abs0
      (Q.mul_nonneg (Q.le_of_lt (qPow_pos hM (n - 1))) (qAbs_nonneg b))
  · have hka_le : qPow M ka ≤q qPow M (n - 1) := qPow_mono hM hka
    have ha_le : Q.abs a ≤q qPow M (n - 1) *q Q.abs (u p) := by
      have hm : qPow M ka *q Q.abs (u p) ≤q qPow M (n - 1) *q Q.abs (u p) := by
        have h1 := Q.mul_le_mul_of_nonneg_left hup_nn hka_le
        exact Q.le_of_eqv_left (Q.mul_comm _ _) (Q.le_of_eqv_right h1 (Q.mul_comm _ _))
      exact Q.le_of_eqv_left haeq hm
    exact Q.le_trans ha_le (Q.mul_le_mul_of_nonneg_left (Q.le_of_lt (qPow_pos hM (n - 1))) h1_le_b)

/-- Theorem 11 (Exact Attainment `kappa(H_n(M)) >= M^(n-1)`):
    The spanning vector `(blockU n M 0 (n-1) 1, blockV n M 0 (n-1) 1)` is a genuine circuit of
    `H_n(M)` whose last and first `u`-coordinates attain the exact ratio `M^(n-1)`. -/
theorem staircase_circuit_imbalance_attained (n M : Nat) (hn : 2 ≤ n) (hM : 1 ≤ M) :
    IsStaircaseCircuit n M (blockU n M 0 (n - 1) Q.one) (blockV n M 0 (n - 1) Q.one) ∧
    Q.abs (blockU n M 0 (n - 1) Q.one ⟨n - 1, by omega⟩) ≈
      qPow M (n - 1) *q Q.abs (blockU n M 0 (n - 1) Q.one ⟨0, by omega⟩) := by
  let u := blockU n M 0 (n - 1) Q.one
  let v := blockV n M 0 (n - 1) Q.one
  constructor
  · refine ⟨block_in_ker n M 0 (n - 1) (by omega) (by omega) Q.one, ?_, ?_⟩
    · refine ⟨⟨0, by omega⟩, Or.inl ?_⟩
      unfold blockU
      have hmem : 0 ≤ 0 ∧ 0 ≤ n - 1 := ⟨Nat.le_refl _, by omega⟩
      rw [iteT hmem]
      have hsub0 : (0 : Nat) - 0 = 0 := rfl
      simp only [qPow, Q.ofNat, Q.one, Q.mul, Q.eqv, Q.zero, hsub0, Nat.pow_zero]; omega
    · intro u' v' hker' hsupp hnz'
      have hv'_zero : ∀ j : Fin n, j.val ≠ 0 → v' j ≈ Q.zero := by
        intro j hj0
        apply (hsupp j).2
        unfold blockV
        rw [iteF hj0, iteF (by have := j.isLt; omega)]
        exact Q.eqv_refl _
      have hu'_pow : ∀ (k : Nat) (hk : k < n), u' ⟨k, hk⟩ ≈ u' ⟨0, by omega⟩ *q qPow M k := by
        intro k
        induction k with
        | zero =>
          intro _
          exact Q.eqv_trans (Q.mul_one _).symm (Q.mul_congr (Q.eqv_refl _) (qPow_zero M).symm)
        | succ k' ih =>
          intro hk
          let idx : Fin n := ⟨k' + 1, hk⟩
          have hkj := hker' idx
          have hidx_nz : idx.val ≠ 0 := by show k' + 1 ≠ 0; omega
          rw [diteF hidx_nz] at hkj
          have hv0 : (v' idx).num = 0 := (Q.eqv_zero_iff _).mp (hv'_zero idx hidx_nz)
          have hprev_eq : (⟨idx.val - 1, by show k' + 1 - 1 < n; omega⟩ : Fin n) = ⟨k', by omega⟩ :=
            Fin.ext (by show k' + 1 - 1 = k'; omega)
          rw [hprev_eq] at hkj
          have hstep : u' idx ≈ Q.ofNat M *q u' ⟨k', by omega⟩ := by
            simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.zero] at hkj ⊢
            rw [hv0] at hkj
            have hd := (v' idx).den_pos
            have h1 : ((u' idx).num * (Q.ofNat M *q u' ⟨k', by omega⟩).den +
                -(Q.ofNat M *q u' ⟨k', by omega⟩).num * (u' idx).den) * (v' idx).den = 0 := by grind
            rcases Int.mul_eq_zero.mp h1 with hl | hr <;> grind
          have h1 := Q.eqv_trans hstep (Q.mul_congr (Q.eqv_refl _) (ih (by omega)))
          have h2 : Q.ofNat M *q (u' ⟨0, by omega⟩ *q qPow M k') ≈
              u' ⟨0, by omega⟩ *q qPow M (k' + 1) := by
            have ha : Q.ofNat M *q (u' ⟨0, by omega⟩ *q qPow M k') ≈
                u' ⟨0, by omega⟩ *q (Q.ofNat M *q qPow M k') := by
              simp only [Q.eqv, Q.mul]; grind
            exact Q.eqv_trans ha (Q.mul_congr (Q.eqv_refl _) (qPow_succ M k').symm)
          exact Q.eqv_trans h1 h2
      have hv'0 : v' ⟨0, by omega⟩ ≈ Q.neg (u' ⟨0, by omega⟩) := by
        have hk0 := hker' ⟨0, by omega⟩
        rw [diteT rfl] at hk0
        simp only [Q.eqv, Q.add, Q.neg, Q.zero] at hk0 ⊢; grind
      have hu'0_nz : ¬ (u' ⟨0, by omega⟩ ≈ Q.zero) := by
        intro h0
        rcases hnz' with ⟨j, hj | hj⟩
        · exact hj (Q.eqv_trans (hu'_pow j.val j.isLt)
            (Q.eqv_trans (Q.mul_congr h0 (Q.eqv_refl _)) (Q.zero_mul _)))
        · by_cases hj0 : j.val = 0
          · have hfin : j = ⟨0, by omega⟩ := Fin.ext hj0
            rw [hfin] at hj
            have hv0' : v' ⟨0, by omega⟩ ≈ Q.zero := by
              have h1 := hv'0
              simp only [Q.eqv, Q.neg, Q.zero] at h0 h1 ⊢
              have hu0 : (u' ⟨0, by omega⟩).num = 0 := by omega
              rw [hu0] at h1
              have hmul : (v' ⟨0, by omega⟩).num * (u' ⟨0, by omega⟩).den = 0 := by
                simp only [Int.neg_zero, Int.zero_mul] at h1; exact h1
              rcases Int.mul_eq_zero.mp hmul with hv0 | hd0
              · omega
              · have := (u' ⟨0, by omega⟩).den_pos; omega
            exact hj hv0'
          · exact hj (hv'_zero j hj0)
      intro j
      constructor
      · intro hu'j0
        exfalso
        have hnz_pow : ¬ (qPow M j.val ≈ Q.zero) := by
          have hp := qPow_pos hM j.val
          simp only [Q.lt, Q.eqv, Q.zero] at hp ⊢; omega
        exact q_ne_zero_mul hu'0_nz hnz_pow (Q.eqv_trans (hu'_pow j.val j.isLt).symm hu'j0)
      · intro hv'j0
        by_cases hj0 : j.val = 0
        · exfalso
          have hfin : j = ⟨0, by omega⟩ := Fin.ext hj0
          rw [hfin] at hv'j0
          have h1 := Q.eqv_trans hv'0.symm hv'j0
          simp only [Q.eqv, Q.neg, Q.zero] at h1
          exact hu'0_nz ((Q.eqv_zero_iff _).mpr (by omega))
        · unfold blockV
          rw [iteF hj0, iteF (by have := j.isLt; omega)]
          exact Q.eqv_refl _
  · unfold blockU
    have hm1 : 0 ≤ n - 1 ∧ n - 1 ≤ n - 1 := ⟨Nat.zero_le _, Nat.le_refl _⟩
    have hm0 : 0 ≤ 0 ∧ 0 ≤ n - 1 := ⟨Nat.le_refl _, Nat.zero_le _⟩
    rw [iteT hm1, iteT hm0]
    have hs1 : n - 1 - 0 = n - 1 := Nat.sub_zero _
    have hs0 : 0 - 0 = 0 := rfl
    rw [hs1, hs0]
    have h1 : Q.abs (Q.one *q qPow M (n - 1)) ≈ qPow M (n - 1) := by
      have h := Q.eqv_trans (qAbs_congr (Q.one_mul _)) (by
        have hp := Q.le_of_lt (qPow_pos hM (n - 1))
        simp only [Q.abs, Q.le, Q.zero, Q.eqv] at hp ⊢
        have hnn : 0 ≤ (qPow M (n - 1)).num := by omega
        rw [iteT hnn])
      exact h
    have h0 : Q.abs (Q.one *q qPow M 0) ≈ Q.one := by
      have h := qAbs_congr (Q.eqv_trans (Q.one_mul _) (qPow_zero M))
      exact Q.eqv_trans h (by simp only [Q.abs, Q.one, Q.eqv]; rfl)
    exact Q.eqv_trans h1 (Q.eqv_trans (Q.mul_one _).symm (Q.mul_congr (Q.eqv_refl _) h0.symm))

/-! ## Section 4: Matrix-Level Pivoted `LDL^T` PSD Soundness, Convex QP KKT, and Monotone LCP -/

/-- Theorem 12 (Matrix-Level Pivoted `LDL^T` PSD Soundness over `Q`):
    If `Q_mat` admits an exact pivoted factorization `Q_mat_{i,j} = ∑_k L_{perm(i), k} D_k L_{perm(j), k}`
    with all diagonal pivots `D_k >= 0`, then `v^T Q_mat v >= 0` for EVERY `v : Vec n`. -/
theorem pivoted_ldlt_psd_soundness {n : Nat} (Qmat L : Mat n n) (perm : Fin n → Fin n) (D : Vec n)
    (hfact : ∀ i j : Fin n, Qmat i j ≈ sumFin n (fun k => L (perm i) k *q (D k *q L (perm j) k)))
    (hD : vecNonneg D) (v : Vec n) :
    Q.zero ≤q quadForm Qmat v := by
  let z : Vec n := fun k => sumFin n (fun i => L (perm i) k *q v i)
  have hquad : quadForm Qmat v ≈ sumFin n (fun k => D k *q (z k *q z k)) := by
    unfold quadForm dot matVec
    have h1 : sumFin n (fun i => v i *q sumFin n (fun j => Qmat i j *q v j)) ≈
        sumFin n (fun i => sumFin n (fun j => sumFin n (fun k =>
          D k *q ((L (perm i) k *q v i) *q (L (perm j) k *q v j))))) := by
      apply sumFin_congr; intro i
      have ha : v i *q sumFin n (fun j => Qmat i j *q v j) ≈
          sumFin n (fun j => v i *q (Qmat i j *q v j)) := sumFin_mul_left (v i) _
      refine Q.eqv_trans ha (sumFin_congr (fun j => ?_))
      have hb : v i *q (Qmat i j *q v j) ≈
          v i *q (sumFin n (fun k => L (perm i) k *q (D k *q L (perm j) k)) *q v j) :=
        Q.mul_congr (Q.eqv_refl _) (Q.mul_congr (hfact i j) (Q.eqv_refl _))
      have hc : v i *q (sumFin n (fun k => L (perm i) k *q (D k *q L (perm j) k)) *q v j) ≈
          sumFin n (fun k => v i *q ((L (perm i) k *q (D k *q L (perm j) k)) *q v j)) :=
        Q.eqv_trans (Q.mul_congr (Q.eqv_refl _) (sumFin_mul_right _ (v j))) (sumFin_mul_left (v i) _)
      refine Q.eqv_trans hb (Q.eqv_trans hc (sumFin_congr (fun k => ?_)))
      unfold Q.eqv Q.mul; dsimp only; grind
    -- Swap sums: ∑_i ∑_j ∑_k -> ∑_k ∑_i ∑_j
    have h2 : sumFin n (fun i => sumFin n (fun j => sumFin n (fun k =>
        D k *q ((L (perm i) k *q v i) *q (L (perm j) k *q v j))))) ≈
        sumFin n (fun i => sumFin n (fun k => sumFin n (fun j =>
        D k *q ((L (perm i) k *q v i) *q (L (perm j) k *q v j))))) :=
      sumFin_congr (fun i => sumFin_swap _)
    have h3 := sumFin_swap (fun (i k : Fin n) => sumFin n (fun j =>
        D k *q ((L (perm i) k *q v i) *q (L (perm j) k *q v j))))
    have h4 : sumFin n (fun k => sumFin n (fun i => sumFin n (fun j =>
        D k *q ((L (perm i) k *q v i) *q (L (perm j) k *q v j))))) ≈
        sumFin n (fun k => D k *q (z k *q z k)) := by
      apply sumFin_congr; intro k
      have hinner : sumFin n (fun i => sumFin n (fun j =>
          D k *q ((L (perm i) k *q v i) *q (L (perm j) k *q v j)))) ≈
          sumFin n (fun i => (D k *q (L (perm i) k *q v i)) *q z k) := by
        apply sumFin_congr; intro i
        have := sumFin_mul_left (D k *q (L (perm i) k *q v i)) (fun j => L (perm j) k *q v j)
        refine Q.eqv_trans (sumFin_congr (fun j => by unfold Q.eqv Q.mul; dsimp only; grind)) this.symm
      have houter : sumFin n (fun i => (D k *q (L (perm i) k *q v i)) *q z k) ≈
          (D k *q z k) *q z k :=
        Q.eqv_trans (sumFin_mul_right _ (z k)).symm
          (Q.mul_congr (sumFin_mul_left (D k) _).symm (Q.eqv_refl _))
      exact Q.eqv_trans hinner (Q.eqv_trans houter (Q.mul_assoc (D k) (z k) (z k)))
    exact Q.eqv_trans h1 (Q.eqv_trans h2 (Q.eqv_trans h3 h4))
  exact Q.le_of_eqv_right (sumFin_nonneg (fun k => Q.mul_nonneg (hD k) (Q.sq_nonneg (z k)))) hquad.symm

/-- Theorem 13 (Matrix-Level Exact-Q Convex QP Global KKT Optimality):
    If `Qmat` is symmetric PSD (`Qmat = Qmat^T` and `∀ d, d^T Qmat d >= 0`), and `(xs, ys)`
    satisfies `A xs <= b`, `ys >= 0`, `(b - A xs) · ys = 0`, and `Qmat xs + c + A^T ys = 0`,
    then for EVERY feasible `x` (`A x <= b`),
    `1/2 x^T Qmat x + c · x >= 1/2 xs^T Qmat xs + c · xs`. -/
theorem convex_qp_kkt_global_optimality {m n : Nat}
    (Qmat : Mat n n) (A : Mat m n) (b : Vec m) (c xs x : Vec n) (ys : Vec m)
    (hsym : ∀ i j, Qmat i j ≈ Qmat j i)
    (hpsd : ∀ d : Vec n, Q.zero ≤q quadForm Qmat d)
    (hpxs : vecLe (matVec A xs) b)
    (hys : vecNonneg ys)
    (hcs : dot (vecSub b (matVec A xs)) ys ≈ Q.zero)
    (hkkt : vecEqv (vecAdd (vecAdd (matVec Qmat xs) c) (matVec (matT A) ys)) (fun _ => Q.zero))
    (hpx : vecLe (matVec A x) b) :
    vecLe (matVec A xs) b ∧
    ((⟨1, 2, by decide⟩ : Q) *q quadForm Qmat xs +q dot c xs) ≤q
    ((⟨1, 2, by decide⟩ : Q) *q quadForm Qmat x +q dot c x) := by
  let d : Vec n := vecSub x xs
  let half : Q := ⟨1, 2, by decide⟩
  -- Step 1: Quadratic expansion d^T Q d = x^T Q x - xs^T Q xs - 2 d^T (Q xs)
  have hqsym : dot x (matVec Qmat xs) ≈ dot xs (matVec Qmat x) := by
    have h1 := mat_transpose_dot_assoc Qmat x xs
    have h2 : vecEqv (matVec (matT Qmat) xs) (matVec Qmat xs) :=
      fun j => sumFin_congr (fun i => Q.mul_congr (hsym i j) (Q.eqv_refl _))
    exact Q.eqv_trans (dot_comm _ _) (Q.eqv_trans (dot_congr (fun i => (h2 i).symm) (fun _ => Q.eqv_refl _)) h1)
  have hQdiff : quadForm Qmat d ≈ (quadForm Qmat x -q quadForm Qmat xs) -q (dot d (matVec Qmat xs) +q dot d (matVec Qmat xs)) := by
    have hmd : vecEqv (matVec Qmat d) (vecSub (matVec Qmat x) (matVec Qmat xs)) :=
      fun i => dot_sub_right (Qmat i) x xs
    have h1 : quadForm Qmat d ≈ dot d (matVec Qmat x) -q dot d (matVec Qmat xs) :=
      Q.eqv_trans (dot_congr (fun _ => Q.eqv_refl _) hmd) (dot_sub_right d _ _)
    have h2 : dot d (matVec Qmat x) ≈ quadForm Qmat x -q dot xs (matVec Qmat x) := dot_sub_left x xs _
    have h3 : dot d (matVec Qmat xs) ≈ dot x (matVec Qmat xs) -q quadForm Qmat xs := dot_sub_left x xs _
    have h4 : (quadForm Qmat x -q dot xs (matVec Qmat x)) -q (dot x (matVec Qmat xs) -q quadForm Qmat xs) ≈
        (quadForm Qmat x -q quadForm Qmat xs) -q ((dot x (matVec Qmat xs) -q quadForm Qmat xs) +q (dot x (matVec Qmat xs) -q quadForm Qmat xs)) := by
      have ha := hqsym
      simp only [Q.eqv, Q.sub, Q.add, Q.neg] at ha ⊢
      grind
    exact Q.eqv_trans h1 (Q.eqv_trans (Q.sub_congr h2 h3)
      (Q.eqv_trans h4 (Q.sub_congr (Q.eqv_refl _) (Q.add_congr h3.symm h3.symm))))
  -- Step 2: KKT stationarity d · (Q xs) + d · c + d · (A^T ys) = 0
  have hd_kkt : (dot d (matVec Qmat xs) +q dot d c) +q dot d (matVec (matT A) ys) ≈ Q.zero := by
    have h0 : dot d (fun _ => Q.zero) ≈ Q.zero :=
      Q.eqv_trans (sumFin_congr (fun i => Q.mul_zero (d i))) (sumFin_zero n)
    have h1 := Q.eqv_trans (dot_congr (fun _ => Q.eqv_refl _) hkkt) h0
    have h2 : dot d (vecAdd (vecAdd (matVec Qmat xs) c) (matVec (matT A) ys)) ≈
        (dot d (matVec Qmat xs) +q dot d c) +q dot d (matVec (matT A) ys) :=
      Q.eqv_trans (dot_add_right d _ _) (Q.add_congr (dot_add_right d _ _) (Q.eqv_refl _))
    exact Q.eqv_trans h2.symm h1
  -- Step 3: d · (A^T ys) = ys · (A x - A xs) = ys · (b - A xs) - ys · (b - A x) = - ys · (b - A x)
  have hd_dual : dot d (matVec (matT A) ys) ≈ Q.neg (dot ys (vecSub b (matVec A x))) := by
    have h1 := Q.eqv_trans (dot_comm _ _) (mat_transpose_dot_assoc A d ys)
    have h2 : vecEqv (matVec A d) (vecSub (matVec A x) (matVec A xs)) :=
      fun i => dot_sub_right (A i) x xs
    have h3 : dot ys (matVec A d) ≈ dot ys (matVec A x) -q dot ys (matVec A xs) :=
      Q.eqv_trans (dot_congr (fun _ => Q.eqv_refl _) h2) (dot_sub_right ys _ _)
    have hcs' : dot ys (vecSub b (matVec A xs)) ≈ Q.zero := Q.eqv_trans (dot_comm _ _) hcs
    have h4 : dot ys (vecSub b (matVec A xs)) ≈ dot ys b -q dot ys (matVec A xs) := dot_sub_right ys _ _
    have h5 : dot ys (vecSub b (matVec A x)) ≈ dot ys b -q dot ys (matVec A x) := dot_sub_right ys _ _
    have h6 : dot ys b ≈ dot ys (matVec A xs) := by
      have hz := Q.eqv_trans h4.symm hcs'
      simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.zero] at hz ⊢; grind
    have h7 : dot ys (matVec A x) -q dot ys (matVec A xs) ≈ Q.neg (dot ys (vecSub b (matVec A x))) := by
      have ha := Q.eqv_trans h5 (Q.sub_congr h6 (Q.eqv_refl _))
      simp only [Q.eqv, Q.sub, Q.add, Q.neg] at ha ⊢; grind
    exact Q.eqv_trans h1 (Q.eqv_trans h3 h7)
  -- Step 4: Combine into exact identity: obj(x) - obj(xs) = 1/2 d^T Q d + ys · (b - A x) >= 0!
  have hobj : (half *q quadForm Qmat x +q dot c x) -q (half *q quadForm Qmat xs +q dot c xs) ≈
      half *q quadForm Qmat d +q dot ys (vecSub b (matVec A x)) := by
    have hdc : dot d c ≈ dot c x -q dot c xs :=
      Q.eqv_trans (dot_comm _ _) (dot_sub_right c x xs)
    have hA := hQdiff
    have hB := hd_kkt
    have hC := hd_dual
    -- Pure rational ring identity over the 7 Q-terms!
    have hhalf_mul : half *q ((quadForm Qmat x -q quadForm Qmat xs) -q
        (dot d (matVec Qmat xs) +q dot d (matVec Qmat xs))) ≈
        (half *q quadForm Qmat x -q half *q quadForm Qmat xs) -q dot d (matVec Qmat xs) := by
      unfold half Q.eqv Q.mul Q.sub Q.add Q.neg; dsimp only; grind
    have h1 := Q.eqv_trans (Q.mul_congr (Q.eqv_refl half) hA) hhalf_mul
    have h2 : dot c x -q dot c xs ≈ Q.neg (dot d (matVec Qmat xs)) +q dot ys (vecSub b (matVec A x)) := by
      have hB' := Q.eqv_trans (Q.add_congr (Q.add_congr (Q.eqv_refl _) hdc) hC).symm hB
      simp only [Q.eqv, Q.add, Q.neg, Q.sub, Q.zero] at hB' ⊢; grind
    have h3 : (half *q quadForm Qmat x +q dot c x) -q (half *q quadForm Qmat xs +q dot c xs) ≈
        (half *q quadForm Qmat x -q half *q quadForm Qmat xs) +q (dot c x -q dot c xs) := by
      unfold Q.eqv Q.sub Q.add Q.neg; dsimp only; grind
    have h4 : (half *q quadForm Qmat x -q half *q quadForm Qmat xs) +q
        (Q.neg (dot d (matVec Qmat xs)) +q dot ys (vecSub b (matVec A x))) ≈
        ((half *q quadForm Qmat x -q half *q quadForm Qmat xs) -q dot d (matVec Qmat xs)) +q
        dot ys (vecSub b (matVec A x)) := by
      unfold Q.eqv Q.sub Q.add Q.neg; dsimp only; grind
    exact Q.eqv_trans h3 (Q.eqv_trans (Q.add_congr (Q.eqv_refl _) h2)
      (Q.eqv_trans h4 (Q.add_congr h1.symm (Q.eqv_refl _))))
  have hnonneg : Q.zero ≤q (half *q quadForm Qmat d +q dot ys (vecSub b (matVec A x))) := by
    have h1 : Q.zero ≤q half *q quadForm Qmat d :=
      Q.mul_nonneg (by unfold half Q.le Q.zero; dsimp only; decide) (hpsd d)
    have h2 : Q.zero ≤q dot ys (vecSub b (matVec A x)) :=
      dot_nonneg hys (fun i => (Q.sub_nonneg_iff _ _).mpr (hpx i))
    exact Q.le_of_eqv_left (Q.add_zero Q.zero).symm (Q.add_le_add h1 h2)
  exact ⟨hpxs, (Q.sub_nonneg_iff _ _).mp (Q.le_of_eqv_right hnonneg hobj.symm)⟩

/-- Theorem 14 (TRUE Matrix-Level Monotone LCP Global Optimality & Variational Inequality):
    Given a monotone matrix `M : Mat n n` (`∀ d, d^T M d >= 0`) and vector `q : Vec n`, if
    `zs >= 0`, `ws = M zs + q >= 0`, `zs · ws = 0`, then for EVERY feasible `(z, w = M z + q)`
    with `z >= 0`, `w >= 0`:
    (1) `zs · ws = 0 <= z · w` (global complementarity optimality),
    (2) `0 <= (z - zs) · (w - ws) = (z - zs)^T M (z - zs)` (monotone variational inequality), and
    (3) `0 <= z · ws + zs · w <= z · w` (exact cross-complementarity decomposition). -/
theorem monotone_lcp_matrix_global_optimality {n : Nat}
    (M : Mat n n) (q zs ws z w : Vec n)
    (hmono : ∀ d : Vec n, Q.zero ≤q quadForm M d)
    (hzs : vecNonneg zs) (hws : vecNonneg ws)
    (heqs : vecEqv ws (vecAdd (matVec M zs) q))
    (hcs : dot zs ws ≈ Q.zero)
    (hz : vecNonneg z) (hw : vecNonneg w)
    (heq : vecEqv w (vecAdd (matVec M z) q)) :
    (dot zs ws ≤q dot z w) ∧
    (Q.zero ≤q dot (vecSub z zs) (vecSub w ws)) ∧
    (Q.zero ≤q dot z ws +q dot zs w ∧ dot z ws +q dot zs w ≤q dot z w) := by
  have hzw_nn : Q.zero ≤q dot z w := dot_nonneg hz hw
  have h1 : dot zs ws ≤q dot z w := Q.le_of_eqv_left hcs hzw_nn
  have hdiff_w : vecEqv (vecSub w ws) (matVec M (vecSub z zs)) := by
    intro i
    have hi1 := heq i
    have hi2 := heqs i
    have hsub := dot_sub_right (M i) z zs
    have hlin : (matVec M z i +q q i) -q (matVec M zs i +q q i) ≈ matVec M z i -q matVec M zs i := by
      unfold Q.eqv Q.sub Q.add Q.neg; dsimp only; grind
    exact Q.eqv_trans (Q.sub_congr hi1 hi2) (Q.eqv_trans hlin hsub.symm)
  have hquad_eq : dot (vecSub z zs) (vecSub w ws) ≈ quadForm M (vecSub z zs) :=
    dot_congr (fun _ => Q.eqv_refl _) hdiff_w
  have h2 : Q.zero ≤q dot (vecSub z zs) (vecSub w ws) :=
    Q.le_of_eqv_right (hmono (vecSub z zs)) hquad_eq.symm
  -- Expand (z - zs) · (w - ws) = z·w - z·ws - zs·w + zs·ws = z·w - (z·ws + zs·w) >= 0!
  have hexp : dot (vecSub z zs) (vecSub w ws) ≈ dot z w -q (dot z ws +q dot zs w) := by
    have ha := dot_sub_left z zs (vecSub w ws)
    have hb := dot_sub_right z w ws
    have hc := dot_sub_right zs w ws
    have hd := hcs
    have hcomb := Q.eqv_trans ha (Q.sub_congr hb hc)
    have hring : (dot z w -q dot z ws) -q (dot zs w -q dot zs ws) ≈ dot z w -q (dot z ws +q dot zs w) := by
      simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.zero] at hd ⊢; grind
    exact Q.eqv_trans hcomb hring
  have h3_nn : Q.zero ≤q dot z ws +q dot zs w :=
    Q.le_of_eqv_left (Q.add_zero Q.zero).symm (Q.add_le_add (dot_nonneg hz hws) (dot_nonneg hzs hw))
  have h3 : dot z ws +q dot zs w ≤q dot z w :=
    (Q.sub_nonneg_iff _ _).mp (Q.le_of_eqv_right h2 hexp)
  exact ⟨h1, h2, h3_nn, h3⟩

/-- Theorem 14b (Quadratic-Form Symmetrization Identity over `Q`):
    For ANY (possibly non-symmetric) square matrix `M : Mat n n` and vector `d : Vec n`,
    `d^T M d ≈ d^T M_sym d` where `(M_sym)_{ij} = (1/2)(M_{ij} + M_{ji})`.
    Directly bridges exact pivoted `LDL^T` PSD certification of `M_sym` to Theorem 14's monotonicity precondition. -/
theorem quadForm_sym_part {n : Nat} (M : Mat n n) (d : Vec n) :
    quadForm M d ≈ quadForm (fun i j => (⟨1, 2, by decide⟩ : Q) *q (M i j +q M j i)) d := by
  let half : Q := ⟨1, 2, by decide⟩
  have hT : quadForm (matT M) d ≈ quadForm M d := by
    unfold quadForm
    exact Q.eqv_trans (dot_comm _ _) (mat_transpose_dot_assoc M d d)
  have hsum : quadForm (fun i j => M i j +q M j i) d ≈ quadForm M d +q quadForm (matT M) d := by
    unfold quadForm dot matVec matT
    have h1 : sumFin n (fun i => d i *q sumFin n (fun j => (M i j +q M j i) *q d j)) ≈
        sumFin n (fun i => d i *q (sumFin n (fun j => M i j *q d j) +q sumFin n (fun j => M j i *q d j))) := by
      apply sumFin_congr; intro i
      exact Q.mul_congr (Q.eqv_refl _)
        (Q.eqv_trans (sumFin_congr (fun j => Q.add_mul (M i j) (M j i) (d j))) (sumFin_add _ _))
    have h2 : sumFin n (fun i => d i *q (sumFin n (fun j => M i j *q d j) +q sumFin n (fun j => M j i *q d j))) ≈
        sumFin n (fun i => d i *q sumFin n (fun j => M i j *q d j)) +q
        sumFin n (fun i => d i *q sumFin n (fun j => M j i *q d j)) :=
      Q.eqv_trans (sumFin_congr (fun i => Q.mul_add (d i) _ _)) (sumFin_add _ _)
    exact Q.eqv_trans h1 h2
  have hscale : quadForm (fun i j => half *q (M i j +q M j i)) d ≈
      half *q quadForm (fun i j => M i j +q M j i) d := by
    unfold quadForm dot matVec
    have h1 : sumFin n (fun i => d i *q sumFin n (fun j => (half *q (M i j +q M j i)) *q d j)) ≈
        sumFin n (fun i => half *q (d i *q sumFin n (fun j => (M i j +q M j i) *q d j))) := by
      apply sumFin_congr; intro i
      have ha : sumFin n (fun j => (half *q (M i j +q M j i)) *q d j) ≈
          half *q sumFin n (fun j => (M i j +q M j i) *q d j) :=
        Q.eqv_trans (sumFin_congr (fun j => Q.mul_assoc half _ _)) (sumFin_mul_left half _).symm
      have hb := Q.mul_congr (Q.eqv_refl (d i)) ha
      have hc : d i *q (half *q sumFin n (fun j => (M i j +q M j i) *q d j)) ≈
          half *q (d i *q sumFin n (fun j => (M i j +q M j i) *q d j)) := by
        simp only [Q.eqv, Q.mul]; grind
      exact Q.eqv_trans hb hc
    exact Q.eqv_trans h1 (sumFin_mul_left half _).symm
  have h2M : half *q quadForm (fun i j => M i j +q M j i) d ≈ quadForm M d := by
    have ha := Q.mul_congr (Q.eqv_refl half) (Q.eqv_trans hsum (Q.add_congr (Q.eqv_refl _) hT))
    exact Q.eqv_trans ha (Q.half_eq_div2 (quadForm M d))
  exact (Q.eqv_trans hscale h2M).symm

/-! ## Section 5: General Multi-Value Deterministic Mean-Payoff Games (Infinite-Play Semantics) -/

/-- General finite deterministic turn-based Mean-Payoff Game with vertex-dependent values `ν : Fin V -> Q`. -/
structure MPG (V : Nat) where
  isMax : Fin V → Bool
  hasEdge : Fin V → Fin V → Prop
  weight : Fin V → Fin V → Q

/-- A valid multi-value saddle certificate `(ν, φ, σ_max, σ_min)` for `G : MPG V`:
    - Max vertices: `ν(v) <= ν(u)` for ALL edges `(u, v)`, equality `ν(σ_max(u)) = ν(u)`,
      and on every same-level edge `ν(v) = ν(u)`, `w(u,v) + φ(v) - φ(u) <= ν(u)` with `>= ν(u)` at `σ_max(u)`.
    - Min vertices: `ν(v) >= ν(u)` for ALL edges `(u, v)`, equality `ν(σ_min(u)) = ν(u)`,
      and on every same-level edge `ν(v) = ν(u)`, `w(u,v) + φ(v) - φ(u) >= ν(u)` with `<= ν(u)` at `σ_min(u)`. -/
structure MPGSaddleCert {V : Nat} (G : MPG V) where
  nu : Fin V → Q
  phi : Fin V → Q
  sigmaMax : Fin V → Fin V
  sigmaMin : Fin V → Fin V
  max_strat_edge : ∀ u, G.isMax u = true → G.hasEdge u (sigmaMax u)
  min_strat_edge : ∀ u, G.isMax u = false → G.hasEdge u (sigmaMin u)
  max_nu_le : ∀ u v, G.isMax u = true → G.hasEdge u v → nu v ≤q nu u
  max_strat_nu : ∀ u, G.isMax u = true → nu (sigmaMax u) ≈ nu u
  max_strat_pot : ∀ u, G.isMax u = true →
    nu u ≤q (G.weight u (sigmaMax u) +q phi (sigmaMax u) -q phi u)
  max_same_level_pot : ∀ u v, G.isMax u = true → G.hasEdge u v → nu v ≈ nu u →
    (G.weight u v +q phi v -q phi u) ≤q nu u
  min_nu_ge : ∀ u v, G.isMax u = false → G.hasEdge u v → nu u ≤q nu v
  min_strat_nu : ∀ u, G.isMax u = false → nu (sigmaMin u) ≈ nu u
  min_strat_pot : ∀ u, G.isMax u = false →
    (G.weight u (sigmaMin u) +q phi (sigmaMin u) -q phi u) ≤q nu u
  min_same_level_pot : ∀ u v, G.isMax u = false → G.hasEdge u v → nu v ≈ nu u →
    nu u ≤q (G.weight u v +q phi v -q phi u)

/-- Play `play : Nat -> Fin V` consistent with Max's positional strategy `sigmaMax`. -/
def PlayFollowsMax {V : Nat} (G : MPG V) (sigmaMax : Fin V → Fin V) (play : Nat → Fin V) : Prop :=
  ∀ t : Nat, G.hasEdge (play t) (play (t + 1)) ∧
    (G.isMax (play t) = true → play (t + 1) = sigmaMax (play t))

/-- Play `play : Nat -> Fin V` consistent with Min's positional strategy `sigmaMin`. -/
def PlayFollowsMin {V : Nat} (G : MPG V) (sigmaMin : Fin V → Fin V) (play : Nat → Fin V) : Prop :=
  ∀ t : Nat, G.hasEdge (play t) (play (t + 1)) ∧
    (G.isMax (play t) = false → play (t + 1) = sigmaMin (play t))

/-- Cumulative weight of `play` over steps `[t0, t0 + K)`. -/
def playSum {V : Nat} (G : MPG V) (play : Nat → Fin V) (t0 : Nat) : Nat → Q
  | 0 => Q.zero
  | K + 1 => playSum G play t0 K +q G.weight (play (t0 + K)) (play (t0 + K + 1))

/-- Theorem 15 (Multi-Value MPG Monotonicity and Exact Same-Level Potential Telescoping):
    Along ANY play following `cert.sigmaMax`:
    (1) `cert.nu (play t)` is non-decreasing in `t`;
    (2) On any segment `[t0, t0 + K]` where `cert.nu` is constant (`= nu*`),
        `K * nu* + phi(play t0) - phi(play (t0 + K)) <= playSum G play t0 K`. -/
theorem mpg_multivalue_max_monotone_and_telescoping {V : Nat} (G : MPG V)
    (cert : MPGSaddleCert G) (play : Nat → Fin V)
    (hplay : PlayFollowsMax G cert.sigmaMax play) :
    (∀ t1 t2 : Nat, t1 ≤ t2 → cert.nu (play t1) ≤q cert.nu (play t2)) ∧
    (∀ t0 K : Nat, (∀ k ≤ K, cert.nu (play (t0 + k)) ≈ cert.nu (play t0)) →
      (Q.ofNat K *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K)))) ≤q
        playSum G play t0 K) := by
  have hstep : ∀ t : Nat, cert.nu (play t) ≤q cert.nu (play (t + 1)) := by
    intro t
    have ⟨hedge, hmax⟩ := hplay t
    cases hm : G.isMax (play t)
    · exact cert.min_nu_ge (play t) (play (t + 1)) hm hedge
    · rw [hmax hm]; exact Q.le_of_eqv (cert.max_strat_nu (play t) hm).symm
  constructor
  · intro t1 t2 hle
    have haux : ∀ d : Nat, cert.nu (play t1) ≤q cert.nu (play (t1 + d)) := by
      intro d
      induction d with
      | zero => exact Q.le_refl _
      | succ d' ih => exact Q.le_trans ih (hstep (t1 + d'))
    have hd : t1 + (t2 - t1) = t2 := Nat.add_sub_of_le hle
    rw [← hd]; exact haux (t2 - t1)
  · intro t0 K hconst
    induction K with
    | zero =>
      have hzero : Q.ofNat 0 *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + 0))) ≈ Q.zero := by
        have hsub : cert.phi (play t0) -q cert.phi (play (t0 + 0)) ≈ Q.zero := by
          simp only [Nat.add_zero, Q.sub, Q.add, Q.neg, Q.eqv, Q.zero]; grind
        have hmul : Q.ofNat 0 *q cert.nu (play t0) ≈ Q.zero := Q.zero_mul _
        exact Q.eqv_trans (Q.add_congr hmul hsub) (Q.add_zero Q.zero)
      exact Q.le_of_eqv hzero
    | succ K' ih =>
      have hih := ih (fun k hk => hconst k (Nat.le_succ_of_le hk))
      have heq1 : cert.nu (play (t0 + K')) ≈ cert.nu (play t0) := hconst K' (Nat.le_succ K')
      have heq2 : cert.nu (play (t0 + K' + 1)) ≈ cert.nu (play (t0 + K')) :=
        Q.eqv_trans (hconst (K' + 1) (Nat.le_refl _)) heq1.symm
      have ⟨hedge, hmax⟩ := hplay (t0 + K')
      have hpot : cert.nu (play (t0 + K')) ≤q
          G.weight (play (t0 + K')) (play (t0 + K' + 1)) +q cert.phi (play (t0 + K' + 1)) -q cert.phi (play (t0 + K')) := by
        cases hm : G.isMax (play (t0 + K'))
        · exact cert.min_same_level_pot _ _ hm hedge heq2
        · rw [hmax hm]; exact cert.max_strat_pot _ hm
      have hpot0 : cert.nu (play t0) ≤q
          G.weight (play (t0 + K')) (play (t0 + K' + 1)) +q cert.phi (play (t0 + K' + 1)) -q cert.phi (play (t0 + K')) :=
        Q.le_of_eqv_left heq1.symm hpot
      unfold playSum
      have hsum := Q.add_le_add hih hpot0
      -- Algebraically cancel phi(play (t0 + K')) and merge (K' + 1) * nu(play t0)!
      have hlhs : Q.ofNat (K' + 1) *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K' + 1))) ≤q
          (Q.ofNat K' *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K')))) +q
          (cert.nu (play t0) +q (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1)))) := by
        have heq : Q.ofNat (K' + 1) *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K' + 1))) ≈
            (Q.ofNat K' *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K')))) +q
            (cert.nu (play t0) +q (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1)))) := by
          have hmul : Q.ofNat (K' + 1) *q cert.nu (play t0) ≈
              Q.ofNat K' *q cert.nu (play t0) +q cert.nu (play t0) := by
            simp only [Q.ofNat, Q.eqv, Q.mul, Q.add]
            have hnat : ((K' + 1 : Nat) : Int) = (K' : Int) + 1 := Int.natCast_succ K'
            rw [hnat]; grind
          have h1 := Q.add_congr hmul (Q.eqv_refl (cert.phi (play t0) -q cert.phi (play (t0 + K' + 1))))
          have h2 : (Q.ofNat K' *q cert.nu (play t0) +q cert.nu (play t0)) +q
              (cert.phi (play t0) -q cert.phi (play (t0 + K' + 1))) ≈
              (Q.ofNat K' *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K')))) +q
              (cert.nu (play t0) +q (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1)))) := by
            simp only [Q.eqv, Q.add, Q.sub, Q.neg]; grind
          exact Q.eqv_trans h1 h2
        exact Q.le_of_eqv heq
      have hstep_re : (cert.nu (play t0) +q (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1)))) ≤q
          G.weight (play (t0 + K')) (play (t0 + K' + 1)) := by
        have hre : (G.weight (play (t0 + K')) (play (t0 + K' + 1)) +q cert.phi (play (t0 + K' + 1)) -q cert.phi (play (t0 + K'))) +q
            (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1))) ≈
            G.weight (play (t0 + K')) (play (t0 + K' + 1)) := by
          have h1 : ∀ a b c : Q, ((a +q b) -q c) +q (c -q b) ≈ a := fun a b c => by
            simp only [Q.eqv, Q.add, Q.sub, Q.neg]; grind
          exact h1 _ _ _
        exact Q.le_of_eqv_right (Q.add_le_add hpot0 (Q.le_refl _)) hre
      exact Q.le_trans hlhs (Q.add_le_add hih hstep_re)

/-- Symmetric Theorem 15b (Multi-Value MPG Monotonicity and Telescoping for Min's Strategy):
    Along ANY play following `cert.sigmaMin`, `cert.nu (play t)` is non-increasing and telescopes from above. -/
theorem mpg_multivalue_min_monotone_and_telescoping {V : Nat} (G : MPG V)
    (cert : MPGSaddleCert G) (play : Nat → Fin V)
    (hplay : PlayFollowsMin G cert.sigmaMin play) :
    (∀ t1 t2 : Nat, t1 ≤ t2 → cert.nu (play t2) ≤q cert.nu (play t1)) ∧
    (∀ t0 K : Nat, (∀ k ≤ K, cert.nu (play (t0 + k)) ≈ cert.nu (play t0)) →
      playSum G play t0 K ≤q
        (Q.ofNat K *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K))))) := by
  have hstep : ∀ t : Nat, cert.nu (play (t + 1)) ≤q cert.nu (play t) := by
    intro t
    have ⟨hedge, hmin⟩ := hplay t
    cases hm : G.isMax (play t)
    · rw [hmin hm]; exact Q.le_of_eqv (cert.min_strat_nu (play t) hm)
    · exact cert.max_nu_le (play t) (play (t + 1)) hm hedge
  constructor
  · intro t1 t2 hle
    have haux : ∀ d : Nat, cert.nu (play (t1 + d)) ≤q cert.nu (play t1) := by
      intro d
      induction d with
      | zero => exact Q.le_refl _
      | succ d' ih => exact Q.le_trans (hstep (t1 + d')) ih
    have hd : t1 + (t2 - t1) = t2 := Nat.add_sub_of_le hle
    rw [← hd]; exact haux (t2 - t1)
  · intro t0 K hconst
    induction K with
    | zero =>
      have hzero : Q.ofNat 0 *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + 0))) ≈ Q.zero := by
        have hsub : cert.phi (play t0) -q cert.phi (play (t0 + 0)) ≈ Q.zero := by
          simp only [Nat.add_zero, Q.sub, Q.add, Q.neg, Q.eqv, Q.zero]; grind
        have hmul : Q.ofNat 0 *q cert.nu (play t0) ≈ Q.zero := Q.zero_mul _
        exact Q.eqv_trans (Q.add_congr hmul hsub) (Q.add_zero Q.zero)
      exact Q.le_of_eqv hzero.symm
    | succ K' ih =>
      have hih := ih (fun k hk => hconst k (Nat.le_succ_of_le hk))
      have heq1 : cert.nu (play (t0 + K')) ≈ cert.nu (play t0) := hconst K' (Nat.le_succ K')
      have heq2 : cert.nu (play (t0 + K' + 1)) ≈ cert.nu (play (t0 + K')) :=
        Q.eqv_trans (hconst (K' + 1) (Nat.le_refl _)) heq1.symm
      have ⟨hedge, hmin⟩ := hplay (t0 + K')
      have hpot : G.weight (play (t0 + K')) (play (t0 + K' + 1)) +q cert.phi (play (t0 + K' + 1)) -q cert.phi (play (t0 + K')) ≤q
          cert.nu (play (t0 + K')) := by
        cases hm : G.isMax (play (t0 + K'))
        · rw [hmin hm]; exact cert.min_strat_pot _ hm
        · exact cert.max_same_level_pot _ _ hm hedge heq2
      have hpot0 : G.weight (play (t0 + K')) (play (t0 + K' + 1)) +q cert.phi (play (t0 + K' + 1)) -q cert.phi (play (t0 + K')) ≤q
          cert.nu (play t0) := Q.le_of_eqv_right hpot heq1
      have hstep_re : G.weight (play (t0 + K')) (play (t0 + K' + 1)) ≤q
          (cert.nu (play t0) +q (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1)))) := by
        have hre : G.weight (play (t0 + K')) (play (t0 + K' + 1)) ≈
            (G.weight (play (t0 + K')) (play (t0 + K' + 1)) +q cert.phi (play (t0 + K' + 1)) -q cert.phi (play (t0 + K'))) +q
            (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1))) := by
          have h1 : ∀ a b c : Q, a ≈ ((a +q b) -q c) +q (c -q b) := fun a b c => by
            simp only [Q.eqv, Q.add, Q.sub, Q.neg]; grind
          exact h1 _ _ _
        exact Q.le_of_eqv_left hre (Q.add_le_add hpot0 (Q.le_refl _))
      have hrhs : (Q.ofNat K' *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K')))) +q
          (cert.nu (play t0) +q (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1)))) ≤q
          Q.ofNat (K' + 1) *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K' + 1))) := by
        have heq : (Q.ofNat K' *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K')))) +q
            (cert.nu (play t0) +q (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1)))) ≈
            Q.ofNat (K' + 1) *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K' + 1))) := by
          have hmul : Q.ofNat K' *q cert.nu (play t0) +q cert.nu (play t0) ≈
              Q.ofNat (K' + 1) *q cert.nu (play t0) := by
            simp only [Q.ofNat, Q.eqv, Q.mul, Q.add]
            have hnat : ((K' + 1 : Nat) : Int) = (K' : Int) + 1 := Int.natCast_succ K'
            rw [hnat]; grind
          have h1 : (Q.ofNat K' *q cert.nu (play t0) +q (cert.phi (play t0) -q cert.phi (play (t0 + K')))) +q
              (cert.nu (play t0) +q (cert.phi (play (t0 + K')) -q cert.phi (play (t0 + K' + 1)))) ≈
              (Q.ofNat K' *q cert.nu (play t0) +q cert.nu (play t0)) +q
              (cert.phi (play t0) -q cert.phi (play (t0 + K' + 1))) := by
            have ha : ∀ a b c d e : Q, (a +q (b -q c)) +q (d +q (c -q e)) ≈ (a +q d) +q (b -q e) :=
              fun a b c d e => by simp only [Q.eqv, Q.add, Q.sub, Q.neg]; grind
            exact ha _ _ _ _ _
          exact Q.eqv_trans h1 (Q.add_congr hmul (Q.eqv_refl _))
        exact Q.le_of_eqv heq
      unfold playSum
      exact Q.le_trans (Q.add_le_add hih hstep_re) hrhs

private instance (a b : Q) : Decidable (a ≤q b) :=
  inferInstanceAs (Decidable (a.num * b.den ≤ b.num * a.den))

private instance (a b : Q) : Decidable (a <q b) :=
  inferInstanceAs (Decidable (a.num * b.den < b.num * a.den))

/-- Helper: Any function `f : Fin V -> Q` attains a global upper bound `U` and lower bound `L`. -/
private theorem fin_vec_bounded {V : Nat} (f : Fin V → Q) :
    ∃ L U : Q, ∀ v : Fin V, L ≤q f v ∧ f v ≤q U := by
  induction V with
  | zero => exact ⟨Q.zero, Q.zero, fun v => False.elim (Nat.not_lt_zero v.val v.isLt)⟩
  | succ k ih =>
    rcases ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) with ⟨L, U, hLU⟩
    let top := f ⟨k, Nat.lt_succ_self k⟩
    by_cases hL : L ≤q top
    · by_cases hU : top ≤q U
      · refine ⟨L, U, fun v => ?_⟩
        by_cases hv : v.val < k
        · exact hLU ⟨v.val, hv⟩
        · have heq : v = ⟨k, Nat.lt_succ_self k⟩ := Fin.ext (by have := v.isLt; show v.val = k; omega)
          rw [heq]; exact ⟨hL, hU⟩
      · refine ⟨L, top, fun v => ?_⟩
        have hUt : U ≤q top := by unfold Q.le at hU ⊢; omega
        by_cases hv : v.val < k
        · exact ⟨(hLU ⟨v.val, hv⟩).1, Q.le_trans (hLU ⟨v.val, hv⟩).2 hUt⟩
        · have heq : v = ⟨k, Nat.lt_succ_self k⟩ := Fin.ext (by have := v.isLt; show v.val = k; omega)
          rw [heq]; exact ⟨hL, Q.le_refl _⟩
    · have htL : top ≤q L := by unfold Q.le at hL ⊢; omega
      by_cases hU : top ≤q U
      · refine ⟨top, U, fun v => ?_⟩
        by_cases hv : v.val < k
        · exact ⟨Q.le_trans htL (hLU ⟨v.val, hv⟩).1, (hLU ⟨v.val, hv⟩).2⟩
        · have heq : v = ⟨k, Nat.lt_succ_self k⟩ := Fin.ext (by have := v.isLt; show v.val = k; omega)
          rw [heq]; exact ⟨Q.le_refl _, hU⟩
      · refine ⟨top, top, fun v => ?_⟩
        have hUt : U ≤q top := by unfold Q.le at hU ⊢; omega
        by_cases hv : v.val < k
        · exact ⟨Q.le_trans htL (hLU ⟨v.val, hv⟩).1, Q.le_trans (hLU ⟨v.val, hv⟩).2 hUt⟩
        · have heq : v = ⟨k, Nat.lt_succ_self k⟩ := Fin.ext (by have := v.isLt; show v.val = k; omega)
          rw [heq]; exact ⟨Q.le_refl _, Q.le_refl _⟩

/-- Count how many vertices `v : Fin V` satisfy `x <q f v`. -/
private def countAbove : (V : Nat) → (Fin V → Q) → Q → Nat
  | 0, _, _ => 0
  | V + 1, f, x =>
    countAbove V (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) x +
    (if x <q f ⟨V, Nat.lt_succ_self V⟩ then 1 else 0)

private theorem countAbove_anti {V : Nat} (f : Fin V → Q) {a b : Q} (hab : a <q b) :
    countAbove V f b ≤ countAbove V f a := by
  induction V with
  | zero => unfold countAbove; exact Nat.le_refl 0
  | succ k ih =>
    unfold countAbove
    have h1 := ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    split <;> split
    · omega
    · exfalso
      exact ‹¬ (a <q f ⟨k, Nat.lt_succ_self k⟩)› (Q.lt_of_lt_of_le hab (Q.le_of_lt ‹_›))
    · omega
    · omega

private theorem countAbove_strict_decrease {V : Nat} (f : Fin V → Q) {x y : Q}
    (hxy : x <q y) (hy_in : ∃ v : Fin V, f v ≈ y) :
    countAbove V f y < countAbove V f x := by
  induction V with
  | zero => rcases hy_in with ⟨v, _⟩; exact False.elim (Nat.not_lt_zero v.val v.isLt)
  | succ k ih =>
    unfold countAbove
    rcases hy_in with ⟨v, hv⟩
    by_cases hvk : v.val < k
    · have h1 := ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) ⟨⟨v.val, hvk⟩, hv⟩
      split <;> split
      · omega
      · exfalso; exact ‹¬ (x <q f ⟨k, Nat.lt_succ_self k⟩)› (Q.lt_of_lt_of_le hxy (Q.le_of_lt ‹_›))
      · omega
      · omega
    · have heq : v = ⟨k, Nat.lt_succ_self k⟩ := Fin.ext (by have := v.isLt; show v.val = k; omega)
      rw [heq] at hv
      have hrest := countAbove_anti (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) hxy
      have hnot : ¬ (y <q f ⟨k, Nat.lt_succ_self k⟩) := fun h =>
        Q.not_lt_of_le (Q.le_of_eqv hv) h
      have hlt_x : x <q f ⟨k, Nat.lt_succ_self k⟩ := Q.lt_of_lt_of_le hxy (Q.le_of_eqv hv.symm)
      rw [iteF hnot, iteT hlt_x]
      omega

/-- Theorem 16 (Finite-State Value Stabilization for Multi-Value MPGs):
    Any non-decreasing sequence `t ↦ nu (play t)` over a finite vertex set `Fin V` stabilizes
    at some finite index `T0` (`∀ t >= T0, nu (play t) ≈ nu (play T0)`). -/
theorem mpg_multivalue_finite_stabilization {V : Nat} (nu : Fin V → Q) (play : Nat → Fin V)
    (hmono : ∀ t1 t2 : Nat, t1 ≤ t2 → nu (play t1) ≤q nu (play t2)) :
    ∃ T0 : Nat, ∀ t : Nat, T0 ≤ t → nu (play t) ≈ nu (play T0) := by
  -- Strong induction on `countAbove V nu (nu (play t))`!
  have haux : ∀ c : Nat, ∀ t0 : Nat, countAbove V nu (nu (play t0)) ≤ c →
      ∃ T0 : Nat, t0 ≤ T0 ∧ ∀ t : Nat, T0 ≤ t → nu (play t) ≈ nu (play T0) := by
    intro c
    induction c with
    | zero =>
      intro t0 hc0
      refine ⟨t0, Nat.le_refl t0, fun t ht => ?_⟩
      have hle := hmono t0 t ht
      by_cases hlt : nu (play t0) <q nu (play t)
      · have hdec := countAbove_strict_decrease nu hlt ⟨play t, Q.eqv_refl _⟩
        omega
      · exact Q.eqv_of_le_le (by unfold Q.le Q.lt at *; omega) hle
    | succ c' ih =>
      intro t0 hc
      by_cases hjump : ∃ t1 : Nat, t0 ≤ t1 ∧ nu (play t0) <q nu (play t1)
      · rcases hjump with ⟨t1, ht1, hlt⟩
        have hdec := countAbove_strict_decrease nu hlt ⟨play t1, Q.eqv_refl _⟩
        rcases ih t1 (by omega) with ⟨T0, hT0, hstab⟩
        exact ⟨T0, Nat.le_trans ht1 hT0, hstab⟩
      · refine ⟨t0, Nat.le_refl t0, fun t ht => ?_⟩
        have hle := hmono t0 t ht
        have hnot : ¬ (nu (play t0) <q nu (play t)) := fun h => hjump ⟨t, ht, h⟩
        exact Q.eqv_of_le_le (by unfold Q.le Q.lt at *; omega) hle
  rcases haux (countAbove V nu (nu (play 0))) 0 (Nat.le_refl _) with ⟨T0, _, hstab⟩
  exact ⟨T0, hstab⟩

/-- Helper: `playSum G play 0 (T0 + K) ≈ playSum G play 0 T0 +q playSum G play T0 K`. -/
private theorem playSum_split {V : Nat} (G : MPG V) (play : Nat → Fin V) (T0 K : Nat) :
    playSum G play 0 (T0 + K) ≈ playSum G play 0 T0 +q playSum G play T0 K := by
  induction K with
  | zero =>
    unfold playSum; exact (Q.add_zero _).symm
  | succ K' ih =>
    have h1 : T0 + (K' + 1) = (T0 + K') + 1 := by omega
    rw [h1]
    change playSum G play 0 (T0 + K') +q G.weight (play (0 + (T0 + K'))) (play (0 + (T0 + K') + 1)) ≈
      playSum G play 0 T0 +q (playSum G play T0 K' +q G.weight (play (T0 + K')) (play (T0 + K' + 1)))
    have h0 : 0 + (T0 + K') = T0 + K' := Nat.zero_add _
    rw [h0]
    exact Q.eqv_trans (Q.add_congr ih (Q.eqv_refl _)) (Q.add_assoc _ _ _)

/-- Helper: Archimedean bound in `Q`: for any `C : Q` and `eps > 0`, there exists `N >= 1`
    such that `C <= T * eps` for all `T >= N`. -/
private theorem q_archimedean (C eps : Q) (heps : Q.zero <q eps) :
    ∃ N : Nat, 1 ≤ N ∧ ∀ T : Nat, N ≤ T → C ≤q Q.ofNat T *q eps := by
  have heps_num : 0 < eps.num := (Q.pos_iff eps).mp heps
  let raw : Int := if C.num * eps.den ≤ 0 then 1 else C.num * eps.den + 1
  let N : Nat := Int.toNat raw
  have hraw_pos : 1 ≤ raw := by
    dsimp only [raw]; split <;> omega
  have hN1 : 1 ≤ N := by
    dsimp only [N]; omega
  refine ⟨N, hN1, fun T hT => ?_⟩
  simp only [Q.le, Q.ofNat, Q.mul]
  have hCden : 0 < C.den := C.den_pos
  have hraw_le : C.num * eps.den ≤ raw := by
    dsimp only [raw]; split <;> omega
  have hraw_nat : raw = (N : Int) := by
    dsimp only [N]; omega
  have hT_ge : (N : Int) ≤ (T : Int) := by omega
  have h1 : C.num * eps.den ≤ (T : Int) := by omega
  have h2 : (T : Int) ≤ (T : Int) * eps.num := by
    have : (1 : Int) ≤ eps.num := by omega
    have hm := Int.mul_le_mul_of_nonneg_left this (by omega : (0 : Int) ≤ (T : Int))
    omega
  have h3 : C.num * eps.den ≤ (T : Int) * eps.num := Int.le_trans h1 h2
  have h4 : (C.num * eps.den) * 1 ≤ ((T : Int) * eps.num) * C.den := by
    have hT0 : 0 ≤ (T : Int) * eps.num := Int.mul_nonneg (by omega) (by omega)
    have hm := Int.mul_le_mul_of_nonneg_left (by omega : (1 : Int) ≤ C.den) hT0
    omega
  grind

/-- Theorem 17 (Multi-Value MPG Infinite-Play `liminf >= nu(v_0)` Soundness):
    Under Max's strategy `cert.sigmaMax`, for EVERY play starting at `v_0` and EVERY `eps > 0`,
    there exists `N0 >= 1` such that for ALL `T >= N0`,
    `T * (cert.nu v_0 - eps) <= playSum G play 0 T` (i.e. empirical mean `>= nu(v_0) - eps`). -/
theorem mpg_multivalue_infinite_liminf_bound {V : Nat} (G : MPG V)
    (cert : MPGSaddleCert G) (play : Nat → Fin V)
    (hplay : PlayFollowsMax G cert.sigmaMax play)
    (eps : Q) (heps : Q.zero <q eps) :
    ∃ N0 : Nat, 1 ≤ N0 ∧ ∀ T : Nat, N0 ≤ T →
      Q.ofNat T *q (cert.nu (play 0) -q eps) ≤q playSum G play 0 T := by
  have ⟨hmono, htele⟩ := mpg_multivalue_max_monotone_and_telescoping G cert play hplay
  rcases mpg_multivalue_finite_stabilization cert.nu play hmono with ⟨T0, hstab⟩
  rcases fin_vec_bounded cert.phi with ⟨phiL, phiU, hphi⟩
  -- Let C_const = T0 * nu(play 0) - playSum 0 T0 + (phiU - phiL) (bounds the finite prefix + potential swing!)
  let Cconst : Q := (Q.ofNat T0 *q cert.nu (play 0) -q playSum G play 0 T0) +q (phiU -q phiL)
  rcases q_archimedean Cconst eps heps with ⟨N1, hN1, harch⟩
  refine ⟨T0 + N1, by omega, fun T hT => ?_⟩
  let K := T - T0
  have hTK : T0 + K = T := by omega
  have hconst_K : ∀ k ≤ K, cert.nu (play (T0 + k)) ≈ cert.nu (play T0) :=
    fun k _ => hstab (T0 + k) (by omega)
  have htel := htele T0 K hconst_K
  have hnu_ge : cert.nu (play 0) ≤q cert.nu (play T0) := hmono 0 T0 (Nat.zero_le T0)
  have hKnu : Q.ofNat K *q cert.nu (play 0) ≤q Q.ofNat K *q cert.nu (play T0) :=
    Q.mul_le_mul_of_nonneg_left (by simp only [Q.ofNat, Q.le, Q.zero]; omega) hnu_ge
  have hphi_swing : (phiL -q phiU) ≤q (cert.phi (play T0) -q cert.phi (play (T0 + K))) := by
    have h1 := (hphi (play T0)).1
    have h2 := (hphi (play (T0 + K))).2
    simp only [Q.le, Q.sub, Q.add, Q.neg] at h1 h2 ⊢
    have := phiL.den_pos; have := phiU.den_pos; have := (cert.phi (play T0)).den_pos
    have := (cert.phi (play (T0 + K))).den_pos
    have m1 := Int.mul_le_mul_of_nonneg_right h1 (Int.mul_nonneg (by omega : 0 ≤ phiU.den) (by omega : 0 ≤ (cert.phi (play (T0 + K))).den))
    have m2 := Int.mul_le_mul_of_nonneg_right h2 (Int.mul_nonneg (by omega : 0 ≤ phiL.den) (by omega : 0 ≤ (cert.phi (play T0)).den))
    grind
  have hsplit := playSum_split G play T0 K
  rw [hTK] at hsplit
  have hC := harch T (by omega)
  have hsub_sum : Q.ofNat K *q cert.nu (play 0) +q (phiL -q phiU) ≤q playSum G play T0 K :=
    Q.le_trans (Q.add_le_add hKnu hphi_swing) htel
  have hpref : (Q.ofNat T0 *q cert.nu (play 0) -q Q.ofNat T *q eps) ≤q playSum G play 0 T0 +q (phiL -q phiU) := by
    dsimp only [Cconst] at hC
    have hstep1 : ((Q.ofNat T0 *q cert.nu (play 0) -q playSum G play 0 T0) +q (phiU -q phiL)) +q
        (playSum G play 0 T0 +q (phiL -q phiU) -q Q.ofNat T *q eps) ≤q
        Q.ofNat T *q eps +q (playSum G play 0 T0 +q (phiL -q phiU) -q Q.ofNat T *q eps) :=
      Q.add_le_add hC (Q.le_refl _)
    have hl : Q.ofNat T0 *q cert.nu (play 0) -q Q.ofNat T *q eps ≈
        ((Q.ofNat T0 *q cert.nu (play 0) -q playSum G play 0 T0) +q (phiU -q phiL)) +q
        (playSum G play 0 T0 +q (phiL -q phiU) -q Q.ofNat T *q eps) := by
      have ha : ∀ a b c d e : Q, a -q e ≈ ((a -q b) +q (c -q d)) +q ((b +q (d -q c)) -q e) :=
        fun a b c d e => by simp only [Q.eqv, Q.sub, Q.add, Q.neg]; grind
      exact ha _ _ _ _ _
    have hr : Q.ofNat T *q eps +q (playSum G play 0 T0 +q (phiL -q phiU) -q Q.ofNat T *q eps) ≈
        playSum G play 0 T0 +q (phiL -q phiU) := by
      have ha : ∀ a b : Q, a +q (b -q a) ≈ b := fun a b => by simp only [Q.eqv, Q.sub, Q.add, Q.neg]; grind
      exact ha _ _
    exact Q.le_of_eqv_left hl (Q.le_of_eqv_right hstep1 hr)
  have hfinal_le : (Q.ofNat T0 *q cert.nu (play 0) -q Q.ofNat T *q eps) +q (Q.ofNat K *q cert.nu (play 0)) ≤q
      playSum G play 0 T0 +q playSum G play T0 K := by
    have h1 := Q.add_le_add hpref (Q.le_refl (Q.ofNat K *q cert.nu (play 0)))
    have hre : (playSum G play 0 T0 +q (phiL -q phiU)) +q Q.ofNat K *q cert.nu (play 0) ≈
        playSum G play 0 T0 +q (Q.ofNat K *q cert.nu (play 0) +q (phiL -q phiU)) := by
      have ha : ∀ a b c : Q, (a +q b) +q c ≈ a +q (c +q b) := fun a b c => by simp only [Q.eqv, Q.add]; grind
      exact ha _ _ _
    exact Q.le_trans (Q.le_of_eqv_right h1 hre) (Q.add_le_add (Q.le_refl _) hsub_sum)
  have hlhs_eq : Q.ofNat T *q (cert.nu (play 0) -q eps) ≈
      (Q.ofNat T0 *q cert.nu (play 0) -q Q.ofNat T *q eps) +q (Q.ofNat K *q cert.nu (play 0)) := by
    have hT_int : (T : Int) = (T0 : Int) + (K : Int) := by omega
    simp only [Q.ofNat, Q.eqv, Q.mul, Q.sub, Q.add, Q.neg]
    rw [hT_int]; grind
  exact Q.le_of_eqv_left hlhs_eq (Q.le_of_eqv_right hfinal_le hsplit.symm)

/-- Theorem 18 (Multi-Value MPG Infinite-Play `limsup <= nu(v_0)` Soundness):
    Symmetrically, under Min's strategy `cert.sigmaMin`, for EVERY play starting at `v_0` and
    EVERY `eps > 0`, there exists `N0 >= 1` such that for ALL `T >= N0`,
    `playSum G play 0 T <= T * (cert.nu v_0 + eps)`. -/
theorem mpg_multivalue_infinite_limsup_bound {V : Nat} (G : MPG V)
    (cert : MPGSaddleCert G) (play : Nat → Fin V)
    (hplay : PlayFollowsMin G cert.sigmaMin play)
    (eps : Q) (heps : Q.zero <q eps) :
    ∃ N0 : Nat, 1 ≤ N0 ∧ ∀ T : Nat, N0 ≤ T →
      playSum G play 0 T ≤q Q.ofNat T *q (cert.nu (play 0) +q eps) := by
  have ⟨hmono, htele⟩ := mpg_multivalue_min_monotone_and_telescoping G cert play hplay
  -- Apply finite stabilization to `-nu` (which is non-decreasing!)
  have hmono_neg : ∀ t1 t2 : Nat, t1 ≤ t2 → Q.neg (cert.nu (play t1)) ≤q Q.neg (cert.nu (play t2)) := by
    intro t1 t2 hle
    have h := hmono t1 t2 hle
    simp only [Q.le, Q.neg] at h ⊢; grind
  rcases mpg_multivalue_finite_stabilization (fun v => Q.neg (cert.nu v)) play hmono_neg with ⟨T0, hstab_neg⟩
  have hstab : ∀ t : Nat, T0 ≤ t → cert.nu (play t) ≈ cert.nu (play T0) := by
    intro t ht
    have h := hstab_neg t ht
    simp only [Q.eqv, Q.neg] at h ⊢; grind
  rcases fin_vec_bounded cert.phi with ⟨phiL, phiU, hphi⟩
  let Cconst : Q := (playSum G play 0 T0 -q Q.ofNat T0 *q cert.nu (play 0)) +q (phiU -q phiL)
  rcases q_archimedean Cconst eps heps with ⟨N1, hN1, harch⟩
  refine ⟨T0 + N1, by omega, fun T hT => ?_⟩
  let K := T - T0
  have hTK : T0 + K = T := by omega
  have htel := htele T0 K (fun k _ => hstab (T0 + k) (by omega))
  have hnu_le : cert.nu (play T0) ≤q cert.nu (play 0) := hmono 0 T0 (Nat.zero_le T0)
  have hKnu : Q.ofNat K *q cert.nu (play T0) ≤q Q.ofNat K *q cert.nu (play 0) :=
    Q.mul_le_mul_of_nonneg_left (by simp only [Q.ofNat, Q.le, Q.zero]; omega) hnu_le
  have hphi_swing : (cert.phi (play T0) -q cert.phi (play (T0 + K))) ≤q (phiU -q phiL) := by
    have h1 := (hphi (play T0)).2
    have h2 := (hphi (play (T0 + K))).1
    simp only [Q.le, Q.sub, Q.add, Q.neg] at h1 h2 ⊢
    have := phiL.den_pos; have := phiU.den_pos; have := (cert.phi (play T0)).den_pos
    have := (cert.phi (play (T0 + K))).den_pos
    have m1 := Int.mul_le_mul_of_nonneg_right h1 (Int.mul_nonneg (by omega : 0 ≤ phiL.den) (by omega : 0 ≤ (cert.phi (play (T0 + K))).den))
    have m2 := Int.mul_le_mul_of_nonneg_right h2 (Int.mul_nonneg (by omega : 0 ≤ phiU.den) (by omega : 0 ≤ (cert.phi (play T0)).den))
    grind
  have hsplit := playSum_split G play T0 K
  rw [hTK] at hsplit
  have hC := harch T (by omega)
  have hsub_sum : playSum G play T0 K ≤q Q.ofNat K *q cert.nu (play 0) +q (phiU -q phiL) :=
    Q.le_trans htel (Q.add_le_add hKnu hphi_swing)
  have hpref : playSum G play 0 T0 +q (phiU -q phiL) ≤q (Q.ofNat T0 *q cert.nu (play 0) +q Q.ofNat T *q eps) := by
    dsimp only [Cconst] at hC
    have hstep1 := Q.add_le_add hC (Q.le_refl (Q.ofNat T0 *q cert.nu (play 0)))
    have hl : playSum G play 0 T0 +q (phiU -q phiL) ≈
        ((playSum G play 0 T0 -q Q.ofNat T0 *q cert.nu (play 0)) +q (phiU -q phiL)) +q
        Q.ofNat T0 *q cert.nu (play 0) := by
      have ha : ∀ a b c : Q, a +q c ≈ ((a -q b) +q c) +q b := fun a b c => by
        simp only [Q.eqv, Q.sub, Q.add, Q.neg]; grind
      exact ha _ _ _
    have hr : Q.ofNat T *q eps +q Q.ofNat T0 *q cert.nu (play 0) ≈
        Q.ofNat T0 *q cert.nu (play 0) +q Q.ofNat T *q eps := Q.add_comm _ _
    exact Q.le_of_eqv_left hl (Q.le_of_eqv_right hstep1 hr)
  have hfinal_le : playSum G play 0 T0 +q playSum G play T0 K ≤q
      (Q.ofNat T0 *q cert.nu (play 0) +q Q.ofNat T *q eps) +q (Q.ofNat K *q cert.nu (play 0)) := by
    have h1 := Q.add_le_add (Q.le_refl (playSum G play 0 T0)) hsub_sum
    have hre : playSum G play 0 T0 +q (Q.ofNat K *q cert.nu (play 0) +q (phiU -q phiL)) ≈
        (playSum G play 0 T0 +q (phiU -q phiL)) +q Q.ofNat K *q cert.nu (play 0) := by
      have ha : ∀ a b c : Q, a +q (b +q c) ≈ (a +q c) +q b := fun a b c => by simp only [Q.eqv, Q.add]; grind
      exact ha _ _ _
    exact Q.le_trans (Q.le_of_eqv_right h1 hre) (Q.add_le_add hpref (Q.le_refl _))
  have hrhs_eq : (Q.ofNat T0 *q cert.nu (play 0) +q Q.ofNat T *q eps) +q (Q.ofNat K *q cert.nu (play 0)) ≈
      Q.ofNat T *q (cert.nu (play 0) +q eps) := by
    have hT_int : (T : Int) = (T0 : Int) + (K : Int) := by omega
    simp only [Q.ofNat, Q.eqv, Q.mul, Q.add]
    rw [hT_int]; grind
  exact Q.le_of_eqv_left hsplit (Q.le_of_eqv_right hfinal_le hrhs_eq)

/-- Build the canonical infinite play generated by pairing `sigmaMax` against `sigmaMin` from `v0`. -/
def inducedPlay {V : Nat} (G : MPG V) (sigmaMax sigmaMin : Fin V → Fin V) (v0 : Fin V) : Nat → Fin V
  | 0 => v0
  | t + 1 =>
    let u := inducedPlay G sigmaMax sigmaMin v0 t
    if G.isMax u = true then sigmaMax u else sigmaMin u

/-- Theorem 19 (Global Multi-Value MPG Saddle Uniqueness):
    If `cert1` and `cert2` are ANY two valid multi-value saddle certificates for the same game `G`,
    then `cert1.nu v ≈ cert2.nu v` for EVERY vertex `v : Fin V`! -/
theorem mpg_multivalue_saddle_uniqueness {V : Nat} (G : MPG V)
    (cert1 cert2 : MPGSaddleCert G) (v0 : Fin V) :
    cert1.nu v0 ≈ cert2.nu v0 := by
  have hle : ∀ c1 c2 : MPGSaddleCert G, c1.nu v0 ≤q c2.nu v0 := by
    intro c1 c2
    by_cases h : c1.nu v0 ≤q c2.nu v0
    · exact h
    · exfalso
      have hgt : c2.nu v0 <q c1.nu v0 := by unfold Q.le Q.lt at *; omega
      let eps : Q := (⟨1, 3, by decide⟩ : Q) *q (c1.nu v0 -q c2.nu v0)
      have heps : Q.zero <q eps := by
        dsimp only [eps]
        apply Q.mul_pos (by simp only [Q.lt, Q.zero]; decide)
        simp only [Q.lt, Q.sub, Q.add, Q.neg, Q.zero] at hgt ⊢; grind
      let play := inducedPlay G c1.sigmaMax c2.sigmaMin v0
      have hplay_max : PlayFollowsMax G c1.sigmaMax play := by
        intro t
        have hstep : play (t + 1) =
            if G.isMax (play t) = true then c1.sigmaMax (play t) else c2.sigmaMin (play t) := rfl
        rw [hstep]
        cases hm : G.isMax (play t)
        · rw [iteF (by decide : false ≠ true)]
          exact ⟨c2.min_strat_edge _ hm, fun h => Bool.noConfusion h⟩
        · rw [iteT (rfl : true = true)]
          exact ⟨c1.max_strat_edge _ hm, fun _ => rfl⟩
      have hplay_min : PlayFollowsMin G c2.sigmaMin play := by
        intro t
        have hstep : play (t + 1) =
            if G.isMax (play t) = true then c1.sigmaMax (play t) else c2.sigmaMin (play t) := rfl
        rw [hstep]
        cases hm : G.isMax (play t)
        · rw [iteF (by decide : false ≠ true)]
          exact ⟨c2.min_strat_edge _ hm, fun _ => rfl⟩
        · rw [iteT (rfl : true = true)]
          exact ⟨c1.max_strat_edge _ hm, fun h => Bool.noConfusion h⟩
      rcases mpg_multivalue_infinite_liminf_bound G c1 play hplay_max eps heps with ⟨N1, hN1, h1⟩
      rcases mpg_multivalue_infinite_limsup_bound G c2 play hplay_min eps heps with ⟨N2, hN2, h2⟩
      let T := N1 + N2
      have hT1 : Q.ofNat T *q (c1.nu v0 -q eps) ≤q playSum G play 0 T := h1 T (by omega)
      have hT2 : playSum G play 0 T ≤q Q.ofNat T *q (c2.nu v0 +q eps) := h2 T (by omega)
      have hchain : Q.ofNat T *q (c1.nu v0 -q eps) ≤q Q.ofNat T *q (c2.nu v0 +q eps) :=
        Q.le_trans hT1 hT2
      have hstrict : c2.nu v0 +q eps <q c1.nu v0 -q eps := by
        have hdiff_pos : Q.zero <q (c1.nu v0 -q c2.nu v0) := by
          simp only [Q.lt, Q.sub, Q.add, Q.neg, Q.zero] at hgt ⊢; grind
        have h1' : (c1.nu v0 -q eps) -q (c2.nu v0 +q eps) ≈
            (⟨1, 3, by decide⟩ : Q) *q (c1.nu v0 -q c2.nu v0) := by
          dsimp only [eps]
          have ha : ∀ a b : Q, (a -q (⟨1, 3, by decide⟩ : Q) *q (a -q b)) -q (b +q (⟨1, 3, by decide⟩ : Q) *q (a -q b)) ≈
              (⟨1, 3, by decide⟩ : Q) *q (a -q b) := fun a b => by
            simp only [Q.eqv, Q.sub, Q.add, Q.neg, Q.mul]; grind
          exact ha _ _
        have hpos_rhs : Q.zero <q (⟨1, 3, by decide⟩ : Q) *q (c1.nu v0 -q c2.nu v0) :=
          Q.mul_pos (by simp only [Q.lt, Q.zero]; decide) hdiff_pos
        have hpos_lhs : Q.zero <q (c1.nu v0 -q eps) -q (c2.nu v0 +q eps) :=
          Q.lt_of_lt_of_le hpos_rhs (Q.le_of_eqv h1'.symm)
        simp only [Q.lt, Q.sub, Q.add, Q.neg, Q.zero] at hpos_lhs ⊢; grind
      have hcontra : Q.ofNat T *q (c2.nu v0 +q eps) <q Q.ofNat T *q (c1.nu v0 -q eps) := by
        simp only [Q.ofNat, Q.lt, Q.mul] at hstrict ⊢
        have hTp : (0 : Int) < (T : Int) := by omega
        have := Int.mul_lt_mul_of_pos_left hstrict hTp
        grind
      exact Q.not_lt_of_le hchain hcontra
  exact Q.eqv_of_le_le (hle cert1 cert2) (hle cert2 cert1)

end CertifiedOptimizationV2


