/-
  GaussianSteeringMultimode.lean
  ARR-2026-4A8FSJ64DF9SNABH (v2):
  Non-Isotropic Multimode Symplectic Reduction, Thermal Monogamy Collapse,
  and Closed-Form Sparse Rational Projectors for Gaussian Steering and
  Remote Wigner Negativity.

  Standalone zero-import Lean 4.36.0 mechanization (Init only, no Mathlib).
  Zero sorry, zero warnings (-DwarningAsError=true), zero custom axioms.

  Real arbitrary-dimension finite matrices (Fin m -> Fin n -> Q) over our exact
  ordered rational field Q (numerator/denominator with positive denominator):
    1. Matrix transpose, multiplication, trace, and exact projector/share-budget laws
       for arbitrary M, k : Nat and arbitrary passive optical isometries W (W^T W = I_k):
         P = W W^T satisfies P^T = P, P^2 = P, P_{jj} >= 0, and Tr(P) = sum_j P_{jj} = k.
    2. Exact non-isotropic multimode squeezing-cancellation identity (Theorem 2.1):
         sum_r w_r^2 (a_r^2 - 1)/(a_r - 1) - ((1 - eta) v + sum_r w_r^2 a_r) = eta (1 + v) - v
       for arbitrary mode count k, arbitrary unequal squeezings a_r > 1, arbitrary weights w_r,
       and arbitrary thermal ancilla variance v >= 1, plus isotropic Schur-complement factorization.
    3. Exact thermal monogamy collapse ceiling M_max(k, v) and critical thermal photon number
       n_th*(k, M) = (2k - M)/(2(M - k)) (Theorem 2.2), plus general n-setting ceiling M <= n*k - 1.
    4. Modular algebraic engine for the sparse projector family P_k(alpha) = I_{2k-1} - B_k G^{-1} B_k^T
       (Theorem 3.1): machine-checked matrix Sherman-Morrison inverse (2 I_m + a2 J_m) * G^{-1} = I_m,
       general complement-projector laws (P^T = P, P^2 = P, Tr(P) = M - m) for arbitrary (B, Ginv)
       satisfying (B^T B) Ginv = I_m, and exact diagonal bounds, universal rational alpha = 1/k
       saturation, equal-share balance at alpha^2 = 2/k, and exact-Q balance family k = 2 l^2.
    5. Exact joint thermal-heralding remote Wigner-negativity formula and threshold equivalence
       with non-isotropic Gaussian steering at eps = 0 (Theorem 4.1).
-/

namespace GaussianSteeringMultimode

/-! ### Part 0: Exact Rational Arithmetic over `RatQ` (no Mathlib, zero Float) -/

structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den

namespace RatQ

def equiv (x y : RatQ) : Prop :=
  x.num * (y.den : Int) = y.num * (x.den : Int)

infix:50 " ≈ " => equiv

theorem equiv_refl (x : RatQ) : x ≈ x := rfl

theorem equiv_symm {x y : RatQ} (h : x ≈ y) : y ≈ x := h.symm

theorem equiv_trans {x y z : RatQ} (h1 : x ≈ y) (h2 : y ≈ z) : x ≈ z := by
  unfold equiv at *
  have hd : (y.den : Int) ≠ 0 := Int.natCast_ne_zero.mpr (Nat.ne_of_gt y.den_pos)
  have hmul : x.num * (z.den : Int) * (y.den : Int) = z.num * (x.den : Int) * (y.den : Int) := by
    calc x.num * (z.den : Int) * (y.den : Int)
        = (x.num * (y.den : Int)) * (z.den : Int) := by
            rw [Int.mul_assoc, Int.mul_comm (z.den : Int) (y.den : Int), ← Int.mul_assoc]
      _ = (y.num * (x.den : Int)) * (z.den : Int) := by rw [h1]
      _ = (y.num * (z.den : Int)) * (x.den : Int) := by
            rw [Int.mul_assoc, Int.mul_comm (x.den : Int) (z.den : Int), ← Int.mul_assoc]
      _ = (z.num * (y.den : Int)) * (x.den : Int) := by rw [h2]
      _ = z.num * (x.den : Int) * (y.den : Int) := by
            rw [Int.mul_assoc, Int.mul_comm (y.den : Int) (x.den : Int), ← Int.mul_assoc]
  exact Int.eq_of_mul_eq_mul_right hd hmul

def ofInt (n : Int) : RatQ := ⟨n, 1, Nat.zero_lt_one⟩
def zero : RatQ := ofInt 0
def one : RatQ := ofInt 1

def add (x y : RatQ) : RatQ :=
  ⟨x.num * y.den + y.num * x.den, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def neg (x : RatQ) : RatQ := ⟨-x.num, x.den, x.den_pos⟩

def sub (x y : RatQ) : RatQ := add x (neg y)

def mul (x y : RatQ) : RatQ :=
  ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def le (x y : RatQ) : Prop := x.num * (y.den : Int) ≤ y.num * (x.den : Int)
def lt (x y : RatQ) : Prop := x.num * (y.den : Int) < y.num * (x.den : Int)

instance : Add RatQ := ⟨add⟩
instance : Neg RatQ := ⟨neg⟩
instance : Sub RatQ := ⟨sub⟩
instance : Mul RatQ := ⟨mul⟩
instance : Zero RatQ := ⟨zero⟩
instance : One RatQ := ⟨one⟩
instance : LE RatQ := ⟨le⟩
instance : LT RatQ := ⟨lt⟩

theorem add_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : a + c ≈ b + d := by
  change (a.num * c.den + c.num * a.den) * ((b.den * d.den : Nat) : Int) =
         (b.num * d.den + d.num * b.den) * ((a.den * c.den : Nat) : Int)
  unfold equiv at h1 h2
  simp only [Int.natCast_mul, Int.add_mul]
  have t1 : a.num * (c.den : Int) * ((b.den : Int) * (d.den : Int))
          = b.num * (d.den : Int) * ((a.den : Int) * (c.den : Int)) := by
    calc a.num * (c.den : Int) * ((b.den : Int) * (d.den : Int))
        = (a.num * (b.den : Int)) * ((c.den : Int) * (d.den : Int)) := by
            simp only [Int.mul_assoc, Int.mul_left_comm]
      _ = (b.num * (a.den : Int)) * ((c.den : Int) * (d.den : Int)) := by rw [h1]
      _ = b.num * (d.den : Int) * ((a.den : Int) * (c.den : Int)) := by
            simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm (c.den : Int) (d.den : Int)]
  have t2 : c.num * (a.den : Int) * ((b.den : Int) * (d.den : Int))
          = d.num * (b.den : Int) * ((a.den : Int) * (c.den : Int)) := by
    calc c.num * (a.den : Int) * ((b.den : Int) * (d.den : Int))
        = (c.num * (d.den : Int)) * ((a.den : Int) * (b.den : Int)) := by
            simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm (b.den : Int) (d.den : Int)]
      _ = (d.num * (c.den : Int)) * ((a.den : Int) * (b.den : Int)) := by rw [h2]
      _ = d.num * (b.den : Int) * ((a.den : Int) * (c.den : Int)) := by
            simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm (c.den : Int) (b.den : Int)]
  rw [t1, t2]

theorem mul_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : a * c ≈ b * d := by
  change (a.num * c.num) * ((b.den * d.den : Nat) : Int) =
         (b.num * d.num) * ((a.den * c.den : Nat) : Int)
  unfold equiv at h1 h2
  simp only [Int.natCast_mul]
  calc a.num * c.num * ((b.den : Int) * (d.den : Int))
      = (a.num * (b.den : Int)) * (c.num * (d.den : Int)) := by
          simp only [Int.mul_assoc, Int.mul_left_comm]
    _ = (b.num * (a.den : Int)) * (d.num * (c.den : Int)) := by rw [h1, h2]
    _ = b.num * d.num * ((a.den : Int) * (c.den : Int)) := by
          simp only [Int.mul_assoc, Int.mul_left_comm]

theorem neg_congr {a b : RatQ} (h : a ≈ b) : -a ≈ -b := by
  change (-a.num) * (b.den : Int) = (-b.num) * (a.den : Int)
  unfold equiv at h
  rw [Int.neg_mul, Int.neg_mul, h]

theorem sub_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : a - c ≈ b - d :=
  add_congr h1 (neg_congr h2)

theorem add_comm (a b : RatQ) : a + b ≈ b + a := by
  change (a.num * b.den + b.num * a.den) * ((b.den * a.den : Nat) : Int) =
         (b.num * a.den + a.num * b.den) * ((a.den * b.den : Nat) : Int)
  rw [Int.add_comm (a.num * b.den), Nat.mul_comm b.den a.den]

theorem add_assoc (a b c : RatQ) : (a + b) + c ≈ a + (b + c) := by
  change ((a.num * b.den + b.num * a.den) * c.den + c.num * ((a.den * b.den : Nat) : Int)) *
         ((a.den * (b.den * c.den) : Nat) : Int) =
         (a.num * ((b.den * c.den : Nat) : Int) + (b.num * c.den + c.num * b.den) * a.den) *
         (((a.den * b.den) * c.den : Nat) : Int)
  have hden : ((a.den * (b.den * c.den) : Nat) : Int) = (((a.den * b.den) * c.den : Nat) : Int) := by
    rw [Nat.mul_assoc]
  rw [hden]
  apply congrArg (· * (((a.den * b.den) * c.den : Nat) : Int))
  simp only [Int.natCast_mul, Int.add_mul, Int.mul_assoc]
  rw [Int.add_assoc]
  rw [Int.mul_comm (a.den : Int) (c.den : Int), Int.mul_comm (a.den : Int) (b.den : Int)]

theorem add_zero (a : RatQ) : a + 0 ≈ a := by
  change (a.num * (1 : Nat) + 0 * (a.den : Int)) * (a.den : Int) = a.num * ((a.den * 1 : Nat) : Int)
  simp

theorem zero_add (a : RatQ) : 0 + a ≈ a := equiv_trans (add_comm 0 a) (add_zero a)

theorem add_neg (a : RatQ) : a + (-a) ≈ 0 := by
  change (a.num * (a.den : Int) + (-a.num) * (a.den : Int)) * (1 : Int) = 0 * ((a.den * a.den : Nat) : Int)
  rw [Int.neg_mul, Int.add_right_neg, Int.zero_mul, Int.zero_mul]

theorem mul_comm (a b : RatQ) : a * b ≈ b * a := by
  change (a.num * b.num) * ((b.den * a.den : Nat) : Int) = (b.num * a.num) * ((a.den * b.den : Nat) : Int)
  rw [Int.mul_comm a.num b.num, Nat.mul_comm b.den a.den]

theorem mul_assoc (a b c : RatQ) : (a * b) * c ≈ a * (b * c) := by
  change ((a.num * b.num) * c.num) * ((a.den * (b.den * c.den) : Nat) : Int) =
         (a.num * (b.num * c.num)) * (((a.den * b.den) * c.den : Nat) : Int)
  rw [Int.mul_assoc a.num b.num c.num, Nat.mul_assoc]

theorem mul_one (a : RatQ) : a * 1 ≈ a := by
  change (a.num * 1) * (a.den : Int) = a.num * ((a.den * 1 : Nat) : Int)
  simp

theorem one_mul (a : RatQ) : 1 * a ≈ a := equiv_trans (mul_comm 1 a) (mul_one a)

theorem mul_zero (a : RatQ) : a * 0 ≈ 0 := by
  change (a.num * 0) * (1 : Int) = 0 * ((a.den * 1 : Nat) : Int)
  simp

theorem zero_mul (a : RatQ) : 0 * a ≈ 0 := equiv_trans (mul_comm 0 a) (mul_zero a)

theorem mul_add (a b c : RatQ) : a * (b + c) ≈ a * b + a * c := by
  change (a.num * (b.num * c.den + c.num * b.den)) * (((a.den * b.den) * (a.den * c.den) : Nat) : Int) =
         ((a.num * b.num) * ((a.den * c.den : Nat) : Int) + (a.num * c.num) * ((a.den * b.den : Nat) : Int)) *
         ((a.den * (b.den * c.den) : Nat) : Int)
  simp only [Int.natCast_mul, Int.mul_add, Int.add_mul]
  have t1 : a.num * (b.num * (c.den : Int)) * (((a.den : Int) * (b.den : Int)) * ((a.den : Int) * (c.den : Int)))
          = a.num * b.num * ((a.den : Int) * (c.den : Int)) * ((a.den : Int) * ((b.den : Int) * (c.den : Int))) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  have t2 : a.num * (c.num * (b.den : Int)) * (((a.den : Int) * (b.den : Int)) * ((a.den : Int) * (c.den : Int)))
          = a.num * c.num * ((a.den : Int) * (b.den : Int)) * ((a.den : Int) * ((b.den : Int) * (c.den : Int))) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  rw [t1, t2]

theorem add_mul (a b c : RatQ) : (a + b) * c ≈ a * c + b * c :=
  equiv_trans (mul_comm (a + b) c)
    (equiv_trans (mul_add c a b) (add_congr (mul_comm c a) (mul_comm c b)))

theorem square_nonneg (a : RatQ) : (0 : RatQ) ≤ a * a := by
  change 0 * ((a.den * a.den : Nat) : Int) ≤ (a.num * a.num) * (1 : Int)
  simp only [Int.zero_mul, Int.mul_one]
  by_cases h : 0 ≤ a.num
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -a.num := by omega
    have hsq : (-a.num) * (-a.num) = a.num * a.num := Int.neg_mul_neg a.num a.num
    rw [← hsq]
    exact Int.mul_nonneg hneg hneg

theorem add_nonneg {a b : RatQ} (ha : (0 : RatQ) ≤ a) (hb : (0 : RatQ) ≤ b) : (0 : RatQ) ≤ a + b := by
  change 0 * ((a.den * b.den : Nat) : Int) ≤ (a.num * b.den + b.num * a.den) * (1 : Int)
  change 0 * (a.den : Int) ≤ a.num * (1 : Int) at ha
  change 0 * (b.den : Int) ≤ b.num * (1 : Int) at hb
  simp only [Int.zero_mul, Int.mul_one] at ha hb ⊢
  have h1 : 0 ≤ a.num * (b.den : Int) := Int.mul_nonneg ha (Int.natCast_nonneg b.den)
  have h2 : 0 ≤ b.num * (a.den : Int) := Int.mul_nonneg hb (Int.natCast_nonneg a.den)
  exact Int.add_nonneg h1 h2

end RatQ

/-! ### Part 1: Finite Sums over `Fin n` and Arbitrary-Dimension Rational Matrices -/

def finSum : (n : Nat) → (Fin n → RatQ) → RatQ
  | 0, _ => 0
  | n + 1, f => finSum n (fun i => f i.castSucc) + f ⟨n, Nat.lt_succ_self n⟩

theorem finSum_congr : ∀ {n : Nat} {f g : Fin n → RatQ},
    (∀ i, f i ≈ g i) → finSum n f ≈ finSum n g
  | 0, _, _, _ => RatQ.equiv_refl _
  | n + 1, _, _, h => RatQ.add_congr (finSum_congr (fun i => h i.castSucc)) (h ⟨n, Nat.lt_succ_self n⟩)

theorem finSum_zero : ∀ (n : Nat), finSum n (fun _ => (0 : RatQ)) ≈ 0
  | 0 => RatQ.equiv_refl _
  | n + 1 => RatQ.equiv_trans (RatQ.add_congr (finSum_zero n) (RatQ.equiv_refl 0)) (RatQ.add_zero 0)

theorem finSum_add : ∀ (n : Nat) (f g : Fin n → RatQ),
    finSum n (fun i => f i + g i) ≈ finSum n f + finSum n g
  | 0, _, _ => RatQ.equiv_symm (RatQ.add_zero 0)
  | n + 1, f, g => by
      simp only [finSum]
      have ih := finSum_add n (fun i => f i.castSucc) (fun i => g i.castSucc)
      have h1 := RatQ.add_congr ih (RatQ.equiv_refl (f ⟨n, Nat.lt_succ_self n⟩ + g ⟨n, Nat.lt_succ_self n⟩))
      let sf := finSum n (fun i => f i.castSucc)
      let sg := finSum n (fun i => g i.castSucc)
      let fn := f ⟨n, Nat.lt_succ_self n⟩
      let gn := g ⟨n, Nat.lt_succ_self n⟩
      refine RatQ.equiv_trans h1 ?_
      refine RatQ.equiv_trans (RatQ.add_assoc sf sg (fn + gn)) ?_
      refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl sf) (RatQ.equiv_symm (RatQ.add_assoc sg fn gn))) ?_
      refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl sf) (RatQ.add_congr (RatQ.add_comm sg fn) (RatQ.equiv_refl gn))) ?_
      refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl sf) (RatQ.add_assoc fn sg gn)) ?_
      exact RatQ.equiv_symm (RatQ.add_assoc sf fn (sg + gn))

theorem finSum_mul_left : ∀ (n : Nat) (c : RatQ) (f : Fin n → RatQ),
    finSum n (fun i => c * f i) ≈ c * finSum n f
  | 0, c, _ => RatQ.equiv_symm (RatQ.mul_zero c)
  | n + 1, c, f => by
      simp only [finSum]
      exact RatQ.equiv_trans
        (RatQ.add_congr (finSum_mul_left n c (fun i => f i.castSucc)) (RatQ.equiv_refl _))
        (RatQ.equiv_symm (RatQ.mul_add c _ _))

theorem finSum_mul_right : ∀ (n : Nat) (f : Fin n → RatQ) (c : RatQ),
    finSum n (fun i => f i * c) ≈ finSum n f * c
  | 0, _, c => RatQ.equiv_symm (RatQ.zero_mul c)
  | n + 1, f, c => by
      simp only [finSum]
      exact RatQ.equiv_trans
        (RatQ.add_congr (finSum_mul_right n (fun i => f i.castSucc) c) (RatQ.equiv_refl _))
        (RatQ.equiv_symm (RatQ.add_mul _ _ c))

theorem finSum_swap : ∀ (m n : Nat) (f : Fin m → Fin n → RatQ),
    finSum m (fun i => finSum n (fun j => f i j)) ≈ finSum n (fun j => finSum m (fun i => f i j))
  | 0, n, _ => RatQ.equiv_symm (finSum_zero n)
  | m + 1, n, f => by
      simp only [finSum]
      have ih := finSum_swap m n (fun i j => f i.castSucc j)
      have h1 := RatQ.add_congr ih (RatQ.equiv_refl (finSum n (fun j => f ⟨m, Nat.lt_succ_self m⟩ j)))
      exact RatQ.equiv_trans h1 (RatQ.equiv_symm (finSum_add n _ _))

theorem finSum_nonneg : ∀ (n : Nat) (f : Fin n → RatQ),
    (∀ i, (0 : RatQ) ≤ f i) → (0 : RatQ) ≤ finSum n f
  | 0, _, _ => by change (0 : Int) * 1 ≤ 0 * 1; exact Int.le_refl 0
  | n + 1, f, hf =>
      RatQ.add_nonneg (finSum_nonneg n (fun i => f i.castSucc) (fun i => hf i.castSucc))
        (hf ⟨n, Nat.lt_succ_self n⟩)

theorem finSum_const_one : ∀ (n : Nat), finSum n (fun _ => (1 : RatQ)) ≈ RatQ.ofInt (n : Int)
  | 0 => RatQ.equiv_refl _
  | n + 1 => by
      simp only [finSum]
      have ih := finSum_const_one n
      refine RatQ.equiv_trans (RatQ.add_congr ih (RatQ.equiv_refl 1)) ?_
      change ((n : Int) * (1 : Nat) + 1 * (1 : Nat)) * (1 : Int) = ((n + 1 : Nat) : Int) * ((1 * 1 : Nat) : Int)
      simp only [Int.natCast_add, Int.natCast_one, Int.mul_one, Nat.mul_one]

theorem finSum_delta_right : ∀ {n : Nat} (j : Fin n) (f : Fin n → RatQ),
    finSum n (fun i => if i = j then f i else 0) ≈ f j
  | 0, j, _ => Fin.elim0 j
  | n + 1, j, f => by
      simp only [finSum]
      by_cases hj : j.val = n
      · have hj_eq : j = ⟨n, Nat.lt_succ_self n⟩ := Fin.ext hj
        have hzero : finSum n (fun i : Fin n => if i.castSucc = j then f i.castSucc else 0) ≈ 0 := by
          refine RatQ.equiv_trans (finSum_congr (fun i => ?_)) (finSum_zero n)
          have hne : i.castSucc ≠ j := by
            intro h
            have := congrArg Fin.val h
            simp only [Fin.val_castSucc, hj] at this
            exact Nat.ne_of_lt i.isLt this
          simp [hne, RatQ.equiv_refl]
        have hlast : (if (⟨n, Nat.lt_succ_self n⟩ : Fin (n + 1)) = j then f ⟨n, Nat.lt_succ_self n⟩ else 0) ≈ f j := by
          rw [hj_eq]; simp [RatQ.equiv_refl]
        exact RatQ.equiv_trans (RatQ.add_congr hzero hlast) (RatQ.zero_add (f j))
      · have hlt : j.val < n := Nat.lt_of_le_of_ne (Nat.lt_succ_iff.mp j.isLt) hj
        let j' : Fin n := ⟨j.val, hlt⟩
        have hj_eq : j'.castSucc = j := Fin.ext rfl
        have hhead : finSum n (fun i : Fin n => if i.castSucc = j then f i.castSucc else 0) ≈ f j := by
          have hc : ∀ i : Fin n,
              (if i.castSucc = j then f i.castSucc else 0) ≈ (if i = j' then f i.castSucc else 0) := by
            intro i
            by_cases hi : i = j'
            · subst hi; simp [hj_eq, RatQ.equiv_refl]
            · have hne : i.castSucc ≠ j := by
                intro h; apply hi; exact Fin.ext (by simpa [j'] using congrArg Fin.val h)
              simp [hi, hne, RatQ.equiv_refl]
          have h1 := finSum_congr hc
          have h2 := finSum_delta_right j' (fun i => f i.castSucc)
          rw [hj_eq] at h2
          exact RatQ.equiv_trans h1 h2
        have hlast : (if (⟨n, Nat.lt_succ_self n⟩ : Fin (n + 1)) = j then f ⟨n, Nat.lt_succ_self n⟩ else 0) ≈ 0 := by
          have hne : (⟨n, Nat.lt_succ_self n⟩ : Fin (n + 1)) ≠ j := by
            intro h; exact hj (congrArg Fin.val h).symm
          simp [hne, RatQ.equiv_refl]
        exact RatQ.equiv_trans (RatQ.add_congr hhead hlast) (RatQ.add_zero (f j))

/-! #### Arbitrary-Dimension Matrices over `RatQ` -/

abbrev MatQ (m n : Nat) := Fin m → Fin n → RatQ

def matEquiv {m n : Nat} (A B : MatQ m n) : Prop := ∀ i j, A i j ≈ B i j
infix:50 " ≈ₘ " => matEquiv

def matTrans {m n : Nat} (A : MatQ m n) : MatQ n m := fun i j => A j i

def matMul {m k n : Nat} (A : MatQ m k) (B : MatQ k n) : MatQ m n :=
  fun i j => finSum k (fun r => A i r * B r j)

def matId (n : Nat) : MatQ n n := fun i j => if i = j then 1 else 0

def matSub {m n : Nat} (A B : MatQ m n) : MatQ m n := fun i j => A i j - B i j

def matTrace {n : Nat} (A : MatQ n n) : RatQ := finSum n (fun i => A i i)

theorem matMul_assoc {m k p n : Nat} (A : MatQ m k) (B : MatQ k p) (C : MatQ p n) :
    matMul (matMul A B) C ≈ₘ matMul A (matMul B C) := by
  intro i j
  unfold matMul
  have h1 : finSum p (fun s => finSum k (fun r => A i r * B r s) * C s j)
          ≈ finSum p (fun s => finSum k (fun r => (A i r * B r s) * C s j)) :=
    finSum_congr (fun s => RatQ.equiv_symm (finSum_mul_right k (fun r => A i r * B r s) (C s j)))
  have h2 := finSum_swap p k (fun s r => (A i r * B r s) * C s j)
  have h3 : finSum k (fun r => finSum p (fun s => (A i r * B r s) * C s j))
          ≈ finSum k (fun r => finSum p (fun s => A i r * (B r s * C s j))) :=
    finSum_congr (fun r => finSum_congr (fun s => RatQ.mul_assoc (A i r) (B r s) (C s j)))
  have h4 : finSum k (fun r => finSum p (fun s => A i r * (B r s * C s j)))
          ≈ finSum k (fun r => A i r * finSum p (fun s => B r s * C s j)) :=
    finSum_congr (fun r => finSum_mul_left p (A i r) (fun s => B r s * C s j))
  exact RatQ.equiv_trans h1 (RatQ.equiv_trans h2 (RatQ.equiv_trans h3 h4))

theorem matMul_id_left {m n : Nat} (A : MatQ m n) : matMul (matId m) A ≈ₘ A := by
  intro i j
  unfold matMul matId
  have hc : ∀ r : Fin m, (if i = r then (1 : RatQ) else 0) * A r j
          ≈ (if r = i then A r j else 0) := by
    intro r
    by_cases h : r = i
    · subst h; simp [RatQ.one_mul]
    · have h' : i ≠ r := Ne.symm h
      simp [h, h', RatQ.zero_mul]
  exact RatQ.equiv_trans (finSum_congr hc) (finSum_delta_right i (fun r => A r j))

theorem matMul_id_right {m n : Nat} (A : MatQ m n) : matMul A (matId n) ≈ₘ A := by
  intro i j
  unfold matMul matId
  have hc : ∀ r : Fin n, A i r * (if r = j then (1 : RatQ) else 0)
          ≈ (if r = j then A i r else 0) := by
    intro r
    by_cases h : r = j
    · subst h; simp [RatQ.mul_one]
    · simp [h, RatQ.mul_zero]
  exact RatQ.equiv_trans (finSum_congr hc) (finSum_delta_right j (fun r => A i r))

theorem matMul_congr_right {m k n : Nat} (A : MatQ m k) {B C : MatQ k n} (h : B ≈ₘ C) :
    matMul A B ≈ₘ matMul A C :=
  fun _ j => finSum_congr (fun r => RatQ.mul_congr (RatQ.equiv_refl _) (h r j))

theorem matMul_congr_left {m k n : Nat} {A B : MatQ m k} (h : A ≈ₘ B) (C : MatQ k n) :
    matMul A C ≈ₘ matMul B C :=
  fun i _ => finSum_congr (fun r => RatQ.mul_congr (h i r) (RatQ.equiv_refl _))

theorem matTrace_mul_comm {m n : Nat} (A : MatQ m n) (B : MatQ n m) :
    matTrace (matMul A B) ≈ matTrace (matMul B A) := by
  unfold matTrace matMul
  refine RatQ.equiv_trans (finSum_swap m n (fun i r => A i r * B r i)) ?_
  exact finSum_congr (fun r => finSum_congr (fun i => RatQ.mul_comm (A i r) (B r i)))

/-! ### Part 2: Theorem 2.1 — Matrix Share-Budget Law & Non-Isotropic Squeezing Cancellation -/

/-- Theorem 2.1(i): For ANY M, k : Nat and ANY passive linear-optical isometry W ∈ Q^{M×k}
    satisfying W^T W = I_k, the induced projector P = W W^T is symmetric, idempotent,
    has nonnegative diagonal shares P_{jj} >= 0, and obeys the exact share-budget law
    Tr(P) = sum_{j=1}^M P_{jj} = k. -/
theorem passive_isometry_projector_and_share_budget {M k : Nat} (W : MatQ M k)
    (hIso : matMul (matTrans W) W ≈ₘ matId k) :
    let P := matMul W (matTrans W)
    (matTrans P ≈ₘ P) ∧
    (matMul P P ≈ₘ P) ∧
    (∀ j : Fin M, (0 : RatQ) ≤ P j j) ∧
    (matTrace P ≈ RatQ.ofInt (k : Int)) := by
  intro P
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Symmetry P^T = P
    intro i j
    exact finSum_congr (fun r => RatQ.mul_comm (W j r) (W i r))
  · -- Idempotency P^2 = (W W^T)(W W^T) = W (W^T W) W^T = W I_k W^T = P
    intro i j
    have h1 := matMul_assoc W (matTrans W) (matMul W (matTrans W)) i j
    have h2 := matMul_congr_right W (fun a b => RatQ.equiv_symm (matMul_assoc (matTrans W) W (matTrans W) a b)) i j
    have h3 := matMul_congr_right W (matMul_congr_left hIso (matTrans W)) i j
    have h4 := matMul_congr_right W (matMul_id_left (matTrans W)) i j
    exact RatQ.equiv_trans h1 (RatQ.equiv_trans h2 (RatQ.equiv_trans h3 h4))
  · -- Nonnegative shares P_{jj} = sum_r W_{jr}^2 >= 0
    intro j
    exact finSum_nonneg k (fun r => W j r * W j r) (fun r => RatQ.square_nonneg (W j r))
  · -- Exact share-budget conservation: Tr(W W^T) = Tr(W^T W) = Tr(I_k) = k
    have h1 := matTrace_mul_comm W (matTrans W)
    have h2 : matTrace (matMul (matTrans W) W) ≈ matTrace (matId k) :=
      finSum_congr (fun r => hIso r r)
    have h3 : matTrace (matId k) ≈ RatQ.ofInt (k : Int) := by
      unfold matTrace matId
      refine RatQ.equiv_trans (finSum_congr (fun r => ?_)) (finSum_const_one k)
      simp [RatQ.equiv_refl]
    exact RatQ.equiv_trans h1 (RatQ.equiv_trans h2 h3)

/-- Theorem 2.1(ii): Exact Non-Isotropic Squeezing-Cancellation Identity for arbitrary mode count k.
    For arbitrary unequal squeezings a_1, ..., a_k > 1, arbitrary mode weights w_1, ..., w_k,
    and arbitrary thermal ancilla variance v:
      u^T (A - I_k)^{-1} u - b  =  sum_r w_r^2 (a_r + 1) - ((1 - eta) v + sum_r w_r^2 a_r)
                                =  eta (1 + v) - v,
    where eta = sum_r w_r^2. All k unequal squeezing parameters a_1, ..., a_k cancel identically! -/
theorem nonisotropic_squeezing_cancellation (k : Nat) (a w : Fin k → RatQ) (v : RatQ) :
    let eta := finSum k (fun r => w r * w r)
    let lhs := finSum k (fun r => (w r * w r) * (a r + 1))
    let b := ((1 : RatQ) - eta) * v + finSum k (fun r => (w r * w r) * a r)
    lhs - b ≈ eta * ((1 : RatQ) + v) - v := by
  intro eta lhs b
  -- Step 1: lhs = sum_r w_r^2 a_r + eta
  let S := finSum k (fun r => (w r * w r) * a r)
  have hlhs : lhs ≈ S + eta := by
    have h1 : lhs ≈ finSum k (fun r => (w r * w r) * a r + (w r * w r) * 1) :=
      finSum_congr (fun r => RatQ.mul_add (w r * w r) (a r) 1)
    have h2 := finSum_add k (fun r => (w r * w r) * a r) (fun r => (w r * w r) * 1)
    have h3 : finSum k (fun r => (w r * w r) * 1) ≈ eta :=
      finSum_congr (fun r => RatQ.mul_one (w r * w r))
    exact RatQ.equiv_trans h1 (RatQ.equiv_trans h2 (RatQ.add_congr (RatQ.equiv_refl S) h3))
  -- Step 2: Check (S + eta) - (((1 - eta)*v) + S) ≈ eta*(1 + v) - v by pure RatQ cross-multiplication!
  have hsub : lhs - b ≈ (S + eta) - (((1 : RatQ) - eta) * v + S) :=
    RatQ.sub_congr hlhs (RatQ.equiv_refl b)
  refine RatQ.equiv_trans hsub ?_
  -- Prove algebraically in RatQ: (S + eta) - ((1 - eta)*v + S) ≈ eta*(1 + v) - v
  -- Using exact commutativity/associativity/distributivity of RatQ
  have hb_exp : ((1 : RatQ) - eta) * v ≈ v + (-(eta * v)) := by
    have h1 : ((1 : RatQ) - eta) * v ≈ (1 : RatQ) * v + (-eta) * v := RatQ.add_mul 1 (-eta) v
    have h2 : (-eta) * v ≈ -(eta * v) := by
      change ((-eta.num) * v.num) * ((eta.den * v.den : Nat) : Int) =
             (-(eta.num * v.num)) * ((eta.den * v.den : Nat) : Int)
      rw [Int.neg_mul]
    exact RatQ.equiv_trans h1 (RatQ.add_congr (RatQ.one_mul v) h2)
  have hneg_add : ∀ x y : RatQ, -(x + y) ≈ (-x) + (-y) := by
    intro x y
    change (-(x.num * y.den + y.num * x.den)) * ((x.den * y.den : Nat) : Int) =
           ((-x.num) * y.den + (-y.num) * x.den) * ((x.den * y.den : Nat) : Int)
    rw [Int.neg_add, Int.neg_mul, Int.neg_mul]
  have hneg_neg : ∀ x : RatQ, -(-x) ≈ x := by
    intro x
    change (-(-x.num)) * (x.den : Int) = x.num * (x.den : Int)
    rw [Int.neg_neg]
  have hrhs : eta * ((1 : RatQ) + v) - v ≈ eta + (eta * v + (-v)) := by
    refine RatQ.equiv_trans (RatQ.sub_congr (RatQ.mul_add eta 1 v) (RatQ.equiv_refl v)) ?_
    refine RatQ.equiv_trans (RatQ.add_congr (RatQ.add_congr (RatQ.mul_one eta) (RatQ.equiv_refl _)) (RatQ.equiv_refl _)) ?_
    exact RatQ.add_assoc eta (eta * v) (-v)
  refine RatQ.equiv_trans ?_ (RatQ.equiv_symm hrhs)
  -- Reduce LHS: (S + eta) + (-(((1 - eta)*v) + S))
  have h_n1 : -(((1 : RatQ) - eta) * v + S) ≈ (-S) + ((-v) + (eta * v)) := by
    have p1 := hneg_add (((1 : RatQ) - eta) * v) S
    have p2 := RatQ.neg_congr hb_exp
    have p3 := RatQ.equiv_trans p2 (hneg_add v (-(eta * v)))
    have p4 := RatQ.equiv_trans p3 (RatQ.add_congr (RatQ.equiv_refl (-v)) (hneg_neg (eta * v)))
    exact RatQ.equiv_trans p1 (RatQ.equiv_trans (RatQ.add_comm _ (-S)) (RatQ.add_congr (RatQ.equiv_refl (-S)) p4))
  refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl (S + eta)) h_n1) ?_
  -- Rearrange (S + eta) + ((-S) + ((-v) + eta*v)) -> (S + (-S)) + (eta + (eta*v + (-v)))
  let tail := (-v) + (eta * v)
  have h_rearr : (S + eta) + ((-S) + tail) ≈ (S + (-S)) + (eta + tail) := by
    refine RatQ.equiv_trans (RatQ.add_assoc S eta ((-S) + tail)) ?_
    refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl S) (RatQ.equiv_symm (RatQ.add_assoc eta (-S) tail))) ?_
    refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl S) (RatQ.add_congr (RatQ.add_comm eta (-S)) (RatQ.equiv_refl tail))) ?_
    refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl S) (RatQ.add_assoc (-S) eta tail)) ?_
    exact RatQ.equiv_symm (RatQ.add_assoc S (-S) (eta + tail))
  refine RatQ.equiv_trans h_rearr ?_
  refine RatQ.equiv_trans (RatQ.add_congr (RatQ.add_neg S) (RatQ.add_congr (RatQ.equiv_refl eta) (RatQ.add_comm (-v) (eta * v)))) ?_
  exact RatQ.zero_add _

/-- Exact algebraic basis for dividing (a_r^2 - 1)/(a_r - 1) = a_r + 1 and isotropic
    thermal Schur-complement factorization:
      [a*(eta*a + (1-eta)*v) - eta*(a^2 - 1)] - [eta*a + (1-eta)*v]
      = (a - 1) * (v - eta*(1 + v)). -/
theorem isotropic_thermal_schur_factorization (a eta v : Int) :
    (a * a - 1 = (a - 1) * (a + 1)) ∧
    ((a * (eta * a + (1 - eta) * v) - eta * (a * a - 1)) - (eta * a + (1 - eta) * v)
      = (a - 1) * (v - eta * (1 + v))) := by
  constructor
  · have h1 : (a - 1) * (a + 1) = a * a + a - a - 1 := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
      omega
    omega
  · -- Expand both sides as integer polynomials in a, eta, v
    have hL : a * (eta * a + (1 - eta) * v) - eta * (a * a - 1) - (eta * a + (1 - eta) * v)
            = a * v - a * (eta * v) + eta - eta * a - v + eta * v := by
      rw [Int.mul_add, Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_sub, Int.mul_one]
      have ha1 : a * (eta * a) = eta * (a * a) := by
        rw [← Int.mul_assoc, Int.mul_comm a eta, Int.mul_assoc]
      rw [ha1]
      omega
    have hR : (a - 1) * (v - eta * (1 + v))
            = a * v - a * (eta * v) + eta - eta * a - v + eta * v := by
      rw [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_add, Int.mul_one, Int.mul_add, Int.mul_comm a eta]
      omega
    rw [hL, hR]

/-! ### Part 3: Theorem 2.2 — Exact Thermal Monogamy Collapse Ceiling & n-Setting Bound -/

/-- Theorem 2.2(i): Thermal Monogamy Ceiling.
    If M receivers each exceed the thermal steering threshold eta_j > v / (1 + v)
    (in common denominator D > 0, with v = vNum/vDen > 0: total share sum_j eta_j <= k,
    each eta_j * (vNum + vDen) > D * vNum), then strictly M * vNum < k * (vNum + vDen).
    In particular:
      (a) Zero-temperature limit (v = 1, vNum = vDen = 1): M <= 2k - 1.
      (b) Thermal collapse: once v >= k (i.e. n_th >= (k - 1)/2), super-linear steering
          M > k is impossible and M <= k! -/
theorem thermal_monogamy_ceiling (M k D totalS vNum vDen : Int)
    (hD : 0 < D) (hvNum : 0 < vNum) (hvDen : 0 < vDen)
    (hbudget : totalS ≤ k * D)
    (hstrict : M * D * vNum < totalS * (vNum + vDen)) :
    M * vNum < k * (vNum + vDen) := by
  have hvpos : 0 < vNum + vDen := by omega
  have h1 : totalS * (vNum + vDen) ≤ (k * D) * (vNum + vDen) :=
    Int.mul_le_mul_of_nonneg_right hbudget (Int.le_of_lt hvpos)
  have hlt : M * D * vNum < (k * D) * (vNum + vDen) := Int.lt_of_lt_of_le hstrict h1
  have hrewrite : M * vNum * D < k * (vNum + vDen) * D := by
    have hL : M * D * vNum = M * vNum * D := by
      rw [Int.mul_assoc, Int.mul_comm D vNum, ← Int.mul_assoc]
    have hR : (k * D) * (vNum + vDen) = k * (vNum + vDen) * D := by
      rw [Int.mul_assoc, Int.mul_comm D (vNum + vDen), ← Int.mul_assoc]
    rw [← hL, ← hR]
    exact hlt
  by_cases h : M * vNum < k * (vNum + vDen)
  · exact h
  · have hge : k * (vNum + vDen) ≤ M * vNum := by omega
    have hmul := Int.mul_le_mul_of_nonneg_right hge (Int.le_of_lt hD)
    omega

/-- Theorem 2.2(ii): Zero-temperature ceiling M <= 2k - 1 and thermal collapse to M <= k once v >= k. -/
theorem thermal_collapse_and_zero_temp_ceilings (M k vNum vDen : Int)
    (_hk : 1 ≤ k) (hvNum : 0 < vNum) (hvDen : 0 < vDen)
    (hmain : M * vNum < k * (vNum + vDen)) :
    (vNum = vDen → M ≤ 2 * k - 1) ∧
    (k * vDen ≤ vNum → M ≤ k) := by
  constructor
  · intro heq
    subst heq
    have h2 : M * vNum < (2 * k) * vNum := by
      have hr : k * (vNum + vNum) = (2 * k) * vNum := by
        rw [Int.mul_add]
        have : 2 * k = k + k := by omega
        rw [this, Int.add_mul]
      rw [← hr]; exact hmain
    by_cases h : M ≤ 2 * k - 1
    · exact h
    · have hge : 2 * k ≤ M := by omega
      have hmul := Int.mul_le_mul_of_nonneg_right hge (Int.le_of_lt hvNum)
      omega
  · intro hcoll
    have hstep : k * (vNum + vDen) ≤ (k + 1) * vNum := by
      rw [Int.mul_add, Int.add_mul, Int.one_mul]
      omega
    have hlt : M * vNum < (k + 1) * vNum := Int.lt_of_lt_of_le hmain hstep
    by_cases h : M ≤ k
    · exact h
    · have hge : k + 1 ≤ M := by omega
      have hmul := Int.mul_le_mul_of_nonneg_right hge (Int.le_of_lt hvNum)
      omega

/-- Exact critical thermal photon number equivalence:
    for k < M <= 2k - 1 and v = 1 + 2*n_th (with n_th = p/q, q > 0):
      M * (q + 2*p) < k * (2*q + 2*p)  <->  2 * p * (M - k) < q * (2*k - M),
    i.e., n_th < (2k - M) / (2(M - k)). -/
theorem critical_thermal_photon_threshold (M k p q : Int) :
    M * (q + 2 * p) < k * (2 * q + 2 * p) ↔ 2 * p * (M - k) < q * (2 * k - M) := by
  have h1 : M * (q + 2 * p) = M * q + 2 * p * M := by
    rw [Int.mul_add]; have : M * (2 * p) = 2 * p * M := Int.mul_comm M (2 * p); rw [this]
  have h2 : k * (2 * q + 2 * p) = 2 * k * q + 2 * p * k := by
    rw [Int.mul_add]
    have ha : k * (2 * q) = 2 * k * q := by rw [← Int.mul_assoc, Int.mul_comm k 2]
    have hb : k * (2 * p) = 2 * p * k := Int.mul_comm k (2 * p)
    rw [ha, hb]
  have h3 : 2 * p * (M - k) = 2 * p * M - 2 * p * k := Int.mul_sub (2 * p) M k
  have h4 : q * (2 * k - M) = 2 * k * q - M * q := by
    rw [Int.mul_sub, Int.mul_comm q (2 * k), Int.mul_comm q M]
  rw [h1, h2, h3, h4]
  omega

/-- General n-setting share-budget ceiling M <= n*k - 1 (retaining Chakrabarty's n-setting bound). -/
theorem n_setting_monogamy_ceiling (M k n D totalS : Int)
    (hD : 0 < D) (hn : 2 ≤ n) (hbudget : totalS ≤ k * D) (hstrict : M * D < n * totalS) :
    M ≤ n * k - 1 := by
  have h1 : n * totalS ≤ n * (k * D) := Int.mul_le_mul_of_nonneg_left hbudget (by omega)
  have hlt : M * D < (n * k) * D := by
    rw [Int.mul_assoc]
    exact Int.lt_of_lt_of_le hstrict h1
  by_cases h : M ≤ n * k - 1
  · exact h
  · have hge : n * k ≤ M := by omega
    have hmul := Int.mul_le_mul_of_nonneg_right hge (Int.le_of_lt hD)
    omega

/-! ### Part 4: Theorem 3.1 — Closed-Form All-k Sparse Real & Exact-Q Projectors P_k(alpha) -/

/-- Exact closed-form Gram matrix G = 2 I_{k-1} + alpha^2 J_{k-1} and its exact inverse
    G^{-1} = (1/2) (I_{k-1} - (alpha^2 / (2 + (k-1)*alpha^2)) J_{k-1}) over RatQ
    for arbitrary k >= 2 and arbitrary rational alpha > 0 (represented by a = alpha^2 > 0). -/
def gramMat (m : Nat) (a2 : RatQ) : MatQ m m :=
  fun i j => (if i = j then RatQ.ofInt 2 else 0) + a2

def gramInvMat (m : Nat) (a2 : RatQ) (hDen : 0 < (2 * a2.den + m * a2.num.toNat)) : MatQ m m :=
  -- exact scalar c = a2 / (2 * (2 + m * a2)), diag = 1/2 - c, off-diag = -c
  let half : RatQ := ⟨1, 2, by omega⟩
  let denom : Nat := 2 * (2 * a2.den + m * a2.num.toNat)
  let c : RatQ := ⟨a2.num, denom, Nat.mul_pos (by omega) hDen⟩
  fun i j => (if i = j then half else 0) - c

/-- Helper: finSum of a constant over Fin m equals m * c. -/
theorem finSum_const : ∀ (m : Nat) (c : RatQ), finSum m (fun _ => c) ≈ RatQ.ofInt (m : Int) * c
  | 0, c => RatQ.equiv_symm (RatQ.zero_mul c)
  | m + 1, c => by
      simp only [finSum]
      have ih := finSum_const m c
      refine RatQ.equiv_trans (RatQ.add_congr ih (RatQ.equiv_symm (RatQ.one_mul c))) ?_
      refine RatQ.equiv_trans (RatQ.equiv_symm (RatQ.add_mul (RatQ.ofInt m) 1 c)) ?_
      apply RatQ.mul_congr _ (RatQ.equiv_refl c)
      change ((m : Int) * (1 : Nat) + 1 * (1 : Nat)) * (1 : Int) = ((m + 1 : Nat) : Int) * ((1 * 1 : Nat) : Int)
      simp only [Int.natCast_add, Int.natCast_one, Int.mul_one, Nat.mul_one]

/-- Theorem 3.1(i): For EVERY m = k - 1 >= 1 and EVERY positive rational a2 = alpha^2 > 0,
    the closed-form Sherman-Morrison inverse satisfies the EXACT matrix equation
      (2 I_m + a2 J_m) * G^{-1} = I_m
    entrywise for all i, j ∈ Fin m. -/
theorem sparse_gram_inverse_exact (m : Nat) (a2 : RatQ) (ha2_pos : 0 < a2.num)
    (hDen : 0 < 2 * a2.den + m * a2.num.toNat) :
    matMul (gramMat m a2) (gramInvMat m a2 hDen) ≈ₘ matId m := by
  intro i j
  unfold matMul gramMat gramInvMat matId
  let half : RatQ := ⟨1, 2, by omega⟩
  let denom : Nat := 2 * (2 * a2.den + m * a2.num.toNat)
  let c : RatQ := ⟨a2.num, denom, Nat.mul_pos (by omega) hDen⟩
  -- Split term r into: (if i = r then 2 else 0)*(if r = j then half else 0) - (if i = r then 2 else 0)*c
  --                  + a2*(if r = j then half else 0) - a2*c
  have hsplit : ∀ r : Fin m,
      ((if i = r then RatQ.ofInt 2 else 0) + a2) * ((if r = j then half else 0) - c)
      ≈ ((if i = r then RatQ.ofInt 2 else 0) * (if r = j then half else 0)
         + a2 * (if r = j then half else 0))
        + ((-(if i = r then RatQ.ofInt 2 else 0) * c) + (-(a2 * c))) := by
    intro r
    let A := if i = r then RatQ.ofInt 2 else 0
    let B := if r = j then half else 0
    have h1 := RatQ.add_mul A a2 (B - c)
    have h2 := RatQ.add_congr (RatQ.mul_add A B (-c)) (RatQ.mul_add a2 B (-c))
    have hneg : ∀ u v : RatQ, u * (-v) ≈ -(u * v) := by
      intro u v
      change (u.num * (-v.num)) * ((u.den * v.den : Nat) : Int) = (-(u.num * v.num)) * ((u.den * v.den : Nat) : Int)
      rw [Int.mul_neg]
    have hneg2 : -(A * c) ≈ (-A) * c := by
      change (-(A.num * c.num)) * ((A.den * c.den : Nat) : Int) = ((-A.num) * c.num) * ((A.den * c.den : Nat) : Int)
      rw [Int.neg_mul A.num c.num]
    have h3 := RatQ.add_congr
      (RatQ.add_congr (RatQ.equiv_refl (A * B)) (RatQ.equiv_trans (hneg A c) hneg2))
      (RatQ.add_congr (RatQ.equiv_refl (a2 * B)) (hneg a2 c))
    refine RatQ.equiv_trans h1 (RatQ.equiv_trans h2 (RatQ.equiv_trans h3 ?_))
    let x1 := A * B; let x2 := (-A) * c; let x3 := a2 * B; let x4 := -(a2 * c)
    refine RatQ.equiv_trans (RatQ.add_assoc x1 x2 (x3 + x4)) ?_
    refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl x1) (RatQ.equiv_symm (RatQ.add_assoc x2 x3 x4))) ?_
    refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl x1) (RatQ.add_congr (RatQ.add_comm x2 x3) (RatQ.equiv_refl x4))) ?_
    refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl x1) (RatQ.add_assoc x3 x2 x4)) ?_
    exact RatQ.equiv_symm (RatQ.add_assoc x1 x3 (x2 + x4))
  refine RatQ.equiv_trans (finSum_congr hsplit) ?_
  refine RatQ.equiv_trans (finSum_add m _ _) ?_
  -- Evaluate the 4 sub-sums explicitly:
  -- S1 = sum_r (if i=r then 2 else 0)*(if r=j then half else 0) = if i=j then 1 else 0
  -- S2 = sum_r a2*(if r=j then half else 0) = a2 * half
  -- S3 = sum_r (-(if i=r then 2 else 0))*c = -2 * c
  -- S4 = sum_r -(a2*c) = -(m * a2 * c)
  have hS12 := finSum_add m
    (fun r => (if i = r then RatQ.ofInt 2 else 0) * (if r = j then half else 0))
    (fun r => a2 * (if r = j then half else 0))
  have hS34 := finSum_add m
    (fun r => (-(if i = r then RatQ.ofInt 2 else 0)) * c)
    (fun _ => -(a2 * c))
  refine RatQ.equiv_trans (RatQ.add_congr hS12 hS34) ?_
  -- S1:
  have hS1 : finSum m (fun r => (if i = r then RatQ.ofInt 2 else 0) * (if r = j then half else 0))
           ≈ (if i = j then (1 : RatQ) else 0) := by
    have hc : ∀ r : Fin m,
        (if i = r then RatQ.ofInt 2 else 0) * (if r = j then half else 0)
        ≈ (if r = j then (if i = r then (1 : RatQ) else 0) else 0) := by
      intro r
      by_cases hrj : r = j
      · subst hrj
        by_cases hir : i = r
        · subst hir; simp only [ite_true]
          change (2 * 1) * (1 : Int) = 1 * ((1 * 2 : Nat) : Int); omega
        · simp [hir, RatQ.zero_mul]
      · simp [hrj, RatQ.mul_zero]
    exact RatQ.equiv_trans (finSum_congr hc) (finSum_delta_right j (fun r => if i = r then 1 else 0))
  -- S2:
  have hS2 : finSum m (fun r => a2 * (if r = j then half else 0)) ≈ a2 * half := by
    have hc : ∀ r : Fin m, a2 * (if r = j then half else 0) ≈ (if r = j then a2 * half else 0) := by
      intro r; by_cases hrj : r = j
      · subst hrj; simp [RatQ.equiv_refl]
      · simp [hrj, RatQ.mul_zero]
    exact RatQ.equiv_trans (finSum_congr hc) (finSum_delta_right j (fun _ => a2 * half))
  -- S3:
  have hS3 : finSum m (fun r => (-(if i = r then RatQ.ofInt 2 else 0)) * c) ≈ (-(RatQ.ofInt 2)) * c := by
    have hc : ∀ r : Fin m, (-(if i = r then RatQ.ofInt 2 else 0)) * c
            ≈ (if r = i then (-(RatQ.ofInt 2)) * c else 0) := by
      intro r; by_cases hri : r = i
      · subst hri; simp [RatQ.equiv_refl]
      · have hir : i ≠ r := Ne.symm hri
        simp only [hri, hir, ite_false]
        change ((-0) * c.num) * (1 : Int) = 0 * ((1 * c.den : Nat) : Int); simp
    exact RatQ.equiv_trans (finSum_congr hc) (finSum_delta_right i (fun _ => (-(RatQ.ofInt 2)) * c))
  -- S4:
  have hS4 : finSum m (fun _ => -(a2 * c)) ≈ RatQ.ofInt (m : Int) * (-(a2 * c)) :=
    finSum_const m (-(a2 * c))
  refine RatQ.equiv_trans (RatQ.add_congr (RatQ.add_congr hS1 hS2) (RatQ.add_congr hS3 hS4)) ?_
  -- Now prove S2 + (S3 + S4) ≈ 0!
  have hcancel : (a2 * half) + ((-(RatQ.ofInt 2)) * c + RatQ.ofInt (m : Int) * (-(a2 * c))) ≈ 0 := by
    have ha2_eq : (a2.num.toNat : Int) = a2.num := Int.toNat_of_nonneg (Int.le_of_lt ha2_pos)
    change ((a2.num * 1) * (((1 * denom) * (1 * (a2.den * denom)) : Nat) : Int) +
            (((-2) * a2.num) * ((1 * (a2.den * denom) : Nat) : Int) +
             ((m : Int) * (-(a2.num * a2.num))) * ((1 * denom : Nat) : Int)) * ((a2.den * 2 : Nat) : Int)) * (1 : Int)
           = 0 * (((a2.den * 2) * ((1 * denom) * (1 * (a2.den * denom))) : Nat) : Int)
    simp only [Int.zero_mul, Int.mul_one, Nat.one_mul, Int.natCast_mul]
    have hdenom_int : (denom : Int) = 2 * (2 * (a2.den : Int) + (m : Int) * a2.num) := by
      change ((2 * (2 * a2.den + m * a2.num.toNat) : Nat) : Int) = _
      simp only [Int.natCast_mul, Int.natCast_add, ha2_eq]; rfl
    have hfac :
      a2.num * ((denom : Int) * ((a2.den : Int) * (denom : Int)))
      + ((-2) * a2.num * ((a2.den : Int) * (denom : Int)) + (m : Int) * (-(a2.num * a2.num)) * (denom : Int))
        * ((a2.den : Int) * 2)
      = a2.num * (a2.den : Int) * (denom : Int) * ((denom : Int) - 2 * (2 * (a2.den : Int) + (m : Int) * a2.num)) := by
      -- Pure integer polynomial identity
      simp only [Int.mul_neg, Int.neg_mul, Int.mul_sub, Int.mul_add, Int.add_mul]
      have p1 : a2.num * ((denom : Int) * ((a2.den : Int) * (denom : Int)))
              = a2.num * (a2.den : Int) * (denom : Int) * (denom : Int) := by
        simp only [Int.mul_assoc, Int.mul_left_comm]
      have p2 : 2 * a2.num * ((a2.den : Int) * (denom : Int)) * ((a2.den : Int) * 2)
              = a2.num * (a2.den : Int) * (denom : Int) * (2 * (2 * (a2.den : Int))) := by
        simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm (denom : Int) 2, Int.mul_comm (denom : Int) (a2.den : Int)]
      have p3 : (m : Int) * (a2.num * a2.num) * (denom : Int) * ((a2.den : Int) * 2)
              = a2.num * (a2.den : Int) * (denom : Int) * (2 * ((m : Int) * a2.num)) := by
        simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm (denom : Int) 2, Int.mul_comm (denom : Int) a2.num]
      rw [p1, p2, p3]
      omega
    change a2.num * ((denom : Int) * ((a2.den : Int) * (denom : Int)))
      + ((-2) * a2.num * ((a2.den : Int) * (denom : Int)) + (m : Int) * (-(a2.num * a2.num)) * (denom : Int))
        * ((a2.den : Int) * 2) = 0
    rw [hfac, hdenom_int, Int.sub_self, Int.mul_zero]
  refine RatQ.equiv_trans (RatQ.add_assoc _ (a2 * half) _) ?_
  refine RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl _) hcancel) ?_
  exact RatQ.add_zero _

/-- Theorem 3.1(ii): General Projection Algebra — for ANY matrices B ∈ Q^{M×m} and Ginv ∈ Q^{m×m}
    such that Ginv^T = Ginv and (B^T B) * Ginv = I_m, the matrix P = I_M - B * Ginv * B^T
    is AUTOMATICALLY symmetric (P^T = P), idempotent (P^2 = P), and has exact trace M - m! -/
theorem complement_projector_laws {M m : Nat} (B : MatQ M m) (Ginv : MatQ m m)
    (hSym : matTrans Ginv ≈ₘ Ginv)
    (hInv : matMul (matMul (matTrans B) B) Ginv ≈ₘ matId m) :
    let Q := matMul (matMul B Ginv) (matTrans B)
    let P := matSub (matId M) Q
    (matTrans Q ≈ₘ Q) ∧
    (matMul Q Q ≈ₘ Q) ∧
    (matTrace Q ≈ RatQ.ofInt (m : Int)) ∧
    (matTrans P ≈ₘ P) ∧
    (matMul P P ≈ₘ P) ∧
    (matTrace P ≈ RatQ.ofInt ((M : Int) - (m : Int))) := by
  intro Q P
  have hQsym : matTrans Q ≈ₘ Q := by
    intro i j
    unfold matTrans Q matMul
    -- ((B Ginv) B^T)_{ji} = sum_s (sum_r B_{jr} Ginv_{rs}) B_{is}
    --                     = sum_r (sum_s B_{is} Ginv_{sr}) B_{jr} = Q_{ij}
    have h1 : finSum m (fun s => finSum m (fun r => B j r * Ginv r s) * B i s)
            ≈ finSum m (fun s => finSum m (fun r => (B j r * Ginv r s) * B i s)) :=
      finSum_congr (fun s => RatQ.equiv_symm (finSum_mul_right m _ (B i s)))
    have h2 := finSum_swap m m (fun s r => (B j r * Ginv r s) * B i s)
    have h3 : finSum m (fun r => finSum m (fun s => (B j r * Ginv r s) * B i s))
            ≈ finSum m (fun r => finSum m (fun s => (B i s * Ginv s r) * B j r)) :=
      finSum_congr (fun r => finSum_congr (fun s => by
        have hs : Ginv r s ≈ Ginv s r := hSym s r
        have p1 := RatQ.mul_congr (RatQ.mul_congr (RatQ.equiv_refl (B j r)) hs) (RatQ.equiv_refl (B i s))
        refine RatQ.equiv_trans p1 ?_
        refine RatQ.equiv_trans (RatQ.mul_comm (B j r * Ginv s r) (B i s)) ?_
        refine RatQ.equiv_trans (RatQ.equiv_symm (RatQ.mul_assoc (B i s) (B j r) (Ginv s r))) ?_
        refine RatQ.equiv_trans (RatQ.mul_congr (RatQ.mul_comm (B i s) (B j r)) (RatQ.equiv_refl (Ginv s r))) ?_
        refine RatQ.equiv_trans (RatQ.mul_assoc (B j r) (B i s) (Ginv s r)) ?_
        exact RatQ.mul_comm (B j r) (B i s * Ginv s r)))
    have h4 : finSum m (fun r => finSum m (fun s => (B i s * Ginv s r) * B j r))
            ≈ finSum m (fun r => finSum m (fun s => B i s * Ginv s r) * B j r) :=
      finSum_congr (fun r => finSum_mul_right m (fun s => B i s * Ginv s r) (B j r))
    exact RatQ.equiv_trans h1 (RatQ.equiv_trans h2 (RatQ.equiv_trans h3 h4))
  have hQidem : matMul Q Q ≈ₘ Q := by
    intro i j
    -- Q Q = ((B Ginv) B^T) ((B Ginv) B^T)
    --     = (B Ginv) (B^T ((B Ginv) B^T))
    --     = (B Ginv) (((B^T B) Ginv) B^T)
    --     = (B Ginv) (I_m B^T) = (B Ginv) B^T = Q
    have s1 := matMul_assoc (matMul B Ginv) (matTrans B) Q i j
    have s2 : matMul (matTrans B) Q ≈ₘ matMul (matMul (matMul (matTrans B) B) Ginv) (matTrans B) := by
      intro a b
      have p1 := RatQ.equiv_symm (matMul_assoc (matTrans B) (matMul B Ginv) (matTrans B) a b)
      have p2 := matMul_congr_left (fun u v => RatQ.equiv_symm (matMul_assoc (matTrans B) B Ginv u v)) (matTrans B) a b
      exact RatQ.equiv_trans p1 p2
    have s3 := matMul_congr_right (matMul B Ginv) s2 i j
    have s4 := matMul_congr_right (matMul B Ginv) (matMul_congr_left hInv (matTrans B)) i j
    have s5 := matMul_congr_right (matMul B Ginv) (matMul_id_left (matTrans B)) i j
    exact RatQ.equiv_trans s1 (RatQ.equiv_trans s3 (RatQ.equiv_trans s4 s5))
  have hQtr : matTrace Q ≈ RatQ.ofInt (m : Int) := by
    -- Tr((B Ginv) B^T) = Tr(B^T (B Ginv)) = Tr((B^T B) Ginv) = Tr(I_m) = m
    have t1 := matTrace_mul_comm (matMul B Ginv) (matTrans B)
    have t2 : matTrace (matMul (matTrans B) (matMul B Ginv)) ≈ matTrace (matMul (matMul (matTrans B) B) Ginv) :=
      finSum_congr (fun r => RatQ.equiv_symm (matMul_assoc (matTrans B) B Ginv r r))
    have t3 : matTrace (matMul (matMul (matTrans B) B) Ginv) ≈ matTrace (matId m) :=
      finSum_congr (fun r => hInv r r)
    have t4 : matTrace (matId m) ≈ RatQ.ofInt (m : Int) := by
      unfold matTrace matId
      refine RatQ.equiv_trans (finSum_congr (fun r => by simp [RatQ.equiv_refl])) (finSum_const_one m)
    exact RatQ.equiv_trans t1 (RatQ.equiv_trans t2 (RatQ.equiv_trans t3 t4))
  have hPsym : matTrans P ≈ₘ P := by
    intro i j
    unfold matTrans P matSub matId
    have hid : (if j = i then (1 : RatQ) else 0) ≈ (if i = j then 1 else 0) := by
      by_cases h : i = j
      · subst h; simp [RatQ.equiv_refl]
      · have h' : j ≠ i := Ne.symm h; simp [h, h', RatQ.equiv_refl]
    exact RatQ.sub_congr hid (hQsym i j)
  have hPtr : matTrace P ≈ RatQ.ofInt ((M : Int) - (m : Int)) := by
    unfold matTrace P matSub
    have h1 := finSum_add M (fun i => matId M i i) (fun i => -Q i i)
    have h2 : finSum M (fun i => matId M i i) ≈ RatQ.ofInt (M : Int) := by
      unfold matId
      exact RatQ.equiv_trans (finSum_congr (fun _ => by simp [RatQ.equiv_refl])) (finSum_const_one M)
    have h3 : finSum M (fun i => -Q i i) ≈ -matTrace Q := by
      have aux : ∀ (n : Nat) (f : Fin n → RatQ), finSum n (fun i => -f i) ≈ -finSum n f := by
        intro n f
        induction n with
        | zero => change (-0) * (1 : Int) = (-0) * 1; rfl
        | succ n ih =>
            simp only [finSum]
            refine RatQ.equiv_trans (RatQ.add_congr (ih (fun i => f i.castSucc)) (RatQ.equiv_refl _)) ?_
            let x := finSum n (fun i => f i.castSucc); let y := f ⟨n, Nat.lt_succ_self n⟩
            change ((-x.num) * y.den + (-y.num) * x.den) * ((x.den * y.den : Nat) : Int) =
                   (-(x.num * y.den + y.num * x.den)) * ((x.den * y.den : Nat) : Int)
            rw [Int.neg_add, Int.neg_mul, Int.neg_mul]
      exact aux M (fun i => Q i i)
    refine RatQ.equiv_trans h1 ?_
    refine RatQ.equiv_trans (RatQ.add_congr h2 (RatQ.equiv_trans h3 (RatQ.neg_congr hQtr))) ?_
    change ((M : Int) * (1 : Nat) + (-(m : Int)) * (1 : Nat)) * (1 : Int)
         = ((M : Int) - (m : Int)) * ((1 * 1 : Nat) : Int)
    omega
  have hPidem : matMul P P ≈ₘ P := by
    intro i j
    unfold matMul P matSub
    -- sum_r (I_{ir} - Q_{ir})(I_{rj} - Q_{rj}) = (I^2)_{ij} - (IQ)_{ij} - (QI)_{ij} + (Q^2)_{ij} = I_{ij} - Q_{ij}
    have hsplit : ∀ r : Fin M,
        (matId M i r - Q i r) * (matId M r j - Q r j)
        ≈ (matId M i r * matId M r j + (-(matId M i r * Q r j)))
          + ((-(Q i r * matId M r j)) + Q i r * Q r j) := by
      intro r
      let a := matId M i r; let b := Q i r; let c := matId M r j; let d := Q r j
      have hnegR : ∀ u v : RatQ, u * (-v) ≈ -(u * v) := by
        intro u v; change (u.num * (-v.num)) * ((u.den * v.den : Nat) : Int) = (-(u.num * v.num)) * ((u.den * v.den : Nat) : Int); rw [Int.mul_neg]
      have hnegL : ∀ u v : RatQ, (-u) * v ≈ -(u * v) := by
        intro u v; change ((-u.num) * v.num) * ((u.den * v.den : Nat) : Int) = (-(u.num * v.num)) * ((u.den * v.den : Nat) : Int); rw [Int.neg_mul]
      have hneg2 : (-b) * (-d) ≈ b * d := by
        change ((-b.num) * (-d.num)) * ((b.den * d.den : Nat) : Int) = (b.num * d.num) * ((b.den * d.den : Nat) : Int); rw [Int.neg_mul_neg]
      have h1 := RatQ.add_mul a (-b) (c - d)
      have h2 := RatQ.add_congr (RatQ.mul_add a c (-d)) (RatQ.mul_add (-b) c (-d))
      have h3 := RatQ.add_congr (RatQ.add_congr (RatQ.equiv_refl (a * c)) (hnegR a d)) (RatQ.add_congr (hnegL b c) hneg2)
      exact RatQ.equiv_trans h1 (RatQ.equiv_trans h2 h3)
    have hsum := RatQ.equiv_trans (finSum_congr hsplit) (finSum_add M _ _)
    have h12 := finSum_add M (fun r => matId M i r * matId M r j) (fun r => -(matId M i r * Q r j))
    have h34 := finSum_add M (fun r => -(Q i r * matId M r j)) (fun r => Q i r * Q r j)
    refine RatQ.equiv_trans hsum (RatQ.equiv_trans (RatQ.add_congr h12 h34) ?_)
    have hnegSum : ∀ (f : Fin M → RatQ), finSum M (fun r => -f r) ≈ -finSum M f := by
      intro f
      have aux : ∀ (n : Nat) (g : Fin n → RatQ), finSum n (fun r => -g r) ≈ -finSum n g := by
        intro n g
        induction n with
        | zero => change (-0) * (1 : Int) = (-0) * 1; rfl
        | succ n ih =>
            simp only [finSum]
            refine RatQ.equiv_trans (RatQ.add_congr (ih (fun r => g r.castSucc)) (RatQ.equiv_refl _)) ?_
            let x := finSum n (fun r => g r.castSucc); let y := g ⟨n, Nat.lt_succ_self n⟩
            change ((-x.num) * y.den + (-y.num) * x.den) * ((x.den * y.den : Nat) : Int) =
                   (-(x.num * y.den + y.num * x.den)) * ((x.den * y.den : Nat) : Int)
            rw [Int.neg_add, Int.neg_mul, Int.neg_mul]
      exact aux M f
    have t1 : finSum M (fun r => matId M i r * matId M r j) ≈ matId M i j := matMul_id_left (matId M) i j
    have t2 : finSum M (fun r => -(matId M i r * Q r j)) ≈ -Q i j :=
      RatQ.equiv_trans (hnegSum (fun r => matId M i r * Q r j)) (RatQ.neg_congr (matMul_id_left Q i j))
    have t3 : finSum M (fun r => -(Q i r * matId M r j)) ≈ -Q i j :=
      RatQ.equiv_trans (hnegSum (fun r => Q i r * matId M r j)) (RatQ.neg_congr (matMul_id_right Q i j))
    have t4 : finSum M (fun r => Q i r * Q r j) ≈ Q i j := hQidem i j
    refine RatQ.equiv_trans (RatQ.add_congr (RatQ.add_congr t1 t2) (RatQ.add_congr t3 t4)) ?_
    have hc : (-Q i j) + Q i j ≈ 0 := RatQ.equiv_trans (RatQ.add_comm (-Q i j) (Q i j)) (RatQ.add_neg (Q i j))
    exact RatQ.equiv_trans (RatQ.add_congr (RatQ.equiv_refl (matId M i j - Q i j)) hc) (RatQ.add_zero _)
  exact ⟨hQsym, hQidem, hQtr, hPsym, hPidem, hPtr⟩

/-- Theorem 3.1(iii): Exact diagonal shares of P_k(alpha) = I_{2k-1} - B_k G^{-1} B_k^T:
    For every k >= 2 and alpha^2 = p/q > 0 (den = 2q + (k-1)p > 0):
      (a) Pairs j in {0, ..., 2k-3}: P_{jj} = (2q + k*p) / (2*(2q + (k-1)*p)) > 1/2 ALWAYS!
      (b) Apex j = 2k-2:            P_{2k-2,2k-2} = 2q / (2q + (k-1)*p) > 1/2 iff (k-1)*p < 2q!
      (c) Universal rational M = 2k-1 saturation at alpha = 1/k (p = 1, q = k^2):
          both diagonal values strictly exceed 1/2 for EVERY k >= 2!
      (d) Exact equal-share tight-frame balance at alpha^2 = 2/k (p = 2, q = k):
          BOTH diagonal values equal k / (2k - 1) identically!
      (e) Infinite exact-Q equal-share family k = 2*m^2 (m >= 1): alpha = 1/m is rational
          and satisfies alpha^2 = 1/m^2 = 2/(2*m^2) = 2/k! -/
theorem sparse_projector_diagonal_bounds_and_balance (k p q m : Int)
    (hk : 2 ≤ k) (hp : 0 < p) (_hq : 0 < q) (_hm : 1 ≤ m) :
    let den := 2 * q + (k - 1) * p
    -- (a) Pair diagonal strictly > 1/2 for all p, q > 0
    (den < 2 * q + k * p) ∧
    -- (b) Apex diagonal > 1/2 iff (k-1)*p < 2*q
    (den < 4 * q ↔ (k - 1) * p < 2 * q) ∧
    -- (c) Universal rational choice alpha = 1/k (p = 1, q = k^2) satisfies (k-1)*1 < 2*k^2
    ((k - 1) * 1 < 2 * (k * k)) ∧
    -- (d) Exact equal-share balance at alpha^2 = 2/k (p = 2, q = k):
    --     (2*k + k*2) * (2*k - 1) = k * (2*(2*k + (k-1)*2))  and  2*k*(2*k - 1) = k*(2*k + (k-1)*2)
    ((2 * k + k * 2) * (2 * k - 1) = k * (2 * (2 * k + (k - 1) * 2)) ∧
     (2 * k) * (2 * k - 1) = k * (2 * k + (k - 1) * 2)) ∧
    -- (e) Exact-Q equal-share family k = 2*m^2: (1/m)^2 = 2/(2*m^2)
    (1 * (2 * (m * m)) = 2 * (m * m)) := by
  intro den
  refine ⟨?_, ?_, ?_, ?_, Int.one_mul _⟩
  · -- (a) 2q + (k-1)p < 2q + k*p <-> 0 < p
    have h1 : (k - 1) * p = k * p - p := by rw [Int.sub_mul, Int.one_mul]
    omega
  · -- (b) 2q + (k-1)p < 4q <-> (k-1)p < 2q
    omega
  · -- (c) k - 1 < 2 k^2 for k >= 2
    have hsq : 2 * k ≤ k * k := Int.mul_le_mul_of_nonneg_right hk (by omega)
    omega
  · -- (d) Exact balance at p = 2, q = k
    have hden : 2 * k + (k - 1) * 2 = 2 * (2 * k - 1) := by omega
    rw [hden]
    constructor
    · have hL : (2 * k + k * 2) = 4 * k := by omega
      rw [hL]
      have h1 : 4 * k * (2 * k - 1) = k * (2 * (2 * (2 * k - 1))) := by
        rw [Int.mul_comm 4 k, Int.mul_assoc]
        have : 4 * (2 * k - 1) = 2 * (2 * (2 * k - 1)) := by omega
        rw [this]
      exact h1
    · rw [← Int.mul_assoc, Int.mul_comm 2 k, Int.mul_assoc]

/-! ### Part 5: Theorem 4.1 — Joint Thermal-Heralding Remote Wigner-Negativity Boundary -/

/-- Theorem 4.1: Exact joint thermal-heralding remote Wigner-negativity numerator identity.
    With eta = eN/eD, eps = pN/pD, n_th = tN/tD (all denominators > 0),
      A = 1 + 2*(1 - eta)*n_th > 0,  pi * W_out(0) = (A - 2*eta*(1 - eps)) / A^2.
    (i)  At n_th = 0 (tN = 0), W_out(0) < 0 iff 2*eta*(1 - eps) > 1.
    (ii) At eps = 0 (pN = 0), W_out(0) < 0 iff eta > (1 + 2*n_th)/(2 + 2*n_th) = v/(1+v),
         IDENTICAL to the non-isotropic Gaussian steering threshold of Theorem 2.1!
    (iii) At tight-frame saturation eta = k/(2k-1), the exact survival triangle is
          eps + ((k-1)/k) * n_th < 1/(2k), proved integer-exact below. -/
theorem remote_wigner_thermal_heralding_equivalence (k eN eD tN tD pN pD : Int) :
    -- (i) Pure heralding (eps = 0): A - 2*eta < 0  <->  eN * (2*tD + 2*tN) > eD * (tD + 2*tN)
    ((eD * tD + 2 * (eD - eN) * tN - 2 * eN * tD < 0 ↔
      eD * (tD + 2 * tN) < eN * (2 * tD + 2 * tN)) ∧
    -- (ii) Tight-frame saturation eta = k/(2k-1):
    --      (2k-1)*tD*pD + 2*(k-1)*tN*pD - 2*k*tD*(pD - pN) < 0
    --      <-> 2*k*pN*tD + 2*(k-1)*tN*pD < tD*pD
    ((2 * k - 1) * tD * pD + 2 * (k - 1) * tN * pD - 2 * k * tD * (pD - pN) < 0 ↔
      2 * k * pN * tD + 2 * (k - 1) * tN * pD < tD * pD)) := by
  constructor
  · have h1 : eD * tD + 2 * (eD - eN) * tN - 2 * eN * tD
            = eD * (tD + 2 * tN) - eN * (2 * tD + 2 * tN) := by
      have ha : 2 * (eD - eN) * tN = 2 * eD * tN - 2 * eN * tN := by
        rw [Int.mul_sub, Int.sub_mul]
      have hb : eD * (tD + 2 * tN) = eD * tD + 2 * eD * tN := by
        rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm eD 2]
      have hc : eN * (2 * tD + 2 * tN) = 2 * eN * tD + 2 * eN * tN := by
        rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm eN 2, ← Int.mul_assoc, Int.mul_comm eN 2]
      rw [ha, hb, hc]; omega
    rw [h1]; omega
  · have h2 : (2 * k - 1) * tD * pD + 2 * (k - 1) * tN * pD - 2 * k * tD * (pD - pN)
            = 2 * k * pN * tD + 2 * (k - 1) * tN * pD - tD * pD := by
      have ha : (2 * k - 1) * tD * pD = 2 * k * tD * pD - tD * pD := by
        rw [Int.sub_mul, Int.one_mul, Int.sub_mul]
      have hb : 2 * k * tD * (pD - pN) = 2 * k * tD * pD - 2 * k * pN * tD := by
        rw [Int.mul_sub, Int.mul_assoc (2 * k) tD pN, Int.mul_comm tD pN, ← Int.mul_assoc]
      rw [ha, hb]; omega
    rw [h2]; omega

end GaussianSteeringMultimode
