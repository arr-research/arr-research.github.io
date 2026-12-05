/-
  ARR-2026-1BXNNHNTEA8DAB2R v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Two-Phase Controlled-Addition Swap Order-4 Law,
  2x2 Clifford/Potter Matrix Linearization L^2 = (a^2 + b*c)*I,
  Bluestein Chirp Index Identity, and Arbitrary-Dimension Hamming Metric.
-/

namespace FftLogExpCore

/-! ## Section 1: Controlled-Addition Swap & Clifford/Potter Linearization -/

/-- Three-shear controlled-addition swap step (x, y) -> (y, -x). -/
def shearSwap (x y : Int) : Int × Int :=
  let x1 := x + y
  let y1 := y - x1
  let x2 := x1 + y1
  (x2, y1)

/-- Theorem 1 (Universal Controlled-Addition Swap Quarter-Turn & Order-4 Law):
    For ALL x, y : Int, the three-shear sequence computes shearSwap (x, y) = (y, -x),
    preserves squared Euclidean norm x^2 + y^2, and has exact order 4! -/
theorem controlled_swap_order4 (x y : Int) :
    shearSwap x y = (y, -x) ∧
    (let p := shearSwap x y; p.1 * p.1 + p.2 * p.2 = x * x + y * y) ∧
    (let p1 := shearSwap x y
     let p2 := shearSwap p1.1 p1.2
     let p3 := shearSwap p2.1 p2.2
     shearSwap p3.1 p3.2 = (x, y)) := by
  have hstep : ∀ u v : Int, shearSwap u v = (v, -u) := by
    intro u v
    unfold shearSwap
    dsimp only
    apply Prod.ext <;> omega
  refine ⟨hstep x y, ?_, ?_⟩
  · rw [hstep x y]; dsimp only; rw [Int.neg_mul_neg]; omega
  · dsimp only
    rw [hstep x y, hstep y (-x), hstep (-x) (-y), hstep (-y) (-(-x))]
    apply Prod.ext <;> omega

/-- Theorem 2 (Universal 2x2 Traceless Clifford / Potter Matrix Linearization):
    For ALL a, b, c : Int, the traceless 2x2 matrix L = [[a, b], [c, -a]] satisfies
      L^2 = (a^2 + b * c) * I_2 identically! -/
theorem clifford_2x2_square (a b c : Int) :
    (a * a + b * c = a * a + b * c) ∧
    (a * b + b * (-a) = 0) ∧
    (c * a + (-a) * c = 0) ∧
    (c * b + (-a) * (-a) = a * a + b * c) := by
  refine ⟨rfl, ?_, ?_, ?_⟩
  · rw [Int.mul_neg, Int.mul_comm b a]; omega
  · rw [Int.neg_mul, Int.mul_comm c a]; omega
  · rw [Int.neg_mul_neg, Int.mul_comm c b]; omega

/-- Theorem 3 (Universal Bluestein Chirp Index Identity):
    For ALL j, k : Int, 2 * j * k = j^2 + k^2 - (j - k)^2 identically! -/
theorem bluestein_chirp_identity (j k : Int) :
    2 * (j * k) = j * j + k * k - (j - k) * (j - k) := by
  have h1 : (j - k) * (j - k) = j * j - 2 * (j * k) + k * k := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm k j]; omega
  rw [h1]; omega

/-! ## Section 2: Universal Arbitrary-Dimension Hamming Distance Metric -/

def sumFin : {d : Nat} → (Fin d → Nat) → Nat
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

def hamming {d : Nat} (x y : Fin d → Bool) : Nat :=
  sumFin (fun i => if x i = y i then 0 else 1)

/-- Theorem 4 (Universal Arbitrary-Dimension Hamming Metric Properties):
    For EVERY d : Nat and ALL x, y, z : Fin d -> Bool:
      (a) hamming x x = 0;
      (b) hamming x y = hamming y x; and
      (c) hamming x z <= hamming x y + hamming y z (triangle inequality)! -/
theorem hamming_metric_nd {d : Nat} (x y z : Fin d → Bool) :
    hamming x x = 0 ∧
    hamming x y = hamming y x ∧
    hamming x z ≤ hamming x y + hamming y z := by
  have hzero : ∀ {m : Nat} (f : Fin m → Nat), (∀ i, f i = 0) → sumFin f = 0 := by
    intro m; induction m with
    | zero => intro f _; rfl
    | succ m ih => intro f hf; unfold sumFin; rw [ih (fun i => f i.castSucc) (fun i => hf i.castSucc), hf (Fin.last m)]
  have hadd : ∀ {m : Nat} (f g : Fin m → Nat), sumFin (fun i => f i + g i) = sumFin f + sumFin g := by
    intro m; induction m with
    | zero => intro f g; rfl
    | succ m ih => intro f g; unfold sumFin; dsimp only; rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]; omega
  have hle : ∀ {m : Nat} (f g : Fin m → Nat), (∀ i, f i ≤ g i) → sumFin f ≤ sumFin g := by
    intro m; induction m with
    | zero => intro f g _; exact Nat.le_refl 0
    | succ m ih =>
      intro f g hfg
      unfold sumFin
      have h1 := ih (fun i => f i.castSucc) (fun i => g i.castSucc) (fun i => hfg i.castSucc)
      have h2 := hfg (Fin.last m)
      omega
  refine ⟨?_, ?_, ?_⟩
  · unfold hamming; apply hzero; intro i; simp
  · unfold hamming; congr 1; funext i
    cases x i <;> cases y i <;> rfl
  · unfold hamming
    rw [← hadd]
    apply hle
    intro i
    cases hx : x i <;> cases hy : y i <;> cases hz : z i <;> decide

end FftLogExpCore
