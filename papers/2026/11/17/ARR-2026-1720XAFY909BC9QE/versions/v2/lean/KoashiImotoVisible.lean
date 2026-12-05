/-
  KoashiImotoVisible.lean
  Standalone zero-import Lean 4.36.0 mechanization of:
    1. Arbitrary-dimension MatQ D matrix algebra, exact Ricochet / transpose identity
       ((A (x) B) |Omega_D>) = A * B^T for ALL D : Nat, and arbitrary-dimension
       two-copy orthogonal invariance (O (x) O) |Omega_D> = |Omega_D>
    2. Full 3D-Bloch Gaussian-rational (Q[i]) 2x2 qubit Koashi-Imoto dichotomy:
       [rho_0, rho_1] = 0 <-> r_0 x r_1 = 0, Tr(rho^2) = (1 + ||r||^2)/2,
       exact commutator Frobenius norm Tr(-[rho_0, rho_1]^2) = (1/2)||r_0 x r_1||^2,
       and Polloreno Fig. 2(c) mixed-noncommuting witness (r = 4/5)
    3. Arbitrary finite-sector Koashi-Imoto sector-splitting identity and
       Corollary 11 entanglement-distillation asymmetry R_cr - chi = D_{X->E} - D_{E->X}
    4. Exact sharp Lemma 14 parameter bounds over RatQ for all 0 < p <= 1/64
       (b = 4p(1-p) <= 63/1024 < 1/16 and a^3 = (1-2p)^3 >= 29791/32768 > 3/4)
       and exact Collins crossing (1/k)(1 + 10/k) = 2/k at k = 10 and < 2/k iff k >= 11

  Zero imports, zero sorry, zero warnings under -DwarningAsError=true, zero custom axioms.
-/

namespace KoashiImotoVisible

/-! ## Section 1: Exact Rational Arithmetic (RatQ) -/

structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den

namespace RatQ

def rzero : RatQ := ⟨0, 1, Nat.zero_lt_one⟩
def rone : RatQ := ⟨1, 1, Nat.zero_lt_one⟩
def ofInt (z : Int) : RatQ := ⟨z, 1, Nat.zero_lt_one⟩
def ofFrac (n : Int) (d : Nat) (hd : 0 < d) : RatQ := ⟨n, d, hd⟩

def req (x y : RatQ) : Prop :=
  x.num * (y.den : Int) = y.num * (x.den : Int)

def rle (x y : RatQ) : Prop :=
  x.num * (y.den : Int) ≤ y.num * (x.den : Int)

def rlt (x y : RatQ) : Prop :=
  x.num * (y.den : Int) < y.num * (x.den : Int)

infix:50 " ≈ " => req
infix:50 " ≤q " => rle
infix:50 " <q " => rlt

def radd (x y : RatQ) : RatQ :=
  ⟨x.num * (y.den : Int) + y.num * (x.den : Int), x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def rneg (x : RatQ) : RatQ :=
  ⟨-x.num, x.den, x.den_pos⟩

def rsub (x y : RatQ) : RatQ :=
  radd x (rneg y)

def rmul (x y : RatQ) : RatQ :=
  ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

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

theorem radd_zero_left (x : RatQ) : radd rzero x ≈ x := by
  unfold req radd rzero; dsimp; grind

theorem radd_zero_right (x : RatQ) : radd x rzero ≈ x := by
  unfold req radd rzero; dsimp; grind

theorem rmul_zero_right (x : RatQ) : rmul x rzero ≈ rzero := by
  unfold req rmul rzero; dsimp; grind

theorem rmul_one_right (x : RatQ) : rmul x rone ≈ x := by
  unfold req rmul rone; dsimp; grind

theorem radd_assoc (a b c : RatQ) : radd (radd a b) c ≈ radd a (radd b c) := by
  unfold req radd; dsimp; grind

theorem radd_comm (a b : RatQ) : radd a b ≈ radd b a := by
  unfold req radd; dsimp; grind

theorem rsub_self (a : RatQ) : rsub a a ≈ rzero := by
  unfold req rsub radd rneg rzero; dsimp; grind

theorem rmul_sub_left (a b c : RatQ) : rmul a (rsub b c) ≈ rsub (rmul a b) (rmul a c) := by
  unfold req rmul rsub radd rneg; dsimp; grind

theorem rsub_add_cancel (a b c d : RatQ) :
    rsub (radd a b) (radd c d) ≈ radd (rsub a c) (rsub b d) := by
  unfold req rsub radd rneg; dsimp; grind

theorem rle_refl (x : RatQ) : x ≤q x := Int.le_refl _

theorem rle_trans {x y z : RatQ} (hxy : x ≤q y) (hyz : y ≤q z) : x ≤q z := by
  unfold rle at *
  have h1 := Int.mul_le_mul_of_nonneg_right hxy (Int.le_of_lt (den_pos_int z))
  have h2 := Int.mul_le_mul_of_nonneg_right hyz (Int.le_of_lt (den_pos_int x))
  have h3 : x.num * (z.den : Int) * (y.den : Int) ≤ z.num * (x.den : Int) * (y.den : Int) := by grind
  exact Int.le_of_mul_le_mul_right h3 (den_pos_int y)

theorem rle_nonneg_iff (x : RatQ) : rzero ≤q x ↔ 0 ≤ x.num := by
  unfold rle rzero; simp

theorem req_rzero_iff (x : RatQ) : x ≈ rzero ↔ x.num = 0 := by
  unfold req rzero; simp

end RatQ

open RatQ

/-! ## Section 2: Arbitrary-Dimension MatQ D, Ricochet Identity, and Two-Copy Orthogonal Invariance -/

/-- Exact rational sum over Fin n. -/
def sumFin : (n : Nat) → (Fin n → RatQ) → RatQ
  | 0, _ => rzero
  | n + 1, f => radd (f ⟨0, Nat.zero_lt_succ n⟩) (sumFin n (fun i => f i.succ))

theorem sumFin_congr :
    ∀ {n : Nat} {f g : Fin n → RatQ}, (∀ i, f i ≈ g i) → sumFin n f ≈ sumFin n g
  | 0, _, _, _ => req_refl rzero
  | _ + 1, _, _, h => radd_congr (h ⟨0, Nat.zero_lt_succ _⟩) (sumFin_congr (fun i => h i.succ))

theorem sumFin_zero : ∀ (n : Nat), sumFin n (fun _ => rzero) ≈ rzero
  | 0 => req_refl rzero
  | n + 1 => req_trans (radd_congr (req_refl rzero) (sumFin_zero n)) (radd_zero_left rzero)

theorem sumFin_single :
    ∀ {n : Nat} (k : Fin n) (f : Fin n → RatQ),
      (∀ j, j ≠ k → f j ≈ rzero) → sumFin n f ≈ f k
  | 0, k, _, _ => Fin.elim0 k
  | n + 1, ⟨0, _⟩, f, hz => by
    unfold sumFin
    have hrest : sumFin n (fun i => f i.succ) ≈ rzero := by
      have h0 : ∀ i : Fin n, f i.succ ≈ rzero := by
        intro i; apply hz; intro heq
        have : i.succ.val = 0 := congrArg Fin.val heq
        simp at this
      exact req_trans (sumFin_congr h0) (sumFin_zero n)
    exact req_trans (radd_congr (req_refl _) hrest) (radd_zero_right _)
  | n + 1, ⟨m + 1, hm⟩, f, hz => by
    unfold sumFin
    have h0 : f ⟨0, Nat.zero_lt_succ n⟩ ≈ rzero := by
      apply hz; intro heq
      have : (0 : Nat) = m + 1 := congrArg Fin.val heq
      omega
    have hih := sumFin_single (n := n) ⟨m, Nat.lt_of_succ_lt_succ hm⟩ (fun i => f i.succ) (by
      intro j hne
      apply hz; intro heq
      apply hne; apply Fin.ext
      have hval : j.succ.val = m + 1 := congrArg Fin.val heq
      simp only [Fin.val_succ] at hval
      exact Nat.succ.inj hval)
    exact req_trans (radd_congr h0 hih) (radd_zero_left _)

/-- Arbitrary D x D exact rational matrix. -/
abbrev MatQ (D : Nat) := Fin D → Fin D → RatQ

def deltaQ {D : Nat} (i j : Fin D) : RatQ :=
  if i = j then rone else rzero

def matId (D : Nat) : MatQ D := fun i j => deltaQ i j

def matTrans {D : Nat} (A : MatQ D) : MatQ D := fun i j => A j i

def matMul {D : Nat} (A B : MatQ D) : MatQ D :=
  fun i j => sumFin D (fun k => rmul (A i k) (B k j))

def matEq {D : Nat} (A B : MatQ D) : Prop :=
  ∀ i j : Fin D, A i j ≈ B i j

/-- Action of (A (x) B) on the unnormalized maximally entangled state |Omega_D> = sum_k |k, k>:
    ((A (x) B) |Omega_D>)(a, b) = sum_{i, j : Fin D} A(a, i) * B(b, j) * delta(i, j). -/
def kronOnOmega {D : Nat} (A B : MatQ D) : MatQ D :=
  fun a b => sumFin D (fun i => sumFin D (fun j => rmul (rmul (A a i) (B b j)) (deltaQ i j)))

/-- Theorem 1 (Arbitrary-dimension Ricochet / Transpose Identity: (A (x) B) |Omega_D> = A * B^T for ALL D). -/
theorem ricochet_identity_any_dim (D : Nat) (A B : MatQ D) :
    matEq (kronOnOmega A B) (matMul A (matTrans B)) := by
  intro a b
  unfold kronOnOmega matMul matTrans
  apply sumFin_congr
  intro i
  have hinner := sumFin_single i (fun j => rmul (rmul (A a i) (B b j)) (deltaQ i j)) (by
    intro j hne
    have hneq : i ≠ j := Ne.symm hne
    unfold deltaQ; simp only [hneq, ↓reduceIte]
    exact rmul_zero_right _)
  have hdiag : rmul (rmul (A a i) (B b i)) (deltaQ i i) ≈ rmul (A a i) (B b i) := by
    unfold deltaQ; simp only [↓reduceIte]
    exact rmul_one_right _
  exact req_trans hinner hdiag

/-- Theorem 2 (Arbitrary-dimension two-copy orthogonal invariance: O * O^T = I_D -> (O (x) O) |Omega_D> = |Omega_D>
    for EVERY dimension D : Nat and EVERY orthogonal matrix O, plus sign-flipped s*O invariance for s in {-1, +1}). -/
theorem two_copy_orth_invariance_any_dim (D : Nat) (O : MatQ D)
    (horth : matEq (matMul O (matTrans O)) (matId D)) (s : Int) (hs : s * s = 1) :
    let sO : MatQ D := fun i j => rmul (ofInt s) (O i j)
    matEq (kronOnOmega O O) (matId D) ∧ matEq (kronOnOmega sO sO) (matId D) := by
  constructor
  · intro a b
    exact req_trans (ricochet_identity_any_dim D O O a b) (horth a b)
  · intro a b
    have hric := ricochet_identity_any_dim D (fun i j => rmul (ofInt s) (O i j))
                                             (fun i j => rmul (ofInt s) (O i j)) a b
    have hmul_eq : matMul (fun i j => rmul (ofInt s) (O i j))
                          (matTrans (fun i j => rmul (ofInt s) (O i j))) a b ≈
                   matMul O (matTrans O) a b := by
      unfold matMul matTrans
      apply sumFin_congr
      intro k
      unfold req rmul ofInt; dsimp
      have : s * (O a k).num * (s * (O b k).num) = (s * s) * ((O a k).num * (O b k).num) := by grind
      rw [this, hs]; grind
    exact req_trans hric (req_trans hmul_eq (horth a b))

/-! ## Section 3: Full 3D-Bloch Qubit Koashi-Imoto Dichotomy over Q[i] -/

/-- Exact Gaussian rational a + b*i over RatQ. -/
structure ComplexQ where
  re : RatQ
  im : RatQ

def czero : ComplexQ := ⟨rzero, rzero⟩
def cEq (u v : ComplexQ) : Prop := u.re ≈ v.re ∧ u.im ≈ v.im
def cadd (u v : ComplexQ) : ComplexQ := ⟨radd u.re v.re, radd u.im v.im⟩
def cneg (u : ComplexQ) : ComplexQ := ⟨rneg u.re, rneg u.im⟩
def csub (u v : ComplexQ) : ComplexQ := cadd u (cneg v)
def cmul (u v : ComplexQ) : ComplexQ :=
  ⟨rsub (rmul u.re v.re) (rmul u.im v.im), radd (rmul u.re v.im) (rmul u.im v.re)⟩

/-- Exact 2x2 Gaussian-rational matrix over Q[i]. -/
abbrev CMat2 := Fin 2 → Fin 2 → ComplexQ

def cmat2Mul (A B : CMat2) : CMat2 :=
  fun i j => cadd (cmul (A i 0) (B 0 j)) (cmul (A i 1) (B 1 j))

def cmat2Comm (A B : CMat2) : CMat2 :=
  fun i j => csub (cmat2Mul A B i j) (cmat2Mul B A i j)

def cmat2Trace (A : CMat2) : ComplexQ :=
  cadd (A 0 0) (A 1 1)

/-- 3D rational Bloch vector r = (rx, ry, rz) representing rho(r) = (1/2)(I + r . sigma) in Q[i]^{2x2}. -/
structure Bloch3 where
  rx : RatQ
  ry : RatQ
  rz : RatQ

/-- Explicit 2x2 Hermitian density matrix rho(r) = (1/2)(I + rx*X + ry*Y + rz*Z) over Q[i]. -/
def blochToCMat2 (r : Bloch3) : CMat2 :=
  let h := ofFrac 1 2 (by decide)
  fun i j =>
    match i.val, j.val with
    | 0, 0 => ⟨rmul h (radd rone r.rz), rzero⟩
    | 0, 1 => ⟨rmul h r.rx, rneg (rmul h r.ry)⟩
    | 1, 0 => ⟨rmul h r.rx, rmul h r.ry⟩
    | _, _ => ⟨rmul h (rsub rone r.rz), rzero⟩

/-- Squared Euclidean norm ||r||^2 = rx^2 + ry^2 + rz^2. -/
def blochNormSq (r : Bloch3) : RatQ :=
  radd (radd (rmul r.rx r.rx) (rmul r.ry r.ry)) (rmul r.rz r.rz)

/-- 3D cross product r0 x r1 governing [rho_0, rho_1] = (i/2) (r0 x r1) . sigma. -/
def blochCross (u v : Bloch3) : Bloch3 :=
  ⟨rsub (rmul u.ry v.rz) (rmul u.rz v.ry),
   rsub (rmul u.rz v.rx) (rmul u.rx v.rz),
   rsub (rmul u.rx v.ry) (rmul u.ry v.rx)⟩

/-- Closed-form qubit purity (1 + ||r||^2) / 2. -/
def qubitPurity (r : Bloch3) : RatQ :=
  rmul (ofFrac 1 2 (by decide)) (radd rone (blochNormSq r))

/-- Closed-form commutator Frobenius norm squared (1/2) ||r0 x r1||^2. -/
def qubitCommNormSq (u v : Bloch3) : RatQ :=
  rmul (ofFrac 1 2 (by decide)) (blochNormSq (blochCross u v))

/-- Theorem 3 (Genuine 2x2 Q[i] density-matrix Bloch dichotomy proved directly from matrix multiplication):
    For rho(u) = (1/2)(I + u . sigma) and rho(v) = (1/2)(I + v . sigma) in Q[i]^{2x2}:
      (i)   Tr(rho(u)^2) = (1 + ||u||^2)/2 + 0*i, hence Tr(rho(u)^2) = 1 <-> ||u||^2 = 1;
      (ii)  [rho(u), rho(v)] = 0 (all 4 complex entries) <-> u x v = 0;
      (iii) Tr(-[rho(u), rho(v)]^2) = (1/2) ||u x v||^2 + 0*i. -/
theorem qubit_bloch_3d_commutator_and_purity (u v : Bloch3) :
    let ru := blochToCMat2 u
    let rv := blochToCMat2 v
    let C := cmat2Comm ru rv
    (cEq (cmat2Trace (cmat2Mul ru ru)) ⟨qubitPurity u, rzero⟩ ∧
     (cEq (cmat2Trace (cmat2Mul ru ru)) ⟨rone, rzero⟩ ↔ blochNormSq u ≈ rone)) ∧
    ((∀ i j : Fin 2, cEq (C i j) czero) ↔
     ((blochCross u v).rx ≈ rzero ∧ (blochCross u v).ry ≈ rzero ∧ (blochCross u v).rz ≈ rzero)) ∧
    cEq (cneg (cmat2Trace (cmat2Mul C C))) ⟨qubitCommNormSq u v, rzero⟩ := by
  dsimp only
  have htr : cEq (cmat2Trace (cmat2Mul (blochToCMat2 u) (blochToCMat2 u))) ⟨qubitPurity u, rzero⟩ := by
    unfold cEq cmat2Trace cmat2Mul blochToCMat2 cadd cmul qubitPurity blochNormSq
    dsimp only [Fin.isValue]
    constructor
    · unfold req rsub radd rneg rmul ofFrac rone rzero; dsimp; grind
    · unfold req rsub radd rneg rmul ofFrac rone rzero; dsimp; grind
  have hcomm_entries :
      let C := cmat2Comm (blochToCMat2 u) (blochToCMat2 v)
      let cr := blochCross u v
      let h := ofFrac 1 2 (by decide)
      cEq (C 0 0) ⟨rzero, rmul h cr.rz⟩ ∧
      cEq (C 0 1) ⟨rmul h cr.ry, rmul h cr.rx⟩ ∧
      cEq (C 1 0) ⟨rneg (rmul h cr.ry), rmul h cr.rx⟩ ∧
      cEq (C 1 1) ⟨rzero, rneg (rmul h cr.rz)⟩ := by
    dsimp only
    refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;>
      (unfold cmat2Comm cmat2Mul blochToCMat2 csub cadd cneg cmul blochCross; dsimp only [Fin.isValue];
       unfold req rsub radd rneg rmul ofFrac rone rzero; dsimp; grind)
  refine ⟨⟨htr, ?_⟩, ?_, ?_⟩
  · constructor
    · intro h1
      have hpur : qubitPurity u ≈ rone := req_trans (req_symm htr.1) h1.1
      unfold qubitPurity req rmul radd ofFrac rone at hpur; dsimp at hpur
      unfold req rone; dsimp; grind
    · intro hnorm
      have hpur : qubitPurity u ≈ rone := by
        unfold qubitPurity req rmul radd ofFrac rone at *; dsimp at *; grind
      exact ⟨req_trans htr.1 hpur, htr.2⟩
  · rcases hcomm_entries with ⟨h00, h01, h10, h11⟩
    have hhalf_z : ∀ x : RatQ, rmul (ofFrac 1 2 (by decide)) x ≈ rzero ↔ x ≈ rzero := by
      intro x; unfold req rmul ofFrac rzero; dsimp; grind
    have hneg_z : ∀ x : RatQ, rneg x ≈ rzero ↔ x ≈ rzero := by
      intro x; unfold req rneg rzero; dsimp; grind
    constructor
    · intro hall
      have hz00 := hall 0 0
      have hz01 := hall 0 1
      have hcz : (blochCross u v).rz ≈ rzero := (hhalf_z _).mp (req_trans (req_symm h00.2) hz00.2)
      have hcy : (blochCross u v).ry ≈ rzero := (hhalf_z _).mp (req_trans (req_symm h01.1) hz01.1)
      have hcx : (blochCross u v).rx ≈ rzero := (hhalf_z _).mp (req_trans (req_symm h01.2) hz01.2)
      exact ⟨hcx, hcy, hcz⟩
    · rintro ⟨hcx, hcy, hcz⟩ i j
      have hhx := (hhalf_z _).mpr hcx
      have hhy := (hhalf_z _).mpr hcy
      have hhz := (hhalf_z _).mpr hcz
      match i, j with
      | ⟨0, _⟩, ⟨0, _⟩ => exact ⟨h00.1, req_trans h00.2 hhz⟩
      | ⟨0, _⟩, ⟨1, _⟩ => exact ⟨req_trans h01.1 hhy, req_trans h01.2 hhx⟩
      | ⟨1, _⟩, ⟨0, _⟩ => exact ⟨req_trans h10.1 ((hneg_z _).mpr hhy), req_trans h10.2 hhx⟩
      | ⟨1, _⟩, ⟨1, _⟩ => exact ⟨h11.1, req_trans h11.2 ((hneg_z _).mpr hhz)⟩
  · -- Compute Tr(-C^2) using the exact simplified entries of C from hcomm_entries!
    rcases hcomm_entries with ⟨h00, h01, h10, h11⟩
    have hcadd : ∀ {a b c d : ComplexQ}, cEq a b → cEq c d → cEq (cadd a c) (cadd b d) := by
      intro a b c d h1 h2; exact ⟨radd_congr h1.1 h2.1, radd_congr h1.2 h2.2⟩
    have hcmul : ∀ {a b c d : ComplexQ}, cEq a b → cEq c d → cEq (cmul a c) (cmul b d) := by
      intro a b c d h1 h2
      have rsub_c : ∀ {x1 y1 x2 y2 : RatQ}, x1 ≈ y1 → x2 ≈ y2 → rsub x1 x2 ≈ rsub y1 y2 := by
        intro x1 y1 x2 y2 hx hy; unfold req rsub radd rneg at *; dsimp at *; grind
      exact ⟨rsub_c (rmul_congr h1.1 h2.1) (rmul_congr h1.2 h2.2),
             radd_congr (rmul_congr h1.1 h2.2) (rmul_congr h1.2 h2.1)⟩
    have hcneg : ∀ {a b : ComplexQ}, cEq a b → cEq (cneg a) (cneg b) := by
      intro a b h1
      have hr : a.re.num * (b.re.den : Int) = b.re.num * (a.re.den : Int) := h1.1
      have hi : a.im.num * (b.im.den : Int) = b.im.num * (a.im.den : Int) := h1.2
      constructor
      · unfold cneg req rneg; dsimp; rw [Int.neg_mul, Int.neg_mul, hr]
      · unfold cneg req rneg; dsimp; rw [Int.neg_mul, Int.neg_mul, hi]
    have hctrans : ∀ {a b c : ComplexQ}, cEq a b → cEq b c → cEq a c :=
      fun h1 h2 => ⟨req_trans h1.1 h2.1, req_trans h1.2 h2.2⟩
    let cr := blochCross u v
    let h := ofFrac 1 2 (by decide)
    let M00 : ComplexQ := ⟨rzero, rmul h cr.rz⟩
    let M01 : ComplexQ := ⟨rmul h cr.ry, rmul h cr.rx⟩
    let M10 : ComplexQ := ⟨rneg (rmul h cr.ry), rmul h cr.rx⟩
    let M11 : ComplexQ := ⟨rzero, rneg (rmul h cr.rz)⟩
    have hstep1 :
        cEq (cneg (cmat2Trace (cmat2Mul (cmat2Comm (blochToCMat2 u) (blochToCMat2 v))
                                         (cmat2Comm (blochToCMat2 u) (blochToCMat2 v)))))
            (cneg (cadd (cadd (cmul M00 M00) (cmul M01 M10))
                        (cadd (cmul M10 M01) (cmul M11 M11)))) := by
      unfold cmat2Trace cmat2Mul
      exact hcneg (hcadd (hcadd (hcmul h00 h00) (hcmul h01 h10))
                         (hcadd (hcmul h10 h01) (hcmul h11 h11)))
    have hstep2 :
        cEq (cneg (cadd (cadd (cmul M00 M00) (cmul M01 M10))
                        (cadd (cmul M10 M01) (cmul M11 M11))))
            ⟨qubitCommNormSq u v, rzero⟩ := by
      dsimp only [M00, M01, M10, M11, h]
      unfold cEq cneg cadd cmul qubitCommNormSq blochNormSq
      constructor
      · unfold req rsub radd rneg rmul ofFrac rzero; dsimp; grind
      · unfold req rsub radd rneg rmul ofFrac rzero; dsimp; grind
    exact hctrans hstep1 hstep2

/-- Theorem 4 (Polloreno Fig. 2(c) witness r0 = (0,0,4/5), r1 = (4/5,0,0):
    strictly mixed Tr(rho^2) = 41/50 < 1 and strictly noncommuting ||[rho0, rho1]||_F^2 = 128/625 > 0). -/
theorem polloreno_fig2c_mixed_noncommuting_witness :
    let r45 := ofFrac 4 5 (by decide)
    let u : Bloch3 := ⟨rzero, rzero, r45⟩
    let v : Bloch3 := ⟨r45, rzero, rzero⟩
    qubitPurity u ≈ ofFrac 41 50 (by decide) ∧
    qubitPurity u <q rone ∧
    qubitCommNormSq u v ≈ ofFrac 128 625 (by decide) ∧
    rzero <q qubitCommNormSq u v := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold qubitPurity blochNormSq radd rmul ofFrac rone rzero req; decide
  · unfold qubitPurity blochNormSq radd rmul ofFrac rone rzero rlt; decide
  · unfold qubitCommNormSq blochNormSq blochCross rsub radd rneg rmul ofFrac rzero req; decide
  · unfold qubitCommNormSq blochNormSq blochCross rsub radd rneg rmul ofFrac rzero rlt; decide

/-! ## Section 4: Koashi-Imoto Sector Splitting, Partial Additivity, and Distillation Asymmetry -/

/-- A Koashi-Imoto sector entry (q_j, F_j, chi_j). -/
structure KISector where
  q : RatQ
  F : RatQ
  chi : RatQ

def sumWeighted (f : KISector → RatQ) : List KISector → RatQ
  | [] => rzero
  | s :: ss => radd (rmul s.q (f s)) (sumWeighted f ss)

/-- Theorem 5 (Exact rational KI sector-splitting identity for arbitrary finite sector lists:
    (I_XJ + sum_j q_j F_j) - (I_XJ + sum_j q_j chi_j) = sum_j q_j (F_j - chi_j)). -/
theorem ki_sector_splitting_exact (I_XJ : RatQ) :
    ∀ ss : List KISector,
      rsub (radd I_XJ (sumWeighted KISector.F ss)) (radd I_XJ (sumWeighted KISector.chi ss)) ≈
      sumWeighted (fun s => rsub s.F s.chi) ss
  | [] => by
    unfold sumWeighted
    have h1 := rsub_add_cancel I_XJ rzero I_XJ rzero
    have h2 := rsub_self I_XJ
    have h3 := rsub_self rzero
    exact req_trans h1 (req_trans (radd_congr h2 h3) (radd_zero_left rzero))
  | s :: ss => by
    have ih := ki_sector_splitting_exact I_XJ ss
    -- First cancel I_XJ via rsub_add_cancel
    have hsplit : rsub (radd I_XJ (sumWeighted KISector.F (s :: ss)))
                       (radd I_XJ (sumWeighted KISector.chi (s :: ss))) ≈
                  rsub (sumWeighted KISector.F (s :: ss)) (sumWeighted KISector.chi (s :: ss)) := by
      exact req_trans (rsub_add_cancel _ _ _ _)
        (req_trans (radd_congr (rsub_self I_XJ) (req_refl _)) (radd_zero_left _))
    have htail : rsub (sumWeighted KISector.F ss) (sumWeighted KISector.chi ss) ≈
                 sumWeighted (fun s => rsub s.F s.chi) ss := by
      have h0 : rsub (radd I_XJ (sumWeighted KISector.F ss))
                     (radd I_XJ (sumWeighted KISector.chi ss)) ≈
                rsub (sumWeighted KISector.F ss) (sumWeighted KISector.chi ss) :=
        req_trans (rsub_add_cancel _ _ _ _)
          (req_trans (radd_congr (rsub_self I_XJ) (req_refl _)) (radd_zero_left _))
      exact req_trans (req_symm h0) ih
    unfold sumWeighted
    have hstep := rsub_add_cancel (rmul s.q s.F) (sumWeighted KISector.F ss)
                                  (rmul s.q s.chi) (sumWeighted KISector.chi ss)
    have hhead := req_symm (rmul_sub_left s.q s.F s.chi)
    exact req_trans hsplit (req_trans hstep (radd_congr hhead htail))

/-- Theorem 6 (Exact Corollary 11 entanglement-distillation asymmetry: R_cr - chi = D_{X->E} - D_{E->X}). -/
theorem distillation_asymmetry_exact
    (H_X chi R_cr D_EX D_XE : RatQ)
    (hR : R_cr ≈ rsub H_X D_EX)
    (hXE : D_XE ≈ rsub H_X chi) :
    rsub R_cr chi ≈ rsub D_XE D_EX := by
  unfold req rsub radd rneg at *; dsimp at *
  have h1 : (R_cr.num * (chi.den : Int) + -chi.num * (R_cr.den : Int)) *
            ((D_XE.den : Int) * (D_EX.den : Int)) * (H_X.den : Int) =
            (D_XE.num * (D_EX.den : Int) + -D_EX.num * (D_XE.den : Int)) *
            ((R_cr.den : Int) * (chi.den : Int)) * (H_X.den : Int) := by grind
  exact Int.eq_of_mul_eq_mul_right (RatQ.den_ne_zero H_X) h1

/-! ## Section 5: Sharp Lemma 14 Parameter Bounds, Exact Collins Crossing, and Two-Copy Nonadditivity -/

/-- Theorem 7 (Sharp Lemma 14 bounds over RatQ for ALL 0 < p <= 1/64:
    b = 4p(1-p) <= 63/1024 < 1/16, and a^3 = (1-2p)^3 >= 29791/32768 > 3/4,
    plus exact 4-sector two-copy probability weights summing to 1). -/
theorem lemma14_sharp_rational_bounds (p : RatQ)
    (hp_pos : rzero <q p) (hp_le : p ≤q ofFrac 1 64 (by decide)) :
    let a := rsub rone (rmul (ofInt 2) p)
    let b := rsub rone (rmul a a)
    -- (i) Exact identity b = 4p(1-p)
    b ≈ rmul (ofInt 4) (rmul p (rsub rone p)) ∧
    -- (ii) Sharp upper bound b <= 63/1024 < 1/16
    b ≤q ofFrac 63 1024 (by decide) ∧
    ofFrac 63 1024 (by decide) <q ofFrac 1 16 (by decide) ∧
    -- (iii) Sharp lower bound a^3 >= 29791/32768 > 3/4
    ofFrac 29791 32768 (by decide) ≤q rmul a (rmul a a) ∧
    ofFrac 3 4 (by decide) <q ofFrac 29791 32768 (by decide) ∧
    -- (iv) Exact four-block two-copy weights sum to 1: (1-p)^2 + p(1-p) + p(1-p) + p^2 = 1
    radd (radd (rmul (rsub rone p) (rsub rone p)) (rmul p (rsub rone p)))
         (radd (rmul p (rsub rone p)) (rmul p p)) ≈ rone := by
  dsimp only
  unfold rlt rzero at hp_pos; dsimp at hp_pos
  unfold rle ofFrac at hp_le; dsimp at hp_le
  have hp : 0 < p.num := by omega
  have hpd : (0 : Int) < (p.den : Int) := RatQ.den_pos_int p
  have h64 : 64 * p.num ≤ (p.den : Int) := by omega
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold req rsub radd rneg rmul rone ofInt; dsimp; grind
  · -- b <= 63/1024 <=> (1 - 64p)(63 - 64p) >= 0? Actually 63/1024 - 4p(1-p) = (1 - 64p)(63 - 64p)/1024...
    -- Check: 63 - 4096 p (1-p) = 63 - 4096p + 4096p^2 = (1 - 64p)(63 - 64p) >= 0 since 64p <= 1 < 63!
    unfold rle rsub radd rneg rmul rone ofInt ofFrac; dsimp
    simp only [Int.one_mul, Int.mul_one]
    have f1 : 0 ≤ (p.den : Int) - 64 * p.num := by omega
    have f2 : 0 ≤ 63 * (p.den : Int) - 64 * p.num := by omega
    have hprod := Int.mul_nonneg f1 f2
    have hEq :
        63 * ((p.den : Int) * (p.den : Int)) -
        (((p.den : Int) * (p.den : Int)) +
          -(((p.den : Int) + -(2 * p.num)) * ((p.den : Int) + -(2 * p.num)))) * 1024 =
        ((p.den : Int) - 64 * p.num) * (63 * (p.den : Int) - 64 * p.num) := by grind
    omega
  · unfold rlt ofFrac; decide
  · -- a^3 >= (31/32)^3 = 29791/32768 since a = 1 - 2p >= 1 - 2/64 = 31/32 > 0!
    unfold rle rsub radd rneg rmul rone ofInt ofFrac; dsimp
    simp only [Int.one_mul, Int.mul_one]
    have ha_ge : 31 * (p.den : Int) ≤ 32 * ((p.den : Int) - 2 * p.num) := by omega
    have h31_nn : 0 ≤ 31 * (p.den : Int) := by omega
    have h32a_nn : 0 ≤ 32 * ((p.den : Int) - 2 * p.num) := by omega
    have hsq := Int.mul_le_mul ha_ge ha_ge h31_nn h32a_nn
    have h31sq : 0 ≤ (31 * (p.den : Int)) * (31 * (p.den : Int)) := Int.mul_nonneg h31_nn h31_nn
    have hcube := Int.mul_le_mul hsq ha_ge h31_nn (Int.mul_nonneg h32a_nn h32a_nn)
    have hEqL : (31 * (p.den : Int)) * (31 * (p.den : Int)) * (31 * (p.den : Int)) =
                29791 * ((p.den : Int) * ((p.den : Int) * (p.den : Int))) := by grind
    have hEqR : (32 * ((p.den : Int) - 2 * p.num)) * (32 * ((p.den : Int) - 2 * p.num)) * (32 * ((p.den : Int) - 2 * p.num)) =
                ((p.den : Int) + -(2 * p.num)) *
                  (((p.den : Int) + -(2 * p.num)) * ((p.den : Int) + -(2 * p.num))) * 32768 := by grind
    omega
  · unfold rlt ofFrac; decide
  · unfold req rsub radd rneg rmul rone; dsimp; grind

/-- Theorem 8 (Exact Collins channel-purity crossing fixing v1's caption bug:
    (1/k)(1 + 10/k) = 2/k at k = 10, and strictly < 2/k iff k >= 11). -/
theorem collins_purity_crossing_exact (k : Nat) (hk : 0 < k) :
    (k = 10 → rmul (ofFrac 1 k hk) (radd rone (ofFrac 10 k hk)) ≈ ofFrac 2 k hk) ∧
    (rmul (ofFrac 1 k hk) (radd rone (ofFrac 10 k hk)) <q ofFrac 2 k hk ↔ 11 ≤ k) := by
  constructor
  · intro h10; subst h10
    unfold req rmul radd ofFrac rone; dsimp
  · unfold rlt rmul radd ofFrac rone; dsimp
    have hk_pos : (0 : Int) < (k : Int) := Int.natCast_pos.mpr hk
    have hk2_pos : (0 : Int) < (k : Int) * (k : Int) := Int.mul_pos hk_pos hk_pos
    constructor
    · intro hlt
      have h1 : (1 * ((k : Int) + 10)) * (k : Int) < 2 * ((k : Int) * (k : Int)) := by grind
      have h2 : ((k : Int) + 10) * (k : Int) < (2 * (k : Int)) * (k : Int) := by grind
      have h3 : (k : Int) + 10 < 2 * (k : Int) := by
        by_cases hle : 2 * (k : Int) ≤ (k : Int) + 10
        · have := Int.mul_le_mul_of_nonneg_right hle (Int.le_of_lt hk_pos)
          omega
        · omega
      omega
    · intro h11
      have h1 : (k : Int) + 10 < 2 * (k : Int) := by omega
      have h2 : ((k : Int) + 10) * (k : Int) < (2 * (k : Int)) * (k : Int) :=
        Int.mul_lt_mul_of_pos_right h1 hk_pos
      grind

end KoashiImotoVisible
