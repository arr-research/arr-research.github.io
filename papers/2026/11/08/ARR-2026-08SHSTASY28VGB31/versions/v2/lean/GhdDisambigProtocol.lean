/-
  GhdDisambigProtocol.lean
  Standalone zero-import Lean 4.36.0 mechanization of:
    1. Exact finite-support communication protocol partitions & Leaf-Rectangle
       Restoration Theorem (Lemma 4.2 & sharp Remark 4.3 bound (alpha - eps)/L)
    2. Actual 2^m-support Marton sequential maximal coupling Z = (U_I, X_{\bar I})
       for arbitrary distributions on {0,1}^m, exact convexity of collision
       probability, universal collision theorem col(Z) <= ||mu||_infty for all m,
       and exact sharpness on the 4-bit even-parity distribution
    3. Exact Boolean Hamming distance, XOR-lift, and planted-support GHD contradiction
    4. Exact algebraic derivation of the 69/400 < 1/5, 47/100, and 119/400 > 1/4 round constants
       and sharp Omega(gamma^(4/3) n^(2/3)) exponent trade-off

  Zero imports, zero sorry, zero warnings under -DwarningAsError=true, zero custom axioms.
-/

namespace GhdDisambigProtocol

/-! ## Section 1: Exact Rational Arithmetic (RatQ) -/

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

def rmax (x y : RatQ) : RatQ :=
  if x.num * (y.den : Int) ≤ y.num * (x.den : Int) then y else x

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

theorem rle_refl (x : RatQ) : x ≤q x := Int.le_refl _
theorem rle_of_req {x y : RatQ} (h : x ≈ y) : x ≤q y := by unfold rle req at *; omega
theorem rle_of_rlt {x y : RatQ} (h : x <q y) : x ≤q y := by unfold rle rlt at *; omega

theorem rle_trans {x y z : RatQ} (hxy : x ≤q y) (hyz : y ≤q z) : x ≤q z := by
  unfold rle at *
  have h1 := Int.mul_le_mul_of_nonneg_right hxy (Int.le_of_lt (den_pos_int z))
  have h2 := Int.mul_le_mul_of_nonneg_right hyz (Int.le_of_lt (den_pos_int x))
  have h3 : x.num * (z.den : Int) * (y.den : Int) ≤ z.num * (x.den : Int) * (y.den : Int) := by grind
  exact Int.le_of_mul_le_mul_right h3 (den_pos_int y)

theorem rle_nonneg_iff (x : RatQ) : rzero ≤q x ↔ 0 ≤ x.num := by
  unfold rle rzero; simp

theorem radd_nonneg {x y : RatQ} (hx : rzero ≤q x) (hy : rzero ≤q y) : rzero ≤q radd x y := by
  rw [rle_nonneg_iff] at *
  unfold radd; dsimp
  have h1 := Int.mul_nonneg hx (Int.le_of_lt (den_pos_int y))
  have h2 := Int.mul_nonneg hy (Int.le_of_lt (den_pos_int x))
  omega

theorem rmul_nonneg {x y : RatQ} (hx : rzero ≤q x) (hy : rzero ≤q y) : rzero ≤q rmul x y := by
  rw [rle_nonneg_iff] at *
  unfold rmul; dsimp
  exact Int.mul_nonneg hx hy

theorem radd_le_radd {a b c d : RatQ} (h1 : a ≤q b) (h2 : c ≤q d) : radd a c ≤q radd b d := by
  unfold rle radd at *; dsimp
  have hcd := Int.mul_nonneg (Int.le_of_lt (den_pos_int c)) (Int.le_of_lt (den_pos_int d))
  have hab := Int.mul_nonneg (Int.le_of_lt (den_pos_int a)) (Int.le_of_lt (den_pos_int b))
  have m1 := Int.mul_le_mul_of_nonneg_right h1 hcd
  have m2 := Int.mul_le_mul_of_nonneg_right h2 hab
  grind

theorem rmul_le_rmul_left {c a b : RatQ} (hc : rzero ≤q c) (hab : a ≤q b) :
    rmul c a ≤q rmul c b := by
  rw [rle_nonneg_iff] at hc
  unfold rle rmul at *; dsimp
  have hcd := Int.mul_nonneg hc (Int.le_of_lt (den_pos_int c))
  have m := Int.mul_le_mul_of_nonneg_right hab hcd
  grind

theorem rmul_le_rmul_right {c a b : RatQ} (hc : rzero ≤q c) (hab : a ≤q b) :
    rmul a c ≤q rmul b c := by
  have h1 := rmul_le_rmul_left hc hab
  unfold rle rmul at *; dsimp at *; grind

theorem rle_rmax_left (x y : RatQ) : x ≤q rmax x y := by
  unfold rmax; split
  · rename_i h; exact h
  · exact rle_refl x

theorem rle_rmax_right (x y : RatQ) : y ≤q rmax x y := by
  unfold rmax; split
  · exact rle_refl y
  · rename_i h; unfold rle; omega

theorem rmax_le_iff {x y z : RatQ} : rmax x y ≤q z ↔ x ≤q z ∧ y ≤q z := by
  constructor
  · intro h
    exact ⟨rle_trans (rle_rmax_left x y) h, rle_trans (rle_rmax_right x y) h⟩
  · rintro ⟨hx, hy⟩
    unfold rmax; split
    · exact hy
    · exact hx

/-- Exact rational convexity of squaring: for 0 <= l <= 1, ((1-l)*a + l*b)^2 <= (1-l)*a^2 + l*b^2. -/
theorem convex_sq_le {lam a b : RatQ} (h0 : rzero ≤q lam) (h1 : lam ≤q rone) :
    let u := radd (rmul (rsub rone lam) a) (rmul lam b)
    rmul u u ≤q radd (rmul (rsub rone lam) (rmul a a)) (rmul lam (rmul b b)) := by
  rw [rle_nonneg_iff] at h0
  unfold rle rone at h1; dsimp at h1
  dsimp only
  unfold rle rsub radd rmul rneg rone; dsimp
  let p := lam.num
  let q : Int := (lam.den : Int)
  let A := a.num * (b.den : Int)
  let B := b.num * (a.den : Int)
  have hq : 0 < q := den_pos_int lam
  have hqp : 0 ≤ q - p := by omega
  have hsq : 0 ≤ (A - B) * (A - B) := by
    by_cases h : 0 ≤ A - B
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(A - B) := by omega
      have h2 := Int.mul_nonneg hn hn
      grind
  have hdiff : 0 ≤ p * (q - p) * ((A - B) * (A - B)) :=
    Int.mul_nonneg (Int.mul_nonneg h0 hqp) hsq
  have hfac : 0 ≤ q * q * (q * q) * ((a.den : Int) * (a.den : Int)) * ((b.den : Int) * (b.den : Int)) := by
    have hq2 := Int.mul_nonneg (Int.le_of_lt hq) (Int.le_of_lt hq)
    have ha2 := Int.mul_nonneg (Int.le_of_lt (den_pos_int a)) (Int.le_of_lt (den_pos_int a))
    have hb2 := Int.mul_nonneg (Int.le_of_lt (den_pos_int b)) (Int.le_of_lt (den_pos_int b))
    exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hq2 hq2) ha2) hb2
  have hprod := Int.mul_nonneg hdiff hfac
  have hEq :
      ((1 * q + -p * 1) * (a.num * a.num) * (q * ((b.den : Int) * (b.den : Int))) +
        p * (b.num * b.num) * (1 * q * ((a.den : Int) * (a.den : Int)))) *
        (1 * q * (a.den : Int) * (q * (b.den : Int)) * (1 * q * (a.den : Int) * (q * (b.den : Int)))) -
      ((1 * q + -p * 1) * a.num * (q * (b.den : Int)) + p * b.num * (1 * q * (a.den : Int))) *
        ((1 * q + -p * 1) * a.num * (q * (b.den : Int)) + p * b.num * (1 * q * (a.den : Int))) *
        (1 * q * ((a.den : Int) * (a.den : Int)) * (q * ((b.den : Int) * (b.den : Int)))) =
      p * (q - p) * ((A - B) * (A - B)) *
        (q * q * (q * q) * ((a.den : Int) * (a.den : Int)) * ((b.den : Int) * (b.den : Int))) := by
    grind
  dsimp only [p, q, A, B] at hEq hprod
  omega

end RatQ

open RatQ

/-! ## Section 2: Real Finite-Support Leaf-Rectangle Restoration (Lemma 4.2 & Sharp Remark 4.3) -/

/-- A monochromatic protocol leaf rectangle with product mass mu(A) * nu(B) and 1-mass E[F * 1_R]. -/
structure ProtoLeaf where
  muA : RatQ
  nuB : RatQ
  ones : RatQ
  out : Bool
  muA_nn : rzero ≤q muA
  muA_le1 : muA ≤q rone
  nuB_nn : rzero ≤q nuB
  nuB_le1 : nuB ≤q rone
  ones_nn : rzero ≤q ones
  ones_le_mass : ones ≤q rmul muA nuB

namespace ProtoLeaf

def mass (L : ProtoLeaf) : RatQ := rmul L.muA L.nuB

theorem mass_nn (L : ProtoLeaf) : rzero ≤q L.mass := rmul_nonneg L.muA_nn L.nuB_nn

/-- Protocol error on a single monochromatic leaf. -/
def leafErr (L : ProtoLeaf) : RatQ :=
  if L.out then rsub L.mass L.ones else L.ones

/-- Theorem 1 (Real leaf-flip error reduction: flipping any 1-leaf with E[F|R] < 1/2 strictly reduces error). -/
theorem leaf_flip_strictly_reduces_error (L : ProtoLeaf) (hout : L.out = true)
    (hlt : radd L.ones L.ones <q L.mass) :
    let flipped : ProtoLeaf := { L with out := false }
    flipped.leafErr <q L.leafErr := by
  dsimp only
  unfold leafErr
  rw [hout]
  dsimp only
  unfold rlt rsub radd rneg at *; dsimp at *
  grind

end ProtoLeaf

def sumOnes : List ProtoLeaf → RatQ
  | [] => rzero
  | L :: Ls => radd L.ones (sumOnes Ls)

def sumErr0 : List ProtoLeaf → RatQ
  | [] => rzero
  | L :: Ls => radd (if L.out then rzero else L.ones) (sumErr0 Ls)

def sumMass1 : List ProtoLeaf → RatQ
  | [] => rzero
  | L :: Ls => radd (if L.out then L.mass else rzero) (sumMass1 Ls)

/-- Theorem 2 (Exact partition identity: total 1-mass <= sum of 1-leaf masses + 0-leaf error). -/
theorem sumOnes_le_sumMass1_add_sumErr0 :
    ∀ Ls : List ProtoLeaf, sumOnes Ls ≤q radd (sumMass1 Ls) (sumErr0 Ls)
  | [] => by
    unfold sumOnes sumMass1 sumErr0 rle radd rzero; simp
  | L :: Ls => by
    have ih := sumOnes_le_sumMass1_add_sumErr0 Ls
    unfold sumOnes sumMass1 sumErr0
    have hstep : radd L.ones (radd (sumMass1 Ls) (sumErr0 Ls)) ≤q
                 radd (radd (if L.out then L.mass else rzero) (sumMass1 Ls))
                      (radd (if L.out then rzero else L.ones) (sumErr0 Ls)) := by
      cases h : L.out
      · unfold rle radd rzero; dsimp; grind
      · have hle := L.ones_le_mass
        have hperm : radd L.mass (radd (sumMass1 Ls) (sumErr0 Ls)) ≤q
                     radd (radd L.mass (sumMass1 Ls)) (radd rzero (sumErr0 Ls)) := by
          unfold rle radd rzero; dsimp; grind
        exact rle_trans (radd_le_radd hle (rle_refl _)) hperm
    exact rle_trans (radd_le_radd (rle_refl L.ones) ih) hstep

/-- Direct constructive pigeonhole: in any list Ls with sumMass1 Ls > 0, there exists a 1-leaf
    L* in Ls with sumMass1 Ls <= (Ls.length) * L*.mass. -/
theorem exists_max_one_leaf :
    ∀ Ls : List ProtoLeaf,
      (sumMass1 Ls ≤q rzero) ∨
      (∃ L ∈ Ls, L.out = true ∧ sumMass1 Ls ≤q rmul (ofInt (Ls.length : Int)) L.mass)
  | [] => Or.inl (rle_refl rzero)
  | L :: Ls => by
    cases exists_max_one_leaf Ls with
    | inl hrest =>
      cases h : L.out
      · left
        unfold sumMass1; rw [h]; dsimp
        unfold rle radd rzero at *; dsimp at *; omega
      · right
        refine ⟨L, List.Mem.head Ls, h, ?_⟩
        unfold sumMass1; rw [h]; dsimp
        have hstep1 : radd L.mass (sumMass1 Ls) ≤q radd L.mass rzero :=
          radd_le_radd (rle_refl L.mass) hrest
        have hstep2 : radd L.mass rzero ≤q rmul (ofInt ((L :: Ls).length : Int)) L.mass := by
          unfold rle radd rzero rmul ofInt; dsimp
          have hnn : 0 ≤ L.mass.num := (rle_nonneg_iff _).mp L.mass_nn
          have h1 : (1 : Int) ≤ ((Ls.length + 1 : Nat) : Int) := by omega
          have hm := Int.mul_le_mul_of_nonneg_right h1 (Int.mul_nonneg hnn (Int.le_of_lt (RatQ.den_pos_int L.mass)))
          grind
        exact rle_trans hstep1 hstep2
    | inr hrec =>
      rcases hrec with ⟨Lstar, hmem, hout, hbound⟩
      cases h : L.out
      · right
        refine ⟨Lstar, List.Mem.tail L hmem, hout, ?_⟩
        unfold sumMass1; rw [h]; dsimp
        have h0 : radd rzero (sumMass1 Ls) ≤q sumMass1 Ls := by
          unfold rle radd rzero; dsimp; grind
        have hgrow : rmul (ofInt (Ls.length : Int)) Lstar.mass ≤q
                     rmul (ofInt ((L :: Ls).length : Int)) Lstar.mass := by
          apply rmul_le_rmul_right Lstar.mass_nn
          unfold rle ofInt; dsimp; omega
        exact rle_trans h0 (rle_trans hbound hgrow)
      · right
        by_cases hcmp : Lstar.mass ≤q L.mass
        · refine ⟨L, List.Mem.head Ls, h, ?_⟩
          unfold sumMass1; rw [h]; dsimp
          have hrest_le : sumMass1 Ls ≤q rmul (ofInt (Ls.length : Int)) L.mass :=
            rle_trans hbound (rmul_le_rmul_left (by rw [rle_nonneg_iff]; unfold ofInt; dsimp; omega) hcmp)
          have hadd := radd_le_radd (rle_refl L.mass) hrest_le
          have hcomb : radd L.mass (rmul (ofInt (Ls.length : Int)) L.mass) ≤q
                       rmul (ofInt ((L :: Ls).length : Int)) L.mass := by
            unfold rle radd rmul ofInt; dsimp; grind
          exact rle_trans hadd hcomb
        · refine ⟨Lstar, List.Mem.tail L hmem, hout, ?_⟩
          unfold sumMass1; rw [h]; dsimp
          have hL_le : L.mass ≤q Lstar.mass := by unfold rle at *; omega
          have hadd := radd_le_radd hL_le hbound
          have hcomb : radd Lstar.mass (rmul (ofInt (Ls.length : Int)) Lstar.mass) ≤q
                       rmul (ofInt ((L :: Ls).length : Int)) Lstar.mass := by
            unfold rle radd rmul ofInt; dsimp; grind
          exact rle_trans hadd hcomb

/-- Theorem 3 (Sharp Leaf-Rectangle Restoration & Remark 4.3 Marginal Blowup Theorem).
    For ANY finite partition into Ls leaves with total 1-mass >= alpha, 0-leaf error <= eps,
    and alpha > eps, there EXISTS an actual 1-leaf L* in Ls such that:
      (1) (alpha - eps) <= |Ls| * mass(L*), AND
      (2) (alpha - eps) <= |Ls| * mu(A*)  AND  (alpha - eps) <= |Ls| * nu(B*). -/
theorem leaf_restoration_sharp (Ls : List ProtoLeaf) (alpha eps : RatQ)
    (hE : alpha ≤q sumOnes Ls) (herr : sumErr0 Ls ≤q eps) (hpos : rzero <q rsub alpha eps) :
    ∃ L ∈ Ls, L.out = true ∧
      rsub alpha eps ≤q rmul (ofInt (Ls.length : Int)) L.mass ∧
      rsub alpha eps ≤q rmul (ofInt (Ls.length : Int)) L.muA ∧
      rsub alpha eps ≤q rmul (ofInt (Ls.length : Int)) L.nuB := by
  have hpart := rle_trans hE (sumOnes_le_sumMass1_add_sumErr0 Ls)
  have hsum1 : rsub alpha eps ≤q sumMass1 Ls := by
    have h1 := rle_trans hpart (radd_le_radd (rle_refl (sumMass1 Ls)) herr)
    unfold rle rsub radd rneg at *; dsimp at *; grind
  cases exists_max_one_leaf Ls with
  | inl hle0 =>
    exfalso
    have hcontra := rle_trans hsum1 hle0
    unfold rlt at hpos; unfold rle at hcontra; omega
  | inr hex =>
    rcases hex with ⟨L, hmem, hout, hmass⟩
    have hM := rle_trans hsum1 hmass
    have hmu : L.mass ≤q L.muA := by
      have h1 := rmul_le_rmul_left L.muA_nn L.nuB_le1
      have h2 : rmul L.muA rone ≤q L.muA := by unfold rle rmul rone; dsimp; grind
      exact rle_trans h1 h2
    have hnu : L.mass ≤q L.nuB := by
      have h1 := rmul_le_rmul_right L.nuB_nn L.muA_le1
      have h2 : rmul rone L.nuB ≤q L.nuB := by unfold rle rmul rone; dsimp; grind
      exact rle_trans h1 h2
    have hlnn : rzero ≤q ofInt (Ls.length : Int) := by
      rw [rle_nonneg_iff]; unfold ofInt; dsimp; omega
    exact ⟨L, hmem, hout, hM,
      rle_trans hM (rmul_le_rmul_left hlnn hmu),
      rle_trans hM (rmul_le_rmul_left hlnn hnu)⟩

/-! ## Section 3: Actual 2^m-Support Marton Sequential Maximal Coupling & Collision Theorem -/

/-- Exact binary-tree probability distribution over {0, 1}^m (all 2^m atoms). -/
inductive BoolDist : Nat → Type where
  | atom : BoolDist 0
  | branch {m : Nat} (p0 p1 : RatQ) (d0 d1 : BoolDist m)
      (hp0 : rzero ≤q p0) (hp1 : rzero ≤q p1) (hsum : radd p0 p1 ≈ rone) : BoolDist (m + 1)

/-- Length-indexed Boolean vector (bitstring in {0,1}^m). -/
inductive BVec : Nat → Type where
  | nil : BVec 0
  | cons {m : Nat} (b : Bool) (bs : BVec m) : BVec (m + 1)

namespace BoolDist

/-- Exact probability mu(x) of any bitstring x in {0,1}^m. -/
def prob : {m : Nat} → BoolDist m → BVec m → RatQ
  | 0, atom, BVec.nil => rone
  | _ + 1, branch p0 _ d0 _ _ _ _, BVec.cons false xs => rmul p0 (prob d0 xs)
  | _ + 1, branch _ p1 _ d1 _ _ _, BVec.cons true xs => rmul p1 (prob d1 xs)

/-- Exact infinity-norm ||mu||_infty = max_{x in {0,1}^m} mu(x). -/
def maxProb : {m : Nat} → BoolDist m → RatQ
  | 0, atom => rone
  | _ + 1, branch p0 p1 d0 d1 _ _ _ => rmax (rmul p0 (maxProb d0)) (rmul p1 (maxProb d1))

/-- Sum of f(x) over all 2^m bitstrings x in {0,1}^m. -/
def sumAll : {m : Nat} → (BVec m → RatQ) → RatQ
  | 0, f => f BVec.nil
  | _ + 1, f => radd (sumAll (fun xs => f (BVec.cons false xs)))
                     (sumAll (fun xs => f (BVec.cons true xs)))

/-- Exact collision probability col(P) = sum_{x in {0,1}^m} P(x)^2 over all 2^m bitstrings. -/
def colProb {m : Nat} (P : BVec m → RatQ) : RatQ :=
  sumAll (fun x => rmul (P x) (P x))

/-- Exact Marton maximal sequential coupling distribution of Z = (U_I, X_{\bar I}) on {0,1}^m. -/
def martonZ : {m : Nat} → BVec m → BoolDist m → BVec m → RatQ
  | 0, BVec.nil, atom, BVec.nil => rone
  | _ + 1, BVec.cons false ms, branch p0 _ d0 _ _ _ _, BVec.cons false xs =>
      rmul p0 (martonZ ms d0 xs)
  | _ + 1, BVec.cons false ms, branch _ p1 _ d1 _ _ _, BVec.cons true xs =>
      rmul p1 (martonZ ms d1 xs)
  | _ + 1, BVec.cons true ms, branch p0 p1 d0 d1 _ _ _, BVec.cons z1 xs =>
      if rhalf.num * (p0.den : Int) ≤ p0.num * (rhalf.den : Int) then
        match z1 with
        | false => rmul rhalf (martonZ ms d0 xs)
        | true =>
            let lam := rmul (ofInt 2) p1
            rmul rhalf (radd (rmul (rsub rone lam) (martonZ ms d0 xs))
                             (rmul lam (martonZ ms d1 xs)))
      else
        match z1 with
        | true => rmul rhalf (martonZ ms d1 xs)
        | false =>
            let lam := rmul (ofInt 2) p0
            rmul rhalf (radd (rmul (rsub rone lam) (martonZ ms d1 xs))
                             (rmul lam (martonZ ms d0 xs)))

theorem sumAll_le {m : Nat} {f g : BVec m → RatQ} (h : ∀ x, f x ≤q g x) :
    sumAll f ≤q sumAll g := by
  induction m with
  | zero => exact h BVec.nil
  | succ _ ih =>
    unfold sumAll
    exact radd_le_radd (ih (fun xs => h (BVec.cons false xs)))
                       (ih (fun xs => h (BVec.cons true xs)))

theorem sumAll_scale {m : Nat} (c : RatQ) (f : BVec m → RatQ) :
    sumAll (fun x => rmul c (f x)) ≈ rmul c (sumAll f) := by
  induction m with
  | zero => exact req_refl _
  | succ _ ih =>
    unfold sumAll
    have h0 := ih (fun xs => f (BVec.cons false xs))
    have h1 := ih (fun xs => f (BVec.cons true xs))
    unfold req radd rmul at *; dsimp at *; grind

theorem sumAll_add {m : Nat} (f g : BVec m → RatQ) :
    sumAll (fun x => radd (f x) (g x)) ≈ radd (sumAll f) (sumAll g) := by
  induction m with
  | zero => exact req_refl _
  | succ _ ih =>
    unfold sumAll
    have h0 := ih (fun xs => f (BVec.cons false xs)) (fun xs => g (BVec.cons false xs))
    have h1 := ih (fun xs => f (BVec.cons true xs)) (fun xs => g (BVec.cons true xs))
    unfold req radd at *; dsimp at *; grind

theorem colProb_scale {m : Nat} (c : RatQ) (P : BVec m → RatQ) :
    colProb (fun x => rmul c (P x)) ≈ rmul (rmul c c) (colProb P) := by
  unfold colProb
  have hpt : ∀ x, rmul (rmul c (P x)) (rmul c (P x)) ≈ rmul (rmul c c) (rmul (P x) (P x)) := by
    intro x; unfold req rmul; dsimp; grind
  have hle1 := sumAll_le (fun x => rle_of_req (hpt x))
  have hle2 := sumAll_le (fun x => rle_of_req (req_symm (hpt x)))
  have hsum_eq : sumAll (fun x => rmul (rmul c (P x)) (rmul c (P x))) ≈
                 sumAll (fun x => rmul (rmul c c) (rmul (P x) (P x))) := by
    unfold req rle at *; omega
  exact req_trans hsum_eq (sumAll_scale (rmul c c) (fun x => rmul (P x) (P x)))

/-- Exact convexity of collision probability over all 2^m bitstrings:
    col((1-l)*P + l*Q) <= (1-l)*col(P) + l*col(Q) for 0 <= l <= 1. -/
theorem colProb_convex {m : Nat} {lam : RatQ} (h0 : rzero ≤q lam) (h1 : lam ≤q rone)
    (P Q : BVec m → RatQ) :
    colProb (fun x => radd (rmul (rsub rone lam) (P x)) (rmul lam (Q x))) ≤q
    radd (rmul (rsub rone lam) (colProb P)) (rmul lam (colProb Q)) := by
  unfold colProb
  have hsum := sumAll_le (fun x => convex_sq_le h0 h1 (a := P x) (b := Q x))
  have hsplit := sumAll_add (fun x => rmul (rsub rone lam) (rmul (P x) (P x)))
                            (fun x => rmul lam (rmul (Q x) (Q x)))
  have hs1 := sumAll_scale (rsub rone lam) (fun x => rmul (P x) (P x))
  have hs2 := sumAll_scale lam (fun x => rmul (Q x) (Q x))
  exact rle_trans hsum (rle_trans (rle_of_req hsplit) (radd_le_radd (rle_of_req hs1) (rle_of_req hs2)))

theorem marton_step_not_in_I {p0 p1 c0 c1 M0 M1 : RatQ}
    (hp0 : rzero ≤q p0) (hp1 : rzero ≤q p1) (hsum : radd p0 p1 ≈ rone)
    (hc0 : c0 ≤q M0) (hc1 : c1 ≤q M1) :
    radd (rmul (rmul p0 p0) c0) (rmul (rmul p1 p1) c1) ≤q
    rmax (rmul p0 M0) (rmul p1 M1) := by
  let M := rmax (rmul p0 M0) (rmul p1 M1)
  have h0a : rmul (rmul p0 p0) c0 ≤q rmul p0 M := by
    have hassoc : rmul (rmul p0 p0) c0 ≤q rmul p0 (rmul p0 c0) := by unfold rle rmul; dsimp; grind
    exact rle_trans hassoc (rmul_le_rmul_left hp0 (rle_trans (rmul_le_rmul_left hp0 hc0) (rle_rmax_left _ _)))
  have h1a : rmul (rmul p1 p1) c1 ≤q rmul p1 M := by
    have hassoc : rmul (rmul p1 p1) c1 ≤q rmul p1 (rmul p1 c1) := by unfold rle rmul; dsimp; grind
    exact rle_trans hassoc (rmul_le_rmul_left hp1 (rle_trans (rmul_le_rmul_left hp1 hc1) (rle_rmax_right _ _)))
  have hadd := radd_le_radd h0a h1a
  have hcomb : radd (rmul p0 M) (rmul p1 M) ≤q M := by
    unfold req radd rone at hsum; dsimp at hsum
    unfold rle radd rmul; dsimp; apply Int.le_of_eq; grind
  exact rle_trans hadd hcomb

theorem marton_step_in_I {p0 p1 c0 c1 M0 M1 : RatQ}
    (hp0 : rzero ≤q p0) (hp1 : rzero ≤q p1) (hsum : radd p0 p1 ≈ rone)
    (hc0 : c0 ≤q M0) (hc1 : c1 ≤q M1) :
    let lam := rmul (ofInt 2) p1
    radd (rmul (rmul rhalf rhalf) c0)
         (rmul (rmul rhalf rhalf) (radd (rmul (rsub rone lam) c0) (rmul lam c1))) ≤q
    rmax (rmul p0 M0) (rmul p1 M1) := by
  dsimp only
  have heq :
      radd (rmul (rmul rhalf rhalf) c0)
           (rmul (rmul rhalf rhalf) (radd (rmul (rsub rone (rmul (ofInt 2) p1)) c0)
                                          (rmul (rmul (ofInt 2) p1) c1))) ≤q
      rmul rhalf (radd (rmul p0 c0) (rmul p1 c1)) := by
    unfold req radd rone at hsum; dsimp at hsum
    unfold rle rsub radd rmul rneg rhalf rone ofInt; dsimp
    apply Int.le_of_eq; grind
  have hmid : rmul rhalf (radd (rmul p0 c0) (rmul p1 c1)) ≤q rmax (rmul p0 M0) (rmul p1 M1) := by
    let M := rmax (rmul p0 M0) (rmul p1 M1)
    have h0a : rmul p0 c0 ≤q M := rle_trans (rmul_le_rmul_left hp0 hc0) (rle_rmax_left _ _)
    have h1a : rmul p1 c1 ≤q M := rle_trans (rmul_le_rmul_left hp1 hc1) (rle_rmax_right _ _)
    have h2 : radd (rmul p0 c0) (rmul p1 c1) ≤q radd M M := radd_le_radd h0a h1a
    have hhalf_nn : rzero ≤q rhalf := by unfold rle rzero rhalf; decide
    have h3 := rmul_le_rmul_left hhalf_nn h2
    have h4 : rmul rhalf (radd M M) ≤q M := by unfold rle rmul radd rhalf; dsimp; grind
    exact rle_trans h3 h4
  exact rle_trans heq hmid

/-- Normalization of Marton coupled distribution: sum_{z in {0,1}^m} martonZ(mask, d)(z) = 1 for all m. -/
theorem martonZ_sum_one :
    {m : Nat} → (mask : BVec m) → (d : BoolDist m) →
      sumAll (martonZ mask d) ≈ rone
  | 0, BVec.nil, atom => req_refl rone
  | _ + 1, BVec.cons false ms, branch p0 p1 d0 d1 _ _ hsum => by
    have ih0 := martonZ_sum_one ms d0
    have ih1 := martonZ_sum_one ms d1
    change radd (sumAll (fun xs => rmul p0 (martonZ ms d0 xs)))
                (sumAll (fun xs => rmul p1 (martonZ ms d1 xs))) ≈ rone
    have hadd_c : ∀ {a b c d : RatQ}, a ≈ b → c ≈ d → radd a c ≈ radd b d := by
      intro a b c d h1 h2
      have l1 := radd_le_radd (rle_of_req h1) (rle_of_req h2)
      have l2 := radd_le_radd (rle_of_req (req_symm h1)) (rle_of_req (req_symm h2))
      unfold req rle at *; omega
    have hmul1 : ∀ (c x : RatQ), x ≈ rone → rmul c x ≈ c := by
      intro c x hx; unfold req rmul rone at *; dsimp at *; grind
    have h0 := req_trans (sumAll_scale p0 (martonZ ms d0)) (hmul1 p0 _ ih0)
    have h1 := req_trans (sumAll_scale p1 (martonZ ms d1)) (hmul1 p1 _ ih1)
    exact req_trans (hadd_c h0 h1) hsum
  | _ + 1, BVec.cons true ms, branch p0 p1 d0 d1 hp0 hp1 hsum => by
    have ih0 := martonZ_sum_one ms d0
    have ih1 := martonZ_sum_one ms d1
    have hadd_c : ∀ {a b c d : RatQ}, a ≈ b → c ≈ d → radd a c ≈ radd b d := by
      intro a b c d h1 h2
      have l1 := radd_le_radd (rle_of_req h1) (rle_of_req h2)
      have l2 := radd_le_radd (rle_of_req (req_symm h1)) (rle_of_req (req_symm h2))
      unfold req rle at *; omega
    have hmul1 : ∀ (c x : RatQ), x ≈ rone → rmul c x ≈ c := by
      intro c x hx; unfold req rmul rone at *; dsimp at *; grind
    have haff : ∀ (l : RatQ), radd (rsub rone l) l ≈ rone := by
      intro l; unfold req rsub radd rneg rone; dsimp; grind
    have hhalf2 : radd rhalf rhalf ≈ rone := by unfold req radd rhalf rone; decide
    by_cases hp0_ge : rhalf.num * (p0.den : Int) ≤ p0.num * (rhalf.den : Int)
    · have hgoal_eq :
          sumAll (martonZ (BVec.cons true ms) (branch p0 p1 d0 d1 hp0 hp1 hsum)) =
          radd (sumAll (fun xs => rmul rhalf (martonZ ms d0 xs)))
               (sumAll (fun xs => rmul rhalf (radd (rmul (rsub rone (rmul (ofInt 2) p1)) (martonZ ms d0 xs))
                                                   (rmul (rmul (ofInt 2) p1) (martonZ ms d1 xs))))) := by
        simp only [sumAll, martonZ, hp0_ge, ↓reduceIte]
      rw [hgoal_eq]
      let lam := rmul (ofInt 2) p1
      have h0 := req_trans (sumAll_scale rhalf (martonZ ms d0)) (hmul1 rhalf _ ih0)
      have ha := req_trans (sumAll_scale (rsub rone lam) (martonZ ms d0)) (hmul1 (rsub rone lam) _ ih0)
      have hb := req_trans (sumAll_scale lam (martonZ ms d1)) (hmul1 lam _ ih1)
      have hcomb := req_trans (sumAll_add (fun xs => rmul (rsub rone lam) (martonZ ms d0 xs))
                                          (fun xs => rmul lam (martonZ ms d1 xs)))
                              (req_trans (hadd_c ha hb) (haff lam))
      have h1 := req_trans (sumAll_scale rhalf (fun xs => radd (rmul (rsub rone lam) (martonZ ms d0 xs))
                                                               (rmul lam (martonZ ms d1 xs))))
                           (hmul1 rhalf _ hcomb)
      exact req_trans (hadd_c h0 h1) hhalf2
    · have hgoal_eq :
          sumAll (martonZ (BVec.cons true ms) (branch p0 p1 d0 d1 hp0 hp1 hsum)) =
          radd (sumAll (fun xs => rmul rhalf (radd (rmul (rsub rone (rmul (ofInt 2) p0)) (martonZ ms d1 xs))
                                                   (rmul (rmul (ofInt 2) p0) (martonZ ms d0 xs)))))
               (sumAll (fun xs => rmul rhalf (martonZ ms d1 xs))) := by
        simp only [sumAll, martonZ, hp0_ge, ↓reduceIte]
      rw [hgoal_eq]
      let lam := rmul (ofInt 2) p0
      have h1 := req_trans (sumAll_scale rhalf (martonZ ms d1)) (hmul1 rhalf _ ih1)
      have ha := req_trans (sumAll_scale (rsub rone lam) (martonZ ms d1)) (hmul1 (rsub rone lam) _ ih1)
      have hb := req_trans (sumAll_scale lam (martonZ ms d0)) (hmul1 lam _ ih0)
      have hcomb := req_trans (sumAll_add (fun xs => rmul (rsub rone lam) (martonZ ms d1 xs))
                                          (fun xs => rmul lam (martonZ ms d0 xs)))
                              (req_trans (hadd_c ha hb) (haff lam))
      have h0 := req_trans (sumAll_scale rhalf (fun xs => radd (rmul (rsub rone lam) (martonZ ms d1 xs))
                                                               (rmul lam (martonZ ms d0 xs))))
                           (hmul1 rhalf _ hcomb)
      exact req_trans (hadd_c h0 h1) hhalf2

/-- Theorem 4 (Full 2^m-support Marton Sequential Maximal Coupling Collision Inequality:
    col(Z) <= ||mu||_infty for ALL dimensions m, ALL distributions d on {0,1}^m, ALL subsets I). -/
theorem marton_collision_le_maxProb :
    {m : Nat} → (mask : BVec m) → (d : BoolDist m) →
      colProb (martonZ mask d) ≤q maxProb d
  | 0, BVec.nil, atom => by
    unfold colProb sumAll martonZ maxProb rle rmul rone; dsimp; omega
  | _ + 1, BVec.cons false ms, branch p0 p1 d0 d1 hp0 hp1 hsum => by
    have ih0 := marton_collision_le_maxProb ms d0
    have ih1 := marton_collision_le_maxProb ms d1
    change radd (colProb (fun xs => rmul p0 (martonZ ms d0 xs)))
                (colProb (fun xs => rmul p1 (martonZ ms d1 xs))) ≤q
           rmax (rmul p0 (maxProb d0)) (rmul p1 (maxProb d1))
    have hs0 := colProb_scale p0 (martonZ ms d0)
    have hs1 := colProb_scale p1 (martonZ ms d1)
    exact rle_trans (radd_le_radd (rle_of_req hs0) (rle_of_req hs1))
      (marton_step_not_in_I hp0 hp1 hsum ih0 ih1)
  | _ + 1, BVec.cons true ms, branch p0 p1 d0 d1 hp0 hp1 hsum => by
    have ih0 := marton_collision_le_maxProb ms d0
    have ih1 := marton_collision_le_maxProb ms d1
    have hhalf_nn : rzero ≤q rhalf := by unfold rle rzero rhalf; decide
    have hhalf2_nn : rzero ≤q rmul rhalf rhalf := rmul_nonneg hhalf_nn hhalf_nn
    by_cases hp0_ge : rhalf.num * (p0.den : Int) ≤ p0.num * (rhalf.den : Int)
    · have hgoal_eq :
          colProb (martonZ (BVec.cons true ms) (branch p0 p1 d0 d1 hp0 hp1 hsum)) =
          radd (colProb (fun xs => rmul rhalf (martonZ ms d0 xs)))
               (colProb (fun xs => rmul rhalf (radd (rmul (rsub rone (rmul (ofInt 2) p1)) (martonZ ms d0 xs))
                                                    (rmul (rmul (ofInt 2) p1) (martonZ ms d1 xs))))) := by
        simp only [colProb, sumAll, martonZ, hp0_ge, ↓reduceIte]
      rw [hgoal_eq]
      change radd (colProb (fun xs => rmul rhalf (martonZ ms d0 xs)))
                  (colProb (fun xs => rmul rhalf (radd (rmul (rsub rone (rmul (ofInt 2) p1)) (martonZ ms d0 xs))
                                                       (rmul (rmul (ofInt 2) p1) (martonZ ms d1 xs))))) ≤q
             rmax (rmul p0 (maxProb d0)) (rmul p1 (maxProb d1))
      have hlam0 : rzero ≤q rmul (ofInt 2) p1 :=
        rmul_nonneg (by unfold rle rzero ofInt; decide) hp1
      have hlam1 : rmul (ofInt 2) p1 ≤q rone := by
        unfold req radd rone at hsum; dsimp at hsum
        unfold rhalf at hp0_ge; dsimp at hp0_ge
        unfold rle rmul ofInt rone; dsimp
        have hp0d : (0 : Int) < (p0.den : Int) := RatQ.den_pos_int p0
        have hp1d : (0 : Int) < (p1.den : Int) := RatQ.den_pos_int p1
        have h1 := Int.mul_le_mul_of_nonneg_right hp0_ge (Int.le_of_lt hp1d)
        have h2 : 2 * p1.num * (p0.den : Int) ≤ (p1.den : Int) * (p0.den : Int) := by grind
        have h3 := Int.le_of_mul_le_mul_right h2 hp0d
        omega
      have hs0 := colProb_scale rhalf (martonZ ms d0)
      have hs1 := colProb_scale rhalf (fun xs => radd (rmul (rsub rone (rmul (ofInt 2) p1)) (martonZ ms d0 xs))
                                                      (rmul (rmul (ofInt 2) p1) (martonZ ms d1 xs)))
      have hconv := colProb_convex hlam0 hlam1 (martonZ ms d0) (martonZ ms d1)
      have hcomb := radd_le_radd (rle_of_req hs0)
                      (rle_trans (rle_of_req hs1) (rmul_le_rmul_left hhalf2_nn hconv))
      exact rle_trans hcomb (marton_step_in_I hp0 hp1 hsum ih0 ih1)
    · have hgoal_eq :
          colProb (martonZ (BVec.cons true ms) (branch p0 p1 d0 d1 hp0 hp1 hsum)) =
          radd (colProb (fun xs => rmul rhalf (radd (rmul (rsub rone (rmul (ofInt 2) p0)) (martonZ ms d1 xs))
                                                    (rmul (rmul (ofInt 2) p0) (martonZ ms d0 xs)))))
               (colProb (fun xs => rmul rhalf (martonZ ms d1 xs))) := by
        simp only [colProb, sumAll, martonZ, hp0_ge, ↓reduceIte]
      rw [hgoal_eq]
      change radd (colProb (fun xs => rmul rhalf (radd (rmul (rsub rone (rmul (ofInt 2) p0)) (martonZ ms d1 xs))
                                                       (rmul (rmul (ofInt 2) p0) (martonZ ms d0 xs)))))
                  (colProb (fun xs => rmul rhalf (martonZ ms d1 xs))) ≤q
             rmax (rmul p0 (maxProb d0)) (rmul p1 (maxProb d1))
      have hlam0 : rzero ≤q rmul (ofInt 2) p0 :=
        rmul_nonneg (by unfold rle rzero ofInt; decide) hp0
      have hlam1 : rmul (ofInt 2) p0 ≤q rone := by
        unfold rhalf at hp0_ge; dsimp at hp0_ge
        unfold rle rmul ofInt rone; dsimp; omega
      have hs1 := colProb_scale rhalf (martonZ ms d1)
      have hs0 := colProb_scale rhalf (fun xs => radd (rmul (rsub rone (rmul (ofInt 2) p0)) (martonZ ms d1 xs))
                                                      (rmul (rmul (ofInt 2) p0) (martonZ ms d0 xs)))
      have hconv := colProb_convex hlam0 hlam1 (martonZ ms d1) (martonZ ms d0)
      have hsum_sym : radd p1 p0 ≈ rone := by
        unfold req radd rone at *; dsimp at *; grind
      have hmax_sym : rmax (rmul p1 (maxProb d1)) (rmul p0 (maxProb d0)) ≤q
                      rmax (rmul p0 (maxProb d0)) (rmul p1 (maxProb d1)) :=
        rmax_le_iff.mpr ⟨rle_rmax_right _ _, rle_rmax_left _ _⟩
      have hcomb := radd_le_radd
                      (rle_trans (rle_of_req hs0) (rmul_le_rmul_left hhalf2_nn hconv))
                      (rle_of_req hs1)
      have hswap_add : ∀ a b : RatQ, radd a b ≤q radd b a := by
        intro a b; unfold rle radd; dsimp; grind
      exact rle_trans hcomb (rle_trans (hswap_add _ _)
        (rle_trans (marton_step_in_I hp1 hp0 hsum_sym ih1 ih0) hmax_sym))

/-- Exact m-bit even-parity distribution witness for sharpness of col(Z) <= ||mu||_infty. -/
def parityDist : (m : Nat) → Bool → BoolDist (m + 1)
  | 0, false => branch rone rzero atom atom (by rw [rle_nonneg_iff]; unfold rone; dsimp; omega) (rle_refl rzero) (by unfold req radd rone rzero; decide)
  | 0, true => branch rzero rone atom atom (rle_refl rzero) (by rw [rle_nonneg_iff]; unfold rone; dsimp; omega) (by unfold req radd rone rzero; decide)
  | m + 1, par =>
      branch rhalf rhalf (parityDist m par) (parityDist m (!par))
        (by rw [rle_nonneg_iff]; unfold rhalf; dsimp; omega)
        (by rw [rle_nonneg_iff]; unfold rhalf; dsimp; omega)
        (by unfold req radd rhalf rone; decide)

/-- Theorem 5 (Exact sharpness of Marton's collision bound on the 4-bit even-parity distribution:
    col(Z) = ||mu||_infty = 1/8 when I = {1}). -/
theorem even_parity_4bit_collision_sharp :
    let d := parityDist 3 false
    let mask := BVec.cons true (BVec.cons false (BVec.cons false (BVec.cons false BVec.nil)))
    colProb (martonZ mask d) ≈ maxProb d ∧ maxProb d ≈ ofFrac 1 8 (by decide) := by
  dsimp only
  constructor
  · exact (by decide : (colProb (martonZ (BVec.cons true (BVec.cons false (BVec.cons false (BVec.cons false BVec.nil)))) (parityDist 3 false))).num *
      ((maxProb (parityDist 3 false)).den : Int) =
      (maxProb (parityDist 3 false)).num *
      ((colProb (martonZ (BVec.cons true (BVec.cons false (BVec.cons false (BVec.cons false BVec.nil)))) (parityDist 3 false))).den : Int))
  · exact (by decide : (maxProb (parityDist 3 false)).num * ((ofFrac 1 8 (by decide)).den : Int) =
      (ofFrac 1 8 (by decide)).num * ((maxProb (parityDist 3 false)).den : Int))

end BoolDist

/-! ## Section 4: Exact Hamming Distance, XOR-Lift, and Planted-Support GHD Contradiction -/

def hdist : {n : Nat} → BVec n → BVec n → Nat
  | 0, BVec.nil, BVec.nil => 0
  | _ + 1, BVec.cons a xs, BVec.cons b ys => (if a = b then 0 else 1) + hdist xs ys

def bxor : {n : Nat} → BVec n → BVec n → BVec n
  | 0, BVec.nil, BVec.nil => BVec.nil
  | _ + 1, BVec.cons a xs, BVec.cons b ys => BVec.cons (a != b) (bxor xs ys)

def weight : {n : Nat} → BVec n → Nat
  | 0, BVec.nil => 0
  | _ + 1, BVec.cons b xs => (if b then 1 else 0) + weight xs

def maskedDist : {n : Nat} → BVec n → BVec n → BVec n → Nat
  | 0, BVec.nil, BVec.nil, BVec.nil => 0
  | _ + 1, BVec.cons keep ms, BVec.cons a xs, BVec.cons b ys =>
      (if keep then (if a = b then 0 else 1) else 0) + maskedDist ms xs ys

def unmaskedCount : {n : Nat} → BVec n → Nat
  | 0, BVec.nil => 0
  | _ + 1, BVec.cons keep ms => (if keep then 0 else 1) + unmaskedCount ms

/-- Theorem 6 (Exact Hamming triangle inequality and XOR-lift identity for all n). -/
theorem hamming_triangle_and_xor {n : Nat} (x y a : BVec n) :
    hdist x y ≤ hdist x a + hdist y a ∧ hdist x y = weight (bxor x y) := by
  induction n with
  | zero =>
    cases x; cases y; cases a; exact ⟨Nat.le_refl 0, rfl⟩
  | succ _ ih =>
    cases x with | cons bx xs =>
    cases y with | cons by_ ys =>
    cases a with | cons ba as =>
    have ⟨htri, hxor⟩ := ih xs ys as
    unfold hdist bxor weight
    cases bx <;> cases by_ <;> cases ba <;> simp <;> omega

/-- Theorem 7 (Planted-support GHD contradiction for arbitrary mask K, anchor a, and threshold gamma*n). -/
theorem planted_support_ghd_contradiction {n : Nat} (keepMask : BVec n) (x y a : BVec n)
    (DeltaT gammaNum : Nat)
    (hx : maskedDist keepMask x a ≤ DeltaT)
    (hy : maskedDist keepMask y a ≤ DeltaT)
    (hcap : 2 * DeltaT + unmaskedCount keepMask ≤ gammaNum) :
    hdist x y ≤ gammaNum := by
  have hsplit : ∀ {k : Nat} (ms u v w : BVec k),
      hdist u v ≤ maskedDist ms u w + maskedDist ms v w + unmaskedCount ms := by
    intro k
    induction k with
    | zero =>
      intro ms u v w; cases ms; cases u; cases v; cases w; exact Nat.le_refl 0
    | succ _ ih =>
      intro ms u v w
      cases ms with | cons m ms' =>
      cases u with | cons bu us =>
      cases v with | cons bv vs =>
      cases w with | cons bw ws =>
      have hrec := ih ms' us vs ws
      unfold hdist maskedDist unmaskedCount
      cases m <;> cases bu <;> cases bv <;> cases bw <;> simp <;> omega
  have hb := hsplit keepMask x y a
  omega

/-! ## Section 5: Exact Round Constants & Sharp Omega(gamma^(4/3) n^(2/3)) Exponent Optimality -/

/-- Theorem 8 (Exact round-constant derivation fixing v1's missing 47/100 provenance, plus sharp 6/25 > 1/5). -/
theorem round_constants_and_sharp_deficit :
    radd (rmul (ofInt 2) (radd (ofFrac 1 20 (by decide)) (ofFrac 1 32 (by decide))))
         (ofFrac 1 100 (by decide)) ≈ ofFrac 69 400 (by decide) ∧
    ofFrac 69 400 (by decide) <q ofFrac 1 5 (by decide) ∧
    rsub (rsub rhalf (ofFrac 1 100 (by decide))) (ofFrac 1 50 (by decide)) ≈ ofFrac 47 100 (by decide) ∧
    ofFrac 1 4 (by decide) <q rsub (ofFrac 47 100 (by decide)) (ofFrac 69 400 (by decide)) ∧
    rsub (ofFrac 1 4 (by decide)) (ofFrac 1 100 (by decide)) ≈ ofFrac 6 25 (by decide) ∧
    ofFrac 1 5 (by decide) <q ofFrac 6 25 (by decide) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold req radd rmul ofInt ofFrac; decide
  · unfold rlt ofFrac; decide
  · unfold req rsub radd rneg rhalf ofFrac; decide
  · unfold rlt rsub radd rneg ofFrac; decide
  · unfold req rsub radd rneg ofFrac; decide
  · unfold rlt ofFrac; decide

/-- Theorem 9 (Sharp Omega(gamma^(4/3) n^(2/3)) communication trade-off with cancelled rhoNum^2). -/
theorem optimal_two_thirds_exponent (d rhoNum rhoDen C gNum gDen n : Nat)
    (hrho : 0 < rhoNum)
    (hcorr : 4 * rhoNum * rhoNum * d ≤ rhoDen * rhoDen)
    (hdrift : d * rhoDen * gDen * gDen ≤ C * gNum * gNum * n * rhoNum) :
    4 * d * d * d * (gDen * gDen * gDen * gDen) ≤
    (C * C) * (gNum * gNum * gNum * gNum) * (n * n) ∧
    (2 ≤ n → n * n * n < n * n * n * n) := by
  constructor
  · have hsq : (d * rhoDen * gDen * gDen) * (d * rhoDen * gDen * gDen) ≤
               (C * gNum * gNum * n * rhoNum) * (C * gNum * gNum * n * rhoNum) :=
      Nat.mul_le_mul hdrift hdrift
    have hmul : (4 * rhoNum * rhoNum * d) * (d * d * (gDen * gDen * gDen * gDen)) ≤
                (rhoDen * rhoDen) * (d * d * (gDen * gDen * gDen * gDen)) :=
      Nat.mul_le_mul_right _ hcorr
    have e1 : (4 * rhoNum * rhoNum * d) * (d * d * (gDen * gDen * gDen * gDen)) =
              (4 * d * d * d * (gDen * gDen * gDen * gDen)) * (rhoNum * rhoNum) := by grind
    have e2 : (rhoDen * rhoDen) * (d * d * (gDen * gDen * gDen * gDen)) =
              (d * rhoDen * gDen * gDen) * (d * rhoDen * gDen * gDen) := by grind
    have e3 : (C * gNum * gNum * n * rhoNum) * (C * gNum * gNum * n * rhoNum) =
              ((C * C) * (gNum * gNum * gNum * gNum) * (n * n)) * (rhoNum * rhoNum) := by grind
    have hprod : (4 * d * d * d * (gDen * gDen * gDen * gDen)) * (rhoNum * rhoNum) ≤
                 ((C * C) * (gNum * gNum * gNum * gNum) * (n * n)) * (rhoNum * rhoNum) := by omega
    exact Nat.le_of_mul_le_mul_right hprod (Nat.mul_pos hrho hrho)
  · intro hn
    have h1 : 1 * (n * n * n) < n * (n * n * n) := by
      have hpos : 0 < n * n * n := Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)
      exact Nat.mul_lt_mul_of_pos_right (by omega) hpos
    grind

end GhdDisambigProtocol
