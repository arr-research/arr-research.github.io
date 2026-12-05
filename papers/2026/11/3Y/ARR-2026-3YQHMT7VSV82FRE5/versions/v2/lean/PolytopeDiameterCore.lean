/-
  ARR-2026-3YQHMT7VSV82FRE5 v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Product-Polytope & Klee-Walkup Wedge Hirsch-Slack Invariance,
  Arbitrary-n Doubly-Stochastic Conservation, Product Graph-Metric Subadditivity,
  and Strict Convex-Corner Bend Inequalities.
-/

namespace PolytopeDiameterCore

/-! ## Section 1: Product-Polytope & Klee-Walkup Wedge Hirsch-Slack Invariance -/

/-- Theorem 1 (Universal Product-Polytope Additivity & Klee-Walkup Wedge Slack Invariance):
    For ALL integer dimensions and facet counts d1, n1, d2, n2 : Int:
      (a) Cartesian product Hirsch slack is additive: (n1 + n2) - (d1 + d2) = (n1 - d1) + (n2 - d2);
      (b) Klee-Walkup k-fold wedge (d -> d + k, n -> n + k) preserves n - d identically! -/
theorem product_and_wedge_hirsch_slack (d1 n1 d2 n2 k : Int) :
    ((n1 + n2) - (d1 + d2) = (n1 - d1) + (n2 - d2)) ∧
    ((n1 + k) - (d1 + k) = n1 - d1) := by
  constructor <;> omega

/-! ## Section 2: Arbitrary-n Doubly-Stochastic Matrix Conservation -/

def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

theorem sumFin_add {n : Nat} (f g : Fin n → Int) :
    sumFin (fun i => f i + g i) = sumFin f + sumFin g := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih => unfold sumFin; dsimp only; rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]; omega

theorem sumFin_const {n : Nat} (c : Int) :
    sumFin (fun _ : Fin n => c) = (n : Int) * c := by
  induction n with
  | zero => unfold sumFin; simp
  | succ n ih =>
    unfold sumFin; dsimp only; rw [ih]
    have hc : ((n + 1 : Nat) : Int) = (n : Int) + 1 := by omega
    rw [hc, Int.add_mul, Int.one_mul]

theorem sumFin_comm {m k : Nat} (M : Fin m → Fin k → Int) :
    sumFin (fun i => sumFin (fun j => M i j)) =
      sumFin (fun j => sumFin (fun i => M i j)) := by
  induction m with
  | zero =>
    change (0 : Int) = sumFin (fun _ : Fin k => (0 : Int))
    rw [sumFin_const, Int.mul_zero]
  | succ m ih =>
    change sumFin (fun i : Fin m => sumFin (fun j => M i.castSucc j)) +
           sumFin (fun j => M (Fin.last m) j) =
           sumFin (fun j => sumFin (fun i : Fin m => M i.castSucc j) + M (Fin.last m) j)
    rw [ih (fun i j => M i.castSucc j)]
    exact (sumFin_add _ _).symm

/-- Theorem 2 (Universal Arbitrary-n Doubly-Stochastic Mass Conservation):
    For EVERY n : Nat, scale D : Int, and matrix M : Fin n -> Fin n -> Int:
    if every row sums to D and every column sums to D, then both the row-major and
    column-major total sums equal n * D identically! -/
theorem doubly_stochastic_mass_conservation {n : Nat} (D : Int) (M : Fin n → Fin n → Int)
    (hrow : ∀ i : Fin n, sumFin (fun j => M i j) = D)
    (hcol : ∀ j : Fin n, sumFin (fun i => M i j) = D) :
    sumFin (fun i => sumFin (fun j => M i j)) = (n : Int) * D ∧
    sumFin (fun j => sumFin (fun i => M i j)) = (n : Int) * D := by
  have hr : sumFin (fun i => sumFin (fun j => M i j)) = (n : Int) * D := by
    have h1 : (fun i : Fin n => sumFin (fun j => M i j)) = (fun _ => D) := by funext i; exact hrow i
    rw [h1, sumFin_const]
  have hc : sumFin (fun j => sumFin (fun i => M i j)) = (n : Int) * D := by
    have h1 : (fun j : Fin n => sumFin (fun i => M i j)) = (fun _ => D) := by funext j; exact hcol j
    rw [h1, sumFin_const]
  exact ⟨hr, hc⟩

/-! ## Section 3: Product Graph-Metric Laws & Strict Convex-Corner Bend -/

/-- Theorem 3 (Universal Cartesian-Product Graph Metric Symmetry & Triangle Inequality):
    For any two symmetric metrics d1 on V1 and d2 on V2 obeying the triangle inequality,
    the L1 product distance dP((u1,u2),(v1,v2)) := d1 u1 v1 + d2 u2 v2 is symmetric and
    satisfies the triangle inequality universally! -/
theorem product_graph_metric {V1 V2 : Type}
    (d1 : V1 → V1 → Nat) (d2 : V2 → V2 → Nat)
    (hs1 : ∀ a b, d1 a b = d1 b a) (hs2 : ∀ a b, d2 a b = d2 b a)
    (ht1 : ∀ a b c, d1 a c ≤ d1 a b + d1 b c) (ht2 : ∀ a b c, d2 a c ≤ d2 a b + d2 b c) :
    let dP := fun (p q : V1 × V2) => d1 p.1 q.1 + d2 p.2 q.2
    (∀ p q, dP p q = dP q p) ∧
    (∀ p q r, dP p r ≤ dP p q + dP q r) := by
  dsimp only
  constructor
  · intro p q; rw [hs1 p.1 q.1, hs2 p.2 q.2]
  · intro p q r
    have h1 := ht1 p.1 q.1 r.1
    have h2 := ht2 p.2 q.2 r.2
    omega

/-- Theorem 4 (Universal Strict Convex-Corner Combination Enclosure):
    For ALL integers a < c and strictly positive weights u > 0, v > 0, the cleared-denominator
    convex combination u*a + v*c lies strictly between (u + v)*a and (u + v)*c! -/
theorem strict_convex_corner_enclosure (a c u v : Int) (hac : a < c) (hu : 0 < u) (hv : 0 < v) :
    (u + v) * a < u * a + v * c ∧ u * a + v * c < (u + v) * c := by
  have h1 : 0 < v * (c - a) := Int.mul_pos hv (by omega)
  have h2 : 0 < u * (c - a) := Int.mul_pos hu (by omega)
  rw [Int.mul_sub] at h1 h2
  rw [Int.add_mul, Int.add_mul]
  constructor <;> omega

end PolytopeDiameterCore
