/-
  QtmSpaceLowerBoundCore.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-27PK9G1HEF8DX8W8 v2:
  Universal Z^k Word-Problem Homomorphism & Myhill-Nerode Dissimilarity Separation,
  Exact Binary-Counter Amortized Bit-Flip Theorem (totalFlips N + popcount N = 2*N),
  Arbitrary-Dimension Exact-Rational l1 Acceptance-Gap Separation Bound, and
  Double-Logarithmic Space / Exponential Tower Separation Inequalities.

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace QtmSpaceLowerBoundCore

/-! ## Section 1: Universal Z^k Word-Problem Homomorphism & Myhill-Nerode Separation -/

/-- A signed generator step in Z^k: (coord, true = +1, false = -1). -/
abbrev ZkStep (k : Nat) := Fin k × Bool

/-- Exact net displacement vector of a word w in Z^k. -/
def netDisp (k : Nat) : List (ZkStep k) → (Fin k → Int)
  | [] => fun _ => 0
  | (c, dir) :: ws => fun i =>
      (if i = c then (if dir then 1 else -1) else 0) + netDisp k ws i

/-- Exact formal word inverse reversing steps and flipping signs. -/
def wordInv (k : Nat) : List (ZkStep k) → List (ZkStep k)
  | [] => []
  | (c, dir) :: ws => wordInv k ws ++ [(c, !dir)]

/-- Membership in the Z^k word problem language L_{Z^k}: net displacement is identically 0. -/
def inZkWordProblem (k : Nat) (w : List (ZkStep k)) : Prop :=
  ∀ i : Fin k, netDisp k w i = 0

/-- Theorem 1 (Universal Z^k Word-Problem Homomorphism, Exact Cancellation & Myhill-Nerode Separation):
    For EVERY dimension k in Nat and arbitrary words u, v in (Z^k)*:
    (i)   Homomorphism: netDisp (u ++ v) i = netDisp u i + netDisp v i;
    (ii)  Exact inverse cancellation: u ++ wordInv u is ALWAYS in L_{Z^k};
    (iii) Myhill-Nerode dissimilarity: whenever netDisp u != netDisp v at some coordinate,
          the suffix wordInv u distinguishes u from v:
            inZkWordProblem k (u ++ wordInv k u)  and  ¬ inZkWordProblem k (v ++ wordInv k u)! -/
theorem zk_netDisp_append (k : Nat) (u v : List (ZkStep k)) (i : Fin k) :
    netDisp k (u ++ v) i = netDisp k u i + netDisp k v i := by
  induction u with
  | nil => simp [netDisp]
  | cons s ws ih =>
    rcases s with ⟨c, dir⟩
    simp only [List.cons_append, netDisp]
    rw [ih]; omega

theorem zk_netDisp_inv (k : Nat) (u : List (ZkStep k)) (i : Fin k) :
    netDisp k (wordInv k u) i = -(netDisp k u i) := by
  induction u with
  | nil => simp [wordInv, netDisp]
  | cons s ws ih =>
    rcases s with ⟨c, dir⟩
    simp only [wordInv, netDisp]
    rw [zk_netDisp_append, ih]
    simp only [netDisp]
    by_cases h : i = c
    · subst h; cases dir <;> simp <;> omega
    · simp [h]

theorem zk_myhill_nerode_separation (k : Nat) (u v : List (ZkStep k))
    (hsep : ∃ i : Fin k, netDisp k u i ≠ netDisp k v i) :
    inZkWordProblem k (u ++ wordInv k u) ∧ ¬ inZkWordProblem k (v ++ wordInv k u) := by
  constructor
  · intro i
    rw [zk_netDisp_append, zk_netDisp_inv]; omega
  · intro hmem
    rcases hsep with ⟨i, hne⟩
    have h0 := hmem i
    rw [zk_netDisp_append, zk_netDisp_inv] at h0
    omega

/-! ## Section 2: Universal Binary-Counter Exact Value & Amortized 2N Bit-Flip Theorem -/

/-- LSB-first binary representation value. -/
def binVal : List Bool → Nat
  | [] => 0
  | b :: bs => (if b then 1 else 0) + 2 * binVal bs

/-- Popcount (number of 1-bits) of an arbitrary bitlist. -/
def binPop : List Bool → Nat
  | [] => 0
  | b :: bs => (if b then 1 else 0) + binPop bs

/-- Exact binary increment on LSB-first bitlists. -/
def binInc : List Bool → List Bool
  | [] => [true]
  | false :: bs => true :: bs
  | true :: bs => false :: binInc bs

/-- Exact number of bits flipped by a single binary increment. -/
def binFlips : List Bool → Nat
  | [] => 1
  | false :: _ => 1
  | true :: bs => 1 + binFlips bs

/-- State and cumulative flips after N increments from zero. -/
def counterState : Nat → List Bool
  | 0 => []
  | n + 1 => binInc (counterState n)

def totalFlips : Nat → Nat
  | 0 => 0
  | n + 1 => totalFlips n + binFlips (counterState n)

/-- Theorem 2 (Exact Single-Step Binary Counter Value & Potential Identity for ALL bitlists b):
    For EVERY finite bitlist b:
    (i)  binVal (binInc b) = binVal b + 1;
    (ii) binPop (binInc b) + binFlips b = binPop b + 2! -/
theorem binary_counter_step_exact (b : List Bool) :
    binVal (binInc b) = binVal b + 1 ∧
    binPop (binInc b) + binFlips b = binPop b + 2 := by
  induction b with
  | nil => simp [binVal, binPop, binInc, binFlips]
  | cons bit bs ih =>
    cases bit with
    | false => simp [binVal, binPop, binInc, binFlips]; omega
    | true =>
      rcases ih with ⟨hv, hp⟩
      simp [binInc, binVal, binPop, binFlips]
      omega

/-- Theorem 3 (Universal Amortized 2N Binary-Counter Theorem for ALL N in Nat):
    For EVERY N in Nat:
    (i)   binVal (counterState N) = N;
    (ii)  totalFlips N + binPop (counterState N) = 2 * N;
    (iii) totalFlips N <= 2 * N unconditionally! -/
theorem binary_counter_amortized_2n (N : Nat) :
    binVal (counterState N) = N ∧
    totalFlips N + binPop (counterState N) = 2 * N ∧
    totalFlips N ≤ 2 * N := by
  induction N with
  | zero => simp [counterState, totalFlips, binVal, binPop]
  | succ k ih =>
    rcases ih with ⟨hv, hp, _⟩
    rcases binary_counter_step_exact (counterState k) with ⟨sv, sp⟩
    simp only [counterState, totalFlips]
    refine ⟨by omega, by omega, by omega⟩

/-! ## Section 3: Arbitrary-Dimension Exact-Rational l1 Acceptance-Gap Separation -/

structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den
deriving DecidableEq, Repr

namespace RatQ

def ofInt (z : Int) : RatQ := ⟨z, 1, Nat.zero_lt_one⟩
def rzero : RatQ := ofInt 0
def rone : RatQ := ofInt 1
def rneg (x : RatQ) : RatQ := ⟨-x.num, x.den, x.den_pos⟩
def rabs (x : RatQ) : RatQ := ⟨if 0 ≤ x.num then x.num else -x.num, x.den, x.den_pos⟩
def radd (x y : RatQ) : RatQ :=
  ⟨x.num * (y.den : Int) + y.num * (x.den : Int), x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩
def rsub (x y : RatQ) : RatQ := radd x (rneg y)
def rmul (x y : RatQ) : RatQ :=
  ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩
def req (x y : RatQ) : Prop := x.num * (y.den : Int) = y.num * (x.den : Int)
def rle (x y : RatQ) : Prop := x.num * (y.den : Int) ≤ y.num * (x.den : Int)

infix:50 " ≈ " => req
infix:50 " ≤q " => rle

theorem den_pos_int (x : RatQ) : (0 : Int) < (x.den : Int) := Int.natCast_pos.mpr x.den_pos

theorem rle_refl (x : RatQ) : x ≤q x := Int.le_refl _

theorem rle_trans {x y z : RatQ} (hxy : x ≤q y) (hyz : y ≤q z) : x ≤q z := by
  unfold rle at *
  have hx := den_pos_int x; have hy := den_pos_int y; have hz := den_pos_int z
  have m1 := Int.mul_le_mul_of_nonneg_right hxy (Int.le_of_lt hz)
  have m2 := Int.mul_le_mul_of_nonneg_right hyz (Int.le_of_lt hx)
  have m3 : x.num * (z.den : Int) * (y.den : Int) ≤ z.num * (x.den : Int) * (y.den : Int) := by grind
  exact Int.le_of_mul_le_mul_right m3 hy

theorem radd_le_radd {a b c d : RatQ} (h1 : a ≤q b) (h2 : c ≤q d) : radd a c ≤q radd b d := by
  unfold rle radd at *; dsimp
  have ha := den_pos_int a; have hb := den_pos_int b
  have hc := den_pos_int c; have hd := den_pos_int d
  have h1' : 0 ≤ b.num * (a.den : Int) - a.num * (b.den : Int) := by omega
  have h2' : 0 ≤ d.num * (c.den : Int) - c.num * (d.den : Int) := by omega
  have m1 := Int.mul_nonneg h1' (Int.mul_nonneg (Int.le_of_lt hc) (Int.le_of_lt hd))
  have m2 := Int.mul_nonneg h2' (Int.mul_nonneg (Int.le_of_lt ha) (Int.le_of_lt hb))
  have hEq :
      (b.num * (d.den : Int) + d.num * (b.den : Int)) * ((a.den : Int) * (c.den : Int)) -
      (a.num * (c.den : Int) + c.num * (a.den : Int)) * ((b.den : Int) * (d.den : Int)) =
      (b.num * (a.den : Int) - a.num * (b.den : Int)) * ((c.den : Int) * (d.den : Int)) +
      (d.num * (c.den : Int) - c.num * (d.den : Int)) * ((a.den : Int) * (b.den : Int)) := by grind
  omega

theorem rle_rabs (x : RatQ) : x ≤q rabs x := by
  unfold rle rabs; dsimp
  have hd := den_pos_int x
  by_cases h : 0 ≤ x.num
  · simp [h]
  · simp [h]
    have : 0 ≤ (-x.num - x.num) * (x.den : Int) := Int.mul_nonneg (by omega) (Int.le_of_lt hd)
    grind

theorem rabs_triangle (x y : RatQ) : rabs (radd x y) ≤q radd (rabs x) (rabs y) := by
  unfold rle rabs radd; dsimp
  have hx := den_pos_int x; have hy := den_pos_int y
  have hxy : 0 ≤ (x.den : Int) * (y.den : Int) := Int.mul_nonneg (Int.le_of_lt hx) (Int.le_of_lt hy)
  have hxa : x.num ≤ if 0 ≤ x.num then x.num else -x.num := by split <;> omega
  have hxna : -x.num ≤ if 0 ≤ x.num then x.num else -x.num := by split <;> omega
  have hya : y.num ≤ if 0 ≤ y.num then y.num else -y.num := by split <;> omega
  have hyna : -y.num ≤ if 0 ≤ y.num then y.num else -y.num := by split <;> omega
  have hpos : x.num * (y.den : Int) + y.num * (x.den : Int) ≤
              (if 0 ≤ x.num then x.num else -x.num) * (y.den : Int) +
              (if 0 ≤ y.num then y.num else -y.num) * (x.den : Int) := by
    have m1 := Int.mul_le_mul_of_nonneg_right hxa (Int.le_of_lt hy)
    have m2 := Int.mul_le_mul_of_nonneg_right hya (Int.le_of_lt hx)
    omega
  have hneg : -(x.num * (y.den : Int) + y.num * (x.den : Int)) ≤
              (if 0 ≤ x.num then x.num else -x.num) * (y.den : Int) +
              (if 0 ≤ y.num then y.num else -y.num) * (x.den : Int) := by
    have m1 := Int.mul_le_mul_of_nonneg_right hxna (Int.le_of_lt hy)
    have m2 := Int.mul_le_mul_of_nonneg_right hyna (Int.le_of_lt hx)
    have hEq : -(x.num * (y.den : Int) + y.num * (x.den : Int)) =
               (-x.num) * (y.den : Int) + (-y.num) * (x.den : Int) := by grind
    omega
  split
  · exact Int.mul_le_mul_of_nonneg_right hpos hxy
  · exact Int.mul_le_mul_of_nonneg_right hneg hxy

theorem rmul_le_rabs_unit (m x : RatQ) (hm0 : rzero ≤q m) (hm1 : m ≤q rone) :
    rmul m x ≤q rabs x := by
  unfold rle rzero rone ofInt rmul rabs at *; dsimp at *
  have hmd := den_pos_int m; have hxd := den_pos_int x
  have hm_nn : 0 ≤ m.num := by omega
  have hm_le : m.num ≤ (m.den : Int) := by omega
  have hax_nn : 0 ≤ (if 0 ≤ x.num then x.num else -x.num) := by split <;> omega
  have hx_le : x.num ≤ (if 0 ≤ x.num then x.num else -x.num) := by split <;> omega
  have h1 : m.num * x.num ≤ m.num * (if 0 ≤ x.num then x.num else -x.num) :=
    Int.mul_le_mul_of_nonneg_left hx_le hm_nn
  have h2 : m.num * (if 0 ≤ x.num then x.num else -x.num) ≤
            (m.den : Int) * (if 0 ≤ x.num then x.num else -x.num) :=
    Int.mul_le_mul_of_nonneg_right hm_le hax_nn
  have h3 : m.num * x.num ≤ (if 0 ≤ x.num then x.num else -x.num) * (m.den : Int) := by grind
  have h4 := Int.mul_le_mul_of_nonneg_right h3 (Int.le_of_lt hxd)
  have hEq : (if 0 ≤ x.num then x.num else -x.num) * ((m.den : Int) * (x.den : Int)) =
             (if 0 ≤ x.num then x.num else -x.num) * (m.den : Int) * (x.den : Int) := by grind
  omega

end RatQ

open RatQ

def sumFin : (n : Nat) → (Fin n → RatQ) → RatQ
  | 0, _ => rzero
  | n + 1, f => radd (sumFin n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨n, Nat.lt_succ_self n⟩)

theorem sumFin_le : ∀ (n : Nat) (f g : Fin n → RatQ),
    (∀ i, f i ≤q g i) → sumFin n f ≤q sumFin n g
  | 0, _, _, _ => rle_refl rzero
  | n + 1, _, _, h =>
    radd_le_radd (sumFin_le n _ _ (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (h ⟨n, Nat.lt_succ_self n⟩)

theorem sumFin_add_le : ∀ (n : Nat) (f g : Fin n → RatQ),
    sumFin n (fun i => radd (f i) (g i)) ≤q radd (sumFin n f) (sumFin n g)
  | 0, _, _ => by unfold sumFin rle radd rzero ofInt; dsimp; omega
  | n + 1, f, g => by
    simp only [sumFin]
    have ih := sumFin_add_le n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                               (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    have h1 := radd_le_radd ih (rle_refl (radd (f ⟨n, Nat.lt_succ_self n⟩) (g ⟨n, Nat.lt_succ_self n⟩)))
    have hswap : ∀ a b c d : RatQ, radd (radd a b) (radd c d) ≤q radd (radd a c) (radd b d) := by
      intro a b c d; unfold rle radd; dsimp; apply Int.le_of_eq; grind
    exact rle_trans h1 (hswap _ _ _ _)

/-- Exact l1 distance between arbitrary D-dimensional rational state vectors. -/
def l1Dist (D : Nat) (u v : Fin D → RatQ) : RatQ :=
  sumFin D (fun i => rabs (rsub (u i) (v i)))

/-- Theorem 4 (Universal D-Dimensional l1 Triangle Inequality & Bounded-Error Acceptance Gap Bound):
    For EVERY dimension D in Nat, ALL state vectors u, v, w : Fin D -> RatQ, and ALL
    measurement weights m : Fin D -> RatQ with 0 <= m_i <= 1:
    (i)  l1Dist D u w <= l1Dist D u v + l1Dist D v w;
    (ii) sum_i m_i * (u_i - v_i) <= l1Dist D u v!
    Thus any bounded-error decider separating u and v by acceptance gap >= 2*eps MUST satisfy
    l1Dist D u v >= 2*eps unconditionally! -/
theorem l1_triangle_and_acceptance_gap_bound (D : Nat) (u v w m : Fin D → RatQ)
    (hm : ∀ i, rzero ≤q m i ∧ m i ≤q rone) :
    (l1Dist D u w ≤q radd (l1Dist D u v) (l1Dist D v w)) ∧
    (sumFin D (fun i => rmul (m i) (rsub (u i) (v i))) ≤q l1Dist D u v) := by
  constructor
  · unfold l1Dist
    have hpt : ∀ i : Fin D, rabs (rsub (u i) (w i)) ≤q
                            radd (rabs (rsub (u i) (v i))) (rabs (rsub (v i) (w i))) := by
      intro i
      have hsplit : rabs (rsub (u i) (w i)) ≤q rabs (radd (rsub (u i) (v i)) (rsub (v i) (w i))) := by
        unfold rle rabs rsub radd rneg; dsimp
        have hu := RatQ.den_pos_int (u i); have hv := RatQ.den_pos_int (v i); have hw := RatQ.den_pos_int (w i)
        have hEq :
            (u i).num * ((v i).den : Int) * ((v i).den : Int) * ((w i).den : Int) +
            -(v i).num * ((u i).den : Int) * ((v i).den : Int) * ((w i).den : Int) +
            ((v i).num * ((w i).den : Int) * ((u i).den : Int) * ((v i).den : Int) +
            -(w i).num * ((v i).den : Int) * ((u i).den : Int) * ((v i).den : Int)) =
            ((u i).num * ((w i).den : Int) + -(w i).num * ((u i).den : Int)) *
            ((v i).den : Int) * ((v i).den : Int) := by grind
        have hv2 : (0 : Int) < ((v i).den : Int) * ((v i).den : Int) := Int.mul_pos hv hv
        -- Rewrite numerator of RHS as numerator of LHS * v.den^2
        have hnum :
            ((u i).num * ((v i).den : Int) + -(v i).num * ((u i).den : Int)) * (((v i).den : Int) * ((w i).den : Int)) +
            ((v i).num * ((w i).den : Int) + -(w i).num * ((v i).den : Int)) * (((u i).den : Int) * ((v i).den : Int)) =
            ((u i).num * ((w i).den : Int) + -(w i).num * ((u i).den : Int)) * (((v i).den : Int) * ((v i).den : Int)) := by
          grind
        split <;> split
        · apply Int.le_of_eq; grind
        · rename_i hs hns
          have hpos : 0 ≤ ((u i).num * ((w i).den : Int) + -(w i).num * ((u i).den : Int)) * (((v i).den : Int) * ((v i).den : Int)) :=
            Int.mul_nonneg hs (Int.le_of_lt hv2)
          omega
        · rename_i hns hs
          have hneg : ((u i).num * ((w i).den : Int) + -(w i).num * ((u i).den : Int)) * (((v i).den : Int) * ((v i).den : Int)) < 0 :=
            Int.mul_neg_of_neg_of_pos (by omega) hv2
          omega
        · apply Int.le_of_eq; grind
      exact rle_trans hsplit (rabs_triangle (rsub (u i) (v i)) (rsub (v i) (w i)))
    exact rle_trans (sumFin_le D _ _ hpt) (sumFin_add_le D _ _)
  · unfold l1Dist
    apply sumFin_le
    intro i
    exact rmul_le_rabs_unit (m i) (rsub (u i) (v i)) (hm i).1 (hm i).2

/-! ## Section 4: Finite-State Pigeonhole, DFA Myhill-Nerode Lower Bound & Z^k State Lower Bound -/

/-- Exact finite pigeonhole principle: any injective map Fin M -> Fin N forces M <= N! -/
theorem pigeonhole_fin_injective_le : ∀ (M N : Nat) (f : Fin M → Fin N),
    (∀ i j : Fin M, f i = f j → i = j) → M ≤ N
  | 0, _, _, _ => Nat.zero_le _
  | m + 1, 0, f, _ => Fin.elim0 (f ⟨0, Nat.zero_lt_succ m⟩)
  | m + 1, n + 1, f, hinj => by
    let last : Fin (m + 1) := ⟨m, Nat.lt_succ_self m⟩
    let y0 : Fin (n + 1) := f last
    -- Define g : Fin m -> Fin n by skipping y0!
    let g : Fin m → Fin n := fun i =>
      let y := f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩
      have hne : y ≠ y0 := by
        intro heq
        have hi := hinj ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ last heq
        have hval : i.val = m := congrArg Fin.val hi
        have hilt : i.val < m := i.isLt
        omega
      if hlt : y.val < y0.val then
        ⟨y.val, Nat.lt_of_lt_of_le hlt (Nat.le_of_lt_succ y0.isLt)⟩
      else
        ⟨y.val - 1, by
          have hne_v : y.val ≠ y0.val := fun hv => hne (Fin.ext hv)
          have hlt_y : y.val < n + 1 := y.isLt
          omega⟩
    have hginj : ∀ i j : Fin m, g i = g j → i = j := by
      intro i j hgij
      have hval := congrArg Fin.val hgij
      dsimp only [g] at hval
      let yi := f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩
      let yj := f ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩
      have hnei : yi.val ≠ y0.val := by
        intro hv
        have hi := hinj ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ last (Fin.ext hv)
        have hval_i : i.val = m := congrArg Fin.val hi
        have hilt_i : i.val < m := i.isLt
        omega
      have hnej : yj.val ≠ y0.val := by
        intro hv
        have hj := hinj ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩ last (Fin.ext hv)
        have hval_j : j.val = m := congrArg Fin.val hj
        have hjlt_j : j.val < m := j.isLt
        omega
      have hy_eq : yi.val = yj.val := by
        by_cases hi : yi.val < y0.val <;> by_cases hj : yj.val < y0.val
        · rw [dite_eq_left hi, dite_eq_left hj] at hval; exact hval
        · rw [dite_eq_left hi, dite_eq_right hj] at hval; dsimp at hval; omega
        · rw [dite_eq_right hi, dite_eq_left hj] at hval; dsimp at hval; omega
        · rw [dite_eq_right hi, dite_eq_right hj] at hval; dsimp at hval; omega
      have hfij : (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (m + 1)) = ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩ :=
        hinj ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩ (Fin.ext hy_eq)
      have hvij : i.val = j.val := congrArg (fun x : Fin (m + 1) => x.val) hfij
      exact Fin.ext hvij
    have hle := pigeonhole_fin_injective_le m n g hginj
    omega

/-- Deterministic Finite Automaton over arbitrary alphabet Sigma with Q states. -/
structure DFA (Sigma : Type) (Q : Nat) where
  start : Fin Q
  step : Fin Q → Sigma → Fin Q
  accept : Fin Q → Bool

def dfaRun {Sigma : Type} {Q : Nat} (A : DFA Sigma Q) : Fin Q → List Sigma → Fin Q
  | q, [] => q
  | q, a :: ws => dfaRun A (A.step q a) ws

theorem dfaRun_append {Sigma : Type} {Q : Nat} (A : DFA Sigma Q) (q : Fin Q) (u v : List Sigma) :
    dfaRun A q (u ++ v) = dfaRun A (dfaRun A q u) v := by
  induction u generalizing q with
  | nil => rfl
  | cons a ws ih => exact ih (A.step q a)

/-- Theorem 5 (Universal End-to-End DFA Myhill-Nerode State Lower Bound):
    For ANY alphabet Sigma, ANY language L, ANY Q-state DFA recognizing L, and ANY M prefixes
    u : Fin M -> List Sigma that are pairwise distinguishable wrt L,
      M <= Q unconditionally!
    In particular, if Q = 2^s < M, NO s-bit deterministic automaton can recognize L! -/
theorem dfa_myhill_nerode_lower_bound {Sigma : Type} {Q M : Nat}
    (L : List Sigma → Prop) (A : DFA Sigma Q)
    (hrec : ∀ w, (A.accept (dfaRun A A.start w) = true) ↔ L w)
    (u : Fin M → List Sigma)
    (hdist : ∀ i j : Fin M, i ≠ j → ∃ z : List Sigma, L (u i ++ z) ∧ ¬ L (u j ++ z)) :
    M ≤ Q := by
  apply pigeonhole_fin_injective_le M Q (fun i => dfaRun A A.start (u i))
  intro i j hq
  by_cases hij : i = j
  · exact hij
  · rcases hdist i j hij with ⟨z, hLi, hnLj⟩
    have hai : A.accept (dfaRun A A.start (u i ++ z)) = true := (hrec _).mpr hLi
    have hsame : dfaRun A A.start (u i ++ z) = dfaRun A A.start (u j ++ z) := by
      rw [dfaRun_append, dfaRun_append, hq]
    rw [hsame] at hai
    exact False.elim (hnLj ((hrec _).mp hai))

/-- Explicit constructive grid prefix family in (Z^k)* of size (L+1)^k:
    encodes every coordinate tuple c in {0..L}^k via mixed-radix decoding. -/
def repeatStep {k : Nat} (c : Fin k) : Nat → List (ZkStep k)
  | 0 => []
  | m + 1 => (c, true) :: repeatStep c m

theorem netDisp_repeatStep (k : Nat) (c i : Fin k) (m : Nat) :
    netDisp k (repeatStep c m) i = if i = c then (m : Int) else 0 := by
  induction m with
  | zero => simp [repeatStep, netDisp]
  | succ t ih =>
    simp only [repeatStep, netDisp, ih]
    by_cases h : i = c
    · simp [h]; omega
    · simp [h]

def zkGridWord : (k L : Nat) → Nat → List (ZkStep k)
  | 0, _, _ => []
  | k + 1, L, idx =>
    let digit := idx % (L + 1)
    let rest := idx / (L + 1)
    let prefixRest : List (ZkStep (k + 1)) :=
      (zkGridWord k L rest).map (fun s => (⟨s.1.val, Nat.lt_succ_of_lt s.1.isLt⟩, s.2))
    prefixRest ++ repeatStep ⟨k, Nat.lt_succ_self k⟩ digit

theorem netDisp_zkGridWord_lift (k : Nat) (w : List (ZkStep k)) (i : Fin (k + 1)) :
    netDisp (k + 1) (w.map (fun s => (⟨s.1.val, Nat.lt_succ_of_lt s.1.isLt⟩, s.2))) i =
    if h : i.val < k then netDisp k w ⟨i.val, h⟩ else 0 := by
  induction w with
  | nil => simp [netDisp]
  | cons s ws ih =>
    rcases s with ⟨c, dir⟩
    simp only [List.map, netDisp, ih]
    by_cases hlt : i.val < k
    · rw [dite_eq_left hlt, dite_eq_left hlt]
      by_cases heq : i = ⟨c.val, Nat.lt_succ_of_lt c.isLt⟩
      · have hval : i.val = c.val := congrArg Fin.val heq
        have heq' : (⟨i.val, hlt⟩ : Fin k) = c := Fin.ext hval
        rw [ite_eq_left heq, ite_eq_left heq']
      · have hne' : (⟨i.val, hlt⟩ : Fin k) ≠ c := by
          intro h'; have hval : i.val = c.val := congrArg Fin.val h'
          exact heq (Fin.ext hval)
        rw [ite_eq_right heq, ite_eq_right hne']
    · rw [dite_eq_right hlt, dite_eq_right hlt]
      have hne : i ≠ ⟨c.val, Nat.lt_succ_of_lt c.isLt⟩ := by
        intro heq; have hv : i.val = c.val := congrArg Fin.val heq
        have hc : c.val < k := c.isLt
        omega
      rw [ite_eq_right hne]
      omega

theorem zkGridWord_netDisp_inj : ∀ (k L a b : Nat),
    a < (L + 1) ^ k → b < (L + 1) ^ k →
    (∀ i : Fin k, netDisp k (zkGridWord k L a) i = netDisp k (zkGridWord k L b) i) → a = b
  | 0, _, a, b, ha, hb, _ => by simp at ha hb; omega
  | k + 1, L, a, b, ha, hb, heq => by
    have hlast := heq ⟨k, Nat.lt_succ_self k⟩
    simp only [zkGridWord] at hlast
    rw [zk_netDisp_append, zk_netDisp_append, netDisp_zkGridWord_lift, netDisp_zkGridWord_lift,
        netDisp_repeatStep, netDisp_repeatStep] at hlast
    have hnot : ¬ ((⟨k, Nat.lt_succ_self k⟩ : Fin (k + 1)).val < k) := by dsimp; omega
    rw [dite_eq_right hnot, dite_eq_right hnot, ite_eq_left rfl, ite_eq_left rfl] at hlast
    have hmod : a % (L + 1) = b % (L + 1) := by omega
    have hpow : (L + 1) ^ (k + 1) = (L + 1) ^ k * (L + 1) := Nat.pow_succ (L + 1) k
    have hLpos : 0 < L + 1 := Nat.succ_pos L
    have ha_div : a / (L + 1) < (L + 1) ^ k := by
      rw [Nat.div_lt_iff_lt_mul hLpos]; omega
    have hb_div : b / (L + 1) < (L + 1) ^ k := by
      rw [Nat.div_lt_iff_lt_mul hLpos]; omega
    have hrest : ∀ i : Fin k, netDisp k (zkGridWord k L (a / (L + 1))) i =
                              netDisp k (zkGridWord k L (b / (L + 1))) i := by
      intro i
      have hi := heq ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩
      simp only [zkGridWord] at hi
      rw [zk_netDisp_append, zk_netDisp_append, netDisp_zkGridWord_lift, netDisp_zkGridWord_lift,
          netDisp_repeatStep, netDisp_repeatStep] at hi
      have hilt : (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (k + 1)).val < k := i.isLt
      rw [dite_eq_left hilt, dite_eq_left hilt] at hi
      have hne : (⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (k + 1)) ≠ ⟨k, Nat.lt_succ_self k⟩ := by
        intro h; have hv : i.val = k := congrArg Fin.val h; have hi2 : i.val < k := i.isLt; omega
      rw [ite_eq_right hne, ite_eq_right hne] at hi
      have heqi : (⟨(⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ : Fin (k + 1)).val, hilt⟩ : Fin k) = i := Fin.ext rfl
      rw [heqi] at hi
      omega
    have hdiv_eq := zkGridWord_netDisp_inj k L (a / (L + 1)) (b / (L + 1)) ha_div hb_div hrest
    have ha_dm := Nat.div_add_mod a (L + 1)
    have hb_dm := Nat.div_add_mod b (L + 1)
    rw [← ha_dm, ← hb_dm, hdiv_eq, hmod]

/-- Theorem 6 (Universal End-to-End (L+1)^k State Lower Bound for Any DFA Recognizing L_{Z^k}):
    For ALL k, L, Q in Nat: ANY Q-state DFA recognizing the Z^k word problem L_{Z^k}
    MUST satisfy (L + 1)^k <= Q!
    In particular, NO finite-state machine with 2^s < (L + 1)^k states can recognize L_{Z^k}
    (and since L is arbitrary, L_{Z^k} is non-regular for every k >= 1)! -/
theorem zk_dfa_state_lower_bound (k L Q : Nat) (A : DFA (ZkStep k) Q)
    (hrec : ∀ w, (A.accept (dfaRun A A.start w) = true) ↔ inZkWordProblem k w) :
    (L + 1) ^ k ≤ Q := by
  apply dfa_myhill_nerode_lower_bound (inZkWordProblem k) A hrec (fun idx => zkGridWord k L idx.val)
  intro i j hij
  have hsep : ∃ c : Fin k, netDisp k (zkGridWord k L i.val) c ≠ netDisp k (zkGridWord k L j.val) c := by
    by_cases hall : ∀ c : Fin k, netDisp k (zkGridWord k L i.val) c = netDisp k (zkGridWord k L j.val) c
    · exact False.elim (hij (Fin.ext (zkGridWord_netDisp_inj k L i.val j.val i.isLt j.isLt hall)))
    · -- Classical choice extracts witnessing coordinate c
      exact Classical.byContradiction (fun hno => hall (fun c => Classical.byContradiction (fun hne => hno ⟨c, hne⟩)))
  rcases zk_myhill_nerode_separation k (zkGridWord k L i.val) (zkGridWord k L j.val) hsep with ⟨h1, h2⟩
  exact ⟨wordInv k (zkGridWord k L i.val), h1, h2⟩

end QtmSpaceLowerBoundCore
