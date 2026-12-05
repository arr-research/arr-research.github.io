/-
  ARR-2026-43WEM636W39TS8WZ v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Arbitrary-Dimension Weak LP Duality, Complementary Slackness Global Optimality,
  Farkas Infeasibility Certificate Soundness, and Banach Max-Norm Contraction Uniqueness & Decay.
-/

namespace StrongPolyLPCore

/-! ## Section 1: Arbitrary-Dimension Exact-Integer Sums and Bilinear Exchange -/

/-- Exact integer sum over Fin n. -/
def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

theorem sumFin_le_sumFin {n : Nat} (f g : Fin n → Int) (h : ∀ i, f i ≤ g i) :
    sumFin f ≤ sumFin g := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih =>
    unfold sumFin
    have h1 := ih (fun i => f i.castSucc) (fun i => g i.castSucc) (fun i => h i.castSucc)
    have h2 := h (Fin.last n)
    omega

theorem sumFin_add {n : Nat} (f g : Fin n → Int) :
    sumFin (fun i => f i + g i) = sumFin f + sumFin g := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih =>
    unfold sumFin
    dsimp only
    rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]
    omega

theorem sumFin_mul_left {n : Nat} (c : Int) (f : Fin n → Int) :
    sumFin (fun i => c * f i) = c * sumFin f := by
  induction n with
  | zero => unfold sumFin; exact (Int.mul_zero c).symm
  | succ n ih =>
    unfold sumFin
    rw [ih (fun i => f i.castSucc), Int.mul_add]

theorem sumFin_mul_right {n : Nat} (f : Fin n → Int) (c : Int) :
    sumFin (fun i => f i * c) = sumFin f * c := by
  induction n with
  | zero => unfold sumFin; exact (Int.zero_mul c).symm
  | succ n ih =>
    unfold sumFin
    rw [ih (fun i => f i.castSucc), Int.add_mul]

theorem sumFin_zero {n : Nat} : sumFin (fun _ : Fin n => (0 : Int)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    unfold sumFin
    dsimp only
    rw [ih]
    omega

/-- Universal Fubini double-sum swap over arbitrary Fin m x Fin n. -/
theorem sumFin_comm {m n : Nat} (M : Fin m → Fin n → Int) :
    sumFin (fun i => sumFin (fun j => M i j)) =
      sumFin (fun j => sumFin (fun i => M i j)) := by
  induction m with
  | zero =>
    change (0 : Int) = sumFin (fun _ : Fin n => (0 : Int))
    exact sumFin_zero.symm
  | succ m ihm =>
    change sumFin (fun i : Fin m => sumFin (fun j => M i.castSucc j)) +
           sumFin (fun j => M (Fin.last m) j) =
           sumFin (fun j => sumFin (fun i : Fin m => M i.castSucc j) + M (Fin.last m) j)
    rw [ihm (fun i j => M i.castSucc j)]
    exact (sumFin_add (fun j => sumFin (fun i => M i.castSucc j)) (fun j => M (Fin.last m) j)).symm

/-- Exact integer inner product over Fin n. -/
def dot {n : Nat} (u v : Fin n → Int) : Int :=
  sumFin (fun i => u i * v i)

/-- Bilinear transpose identity: y^T (A x) = (A^T y)^T x over arbitrary m, n in Nat. -/
theorem bilinear_transpose {m n : Nat} (A : Fin m → Fin n → Int)
    (x : Fin n → Int) (y : Fin m → Int) :
    dot y (fun i => dot (A i) x) = dot (fun j => sumFin (fun i => y i * A i j)) x := by
  unfold dot
  have hL : sumFin (fun i => y i * sumFin (fun j => A i j * x j)) =
      sumFin (fun i => sumFin (fun j => y i * (A i j * x j))) := by
    congr 1; funext i; exact (sumFin_mul_left (y i) (fun j => A i j * x j)).symm
  have hR : sumFin (fun j => sumFin (fun i => y i * A i j) * x j) =
      sumFin (fun j => sumFin (fun i => (y i * A i j) * x j)) := by
    congr 1; funext j; exact (sumFin_mul_right (fun i => y i * A i j) (x j)).symm
  rw [hL, hR, sumFin_comm]
  congr 1; funext j; congr 1; funext i
  exact (Int.mul_assoc (y i) (A i j) (x j)).symm

/-! ## Section 2: Universal Weak LP Duality, Complementary Slackness & Farkas Soundness -/

/-- Theorem 1 (Universal Arbitrary-Dimension Weak LP Duality):
    For ALL dimensions m, n in Nat, ANY integer matrix A : Fin m -> Fin n -> Int,
    RHS b : Fin m -> Int, cost c : Fin n -> Int, primal feasible x (x >= 0, A x <= b),
    and dual feasible y (y >= 0, A^T y >= c):
      c^T x <= b^T y! -/
theorem lp_weak_duality {m n : Nat} (A : Fin m → Fin n → Int)
    (b : Fin m → Int) (c : Fin n → Int)
    (x : Fin n → Int) (y : Fin m → Int)
    (hx_nonneg : ∀ j, 0 ≤ x j) (hx_feas : ∀ i, dot (A i) x ≤ b i)
    (hy_nonneg : ∀ i, 0 ≤ y i) (hy_feas : ∀ j, c j ≤ sumFin (fun i => y i * A i j)) :
    dot c x ≤ dot b y := by
  have h1 : dot c x ≤ dot (fun j => sumFin (fun i => y i * A i j)) x := by
    unfold dot
    apply sumFin_le_sumFin
    intro j
    exact Int.mul_le_mul_of_nonneg_right (hy_feas j) (hx_nonneg j)
  have h2 : dot y (fun i => dot (A i) x) ≤ dot b y := by
    unfold dot
    apply sumFin_le_sumFin
    intro i
    have hmul := Int.mul_le_mul_of_nonneg_left (hx_feas i) (hy_nonneg i)
    rw [Int.mul_comm (y i) (b i)] at hmul
    exact hmul
  rw [← bilinear_transpose] at h1
  omega

/-- Theorem 2 (Universal Complementary Slackness / Strong-Duality Global Optimality):
    If primal feasible x* and dual feasible y* achieve equal objective c^T x* = b^T y*,
    then x* maximizes c^T x over ALL primal feasible x, and y* minimizes b^T y over
    ALL dual feasible y! -/
theorem lp_global_optimality_from_zero_gap {m n : Nat} (A : Fin m → Fin n → Int)
    (b : Fin m → Int) (c : Fin n → Int)
    (xstar : Fin n → Int) (ystar : Fin m → Int)
    (hx_nn : ∀ j, 0 ≤ xstar j) (hx_f : ∀ i, dot (A i) xstar ≤ b i)
    (hy_nn : ∀ i, 0 ≤ ystar i) (hy_f : ∀ j, c j ≤ sumFin (fun i => ystar i * A i j))
    (hgap : dot c xstar = dot b ystar) :
    (∀ x : Fin n → Int, (∀ j, 0 ≤ x j) → (∀ i, dot (A i) x ≤ b i) → dot c x ≤ dot c xstar) ∧
    (∀ y : Fin m → Int, (∀ i, 0 ≤ y i) → (∀ j, c j ≤ sumFin (fun i => y i * A i j)) →
      dot b ystar ≤ dot b y) := by
  constructor
  · intro x hxn hxf
    have hw := lp_weak_duality A b c x ystar hxn hxf hy_nn hy_f
    omega
  · intro y hyn hyf
    have hw := lp_weak_duality A b c xstar y hx_nn hx_f hyn hyf
    omega

/-- Theorem 3 (Universal Farkas Lemma Soundness — Primal Infeasibility Certificate):
    For ALL m, n in Nat, if y >= 0 satisfies A^T y >= 0 and b^T y < 0,
    then NO x >= 0 can satisfy A x <= b! -/
theorem farkas_infeasibility_sound {m n : Nat} (A : Fin m → Fin n → Int)
    (b : Fin m → Int) (y : Fin m → Int)
    (hy_nn : ∀ i, 0 ≤ y i)
    (hy_AT : ∀ j, 0 ≤ sumFin (fun i => y i * A i j))
    (hy_b : dot b y < 0) :
    ¬ ∃ x : Fin n → Int, (∀ j, 0 ≤ x j) ∧ (∀ i, dot (A i) x ≤ b i) := by
  rintro ⟨x, hxn, hxf⟩
  have hw := lp_weak_duality A b (fun _ => 0) x y hxn hxf hy_nn hy_AT
  have hzero : dot (fun _ : Fin n => (0 : Int)) x = 0 := by
    unfold dot
    have hfun : (fun j : Fin n => (0 : Int) * x j) = (fun _ : Fin n => (0 : Int)) := by
      funext j; exact Int.zero_mul (x j)
    rw [hfun]
    exact sumFin_zero
  omega

/-! ## Section 3: Non-Degenerate Exact-Rational Banach Max-Norm Contraction -/

/-- Exact rational number num / den with strictly positive denominator den > 0. -/
structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den

/-- Cross-multiplied exact rational equality: a/b == c/d iff a * d = c * b. -/
def RatQ.eqv (x y : RatQ) : Prop :=
  x.num * (y.den : Int) = y.num * (x.den : Int)

/-- Scaled exact-rational max-norm bound on Fin n -> RatQ:
    For all i, |u_i - v_i| <= D / S, encoded division-free via exact cross-multiplication. -/
def ScaledDistLeQ {n : Nat} (S : Nat) (u v : Fin n → RatQ) (D : Nat) : Prop :=
  ∀ i : Fin n,
    -(D : Int) * (((u i).den : Int) * ((v i).den : Int)) ≤
      (S : Int) * ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int)) ∧
    (S : Int) * ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int)) ≤
      (D : Int) * (((u i).den : Int) * ((v i).den : Int))

/-- Iterate T^k(x). -/
def iter {X : Type} (T : X → X) : Nat → X → X
  | 0, x => x
  | k + 1, x => T (iter T k x)

private theorem cancel_pos_le {c a b : Int} (hc : 0 < c) (h : c * a ≤ c * b) : a ≤ b := by
  by_cases hab : a ≤ b
  · exact hab
  · have hlt : b < a := by omega
    have hmul : c * b < c * a := Int.mul_lt_mul_of_pos_left hlt hc
    omega

/-- ScaledDistLeQ is invariant under coordinatewise exact rational equivalence RatQ.eqv. -/
theorem scaledDistLeQ_congr {n : Nat} {S D : Nat} {u u' v v' : Fin n → RatQ}
    (hu : ∀ i, RatQ.eqv (u i) (u' i))
    (hv : ∀ i, RatQ.eqv (v i) (v' i))
    (h : ScaledDistLeQ S u v D) :
    ScaledDistLeQ S u' v' D := by
  intro i
  obtain ⟨hlo, hhi⟩ := h i
  have hui : (u i).num * ((u' i).den : Int) = (u' i).num * ((u i).den : Int) := hu i
  have hvi : (v i).num * ((v' i).den : Int) = (v' i).num * ((v i).den : Int) := hv i
  have hup : (0 : Int) < ((u i).den : Int) := by have := (u i).den_pos; omega
  have hvp : (0 : Int) < ((v i).den : Int) := by have := (v i).den_pos; omega
  have hu'p : (0 : Int) < ((u' i).den : Int) := by have := (u' i).den_pos; omega
  have hv'p : (0 : Int) < ((v' i).den : Int) := by have := (v' i).den_pos; omega
  have hc1 : (0 : Int) < ((u i).den : Int) * ((v i).den : Int) := Int.mul_pos hup hvp
  have hc2 : (0 : Int) < ((u' i).den : Int) * ((v' i).den : Int) := Int.mul_pos hu'p hv'p
  have hdiff_eq :
      (((u i).den : Int) * ((v i).den : Int)) *
        ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int)) =
      (((u' i).den : Int) * ((v' i).den : Int)) *
        ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int)) := by
    have t1 : ((u i).den : Int) * ((v i).den : Int) * ((u' i).num * ((v' i).den : Int)) =
        ((u' i).den : Int) * ((v' i).den : Int) * ((u i).num * ((v i).den : Int)) := by
      calc ((u i).den : Int) * ((v i).den : Int) * ((u' i).num * ((v' i).den : Int))
          = ((u' i).num * ((u i).den : Int)) * (((v i).den : Int) * ((v' i).den : Int)) := by
            simp only [Int.mul_assoc, Int.mul_left_comm]
        _ = ((u i).num * ((u' i).den : Int)) * (((v i).den : Int) * ((v' i).den : Int)) := by
            rw [← hui]
        _ = ((u' i).den : Int) * ((v' i).den : Int) * ((u i).num * ((v i).den : Int)) := by
            rw [Int.mul_comm ((v i).den : Int) ((v' i).den : Int)]
            simp only [Int.mul_assoc, Int.mul_left_comm]
    have t2 : ((u i).den : Int) * ((v i).den : Int) * ((v' i).num * ((u' i).den : Int)) =
        ((u' i).den : Int) * ((v' i).den : Int) * ((v i).num * ((u i).den : Int)) := by
      calc ((u i).den : Int) * ((v i).den : Int) * ((v' i).num * ((u' i).den : Int))
          = ((v' i).num * ((v i).den : Int)) * (((u i).den : Int) * ((u' i).den : Int)) := by
            simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
        _ = ((v i).num * ((v' i).den : Int)) * (((u i).den : Int) * ((u' i).den : Int)) := by
            rw [← hvi]
        _ = ((u' i).den : Int) * ((v' i).den : Int) * ((v i).num * ((u i).den : Int)) := by
            simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    rw [Int.mul_sub, Int.mul_sub, t1, t2]
  have hlo' : (((u i).den : Int) * ((v i).den : Int)) *
        (-(D : Int) * (((u' i).den : Int) * ((v' i).den : Int))) ≤
      (((u i).den : Int) * ((v i).den : Int)) *
        ((S : Int) * ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int))) := by
    have hmul := Int.mul_le_mul_of_nonneg_left hlo (Int.le_of_lt hc2)
    have hL : (((u i).den : Int) * ((v i).den : Int)) *
        (-(D : Int) * (((u' i).den : Int) * ((v' i).den : Int))) =
        (((u' i).den : Int) * ((v' i).den : Int)) *
        (-(D : Int) * (((u i).den : Int) * ((v i).den : Int))) := by
      simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    have hR : (((u i).den : Int) * ((v i).den : Int)) *
        ((S : Int) * ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int))) =
        (((u' i).den : Int) * ((v' i).den : Int)) *
        ((S : Int) * ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int))) := by
      calc (((u i).den : Int) * ((v i).den : Int)) *
            ((S : Int) * ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int)))
          = (S : Int) * ((((u i).den : Int) * ((v i).den : Int)) *
            ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int))) := by
            simp only [Int.mul_assoc, Int.mul_left_comm]
        _ = (S : Int) * ((((u' i).den : Int) * ((v' i).den : Int)) *
            ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int))) := by
            rw [hdiff_eq]
        _ = (((u' i).den : Int) * ((v' i).den : Int)) *
            ((S : Int) * ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int))) := by
            simp only [Int.mul_assoc, Int.mul_left_comm]
    rw [hL, hR]
    exact hmul
  have hhi' : (((u i).den : Int) * ((v i).den : Int)) *
        ((S : Int) * ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int))) ≤
      (((u i).den : Int) * ((v i).den : Int)) *
        ((D : Int) * (((u' i).den : Int) * ((v' i).den : Int))) := by
    have hmul := Int.mul_le_mul_of_nonneg_left hhi (Int.le_of_lt hc2)
    have hL : (((u i).den : Int) * ((v i).den : Int)) *
        ((S : Int) * ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int))) =
        (((u' i).den : Int) * ((v' i).den : Int)) *
        ((S : Int) * ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int))) := by
      calc (((u i).den : Int) * ((v i).den : Int)) *
            ((S : Int) * ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int)))
          = (S : Int) * ((((u i).den : Int) * ((v i).den : Int)) *
            ((u' i).num * ((v' i).den : Int) - (v' i).num * ((u' i).den : Int))) := by
            simp only [Int.mul_assoc, Int.mul_left_comm]
        _ = (S : Int) * ((((u' i).den : Int) * ((v' i).den : Int)) *
            ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int))) := by
            rw [hdiff_eq]
        _ = (((u' i).den : Int) * ((v' i).den : Int)) *
            ((S : Int) * ((u i).num * ((v i).den : Int) - (v i).num * ((u i).den : Int))) := by
            simp only [Int.mul_assoc, Int.mul_left_comm]
    have hR : (((u i).den : Int) * ((v i).den : Int)) *
        ((D : Int) * (((u' i).den : Int) * ((v' i).den : Int))) =
        (((u' i).den : Int) * ((v' i).den : Int)) *
        ((D : Int) * (((u i).den : Int) * ((v i).den : Int))) := by
      simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    rw [hL, hR]
    exact hmul
  exact ⟨cancel_pos_le hc1 hlo', cancel_pos_le hc1 hhi'⟩

/-- Constructive Bernoulli-type geometric growth bound: for all p < q and k in Nat,
    (p + 1 + k) * p^k <= q^(k + 1). -/
theorem geom_linear_lower_bound (p q k : Nat) (hpq : p < q) :
    (p + 1 + k) * p ^ k ≤ q ^ (k + 1) := by
  induction k with
  | zero =>
    simp only [Nat.add_zero, Nat.pow_zero, Nat.mul_one, Nat.zero_add, Nat.pow_one]
    omega
  | succ k ih =>
    have hqge : p + 1 ≤ q := hpq
    have hmul : (p + 1) * ((p + 1 + k) * p ^ k) ≤ q * q ^ (k + 1) :=
      Nat.mul_le_mul hqge ih
    have hqpow : q * q ^ (k + 1) = q ^ (k + 1 + 1) := by
      rw [Nat.pow_succ q (k + 1), Nat.mul_comm]
    have hexpand : (p + 1) * ((p + 1 + k) * p ^ k) =
        (p + 1 + k) * (p * p ^ k) + (p + 1 + k) * p ^ k := by
      rw [Nat.add_mul, Nat.one_mul]
      have h1 : p * ((p + 1 + k) * p ^ k) = (p + 1 + k) * (p * p ^ k) := by
        rw [← Nat.mul_assoc, Nat.mul_comm p (p + 1 + k), Nat.mul_assoc]
      rw [h1]
    have hppow : p * p ^ k = p ^ (k + 1) := by
      rw [Nat.pow_succ, Nat.mul_comm]
    have hstep : p ^ (k + 1) ≤ (p + 1 + k) * p ^ k := by
      rw [← hppow]
      exact Nat.mul_le_mul_right (p ^ k) (by omega)
    have hsum : (p + 1 + (k + 1)) * p ^ (k + 1) =
        (p + 1 + k) * p ^ (k + 1) + p ^ (k + 1) := by
      have hidx : p + 1 + (k + 1) = (p + 1 + k) + 1 := by omega
      rw [hidx, Nat.add_mul, Nat.one_mul]
    rw [hqpow] at hmul
    rw [hexpand, hppow] at hmul
    omega

/-- Constructive Archimedean separation for geometric ratios p < q:
    For any M in Nat, there exists k in Nat with M * p^k < q^k. -/
theorem archimedean_geom_gt (p q M : Nat) (hpq : p < q) :
    ∃ k : Nat, M * p ^ k < q ^ k := by
  cases p with
  | zero =>
    refine ⟨1, ?_⟩
    simp only [Nat.pow_one, Nat.mul_zero]
    omega
  | succ p' =>
    refine ⟨M * (p' + 1) + 1, ?_⟩
    have hgb := geom_linear_lower_bound (p' + 1) q (M * (p' + 1)) hpq
    have hpos : 0 < (p' + 1) ^ (M * (p' + 1)) := Nat.pow_pos (Nat.succ_pos p')
    have hpow : M * (p' + 1) ^ (M * (p' + 1) + 1) =
        (M * (p' + 1)) * (p' + 1) ^ (M * (p' + 1)) := by
      rw [Nat.pow_succ, Nat.mul_comm ((p' + 1) ^ (M * (p' + 1))) (p' + 1), ← Nat.mul_assoc]
    have hlt : (M * (p' + 1)) * (p' + 1) ^ (M * (p' + 1)) <
        (p' + 1 + 1 + M * (p' + 1)) * (p' + 1) ^ (M * (p' + 1)) :=
      Nat.mul_lt_mul_of_pos_right (by omega) hpos
    omega

/-- Theorem 4 (Universal Non-Degenerate Exact-Rational Banach Max-Norm Contraction
    k-Step Geometric Decay & Fixed-Point Uniqueness):
    For ANY dimension n in Nat, ANY exact rational contraction ratio p / q < 1 (p < q),
    and ANY operator T : (Fin n -> RatQ) -> (Fin n -> RatQ) obeying ScaledDistLeQ contraction:
    (a) For EVERY k in Nat, ScaledDistLeQ (q^k) (T^k x) (T^k y) (p^k * D);
    (b) Any two exact-rational fixed points x*, y* (T x* == x*, T y* == y*) with finite bound
        ScaledDistLeQ 1 x* y* D are coordinatewise equal in Q (∀ i, RatQ.eqv (x* i) (y* i))! -/
theorem max_norm_contraction_unique_and_decay {n : Nat} (p q : Nat) (hpq : p < q)
    (T : (Fin n → RatQ) → (Fin n → RatQ))
    (hcon : ∀ (S D : Nat) (u v : Fin n → RatQ),
      ScaledDistLeQ S u v D → ScaledDistLeQ (q * S) (T u) (T v) (p * D)) :
    (∀ (k D : Nat) (x y : Fin n → RatQ), ScaledDistLeQ 1 x y D →
      ScaledDistLeQ (q ^ k) (iter T k x) (iter T k y) (p ^ k * D)) ∧
    (∀ x y : Fin n → RatQ,
      (∀ i, RatQ.eqv (T x i) (x i)) → (∀ i, RatQ.eqv (T y i) (y i)) →
      (∃ D : Nat, ScaledDistLeQ 1 x y D) → ∀ i, RatQ.eqv (x i) (y i)) := by
  have hdecay : ∀ (k D : Nat) (x y : Fin n → RatQ), ScaledDistLeQ 1 x y D →
      ScaledDistLeQ (q ^ k) (iter T k x) (iter T k y) (p ^ k * D) := by
    intro k
    induction k with
    | zero =>
      intro D x y hD
      simpa [iter] using hD
    | succ k ih =>
      intro D x y hD
      have hprev := ih D x y hD
      have hstep := hcon (q ^ k) (p ^ k * D) (iter T k x) (iter T k y) hprev
      have hq : q * q ^ k = q ^ (k + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
      have hp : p * (p ^ k * D) = p ^ (k + 1) * D := by
        rw [← Nat.mul_assoc, Nat.pow_succ, Nat.mul_comm p (p ^ k)]
      rw [hq, hp] at hstep
      exact hstep
  refine ⟨hdecay, ?_⟩
  intro x y hfx hfy ⟨D, hD⟩
  -- By induction on k, fixed points x, y satisfy ScaledDistLeQ (q^k) x y (p^k * D) for every k!
  have hfix_k : ∀ k : Nat, ScaledDistLeQ (q ^ k) x y (p ^ k * D) := by
    intro k
    induction k with
    | zero =>
      simpa using hD
    | succ k ih =>
      have hstep := hcon (q ^ k) (p ^ k * D) x y ih
      have hq : q * q ^ k = q ^ (k + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
      have hp : p * (p ^ k * D) = p ^ (k + 1) * D := by
        rw [← Nat.mul_assoc, Nat.pow_succ, Nat.mul_comm p (p ^ k)]
      rw [hq, hp] at hstep
      exact scaledDistLeQ_congr hfx hfy hstep
  intro i
  unfold RatQ.eqv
  let diff : Int := (x i).num * ((y i).den : Int) - (y i).num * ((x i).den : Int)
  let prodDenNat : Nat := (x i).den * (y i).den
  obtain ⟨k, hk⟩ := archimedean_geom_gt p q (D * prodDenNat) hpq
  have hbi := hfix_k k i
  obtain ⟨hlo, hhi⟩ := hbi
  have hprod : ((x i).den : Int) * ((y i).den : Int) = (prodDenNat : Int) := by
    simp [prodDenNat]
  have hbound : ((p ^ k * D : Nat) : Int) * (((x i).den : Int) * ((y i).den : Int)) <
      ((q ^ k : Nat) : Int) := by
    have hnat : (p ^ k * D) * prodDenNat < q ^ k := by
      have heq : (p ^ k * D) * prodDenNat = (D * prodDenNat) * p ^ k := by
        rw [Nat.mul_assoc, Nat.mul_comm (p ^ k) (D * prodDenNat)]
      rw [heq]; exact hk
    have hint : (((p ^ k * D) * prodDenNat : Nat) : Int) < ((q ^ k : Nat) : Int) :=
      Int.ofNat_lt.mpr hnat
    simpa [hprod, Int.natCast_mul] using hint
  have hqk_pos : (0 : Int) < ((q ^ k : Nat) : Int) := by
    have hqpos : 0 < q := by omega
    have hpow : 0 < q ^ k := Nat.pow_pos hqpos
    omega
  have hdiff_zero : diff = 0 := by
    by_cases hgt : 0 < diff
    · have hge1 : (1 : Int) ≤ diff := by omega
      have hmul : ((q ^ k : Nat) : Int) * 1 ≤ ((q ^ k : Nat) : Int) * diff :=
        Int.mul_le_mul_of_nonneg_left hge1 (Int.le_of_lt hqk_pos)
      rw [Int.mul_one] at hmul
      dsimp only [diff] at hmul
      omega
    · by_cases hlt : diff < 0
      · have hle1 : diff ≤ -1 := by omega
        have hmul : ((q ^ k : Nat) : Int) * diff ≤ ((q ^ k : Nat) : Int) * (-1) :=
          Int.mul_le_mul_of_nonneg_left hle1 (Int.le_of_lt hqk_pos)
        have hneg : ((q ^ k : Nat) : Int) * (-1) = -((q ^ k : Nat) : Int) := by omega
        rw [hneg] at hmul
        dsimp only [diff] at hmul
        have hlo2 : -(((p ^ k * D : Nat) : Int) * (((x i).den : Int) * ((y i).den : Int))) ≤
            ((q ^ k : Nat) : Int) * ((x i).num * ((y i).den : Int) - (y i).num * ((x i).den : Int)) := by
          have : -((p ^ k * D : Nat) : Int) * (((x i).den : Int) * ((y i).den : Int)) =
              -(((p ^ k * D : Nat) : Int) * (((x i).den : Int) * ((y i).den : Int))) := Int.neg_mul _ _
          rw [← this]; exact hlo
        omega
      · omega
  dsimp only [diff] at hdiff_zero
  omega

/-! ## Section 4: Concrete Non-Constant 1/2-Contraction Witness in Q^2 -/

/-- Non-constant 2D exact-rational 1/2-contraction:
    T(x0, x1) = (1 + x1/2, 2 + x0/2). -/
def halfContract2 (u : Fin 2 → RatQ) : Fin 2 → RatQ
  | ⟨0, _⟩ => ⟨2 * ((u ⟨1, by omega⟩).den : Int) + (u ⟨1, by omega⟩).num,
               2 * (u ⟨1, by omega⟩).den,
               Nat.mul_pos (by omega) (u ⟨1, by omega⟩).den_pos⟩
  | ⟨1, _⟩ => ⟨4 * ((u ⟨0, by omega⟩).den : Int) + (u ⟨0, by omega⟩).num,
               2 * (u ⟨0, by omega⟩).den,
               Nat.mul_pos (by omega) (u ⟨0, by omega⟩).den_pos⟩

/-- Exact unique fixed point x* = (8/3, 10/3) of halfContract2. -/
def halfContract2Fix : Fin 2 → RatQ
  | ⟨0, _⟩ => ⟨8, 3, by omega⟩
  | ⟨1, _⟩ => ⟨10, 3, by omega⟩

/-- Proof that halfContract2 obeys ScaledDistLeQ contraction with p = 1, q = 2. -/
theorem halfContract2_is_contraction (S D : Nat) (u v : Fin 2 → RatQ)
    (h : ScaledDistLeQ S u v D) :
    ScaledDistLeQ (2 * S) (halfContract2 u) (halfContract2 v) (1 * D) := by
  have haux : ∀ (c : Int) (a b : RatQ),
      -(D : Int) * ((a.den : Int) * (b.den : Int)) ≤ (S : Int) * (a.num * (b.den : Int) - b.num * (a.den : Int)) ∧
      (S : Int) * (a.num * (b.den : Int) - b.num * (a.den : Int)) ≤ (D : Int) * ((a.den : Int) * (b.den : Int)) →
      -((1 * D : Nat) : Int) * (((2 * a.den : Nat) : Int) * ((2 * b.den : Nat) : Int)) ≤
        ((2 * S : Nat) : Int) * ((c * (a.den : Int) + a.num) * ((2 * b.den : Nat) : Int) -
                                 (c * (b.den : Int) + b.num) * ((2 * a.den : Nat) : Int)) ∧
      ((2 * S : Nat) : Int) * ((c * (a.den : Int) + a.num) * ((2 * b.den : Nat) : Int) -
                               (c * (b.den : Int) + b.num) * ((2 * a.den : Nat) : Int)) ≤
        ((1 * D : Nat) : Int) * (((2 * a.den : Nat) : Int) * ((2 * b.den : Nat) : Int)) := by
    intro c a b ⟨hlo, hhi⟩
    have h2 : ((2 : Nat) : Int) = 2 := rfl
    have hdiff :
        (c * (a.den : Int) + a.num) * ((2 * b.den : Nat) : Int) -
        (c * (b.den : Int) + b.num) * ((2 * a.den : Nat) : Int) =
        2 * (a.num * (b.den : Int) - b.num * (a.den : Int)) := by
      rw [Int.natCast_mul, Int.natCast_mul, h2, Int.add_mul, Int.add_mul]
      have hca : (c * (a.den : Int)) * (2 * (b.den : Int)) = (c * (b.den : Int)) * (2 * (a.den : Int)) := by
        simp only [Int.mul_assoc]
        rw [Int.mul_left_comm (a.den : Int) 2 (b.den : Int), Int.mul_left_comm (b.den : Int) 2 (a.den : Int),
            Int.mul_comm (a.den : Int) (b.den : Int)]
      have ha : a.num * (2 * (b.den : Int)) = 2 * (a.num * (b.den : Int)) := by
        simp only [Int.mul_left_comm]
      have hb : b.num * (2 * (a.den : Int)) = 2 * (b.num * (a.den : Int)) := by
        simp only [Int.mul_left_comm]
      rw [hca, ha, hb]
      omega
    have hden : ((2 * a.den : Nat) : Int) * ((2 * b.den : Nat) : Int) =
        4 * ((a.den : Int) * (b.den : Int)) := by
      rw [Int.natCast_mul, Int.natCast_mul, h2]
      have : (2 : Int) * (a.den : Int) * (2 * (b.den : Int)) = (2 * 2) * ((a.den : Int) * (b.den : Int)) := by
        simp only [Int.mul_assoc, Int.mul_left_comm]
      exact this
    rw [hdiff, hden, Nat.one_mul, Int.natCast_mul, h2]
    have hS : (2 * (S : Int)) * (2 * (a.num * (b.den : Int) - b.num * (a.den : Int))) =
        4 * ((S : Int) * (a.num * (b.den : Int) - b.num * (a.den : Int))) := by
      have : (2 * (S : Int)) * (2 * (a.num * (b.den : Int) - b.num * (a.den : Int))) =
          (2 * 2) * ((S : Int) * (a.num * (b.den : Int) - b.num * (a.den : Int))) := by
        simp only [Int.mul_assoc, Int.mul_left_comm]
      exact this
    have hL : -(D : Int) * (4 * ((a.den : Int) * (b.den : Int))) =
        4 * (-(D : Int) * ((a.den : Int) * (b.den : Int))) := by
      simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    have hR : (D : Int) * (4 * ((a.den : Int) * (b.den : Int))) =
        4 * ((D : Int) * ((a.den : Int) * (b.den : Int))) := by
      simp only [Int.mul_assoc, Int.mul_comm]
    rw [hS, hL, hR]
    exact ⟨Int.mul_le_mul_of_nonneg_left hlo (by omega), Int.mul_le_mul_of_nonneg_left hhi (by omega)⟩
  intro i
  match i with
  | ⟨0, _⟩ => exact haux 2 (u ⟨1, by omega⟩) (v ⟨1, by omega⟩) (h ⟨1, by omega⟩)
  | ⟨1, _⟩ => exact haux 4 (u ⟨0, by omega⟩) (v ⟨0, by omega⟩) (h ⟨0, by omega⟩)

/-- Proof that (8/3, 10/3) is an exact-rational fixed point of halfContract2. -/
theorem halfContract2_fixed_point (i : Fin 2) :
    RatQ.eqv (halfContract2 halfContract2Fix i) (halfContract2Fix i) := by
  match i with
  | ⟨0, _⟩ => rfl
  | ⟨1, _⟩ => rfl

/-- Proof that halfContract2 is genuinely non-constant on Q^2. -/
theorem halfContract2_nonconstant :
    ¬ RatQ.eqv
      (halfContract2 (fun _ => ⟨0, 1, by omega⟩) ⟨0, by omega⟩)
      (halfContract2 (fun _ => ⟨2, 1, by omega⟩) ⟨0, by omega⟩) := by
  intro h
  change (2 * (1 : Int) + 0) * ((2 * 1 : Nat) : Int) = (2 * (1 : Int) + 2) * ((2 * 1 : Nat) : Int) at h
  omega

end StrongPolyLPCore
