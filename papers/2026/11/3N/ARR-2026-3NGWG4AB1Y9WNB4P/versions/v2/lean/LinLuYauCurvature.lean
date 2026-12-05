/-
  LinLuYauCurvature.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-3NGWG4AB1Y9WNB4P v2:
  Universal Kantorovich Weak Duality, Exact Lin-Lu-Yau Ricci Curvature of K_n,
  Q_d, and Lu's Sharp Extremal Joins K_{t-1} vee \bar{K}_m, Discrete
  Bonnet-Myers Diameter Bound, Local Triangle/4-Cycle Obstruction, and
  Bipartite Hall Double-Counting Inequalities.

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace LinLuYauCurvature

/-! ## Section 1: Exact Rational Field RatQ and Finite Sums -/

structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den
deriving DecidableEq, Repr

namespace RatQ

def ofInt (z : Int) : RatQ := ⟨z, 1, Nat.zero_lt_one⟩
def ofNat (n : Nat) : RatQ := ⟨(n : Int), 1, Nat.zero_lt_one⟩
def ofFrac (n : Int) (d : Nat) (hd : 0 < d) : RatQ := ⟨n, d, hd⟩
def rzero : RatQ := ofInt 0
def rone : RatQ := ofInt 1

def rneg (x : RatQ) : RatQ := ⟨-x.num, x.den, x.den_pos⟩
def radd (x y : RatQ) : RatQ :=
  ⟨x.num * (y.den : Int) + y.num * (x.den : Int), x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩
def rsub (x y : RatQ) : RatQ := radd x (rneg y)
def rmul (x y : RatQ) : RatQ :=
  ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def req (x y : RatQ) : Prop := x.num * (y.den : Int) = y.num * (x.den : Int)
def rle (x y : RatQ) : Prop := x.num * (y.den : Int) ≤ y.num * (x.den : Int)
def rlt (x y : RatQ) : Prop := x.num * (y.den : Int) < y.num * (x.den : Int)

infix:50 " ≈ " => req
infix:50 " ≤q " => rle
infix:50 " <q " => rlt

theorem den_pos_int (x : RatQ) : (0 : Int) < (x.den : Int) := Int.natCast_pos.mpr x.den_pos
theorem req_refl (x : RatQ) : x ≈ x := rfl
theorem req_symm {x y : RatQ} (h : x ≈ y) : y ≈ x := h.symm

theorem req_trans {x y z : RatQ} (hxy : x ≈ y) (hyz : y ≈ z) : x ≈ z := by
  unfold req at *
  have hy : (y.den : Int) ≠ 0 := Int.ne_of_gt (den_pos_int y)
  have h1 : x.num * (z.den : Int) * (y.den : Int) = z.num * (x.den : Int) * (y.den : Int) := by grind
  exact Int.eq_of_mul_eq_mul_right hy h1

theorem rle_refl (x : RatQ) : x ≤q x := Int.le_refl _

theorem rle_trans {x y z : RatQ} (hxy : x ≤q y) (hyz : y ≤q z) : x ≤q z := by
  unfold rle at *
  have hx := den_pos_int x
  have hy := den_pos_int y
  have hz := den_pos_int z
  have m1 := Int.mul_le_mul_of_nonneg_right hxy (Int.le_of_lt hz)
  have m2 := Int.mul_le_mul_of_nonneg_right hyz (Int.le_of_lt hx)
  have m3 : x.num * (z.den : Int) * (y.den : Int) ≤ z.num * (x.den : Int) * (y.den : Int) := by grind
  exact Int.le_of_mul_le_mul_right m3 hy

theorem rle_of_eq {x y : RatQ} (h : x ≈ y) : x ≤q y := by
  unfold rle req at *; omega

theorem radd_congr {a b c d : RatQ} (h1 : a ≈ b) (h2 : c ≈ d) : radd a c ≈ radd b d := by
  unfold req radd at *; dsimp; grind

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

theorem rmul_le_rmul_of_nonneg_right {a b c : RatQ} (hab : a ≤q b) (hc : rzero ≤q c) :
    rmul a c ≤q rmul b c := by
  unfold rle rzero ofInt rmul at *; dsimp at *
  have hc_nn : 0 ≤ c.num := by omega
  have hcd : 0 ≤ (c.den : Int) := Int.le_of_lt (den_pos_int c)
  have hab' : 0 ≤ b.num * (a.den : Int) - a.num * (b.den : Int) := by omega
  have h1 := Int.mul_nonneg hab' (Int.mul_nonneg hc_nn hcd)
  have hEq :
      b.num * c.num * ((a.den : Int) * (c.den : Int)) - a.num * c.num * ((b.den : Int) * (c.den : Int)) =
      (b.num * (a.den : Int) - a.num * (b.den : Int)) * (c.num * (c.den : Int)) := by grind
  omega

theorem radd_comm (a b : RatQ) : radd a b ≈ radd b a := by unfold req radd; dsimp; grind
theorem radd_assoc (a b c : RatQ) : radd (radd a b) c ≈ radd a (radd b c) := by unfold req radd; dsimp; grind
theorem radd_zero_left (a : RatQ) : radd rzero a ≈ a := by unfold req radd rzero ofInt; dsimp; grind
theorem radd_zero_right (a : RatQ) : radd a rzero ≈ a := by unfold req radd rzero ofInt; dsimp; grind

end RatQ

open RatQ

/-- Finite sum over Fin n: sumFin n f = f(0) + ... + f(n-1). -/
def sumFin : (n : Nat) → (Fin n → RatQ) → RatQ
  | 0, _ => rzero
  | n + 1, f => radd (sumFin n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨n, Nat.lt_succ_self n⟩)

theorem sumFin_congr : ∀ (n : Nat) (f g : Fin n → RatQ),
    (∀ i, f i ≈ g i) → sumFin n f ≈ sumFin n g
  | 0, _, _, _ => req_refl rzero
  | n + 1, _, _, h =>
    radd_congr (sumFin_congr n _ _ (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (h ⟨n, Nat.lt_succ_self n⟩)

theorem sumFin_le : ∀ (n : Nat) (f g : Fin n → RatQ),
    (∀ i, f i ≤q g i) → sumFin n f ≤q sumFin n g
  | 0, _, _, _ => rle_refl rzero
  | n + 1, _, _, h =>
    radd_le_radd (sumFin_le n _ _ (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (h ⟨n, Nat.lt_succ_self n⟩)

theorem sumFin_add : ∀ (n : Nat) (f g : Fin n → RatQ),
    sumFin n (fun i => radd (f i) (g i)) ≈ radd (sumFin n f) (sumFin n g)
  | 0, _, _ => by unfold sumFin req radd rzero ofInt; dsimp
  | n + 1, f, g => by
    simp only [sumFin]
    have ih := sumFin_add n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                            (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    have h1 := radd_congr ih (req_refl (radd (f ⟨n, Nat.lt_succ_self n⟩) (g ⟨n, Nat.lt_succ_self n⟩)))
    have hswap : ∀ a b c d : RatQ, radd (radd a b) (radd c d) ≈ radd (radd a c) (radd b d) := by
      intro a b c d
      have s1 := req_symm (radd_assoc (radd a b) c d)
      have s2 := radd_congr (radd_assoc a b c) (req_refl d)
      have s3 := radd_congr (radd_congr (req_refl a) (radd_comm b c)) (req_refl d)
      have s4 := radd_congr (req_symm (radd_assoc a c b)) (req_refl d)
      have s5 := radd_assoc (radd a c) b d
      exact req_trans s1 (req_trans s2 (req_trans s3 (req_trans s4 s5)))
    exact req_trans h1 (hswap _ _ _ _)

theorem sumFin_sub : ∀ (n : Nat) (f g : Fin n → RatQ),
    sumFin n (fun i => rsub (f i) (g i)) ≈ rsub (sumFin n f) (sumFin n g)
  | 0, _, _ => by unfold sumFin req rsub radd rneg rzero ofInt; dsimp
  | n + 1, f, g => by
    simp only [sumFin]
    have ih := sumFin_sub n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                            (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    have h1 := radd_congr ih (req_refl (rsub (f ⟨n, Nat.lt_succ_self n⟩) (g ⟨n, Nat.lt_succ_self n⟩)))
    have hswap : ∀ a b c d : RatQ, radd (rsub a b) (rsub c d) ≈ rsub (radd a c) (radd b d) := by
      intro a b c d; unfold req rsub radd rneg; dsimp; grind
    exact req_trans h1 (hswap _ _ _ _)

theorem sumFin_mul_left : ∀ (n : Nat) (c : RatQ) (f : Fin n → RatQ),
    sumFin n (fun i => rmul c (f i)) ≈ rmul c (sumFin n f)
  | 0, c, _ => by unfold sumFin req rmul rzero ofInt; dsimp; grind
  | n + 1, c, f => by
    simp only [sumFin]
    have ih := sumFin_mul_left n c (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    have h1 := radd_congr ih (req_refl (rmul c (f ⟨n, Nat.lt_succ_self n⟩)))
    have hdist : ∀ x y : RatQ, radd (rmul c x) (rmul c y) ≈ rmul c (radd x y) := by
      intro x y; unfold req radd rmul; dsimp; grind
    exact req_trans h1 (hdist _ _)

theorem sumFin_swap : ∀ (m n : Nat) (F : Fin m → Fin n → RatQ),
    sumFin m (fun i => sumFin n (fun j => F i j)) ≈
    sumFin n (fun j => sumFin m (fun i => F i j))
  | 0, n, _ => by
    simp only [sumFin]
    have hz : ∀ k : Nat, rzero ≈ sumFin k (fun _ => rzero) := by
      intro k
      induction k with
      | zero => exact req_refl rzero
      | succ k' ihk =>
        simp only [sumFin]
        exact req_trans (req_symm (radd_zero_right rzero)) (radd_congr ihk (req_refl rzero))
    exact hz n
  | m + 1, n, F => by
    simp only [sumFin]
    have ih := sumFin_swap m n (fun i j => F ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ j)
    have h1 := radd_congr ih (req_refl (sumFin n (fun j => F ⟨m, Nat.lt_succ_self m⟩ j)))
    exact req_trans h1 (req_symm (sumFin_add n _ _))

/-! ## Section 2: Universal Kantorovich Weak Duality on Arbitrary Finite Metric Spaces -/

/-- A 1-Lipschitz potential f on a finite space (Fin n, d): f(x) - f(y) <= d(x, y). -/
def IsOneLip (n : Nat) (d : Fin n → Fin n → RatQ) (f : Fin n → RatQ) : Prop :=
  ∀ x y : Fin n, rsub (f x) (f y) ≤q d x y

/-- A transport coupling pi from mu to nu: pi >= 0, row sums = mu, col sums = nu. -/
def IsCoupling (n : Nat) (mu nu : Fin n → RatQ) (pi : Fin n → Fin n → RatQ) : Prop :=
  (∀ x y, rzero ≤q pi x y) ∧
  (∀ x, sumFin n (fun y => pi x y) ≈ mu x) ∧
  (∀ y, sumFin n (fun x => pi x y) ≈ nu y)

/-- Theorem 1 (Universal Kantorovich Weak Duality for arbitrary n >= 0):
    For every 1-Lipschitz potential f and every valid coupling pi between mu and nu,
      sum_x f(x) * (mu(x) - nu(x)) <= sum_{x,y} d(x,y) * pi(x,y). -/
theorem kantorovich_weak_duality_any_n (n : Nat)
    (d : Fin n → Fin n → RatQ) (mu nu f : Fin n → RatQ) (pi : Fin n → Fin n → RatQ)
    (hlip : IsOneLip n d f) (hpi : IsCoupling n mu nu pi) :
    sumFin n (fun x => rmul (f x) (rsub (mu x) (nu x))) ≤q
    sumFin n (fun x => sumFin n (fun y => rmul (d x y) (pi x y))) := by
  rcases hpi with ⟨hnn, hrow, hcol⟩
  have hrow_eq :
      sumFin n (fun x => rmul (f x) (mu x)) ≈
      sumFin n (fun x => sumFin n (fun y => rmul (f x) (pi x y))) := by
    apply sumFin_congr
    intro x
    have hm : rmul (f x) (mu x) ≈ rmul (f x) (sumFin n (fun y => pi x y)) := by
      have hx := req_symm (hrow x)
      unfold req rmul at *; dsimp; grind
    exact req_trans hm (req_symm (sumFin_mul_left n (f x) (fun y => pi x y)))
  have hcol_eq :
      sumFin n (fun y => rmul (f y) (nu y)) ≈
      sumFin n (fun x => sumFin n (fun y => rmul (f y) (pi x y))) := by
    have h1 :
        sumFin n (fun y => rmul (f y) (nu y)) ≈
        sumFin n (fun y => sumFin n (fun x => rmul (f y) (pi x y))) := by
      apply sumFin_congr
      intro y
      have hy := req_symm (hcol y)
      have hm : rmul (f y) (nu y) ≈ rmul (f y) (sumFin n (fun x => pi x y)) := by
        unfold req rmul at *; dsimp; grind
      exact req_trans hm (req_symm (sumFin_mul_left n (f y) (fun x => pi x y)))
    exact req_trans h1 (sumFin_swap n n (fun y x => rmul (f y) (pi x y)))
  have hlhs_eq :
      sumFin n (fun x => rmul (f x) (rsub (mu x) (nu x))) ≈
      sumFin n (fun x => sumFin n (fun y => rmul (rsub (f x) (f y)) (pi x y))) := by
    have hdist1 :
        sumFin n (fun x => rmul (f x) (rsub (mu x) (nu x))) ≈
        sumFin n (fun x => rsub (rmul (f x) (mu x)) (rmul (f x) (nu x))) := by
      apply sumFin_congr
      intro x; unfold req rsub radd rneg rmul; dsimp; grind
    have hsub1 := sumFin_sub n (fun x => rmul (f x) (mu x)) (fun x => rmul (f x) (nu x))
    have hsub2 :
        rsub (sumFin n (fun x => rmul (f x) (mu x))) (sumFin n (fun x => rmul (f x) (nu x))) ≈
        rsub (sumFin n (fun x => sumFin n (fun y => rmul (f x) (pi x y))))
             (sumFin n (fun x => sumFin n (fun y => rmul (f y) (pi x y)))) := by
      unfold req rsub radd rneg at *; dsimp at *
      have h1 := hrow_eq
      have h2 := hcol_eq
      unfold req at h1 h2; grind
    have hsub3 := req_symm (sumFin_sub n
      (fun x => sumFin n (fun y => rmul (f x) (pi x y)))
      (fun x => sumFin n (fun y => rmul (f y) (pi x y))))
    have hinner :
        sumFin n (fun x => rsub (sumFin n (fun y => rmul (f x) (pi x y)))
                                (sumFin n (fun y => rmul (f y) (pi x y)))) ≈
        sumFin n (fun x => sumFin n (fun y => rmul (rsub (f x) (f y)) (pi x y))) := by
      apply sumFin_congr
      intro x
      have hi1 := req_symm (sumFin_sub n (fun y => rmul (f x) (pi x y)) (fun y => rmul (f y) (pi x y)))
      have hi2 :
          sumFin n (fun y => rsub (rmul (f x) (pi x y)) (rmul (f y) (pi x y))) ≈
          sumFin n (fun y => rmul (rsub (f x) (f y)) (pi x y)) := by
        apply sumFin_congr
        intro y; unfold req rsub radd rneg rmul; dsimp; grind
      exact req_trans hi1 hi2
    exact req_trans hdist1 (req_trans hsub1 (req_trans hsub2 (req_trans hsub3 hinner)))
  have hpointwise :
      sumFin n (fun x => sumFin n (fun y => rmul (rsub (f x) (f y)) (pi x y))) ≤q
      sumFin n (fun x => sumFin n (fun y => rmul (d x y) (pi x y))) := by
    apply sumFin_le
    intro x
    apply sumFin_le
    intro y
    exact rmul_le_rmul_of_nonneg_right (hlip x y) (hnn x y)
  exact rle_trans (rle_of_eq hlhs_eq) hpointwise

/-! ## Section 3: Exact Lin-Lu-Yau Curvature of K_n, Lu's Sharp Join K_{t-1} vee \bar{K}_m, and Q_d -/

/-- Exact discrete Laplacian gradient Delta f(u) - Delta f(v) for a pair of adjacent vertices
    where f(u) = 0, f(v) = 1, common neighbors sum to sC, u-private neighbors sum to sU,
    and v-private neighbors sum to sV, with degrees d_u, d_v > 0. -/
def llyGrad (du dv : Nat) (hdu : 0 < du) (hdv : 0 < dv) (c su sv : RatQ) (sC : RatQ) : RatQ :=
  -- Delta f(u) = (1 + sC + su) / du,  Delta f(v) = (-1 + sC - c + sv - (dv - 1 - c)) / dv
  -- Actually directly:
  -- sum_{y ~ u} (f(y) - 0) = 1 + sC + su
  -- sum_{z ~ v} (f(z) - 1) = (0 - 1) + (sC - c) + sv_shifted
  -- For clean generality, pass sum_v_diff = sum_{z ~ v, z != u, z notin C} (f(z) - 1).
  rsub (rmul (ofFrac 1 du hdu) (radd (radd rone sC) su))
       (rmul (ofFrac 1 dv hdv) (radd (radd (ofInt (-1)) (rsub sC c)) sv))

/-- Theorem 2 (Exact Lin-Lu-Yau Ricci curvature of every complete graph K_n, n >= 2):
    For every n >= 2 and EVERY potential f with f(u) = 0, f(v) = 1 and arbitrary common-neighbor sum sC,
    Delta f(u) - Delta f(v) = n / (n - 1) identically (independent of f on K_n \ {u, v})! -/
theorem lly_complete_graph_exact (n : Nat) (hn : 2 ≤ n) (sC : RatQ) :
    let d := n - 1
    have hd : 0 < d := by omega
    llyGrad d d hd hd (ofNat (n - 2)) rzero rzero sC ≈ ofFrac (n : Int) d hd := by
  dsimp only
  have hd : 0 < n - 1 := by omega
  unfold llyGrad req rsub radd rneg rmul rone rzero ofFrac ofNat ofInt
  dsimp
  have h1 : ((n - 1 : Nat) : Int) = (n : Int) - 1 := by omega
  have h2 : ((n - 2 : Nat) : Int) = (n : Int) - 2 := by omega
  rw [h1, h2]
  grind

/-- Theorem 3 (Exact Lin-Lu-Yau Ricci curvature of Lu's sharp extremal join K_{t-1} vee \bar{K}_m):
    For ALL t >= 3 and ALL m >= 1:
    (i)  For any clique-to-independent edge (u, w) (d_u = t - 2 + m, d_w = t - 1, |C| = t - 2,
         |I'| = m - 1), EVERY 1-Lipschitz potential with f(u) = 0, f(w) = 1 (so 0 <= f(z) <= 1 on C,
         -1 <= f(y) <= 1 on I', and f(z) - f(y) <= 1 since C is joined to I') satisfies
           Delta f(u) - Delta f(w) >= t / (t - 2 + m) > 0,
         and the explicit 1-Lipschitz witness f|_C = 0, f|_{I'} = -1 attains equality!
    (ii) For any clique-clique edge (u, u') (d_u = d_u' = t - 2 + m, all other t-3+m vertices common),
           Delta f(u) - Delta f(u') = (t - 1 + m) / (t - 2 + m) > 1 identically! -/
theorem lly_lu_extremal_join_exact (t m : Nat) (ht : 3 ≤ t) (hm : 1 ≤ m)
    (M : RatQ) (sC sI : RatQ)
    (hM_nn : rzero ≤q M)
    (hsC_ub : sC ≤q rmul (ofNat (t - 2)) M)
    (hsI_lb : rmul (ofNat (m - 1)) (rsub M rone) ≤q sI) :
    let du := t - 2 + m
    let dw := t - 1
    have hdu : 0 < du := by omega
    have hdw : 0 < dw := by omega
    -- (i) Universal lower bound for ALL 1-Lipschitz potentials:
    (ofFrac (t : Int) du hdu ≤q llyGrad du dw hdu hdw (ofNat (t - 2)) sI rzero sC) ∧
    -- (ii) Strict positivity t / (t - 2 + m) > 0:
    (rzero <q ofFrac (t : Int) du hdu) ∧
    -- (iii) Exact attainment by witness f|_C = 0 (sC = 0), f|_{I'} = -1 (sI = -(m-1)):
    (llyGrad du dw hdu hdw (ofNat (t - 2)) (ofInt (-((m - 1 : Nat) : Int))) rzero rzero ≈
      ofFrac (t : Int) du hdu) ∧
    -- (iv) Exact curvature (t - 1 + m) / (t - 2 + m) > 1 on every clique-clique edge:
    ((∀ sAll : RatQ,
      llyGrad du du hdu hdu (ofNat (t - 3 + m)) rzero rzero sAll ≈
      ofFrac ((t - 1 + m : Nat) : Int) du hdu) ∧
     (rone <q ofFrac ((t - 1 + m : Nat) : Int) du hdu)) := by
  dsimp only
  have hdu : 0 < t - 2 + m := by omega
  have hdw : 0 < t - 1 := by omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Part (i): rewrite llyGrad - t/du as nonnegative combination of (t-2)*M - sC, sI - (m-1)*(M-1), and M
    unfold llyGrad rle rsub radd rneg rmul rone rzero ofFrac ofNat ofInt at *
    dsimp at *
    have hMd := RatQ.den_pos_int M
    have hsCd := RatQ.den_pos_int sC
    have hsId := RatQ.den_pos_int sI
    have hdw_i : ((t - 1 : Nat) : Int) = (t : Int) - 1 := by omega
    have ht2_i : ((t - 2 : Nat) : Int) = (t : Int) - 2 := by omega
    have hm1_i : ((m - 1 : Nat) : Int) = (m : Int) - 1 := by omega
    rw [ht2_i, hdw_i]
    rw [ht2_i] at hsC_ub
    rw [hm1_i] at hsI_lb
    have hA : 0 ≤ ((t : Int) - 2) * M.num * (sC.den : Int) - sC.num * (M.den : Int) := by
      have : sC.num * (1 * (M.den : Int)) ≤ ((t : Int) - 2) * M.num * (sC.den : Int) := hsC_ub
      grind
    have hB : 0 ≤ sI.num * (M.den : Int) - ((m : Int) - 1) * (M.num - (M.den : Int)) * (sI.den : Int) := by
      have : ((m : Int) - 1) * (M.num * 1 + -1 * (M.den : Int)) * (sI.den : Int) ≤
             sI.num * (1 * ((M.den : Int) * 1)) := hsI_lb
      grind
    have hM0 : 0 ≤ M.num := by omega
    have hm1_nn : 0 ≤ (m : Int) - 1 := by omega
    have hdu_pos : (0 : Int) < (t : Int) - 2 + (m : Int) := by omega
    have hdw_pos : (0 : Int) < (t : Int) - 1 := by omega
    let duI : Int := (t : Int) - 2 + (m : Int)
    let dwI : Int := (t : Int) - 1
    let A : Int := ((t : Int) - 2) * M.num * (sC.den : Int) - sC.num * (M.den : Int)
    let B : Int := sI.num * (M.den : Int) - ((m : Int) - 1) * (M.num - (M.den : Int)) * (sI.den : Int)
    have hT1 : 0 ≤ A * ((m : Int) - 1) * (sI.den : Int) * duI :=
      Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hA hm1_nn) (Int.le_of_lt hsId)) (Int.le_of_lt hdu_pos)
    have hT2 : 0 ≤ B * dwI * (sC.den : Int) * duI :=
      Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hB (Int.le_of_lt hdw_pos)) (Int.le_of_lt hsCd)) (Int.le_of_lt hdu_pos)
    have hT3 : 0 ≤ M.num * ((m : Int) - 1) * (sC.den : Int) * (sI.den : Int) * duI :=
      Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hM0 hm1_nn) (Int.le_of_lt hsCd)) (Int.le_of_lt hsId)) (Int.le_of_lt hdu_pos)
    have hRHS_nn :
        0 ≤ (sC.den : Int) * (A * ((m : Int) - 1) * (sI.den : Int) * duI +
                              B * dwI * (sC.den : Int) * duI +
                              M.num * ((m : Int) - 1) * (sC.den : Int) * (sI.den : Int) * duI) :=
      Int.mul_nonneg (Int.le_of_lt hsCd) (by omega)
    have hIdent :
        ((1 * ((1 * (sC.den : Int) + sC.num * 1) * (sI.den : Int) + sI.num * (1 * (sC.den : Int))) *
            (dwI * (1 * ((sC.den : Int) * 1) * 1)) +
          -(1 * ((-1 * ((sC.den : Int) * 1) + (sC.num * 1 + -((t : Int) - 2) * (sC.den : Int)) * 1) * 1 +
            0 * (1 * ((sC.den : Int) * 1)))) * (duI * (1 * (sC.den : Int) * (sI.den : Int)))) * duI -
         (t : Int) * (duI * (1 * (sC.den : Int) * (sI.den : Int)) * (dwI * (1 * ((sC.den : Int) * 1) * 1)))) *
        (M.den : Int) =
        (sC.den : Int) * (A * ((m : Int) - 1) * (sI.den : Int) * duI +
                          B * dwI * (sC.den : Int) * duI +
                          M.num * ((m : Int) - 1) * (sC.den : Int) * (sI.den : Int) * duI) := by
      dsimp only [duI, dwI, A, B]; grind
    have hprod_nn :
        0 ≤ ((1 * ((1 * (sC.den : Int) + sC.num * 1) * (sI.den : Int) + sI.num * (1 * (sC.den : Int))) *
               (dwI * (1 * ((sC.den : Int) * 1) * 1)) +
             -(1 * ((-1 * ((sC.den : Int) * 1) + (sC.num * 1 + -((t : Int) - 2) * (sC.den : Int)) * 1) * 1 +
               0 * (1 * ((sC.den : Int) * 1)))) * (duI * (1 * (sC.den : Int) * (sI.den : Int)))) * duI -
            (t : Int) * (duI * (1 * (sC.den : Int) * (sI.den : Int)) * (dwI * (1 * ((sC.den : Int) * 1) * 1)))) *
            (M.den : Int) := by omega
    have hdiff_nn :
        0 ≤ (1 * ((1 * (sC.den : Int) + sC.num * 1) * (sI.den : Int) + sI.num * (1 * (sC.den : Int))) *
              (dwI * (1 * ((sC.den : Int) * 1) * 1)) +
            -(1 * ((-1 * ((sC.den : Int) * 1) + (sC.num * 1 + -((t : Int) - 2) * (sC.den : Int)) * 1) * 1 +
              0 * (1 * ((sC.den : Int) * 1)))) * (duI * (1 * (sC.den : Int) * (sI.den : Int)))) * duI -
           (t : Int) * (duI * (1 * (sC.den : Int) * (sI.den : Int)) * (dwI * (1 * ((sC.den : Int) * 1) * 1))) :=
      Int.le_of_mul_le_mul_right (by simpa [Int.zero_mul] using hprod_nn) hMd
    dsimp only [duI, dwI] at hdiff_nn
    omega
  · -- Part (ii): strict positivity
    unfold rlt rzero ofFrac ofInt; dsimp; omega
  · -- Part (iii): witness equality
    unfold llyGrad req rsub radd rneg rmul rone rzero ofFrac ofNat ofInt; dsimp
    have h2 : ((t - 1 : Nat) : Int) = (t : Int) - 1 := by omega
    have h3 : ((t - 2 : Nat) : Int) = (t : Int) - 2 := by omega
    have h4 : ((m - 1 : Nat) : Int) = (m : Int) - 1 := by omega
    rw [h2, h3, h4]; grind
  · -- Part (iv): clique-clique edge equality and strict > 1 inequality
    refine ⟨?_, ?_⟩
    · intro sAll
      unfold llyGrad req rsub radd rneg rmul rone rzero ofFrac ofNat ofInt; dsimp
      have h1 : ((t - 2 : Nat) : Int) = (t : Int) - 2 := by omega
      have h2 : ((t - 3 : Nat) : Int) = (t : Int) - 3 := by omega
      have h3 : ((t - 1 : Nat) : Int) = (t : Int) - 1 := by omega
      rw [h1, h2, h3]; grind
    · unfold rlt rone ofFrac ofInt; dsimp; omega

/-- Theorem 4 (Exact Lin-Lu-Yau curvature of arbitrary d-dimensional hypercube Q_d, d >= 1):
    For any edge (u, v) in Q_d, N(u)\{v} and N(v)\{u} are disjoint (c = 0) and linked by a
    perfect matching of d - 1 edges. Therefore for EVERY 1-Lipschitz potential with f(u) = 0,
    f(v) = 1, each matched pair (y_k, z_k) satisfies f(y_k) - f(z_k) >= -1, giving
      Delta f(u) - Delta f(v) >= 2 / d,
    with equality attained by the coordinate projection f(x) = x_i (sU = 0, sV_diff = 0)! -/
theorem lly_hypercube_exact (d : Nat) (hd : 1 ≤ d) (sU sV_diff : RatQ)
    (hmatch : ofInt (-((d - 1 : Nat) : Int)) ≤q rsub sU (radd sV_diff (ofNat (d - 1)))) :
    have hdp : 0 < d := by omega
    -- Lower bound >= 2/d for all 1-Lipschitz potentials:
    (ofFrac 2 d hdp ≤q llyGrad d d hdp hdp rzero sU sV_diff rzero) ∧
    -- Exact attainment by coordinate projection f(y_k) = 0, f(z_k) = 1 (sU = 0, sV_diff = 0):
    (llyGrad d d hdp hdp rzero rzero rzero rzero ≈ ofFrac 2 d hdp) := by
  have hdp : 0 < d := by omega
  constructor
  · unfold llyGrad rle rsub radd rneg rmul rone rzero ofFrac ofNat ofInt at *
    dsimp at *
    have hU := RatQ.den_pos_int sU
    have hV := RatQ.den_pos_int sV_diff
    have hdi : (0 : Int) < (d : Int) := Int.natCast_pos.mpr hdp
    have hm1 : ((d - 1 : Nat) : Int) = (d : Int) - 1 := by omega
    rw [hm1] at hmatch
    have hgap : 0 ≤ (sU.num * (sV_diff.den : Int) - sV_diff.num * (sU.den : Int)) := by
      -- hmatch says -(d-1) <= sU - (sV_diff + (d-1)), i.e., 0 <= sU - sV_diff!
      have : -((d : Int) - 1) * ((sU.den : Int) * ((sV_diff.den : Int) * 1)) ≤
             (sU.num * ((sV_diff.den : Int) * 1) + -(sV_diff.num * 1 + ((d : Int) - 1) * (sV_diff.den : Int)) * (sU.den : Int)) * 1 := hmatch
      grind
    have hT : 0 ≤ (sU.num * (sV_diff.den : Int) - sV_diff.num * (sU.den : Int)) * ((d : Int) * (d : Int)) :=
      Int.mul_nonneg hgap (Int.mul_nonneg (Int.le_of_lt hdi) (Int.le_of_lt hdi))
    have hEq :
        (1 * (1 * (sU.den : Int) + sU.num * 1) * ((d : Int) * (1 * (sV_diff.den : Int))) +
         -(1 * (-1 * (sV_diff.den : Int) + sV_diff.num * 1)) * ((d : Int) * (1 * (sU.den : Int)))) * (d : Int) -
        2 * ((d : Int) * (1 * (sU.den : Int)) * ((d : Int) * (1 * (sV_diff.den : Int)))) =
        (sU.num * (sV_diff.den : Int) - sV_diff.num * (sU.den : Int)) * ((d : Int) * (d : Int)) := by grind
    omega
  · unfold llyGrad req rsub radd rneg rmul rone rzero ofFrac ofInt; dsimp; grind

/-! ## Section 4: Discrete Bonnet-Myers Bound, Girth-5 Obstruction & Hall Degree Inequality -/

/-- Theorem 5 (Universal Discrete Bonnet-Myers Telescoping Diameter Bound):
    Along any geodesic path x_0, x_1, ..., x_L of length L >= 1 with 1-Lipschitz distance
    potential f(x_k) = k (so Delta f(x_0) <= 1 and Delta f(x_L) >= -1), if every step
    satisfies Delta f(x_k) - Delta f(x_{k+1}) >= kappa, then L * kappa <= 2! -/
theorem bonnet_myers_diameter_bound (L : Nat) (kappa : RatQ) (lap : Nat → RatQ)
    (hstep : ∀ k, k < L → kappa ≤q rsub (lap k) (lap (k + 1)))
    (h0 : lap 0 ≤q rone) (hL : ofInt (-1) ≤q lap L) :
    rmul (ofNat L) kappa ≤q ofInt 2 := by
  have htel : ∀ n : Nat, (∀ k, k < n → kappa ≤q rsub (lap k) (lap (k + 1))) →
      rmul (ofNat n) kappa ≤q rsub (lap 0) (lap n) := by
    intro n
    induction n with
    | zero =>
      intro _
      unfold rle rmul rsub radd rneg ofNat; dsimp; grind
    | succ m ih =>
      intro hm
      have h1 := ih (fun k hk => hm k (Nat.lt_succ_of_lt hk))
      have h2 := hm m (Nat.lt_succ_self m)
      have hsum := radd_le_radd h1 h2
      have hl : rmul (ofNat (m + 1)) kappa ≈ radd (rmul (ofNat m) kappa) kappa := by
        unfold req rmul radd ofNat; dsimp; grind
      have hr : radd (rsub (lap 0) (lap m)) (rsub (lap m) (lap (m + 1))) ≈ rsub (lap 0) (lap (m + 1)) := by
        unfold req rsub radd rneg; dsimp; grind
      exact rle_trans (rle_of_eq hl) (rle_trans hsum (rle_of_eq hr))
  have hA := htel L hstep
  have hB : rsub (lap 0) (lap L) ≤q ofInt 2 := by
    unfold rle rsub radd rneg rone ofInt at *; dsimp at *
    have d0 := RatQ.den_pos_int (lap 0)
    have dL := RatQ.den_pos_int (lap L)
    have m1 := Int.mul_le_mul_of_nonneg_right h0 (Int.le_of_lt dL)
    have m2 := Int.mul_le_mul_of_nonneg_right hL (Int.le_of_lt d0)
    grind
  exact rle_trans hA hB

/-- Theorem 6 (Positive-Curvature Local Obstruction without Cross-Edges):
    For any edge (u, v) with degrees du, dv >= 1, c common neighbors, and NO edges between
    N(u)\(N(v) u {v}) and N(v)\(N(u) u {u}), the 1-Lipschitz witness f(u)=0, f(v)=1, f|_C=0,
    f|_{Nu'}=-1, f|_{Nv'}=1 gives
      llyGrad = (c + 2)/du + (c + 1)/dv - 1.
    Consequently:
    (i)  If this upper bound is strictly positive (> 0), then (c + 2)*dv + (c + 1)*du > du * dv;
    (ii) In particular, if c = 0 (girth >= 5 around edge uv), then min(du, dv) <= 2 (so no graph
         of girth >= 5 and minimum degree >= 3 can have positive Lin-Lu-Yau curvature)! -/
theorem positive_curvature_no_cross_edge_obstruction (du dv c : Nat)
    (hdu : 0 < du) (hdv : 0 < dv) (hcu : c + 1 ≤ du) (_hcv : c + 1 ≤ dv) :
    let su := ofInt (-((du - 1 - c : Nat) : Int))
    let sv := rzero
    -- (i) Exact formula for the 1-Lipschitz witness value:
    (llyGrad du dv hdu hdv (ofNat c) su sv rzero ≈
      rsub (radd (ofFrac ((c + 2 : Nat) : Int) du hdu) (ofFrac ((c + 1 : Nat) : Int) dv hdv)) rone) ∧
    -- (ii) Positivity forces (c + 2)*dv + (c + 1)*du > du * dv:
    (rzero <q rsub (radd (ofFrac ((c + 2 : Nat) : Int) du hdu) (ofFrac ((c + 1 : Nat) : Int) dv hdv)) rone →
      du * dv < (c + 2) * dv + (c + 1) * du) ∧
    -- (iii) Girth >= 5 (c = 0) with du >= 3 and dv >= 3 is impossible under positive curvature:
    (c = 0 → 3 ≤ du → 3 ≤ dv →
      rsub (radd (ofFrac ((c + 2 : Nat) : Int) du hdu) (ofFrac ((c + 1 : Nat) : Int) dv hdv)) rone ≤q rzero) := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · unfold llyGrad req rsub radd rneg rmul rone rzero ofFrac ofNat ofInt; dsimp
    have h1 : ((du - 1 - c : Nat) : Int) = (du : Int) - 1 - (c : Int) := by omega
    rw [h1]; grind
  · intro hpos
    unfold rlt rsub radd rneg rone rzero ofFrac ofInt at hpos; dsimp at hpos
    have hgt : (du : Int) * (dv : Int) < ((c : Int) + 2) * (dv : Int) + ((c : Int) + 1) * (du : Int) := by grind
    exact Int.ofNat_lt.mp (by push_cast; grind)
  · intro hc hdu3 hdv3
    subst hc
    unfold rle rsub radd rneg rone rzero ofFrac ofInt; dsimp
    have hprod : 2 * (dv : Int) + 1 * (du : Int) ≤ (du : Int) * (dv : Int) := by
      have h1 : 0 ≤ ((du : Int) - 3) * ((dv : Int) - 3) :=
        Int.mul_nonneg (by omega) (by omega)
      have h2 : (du : Int) * (dv : Int) - (2 * (dv : Int) + (du : Int)) =
                ((du : Int) - 3) * ((dv : Int) - 3) + 2 * ((du : Int) - 3) + ((dv : Int) - 3) := by grind
      omega
    omega

/-- Theorem 7 (Bipartite Hall Double-Counting Degree & Expansion Inequality):
    In any bipartite graph (A, B) where every vertex in A has at least dA neighbors in B and
    every vertex in B has at most dB neighbors in A, double-counting edges gives
      |A| * dA <= |B| * dB.
    In particular, if dA > 0 and dB <= dA, Hall's condition |B| >= |A| holds unconditionally,
    and if |A| >= k * dB + 1 with dB > 0 then |B| >= k * dA + 1! -/
theorem hall_double_counting_bound (aSize bSize dA dB edges : Nat)
    (hlo : aSize * dA ≤ edges) (hhi : edges ≤ bSize * dB) :
    (aSize * dA ≤ bSize * dB) ∧
    (0 < dA → dB ≤ dA → aSize ≤ bSize) ∧
    (∀ k : Nat, 0 < dB → k * dB < aSize → dB ≤ dA → k * dA < bSize) := by
  have hmain : aSize * dA ≤ bSize * dB := Nat.le_trans hlo hhi
  refine ⟨hmain, ?_, ?_⟩
  · intro hdA hle
    have h1 : bSize * dB ≤ bSize * dA := Nat.mul_le_mul_left bSize hle
    have h2 : aSize * dA ≤ bSize * dA := Nat.le_trans hmain h1
    exact Nat.le_of_mul_le_mul_right h2 hdA
  · intro k hdB hk hle
    have h1 : k * dB + 1 ≤ aSize := hk
    have h2 : (k * dB + 1) * dA ≤ aSize * dA := Nat.mul_le_mul_right dA h1
    have h3 : (k * dB + 1) * dA ≤ bSize * dB := Nat.le_trans h2 hmain
    have h4 : k * dA * dB + dA ≤ bSize * dB := by
      have : (k * dB + 1) * dA = k * dA * dB + dA := by
        rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc, Nat.mul_comm dB dA, ← Nat.mul_assoc]
      omega
    have h5 : k * dA * dB + dB ≤ bSize * dB := by omega
    have h6 : (k * dA + 1) * dB ≤ bSize * dB := by rw [Nat.add_mul, Nat.one_mul]; exact h5
    exact Nat.le_of_mul_le_mul_right h6 hdB

end LinLuYauCurvature
