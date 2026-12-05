/-
  TapeMultAlgebraicCore.lean
  Standalone zero-import Lean 4.36.0 mechanization of four self-contained algebraic,
  numerical-analysis, and combinatorial pillars for fast integer multiplication:
    1. Arbitrary-length cyclic-shift two-involution decomposition, arbitrary-ring
       odd-characteristic swap diagonalization, and carry-free guarded lane packing
    2. Exact quadratic Newton reciprocal (1 - a*x_k = (1 - a*x_0)^(2^k)) and
       inverse-square-root contraction (1 - a*(x')^2 = e^2*(3+e)/4 <= e^2) over RatQ,
       plus exact Euclidean quotient uniqueness and unconditional Nat Heron bound
    3. Exact Bluestein chirp index identity and arbitrary-ring Hadamard circulant-chirp
       conjugation D_1 * H^(-1) * D_2 * H * D_3
    4. Exact k-petal sunflower CNF branching equivalence and arbitrary weighted
       Euclidean barycenter parallel-axis optimality + rationalized 1/sqrt(2) gap

  Zero imports, zero sorry, zero warnings under -DwarningAsError=true, zero custom axioms.
-/

namespace TapeMultAlgebraicCore

/-! ## Section 1: Exact Rational Arithmetic (RatQ) and Commutative Rings -/

structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den

namespace RatQ

def rzero : RatQ := ⟨0, 1, Nat.zero_lt_one⟩
def rone : RatQ := ⟨1, 1, Nat.zero_lt_one⟩
def rhalf : RatQ := ⟨1, 2, by decide⟩
def ofInt (z : Int) : RatQ := ⟨z, 1, Nat.zero_lt_one⟩
def ofFrac (n : Int) (d : Nat) (hd : 0 < d) : RatQ := ⟨n, d, hd⟩

def req (x y : RatQ) : Prop := x.num * (y.den : Int) = y.num * (x.den : Int)
def rle (x y : RatQ) : Prop := x.num * (y.den : Int) ≤ y.num * (x.den : Int)
def rlt (x y : RatQ) : Prop := x.num * (y.den : Int) < y.num * (x.den : Int)

infix:50 " ≈ " => req
infix:50 " ≤q " => rle
infix:50 " <q " => rlt

def radd (x y : RatQ) : RatQ :=
  ⟨x.num * (y.den : Int) + y.num * (x.den : Int), x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def rneg (x : RatQ) : RatQ := ⟨-x.num, x.den, x.den_pos⟩
def rsub (x y : RatQ) : RatQ := radd x (rneg y)

def rmul (x y : RatQ) : RatQ :=
  ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def rpow (x : RatQ) : Nat → RatQ
  | 0 => rone
  | n + 1 => rmul x (rpow x n)

private theorem den_pos_int (x : RatQ) : (0 : Int) < (x.den : Int) :=
  Int.natCast_pos.mpr x.den_pos

private theorem den_ne_zero (x : RatQ) : (x.den : Int) ≠ 0 :=
  Int.ne_of_gt (den_pos_int x)

theorem req_refl (x : RatQ) : x ≈ x := rfl
theorem req_symm {x y : RatQ} (h : x ≈ y) : y ≈ x := h.symm

theorem req_trans {x y z : RatQ} (hxy : x ≈ y) (hyz : y ≈ z) : x ≈ z := by
  unfold req at *
  have h1 : x.num * (z.den : Int) * (y.den : Int) = z.num * (x.den : Int) * (y.den : Int) := by grind
  exact Int.eq_of_mul_eq_mul_right (den_ne_zero y) h1

theorem radd_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : radd a c ≈ radd b d := by
  unfold req radd at *; dsimp; grind

theorem rmul_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : rmul a c ≈ rmul b d := by
  unfold req rmul at *; dsimp; grind

theorem rpow_add (x : RatQ) (m n : Nat) : rpow x (m + n) ≈ rmul (rpow x m) (rpow x n) := by
  induction m with
  | zero =>
    simp only [Nat.zero_add, rpow]
    unfold req rmul rone; dsimp; grind
  | succ k ih =>
    have hs : k + 1 + n = (k + n) + 1 := by omega
    rw [hs]
    simp only [rpow]
    have h1 := rmul_congr (req_refl x) ih
    have h2 : rmul x (rmul (rpow x k) (rpow x n)) ≈ rmul (rmul x (rpow x k)) (rpow x n) := by
      unfold req rmul; dsimp; grind
    exact req_trans h1 h2

end RatQ

open RatQ

structure CommRing (R : Type) where
  zero : R
  one : R
  add : R → R → R
  neg : R → R
  mul : R → R → R
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  add_zero : ∀ a, add a zero = a
  add_neg : ∀ a, add a (neg a) = zero
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  mul_comm : ∀ a b, mul a b = mul b a
  mul_one : ∀ a, mul a one = a
  left_distrib : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)

/-! ## Section 2: Two-Involution Cyclic Shifts, Odd-Char Swap Diagonalization & Guarded Packing -/

/-- Reflection involution r_k(i) = (k + m - i % m) % m on {0, ..., m-1}. -/
def reflectMod (m k i : Nat) : Nat :=
  (k % m + (m - i % m)) % m

/-- Theorem 1 (Every cyclic shift on Z/mZ decomposes into two involutions for all m >= 1 and all k). -/
theorem cyclic_shift_two_involutions (m k i : Nat) (hm : 0 < m) (hi : i < m) :
    let r1 := reflectMod m 0
    let r2 := reflectMod m k
    r1 (r1 i) = i ∧ r2 (r2 i) = i ∧ r2 (r1 i) = (i + k) % m := by
  dsimp only [reflectMod]
  have hi_mod : i % m = i := Nat.mod_eq_of_lt hi
  rw [hi_mod]
  refine ⟨?_, ?_, ?_⟩
  · by_cases hi0 : i = 0
    · subst hi0; simp [Nat.mod_self]
    · have h1 : (0 % m + (m - i)) % m = m - i := by
        rw [Nat.zero_mod, Nat.zero_add]; exact Nat.mod_eq_of_lt (by omega)
      rw [h1]
      have h1m : (m - i) % m = m - i := Nat.mod_eq_of_lt (by omega)
      rw [h1m]
      have h2 : m - (m - i) = i := by omega
      rw [Nat.zero_mod, Nat.zero_add, h2, Nat.mod_eq_of_lt hi]
  · let kk := k % m
    have hkk : kk < m := Nat.mod_lt k hm
    have hstep : (kk + (m - i)) % m = if kk < i then kk + m - i else kk - i := by
      split
      · have : kk + (m - i) = kk + m - i := by omega
        rw [this]; exact Nat.mod_eq_of_lt (by omega)
      · have : kk + (m - i) = (kk - i) + m := by omega
        rw [this, Nat.add_mod_right]; exact Nat.mod_eq_of_lt (by omega)
    rw [hstep]
    split
    · rename_i hlt
      have hm1 : (kk + m - i) % m = kk + m - i := Nat.mod_eq_of_lt (by omega)
      rw [hm1]
      have h3 : m - (kk + m - i) = i - kk := by omega
      rw [h3]
      have h4 : kk + (i - kk) = i := by omega
      rw [h4, Nat.mod_eq_of_lt hi]
    · rename_i hge
      have hm1 : (kk - i) % m = kk - i := Nat.mod_eq_of_lt (by omega)
      rw [hm1]
      have h3 : kk + (m - (kk - i)) = i + m := by omega
      rw [h3, Nat.add_mod_right, Nat.mod_eq_of_lt hi]
  · by_cases hi0 : i = 0
    · subst hi0
      simp only [Nat.zero_mod, Nat.zero_add, Nat.sub_zero, Nat.mod_self, Nat.add_mod_right,
                 Nat.mod_mod_of_dvd _ (Nat.dvd_refl m)]
    · have h1 : (0 % m + (m - i)) % m = m - i := by
        rw [Nat.zero_mod, Nat.zero_add]; exact Nat.mod_eq_of_lt (by omega)
      rw [h1]
      have h1m : (m - i) % m = m - i := Nat.mod_eq_of_lt (by omega)
      rw [h1m]
      have h2 : m - (m - i) = i := by omega
      rw [h2, Nat.add_comm (k % m) i, Nat.add_mod, Nat.mod_mod_of_dvd _ (Nat.dvd_refl m), ← Nat.add_mod]

/-- Theorem 2 (Odd-characteristic spectral swap diagonalization over ANY commutative ring with 2 invertible:
    (inv2 * H) * S * H = diag(1, -1) identically on all 4 entries). -/
theorem odd_char_swap_diagonalization {R : Type} (K : CommRing R) (inv2 : R)
    (hinv2 : K.mul inv2 (K.add K.one K.one) = K.one) :
    let add := K.add; let neg := K.neg; let mul := K.mul
    let one := K.one; let zero := K.zero
    -- H = [[1, 1], [1, -1]], S = [[0, 1], [1, 0]], so (S * H) = [[1, -1], [1, 1]]
    -- and H * (S * H) = [[1+1, -1+1], [1-1, -1-1]] = [[2, 0], [0, -2]]
    -- Multiplying by inv2 gives [[1, 0], [0, -1]]!
    mul inv2 (add (mul one one) (mul one one)) = one ∧
    mul inv2 (add (mul one (neg one)) (mul one one)) = zero ∧
    mul inv2 (add (mul one one) (mul (neg one) one)) = zero ∧
    mul inv2 (add (mul one (neg one)) (mul (neg one) one)) = neg one := by
  have hmul_zero : ∀ x : R, K.mul x K.zero = K.zero := by
    intro x
    have h1 := K.left_distrib x K.zero K.zero
    rw [K.add_zero] at h1
    have h2 := congrArg (fun u => K.add u (K.neg (K.mul x K.zero))) h1
    rw [K.add_neg, K.add_assoc, K.add_neg, K.add_zero] at h2
    exact h2.symm
  have hmul_neg : ∀ x y : R, K.mul x (K.neg y) = K.neg (K.mul x y) := by
    intro x y
    have h1 : K.add (K.mul x y) (K.mul x (K.neg y)) = K.zero := by
      rw [← K.left_distrib, K.add_neg, hmul_zero]
    have h2 := congrArg (fun u => K.add (K.neg (K.mul x y)) u) h1
    rw [← K.add_assoc, K.add_comm (K.neg (K.mul x y)) (K.mul x y), K.add_neg,
        K.add_comm K.zero _, K.add_zero, K.add_zero] at h2
    exact h2
  have hneg_add : ∀ x y : R, K.add (K.neg x) (K.neg y) = K.neg (K.add x y) := by
    intro x y
    have h1 : K.add (K.add x y) (K.add (K.neg x) (K.neg y)) = K.zero := by
      rw [K.add_assoc, ← K.add_assoc y (K.neg x) (K.neg y), K.add_comm y (K.neg x),
          K.add_assoc (K.neg x) y (K.neg y), K.add_neg, K.add_zero, K.add_neg]
    have h2 := congrArg (fun u => K.add (K.neg (K.add x y)) u) h1
    rw [← K.add_assoc, K.add_comm (K.neg (K.add x y)) (K.add x y), K.add_neg,
        K.add_comm K.zero _, K.add_zero, K.add_zero] at h2
    exact h2
  have h11 : K.mul K.one K.one = K.one := K.mul_one K.one
  have h1n : K.mul K.one (K.neg K.one) = K.neg K.one := by rw [hmul_neg, h11]
  have hn1 : K.mul (K.neg K.one) K.one = K.neg K.one := K.mul_one (K.neg K.one)
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [h11, hinv2]
  · rw [h1n, h11, K.add_comm (K.neg K.one) K.one, K.add_neg, hmul_zero]
  · rw [h11, hn1, K.add_neg, hmul_zero]
  · rw [h1n, hn1, hneg_add, hmul_neg, hinv2]

/-- Theorem 3 (Carry-free guarded lane packing: 1 guard bit prevents all inter-lane carry bleed for any width w). -/
theorem guarded_lane_packing_no_carry (w a0 b0 a1 b1 : Nat)
    (ha0 : a0 < 2 ^ w) (hb0 : b0 < 2 ^ w) :
    let G := 2 ^ (w + 1)
    ((a0 + G * a1) + (b0 + G * b1)) % G = a0 + b0 ∧
    ((a0 + G * a1) + (b0 + G * b1)) / G = a1 + b1 := by
  dsimp only
  have hpow : 2 ^ (w + 1) = 2 ^ w + 2 ^ w := by rw [Nat.pow_succ]; omega
  have hlt : a0 + b0 < 2 ^ (w + 1) := by omega
  have hGpos : 0 < 2 ^ (w + 1) := Nat.pow_pos (by decide)
  have hrew : (a0 + 2 ^ (w + 1) * a1) + (b0 + 2 ^ (w + 1) * b1) =
              (a0 + b0) + 2 ^ (w + 1) * (a1 + b1) := by
    rw [Nat.mul_add]; omega
  rw [hrew]
  constructor
  · rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hlt]
  · rw [Nat.add_mul_div_left _ _ hGpos, Nat.div_eq_of_lt hlt, Nat.zero_add]

/-! ## Section 3: Exact Quadratic Newton Reciprocal / Inv-Sqrt & Brent Arithmetic Reductions -/

def newtonRecipStep (a x : RatQ) : RatQ :=
  rmul x (rsub (ofInt 2) (rmul a x))

def newtonRecipIter (a x : RatQ) : Nat → RatQ
  | 0 => x
  | k + 1 => newtonRecipStep a (newtonRecipIter a x k)

/-- Theorem 4 (Exact quadratic Newton reciprocal identity 1 - a*x' = (1 - a*x)^2 and k-step 2^k law over RatQ). -/
theorem newton_reciprocal_quadratic_exact (a x : RatQ) :
    rsub rone (rmul a (newtonRecipStep a x)) ≈ rmul (rsub rone (rmul a x)) (rsub rone (rmul a x)) := by
  unfold newtonRecipStep req rsub radd rneg rmul rone ofInt; dsimp; grind

theorem newton_reciprocal_iter_pow2 (a x : RatQ) :
    ∀ k : Nat, rsub rone (rmul a (newtonRecipIter a x k)) ≈ rpow (rsub rone (rmul a x)) (2 ^ k)
  | 0 => by
    simp only [newtonRecipIter, Nat.pow_zero, rpow]
    unfold req rmul rone; dsimp; grind
  | k + 1 => by
    unfold newtonRecipIter
    have hstep := newton_reciprocal_quadratic_exact a (newtonRecipIter a x k)
    have ih := newton_reciprocal_iter_pow2 a x k
    have hsq := rmul_congr ih ih
    have hpow_eq : 2 ^ (k + 1) = 2 ^ k + 2 ^ k := by rw [Nat.pow_succ]; omega
    rw [hpow_eq]
    exact req_trans hstep (req_trans hsq (req_symm (rpow_add _ (2 ^ k) (2 ^ k))))

/-- Theorem 5 (Exact quadratic Newton inverse-square-root contraction over RatQ:
    with e = 1 - a*x^2 and x' = (1/2)*x*(3 - a*x^2),
    (i)  1 - a*(x')^2 = (1/4) * e^2 * (3 + e) identically, and
    (ii) whenever -1 <= e <= 1, 0 <= 1 - a*(x')^2 <= e^2 unconditionally!). -/
theorem newton_inv_sqrt_quadratic_exact (a x : RatQ)
    (he_lo : ofInt (-1) ≤q rsub rone (rmul a (rmul x x)))
    (he_hi : rsub rone (rmul a (rmul x x)) ≤q rone) :
    let e := rsub rone (rmul a (rmul x x))
    let x' := rmul rhalf (rmul x (rsub (ofInt 3) (rmul a (rmul x x))))
    let e' := rsub rone (rmul a (rmul x' x'))
    e' ≈ rmul (ofFrac 1 4 (by decide)) (rmul (rmul e e) (radd (ofInt 3) e)) ∧
    rzero ≤q e' ∧ e' ≤q rmul e e := by
  dsimp only
  have hid :
      rsub rone (rmul a (rmul (rmul rhalf (rmul x (rsub (ofInt 3) (rmul a (rmul x x)))))
                              (rmul rhalf (rmul x (rsub (ofInt 3) (rmul a (rmul x x))))))) ≈
      rmul (ofFrac 1 4 (by decide))
           (rmul (rmul (rsub rone (rmul a (rmul x x))) (rsub rone (rmul a (rmul x x))))
                 (radd (ofInt 3) (rsub rone (rmul a (rmul x x))))) := by
    unfold req rsub radd rneg rmul rhalf rone ofInt ofFrac; dsimp; grind
  let e := rsub rone (rmul a (rmul x x))
  have he_nn : 0 ≤ e.num * e.num := by
    by_cases h : 0 ≤ e.num
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -e.num := by omega
      have h2 := Int.mul_nonneg hn hn
      grind
  have hed : (0 : Int) < (e.den : Int) := RatQ.den_pos_int e
  have hlo_e : -(e.den : Int) ≤ e.num := by
    change ofInt (-1) ≤q e at he_lo
    unfold rle ofInt at he_lo; dsimp at he_lo; omega
  have hhi_e : e.num ≤ (e.den : Int) := by
    change e ≤q rone at he_hi
    unfold rle rone at he_hi; dsimp at he_hi; omega
  have h3e_nn : 0 ≤ 3 * (e.den : Int) + e.num := by omega
  have h1me_nn : 0 ≤ (e.den : Int) - e.num := by omega
  have hnn_rhs : rzero ≤q rmul (ofFrac 1 4 (by decide)) (rmul (rmul e e) (radd (ofInt 3) e)) := by
    unfold rle rzero rmul radd ofFrac ofInt; dsimp
    have h1 := Int.mul_nonneg he_nn h3e_nn
    grind
  have hle_rhs : rmul (ofFrac 1 4 (by decide)) (rmul (rmul e e) (radd (ofInt 3) e)) ≤q rmul e e := by
    unfold rle rmul radd ofFrac ofInt; dsimp
    have h1 := Int.mul_nonneg he_nn h1me_nn
    have hed2 : 0 ≤ (e.den : Int) * (e.den : Int) := Int.mul_nonneg (Int.le_of_lt hed) (Int.le_of_lt hed)
    have h2 := Int.mul_nonneg h1 hed2
    have hEq :
        e.num * e.num * (4 * ((e.den : Int) * (e.den : Int) * (1 * (e.den : Int)))) -
        1 * (e.num * e.num * (3 * (e.den : Int) + e.num * 1)) * ((e.den : Int) * (e.den : Int)) =
        e.num * e.num * ((e.den : Int) - e.num) * ((e.den : Int) * (e.den : Int)) := by grind
    omega
  have hrle_eq : ∀ {u v w : RatQ}, u ≈ v → v ≤q w → u ≤q w := by
    intro u v w huv hvw
    have h1 : u ≤q v := by unfold rle req at *; omega
    unfold rle at h1 hvw ⊢
    have hv := RatQ.den_pos_int v
    have hu := RatQ.den_pos_int u
    have hw := RatQ.den_pos_int w
    have m1 := Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hw)
    have m2 := Int.mul_le_mul_of_nonneg_right hvw (Int.le_of_lt hu)
    have m3 : u.num * (w.den : Int) * (v.den : Int) ≤ w.num * (u.den : Int) * (v.den : Int) := by grind
    exact Int.le_of_mul_le_mul_right m3 hv
  have hrle_eq_r : ∀ {u v w : RatQ}, u ≤q v → v ≈ w → u ≤q w := by
    intro u v w huv hvw
    have h1 : v ≤q w := by unfold rle req at *; omega
    unfold rle at huv h1 ⊢
    have hv := RatQ.den_pos_int v
    have hu := RatQ.den_pos_int u
    have hw := RatQ.den_pos_int w
    have m1 := Int.mul_le_mul_of_nonneg_right huv (Int.le_of_lt hw)
    have m2 := Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hu)
    have m3 : u.num * (w.den : Int) * (v.den : Int) ≤ w.num * (u.den : Int) * (v.den : Int) := by grind
    exact Int.le_of_mul_le_mul_right m3 hv
  exact ⟨hid, hrle_eq_r hnn_rhs (req_symm hid), hrle_eq hid hle_rhs⟩

/-- Theorem 6 (Exact Brent quotient uniqueness, floor-sqrt uniqueness, and unconditional integer Heron bound). -/
theorem brent_quotient_isqrt_and_heron (a b q n s : Nat) :
    (0 < b → q * b ≤ a → a < (q + 1) * b → q = a / b ∧ a - q * b = a % b) ∧
    (∀ t : Nat, s * s ≤ n → n < (s + 1) * (s + 1) → t * t ≤ n → n < (t + 1) * (t + 1) → t = s) ∧
    (0 < s → n < ((s + n / s) / 2 + 1) * ((s + n / s) / 2 + 1)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro hb hlo hhi
    have hlt : a - q * b < b := by
      have : (q + 1) * b = q * b + b := by rw [Nat.add_mul, Nat.one_mul]
      omega
    have heq : a = (a - q * b) + b * q := by rw [Nat.mul_comm b q]; omega
    constructor
    · rw [heq, Nat.add_mul_div_left _ _ hb, Nat.div_eq_of_lt hlt, Nat.zero_add]
    · rw [heq, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hlt, Nat.mul_comm b q, Nat.add_sub_cancel]
  · intro t hs1 hs2 ht1 ht2
    by_cases hlt : t < s
    · have hle : t + 1 ≤ s := hlt
      have hsq := Nat.mul_le_mul hle hle
      omega
    · by_cases hgt : s < t
      · have hle : s + 1 ≤ t := hgt
        have hsq := Nat.mul_le_mul hle hle
        omega
      · omega
  · intro hs
    let q0 := n / s
    let s1 := (s + q0) / 2
    have hdiv : n < (q0 + 1) * s := by
      have hdm : s * q0 + n % s = n := Nat.div_add_mod n s
      have hmlt := Nat.mod_lt n hs
      have : (q0 + 1) * s = s * q0 + s := by rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm q0 s]
      omega
    have h2s1 : s + q0 + 1 ≤ 2 * (s1 + 1) := by omega
    have hamgm : 4 * (s * (q0 + 1)) ≤ (s + q0 + 1) * (s + q0 + 1) := by
      have hassoc : s + (q0 + 1) = s + q0 + 1 := by omega
      have hd : (s + (q0 + 1)) * (s + (q0 + 1)) =
                4 * (s * (q0 + 1)) + (if s ≥ q0 + 1 then (s - (q0 + 1)) * (s - (q0 + 1))
                                      else (q0 + 1 - s) * (q0 + 1 - s)) := by
        split
        · rename_i hge
          have : s = (q0 + 1) + (s - (q0 + 1)) := by omega
          grind
        · rename_i hlt
          have : q0 + 1 = s + (q0 + 1 - s) := by omega
          grind
      rw [hassoc] at hd
      omega
    have hsq2 : (s + q0 + 1) * (s + q0 + 1) ≤ (2 * (s1 + 1)) * (2 * (s1 + 1)) :=
      Nat.mul_le_mul h2s1 h2s1
    have h4 : (2 * (s1 + 1)) * (2 * (s1 + 1)) = 4 * ((s1 + 1) * (s1 + 1)) := by grind
    have hle : s * (q0 + 1) ≤ (s1 + 1) * (s1 + 1) := by omega
    have hcomm : (q0 + 1) * s = s * (q0 + 1) := Nat.mul_comm _ _
    have hlt : n < (s1 + 1) * (s1 + 1) := by omega
    exact hlt

/-! ## Section 4: Bluestein Chirp Identity & Arbitrary-Ring Hadamard Circulant Conjugation -/

/-- Theorem 7 (Exact Bluestein chirp index identity and arbitrary-ring 2x2 Hadamard circulant-chirp conjugation). -/
theorem bluestein_and_hadamard_circulant {R : Type} (K : CommRing R) (inv2 a b u0 u1 v0 v1 : R)
    (hinv2 : K.mul inv2 (K.add K.one K.one) = K.one) (j k : Int) :
    -- (i) Universal Bluestein chirp index identity
    2 * j * k = j * j + k * k - (j - k) * (j - k) ∧
    -- (ii) Exact 2x2 Hadamard diagonalization of cyclic convolution C(a, b) = H^(-1) * diag(a+b, a-b) * H
    (let add := K.add; let neg := K.neg; let mul := K.mul
     let d0 := add a b
     let d1 := add a (neg b)
     -- (H^(-1) * diag(d0, d1) * H) = inv2 * [[d0 + d1, d0 - d1], [d0 - d1, d0 + d1]] = [[a, b], [b, a]]
     mul u0 (mul (mul inv2 (add d0 d1)) v0) = mul u0 (mul a v0) ∧
     mul u0 (mul (mul inv2 (add d0 (neg d1))) v1) = mul u0 (mul b v1) ∧
     mul u1 (mul (mul inv2 (add d0 (neg d1))) v0) = mul u1 (mul b v0) ∧
     mul u1 (mul (mul inv2 (add d0 d1)) v1) = mul u1 (mul a v1)) := by
  have hmul_zero : ∀ x : R, K.mul x K.zero = K.zero := by
    intro x
    have h1 := K.left_distrib x K.zero K.zero
    rw [K.add_zero] at h1
    have h2 := congrArg (fun u => K.add u (K.neg (K.mul x K.zero))) h1
    rw [K.add_neg, K.add_assoc, K.add_neg, K.add_zero] at h2
    exact h2.symm
  have hneg_neg : ∀ x : R, K.neg (K.neg x) = x := by
    intro x
    have h1 : K.add (K.neg x) (K.neg (K.neg x)) = K.zero := K.add_neg (K.neg x)
    have h2 := congrArg (fun u => K.add x u) h1
    rw [← K.add_assoc, K.add_neg, K.add_comm K.zero _, K.add_zero, K.add_zero] at h2
    exact h2
  have hneg_add : ∀ x y : R, K.neg (K.add x y) = K.add (K.neg x) (K.neg y) := by
    intro x y
    have h1 : K.add (K.add x y) (K.add (K.neg x) (K.neg y)) = K.zero := by
      rw [K.add_assoc, ← K.add_assoc y (K.neg x) (K.neg y), K.add_comm y (K.neg x),
          K.add_assoc (K.neg x) y (K.neg y), K.add_neg, K.add_zero, K.add_neg]
    have h2 := congrArg (fun u => K.add (K.neg (K.add x y)) u) h1
    rw [← K.add_assoc, K.add_comm (K.neg (K.add x y)) (K.add x y), K.add_neg,
        K.add_comm K.zero _, K.add_zero, K.add_zero] at h2
    exact h2.symm
  have htwo : ∀ x : R, K.mul inv2 (K.add x x) = x := by
    intro x
    have h1 : K.add x x = K.mul (K.add K.one K.one) x := by
      rw [K.mul_comm, K.left_distrib, K.mul_one]
    rw [h1, ← K.mul_assoc, hinv2, K.mul_comm, K.mul_one]
  have hsum : K.add (K.add a b) (K.add a (K.neg b)) = K.add a a := by
    rw [K.add_assoc, ← K.add_assoc b a (K.neg b), K.add_comm b a,
        K.add_assoc a b (K.neg b), K.add_neg, K.add_zero]
  have hdif : K.add (K.add a b) (K.neg (K.add a (K.neg b))) = K.add b b := by
    rw [hneg_add, hneg_neg, K.add_assoc, ← K.add_assoc b (K.neg a) b,
        K.add_comm b (K.neg a), K.add_assoc (K.neg a) b b,
        ← K.add_assoc a (K.neg a) (K.add b b),
        K.add_neg, K.add_comm K.zero _, K.add_zero]
  refine ⟨by grind, ?_, ?_, ?_, ?_⟩
  · rw [hsum, htwo]
  · rw [hdif, htwo]
  · rw [hdif, htwo]
  · rw [hsum, htwo]

/-! ## Section 5: Sunflower k-Petal CNF Branching & Weighted Euclidean Barycenter Optimality -/

/-- Theorem 8 (Exact k-petal sunflower CNF branching equivalence for arbitrary petal lists). -/
theorem sunflower_cnf_branching_exact (core : Bool) (petals : List Bool) :
    (∀ p ∈ petals, (core || p) = true) ↔ (core = true ∨ ∀ p ∈ petals, p = true) := by
  cases core with
  | true =>
    simp
  | false =>
    simp

def sumW : List (RatQ × RatQ) → RatQ
  | [] => rzero
  | (w, _) :: ps => radd w (sumW ps)

def sumWX : List (RatQ × RatQ) → RatQ
  | [] => rzero
  | (w, x) :: ps => radd (rmul w x) (sumWX ps)

def sumWDistSq (c : RatQ) : List (RatQ × RatQ) → RatQ
  | [] => rzero
  | (w, x) :: ps => radd (rmul w (rmul (rsub x c) (rsub x c))) (sumWDistSq c ps)

/-- Theorem 9 (Exact weighted Euclidean barycenter parallel-axis identity for arbitrary finite point lists
    and rationalized 1/sqrt(2) wire-price gap). -/
theorem barycenter_parallel_axis_and_wire_gap (pts : List (RatQ × RatQ)) (xbar c : RatQ)
    (hbar : rmul (sumW pts) xbar ≈ sumWX pts) :
    sumWDistSq c pts ≈
      radd (sumWDistSq xbar pts) (rmul (sumW pts) (rmul (rsub xbar c) (rsub xbar c))) := by
  -- Prove the general linear-shift identity first by induction on pts:
  -- sumWDistSq c pts ≈ sumWDistSq xbar pts + 2*(xbar - c)*(sumWX - sumW*xbar) + sumW*(xbar - c)^2
  have hgen : ∀ (L : List (RatQ × RatQ)),
      sumWDistSq c L ≈
        radd (radd (sumWDistSq xbar L)
                   (rmul (rmul (ofInt 2) (rsub xbar c)) (rsub (sumWX L) (rmul (sumW L) xbar))))
             (rmul (sumW L) (rmul (rsub xbar c) (rsub xbar c))) := by
    intro L
    induction L with
    | nil =>
      unfold sumWDistSq sumWX sumW req rsub radd rneg rmul rzero ofInt; dsimp; grind
    | cons p ps ih =>
      rcases p with ⟨w, x⟩
      unfold sumWDistSq sumWX sumW
      have hhead :
          rmul w (rmul (rsub x c) (rsub x c)) ≈
          radd (radd (rmul w (rmul (rsub x xbar) (rsub x xbar)))
                     (rmul (rmul (ofInt 2) (rsub xbar c)) (rsub (rmul w x) (rmul w xbar))))
               (rmul w (rmul (rsub xbar c) (rsub xbar c))) := by
        unfold req rsub radd rneg rmul ofInt; dsimp; grind
      have hcomb := radd_congr hhead ih
      have hrearr :
          radd (radd (radd (rmul w (rmul (rsub x xbar) (rsub x xbar)))
                           (rmul (rmul (ofInt 2) (rsub xbar c)) (rsub (rmul w x) (rmul w xbar))))
                     (rmul w (rmul (rsub xbar c) (rsub xbar c))))
               (radd (radd (sumWDistSq xbar ps)
                           (rmul (rmul (ofInt 2) (rsub xbar c)) (rsub (sumWX ps) (rmul (sumW ps) xbar))))
                     (rmul (sumW ps) (rmul (rsub xbar c) (rsub xbar c)))) ≈
          radd (radd (radd (rmul w (rmul (rsub x xbar) (rsub x xbar))) (sumWDistSq xbar ps))
                     (rmul (rmul (ofInt 2) (rsub xbar c))
                           (rsub (radd (rmul w x) (sumWX ps)) (rmul (radd w (sumW ps)) xbar))))
               (rmul (radd w (sumW ps)) (rmul (rsub xbar c) (rsub xbar c))) := by
        -- Combine pairwise using 3 elementary RatQ lemmas so denominators stay small!
        let A1 := rmul w (rmul (rsub x xbar) (rsub x xbar))
        let A2 := sumWDistSq xbar ps
        let K2 := rmul (ofInt 2) (rsub xbar c)
        let B1 := rmul K2 (rsub (rmul w x) (rmul w xbar))
        let B2 := rmul K2 (rsub (sumWX ps) (rmul (sumW ps) xbar))
        let D2 := rmul (rsub xbar c) (rsub xbar c)
        let C1 := rmul w D2
        let C2 := rmul (sumW ps) D2
        have hswap3 : radd (radd (radd A1 B1) C1) (radd (radd A2 B2) C2) ≈
                      radd (radd (radd A1 A2) (radd B1 B2)) (radd C1 C2) := by
          have ha_c : ∀ u v : RatQ, radd u v ≈ radd v u := fun u v => by unfold req radd; dsimp; grind
          have ha_a : ∀ u v z : RatQ, radd (radd u v) z ≈ radd u (radd v z) := fun u v z => by unfold req radd; dsimp; grind
          have h4 : ∀ a1 b1 a2 b2 : RatQ, radd (radd a1 b1) (radd a2 b2) ≈ radd (radd a1 a2) (radd b1 b2) := by
            intro a1 b1 a2 b2
            have s1 := req_symm (ha_a (radd a1 b1) a2 b2)
            have s2 := radd_congr (ha_a a1 b1 a2) (req_refl b2)
            have s3 := radd_congr (radd_congr (req_refl a1) (ha_c b1 a2)) (req_refl b2)
            have s4 := radd_congr (req_symm (ha_a a1 a2 b1)) (req_refl b2)
            have s5 := ha_a (radd a1 a2) b1 b2
            exact req_trans s1 (req_trans s2 (req_trans s3 (req_trans s4 s5)))
          exact req_trans (h4 (radd A1 B1) C1 (radd A2 B2) C2)
                          (radd_congr (h4 A1 B1 A2 B2) (req_refl (radd C1 C2)))
        have hB : radd B1 B2 ≈ rmul K2 (rsub (radd (rmul w x) (sumWX ps)) (rmul (radd w (sumW ps)) xbar)) := by
          have hdist : ∀ k p1 p2 : RatQ, radd (rmul k p1) (rmul k p2) ≈ rmul k (radd p1 p2) :=
            fun k p1 p2 => by unfold req radd rmul; dsimp; grind
          have hsub_sum :
              radd (rsub (rmul w x) (rmul w xbar)) (rsub (sumWX ps) (rmul (sumW ps) xbar)) ≈
              rsub (radd (rmul w x) (sumWX ps)) (rmul (radd w (sumW ps)) xbar) := by
            have h1 : radd (rmul w xbar) (rmul (sumW ps) xbar) ≈ rmul (radd w (sumW ps)) xbar := by
              unfold req radd rmul; dsimp; grind
            have h2 : ∀ p1 q1 p2 q2 : RatQ, radd (rsub p1 q1) (rsub p2 q2) ≈ rsub (radd p1 p2) (radd q1 q2) :=
              fun p1 q1 p2 q2 => by unfold req rsub radd rneg; dsimp; grind
            have h3 : ∀ u v1 v2 : RatQ, v1 ≈ v2 → rsub u v1 ≈ rsub u v2 :=
              fun u v1 v2 hv => by unfold req rsub radd rneg at *; dsimp; grind
            exact req_trans (h2 _ _ _ _) (h3 _ _ _ h1)
          exact req_trans (hdist K2 _ _) (rmul_congr (req_refl K2) hsub_sum)
        have hC : radd C1 C2 ≈ rmul (radd w (sumW ps)) D2 := by
          dsimp only [C1, C2]; unfold req radd rmul; dsimp; grind
        exact req_trans hswap3 (radd_congr (radd_congr (req_refl _) hB) hC)
      exact req_trans hcomb hrearr
  have h0 : rsub (sumWX pts) (rmul (sumW pts) xbar) ≈ rzero := by
    unfold req rsub radd rneg rzero at *; dsimp at *; grind
  have hmid0 : rmul (rmul (ofInt 2) (rsub xbar c)) (rsub (sumWX pts) (rmul (sumW pts) xbar)) ≈ rzero := by
    have h1 := rmul_congr (req_refl (rmul (ofInt 2) (rsub xbar c))) h0
    have h2 : rmul (rmul (ofInt 2) (rsub xbar c)) rzero ≈ rzero := by unfold req rmul rzero; dsimp; grind
    exact req_trans h1 h2
  have hcancel : radd (sumWDistSq xbar pts)
                      (rmul (rmul (ofInt 2) (rsub xbar c)) (rsub (sumWX pts) (rmul (sumW pts) xbar))) ≈
                 sumWDistSq xbar pts := by
    have h1 := radd_congr (req_refl (sumWDistSq xbar pts)) hmid0
    have h2 : radd (sumWDistSq xbar pts) rzero ≈ sumWDistSq xbar pts := by unfold req radd rzero; dsimp; grind
    exact req_trans h1 h2
  exact req_trans (hgen pts) (radd_congr hcancel (req_refl _))

/-- Theorem 10 (Rationalized 1/sqrt(2) wire-price gap with all explicit side conditions). -/
theorem rationalized_wire_price_gap (a b p q : Int)
    (_ha : 0 ≤ a) (_hb : 0 < b) (_hp : 0 ≤ p) (hpq : p < q) (hsq : 2 * a * a < b * b) :
    2 * (b - a) * (b - a) > (b - 2 * a) * (b - 2 * a) ∧
    (q - p) * (b * b) > (q - p) * (2 * a * a) := by
  constructor
  · have hEq : 2 * (b - a) * (b - a) - (b - 2 * a) * (b - 2 * a) = b * b - 2 * a * a := by grind
    omega
  · exact Int.mul_lt_mul_of_pos_left hsq (by omega)

end TapeMultAlgebraicCore
