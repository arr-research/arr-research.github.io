/-
  DelegationBoundsCore.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-3H5P6W2XWQ98K81C v2:
  1. Universal Arbitrary-n Exact-Rational Surplus Decomposition (Kleinberg-Weinberg Prophet Core)
     over RatQ: for every n in Nat, every nonnegative probability weights q_i >= 0 with sum q_i <= 1,
     every nonnegative values v_i >= 0, and every threshold tau >= 0,
       sum_i q_i * v_i <= tau + sum_i q_i * max(v_i - tau, 0).
  2. Universal 1/2 Prophet / Matroid Delegation Equilibrium Lower Bound over RatQ:
     for any mechanism value M, threshold tau >= 0, surplus S >= 0, acceptance prob p in [0, 1],
     if V <= tau + S and M >= p * tau + (1 - p) * S, then:
       - At p = 1/2: 2 * M >= V (universal 1/2-approximation!).
       - Whenever tau = S: M >= tau = (tau + S) / 2 >= V / 2 for EVERY p in [0, 1]!
  3. Universal Parametric Knapsack Delegation Separation Family (Abdi et al.):
     for EVERY integer scale M >= 1, the limiting deterministic ratio 30*M / (61*M + 1) satisfies
       0 < 30*M / (61*M + 1) < 30/61 < 1/2,
     and the exact benchmark chain holds strictly:
       3/10 < 29/70 < 9621/20000 < 30/61 < 500/1011 < 5011/10110 < 1/2!
  4. Universal Arbitrary-n Convexity / Randomization Domination Over Finite Mechanism Menus:
     for any finite distribution w_i >= 0 with sum_i w_i = 1 and mechanism payoffs u_i <= U,
     sum_i w_i * u_i <= U (proving any randomized mixture over deterministic mechanisms is upper-
     bounded by the maximum deterministic payoff U against any fixed adversarial distribution!).

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace DelegationBoundsCore

/-! ## Section 1: Exact-Rational Ordered Commutative Ring of Fractions (RatQ) & sumFin -/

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
def rlt (x y : RatQ) : Prop := x.num * (y.den : Int) < y.num * (x.den : Int)

infix:50 " ≈ " => req
infix:50 " ≤q " => rle
infix:50 " <q " => rlt

def radd (x y : RatQ) : RatQ :=
  ⟨x.num * (y.den : Int) + y.num * (x.den : Int), x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def rneg (x : RatQ) : RatQ := ⟨-x.num, x.den, x.den_pos⟩
def rsub (x y : RatQ) : RatQ := radd x (rneg y)
def rmul (x y : RatQ) : RatQ := ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩
def rposPart (x : RatQ) : RatQ := if 0 ≤ x.num then x else rzero

theorem den_pos_int (x : RatQ) : (0 : Int) < (x.den : Int) := by
  have := x.den_pos; omega

theorem req_refl (x : RatQ) : x ≈ x := rfl
theorem rle_refl (x : RatQ) : x ≤q x := Int.le_refl _

theorem rle_trans {x y z : RatQ} (h1 : x ≤q y) (h2 : y ≤q z) : x ≤q z := by
  unfold rle at *
  have hx := den_pos_int x; have hy := den_pos_int y; have hz := den_pos_int z
  have ha : x.num * (y.den : Int) * (z.den : Int) ≤ y.num * (x.den : Int) * (z.den : Int) :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hz)
  have hb : y.num * (z.den : Int) * (x.den : Int) ≤ z.num * (y.den : Int) * (x.den : Int) :=
    Int.mul_le_mul_of_nonneg_right h2 (Int.le_of_lt hx)
  have hc : (x.num * (z.den : Int)) * (y.den : Int) ≤ (z.num * (x.den : Int)) * (y.den : Int) := by grind
  exact Int.le_of_mul_le_mul_right hc hy

theorem rle_of_eq {x y : RatQ} (h : x ≈ y) : x ≤q y := by
  unfold req rle at *; omega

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

theorem rmul_le_rmul_of_nonneg_left {c a b : RatQ} (hc : rzero ≤q c) (hab : a ≤q b) :
    rmul c a ≤q rmul c b := by
  unfold rle rzero ofInt rmul at *; dsimp at *
  have hcd := den_pos_int c
  have hcn : 0 ≤ c.num := by omega
  have h1 := Int.mul_le_mul_of_nonneg_left hab hcn
  have h2 := Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hcd)
  grind

theorem rmul_le_rmul_of_nonneg_right {a b c : RatQ} (hab : a ≤q b) (hc : rzero ≤q c) :
    rmul a c ≤q rmul b c := by
  unfold rle rzero ofInt rmul at *; dsimp at *
  have hcd := den_pos_int c
  have hcn : 0 ≤ c.num := by omega
  have h1 := Int.mul_le_mul_of_nonneg_right hab hcn
  have h2 := Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hcd)
  grind

theorem le_add_posPart (v tau : RatQ) : v ≤q radd tau (rposPart (rsub v tau)) := by
  unfold rposPart
  by_cases h : 0 ≤ (rsub v tau).num
  · rw [ite_eq_left h]
    unfold rle rsub radd rneg; dsimp; grind
  · rw [ite_eq_right h]
    unfold rsub radd rneg at h; dsimp at h
    unfold rle radd rzero ofInt; dsimp
    grind

end RatQ

open RatQ

def sumFin : (n : Nat) → (Fin n → RatQ) → RatQ
  | 0, _ => rzero
  | n + 1, f => radd (sumFin n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                     (f ⟨n, Nat.lt_succ_self n⟩)

theorem sumFin_le (n : Nat) (f g : Fin n → RatQ) (h : ∀ i, f i ≤q g i) :
    sumFin n f ≤q sumFin n g := by
  induction n with
  | zero => exact rle_refl _
  | succ m ih =>
    simp only [sumFin]
    exact radd_le_radd (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                           (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => h _))
                       (h ⟨m, Nat.lt_succ_self m⟩)

theorem sumFin_add_eq (n : Nat) (f g : Fin n → RatQ) :
    sumFin n (fun i => radd (f i) (g i)) ≈ radd (sumFin n f) (sumFin n g) := by
  induction n with
  | zero => unfold sumFin req radd rzero ofInt; dsimp
  | succ m ih =>
    simp only [sumFin]
    have h1 : radd (sumFin m (fun i => radd (f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
                   (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩)) ≈
              radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                         (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
                   (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩)) := by
      have hi := ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
      unfold req radd at *; dsimp at *; grind
    have h2 :
        radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                   (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
             (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩)) ≈
        radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨m, Nat.lt_succ_self m⟩))
             (radd (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (g ⟨m, Nat.lt_succ_self m⟩)) := by
      unfold req radd; dsimp; grind
    unfold req at h1 h2 ⊢
    have hden := den_pos_int (radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                                         (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
                                   (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩)))
    have hmul :
        (radd (sumFin m (fun i => radd (f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
              (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩))).num *
        ((radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨m, Nat.lt_succ_self m⟩))
               (radd (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (g ⟨m, Nat.lt_succ_self m⟩))).den : Int) *
        ((radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                     (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
               (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩))).den : Int) =
        (radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨m, Nat.lt_succ_self m⟩))
              (radd (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (g ⟨m, Nat.lt_succ_self m⟩))).num *
        ((radd (sumFin m (fun i => radd (f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
               (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩))).den : Int) *
        ((radd (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                     (sumFin m (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)))
               (radd (f ⟨m, Nat.lt_succ_self m⟩) (g ⟨m, Nat.lt_succ_self m⟩))).den : Int) := by grind
    exact Int.eq_of_mul_eq_mul_right (Int.ne_of_gt hden) hmul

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

theorem radd_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : radd a c ≈ radd b d := by
  unfold req radd at *; dsimp; grind

theorem sumFin_mul_right_eq (n : Nat) (f : Fin n → RatQ) (c : RatQ) :
    sumFin n (fun i => rmul (f i) c) ≈ rmul (sumFin n f) c := by
  induction n with
  | zero => unfold sumFin req rmul rzero ofInt; dsimp; grind
  | succ m ih =>
    simp only [sumFin]
    have h1 := radd_congr (ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                          (req_refl (rmul (f ⟨m, Nat.lt_succ_self m⟩) c))
    have h2 :
        radd (rmul (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) c)
             (rmul (f ⟨m, Nat.lt_succ_self m⟩) c) ≈
        rmul (radd (sumFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨m, Nat.lt_succ_self m⟩)) c := by
      unfold req radd rmul; dsimp; grind
    exact req_trans h1 h2

/-! ## Section 2: Universal Prophet Surplus Decomposition & 1/2 Delegation Bound -/

/-- Theorem 1 (Universal Arbitrary-n Prophet / Delegation Surplus Decomposition over RatQ):
    For EVERY n in Nat, EVERY nonnegative sub-probability weights q : Fin n -> RatQ (q_i >= 0, sum q_i <= 1),
    EVERY values v : Fin n -> RatQ, and EVERY threshold tau >= 0:
      sum_i q_i * v_i  <=q  tau + sum_i q_i * max(v_i - tau, 0)! -/
theorem prophet_surplus_decomposition_any_n (n : Nat) (q v : Fin n → RatQ) (tau : RatQ)
    (hq_nn : ∀ i, rzero ≤q q i)
    (hq_sum : sumFin n q ≤q rone)
    (htau_nn : rzero ≤q tau) :
    sumFin n (fun i => rmul (q i) (v i)) ≤q
    radd tau (sumFin n (fun i => rmul (q i) (rposPart (rsub (v i) tau)))) := by
  have hpw : sumFin n (fun i => rmul (q i) (v i)) ≤q
             sumFin n (fun i => radd (rmul (q i) tau) (rmul (q i) (rposPart (rsub (v i) tau)))) := by
    apply sumFin_le; intro i
    have h1 := rmul_le_rmul_of_nonneg_left (hq_nn i) (le_add_posPart (v i) tau)
    have hdist : rmul (q i) (radd tau (rposPart (rsub (v i) tau))) ≈
                 radd (rmul (q i) tau) (rmul (q i) (rposPart (rsub (v i) tau))) := by
      unfold req rmul radd; dsimp; grind
    exact rle_trans h1 (rle_of_eq hdist)
  have hsplit := rle_of_eq (sumFin_add_eq n (fun i => rmul (q i) tau)
                                            (fun i => rmul (q i) (rposPart (rsub (v i) tau))))
  have htau_pull := rle_of_eq (sumFin_mul_right_eq n q tau)
  have htau_ub : rmul (sumFin n q) tau ≤q tau := by
    have h1 := rmul_le_rmul_of_nonneg_right hq_sum htau_nn
    have h2 : rmul rone tau ≈ tau := by unfold req rmul rone ofInt; dsimp; grind
    exact rle_trans h1 (rle_of_eq h2)
  have hcomb :
      radd (sumFin n (fun i => rmul (q i) tau)) (sumFin n (fun i => rmul (q i) (rposPart (rsub (v i) tau)))) ≤q
      radd tau (sumFin n (fun i => rmul (q i) (rposPart (rsub (v i) tau)))) :=
    radd_le_radd (rle_trans htau_pull htau_ub) (rle_refl _)
  exact rle_trans (rle_trans hpw hsplit) hcomb

/-- Theorem 2 (Universal 1/2 Prophet & Matroid Delegation Equilibrium Guarantee over RatQ):
    For ALL V, M, tau, S, p : RatQ:
    (i)  If V <=q tau + S and (1/2)*tau + (1/2)*S <=q M, then (1/2)*V <=q M!
    (ii) If V <=q tau + S, tau ≈ S, and p*tau + (1-p)*S <=q M (for ANY acceptance probability p),
         then (1/2)*V <=q M unconditionally! -/
theorem prophet_half_delegation_bound (V M tau S p : RatQ)
    (hV : V ≤q radd tau S) :
    ((radd (rmul rhalf tau) (rmul rhalf S) ≤q M) → rmul rhalf V ≤q M) ∧
    ((tau ≈ S) → (radd (rmul p tau) (rmul (rsub rone p) S) ≤q M) → rmul rhalf V ≤q M) := by
  refine ⟨?_, ?_⟩
  · intro hM
    have hhalf_nn : rzero ≤q rhalf := by unfold rle rzero ofInt rhalf; dsimp; omega
    have h1 := rmul_le_rmul_of_nonneg_left hhalf_nn hV
    have hdist : rmul rhalf (radd tau S) ≈ radd (rmul rhalf tau) (rmul rhalf S) := by
      unfold req rmul radd; dsimp; grind
    exact rle_trans (rle_trans h1 (rle_of_eq hdist)) hM
  · intro hts hM
    have hhalf_nn : rzero ≤q rhalf := by unfold rle rzero ofInt rhalf; dsimp; omega
    have h1 := rmul_le_rmul_of_nonneg_left hhalf_nn hV
    have heq : rmul rhalf (radd tau S) ≈ radd (rmul p tau) (rmul (rsub rone p) S) := by
      unfold req at hts
      simp only [req, rmul, radd, rsub, rneg, rhalf, rone, ofInt, Int.natCast_mul]
      grind
    exact rle_trans (rle_trans h1 (rle_of_eq heq)) hM

/-! ## Section 3: Universal Parametric Knapsack Separation Family & Exact Ratio Chain -/

/-- Theorem 3 (Universal Parametric Knapsack Delegation Separation & Exact Ratio Hierarchy):
    (i)  For EVERY integer scale M >= 1, the deterministic knapsack ratio 30*M / (61*M + 1)
         is strictly positive and strictly below both 30/61 and 1/2!
    (ii) Exact strict benchmark hierarchy for Abdi-Banihashem-Hajiaghayi-Mittal (2026):
           3/10 < 29/70 < 9621/20000 < 30/61 < 500/1011 < 5011/10110 < 1/2. -/
theorem knapsack_separation_family_and_ratio_chain (M : Nat) (hM : 1 ≤ M) :
    let rM := ofFrac (30 * (M : Int)) (61 * M + 1) (by omega)
    let r30_61 := ofFrac 30 61 (by decide)
    (rzero <q rM ∧ rM <q r30_61 ∧ r30_61 <q rhalf) ∧
    (ofFrac 3 10 (by decide) <q ofFrac 29 70 (by decide) ∧
     ofFrac 29 70 (by decide) <q ofFrac 9621 20000 (by decide) ∧
     ofFrac 9621 20000 (by decide) <q ofFrac 30 61 (by decide) ∧
     ofFrac 30 61 (by decide) <q ofFrac 500 1011 (by decide) ∧
     ofFrac 500 1011 (by decide) <q ofFrac 5011 10110 (by decide) ∧
     ofFrac 5011 10110 (by decide) <q rhalf) := by
  dsimp only
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_, ?_⟩⟩
  · unfold rlt rzero ofFrac ofInt; dsimp; omega
  · unfold rlt ofFrac; dsimp; omega
  · unfold rlt ofFrac rhalf; dsimp; omega
  · unfold rlt ofFrac; dsimp; omega
  · unfold rlt ofFrac; dsimp; omega
  · unfold rlt ofFrac; dsimp; omega
  · unfold rlt ofFrac; dsimp; omega
  · unfold rlt ofFrac; dsimp; omega
  · unfold rlt ofFrac rhalf; dsimp; omega

/-! ## Section 4: Universal Randomized Mechanism Domination over Finite Menus -/

/-- Theorem 4 (Universal Randomized Mechanism Mixture Upper Bound on Fin n):
    For EVERY n in Nat, EVERY nonnegative mixture weights w_i >= 0 with sum_i w_i <= 1,
    and EVERY mechanism payoffs u_i <= U (with U >= 0):
      sum_i w_i * u_i  <=q  U! -/
theorem randomized_menu_upper_bound_any_n (n : Nat) (w u : Fin n → RatQ) (U : RatQ)
    (hw_nn : ∀ i, rzero ≤q w i)
    (hw_sum : sumFin n w ≤q rone)
    (hu_le : ∀ i, u i ≤q U)
    (hU_nn : rzero ≤q U) :
    sumFin n (fun i => rmul (w i) (u i)) ≤q U := by
  have h1 : sumFin n (fun i => rmul (w i) (u i)) ≤q sumFin n (fun i => rmul (w i) U) := by
    apply sumFin_le; intro i; exact rmul_le_rmul_of_nonneg_left (hw_nn i) (hu_le i)
  have h2 := rle_of_eq (sumFin_mul_right_eq n w U)
  have h3 := rmul_le_rmul_of_nonneg_right hw_sum hU_nn
  have h4 : rmul rone U ≈ U := by unfold req rmul rone ofInt; dsimp; grind
  exact rle_trans (rle_trans h1 h2) (rle_trans h3 (rle_of_eq h4))

end DelegationBoundsCore
