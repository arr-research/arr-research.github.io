/-!
# YangMillsClassGapCore — Standalone Lean 4.36.0 Verification Kernel
Record: ARR-2026-7D2BBEC8MJ8BM80S (Version 2)

Zero-import, warning-free (`lean -DwarningAsError=true`), axiom-clean formalization of:
1. Abstract group gauge-conjugation, arbitrary-length radial-cut path gauge fixing,
   and exact Lemma 3.7 prefix-shift conjugacy over any group `GroupOps G`.
2. Universal Parseval reflection positivity (nonnegativity and strict positivity for
   nonzero character polynomials) and mean-zero spectral norm bounds over `Fin n`.
3. Exact SU(2) and SO(3) Casimir spectrum (`4 c_n = n (n + 2)`), uniqueness of the
   sharp gaps `c_*(SU(2)) = 3/4` and `c_*(SO(3)) = 2`, exact quotient elevation ratio
   `8/3`, and universal product / central-quotient gap calculus (Proposition 5.4).
4. Direct non-abelian `S_3` character orthogonality, Lemma 2.1 orbital character
   product, universal-area Migdal convolution, and exact multi-edge annular
   cellulation disintegration (both a strictly regular zero-pinched-vertex
   2-quadrilateral annulus and a subdivided cut-length-2 annulus) matching the
   Lemma 3.7 orbital integral and Theorem 3.9 class transfer kernel for all areas
   `(a1, a2) : Nat × Nat` and all `(g, h) : S3 × S3`.
-/

namespace YangMillsClassGapCore

/-! ## Section 1: Abstract Group Operations and Lemma 3.7 Gauge-Shift Algebra -/

/-- Minimal algebraic signature of a group (zero external imports). -/
structure GroupOps (G : Type) where
  one : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  mul_left_inv : ∀ a, mul (inv a) a = one
  mul_right_inv : ∀ a, mul a (inv a) = one

/-- Conjugation `u⁻¹ · q · u` in an abstract group `grp`. -/
def conj {G : Type} (grp : GroupOps G) (u q : G) : G :=
  grp.mul (grp.mul (grp.inv u) q) u

/-- Annular cut-disk exterior holonomy word `g · x · h⁻¹ · x⁻¹`. -/
def annularWord {G : Type} (grp : GroupOps G) (g h x : G) : G :=
  grp.mul (grp.mul (grp.mul g x) (grp.inv h)) (grp.inv x)

/-- Left cancellation in an abstract group. -/
theorem group_mul_left_cancel {G : Type} (grp : GroupOps G)
    {a b c : G} (h : grp.mul a b = grp.mul a c) : b = c := by
  have h1 : grp.mul (grp.inv a) (grp.mul a b) = grp.mul (grp.inv a) (grp.mul a c) :=
    congrArg (grp.mul (grp.inv a)) h
  rw [← grp.mul_assoc, ← grp.mul_assoc, grp.mul_left_inv, grp.one_mul, grp.one_mul] at h1
  exact h1

/-- Anti-homomorphism law for inversion: `(a · b)⁻¹ = b⁻¹ · a⁻¹`. -/
theorem group_inv_mul {G : Type} (grp : GroupOps G) (a b : G) :
    grp.inv (grp.mul a b) = grp.mul (grp.inv b) (grp.inv a) := by
  apply group_mul_left_cancel grp (a := grp.mul a b)
  rw [grp.mul_right_inv]
  rw [grp.mul_assoc, ← grp.mul_assoc b (grp.inv b) (grp.inv a), grp.mul_right_inv,
      grp.one_mul, grp.mul_right_inv]

/-- Involution law for inversion: `(a⁻¹)⁻¹ = a`. -/
theorem group_inv_inv {G : Type} (grp : GroupOps G) (a : G) :
    grp.inv (grp.inv a) = a := by
  apply group_mul_left_cancel grp (a := grp.inv a)
  rw [grp.mul_right_inv, grp.mul_left_inv]

/-- Conjugation commutes with inversion: `(u⁻¹ q u)⁻¹ = u⁻¹ q⁻¹ u`. -/
theorem conj_inv {G : Type} (grp : GroupOps G) (u q : G) :
    grp.inv (conj grp u q) = conj grp u (grp.inv q) := by
  unfold conj
  rw [group_inv_mul, group_inv_mul, group_inv_inv, grp.mul_assoc]

/-- Exact algebraic heart of Lemma 3.7 (radial-cut prefix-shift conjugacy):
for arbitrary boundary holonomies `g, h`, arbitrary boundary prefix paths
`a1` (from `v1` to `w1`) and `b1` (from `v2` to `w2`), and shifted relative
transport `x = a1⁻¹ · y · b1`, the cut-disk exterior word equals the
`a1`-conjugate of `g · y · h⁻¹ · y⁻¹`. -/
theorem lemma37_prefix_shift_conjugacy {G : Type} (grp : GroupOps G)
    (g h a1 b1 y : G) :
    annularWord grp (conj grp a1 g) (conj grp b1 h)
      (grp.mul (grp.mul (grp.inv a1) y) b1)
    = conj grp a1 (annularWord grp g h y) := by
  unfold annularWord
  rw [conj_inv]
  rw [group_inv_mul, group_inv_mul, group_inv_inv]
  unfold conj
  repeat rw [grp.mul_assoc]
  -- Reduce inner `a1 · a1⁻¹ = 1`
  have ha : grp.mul a1 (grp.mul (grp.inv a1)
      (grp.mul y (grp.mul b1 (grp.mul (grp.inv b1)
      (grp.mul (grp.inv h) (grp.mul b1 (grp.mul (grp.inv b1)
      (grp.mul (grp.inv y) a1))))))))
      = grp.mul y (grp.mul (grp.inv h) (grp.mul (grp.inv y) a1)) := by
    rw [← grp.mul_assoc a1 (grp.inv a1), grp.mul_right_inv, grp.one_mul]
    rw [← grp.mul_assoc b1 (grp.inv b1), grp.mul_right_inv, grp.one_mul]
    rw [← grp.mul_assoc b1 (grp.inv b1), grp.mul_right_inv, grp.one_mul]
  rw [ha]

/-- Any central function `f : G → α` eliminates both boundary prefixes `a1, b1`
under the Haar bi-invariant change of variable `x = a1⁻¹ · y · b1`. -/
theorem lemma37_central_prefix_reduction {G α : Type} (grp : GroupOps G)
    (f : G → α) (hcentral : ∀ u q, f (conj grp u q) = f q)
    (g h a1 b1 y : G) :
    f (annularWord grp (conj grp a1 g) (conj grp b1 h)
        (grp.mul (grp.mul (grp.inv a1) y) b1))
    = f (annularWord grp g h y) := by
  rw [lemma37_prefix_shift_conjugacy]
  exact hcentral a1 (annularWord grp g h y)

/-- Gauge transformation of a 4-edge face conjugates its holonomy by the base-vertex potential. -/
theorem gauge_face4_holonomy_conjugacy {G : Type} (grp : GroupOps G)
    (u1 u2 u3 u4 k0 k1 k2 k3 : G) :
    grp.mul
      (grp.mul
        (grp.mul
          (grp.mul (grp.mul (grp.inv k0) u1) k1)
          (grp.mul (grp.mul (grp.inv k1) u2) k2))
        (grp.mul (grp.mul (grp.inv k2) u3) k3))
      (grp.mul (grp.mul (grp.inv k3) u4) k0)
    = conj grp k0 (grp.mul (grp.mul (grp.mul u1 u2) u3) u4) := by
  unfold conj
  repeat rw [grp.mul_assoc]
  rw [← grp.mul_assoc k1 (grp.inv k1), grp.mul_right_inv, grp.one_mul]
  rw [← grp.mul_assoc k2 (grp.inv k2), grp.mul_right_inv, grp.one_mul]
  rw [← grp.mul_assoc k3 (grp.inv k3), grp.mul_right_inv, grp.one_mul]

/-- Ordered product of edge variables along a directed path. -/
def pathProd {G : Type} (grp : GroupOps G) : List G → G
  | [] => grp.one
  | e :: es => grp.mul e (pathProd grp es)

/-- Vertex gauge transformation of a path `e_1, ..., e_m` with endpoint potentials
`kStart, kEnd` and interior vertex potentials `ks` (length `m - 1`). -/
def gaugePath {G : Type} (grp : GroupOps G) :
    G → List G → List G → G → List G
  | _, _, [], _ => []
  | kStart, [], [e], kEnd => [grp.mul (grp.mul (grp.inv kStart) e) kEnd]
  | kStart, k :: ks, e :: e' :: es, kEnd =>
      grp.mul (grp.mul (grp.inv kStart) e) k :: gaugePath grp k ks (e' :: es) kEnd
  | _, _, _ :: _ :: _, _ => []
  | _, _ :: _, [_], _ => []

/-- Universal path gauge covariance: for any path of length `m ≥ 1` and any
`m - 1` interior vertex potentials, the gauge-transformed path holonomy equals
`kStart⁻¹ · pathProd(es) · kEnd`. -/
theorem path_gauge_transform_prod {G : Type} (grp : GroupOps G) :
    ∀ (es ks : List G) (kStart kEnd : G),
      es ≠ [] →
      ks.length + 1 = es.length →
      pathProd grp (gaugePath grp kStart ks es kEnd)
        = grp.mul (grp.mul (grp.inv kStart) (pathProd grp es)) kEnd
  | [], _, _, _, hne, _ => absurd rfl hne
  | [e], [], kStart, kEnd, _, _ => by
      simp [gaugePath, pathProd, grp.mul_one, grp.mul_assoc]
  | [e], _ :: ks, _, _, _, hlen => by
      simp only [List.length_cons, List.length_nil] at hlen
      omega
  | _ :: _ :: _, [], _, _, _, hlen => by
      simp only [List.length_cons, List.length_nil] at hlen
      omega
  | e :: e' :: es, k :: ks, kStart, kEnd, _, hlen => by
      have hlen' : ks.length + 1 = (e' :: es).length := by
        simp only [List.length_cons] at hlen ⊢
        omega
      have ih := path_gauge_transform_prod grp (e' :: es) ks k kEnd (List.cons_ne_nil e' es) hlen'
      simp only [gaugePath, pathProd]
      rw [ih]
      dsimp only [pathProd]
      repeat rw [grp.mul_assoc]
      rw [← grp.mul_assoc k (grp.inv k), grp.mul_right_inv, grp.one_mul]

/-- Explicit boundary-fixed interior potentials along a radial cut path
`α = (e_1, ..., e_m)` (`m ≥ 1`) with `k_{w_1} = 1` and `k_{w_2} = 1`:
sets `k_{u_j} = (e_1 · ... · e_j)⁻¹`, driving the first `m - 1` links to `1`
and concentrating the entire transport `x = e_1 · ... · e_m` on the final link `e_m`. -/
def cutFixPotentialsAux {G : Type} (grp : GroupOps G) : G → List G → List G
  | _, [] => []
  | _, [_] => []
  | acc, e :: e' :: es =>
      let acc' := grp.mul acc e
      grp.inv acc' :: cutFixPotentialsAux grp acc' (e' :: es)

def cutFixPotentials {G : Type} (grp : GroupOps G) (es : List G) : List G :=
  cutFixPotentialsAux grp grp.one es

theorem cutFixPotentialsAux_length {G : Type} (grp : GroupOps G) :
    ∀ (acc : G) (es : List G),
      es ≠ [] → (cutFixPotentialsAux grp acc es).length + 1 = es.length
  | _, [], hne => absurd rfl hne
  | _, [_], _ => rfl
  | acc, e :: e' :: es, _ => by
      simp only [cutFixPotentialsAux, List.length_cons]
      have ih := cutFixPotentialsAux_length grp (grp.mul acc e) (e' :: es) (by simp)
      simp only [List.length_cons] at ih
      omega

theorem cut_path_gauge_fix_canonical_aux {G : Type} (grp : GroupOps G) :
    ∀ (acc : G) (es : List G),
      es ≠ [] →
      gaugePath grp (grp.inv acc) (cutFixPotentialsAux grp acc es) es grp.one
        = List.replicate (es.length - 1) grp.one ++ [grp.mul acc (pathProd grp es)]
  | _, [], hne => absurd rfl hne
  | acc, [e], _ => by
      simp only [cutFixPotentialsAux, gaugePath, List.length_singleton, Nat.sub_self,
                 List.replicate_zero, List.nil_append, pathProd]
      rw [group_inv_inv, grp.mul_one, grp.mul_one]
  | acc, e :: e' :: es, _ => by
      have ih := cut_path_gauge_fix_canonical_aux grp (grp.mul acc e) (e' :: es) (by simp)
      simp only [cutFixPotentialsAux, gaugePath]
      rw [ih]
      have hfirst : grp.mul (grp.mul (grp.inv (grp.inv acc)) e) (grp.inv (grp.mul acc e))
          = grp.one := by
        rw [group_inv_inv, grp.mul_right_inv]
      rw [hfirst]
      simp only [List.length_cons, Nat.add_sub_cancel, pathProd]
      rw [List.replicate_succ, List.cons_append, grp.mul_assoc]

/-- Universal radial-cut gauge-fixing theorem (handles `m = 1` with zero interior
potentials and every `m ≥ 2` uniformly): fixing boundary potentials `k_{w_1} = k_{w_2} = 1`
and choosing interior potentials `cutFixPotentials grp es` transforms `es` into
`[1, ..., 1, pathProd grp es]` while preserving the cut holonomy `x = pathProd grp es`. -/
theorem cut_path_gauge_fix_holonomy {G : Type} (grp : GroupOps G)
    (es : List G) (hne : es ≠ []) :
    gaugePath grp grp.one (cutFixPotentials grp es) es grp.one
      = List.replicate (es.length - 1) grp.one ++ [pathProd grp es]
    ∧ pathProd grp (gaugePath grp grp.one (cutFixPotentials grp es) es grp.one)
      = pathProd grp es := by
  have h1inv : grp.inv grp.one = grp.one := by
    apply group_mul_left_cancel grp (a := grp.one)
    rw [grp.mul_right_inv, grp.one_mul]
  have hcanon := cut_path_gauge_fix_canonical_aux grp grp.one es hne
  rw [h1inv, grp.one_mul] at hcanon
  have hprod := path_gauge_transform_prod grp es (cutFixPotentials grp es)
    grp.one grp.one hne (cutFixPotentialsAux_length grp grp.one es hne)
  rw [h1inv, grp.one_mul, grp.mul_one] at hprod
  exact ⟨hcanon, hprod⟩

/-! ## Section 2: Universal Parseval Reflection Positivity and Spectral Norm Bounds -/

/-- Exact finite sum over `Fin n` in `Int`. -/
def sumFin : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumFin n (fun i => f i.castSucc) + f (Fin.last n)

theorem sumFin_nonneg : ∀ (n : Nat) (f : Fin n → Int),
    (∀ i, 0 ≤ f i) → 0 ≤ sumFin n f
  | 0, _, _ => Int.le_refl 0
  | n + 1, f, h => by
      have ih := sumFin_nonneg n (fun i => f i.castSucc) (fun i => h i.castSucc)
      have hl := h (Fin.last n)
      simp only [sumFin]
      omega

theorem sumFin_pos_of_exists_pos : ∀ (n : Nat) (f : Fin n → Int),
    (∀ i, 0 ≤ f i) → (∃ j, 0 < f j) → 0 < sumFin n f
  | 0, _, _, ⟨j, _⟩ => Fin.elim0 j
  | n + 1, f, hnn, ⟨j, hj⟩ => by
      simp only [sumFin]
      by_cases hlast : j.val = n
      · have heq : j = Fin.last n := Fin.ext hlast
        subst heq
        have ih := sumFin_nonneg n (fun i => f i.castSucc) (fun i => hnn i.castSucc)
        omega
      · have hlt : j.val < n := by omega
        let j' : Fin n := ⟨j.val, hlt⟩
        have hj' : j'.castSucc = j := Fin.ext rfl
        have hpos' : 0 < f j'.castSucc := by rw [hj']; exact hj
        have ih := sumFin_pos_of_exists_pos n (fun i => f i.castSucc)
          (fun i => hnn i.castSucc) ⟨j', hpos'⟩
        have hl := hnn (Fin.last n)
        omega

theorem sumFin_le_sumFin : ∀ (n : Nat) (f g : Fin n → Int),
    (∀ i, f i ≤ g i) → sumFin n f ≤ sumFin n g
  | 0, _, _, _ => Int.le_refl 0
  | n + 1, f, g, h => by
      have ih := sumFin_le_sumFin n (fun i => f i.castSucc) (fun i => g i.castSucc)
        (fun i => h i.castSucc)
      have hl := h (Fin.last n)
      simp only [sumFin]
      omega

theorem sumFin_const_mul : ∀ (n : Nat) (c : Int) (f : Fin n → Int),
    sumFin n (fun i => c * f i) = c * sumFin n f
  | 0, c, _ => by simp [sumFin]
  | n + 1, c, f => by
      simp only [sumFin]
      rw [sumFin_const_mul n c (fun i => f i.castSucc), Int.mul_add]

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · have hneg : 0 ≤ -x := by omega
    have hmul := Int.mul_nonneg hneg hneg
    have heq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [heq] at hmul
    exact hmul

theorem int_sq_pos_of_ne_zero {x : Int} (hx : x ≠ 0) : 0 < x * x := by
  by_cases hpos : 0 < x
  · exact Int.mul_pos hpos hpos
  · have hneg : 0 < -x := by omega
    have hmul := Int.mul_pos hneg hneg
    have heq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [heq] at hmul
    exact hmul

/-- Universal Parseval reflection positivity (Appendix A): any nonnegative spectral
weights yield a positive semidefinite reflected quadratic form, and strictly positive
weights yield strict positivity on every nonzero finite character polynomial. -/
theorem parseval_reflection_nonneg (n : Nat) (w f : Fin n → Int)
    (hw : ∀ i, 0 ≤ w i) :
    0 ≤ sumFin n (fun i => w i * (f i * f i)) := by
  apply sumFin_nonneg
  intro i
  exact Int.mul_nonneg (hw i) (int_sq_nonneg (f i))

theorem parseval_reflection_strict_pos (n : Nat) (w f : Fin n → Int)
    (hw : ∀ i, 0 < w i) (hf : ∃ j, f j ≠ 0) :
    0 < sumFin n (fun i => w i * (f i * f i)) := by
  apply sumFin_pos_of_exists_pos
  · intro i
    have hwi : 0 ≤ w i := by have := hw i; omega
    exact Int.mul_nonneg hwi (int_sq_nonneg (f i))
  · rcases hf with ⟨j, hj⟩
    exact ⟨j, Int.mul_pos (hw j) (int_sq_pos_of_ne_zero hj)⟩

/-- Universal Parseval operator-norm bound (Theorem 5.1): if every non-vacuum
squared eigenvalue `w_i` satisfies `0 ≤ w_i ≤ M`, then
`∑_i w_i f_i^2 ≤ M ∑_i f_i^2`. -/
theorem spectral_norm_bound_mean_zero (n : Nat) (w f : Fin n → Int) (M : Int)
    (hM : ∀ i, w i ≤ M) :
    sumFin n (fun i => w i * (f i * f i)) ≤ M * sumFin n (fun i => f i * f i) := by
  rw [← sumFin_const_mul]
  apply sumFin_le_sumFin
  intro i
  exact Int.mul_le_mul_of_nonneg_right (hM i) (int_sq_nonneg (f i))

/-- Diagonal transfer-operator semigroup composition across areas `a` and `b`. -/
theorem transfer_semigroup_diagonal (n : Nat) (μ f : Fin n → Int) (a b : Nat) :
    ∀ i : Fin n, μ i ^ a * (μ i ^ b * f i) = μ i ^ (a + b) * f i := by
  intro i
  rw [← Int.mul_assoc, ← Int.pow_add]

/-! ## Section 3: Exact SU(2) and SO(3) Casimir Spectrum and Gap Calculus -/

/-- Exact scaled SU(2) Casimir `4 c_n = n (n + 2)` in `Nat` (so `c_n = n(n+2)/4`). -/
def su2Casimir4 (n : Nat) : Nat := n * (n + 2)

theorem su2Casimir4_early_values :
    su2Casimir4 0 = 0 ∧ su2Casimir4 1 = 3 ∧ su2Casimir4 2 = 8 ∧ su2Casimir4 3 = 15 := by
  decide

theorem su2Casimir4_strict_mono {m n : Nat} (h : m < n) :
    su2Casimir4 m < su2Casimir4 n := by
  unfold su2Casimir4
  have h1 : m + 2 < n + 2 := Nat.add_lt_add_right h 2
  have h2 : m * (m + 2) ≤ m * (n + 2) := Nat.mul_le_mul_left m (Nat.le_of_lt h1)
  have h3 : m * (n + 2) < n * (n + 2) := Nat.mul_lt_mul_of_pos_right h (Nat.succ_pos (n + 1))
  exact Nat.lt_of_le_of_lt h2 h3

/-- Sharp SU(2) gap (Corollary 5.3): for all `n ≥ 1`, `4 c_n ≥ 3` (i.e. `c_n ≥ 3/4`),
with equality if and only if `n = 1` (the fundamental representation `j = 1/2`). -/
theorem su2_gap_three_quarters_unique (n : Nat) (hn : 1 ≤ n) :
    3 ≤ su2Casimir4 n ∧ (su2Casimir4 n = 3 ↔ n = 1) := by
  constructor
  · by_cases h1 : n = 1
    · subst h1; decide
    · have hgt : 1 < n := by omega
      have hlt := su2Casimir4_strict_mono hgt
      have hval : su2Casimir4 1 = 3 := rfl
      omega
  · constructor
    · intro heq
      by_cases h1 : n = 1
      · exact h1
      · have hgt : 1 < n := by omega
        have hlt := su2Casimir4_strict_mono hgt
        have hval : su2Casimir4 1 = 3 := rfl
        omega
    · intro h1
      subst h1
      rfl

/-- Sharp SO(3) = SU(2)/{±I} gap (Proposition 5.4): only even labels `n = 2m`
descend to SO(3); for all `m ≥ 1`, `4 c_{2m} ≥ 8` (i.e. `c_{2m} ≥ 2`), with
equality if and only if `m = 1` (`n = 2`, adjoint representation `j = 1`). -/
theorem so3_gap_two_unique (m : Nat) (hm : 1 ≤ m) :
    8 ≤ su2Casimir4 (2 * m) ∧ (su2Casimir4 (2 * m) = 8 ↔ m = 1) := by
  constructor
  · by_cases h1 : m = 1
    · subst h1; decide
    · have hgt : 2 < 2 * m := by omega
      have hlt := su2Casimir4_strict_mono hgt
      have hval : su2Casimir4 2 = 8 := rfl
      omega
  · constructor
    · intro heq
      by_cases h1 : m = 1
      · exact h1
      · have hgt : 2 < 2 * m := by omega
        have hlt := su2Casimir4_strict_mono hgt
        have hval : su2Casimir4 2 = 8 := rfl
        omega
    · intro h1
      subst h1
      rfl

/-- Exact quotient gap ratio `c_*(SO(3)) / c_*(SU(2)) = 2 / (3/4) = 8/3`
and strict gap elevation `3/4 < 2`. -/
theorem so3_su2_gap_ratio_eight_thirds :
    3 * su2Casimir4 2 = 8 * su2Casimir4 1 ∧ su2Casimir4 1 < su2Casimir4 2 := by
  decide

/-- Universal product-group gap formula (Proposition 5.4(i)): for any two
nontrivial spectra `c1, c2` with `c1 0 = 0, c2 0 = 0` and minima `g1, g2`
attained at arbitrary nontrivial indices `n1 ≥ 1` and `m1 ≥ 1`, every
nontrivial product mode `(n, m) ≠ (0, 0)` satisfies `min g1 g2 ≤ c1 n + c2 m`,
and the bound is attained by `(n1, 0)` or `(0, m1)`. -/
theorem product_gap_min_formula
    (c1 c2 : Nat → Nat) (g1 g2 n1 m1 : Nat)
    (hc1_zero : c1 0 = 0) (hc2_zero : c2 0 = 0)
    (hc1_min : ∀ n, 1 ≤ n → g1 ≤ c1 n)
    (hc2_min : ∀ m, 1 ≤ m → g2 ≤ c2 m)
    (_hn1 : 1 ≤ n1) (_hm1 : 1 ≤ m1)
    (hc1_att : c1 n1 = g1) (hc2_att : c2 m1 = g2) :
    (∀ n m, (n ≠ 0 ∨ m ≠ 0) → Nat.min g1 g2 ≤ c1 n + c2 m)
    ∧ (c1 n1 + c2 0 = Nat.min g1 g2 ∨ c1 0 + c2 m1 = Nat.min g1 g2) := by
  constructor
  · intro n m hne
    rcases hne with hn | hm
    · have h1 : 1 ≤ n := by omega
      have hg1 := hc1_min n h1
      have hmin : Nat.min g1 g2 ≤ g1 := Nat.min_le_left g1 g2
      omega
    · have h2 : 1 ≤ m := by omega
      have hg2 := hc2_min m h2
      have hmin : Nat.min g1 g2 ≤ g2 := Nat.min_le_right g1 g2
      omega
  · by_cases hle : g1 ≤ g2
    · left
      rw [hc1_att, hc2_zero, Nat.add_zero]
      exact (Nat.min_eq_left hle).symm
    · right
      rw [hc1_zero, hc2_att, Nat.zero_add]
      have hge : g2 ≤ g1 := by omega
      exact (Nat.min_eq_right hge).symm

/-- Universal central-quotient gap monotonicity and biconditional strict-elevation
criterion (Proposition 5.4(ii)): restricting to a sub-dual `P` of nontrivial
irreps never lowers the minimum Casimir `g`, and every mode in `P` satisfies
`g < c n` if and only if no minimum-Casimir mode (`c n = g`) belongs to `P`. -/
theorem central_quotient_gap_elevation
    (c : Nat → Nat) (g : Nat) (P : Nat → Prop)
    (hmin : ∀ n, 1 ≤ n → g ≤ c n)
    (hP_nontriv : ∀ n, P n → 1 ≤ n) :
    (∀ n, P n → g ≤ c n)
    ∧ ((∀ n, P n → g < c n) ↔ (∀ n, P n → c n ≠ g)) := by
  constructor
  · intro n hn
    exact hmin n (hP_nontriv n hn)
  · constructor
    · intro hlt n hn
      have h := hlt n hn
      omega
    · intro hne n hn
      have hle := hmin n (hP_nontriv n hn)
      have hdiff := hne n hn
      omega

/-! ## Section 4: Direct Non-Abelian `S_3` Multi-Edge Annular Integration and Projection -/

/-- The non-abelian symmetric group `S_3 ≅ D_3` of order 6. -/
inductive S3
  | e | r | r2 | s | sr | sr2
  deriving DecidableEq, Repr

/-- Group multiplication on `S_3` (`r^3 = e`, `s^2 = e`, `s r = r^2 s`). -/
def s3Mul : S3 → S3 → S3
  | .e, x => x
  | x, .e => x
  | .r, .r => .r2
  | .r, .r2 => .e
  | .r, .s => .sr2
  | .r, .sr => .s
  | .r, .sr2 => .sr
  | .r2, .r => .e
  | .r2, .r2 => .r
  | .r2, .s => .sr
  | .r2, .sr => .sr2
  | .r2, .sr2 => .s
  | .s, .r => .sr
  | .s, .r2 => .sr2
  | .s, .s => .e
  | .s, .sr => .r
  | .s, .sr2 => .r2
  | .sr, .r => .sr2
  | .sr, .r2 => .s
  | .sr, .s => .r2
  | .sr, .sr => .e
  | .sr, .sr2 => .r
  | .sr2, .r => .s
  | .sr2, .r2 => .sr
  | .sr2, .s => .r
  | .sr2, .sr => .r2
  | .sr2, .sr2 => .e

/-- Group inversion on `S_3`. -/
def s3Inv : S3 → S3
  | .e => .e
  | .r => .r2
  | .r2 => .r
  | .s => .s
  | .sr => .sr
  | .sr2 => .sr2

/-- Exact `GroupOps S3` instance (all 5 group axioms proved by finite case analysis). -/
def s3Group : GroupOps S3 where
  one := .e
  mul := s3Mul
  inv := s3Inv
  mul_assoc := by intro a b c; cases a <;> cases b <;> cases c <;> rfl
  one_mul := by intro a; cases a <;> rfl
  mul_one := by intro a; cases a <;> rfl
  mul_left_inv := by intro a; cases a <;> rfl
  mul_right_inv := by intro a; cases a <;> rfl

/-- Witness that `S_3` is genuinely non-abelian. -/
theorem s3_nonabelian : s3Mul .r .s ≠ s3Mul .s .r := by
  decide

/-- Exact sum over all 6 elements of `S_3`. -/
def sumS3 (f : S3 → Int) : Int :=
  f .e + f .r + f .r2 + f .s + f .sr + f .sr2

/-- Irreducible representations of `S_3`: trivial (`d=1`), sign (`d=1`), and
2D standard (`d=2`). -/
inductive S3Irrep
  | triv | sgn | std
  deriving DecidableEq, Repr

/-- Irreducible characters of `S_3`. All values are exact integers. -/
def s3Chi : S3Irrep → S3 → Int
  | .triv, _ => 1
  | .sgn, .e => 1
  | .sgn, .r => 1
  | .sgn, .r2 => 1
  | .sgn, .s => -1
  | .sgn, .sr => -1
  | .sgn, .sr2 => -1
  | .std, .e => 2
  | .std, .r => -1
  | .std, .r2 => -1
  | .std, .s => 0
  | .std, .sr => 0
  | .std, .sr2 => 0

def s3Dim : S3Irrep → Int
  | .triv => 1
  | .sgn => 1
  | .std => 2

theorem s3Chi_central (i : S3Irrep) (u q : S3) :
    s3Chi i (conj s3Group u q) = s3Chi i q := by
  cases i <;> cases u <;> cases q <;> rfl

/-- Exact character orthogonality on `S_3`: `∑_{g ∈ S_3} χ_i(g) χ_j(g) = 6 δ_{ij}`. -/
theorem s3_character_orthogonality (i j : S3Irrep) :
    sumS3 (fun g => s3Chi i g * s3Chi j g) = if i = j then 6 else 0 := by
  cases i <;> cases j <;> decide

/-- Exact Lemma 2.1 (orbital character product) on non-abelian `S_3`:
`d_i · ∑_{x ∈ S_3} χ_i(x a x⁻¹ b) = 6 · χ_i(a) · χ_i(b)`. -/
theorem s3_orbital_character_product (i : S3Irrep) (a b : S3) :
    s3Dim i * sumS3 (fun x => s3Chi i (s3Mul (s3Mul (s3Mul x a) (s3Inv x)) b))
      = 6 * s3Chi i a * s3Chi i b := by
  cases i <;> cases a <;> cases b <;> decide

/-- Exact Schur character convolution on `S_3`:
`d_i · ∑_{u ∈ S_3} χ_i(A u) χ_j(u⁻¹ B) = 6 δ_{ij} χ_i(A B)`. -/
theorem s3_schur_character_convolution (i j : S3Irrep) (A B : S3) :
    s3Dim i * sumS3 (fun u => s3Chi i (s3Mul A u) * s3Chi j (s3Mul (s3Inv u) B))
      = if i = j then 6 * s3Chi i (s3Mul A B) else 0 := by
  cases i <;> cases j <;> cases A <;> cases B <;> decide

/-- Exact integer-scaled central heat-kernel semigroup on `S_3` at integer area `a`:
corresponds to rational multipliers `μ_triv = 1, μ_sgn = 1/2, μ_std = 1/3` scaled by `6^a`,
i.e. `K_a(u) = 6^a χ_triv(u) + 3^a χ_sgn(u) + 2 · 2^a χ_std(u)`. -/
def s3Kernel (a : Nat) (u : S3) : Int :=
  (6 : Int) ^ a * s3Chi .triv u
  + (3 : Int) ^ a * s3Chi .sgn u
  + 2 * (2 : Int) ^ a * s3Chi .std u

theorem s3Kernel_central (a : Nat) (u q : S3) :
    s3Kernel a (conj s3Group u q) = s3Kernel a q := by
  unfold s3Kernel
  rw [s3Chi_central, s3Chi_central, s3Chi_central]

theorem sumS3_add (f g : S3 → Int) :
    sumS3 (fun u => f u + g u) = sumS3 f + sumS3 g := by
  unfold sumS3
  dsimp only
  omega

theorem sumS3_const_mul (c : Int) (f : S3 → Int) :
    sumS3 (fun u => c * f u) = c * sumS3 f := by
  unfold sumS3
  dsimp only
  simp only [Int.mul_add]

theorem sumS3_const (c : Int) : sumS3 (fun _ => c) = 6 * c := by
  unfold sumS3
  dsimp only
  omega

theorem s3Mul_assoc (a b c : S3) : s3Mul (s3Mul a b) c = s3Mul a (s3Mul b c) :=
  s3Group.mul_assoc a b c

/-- Haar left-translation invariance of `sumS3`. -/
theorem sumS3_shift_left (a : S3) (f : S3 → Int) :
    sumS3 (fun u => f (s3Mul a u)) = sumS3 f := by
  cases a
  · rfl
  all_goals (unfold sumS3; dsimp only [s3Mul]; omega)

/-- Haar right-translation invariance of `sumS3`. -/
theorem sumS3_shift_right (b : S3) (f : S3 → Int) :
    sumS3 (fun u => f (s3Mul u b)) = sumS3 f := by
  cases b
  · rfl
  all_goals (unfold sumS3; dsimp only [s3Mul]; omega)

/-- Exact universal-area Migdal heat-kernel convolution on non-abelian `S_3`:
for ALL integer areas `a, b : Nat` and ALL `A, B : S_3`,
`∑_{u ∈ S_3} K_a(A u) K_b(u⁻¹ B) = 6 · K_{a+b}(A B)`. -/
theorem s3_migdal_convolution_universal (a b : Nat) (A B : S3) :
    sumS3 (fun u => s3Kernel a (s3Mul A u) * s3Kernel b (s3Mul (s3Inv u) B))
      = 6 * s3Kernel (a + b) (s3Mul A B) := by
  have h00 := s3_schur_character_convolution .triv .triv A B
  have h01 := s3_schur_character_convolution .triv .sgn A B
  have h02 := s3_schur_character_convolution .triv .std A B
  have h10 := s3_schur_character_convolution .sgn .triv A B
  have h11 := s3_schur_character_convolution .sgn .sgn A B
  have h12 := s3_schur_character_convolution .sgn .std A B
  have h20 := s3_schur_character_convolution .std .triv A B
  have h21 := s3_schur_character_convolution .std .sgn A B
  have h22 := s3_schur_character_convolution .std .std A B
  simp only [s3Dim, Int.one_mul, ↓reduceIte] at h00 h11
  simp only [s3Dim, Int.one_mul, reduceCtorEq, ↓reduceIte] at h01 h02 h10 h12 h20 h21
  simp only [s3Dim, ↓reduceIte] at h22
  have h20' : sumS3 (fun u => s3Chi .std (s3Mul A u) * s3Chi .triv (s3Mul (s3Inv u) B)) = 0 := by omega
  have h21' : sumS3 (fun u => s3Chi .std (s3Mul A u) * s3Chi .sgn (s3Mul (s3Inv u) B)) = 0 := by omega
  have h22' : sumS3 (fun u => s3Chi .std (s3Mul A u) * s3Chi .std (s3Mul (s3Inv u) B)) = 3 * s3Chi .std (s3Mul A B) := by omega
  let c0a : Int := (6 : Int) ^ a
  let c1a : Int := (3 : Int) ^ a
  let c2a : Int := 2 * (2 : Int) ^ a
  let c0b : Int := (6 : Int) ^ b
  let c1b : Int := (3 : Int) ^ b
  let c2b : Int := 2 * (2 : Int) ^ b
  have hexpand :
      sumS3 (fun u => s3Kernel a (s3Mul A u) * s3Kernel b (s3Mul (s3Inv u) B))
      = c0a * c0b * sumS3 (fun u => s3Chi .triv (s3Mul A u) * s3Chi .triv (s3Mul (s3Inv u) B))
      + c0a * c1b * sumS3 (fun u => s3Chi .triv (s3Mul A u) * s3Chi .sgn (s3Mul (s3Inv u) B))
      + c0a * c2b * sumS3 (fun u => s3Chi .triv (s3Mul A u) * s3Chi .std (s3Mul (s3Inv u) B))
      + c1a * c0b * sumS3 (fun u => s3Chi .sgn (s3Mul A u) * s3Chi .triv (s3Mul (s3Inv u) B))
      + c1a * c1b * sumS3 (fun u => s3Chi .sgn (s3Mul A u) * s3Chi .sgn (s3Mul (s3Inv u) B))
      + c1a * c2b * sumS3 (fun u => s3Chi .sgn (s3Mul A u) * s3Chi .std (s3Mul (s3Inv u) B))
      + c2a * c0b * sumS3 (fun u => s3Chi .std (s3Mul A u) * s3Chi .triv (s3Mul (s3Inv u) B))
      + c2a * c1b * sumS3 (fun u => s3Chi .std (s3Mul A u) * s3Chi .sgn (s3Mul (s3Inv u) B))
      + c2a * c2b * sumS3 (fun u => s3Chi .std (s3Mul A u) * s3Chi .std (s3Mul (s3Inv u) B)) := by
    unfold s3Kernel sumS3
    dsimp only [c0a, c1a, c2a, c0b, c1b, c2b]
    simp only [Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm]
    omega
  rw [hexpand, h00, h01, h02, h10, h11, h12, h20', h21', h22']
  unfold s3Kernel
  dsimp only [c0a, c1a, c2a, c0b, c1b, c2b]
  have hp6 : (6 : Int) ^ (a + b) = (6 : Int) ^ a * (6 : Int) ^ b := Int.pow_add 6 a b
  have hp3 : (3 : Int) ^ (a + b) = (3 : Int) ^ a * (3 : Int) ^ b := Int.pow_add 3 a b
  have hp2 : (2 : Int) ^ (a + b) = (2 : Int) ^ a * (2 : Int) ^ b := Int.pow_add 2 a b
  rw [hp6, hp3, hp2]
  have h12 : (2 : Int) * (2 : Int) ^ a * (2 * (2 : Int) ^ b) * (3 * s3Chi .std (s3Mul A B))
      = 6 * (2 * ((2 : Int) ^ a * (2 : Int) ^ b) * s3Chi .std (s3Mul A B)) := by
    have hmul : (2 : Int) * (2 : Int) ^ a * (2 * (2 : Int) ^ b) * (3 * s3Chi .std (s3Mul A B))
        = (2 * 2 * 3) * ((2 : Int) ^ a * (2 : Int) ^ b * s3Chi .std (s3Mul A B)) := by
      simp only [Int.mul_assoc, Int.mul_left_comm]
    have hmul2 : 6 * (2 * ((2 : Int) ^ a * (2 : Int) ^ b) * s3Chi .std (s3Mul A B))
        = (6 * 2) * ((2 : Int) ^ a * (2 : Int) ^ b * s3Chi .std (s3Mul A B)) := by
      simp only [Int.mul_assoc, Int.mul_left_comm]
    rw [hmul, hmul2]
    rfl
  rw [h12]
  simp only [Int.mul_zero, Int.add_zero, Int.mul_add, Int.mul_assoc, Int.mul_left_comm]

/-- Exact scaled class transfer kernel on `S_3` at total area `t`:
`Z_t^{S_3}(g, h) = 6^t χ_triv(g) χ_triv(h) + 3^t χ_sgn(g) χ_sgn(h) + 2^t χ_std(g) χ_std(h)`
(note the exact cancellation of the dimension factor `d_std = 2`!). -/
def s3ClassTransfer (t : Nat) (g h : S3) : Int :=
  (6 : Int) ^ t * s3Chi .triv g * s3Chi .triv h
  + (3 : Int) ^ t * s3Chi .sgn g * s3Chi .sgn h
  + (2 : Int) ^ t * s3Chi .std g * s3Chi .std h

/-- Exact Theorem 3.9 (boundary gauge projection) on non-abelian `S_3` for ALL `t : Nat`
and ALL `g, h : S_3`: `∑_{x ∈ S_3} K_t(g x h⁻¹ x⁻¹) = 6 · Z_t^{S_3}(g, h)`. -/
theorem s3_boundary_gauge_projection_universal (t : Nat) (g h : S3) :
    sumS3 (fun x => s3Kernel t (annularWord s3Group g h x))
      = 6 * s3ClassTransfer t g h := by
  have hcyc : ∀ (i : S3Irrep) (x : S3),
      s3Chi i (annularWord s3Group g h x)
      = s3Chi i (s3Mul (s3Mul (s3Mul x (s3Inv h)) (s3Inv x)) g) := by
    intro i x
    cases i <;> cases g <;> cases h <;> cases x <;> rfl
  have hinv : ∀ (i : S3Irrep), s3Chi i (s3Inv h) = s3Chi i h := by
    intro i; cases i <;> cases h <;> rfl
  have ho0 := s3_orbital_character_product .triv (s3Inv h) g
  have ho1 := s3_orbital_character_product .sgn (s3Inv h) g
  have ho2 := s3_orbital_character_product .std (s3Inv h) g
  simp only [s3Dim, Int.one_mul, hinv] at ho0 ho1
  simp only [s3Dim, hinv] at ho2
  unfold s3Kernel s3ClassTransfer
  rw [sumS3_add, sumS3_add, sumS3_const_mul, sumS3_const_mul, sumS3_const_mul]
  have hs0 : sumS3 (fun x => s3Chi .triv (annularWord s3Group g h x))
      = 6 * s3Chi .triv h * s3Chi .triv g := by
    have hfun : (fun x => s3Chi .triv (annularWord s3Group g h x))
        = (fun x => s3Chi .triv (s3Mul (s3Mul (s3Mul x (s3Inv h)) (s3Inv x)) g)) :=
      funext (hcyc .triv)
    rw [hfun]; exact ho0
  have hs1 : sumS3 (fun x => s3Chi .sgn (annularWord s3Group g h x))
      = 6 * s3Chi .sgn h * s3Chi .sgn g := by
    have hfun : (fun x => s3Chi .sgn (annularWord s3Group g h x))
        = (fun x => s3Chi .sgn (s3Mul (s3Mul (s3Mul x (s3Inv h)) (s3Inv x)) g)) :=
      funext (hcyc .sgn)
    rw [hfun]; exact ho1
  have hs2 : 2 * sumS3 (fun x => s3Chi .std (annularWord s3Group g h x))
      = 6 * s3Chi .std h * s3Chi .std g := by
    have hfun : (fun x => s3Chi .std (annularWord s3Group g h x))
        = (fun x => s3Chi .std (s3Mul (s3Mul (s3Mul x (s3Inv h)) (s3Inv x)) g)) :=
      funext (hcyc .std)
    rw [hfun]; exact ho2
  rw [hs0, hs1]
  have hterm2 : 2 * (2 : Int) ^ t * sumS3 (fun x => s3Chi .std (annularWord s3Group g h x))
      = (2 : Int) ^ t * (2 * sumS3 (fun x => s3Chi .std (annularWord s3Group g h x))) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  rw [hterm2, hs2]
  simp only [Int.mul_add, Int.mul_assoc, Int.mul_left_comm]
  rw [Int.mul_comm (s3Chi .triv h) (s3Chi .triv g),
      Int.mul_comm (s3Chi .sgn h) (s3Chi .sgn g),
      Int.mul_comm (s3Chi .std h) (s3Chi .std g)]

/-- Direct raw multi-edge annular cellulation sum on non-abelian `S_3` with:
- subdivided boundary `∂₁A = (a1p, a1p⁻¹ g)` (shifted basepoint `w1 ≠ v1`),
- subdivided boundary `∂₂A = (b1p, b1p⁻¹ h)` (shifted basepoint `w2 ≠ v2`),
- length-2 radial cut path `α = (e1, e2)` (`x_α = e1 · e2`),
- 2 faces of arbitrary integer areas `(a1, a2)` separated by an internal chord `u_int`
  inside the cut disk `D` (face 1 word `(a1p⁻¹ g a1p) · (e1 e2) · u_int`,
  face 2 word `u_int⁻¹ · (b1p⁻¹ h⁻¹ b1p) · (e1 e2)⁻¹`).
Summing over all 5 free group edges `(a1p, b1p, e1, e2, u_int) ∈ S_3^5` gives the
exact unnormalized annular partition function. -/
def s3RawAnnulusTwoFaceCut2 (a1 a2 : Nat) (g h : S3) : Int :=
  sumS3 fun a1p =>
  sumS3 fun b1p =>
  sumS3 fun e1 =>
  sumS3 fun e2 =>
  sumS3 fun u_int =>
    s3Kernel a1 (s3Mul (s3Mul (conj s3Group a1p g) (s3Mul e1 e2)) u_int)
    * s3Kernel a2 (s3Mul (s3Mul (s3Inv u_int) (conj s3Group b1p (s3Inv h))) (s3Inv (s3Mul e1 e2)))

/-- Exact end-to-end finite annular theorem on non-abelian `S_3` for ALL areas
`a1, a2 : Nat` and ALL boundary holonomies `g, h : S_3`:
the raw 5-edge annular sum equals `6^4` times the Lemma 3.7 disintegrated
orbital integral and `6^5` times the Theorem 3.9 class-function transfer kernel
(normalizing by `|S_3|^5 = 6^5` yields exact equality `Z_Γ(g, h) = Z_{a1+a2}(g, h)`). -/
theorem s3_raw_annulus_eq_orbital_and_transfer (a1 a2 : Nat) (g h : S3) :
    s3RawAnnulusTwoFaceCut2 a1 a2 g h
      = 6 ^ 4 * sumS3 (fun y => s3Kernel (a1 + a2) (annularWord s3Group g h y))
    ∧ s3RawAnnulusTwoFaceCut2 a1 a2 g h
      = 6 ^ 5 * s3ClassTransfer (a1 + a2) g h := by
  have hstep : s3RawAnnulusTwoFaceCut2 a1 a2 g h
      = 6 ^ 4 * sumS3 (fun y => s3Kernel (a1 + a2) (annularWord s3Group g h y)) := by
    unfold s3RawAnnulusTwoFaceCut2
    -- Step 1: Collapse internal disk chord `u_int` pointwise via Migdal convolution (Lemma 3.6)
    have h1 : ∀ a1p b1p e1 e2 : S3,
        sumS3 (fun u_int =>
          s3Kernel a1 (s3Mul (s3Mul (conj s3Group a1p g) (s3Mul e1 e2)) u_int)
          * s3Kernel a2 (s3Mul (s3Mul (s3Inv u_int) (conj s3Group b1p (s3Inv h))) (s3Inv (s3Mul e1 e2))))
        = 6 * s3Kernel (a1 + a2)
            (annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h) (s3Mul e1 e2)) := by
      intro a1p b1p e1 e2
      have hreassoc : (fun u_int =>
          s3Kernel a1 (s3Mul (s3Mul (conj s3Group a1p g) (s3Mul e1 e2)) u_int)
          * s3Kernel a2 (s3Mul (s3Mul (s3Inv u_int) (conj s3Group b1p (s3Inv h))) (s3Inv (s3Mul e1 e2))))
        = (fun u_int =>
          s3Kernel a1 (s3Mul (s3Mul (conj s3Group a1p g) (s3Mul e1 e2)) u_int)
          * s3Kernel a2 (s3Mul (s3Inv u_int) (s3Mul (conj s3Group b1p (s3Inv h)) (s3Inv (s3Mul e1 e2))))) := by
        funext u_int
        rw [s3Mul_assoc (s3Inv u_int)]
      rw [hreassoc]
      rw [s3_migdal_convolution_universal a1 a2
        (s3Mul (conj s3Group a1p g) (s3Mul e1 e2))
        (s3Mul (conj s3Group b1p (s3Inv h)) (s3Inv (s3Mul e1 e2)))]
      have hword : s3Mul (s3Mul (conj s3Group a1p g) (s3Mul e1 e2))
          (s3Mul (conj s3Group b1p (s3Inv h)) (s3Inv (s3Mul e1 e2)))
          = annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h) (s3Mul e1 e2) := by
        unfold annularWord
        have hcinv : s3Inv (conj s3Group b1p h) = conj s3Group b1p (s3Inv h) :=
          conj_inv s3Group b1p h
        change s3Mul (s3Mul (conj s3Group a1p g) (s3Mul e1 e2))
            (s3Mul (conj s3Group b1p (s3Inv h)) (s3Inv (s3Mul e1 e2)))
          = s3Mul (s3Mul (s3Mul (conj s3Group a1p g) (s3Mul e1 e2))
              (s3Inv (conj s3Group b1p h))) (s3Inv (s3Mul e1 e2))
        rw [hcinv]
        simp only [s3Mul_assoc]
      rw [hword]
    simp only [h1]
    -- Step 2: Shift cut-path edge `e2 ↦ e1⁻¹ x` (left Haar invariance) and integrate `e1`
    have h2 : ∀ a1p b1p e1 : S3,
        sumS3 (fun e2 => 6 * s3Kernel (a1 + a2)
          (annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h) (s3Mul e1 e2)))
        = 6 * sumS3 (fun x => s3Kernel (a1 + a2)
            (annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h) x)) := by
      intro a1p b1p e1
      rw [sumS3_const_mul]
      rw [sumS3_shift_left e1 (fun x => s3Kernel (a1 + a2)
            (annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h) x))]
    simp only [h2]
    -- Step 3: Shift `x = a1p⁻¹ y b1p` (bi-invariance) and eliminate prefixes via Lemma 3.7 + centrality
    have h3 : ∀ a1p b1p : S3,
        sumS3 (fun x => s3Kernel (a1 + a2)
          (annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h) x))
        = sumS3 (fun y => s3Kernel (a1 + a2) (annularWord s3Group g h y)) := by
      intro a1p b1p
      rw [← sumS3_shift_right b1p (fun z => s3Kernel (a1 + a2)
            (annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h) z))]
      rw [← sumS3_shift_left (s3Inv a1p) (fun z => s3Kernel (a1 + a2)
            (annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h) (s3Mul z b1p)))]
      have hred : (fun y => s3Kernel (a1 + a2)
            (annularWord s3Group (conj s3Group a1p g) (conj s3Group b1p h)
              (s3Mul (s3Mul (s3Inv a1p) y) b1p)))
          = (fun y => s3Kernel (a1 + a2) (annularWord s3Group g h y)) := by
        funext y
        exact lemma37_central_prefix_reduction s3Group
          (s3Kernel (a1 + a2)) (s3Kernel_central (a1 + a2)) g h a1p b1p y
      rw [hred]
    simp only [h3]
    -- Step 4: Integrate constant outer sums over `e1`, `b1p`, `a1p` (`6 * 6 * 6 * 6 = 6^4`)
    simp only [sumS3_const]
    have hpow : (6 : Int) ^ 4 = 6 * (6 * (6 * 6)) := by decide
    rw [hpow]
    simp only [Int.mul_assoc]
  constructor
  · exact hstep
  · rw [hstep, s3_boundary_gauge_projection_universal]
    have hpow5 : (6 : Int) ^ 5 = (6 : Int) ^ 4 * 6 := by decide
    rw [hpow5, Int.mul_assoc]

/-- Strictly regular PL annular cellulation on `S_3` with ZERO pinched vertices
(satisfying Definition 3.1(b) strictly on the annulus `A` itself):
4 vertices `{v1, w1} ⊂ ∂₁A`, `{v2, w2} ⊂ ∂₂A`;
2 outer edges `(b1, b1⁻¹ g)`, 2 inner edges `(c1, c1⁻¹ h)`, and 2 distinct radial
spokes `r1 : v1 → v2`, `r2 : w1 → w2`, bounding 2 quadrilateral faces of areas
`(a1, a2)`, each with 4 distinct boundary vertices and 4 distinct edges:
- Face 1: `b1 · r2 · c1⁻¹ · r1⁻¹`
- Face 2: `(b1⁻¹ g) · r1 · (h⁻¹ c1) · r2⁻¹`. -/
def s3RegularQuadAnnulus (a1 a2 : Nat) (g h : S3) : Int :=
  sumS3 fun b1 =>
  sumS3 fun c1 =>
  sumS3 fun q1 =>
  sumS3 fun q2 =>
    s3Kernel a1 (s3Mul (s3Mul (s3Mul b1 q2) (s3Inv c1)) (s3Inv q1))
    * s3Kernel a2 (s3Mul (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1)) (s3Inv q2))

/-- Exact end-to-end theorem for the strictly regular 2-quadrilateral annulus
on non-abelian `S_3` for ALL `(a1, a2) : Nat × Nat` and ALL `(g, h) : S3 × S3`:
normalizing by `|S_3|^4 = 6^4` yields exact equality with Lemma 3.7 and Theorem 3.9. -/
theorem s3_regular_quad_annulus_eq_orbital_and_transfer (a1 a2 : Nat) (g h : S3) :
    s3RegularQuadAnnulus a1 a2 g h
      = 6 ^ 3 * sumS3 (fun y => s3Kernel (a1 + a2) (annularWord s3Group g h y))
    ∧ s3RegularQuadAnnulus a1 a2 g h
      = 6 ^ 4 * s3ClassTransfer (a1 + a2) g h := by
  have hcyc1 : ∀ b1 c1 q1 q2 : S3,
      s3Kernel a1 (s3Mul (s3Mul (s3Mul b1 q2) (s3Inv c1)) (s3Inv q1))
      = s3Kernel a1 (s3Mul (s3Mul (s3Mul (s3Inv c1) (s3Inv q1)) b1) q2) := by
    intro b1 c1 q1 q2
    have hc := s3Kernel_central a1 (s3Mul b1 q2) (s3Mul (s3Mul (s3Mul b1 q2) (s3Inv c1)) (s3Inv q1))
    have heq : conj s3Group (s3Mul b1 q2) (s3Mul (s3Mul (s3Mul b1 q2) (s3Inv c1)) (s3Inv q1))
        = s3Mul (s3Mul (s3Mul (s3Inv c1) (s3Inv q1)) b1) q2 := by
      unfold conj
      change s3Mul (s3Mul (s3Inv (s3Mul b1 q2)) (s3Mul (s3Mul (s3Mul b1 q2) (s3Inv c1)) (s3Inv q1))) (s3Mul b1 q2)
          = s3Mul (s3Mul (s3Mul (s3Inv c1) (s3Inv q1)) b1) q2
      have him : s3Inv (s3Mul b1 q2) = s3Mul (s3Inv q2) (s3Inv b1) := group_inv_mul s3Group b1 q2
      have hli : ∀ x : S3, s3Mul (s3Inv x) x = .e := s3Group.mul_left_inv
      have hom : ∀ x : S3, s3Mul .e x = x := s3Group.one_mul
      rw [him]
      simp only [s3Mul_assoc]
      rw [← s3Mul_assoc (s3Inv b1) b1, hli, hom]
      rw [← s3Mul_assoc (s3Inv q2) q2, hli, hom]
    rw [← hc, heq]
  have hcyc2 : ∀ b1 c1 q1 q2 : S3,
      s3Kernel a2 (s3Mul (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1)) (s3Inv q2))
      = s3Kernel a2 (s3Mul (s3Inv q2) (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1))) := by
    intro b1 c1 q1 q2
    let X := s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1)
    have hc := s3Kernel_central a2 (s3Inv q2) (s3Mul (s3Inv q2) X)
    have heq : conj s3Group (s3Inv q2) (s3Mul (s3Inv q2) X) = s3Mul X (s3Inv q2) := by
      unfold conj
      change s3Mul (s3Mul (s3Inv (s3Inv q2)) (s3Mul (s3Inv q2) X)) (s3Inv q2) = s3Mul X (s3Inv q2)
      have hii : s3Inv (s3Inv q2) = q2 := group_inv_inv s3Group q2
      have hri : s3Mul q2 (s3Inv q2) = .e := s3Group.mul_right_inv q2
      have hom : s3Mul .e X = X := s3Group.one_mul X
      rw [hii, ← s3Mul_assoc q2 (s3Inv q2) X, hri, hom]
    rw [← heq, hc]
  have hstep : s3RegularQuadAnnulus a1 a2 g h
      = 6 ^ 3 * sumS3 (fun y => s3Kernel (a1 + a2) (annularWord s3Group g h y)) := by
    unfold s3RegularQuadAnnulus
    have hinner : ∀ b1 c1 q1 : S3,
        sumS3 (fun q2 =>
          s3Kernel a1 (s3Mul (s3Mul (s3Mul b1 q2) (s3Inv c1)) (s3Inv q1))
          * s3Kernel a2 (s3Mul (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1)) (s3Inv q2)))
        = 6 * s3Kernel (a1 + a2) (annularWord s3Group g h q1) := by
      intro b1 c1 q1
      have hfun : (fun q2 =>
          s3Kernel a1 (s3Mul (s3Mul (s3Mul b1 q2) (s3Inv c1)) (s3Inv q1))
          * s3Kernel a2 (s3Mul (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1)) (s3Inv q2)))
        = (fun q2 =>
          s3Kernel a1 (s3Mul (s3Mul (s3Mul (s3Inv c1) (s3Inv q1)) b1) q2)
          * s3Kernel a2 (s3Mul (s3Inv q2) (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1)))) := by
        funext q2
        rw [hcyc1, hcyc2]
      rw [hfun]
      rw [s3_migdal_convolution_universal a1 a2
        (s3Mul (s3Mul (s3Inv c1) (s3Inv q1)) b1)
        (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1))]
      have hconj : s3Mul (s3Mul (s3Mul (s3Inv c1) (s3Inv q1)) b1)
            (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1))
          = conj s3Group (s3Mul q1 c1) (annularWord s3Group g h q1) := by
        unfold conj annularWord
        change s3Mul (s3Mul (s3Mul (s3Inv c1) (s3Inv q1)) b1)
            (s3Mul (s3Mul (s3Mul (s3Inv b1) g) q1) (s3Mul (s3Inv h) c1))
          = s3Mul (s3Mul (s3Inv (s3Mul q1 c1)) (s3Mul (s3Mul (s3Mul g q1) (s3Inv h)) (s3Inv q1))) (s3Mul q1 c1)
        have him : s3Inv (s3Mul q1 c1) = s3Mul (s3Inv c1) (s3Inv q1) := group_inv_mul s3Group q1 c1
        have hri : ∀ x : S3, s3Mul x (s3Inv x) = .e := s3Group.mul_right_inv
        have hli : ∀ x : S3, s3Mul (s3Inv x) x = .e := s3Group.mul_left_inv
        have hom : ∀ x : S3, s3Mul .e x = x := s3Group.one_mul
        rw [him]
        simp only [s3Mul_assoc]
        rw [← s3Mul_assoc b1 (s3Inv b1), hri, hom]
        rw [← s3Mul_assoc (s3Inv q1) q1, hli, hom]
      rw [hconj, s3Kernel_central]
    simp only [hinner, sumS3_const_mul, sumS3_const]
    have hpow3 : (6 : Int) ^ 3 = 6 * (6 * 6) := by decide
    rw [hpow3]
    simp only [Int.mul_assoc]
  constructor
  · exact hstep
  · rw [hstep, s3_boundary_gauge_projection_universal]
    have hpow4 : (6 : Int) ^ 4 = (6 : Int) ^ 3 * 6 := by decide
    rw [hpow4, Int.mul_assoc]

end YangMillsClassGapCore
