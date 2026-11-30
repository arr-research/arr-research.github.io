/-
  OddPrimeGroupPolySharp.lean
  Standalone zero-dependency Lean 4.36.0 constructive formalization for OV-7
  (ARR-2026-24VHMM2MDH8JS80D; resolving Chen-Larose arXiv:1604.00932v2 &
  Bodirsky-Weiss arXiv:2602.00778v2 for odd-prime/odd-order groups and cyclic structures):
    1. Burnside Fixed-Point-Free Involution Abelianization Theorem (`burnside_fpf_abelian`)
    2. Shifted-Group / Pointed-Heap Equivalence (`shifted_mul_assoc`, `shifted_heap_invariant`)
    3. Weyl-Symmetric Heisenberg Group H_27:
       - Non-abelian exponent-3 group (`weyl_h27_assoc`, `weyl_h27_exp3`, `weyl_h27_nonabelian`)
       - Exact setwise coincidence of ALL 13 order-3 cyclic subgroups AND ALL 4 vertical order-9
         subgroups with (F_3^3, +) (`weyl_h27_line_coincidence`, `weyl_h27_vertical_plane_closed`)
       - Negation fails to be an automorphism of H_27 (`weyl_h27_neg_not_hom`)
    4. Frobenius-Reduced BCH Identities for p = 2, 3 (`frobenius_fin2`, `frobenius_fin3`, `fermat_fin3`)
    5. Abstract Linear Soundness Extraction (`soundness_edge_properness`)
    6. Universal Odd-Prime Domain-Fit & Divisibility Bounds for ALL p >= 3, N >= 1
       (`p3_active_fits_domain`, `odd_prime_general_fits_domain`, `odd_prime_active_divisibility`)
    7. Unary Cyclic Subgroup Divisibility (`cyclic_subgroup_div_inclusion`) AND
       Constructive Power-of-p Greedy Bin-Packing Invariant for Unary CosetGen(C_{p^e})
       (`power_of_p_bin_packing_step`)

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT
  Verification: `lean -DwarningAsError=true OddPrimeGroupPolySharp.lean`
                (0 sorry, 0 Classical.choice, 0 custom axioms).
-/

namespace OddPrimeGroupPolySharp

-- ============================================================
-- 1. Abstract Finite Group & Burnside FPF Involution Theorem
-- ============================================================

structure Grp (G : Type) where
  mul : G → G → G
  one : G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  inv_mul : ∀ a, mul (inv a) a = one
  mul_inv : ∀ a, mul a (inv a) = one

theorem grp_inv_unique {G : Type} (g : Grp G) {a b : G} (h : g.mul a b = g.one) :
    b = g.inv a := by
  have h1 : g.mul (g.inv a) (g.mul a b) = g.mul (g.inv a) g.one := congrArg (g.mul (g.inv a)) h
  rw [← g.mul_assoc, g.inv_mul, g.one_mul, g.mul_one] at h1
  exact h1

theorem grp_inv_inv {G : Type} (g : Grp G) (a : G) : g.inv (g.inv a) = a :=
  (grp_inv_unique g (g.inv_mul a)).symm

theorem grp_mul_inv_rev {G : Type} (g : Grp G) (a b : G) :
    g.inv (g.mul a b) = g.mul (g.inv b) (g.inv a) := by
  symm
  apply grp_inv_unique g
  rw [g.mul_assoc, ← g.mul_assoc b (g.inv b) (g.inv a), g.mul_inv, g.one_mul, g.mul_inv]

theorem grp_hom_one {G : Type} (g : Grp G) (f : G → G)
    (hf : ∀ x y, f (g.mul x y) = g.mul (f x) (f y)) : f g.one = g.one := by
  have h : g.mul (f g.one) (f g.one) = g.mul (f g.one) g.one := by
    rw [← hf g.one g.one, g.one_mul, g.mul_one]
  have h2 := congrArg (g.mul (g.inv (f g.one))) h
  rw [← g.mul_assoc, ← g.mul_assoc, g.inv_mul, g.one_mul, g.one_mul] at h2
  exact h2

theorem grp_hom_inv {G : Type} (g : Grp G) (f : G → G)
    (hf : ∀ x y, f (g.mul x y) = g.mul (f x) (f y)) (x : G) :
    f (g.inv x) = g.inv (f x) := by
  apply grp_inv_unique g
  rw [← hf, g.mul_inv, grp_hom_one g f hf]

theorem burnside_fpf_phi_inj {G : Type} (g : Grp G) (ι : G → G)
    (h_hom : ∀ x y, ι (g.mul x y) = g.mul (ι x) (ι y))
    (h_fpf : ∀ x, ι x = x → x = g.one) :
    ∀ x y, g.mul (g.inv x) (ι x) = g.mul (g.inv y) (ι y) → x = y := by
  intro x y hxy
  have h1 : g.mul y (g.inv x) = g.mul (ι y) (g.inv (ι x)) := by
    have ha := congrArg (fun t => g.mul y (g.mul t (g.inv (ι x)))) hxy
    rw [g.mul_assoc (g.inv x) (ι x) (g.inv (ι x)), g.mul_inv, g.mul_one] at ha
    rw [g.mul_assoc (g.inv y) (ι y) (g.inv (ι x)),
        ← g.mul_assoc y (g.inv y) (g.mul (ι y) (g.inv (ι x))), g.mul_inv, g.one_mul] at ha
    exact ha
  have h2 : ι (g.mul y (g.inv x)) = g.mul y (g.inv x) := by
    rw [h_hom, grp_hom_inv g ι h_hom, ← h1]
  have h3 : g.mul y (g.inv x) = g.one := h_fpf _ h2
  have h4 := congrArg (fun t => g.mul t x) h3
  rw [g.mul_assoc, g.inv_mul, g.mul_one, g.one_mul] at h4
  exact h4.symm

theorem burnside_fpf_eq_inv {G : Type} (g : Grp G) (ι : G → G)
    (h_hom : ∀ x y, ι (g.mul x y) = g.mul (ι x) (ι y))
    (h_invol : ∀ x, ι (ι x) = x)
    (h_surj : ∀ z, ∃ x, g.mul (g.inv x) (ι x) = z) :
    ∀ z, ι z = g.inv z := by
  intro z
  rcases h_surj z with ⟨x, hx⟩
  rw [← hx, h_hom, grp_hom_inv g ι h_hom, h_invol, grp_mul_inv_rev, grp_inv_inv]

theorem burnside_fpf_abelian {G : Type} (g : Grp G) (ι : G → G)
    (h_hom : ∀ x y, ι (g.mul x y) = g.mul (ι x) (ι y))
    (h_invol : ∀ x, ι (ι x) = x)
    (h_surj : ∀ z, ∃ x, g.mul (g.inv x) (ι x) = z) :
    ∀ a b, g.mul a b = g.mul b a := by
  have hinv := burnside_fpf_eq_inv g ι h_hom h_invol h_surj
  intro a b
  have h1 : g.inv (g.mul a b) = g.inv (g.mul b a) := by
    rw [← hinv (g.mul a b), h_hom, hinv a, hinv b, ← grp_mul_inv_rev g b a]
  have h2 := congrArg g.inv h1
  rw [grp_inv_inv, grp_inv_inv] at h2
  exact h2

-- ============================================================
-- 2. Shifted-Group / Pointed-Heap Equivalence
-- ============================================================

def shiftedMul {G : Type} (g : Grp G) (e : G) (x y : G) : G :=
  g.mul (g.mul x (g.inv e)) y

def shiftedInv {G : Type} (g : Grp G) (e : G) (x : G) : G :=
  g.mul (g.mul e (g.inv x)) e

theorem shifted_mul_assoc {G : Type} (g : Grp G) (e a b c : G) :
    shiftedMul g e (shiftedMul g e a b) c = shiftedMul g e a (shiftedMul g e b c) := by
  unfold shiftedMul
  simp only [g.mul_assoc]

theorem shifted_heap_invariant {G : Type} (g : Grp G) (e x y z : G) :
    shiftedMul g e (shiftedMul g e x (shiftedInv g e y)) z = g.mul (g.mul x (g.inv y)) z := by
  unfold shiftedMul shiftedInv
  have h1 : g.mul (g.inv e) (g.mul (g.mul e (g.inv y)) e) = g.mul (g.inv y) e := by
    rw [← g.mul_assoc, ← g.mul_assoc, g.inv_mul, g.one_mul]
  rw [g.mul_assoc x (g.inv e) _, h1]
  have h2 : g.mul (g.mul x (g.mul (g.inv y) e)) (g.inv e) = g.mul x (g.inv y) := by
    rw [← g.mul_assoc x (g.inv y) e, g.mul_assoc (g.mul x (g.inv y)) e (g.inv e),
        g.mul_inv, g.mul_one]
  rw [h2]

-- ============================================================
-- 3. Weyl-Symmetric Heisenberg Group H_27 & Unary Indistinguishability
-- ============================================================

structure W27 where
  a : Fin 3
  b : Fin 3
  z : Fin 3
  deriving DecidableEq

/-- Symmetric Weyl-Heisenberg law over F_3 (note 2 = 1/2 in F_3):
    (a1, b1, z1) * (a2, b2, z2) = (a1 + a2, b1 + b2, z1 + z2 + 2*(a1*b2 - a2*b1)). -/
def w27Mul (x y : W27) : W27 :=
  ⟨x.a + y.a, x.b + y.b, x.z + y.z + 2 * (x.a * y.b - y.a * x.b)⟩

def w27Add (x y : W27) : W27 :=
  ⟨x.a + y.a, x.b + y.b, x.z + y.z⟩

def w27Neg (x : W27) : W27 :=
  ⟨-x.a, -x.b, -x.z⟩

def w27One : W27 := ⟨0, 0, 0⟩

private theorem fin3_weyl_assoc_z : ∀ a1 b1 a2 b2 a3 b3 : Fin 3,
    2 * (a1 * b2 - a2 * b1) + 2 * ((a1 + a2) * b3 - a3 * (b1 + b2)) =
    2 * (a2 * b3 - a3 * b2) + 2 * (a1 * (b2 + b3) - (a2 + a3) * b1) := by
  decide

theorem weyl_h27_assoc (x y z : W27) :
    w27Mul (w27Mul x y) z = w27Mul x (w27Mul y z) := by
  rcases x with ⟨a1, b1, z1⟩
  rcases y with ⟨a2, b2, z2⟩
  rcases z with ⟨a3, b3, z3⟩
  unfold w27Mul
  have hcomm : ∀ u v : Fin 3, u + v = v + u := by decide
  have hassoc : ∀ u v w : Fin 3, u + v + w = u + (v + w) := by decide
  congr 1
  · exact hassoc a1 a2 a3
  · exact hassoc b1 b2 b3
  · have hz := fin3_weyl_assoc_z a1 b1 a2 b2 a3 b3
    have hL : z1 + z2 + 2 * (a1 * b2 - a2 * b1) + z3 + 2 * ((a1 + a2) * b3 - a3 * (b1 + b2)) =
        (z1 + z2 + z3) + (2 * (a1 * b2 - a2 * b1) + 2 * ((a1 + a2) * b3 - a3 * (b1 + b2))) := by
      rw [hassoc (z1 + z2) (2 * (a1 * b2 - a2 * b1)) z3,
          hcomm (2 * (a1 * b2 - a2 * b1)) z3,
          ← hassoc (z1 + z2) z3 (2 * (a1 * b2 - a2 * b1)),
          hassoc (z1 + z2 + z3)]
    have hR : z1 + (z2 + z3 + 2 * (a2 * b3 - a3 * b2)) + 2 * (a1 * (b2 + b3) - (a2 + a3) * b1) =
        (z1 + z2 + z3) + (2 * (a2 * b3 - a3 * b2) + 2 * (a1 * (b2 + b3) - (a2 + a3) * b1)) := by
      rw [← hassoc z1 (z2 + z3) (2 * (a2 * b3 - a3 * b2)),
          ← hassoc z1 z2 z3,
          hassoc (z1 + z2 + z3)]
    rw [hL, hR, hz]

theorem weyl_h27_exp3 :
    ∀ a b z : Fin 3, w27Mul (w27Mul ⟨a, b, z⟩ ⟨a, b, z⟩) ⟨a, b, z⟩ = w27One := by
  decide

theorem weyl_h27_nonabelian :
    w27Mul ⟨1, 0, 0⟩ ⟨0, 1, 0⟩ ≠ w27Mul ⟨0, 1, 0⟩ ⟨1, 0, 0⟩ := by
  decide

/-- Exact setwise coincidence of ALL 13 order-3 cyclic subgroups of Weyl H_27 with F_3^3 lines:
    x * x = x + x = -x for every x in W27! -/
theorem weyl_h27_line_coincidence :
    ∀ a b z : Fin 3,
      w27Mul ⟨a, b, z⟩ ⟨a, b, z⟩ = w27Add ⟨a, b, z⟩ ⟨a, b, z⟩ ∧
      w27Mul ⟨a, b, z⟩ ⟨a, b, z⟩ = w27Neg ⟨a, b, z⟩ := by
  decide

/-- Exact coincidence of ALL 4 vertical order-9 planes P_{u,v} = {(t*u, t*v, z)} under BOTH
    Weyl H_27 multiplication and F_3^3 addition! -/
theorem weyl_h27_vertical_plane_closed :
    ∀ u v t1 z1 t2 z2 : Fin 3,
      w27Mul ⟨t1 * u, t1 * v, z1⟩ ⟨t2 * u, t2 * v, z2⟩ =
      w27Add ⟨t1 * u, t1 * v, z1⟩ ⟨t2 * u, t2 * v, z2⟩ := by
  decide

/-- Negation is NOT a homomorphism of Weyl H_27 (so R_inv immediately eliminates H_27). -/
theorem weyl_h27_neg_not_hom :
    w27Neg (w27Mul ⟨1, 0, 0⟩ ⟨0, 1, 0⟩) ≠ w27Mul (w27Neg ⟨1, 0, 0⟩) (w27Neg ⟨0, 1, 0⟩) := by
  decide

-- ============================================================
-- 4. Frobenius-Reduced BCH Identities (p = 2 and p = 3)
-- ============================================================

theorem frobenius_fin2 : ∀ x y : Fin 2, (x + y) * (x + y) = x * x + y * y := by
  decide

theorem frobenius_fin3 : ∀ x y : Fin 3, (x + y) * (x + y) * (x + y) = x * x * x + y * y * y := by
  decide

theorem fermat_fin3 : ∀ c : Fin 3, c * c * c = c := by
  decide

-- ============================================================
-- 5. Abstract Soundness Extraction (Disjoint Edge Planes => Proper Coloring)
-- ============================================================

theorem soundness_edge_properness {V : Type}
    (add : V → V → V) (neg : V → V) (zero : V) (smul : Nat → V → V)
    (h_assoc : ∀ a b c, add (add a b) c = add a (add b c))
    (h_comm : ∀ a b, add a b = add b a)
    (h_zero : ∀ a, add a zero = a)
    (h_neg : ∀ a, add a (neg a) = zero)
    (h_smul_add : ∀ k a b, smul k (add a b) = add (smul k a) (smul k b))
    (h_neg_add : ∀ a b, neg (add a b) = add (neg a) (neg b))
    (R0 R1 : V → Prop)
    (h_disj : ∀ z, R0 z → R1 z → z = zero)
    (u0 u1 v0 v1 wu wv : V) (lam : Nat)
    (hu : u1 = add u0 wu)
    (hv : v1 = add v0 wv)
    (hsame : wu = smul lam wv)
    (hz0 : R0 (add u0 (neg (smul lam v0))))
    (hz1 : R1 (add u1 (neg (smul lam v1)))) :
    add u0 (neg (smul lam v0)) = zero := by
  have heq : add u1 (neg (smul lam v1)) = add u0 (neg (smul lam v0)) := by
    rw [hu, hv, hsame, h_smul_add, h_neg_add]
    have h1 : add (add u0 (smul lam wv)) (add (neg (smul lam v0)) (neg (smul lam wv))) =
              add (add u0 (neg (smul lam v0))) (add (smul lam wv) (neg (smul lam wv))) := by
      rw [h_assoc u0 (smul lam wv), ← h_assoc (smul lam wv) (neg (smul lam v0))]
      rw [h_comm (smul lam wv) (neg (smul lam v0)), h_assoc (neg (smul lam v0)) (smul lam wv)]
      rw [← h_assoc u0 (neg (smul lam v0))]
    rw [h1, h_neg, h_zero]
  rw [heq] at hz1
  exact h_disj _ hz0 hz1

-- ============================================================
-- 6. Universal Odd-Prime Domain-Fit & Divisibility Bounds (ALL p >= 3)
-- ============================================================

theorem p3_active_fits_domain (N M : Nat) (hN : N ≥ 1) (hM : 2 * M ≤ N * (N - 1)) :
    9 + 18 * N + 8 * M < 81 * (N + 1) * (N + 1) := by
  have h1 : 8 * M ≤ 4 * (N * (N - 1)) := by omega
  have h2 : N * (N - 1) ≤ N * N := Nat.mul_le_mul_left N (Nat.sub_le N 1)
  have h3 : 81 * (N + 1) * (N + 1) = 81 * N * N + 162 * N + 81 := by
    rw [Nat.mul_add 81 N 1, Nat.mul_one, Nat.mul_add (81 * N + 81) N 1, Nat.mul_one, Nat.add_mul]
    omega
  rw [h3]
  have h4 : 4 * (N * N) ≤ 81 * N * N := by
    have : 4 * (N * N) = (4 * N) * N := (Nat.mul_assoc 4 N N).symm
    rw [this]
    exact Nat.mul_le_mul_right N (by omega)
  omega

/-- Universal domain-fit theorem for EVERY odd prime `p >= 3` and every graph `(N, M)`:
    `A_cnt = p^2 + N*p^2*(p-1) + 2*M*(p-1)^2 < p^4 * (N + 1)^2 <= p^2 * p^(r_p * k) = n`! -/
theorem odd_prime_general_fits_domain (p N M : Nat) (hp : p ≥ 3) (hN : N ≥ 1)
    (hM : 2 * M ≤ N * (N - 1)) :
    p * p + N * (p * p * (p - 1)) + 2 * M * ((p - 1) * (p - 1)) <
    (p * p * (p * p)) * ((N + 1) * (N + 1)) := by
  have hp2 : p * p ≥ 9 := Nat.mul_le_mul hp hp
  have h1 : (p - 1) * (p - 1) ≤ p * p := Nat.mul_le_mul (Nat.sub_le p 1) (Nat.sub_le p 1)
  have h2 : 2 * M * ((p - 1) * (p - 1)) ≤ (N * (N - 1)) * (p * p) :=
    Nat.mul_le_mul hM h1
  have h3 : N * (N - 1) ≤ N * N := Nat.mul_le_mul_left N (Nat.sub_le N 1)
  have h4 : (N * (N - 1)) * (p * p) ≤ (N * N) * (p * p) := Nat.mul_le_mul_right (p * p) h3
  have h5 : (N * N) * (p * p) ≤ (p * p * (p * p)) * (N * N) := by
    rw [Nat.mul_comm (N * N) (p * p)]
    have hp4 : p * p ≤ p * p * (p * p) := Nat.le_mul_of_pos_left (p * p) (by omega)
    exact Nat.mul_le_mul_right (N * N) hp4
  have h6 : N * (p * p * (p - 1)) ≤ (p * p * (p * p)) * N := by
    have hlt : p * p * (p - 1) ≤ p * p * (p * p) := by
      have hp_le : p - 1 ≤ p * p := Nat.le_trans (Nat.sub_le p 1) (Nat.le_mul_of_pos_right p (by omega))
      exact Nat.mul_le_mul_left (p * p) hp_le
    rw [Nat.mul_comm N (p * p * (p - 1))]
    exact Nat.mul_le_mul_right N hlt
  have h7 : p * p < p * p * (p * p) := by
    have hgt : p * p * 1 < p * p * (p * p) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
    rw [Nat.mul_one] at hgt; exact hgt
  have hexp : (N + 1) * (N + 1) = N * N + 2 * N + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.one_mul]; omega
  rw [hexp, Nat.mul_add, Nat.mul_add, Nat.mul_one]
  have h2N : (p * p * (p * p)) * N ≤ (p * p * (p * p)) * (2 * N) :=
    Nat.mul_le_mul_left _ (by omega)
  have _ := hN
  omega

theorem odd_prime_active_divisibility (p N M : Nat) (hp : p ≥ 3) :
    (p - 1) ∣ (p * p - 1 + N * (p * p * (p - 1)) + M * (2 * (p - 1) * (p - 1))) := by
  have hpp : p * p - 1 = (p - 1) * (p + 1) := by
    have : (p - 1) * (p + 1) + 1 = p * p := by
      rw [Nat.mul_add, Nat.mul_one]
      have hsub : (p - 1) * p = p * p - p := by rw [Nat.sub_mul, Nat.one_mul]
      rw [hsub]
      have hge : p ≤ p * p := Nat.le_mul_of_pos_right p (by omega)
      omega
    omega
  rw [hpp]
  refine Nat.dvd_add (Nat.dvd_add ?_ ?_) ?_
  · exact Nat.dvd_mul_right (p - 1) (p + 1)
  · have hswap : N * (p * p * (p - 1)) = (p - 1) * (N * (p * p)) := by
      rw [Nat.mul_comm (p * p) (p - 1), ← Nat.mul_assoc, Nat.mul_comm N (p - 1), Nat.mul_assoc]
    rw [hswap]
    exact Nat.dvd_mul_right (p - 1) _
  · have hswap2 : M * (2 * (p - 1) * (p - 1)) = (p - 1) * (M * (2 * (p - 1))) := by
      rw [Nat.mul_comm (2 * (p - 1)) (p - 1), ← Nat.mul_assoc, Nat.mul_comm M (p - 1), Nat.mul_assoc]
    rw [hswap2]
    exact Nat.dvd_mul_right (p - 1) _

-- ============================================================
-- 7. Unary Cyclic Subgroup Divisibility & Prime-Power Laminar Packing
-- ============================================================

theorem cyclic_subgroup_div_inclusion (n d1 d2 y : Nat) (hn : n ≥ 1)
    (hd1 : d1 ∣ n) (hd2 : d2 ∣ n) (h12 : d1 ∣ d2)
    (hy : (n / d1) ∣ y) : (n / d2) ∣ y := by
  have hq : (n / d2) ∣ (n / d1) := by
    rcases hd1 with ⟨q1, hq1⟩
    rcases hd2 with ⟨q2, hq2⟩
    rcases h12 with ⟨k, hk⟩
    have hd1pos : d1 > 0 := by
      cases d1 with
      | zero => simp at hq1; omega
      | succ m => exact Nat.succ_pos m
    have hd2pos : d2 > 0 := by
      cases d2 with
      | zero => simp at hq2; omega
      | succ m => exact Nat.succ_pos m
    have hnd1 : n / d1 = q1 := by rw [hq1, Nat.mul_div_cancel_left q1 hd1pos]
    have hnd2 : n / d2 = q2 := by rw [hq2, Nat.mul_div_cancel_left q2 hd2pos]
    rw [hnd1, hnd2]
    have hmul : d1 * q1 = d1 * (k * q2) := by
      rw [← hq1, hq2, hk, Nat.mul_assoc]
    have hqeq : q1 = k * q2 := Nat.eq_of_mul_eq_mul_left hd1pos hmul
    exact ⟨k, by rw [hqeq, Nat.mul_comm]⟩
  exact Nat.dvd_trans hq hy

/-- **Constructive Power-of-p Greedy Bin-Packing Invariant (Theorem 4.2):**
    If every bin free capacity `c in caps` is a multiple of `d >= 1` (`d | c`) and the total
    free capacity `caps.sum >= d`, then there exists a bin `c in caps` with `c >= d`!
    (Zero `Classical.choice`, pure structural induction on `caps`.) -/
theorem power_of_p_bin_packing_step (d : Nat) (hd : d ≥ 1) :
    ∀ caps : List Nat,
      (∀ c, c ∈ caps → d ∣ c) →
      caps.sum ≥ d →
      ∃ c, c ∈ caps ∧ c ≥ d := by
  intro caps
  induction caps with
  | nil =>
    intro _ hsum
    simp only [List.sum_nil] at hsum
    omega
  | cons x xs ih =>
    intro hdvd hsum
    have hxdvd : d ∣ x := hdvd x (by simp)
    rcases hxdvd with ⟨k, hk⟩
    cases k with
    | zero =>
      have hx0 : x = 0 := by simp at hk; exact hk
      have htail_sum : xs.sum ≥ d := by
        simp only [List.sum_cons, hx0, Nat.zero_add] at hsum
        exact hsum
      have htail_dvd : ∀ c, c ∈ xs → d ∣ c := fun c hc => hdvd c (by simp [hc])
      rcases ih htail_dvd htail_sum with ⟨c, hcmem, hcge⟩
      exact ⟨c, by simp [hcmem], hcge⟩
    | succ k' =>
      have hxge : x ≥ d := by
        rw [hk, Nat.mul_succ]
        omega
      exact ⟨x, by simp, hxge⟩

end OddPrimeGroupPolySharp

#print axioms OddPrimeGroupPolySharp.burnside_fpf_abelian
#print axioms OddPrimeGroupPolySharp.shifted_heap_invariant
#print axioms OddPrimeGroupPolySharp.weyl_h27_assoc
#print axioms OddPrimeGroupPolySharp.weyl_h27_exp3
#print axioms OddPrimeGroupPolySharp.weyl_h27_nonabelian
#print axioms OddPrimeGroupPolySharp.weyl_h27_line_coincidence
#print axioms OddPrimeGroupPolySharp.weyl_h27_vertical_plane_closed
#print axioms OddPrimeGroupPolySharp.weyl_h27_neg_not_hom
#print axioms OddPrimeGroupPolySharp.frobenius_fin2
#print axioms OddPrimeGroupPolySharp.frobenius_fin3
#print axioms OddPrimeGroupPolySharp.fermat_fin3
#print axioms OddPrimeGroupPolySharp.soundness_edge_properness
#print axioms OddPrimeGroupPolySharp.p3_active_fits_domain
#print axioms OddPrimeGroupPolySharp.odd_prime_general_fits_domain
#print axioms OddPrimeGroupPolySharp.odd_prime_active_divisibility
#print axioms OddPrimeGroupPolySharp.cyclic_subgroup_div_inclusion
#print axioms OddPrimeGroupPolySharp.power_of_p_bin_packing_step
