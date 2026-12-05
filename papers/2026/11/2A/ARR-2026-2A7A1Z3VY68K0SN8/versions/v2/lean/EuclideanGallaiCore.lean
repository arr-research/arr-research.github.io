/-
  ARR-2026-2A7A1Z3VY68K0SN8 v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Arbitrary-Dimension Euclidean Similarity Scaling & Translation Invariance,
  2D Rotation-Scaling Exact Distance Law, Subspace Congruence Equivalence,
  and Monochromatic-vs-Rainbow Colouring Dichotomy.
-/

namespace EuclideanGallaiCore

/-! ## Section 1: Arbitrary-Dimension Squared Euclidean Distance & Similarity Laws -/

def sumFin : {d : Nat} → (Fin d → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

theorem sumFin_mul_left {d : Nat} (c : Int) (f : Fin d → Int) :
    sumFin (fun i => c * f i) = c * sumFin f := by
  induction d with
  | zero => unfold sumFin; exact (Int.mul_zero c).symm
  | succ d ih => unfold sumFin; rw [ih (fun i => f i.castSucc), Int.mul_add]

def distSq {d : Nat} (x y : Fin d → Int) : Int :=
  sumFin (fun i => (x i - y i) * (x i - y i))

/-- Theorem 1 (Universal Arbitrary-Dimension Homothety / Similarity Squared-Distance Law):
    For EVERY dimension d in Nat, scaling factor lam : Int, translation t : Fin d -> Int,
    and points x, y : Fin d -> Int, the similarity map T(z) = lam * z + t satisfies:
      distSq (T x) (T y) = (lam * lam) * distSq x y! -/
theorem similarity_distSq_scale {d : Nat} (lam : Int) (t x y : Fin d → Int) :
    distSq (fun i => lam * x i + t i) (fun i => lam * y i + t i) =
      (lam * lam) * distSq x y := by
  unfold distSq
  rw [← sumFin_mul_left]
  congr 1; funext i
  have hsub : (lam * x i + t i) - (lam * y i + t i) = lam * (x i - y i) := by
    rw [Int.mul_sub]; omega
  rw [hsub]
  calc (lam * (x i - y i)) * (lam * (x i - y i))
      = lam * ((x i - y i) * (lam * (x i - y i))) := Int.mul_assoc _ _ _
    _ = lam * ((lam * (x i - y i)) * (x i - y i)) := by rw [Int.mul_comm (x i - y i) (lam * (x i - y i))]
    _ = lam * (lam * ((x i - y i) * (x i - y i))) := by rw [Int.mul_assoc]
    _ = (lam * lam) * ((x i - y i) * (x i - y i)) := (Int.mul_assoc _ _ _).symm

/-- Theorem 2 (Universal 2D Orthogonal Rotation-Scaling Similarity Law):
    For ALL a, b, tx, ty, x1, y1, x2, y2 : Int, the 2D oriented similarity
      S(x, y) = (a*x - b*y + tx, b*x + a*y + ty)
    multiplies every pairwise squared Euclidean distance by (a^2 + b^2) identically! -/
theorem rot2_scale_distSq (a b tx ty x1 y1 x2 y2 : Int) :
    let u1 := a * x1 - b * y1 + tx
    let v1 := b * x1 + a * y1 + ty
    let u2 := a * x2 - b * y2 + tx
    let v2 := b * x2 + a * y2 + ty
    (u1 - u2) * (u1 - u2) + (v1 - v2) * (v1 - v2) =
      (a * a + b * b) * ((x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2)) := by
  dsimp only
  let dx := x1 - x2
  let dy := y1 - y2
  have hdu : (a * x1 - b * y1 + tx) - (a * x2 - b * y2 + tx) = a * dx - b * dy := by
    dsimp only [dx, dy]; rw [Int.mul_sub, Int.mul_sub]; omega
  have hdv : (b * x1 + a * y1 + ty) - (b * x2 + a * y2 + ty) = b * dx + a * dy := by
    dsimp only [dx, dy]; rw [Int.mul_sub, Int.mul_sub]; omega
  rw [hdu, hdv]
  have sq_sub : ∀ p q : Int, (p - q) * (p - q) = p * p - 2 * (p * q) + q * q := by
    intro p q
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm q p]; omega
  have sq_add : ∀ p q : Int, (p + q) * (p + q) = p * p + 2 * (p * q) + q * q := by
    intro p q
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm q p]; omega
  have e1 := sq_sub (a * dx) (b * dy)
  have e2 := sq_add (b * dx) (a * dy)
  have hcross : (a * dx) * (b * dy) = (b * dx) * (a * dy) := by
    calc (a * dx) * (b * dy)
        = a * (dx * (b * dy)) := Int.mul_assoc _ _ _
      _ = a * (b * (dx * dy)) := by rw [← Int.mul_assoc dx b dy, Int.mul_comm dx b, Int.mul_assoc]
      _ = (a * b) * (dx * dy) := (Int.mul_assoc _ _ _).symm
      _ = (b * a) * (dx * dy) := by rw [Int.mul_comm a b]
      _ = b * (a * (dx * dy)) := Int.mul_assoc _ _ _
      _ = b * (dx * (a * dy)) := by rw [← Int.mul_assoc a dx dy, Int.mul_comm a dx, Int.mul_assoc]
      _ = (b * dx) * (a * dy) := (Int.mul_assoc _ _ _).symm
  have sq : ∀ p q : Int, (p * q) * (p * q) = (p * p) * (q * q) := by
    intro p q
    calc (p * q) * (p * q)
        = p * (q * (p * q)) := Int.mul_assoc _ _ _
      _ = p * (p * (q * q)) := by rw [← Int.mul_assoc q p q, Int.mul_comm q p, Int.mul_assoc]
      _ = (p * p) * (q * q) := (Int.mul_assoc _ _ _).symm
  rw [e1, e2, hcross, sq a dx, sq b dy, sq b dx, sq a dy]
  have hR : (a * a + b * b) * (dx * dx + dy * dy) =
      (a * a) * (dx * dx) + (a * a) * (dy * dy) + (b * b) * (dx * dx) + (b * b) * (dy * dy) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  rw [hR]; omega

/-! ## Section 2: Subspace Congruence Equivalence & Canonical Colouring Dichotomy -/

/-- Theorem 3 (Universal Additive Subspace Congruence Equivalence Relation):
    For any additive subgroup predicate H : (Fin d -> Int) -> Prop (containing 0, closed
    under negation and addition), the relation x ~ y :<-> (x - y) in H is an equivalence relation! -/
theorem subspace_congruence_equiv {d : Nat} (H : (Fin d → Int) → Prop)
    (h0 : H (fun _ => 0))
    (hneg : ∀ v, H v → H (fun i => -v i))
    (hadd : ∀ u v, H u → H v → H (fun i => u i + v i)) :
    let rel := fun (x y : Fin d → Int) => H (fun i => x i - y i)
    (∀ x, rel x x) ∧
    (∀ x y, rel x y → rel y x) ∧
    (∀ x y z, rel x y → rel y z → rel x z) := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · intro x
    have : (fun i => x i - x i) = (fun _ => (0 : Int)) := by funext i; omega
    rw [this]; exact h0
  · intro x y hxy
    have : (fun i => y i - x i) = (fun i => -(x i - y i)) := by funext i; omega
    rw [this]; exact hneg _ hxy
  · intro x y z hxy hyz
    have : (fun i => x i - z i) = (fun i => (x i - y i) + (y i - z i)) := by funext i; omega
    rw [this]; exact hadd _ _ hxy hyz

/-- Theorem 4 (Universal Monochromatic-vs-Rainbow Colouring Dichotomy):
    For ANY finite configuration type I and ANY colouring col : I -> C,
    either all elements share a single colour (monochromatic) OR there exist two
    distinctly coloured elements (non-monochromatic); moreover, if col is injective,
    every pair of distinct elements is rainbow (col i != col j)! -/
theorem colouring_monochromatic_or_bichromatic {I C : Type} (col : I → C) :
    ((∀ i j : I, col i = col j) ∨ (∃ i j : I, col i ≠ col j)) ∧
    ((∀ i j : I, col i = col j → i = j) → ∀ i j : I, i ≠ j → col i ≠ col j) := by
  constructor
  · by_cases h : ∀ i j : I, col i = col j
    · exact Or.inl h
    · right
      apply Classical.byContradiction
      intro hno
      apply h
      intro i j
      apply Classical.byContradiction
      intro hne
      exact hno ⟨i, j, hne⟩
  · intro hinj i j hij heq
    exact hij (hinj i j heq)

end EuclideanGallaiCore
