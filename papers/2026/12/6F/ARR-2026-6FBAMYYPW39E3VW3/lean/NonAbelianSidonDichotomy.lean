/-
  Standalone zero-import, zero-sorry, zero-Classical.choice Lean 4.36.0 kernel for
  OV-77 (ARR-2026-6FBAMYYPW39E3VW3):
  Non-Abelian Sidon Sets in Finite Groups: Exact Involution Obstructions,
  Generalized Dihedral Collapse, Dicyclic Separation, and Complete Classification
  of Strict Product-Sidon-Trivial Groups.

  Seven public theorems (4 strictly zero-axiom, 3 using only [propext]; 0 Classical.choice):
    1. lsidon_iff_rsidon (Theorem 2.1(1): full universal predicate equivalence, 0 axioms)
    2. qsidon_forbids_involution_quotient (Theorem 2.1(2): full predicate obstruction, 0 axioms)
    3. psidon_square_injective (Theorem 2.1(3): full predicate square injectivity, 0 axioms)
    4. dih_qsidon_single_coset (Theorem 3.1(1): generalized dihedral Dih(H) collapse, [propext])
    5. spsidon_pair_iff_noncomm_and_distinct_squares (Theorem 5.1(1): full pair iff, 0 axioms)
    6. sp1_structure_theorems (Theorem 5.1 Steps 2-7: constant noncentral square,
       central exponent-2 law, and uniform commutator yx = xyc, [propext])
    7. q8_sidon_dichotomy_certified (in-kernel certification over q8Ops : GroupOps (Fin 8), [propext])
-/

namespace NonAbelianSidonDichotomy

/-- Abstract group interface (0 imports, 0 axioms). -/
structure GroupOps (G : Type) where
  one : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c : G, mul (mul a b) c = mul a (mul b c)
  one_mul   : ∀ a : G, mul one a = a
  mul_one   : ∀ a : G, mul a one = a
  mul_inv   : ∀ a : G, mul a (inv a) = one
  inv_mul   : ∀ a : G, mul (inv a) a = one

/-- Abstract abelian group interface for generalized dihedral groups Dih(H) = H x Bool. -/
structure AbGroupOps (H : Type) extends GroupOps H where
  mul_comm : ∀ a b : H, mul a b = mul b a

theorem mul_left_cancel {G : Type} (Gops : GroupOps G) {a b c : G}
    (h : Gops.mul a b = Gops.mul a c) : b = c := by
  have h1 := congrArg (Gops.mul (Gops.inv a)) h
  rw [← Gops.mul_assoc, ← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul, Gops.one_mul] at h1
  exact h1

theorem mul_right_cancel {G : Type} (Gops : GroupOps G) {a b c : G}
    (h : Gops.mul a c = Gops.mul b c) : a = b := by
  have h1 := congrArg (fun x => Gops.mul x (Gops.inv c)) h
  rw [Gops.mul_assoc, Gops.mul_assoc, Gops.mul_inv, Gops.mul_one, Gops.mul_one] at h1
  exact h1

theorem inv_unique {G : Type} (Gops : GroupOps G) {a b : G}
    (h : Gops.mul a b = Gops.one) : b = Gops.inv a := by
  have h1 : Gops.mul a b = Gops.mul a (Gops.inv a) := by rw [h, Gops.mul_inv]
  exact mul_left_cancel Gops h1

theorem inv_mul_rev {G : Type} (Gops : GroupOps G) (a b : G) :
    Gops.inv (Gops.mul a b) = Gops.mul (Gops.inv b) (Gops.inv a) := by
  apply (inv_unique Gops _).symm
  rw [Gops.mul_assoc, ← Gops.mul_assoc b (Gops.inv b), Gops.mul_inv, Gops.one_mul, Gops.mul_inv]

theorem inv_inv_eq {G : Type} (Gops : GroupOps G) (a : G) :
    Gops.inv (Gops.inv a) = a := by
  apply (inv_unique Gops (Gops.inv_mul a)).symm

/-- Universal Sidon predicates on an arbitrary subset A : G -> Prop of an abstract group G. -/
def IsLSidon {G : Type} (Gops : GroupOps G) (A : G → Prop) : Prop :=
  ∀ a b c d : G, A a → A b → A c → A d → a ≠ b → c ≠ d →
    Gops.mul a (Gops.inv b) = Gops.mul c (Gops.inv d) → a = c ∧ b = d

def IsRSidon {G : Type} (Gops : GroupOps G) (A : G → Prop) : Prop :=
  ∀ a b c d : G, A a → A b → A c → A d → a ≠ b → c ≠ d →
    Gops.mul (Gops.inv a) b = Gops.mul (Gops.inv c) d → a = c ∧ b = d

def IsPSidon {G : Type} (Gops : GroupOps G) (A : G → Prop) : Prop :=
  ∀ a b c d : G, A a → A b → A c → A d →
    Gops.mul a b = Gops.mul c d → (a = c ∧ b = d) ∨ (a = d ∧ b = c)

def IsSPSidon {G : Type} (Gops : GroupOps G) (A : G → Prop) : Prop :=
  ∀ a b c d : G, A a → A b → A c → A d →
    Gops.mul a b = Gops.mul c d → a = c ∧ b = d

def IsCentral {G : Type} (Gops : GroupOps G) (z : G) : Prop :=
  ∀ g : G, Gops.mul z g = Gops.mul g z

/-- Theorem 1 (0 axioms): Universal L-Sidon <-> R-Sidon Equivalence (Theorem 2.1(1)). -/
theorem lsidon_iff_rsidon {G : Type} [DecidableEq G] (Gops : GroupOps G) (A : G → Prop) :
    IsLSidon Gops A ↔ IsRSidon Gops A := by
  constructor
  · intro hL a b c d ha hb hc hd hab hcd hEq
    by_cases hca : c = a
    · subst hca
      exact ⟨rfl, mul_left_cancel Gops hEq⟩
    · by_cases hdb : d = b
      · subst hdb
        have h1 := mul_right_cancel Gops hEq
        have h2 := congrArg Gops.inv h1
        rw [inv_inv_eq, inv_inv_eq] at h2
        exact ⟨h2, rfl⟩
      · have h1 : Gops.mul c (Gops.inv a) = Gops.mul d (Gops.inv b) := by
          have s1 := congrArg (Gops.mul c) hEq
          rw [← Gops.mul_assoc c (Gops.inv c) d, Gops.mul_inv, Gops.one_mul] at s1
          have s2 := congrArg (fun x => Gops.mul x (Gops.inv b)) s1
          rw [Gops.mul_assoc c (Gops.mul (Gops.inv a) b) (Gops.inv b),
              Gops.mul_assoc (Gops.inv a) b (Gops.inv b), Gops.mul_inv, Gops.mul_one] at s2
          exact s2
        have hres := hL c a d b hc ha hd hb hca hdb h1
        exact False.elim (hcd hres.1)
  · intro hR a b c d ha hb hc hd hab hcd hEq
    by_cases hca : c = a
    · subst hca
      have h1 := mul_left_cancel Gops hEq
      have h2 := congrArg Gops.inv h1
      rw [inv_inv_eq, inv_inv_eq] at h2
      exact ⟨rfl, h2⟩
    · by_cases hdb : d = b
      · subst hdb
        exact ⟨mul_right_cancel Gops hEq, rfl⟩
      · have h1 : Gops.mul (Gops.inv c) a = Gops.mul (Gops.inv d) b := by
          have s1 := congrArg (Gops.mul (Gops.inv c)) hEq
          rw [← Gops.mul_assoc (Gops.inv c) c (Gops.inv d), Gops.inv_mul, Gops.one_mul] at s1
          have s2 := congrArg (fun x => Gops.mul x b) s1
          rw [Gops.mul_assoc (Gops.inv c) (Gops.mul a (Gops.inv b)) b,
              Gops.mul_assoc a (Gops.inv b) b, Gops.inv_mul, Gops.mul_one] at s2
          exact s2
        have hres := hR c a d b hc ha hd hb hca hdb h1
        exact False.elim (hcd hres.1)

/-- Theorem 2 (0 axioms): Universal Involution Obstruction for Q-Sidon Sets (Theorem 2.1(2)):
    No involution t (t^2 = 1) can appear as a non-diagonal quotient a b^{-1} (a != b) of a Q-Sidon set. -/
theorem qsidon_forbids_involution_quotient {G : Type} (Gops : GroupOps G) (A : G → Prop)
    (hQ : IsLSidon Gops A) (a b : G) (ha : A a) (hb : A b) (hab : a ≠ b) :
    Gops.mul (Gops.mul a (Gops.inv b)) (Gops.mul a (Gops.inv b)) ≠ Gops.one := by
  intro hsq
  have hinv_eq : Gops.mul a (Gops.inv b) = Gops.inv (Gops.mul a (Gops.inv b)) := inv_unique Gops hsq
  have hba : Gops.inv (Gops.mul a (Gops.inv b)) = Gops.mul b (Gops.inv a) := by
    rw [inv_mul_rev, inv_inv_eq]
  rw [hba] at hinv_eq
  have hres := hQ a b b a ha hb hb ha hab (fun h => hab h.symm) hinv_eq
  exact hab hres.1

/-- Theorem 3 (0 axioms): Universal Square-Fiber Injectivity for P-Sidon Sets (Theorem 2.1(3)):
    For any P-Sidon set A in any group G, a^2 = b^2 forces a = b. -/
theorem psidon_square_injective {G : Type} (Gops : GroupOps G) (A : G → Prop)
    (hP : IsPSidon Gops A) (a b : G) (ha : A a) (hb : A b)
    (hsq : Gops.mul a a = Gops.mul b b) : a = b := by
  rcases hP a a b b ha ha hb hb hsq with ⟨h1, _⟩ | ⟨h1, _⟩
  · exact h1
  · exact h1

/-- Generalized dihedral group Dih(H) = H x Bool with (h1, false)*(h2, b2) = (h1*h2, b2)
    and (h1, true)*(h2, b2) = (h1*h2^{-1}, !b2). -/
def dihOps {H : Type} (Hops : AbGroupOps H) : GroupOps (H × Bool) where
  one := (Hops.one, false)
  mul := fun ⟨h1, b1⟩ ⟨h2, b2⟩ =>
    if b1 then (Hops.mul h1 (Hops.inv h2), !b2) else (Hops.mul h1 h2, b2)
  inv := fun ⟨h, b⟩ =>
    if b then (h, true) else (Hops.inv h, false)
  mul_assoc := by
    intro ⟨a, b1⟩ ⟨b, b2⟩ ⟨c, b3⟩
    cases b1 <;> cases b2 <;> cases b3
    · simp only [Bool.false_eq_true, ↓reduceIte, Hops.mul_assoc]
    · simp only [Bool.false_eq_true, ↓reduceIte, Hops.mul_assoc]
    · simp only [Bool.false_eq_true, ↓reduceIte, Bool.not_false, Hops.mul_assoc]
    · simp only [Bool.false_eq_true, ↓reduceIte, Bool.not_true, Hops.mul_assoc]
    · simp only [↓reduceIte, Bool.not_false, Bool.false_eq_true, inv_mul_rev Hops.toGroupOps, Hops.mul_assoc]
      have hc : Hops.mul (Hops.inv c) (Hops.inv b) = Hops.mul (Hops.inv b) (Hops.inv c) := Hops.mul_comm _ _
      rw [hc]
    · simp only [↓reduceIte, Bool.not_true, Bool.not_false, Bool.false_eq_true, inv_mul_rev Hops.toGroupOps, Hops.mul_assoc]
      have hc : Hops.mul (Hops.inv c) (Hops.inv b) = Hops.mul (Hops.inv b) (Hops.inv c) := Hops.mul_comm _ _
      rw [hc]
    · simp only [↓reduceIte, Bool.not_true, Bool.not_false, Bool.false_eq_true,
        inv_mul_rev Hops.toGroupOps, inv_inv_eq Hops.toGroupOps, Hops.mul_assoc]
      have hcomm : Hops.mul (Hops.inv b) c = Hops.mul c (Hops.inv b) := Hops.mul_comm _ _
      rw [hcomm]
    · simp only [↓reduceIte, Bool.not_true, Bool.not_false, Bool.false_eq_true,
        inv_mul_rev Hops.toGroupOps, inv_inv_eq Hops.toGroupOps, Hops.mul_assoc]
      have hcomm : Hops.mul (Hops.inv b) c = Hops.mul c (Hops.inv b) := Hops.mul_comm _ _
      rw [hcomm]
  one_mul := by
    intro ⟨a, b⟩
    simp only [Bool.false_eq_true, ↓reduceIte, Hops.one_mul]
  mul_one := by
    intro ⟨a, b⟩
    cases b
    · simp only [Bool.false_eq_true, ↓reduceIte, Hops.mul_one]
    · have hone : Hops.inv Hops.one = Hops.one := (inv_unique Hops.toGroupOps (Hops.one_mul Hops.one)).symm
      simp only [↓reduceIte, Bool.not_false, hone, Hops.mul_one]
  mul_inv := by
    intro ⟨a, b⟩
    cases b
    · simp only [Bool.false_eq_true, ↓reduceIte, Hops.mul_inv]
    · simp only [↓reduceIte, Bool.not_true, Hops.mul_inv]
  inv_mul := by
    intro ⟨a, b⟩
    cases b
    · simp only [Bool.false_eq_true, ↓reduceIte, Hops.inv_mul]
    · simp only [↓reduceIte, Bool.not_true, Hops.mul_inv]

/-- Theorem 4 ([propext]): Generalized Dihedral Single-Coset Collapse (Theorem 3.1(1)):
    For ANY abelian group H, no Q-Sidon subset A of Dih(H) = H rtimes Z_2 can contain elements
    from both cosets H x {false} and H x {true}! -/
theorem dih_qsidon_single_coset {H : Type} (Hops : AbGroupOps H) (A : H × Bool → Prop)
    (hQ : IsLSidon (dihOps Hops) A) (h1 h2 : H)
    (ha : A (h1, false)) (hb : A (h2, true)) : False := by
  have hne : (h1, false) ≠ (h2, true) := by intro h; cases h
  have hno := qsidon_forbids_involution_quotient (dihOps Hops) A hQ (h1, false) (h2, true) ha hb hne
  apply hno
  change (dihOps Hops).mul ((dihOps Hops).mul (h1, false) (h2, true))
      ((dihOps Hops).mul (h1, false) (h2, true)) = (Hops.one, false)
  simp only [dihOps, Bool.false_eq_true, ↓reduceIte, Bool.not_true, Hops.mul_inv]

/-- Theorem 5 (0 axioms): Exact 2-Element SP-Sidon Biconditional (Theorem 5.1(1)):
    In any abstract group G, a 2-element set {x, y} (x != y) is strict ordered-product Sidon
    iff xy != yx and x^2 != y^2. -/
theorem spsidon_pair_iff_noncomm_and_distinct_squares {G : Type} (Gops : GroupOps G)
    (x y : G) (hxy : x ≠ y) :
    IsSPSidon Gops (fun g => g = x ∨ g = y) ↔
      (Gops.mul x y ≠ Gops.mul y x ∧ Gops.mul x x ≠ Gops.mul y y) := by
  constructor
  · intro hSP
    refine ⟨?_, ?_⟩
    · intro hcomm
      have hres := hSP x y y x (Or.inl rfl) (Or.inr rfl) (Or.inr rfl) (Or.inl rfl) hcomm
      exact hxy hres.1
    · intro hsq
      have hres := hSP x x y y (Or.inl rfl) (Or.inl rfl) (Or.inr rfl) (Or.inr rfl) hsq
      exact hxy hres.1
  · rintro ⟨hnc, hsq⟩ a b c d ha hb hc hd heq
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hc with rfl | rfl <;> rcases hd with rfl | rfl
    · exact ⟨rfl, rfl⟩
    · exact False.elim (hxy (mul_left_cancel Gops heq))
    · exact False.elim (hxy (mul_right_cancel Gops heq))
    · exact False.elim (hsq heq)
    · exact False.elim (hxy (mul_left_cancel Gops heq).symm)
    · exact ⟨rfl, rfl⟩
    · exact False.elim (hnc heq)
    · exact False.elim (hxy (mul_right_cancel Gops heq))
    · exact False.elim (hxy (mul_right_cancel Gops heq).symm)
    · exact False.elim (hnc heq.symm)
    · exact ⟨rfl, rfl⟩
    · exact False.elim (hxy (mul_left_cancel Gops heq))
    · exact False.elim (hsq heq.symm)
    · exact False.elim (hxy (mul_right_cancel Gops heq).symm)
    · exact False.elim (hxy (mul_left_cancel Gops heq).symm)
    · exact ⟨rfl, rfl⟩

/-- Theorem 6 ([propext]): Core Structural Engine of Theorem 5.1 (sigma_SP(G) = 1 Classification):
    In ANY abstract group G satisfying the SP-triviality condition (xy != yx -> x^2 = y^2):
      (a) Connectivity of the non-commuting graph: any two non-central elements x, y (witnessed by
          non-commuting partners w, u) have the EXACT SAME SQUARE x^2 = y^2;
      (b) Central exponent-2 law: every central element z satisfies z^2 = 1;
      (c) Uniform commutator law: for any non-commuting x, y with c := x^2 central and c^2 = 1,
          we have y * x = (x * y) * c! -/
theorem sp1_structure_theorems {G : Type} [DecidableEq G] (Gops : GroupOps G)
    (hsp : ∀ x y : G, Gops.mul x y ≠ Gops.mul y x → Gops.mul x x = Gops.mul y y) :
    (∀ x y w u : G, Gops.mul x w ≠ Gops.mul w x → Gops.mul y u ≠ Gops.mul u y →
      Gops.mul x x = Gops.mul y y) ∧
    (∀ x w z : G, Gops.mul x w ≠ Gops.mul w x → IsCentral Gops z →
      Gops.mul z z = Gops.one) ∧
    (∀ x y : G, Gops.mul x y ≠ Gops.mul y x →
      IsCentral Gops (Gops.mul x x) →
      Gops.mul (Gops.mul x x) (Gops.mul x x) = Gops.one →
      Gops.mul y x = Gops.mul (Gops.mul x y) (Gops.mul x x)) := by
  refine ⟨?_, ?_, ?_⟩
  · -- (a) Non-commuting graph connectivity => constant noncentral square
    intro x y w u hxw hyu
    by_cases hxy : Gops.mul x y = Gops.mul y x
    · by_cases hwy : Gops.mul w y = Gops.mul y w
      · by_cases hxu : Gops.mul x u = Gops.mul u x
        · -- Both uw and x, and uw and y, fail to commute!
          have huwx : Gops.mul (Gops.mul u w) x ≠ Gops.mul x (Gops.mul u w) := by
            intro h
            have h1 : Gops.mul u (Gops.mul w x) = Gops.mul u (Gops.mul x w) := by
              calc Gops.mul u (Gops.mul w x)
                  = Gops.mul (Gops.mul u w) x := (Gops.mul_assoc u w x).symm
                _ = Gops.mul x (Gops.mul u w) := h
                _ = Gops.mul (Gops.mul x u) w := (Gops.mul_assoc x u w).symm
                _ = Gops.mul (Gops.mul u x) w := by rw [hxu]
                _ = Gops.mul u (Gops.mul x w) := Gops.mul_assoc u x w
            exact hxw (mul_left_cancel Gops h1).symm
          have huwy : Gops.mul (Gops.mul u w) y ≠ Gops.mul y (Gops.mul u w) := by
            intro h
            have h1 : Gops.mul (Gops.mul u y) w = Gops.mul (Gops.mul y u) w := by
              calc Gops.mul (Gops.mul u y) w
                  = Gops.mul u (Gops.mul y w) := Gops.mul_assoc u y w
                _ = Gops.mul u (Gops.mul w y) := by rw [hwy]
                _ = Gops.mul (Gops.mul u w) y := (Gops.mul_assoc u w y).symm
                _ = Gops.mul y (Gops.mul u w) := h
                _ = Gops.mul (Gops.mul y u) w := (Gops.mul_assoc y u w).symm
            exact hyu (mul_right_cancel Gops h1).symm
          have hx_uw : Gops.mul x x = Gops.mul (Gops.mul u w) (Gops.mul u w) :=
            hsp x (Gops.mul u w) (fun h => huwx h.symm)
          have huw_y : Gops.mul (Gops.mul u w) (Gops.mul u w) = Gops.mul y y :=
            hsp (Gops.mul u w) y huwy
          exact Eq.trans hx_uw huw_y
        · exact Eq.trans (hsp x u hxu) (hsp u y (fun h => hyu h.symm))
      · exact Eq.trans (hsp x w hxw) (hsp w y hwy)
    · exact hsp x y hxy
  · -- (b) Central elements satisfy z^2 = 1
    intro x w z hxw hz
    have hxzw : Gops.mul (Gops.mul x z) w ≠ Gops.mul w (Gops.mul x z) := by
      intro h
      have h1 : Gops.mul (Gops.mul x w) z = Gops.mul (Gops.mul w x) z := by
        calc Gops.mul (Gops.mul x w) z
            = Gops.mul x (Gops.mul w z) := Gops.mul_assoc x w z
          _ = Gops.mul x (Gops.mul z w) := by rw [hz w]
          _ = Gops.mul (Gops.mul x z) w := (Gops.mul_assoc x z w).symm
          _ = Gops.mul w (Gops.mul x z) := h
          _ = Gops.mul (Gops.mul w x) z := (Gops.mul_assoc w x z).symm
      exact hxw (mul_right_cancel Gops h1)
    have hsq1 : Gops.mul (Gops.mul x z) (Gops.mul x z) = Gops.mul w w := hsp (Gops.mul x z) w hxzw
    have hsq2 : Gops.mul x x = Gops.mul w w := hsp x w hxw
    have hsq3 : Gops.mul (Gops.mul x z) (Gops.mul x z) = Gops.mul (Gops.mul x x) (Gops.mul z z) := by
      calc Gops.mul (Gops.mul x z) (Gops.mul x z)
          = Gops.mul x (Gops.mul z (Gops.mul x z)) := Gops.mul_assoc x z (Gops.mul x z)
        _ = Gops.mul x (Gops.mul (Gops.mul z x) z) := by rw [← Gops.mul_assoc z x z]
        _ = Gops.mul x (Gops.mul (Gops.mul x z) z) := by rw [hz x]
        _ = Gops.mul x (Gops.mul x (Gops.mul z z)) := by rw [Gops.mul_assoc x z z]
        _ = Gops.mul (Gops.mul x x) (Gops.mul z z) := (Gops.mul_assoc x x (Gops.mul z z)).symm
    have heq : Gops.mul (Gops.mul x x) (Gops.mul z z) = Gops.mul (Gops.mul x x) Gops.one := by
      rw [← hsq3, hsq1, ← hsq2, Gops.mul_one]
    exact mul_left_cancel Gops heq
  · -- (c) Uniform commutator: y * x = (x * y) * c
    intro x y hxy hc_cent hc2
    have hxy_x : Gops.mul (Gops.mul x y) x ≠ Gops.mul x (Gops.mul x y) := by
      intro h
      rw [Gops.mul_assoc] at h
      exact hxy (mul_left_cancel Gops h).symm
    have hxy2 : Gops.mul (Gops.mul x y) (Gops.mul x y) = Gops.mul x x := hsp (Gops.mul x y) x hxy_x
    have hy2 : Gops.mul y y = Gops.mul x x := (hsp x y hxy).symm
    -- Multiply (x*y)*(x*y) = c on left by x and right by y:
    -- x * ((x*y)*(x*y)) * y = (x*x) * (y*x) * (y*y) = c * (y*x) * c = (c*c) * (y*x) = y*x!
    -- RHS: x * c * y = (x*y) * c!
    have hlhs : Gops.mul (Gops.mul x (Gops.mul (Gops.mul x y) (Gops.mul x y))) y = Gops.mul y x := by
      calc Gops.mul (Gops.mul x (Gops.mul (Gops.mul x y) (Gops.mul x y))) y
          = Gops.mul (Gops.mul (Gops.mul x x) (Gops.mul y x)) (Gops.mul y y) := by
              simp only [Gops.mul_assoc]
        _ = Gops.mul (Gops.mul (Gops.mul x x) (Gops.mul y x)) (Gops.mul x x) := by rw [hy2]
        _ = Gops.mul (Gops.mul x x) (Gops.mul (Gops.mul y x) (Gops.mul x x)) := Gops.mul_assoc _ _ _
        _ = Gops.mul (Gops.mul x x) (Gops.mul (Gops.mul x x) (Gops.mul y x)) := by rw [hc_cent (Gops.mul y x)]
        _ = Gops.mul (Gops.mul (Gops.mul x x) (Gops.mul x x)) (Gops.mul y x) := (Gops.mul_assoc _ _ _).symm
        _ = Gops.mul Gops.one (Gops.mul y x) := by rw [hc2]
        _ = Gops.mul y x := Gops.one_mul _
    have hrhs : Gops.mul (Gops.mul x (Gops.mul x x)) y = Gops.mul (Gops.mul x y) (Gops.mul x x) := by
      calc Gops.mul (Gops.mul x (Gops.mul x x)) y
          = Gops.mul x (Gops.mul (Gops.mul x x) y) := Gops.mul_assoc _ _ _
        _ = Gops.mul x (Gops.mul y (Gops.mul x x)) := by rw [hc_cent y]
        _ = Gops.mul (Gops.mul x y) (Gops.mul x x) := (Gops.mul_assoc _ _ _).symm
    rw [← hlhs, hxy2, hrhs]

/-- Explicit Q_8 table on Fin 8: 0=+1, 1=-1, 2=+i, 3=-i, 4=+j, 5=-j, 6=+k, 7=-k. -/
def q8Mul (a b : Fin 8) : Fin 8 :=
  let ba := a.val / 2; let sa := a.val % 2
  let bb := b.val / 2; let sb := b.val % 2
  let (br, sr) :=
    match ba, bb with
    | 0, x => (x, 0) | x, 0 => (x, 0)
    | 1, 1 => (0, 1) | 1, 2 => (3, 0) | 1, 3 => (2, 1)
    | 2, 1 => (3, 1) | 2, 2 => (0, 1) | 2, 3 => (1, 0)
    | 3, 1 => (2, 0) | 3, 2 => (1, 1) | _, _ => (0, 1)
  ⟨(br * 2 + (sa + sb + sr) % 2) % 8, Nat.mod_lt _ (by decide)⟩

def q8Inv (a : Fin 8) : Fin 8 :=
  if a.val < 2 then a
  else if a.val % 2 = 0 then ⟨(a.val + 1) % 8, Nat.mod_lt _ (by decide)⟩
  else ⟨(a.val - 1) % 8, Nat.mod_lt _ (by decide)⟩

/-- Full GroupOps instance on Fin 8 realizing the quaternion group Q_8 (0 axioms). -/
def q8Ops : GroupOps (Fin 8) where
  one := ⟨0, by decide⟩
  mul := q8Mul
  inv := q8Inv
  mul_assoc := by decide
  one_mul := by decide
  mul_one := by decide
  mul_inv := by decide
  inv_mul := by decide

/-- Theorem 7 ([propext]): In-Kernel Certification of Q_8 Sidon Dichotomy over `q8Ops : GroupOps (Fin 8)`:
    (a) {1, i, j} = {0, 2, 4} satisfies `IsLSidon q8Ops` (hence sigma_Q(Q_8) >= 3);
    (b) Every square in `q8Ops` is +1 (0) or -1 (1) (so |Sq(Q_8)| = 2 => sigma_P(Q_8) <= 2);
    (c) Every non-commuting pair in `q8Ops` has identical squares (so sigma_SP(Q_8) = 1). -/
theorem q8_sidon_dichotomy_certified :
    IsLSidon q8Ops (fun a : Fin 8 => a.val = 0 ∨ a.val = 2 ∨ a.val = 4) ∧
    (∀ x : Fin 8, q8Ops.mul x x = ⟨0, by decide⟩ ∨ q8Ops.mul x x = ⟨1, by decide⟩) ∧
    (∀ x y : Fin 8, q8Ops.mul x y ≠ q8Ops.mul y x → q8Ops.mul x x = q8Ops.mul y y) := by
  dsimp [IsLSidon, q8Ops]
  decide

#print axioms lsidon_iff_rsidon
#print axioms qsidon_forbids_involution_quotient
#print axioms psidon_square_injective
#print axioms dih_qsidon_single_coset
#print axioms spsidon_pair_iff_noncomm_and_distinct_squares
#print axioms sp1_structure_theorems
#print axioms q8_sidon_dichotomy_certified

end NonAbelianSidonDichotomy
