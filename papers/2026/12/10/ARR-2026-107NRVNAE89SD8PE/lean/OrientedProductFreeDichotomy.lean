/-
  Standalone zero-import, zero-sorry, zero-Classical.choice Lean 4.36.0 kernel for
  OV-78 (ARR-2026-107NRVNAE89SD8PE):
  Oriented and Symmetric Product-Free Sets in Finite Groups: Universal Third-Order
  Coset Rigidity, Burnside Exponent-3 Collapse, Generalized Dihedral/Dicyclic
  Separation, and Asymptotic Density Dichotomies.

  Eight public abstract-group theorems (0 imports, 0 sorry, 0 Classical.choice):
    1. pf_disjoint_translate (Theorem 2.1(1): 1 notin S and S cap sS = empty)
    2. half_order_rigidity_subgroup (Theorem 2.1(1): if S is product-free with
       sS = G \ S for all s in S, then H = G \ S is a subgroup and S = S^{-1})
    3. inv_pf_three_sets_disjoint (Theorem 2.1(2): S, S^{-1}, s^{-1}S are pairwise
       disjoint for every oriented product-free S and s in S)
    4. third_order_rigidity_normal_subgroup (Theorem 2.1(2): if S is oriented
       product-free and H = G \ (S u S^{-1}) equals s^{-1}S = Ss^{-1} for all s in S,
       then H is a NORMAL subgroup of G)
    5. pullback_preserves_pf_sym_inv (Theorem 2.1(3): group homomorphism pullback
       preserves product-free, symmetric, and oriented predicates)
    6. sym_pf_zero_iff_exp_three (Theorem 3.1(1): a group G admits a nonempty symmetric
       product-free subset iff there exists g != 1 with g^3 != 1)
    7. dih_inv_pf_contained_in_base (Theorem 4.1(1): every oriented product-free subset
       of generalized dihedral Dih(H) = H rtimes Z_2 lies in H)
    8. dic_inv_pf_four_sets_disjoint (Theorem 4.1(2): all six pairwise disjointnesses of
       V, zV, vU, vU^{-1} in arbitrary AbGroupOps A with involution z for Dic(A))
-/

namespace OrientedProductFreeDichotomy

/-- Abstract group interface (0 imports, 0 axioms). -/
structure GroupOps (G : Type) where
  one : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c : G, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a : G, mul one a = a
  mul_one : ∀ a : G, mul a one = a
  mul_inv : ∀ a : G, mul a (inv a) = one
  inv_mul : ∀ a : G, mul (inv a) a = one

/-- Abstract abelian group interface extending GroupOps. -/
structure AbGroupOps (H : Type) extends GroupOps H where
  mul_comm : ∀ a b : H, mul a b = mul b a

/-- Basic derived group identities (private helpers, 0 axioms). -/
private theorem mul_left_cancel {G : Type} (Gops : GroupOps G) {a b c : G}
    (h : Gops.mul a b = Gops.mul a c) : b = c := by
  have h1 := congrArg (Gops.mul (Gops.inv a)) h
  rw [← Gops.mul_assoc, ← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul, Gops.one_mul] at h1
  exact h1

private theorem mul_right_cancel {G : Type} (Gops : GroupOps G) {a b c : G}
    (h : Gops.mul a c = Gops.mul b c) : a = b := by
  have h1 := congrArg (fun x => Gops.mul x (Gops.inv c)) h
  rw [Gops.mul_assoc, Gops.mul_assoc, Gops.mul_inv, Gops.mul_one, Gops.mul_one] at h1
  exact h1

private theorem inv_eq_of_mul_eq_one {G : Type} (Gops : GroupOps G) {a b : G}
    (h : Gops.mul a b = Gops.one) : Gops.inv a = b := by
  apply mul_left_cancel Gops (a := a)
  rw [Gops.mul_inv, h]

private theorem inv_inv {G : Type} (Gops : GroupOps G) (a : G) :
    Gops.inv (Gops.inv a) = a :=
  inv_eq_of_mul_eq_one Gops (Gops.inv_mul a)

private theorem inv_one {G : Type} (Gops : GroupOps G) :
    Gops.inv Gops.one = Gops.one :=
  inv_eq_of_mul_eq_one Gops (Gops.one_mul Gops.one)

private theorem inv_mul_rev {G : Type} (Gops : GroupOps G) (a b : G) :
    Gops.inv (Gops.mul a b) = Gops.mul (Gops.inv b) (Gops.inv a) := by
  apply inv_eq_of_mul_eq_one Gops
  calc Gops.mul (Gops.mul a b) (Gops.mul (Gops.inv b) (Gops.inv a))
      = Gops.mul a (Gops.mul (Gops.mul b (Gops.inv b)) (Gops.inv a)) := by
          rw [Gops.mul_assoc, ← Gops.mul_assoc b (Gops.inv b) (Gops.inv a)]
    _ = Gops.mul a (Gops.mul Gops.one (Gops.inv a)) := by rw [Gops.mul_inv]
    _ = Gops.mul a (Gops.inv a) := by rw [Gops.one_mul]
    _ = Gops.one := Gops.mul_inv a

/-- Core product-free predicates over an arbitrary abstract group `GroupOps G`. -/
def IsProductFree {G : Type} (Gops : GroupOps G) (S : G → Prop) : Prop :=
  ∀ a b : G, S a → S b → ¬ S (Gops.mul a b)

def IsSymmetric {G : Type} (Gops : GroupOps G) (S : G → Prop) : Prop :=
  ∀ a : G, S a → S (Gops.inv a)

def IsOriented {G : Type} (Gops : GroupOps G) (S : G → Prop) : Prop :=
  ∀ a : G, S a → ¬ S (Gops.inv a)

def IsSymPF {G : Type} (Gops : GroupOps G) (S : G → Prop) : Prop :=
  IsProductFree Gops S ∧ IsSymmetric Gops S

def IsInvPF {G : Type} (Gops : GroupOps G) (S : G → Prop) : Prop :=
  IsProductFree Gops S ∧ IsOriented Gops S

/-- Theorem 1: For any product-free set S and any s in S, 1 is not in S
    and S is disjoint from sS. -/
theorem pf_disjoint_translate {G : Type} (Gops : GroupOps G) (S : G → Prop)
    (hPF : IsProductFree Gops S) :
    (¬ S Gops.one) ∧ (∀ s t : G, S s → S t → ¬ S (Gops.mul s t)) := by
  refine ⟨?_, fun s t hs ht => hPF s t hs ht⟩
  intro h1
  have := hPF Gops.one Gops.one h1 h1
  rw [Gops.one_mul] at this
  exact this h1

/-- Theorem 2 (Half-Order Rigidity Algebraic Core, Theorem 2.1(1)):
    If S is decidable, product-free, nonempty (witness s0 in S), and every s in S
    satisfies sS = H := (G \ S), then H is a subgroup of G and S = S^{-1} automatically. -/
theorem half_order_rigidity_subgroup {G : Type} (Gops : GroupOps G) (S : G → Prop)
    [DecidablePred S]
    (hPF : IsProductFree Gops S) (s0 : G) (hs0 : S s0)
    (hSurj : ∀ s h : G, S s → ¬ S h → ∃ t : G, S t ∧ Gops.mul s t = h) :
    (¬ S Gops.one) ∧
    (∀ s h : G, S s → ¬ S h → S (Gops.mul s h)) ∧
    (∀ h1 h2 : G, ¬ S h1 → ¬ S h2 → ¬ S (Gops.mul h1 h2)) ∧
    (∀ h : G, ¬ S h → ¬ S (Gops.inv h)) ∧
    IsSymmetric Gops S := by
  have hone : ¬ S Gops.one := (pf_disjoint_translate Gops S hPF).1
  have hsH : ∀ s h : G, S s → ¬ S h → S (Gops.mul s h) := by
    intro s h hs hh
    by_cases hsh : S (Gops.mul s h)
    · exact hsh
    · rcases hSurj s (Gops.mul s h) hs hsh with ⟨t, ht, hst⟩
      have heq : t = h := mul_left_cancel Gops hst
      subst heq
      exact False.elim (hh ht)
  have hmul : ∀ h1 h2 : G, ¬ S h1 → ¬ S h2 → ¬ S (Gops.mul h1 h2) := by
    intro h1 h2 hh1 hh2
    rcases hSurj s0 h1 hs0 hh1 with ⟨t, ht, hst⟩
    have hth2 : S (Gops.mul t h2) := hsH t h2 ht hh2
    have hprod : Gops.mul s0 (Gops.mul t h2) = Gops.mul h1 h2 := by
      rw [← Gops.mul_assoc, hst]
    rw [← hprod]
    exact hPF s0 (Gops.mul t h2) hs0 hth2
  have hinv : ∀ h : G, ¬ S h → ¬ S (Gops.inv h) := by
    intro h hh hih
    have h1 := hsH (Gops.inv h) h hih hh
    rw [Gops.inv_mul] at h1
    exact hone h1
  have hsym : IsSymmetric Gops S := by
    intro a ha
    by_cases hia : S (Gops.inv a)
    · exact hia
    · have h2 := hinv (Gops.inv a) hia
      rw [inv_inv] at h2
      exact False.elim (h2 ha)
  exact ⟨hone, hsH, hmul, hinv, hsym⟩

/-- Theorem 3 (Universal Three-Set Pairwise Disjointness, Theorem 2.1(2)):
    For ANY oriented product-free set S in ANY group G and ANY s in S, the three sets
    S, S^{-1}, and s^{-1}S are pairwise disjoint (immediately forcing 3|S| <= |G|). -/
theorem inv_pf_three_sets_disjoint {G : Type} (Gops : GroupOps G) (S : G → Prop)
    (hInvPF : IsInvPF Gops S) (s : G) (hs : S s) :
    (∀ g : G, S g → ¬ S (Gops.inv g)) ∧
    (∀ t u : G, S t → S u → t ≠ Gops.mul (Gops.inv s) u) ∧
    (∀ t u : G, S t → S u → Gops.inv t ≠ Gops.mul (Gops.inv s) u) := by
  rcases hInvPF with ⟨hPF, hOri⟩
  refine ⟨hOri, ?_, ?_⟩
  · intro t u ht hu heq
    have h1 := congrArg (Gops.mul s) heq
    rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul] at h1
    exact hPF s t hs ht (h1 ▸ hu)
  · intro t u ht hu heq
    have h1 := congrArg (Gops.mul s) heq
    rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul] at h1
    have h2 := congrArg (fun x => Gops.mul x t) h1
    rw [Gops.mul_assoc, Gops.inv_mul, Gops.mul_one] at h2
    exact hPF u t hu ht (h2.symm ▸ hs)

/-- Private helper: right quotients u * s^{-1} of oriented product-free S lie in H = G \ (S u S^{-1}). -/
private theorem inv_pf_right_quot_in_H {G : Type} (Gops : GroupOps G) (S : G → Prop)
    (hInvPF : IsInvPF Gops S) {u s : G} (hu : S u) (hs : S s) :
    ¬ S (Gops.mul u (Gops.inv s)) ∧ ¬ S (Gops.inv (Gops.mul u (Gops.inv s))) := by
  refine ⟨?_, ?_⟩
  · intro hS
    have hprod : Gops.mul (Gops.mul u (Gops.inv s)) s = u := by
      rw [Gops.mul_assoc, Gops.inv_mul, Gops.mul_one]
    exact hInvPF.1 (Gops.mul u (Gops.inv s)) s hS hs (hprod.symm ▸ hu)
  · intro hSi
    have hinv_eq : Gops.inv (Gops.mul u (Gops.inv s)) = Gops.mul s (Gops.inv u) := by
      rw [inv_mul_rev, inv_inv]
    rw [hinv_eq] at hSi
    have hprod : Gops.mul (Gops.mul s (Gops.inv u)) u = s := by
      rw [Gops.mul_assoc, Gops.inv_mul, Gops.mul_one]
    exact hInvPF.1 (Gops.mul s (Gops.inv u)) u hSi hu (hprod.symm ▸ hs)

/-- Theorem 4 (Third-Order Coset Rigidity Algebraic Core, Theorem 2.1(2)):
    If S is decidable, oriented product-free, nonempty (s0 in S), H := G \ (S u S^{-1}),
    and every s in S satisfies s^{-1}S = H = Ss^{-1}, then H is a NORMAL subgroup of G! -/
theorem third_order_rigidity_normal_subgroup {G : Type} (Gops : GroupOps G) (S : G → Prop)
    [DecidablePred S]
    (hInvPF : IsInvPF Gops S) (s0 : G) (hs0 : S s0)
    (hLeftSurj : ∀ s h : G, S s → (¬ S h ∧ ¬ S (Gops.inv h)) →
      ∃ u : G, S u ∧ Gops.mul (Gops.inv s) u = h)
    (hRightSurj : ∀ s h : G, S s → (¬ S h ∧ ¬ S (Gops.inv h)) →
      ∃ u : G, S u ∧ Gops.mul u (Gops.inv s) = h) :
    let H := fun g : G => ¬ S g ∧ ¬ S (Gops.inv g)
    H Gops.one ∧
    (∀ s h : G, S s → H h → S (Gops.mul s h)) ∧
    (∀ s h : G, S s → H h → S (Gops.mul h s)) ∧
    (∀ h1 h2 : G, H h1 → H h2 → H (Gops.mul h1 h2)) ∧
    (∀ h : G, H h → H (Gops.inv h)) ∧
    (∀ g h : G, H h → H (Gops.mul (Gops.mul g h) (Gops.inv g))) := by
  intro H
  have h1S : ¬ S Gops.one := (pf_disjoint_translate Gops S hInvPF.1).1
  have hH1 : H Gops.one := ⟨h1S, by rw [inv_one]; exact h1S⟩
  have hHinv : ∀ h : G, H h → H (Gops.inv h) := by
    intro h ⟨h1, h2⟩
    exact ⟨h2, by rw [inv_inv]; exact h1⟩
  have hsH : ∀ s h : G, S s → H h → S (Gops.mul s h) := by
    intro s h hs hh
    rcases hLeftSurj s h hs hh with ⟨u, hu, heq⟩
    have hmul := congrArg (Gops.mul s) heq
    rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul] at hmul
    exact hmul ▸ hu
  have hHs : ∀ s h : G, S s → H h → S (Gops.mul h s) := by
    intro s h hs hh
    rcases hRightSurj s h hs hh with ⟨u, hu, heq⟩
    have hmul := congrArg (fun x => Gops.mul x s) heq
    rw [Gops.mul_assoc, Gops.inv_mul, Gops.mul_one] at hmul
    exact hmul ▸ hu
  have hLeftQuotH : ∀ s u : G, S s → S u → H (Gops.mul (Gops.inv s) u) := by
    intro s u hs hu
    have hdisj := inv_pf_three_sets_disjoint Gops S hInvPF s hs
    refine ⟨?_, ?_⟩
    · intro hS
      exact hdisj.2.1 (Gops.mul (Gops.inv s) u) u hS hu rfl
    · intro hSi
      have hrepr : Gops.inv (Gops.inv (Gops.mul (Gops.inv s) u)) = Gops.mul (Gops.inv s) u := inv_inv Gops _
      exact hdisj.2.2 (Gops.inv (Gops.mul (Gops.inv s) u)) u hSi hu hrepr
  have hHmul : ∀ h1 h2 : G, H h1 → H h2 → H (Gops.mul h1 h2) := by
    intro h1 h2 hh1 hh2
    rcases hLeftSurj s0 h1 hs0 hh1 with ⟨u, hu, heq⟩
    have huh2 : S (Gops.mul u h2) := hsH u h2 hu hh2
    have hrepr : Gops.mul h1 h2 = Gops.mul (Gops.inv s0) (Gops.mul u h2) := by
      rw [← heq, Gops.mul_assoc]
    rw [hrepr]
    exact hLeftQuotH s0 (Gops.mul u h2) hs0 huh2
  have hNorm : ∀ g h : G, H h → H (Gops.mul (Gops.mul g h) (Gops.inv g)) := by
    intro g h hh
    by_cases hg : S g
    · -- g in S -> g * h in S -> (g * h) * g^{-1} in H
      exact inv_pf_right_quot_in_H Gops S hInvPF (hsH g h hg hh) hg
    · by_cases hgi : S (Gops.inv g)
      · -- s := g^{-1} in S -> g * h * g^{-1} = s^{-1} * (h * s) in H
        have hhs : S (Gops.mul h (Gops.inv g)) := hHs (Gops.inv g) h hgi hh
        have hrepr : Gops.mul (Gops.mul g h) (Gops.inv g) =
            Gops.mul (Gops.inv (Gops.inv g)) (Gops.mul h (Gops.inv g)) := by
          rw [inv_inv, Gops.mul_assoc]
        rw [hrepr]
        exact hLeftQuotH (Gops.inv g) (Gops.mul h (Gops.inv g)) hgi hhs
      · -- g in H -> g * h * g^{-1} in H by subgroup closure
        exact hHmul (Gops.mul g h) (Gops.inv g) (hHmul g h ⟨hg, hgi⟩ hh) (hHinv g ⟨hg, hgi⟩)
  exact ⟨hH1, hsH, hHs, hHmul, hHinv, hNorm⟩

/-- Theorem 5 (Homomorphism Pullback Monotonicity, Theorem 2.1(3)):
    Pulling back along any group homomorphism preserves product-free, symmetric,
    and oriented predicates. -/
theorem pullback_preserves_pf_sym_inv {G Q : Type} (Gops : GroupOps G) (Qops : GroupOps Q)
    (phi : G → Q)
    (hMul : ∀ a b : G, phi (Gops.mul a b) = Qops.mul (phi a) (phi b))
    (hInv : ∀ a : G, phi (Gops.inv a) = Qops.inv (phi a))
    (T : Q → Prop) :
    (IsProductFree Qops T → IsProductFree Gops (fun g => T (phi g))) ∧
    (IsSymmetric Qops T → IsSymmetric Gops (fun g => T (phi g))) ∧
    (IsOriented Qops T → IsOriented Gops (fun g => T (phi g))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro hPF a b ha hb hab
    rw [hMul] at hab
    exact hPF (phi a) (phi b) ha hb hab
  · intro hSym a ha
    rw [hInv]
    exact hSym (phi a) ha
  · intro hOri a ha hia
    rw [hInv] at hia
    exact hOri (phi a) ha hia

/-- Theorem 6 (Exact Classification of mu_sym(G) = 0, Theorem 3.1(1)):
    An arbitrary abstract group G admits a nonempty symmetric product-free subset
    IF AND ONLY IF G has an element g != 1 with g^3 != 1 (equivalently exp(G) notin {1, 3}). -/
theorem sym_pf_zero_iff_exp_three {G : Type} [DecidableEq G] (Gops : GroupOps G) :
    (∃ S : G → Prop, (∃ x : G, S x) ∧ IsSymPF Gops S) ↔
      (∃ g : G, g ≠ Gops.one ∧ Gops.mul (Gops.mul g g) g ≠ Gops.one) := by
  constructor
  · rintro ⟨S, ⟨x, hx⟩, ⟨hPF, hSym⟩⟩
    refine ⟨x, ?_, ?_⟩
    · intro h1
      subst h1
      exact (pf_disjoint_translate Gops S hPF).1 hx
    · intro h3
      have hsq : Gops.mul x x = Gops.inv x := by
        apply mul_right_cancel Gops (c := x)
        rw [h3, Gops.inv_mul]
      have hinvx : S (Gops.inv x) := hSym x hx
      rw [← hsq] at hinvx
      exact hPF x x hx hx hinvx
  · rintro ⟨g, hg1, hg3⟩
    -- Take S := {g, g^{-1}}!
    refine ⟨fun x => x = g ∨ x = Gops.inv g, ⟨g, Or.inl rfl⟩, ?_, ?_⟩
    · -- IsProductFree
      intro a b ha hb hab
      have hmul_one_inv : ∀ y : G, Gops.mul y y = y → y = Gops.one := by
        intro y hy
        apply mul_left_cancel Gops (a := y)
        rw [hy, Gops.mul_one]
      have hinv_ne_one : Gops.inv g ≠ Gops.one := by
        intro hi
        have h := congrArg (Gops.mul g) hi
        rw [Gops.mul_inv, Gops.mul_one] at h
        exact hg1 h.symm
      rcases ha with ha | ha <;> rcases hb with hb | hb <;> rw [ha, hb] at hab
      · -- g * g in {g, g^{-1}}
        rcases hab with h1 | h2
        · exact hg1 (hmul_one_inv g h1)
        · have h := congrArg (fun x => Gops.mul x g) h2
          rw [Gops.inv_mul] at h
          exact hg3 h
      · -- g * g^{-1} = 1
        rw [Gops.mul_inv] at hab
        rcases hab with h1 | h2
        · exact hg1 h1.symm
        · exact hinv_ne_one h2.symm
      · -- g^{-1} * g = 1
        rw [Gops.inv_mul] at hab
        rcases hab with h1 | h2
        · exact hg1 h1.symm
        · exact hinv_ne_one h2.symm
      · -- g^{-1} * g^{-1} in {g, g^{-1}}
        rcases hab with h1 | h2
        · have h := congrArg (Gops.mul g) h1
          rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul] at h
          have h' := congrArg (Gops.mul g) h
          rw [Gops.mul_inv, ← Gops.mul_assoc] at h'
          exact hg3 h'.symm
        · exact hinv_ne_one (hmul_one_inv (Gops.inv g) h2)
    · -- IsSymmetric
      intro a ha
      rcases ha with rfl | rfl
      · exact Or.inr rfl
      · rw [inv_inv]; exact Or.inl rfl

/-- Generalized dihedral group Dih(H) = H x Bool with (h1, false) = h1, (h2, true) = s*h2. -/
def dihOps {H : Type} (Hops : AbGroupOps H) : GroupOps (H × Bool) where
  one := (Hops.one, false)
  mul := fun ⟨a, ba⟩ ⟨b, bb⟩ =>
    if ba then (Hops.mul a (Hops.inv b), !bb)
    else (Hops.mul a b, bb)
  inv := fun ⟨a, b⟩ =>
    if b then (a, true) else (Hops.inv a, false)
  mul_assoc := by
    intro ⟨a, ba⟩ ⟨b, bb⟩ ⟨c, bc⟩
    cases ba <;> cases bb <;> cases bc <;>
    simp only [Bool.false_eq_true, ↓reduceIte, Bool.not_false, Bool.not_true, Prod.mk.injEq, and_true]
    · exact Hops.mul_assoc a b c
    · exact Hops.mul_assoc a b c
    · exact Hops.mul_assoc a b (Hops.inv c)
    · exact Hops.mul_assoc a b (Hops.inv c)
    · rw [inv_mul_rev Hops.toGroupOps, Hops.mul_comm (Hops.inv c), Hops.mul_assoc]
    · rw [inv_mul_rev Hops.toGroupOps, Hops.mul_comm (Hops.inv c), Hops.mul_assoc]
    · rw [inv_mul_rev Hops.toGroupOps, inv_inv Hops.toGroupOps, Hops.mul_comm c, Hops.mul_assoc]
    · rw [inv_mul_rev Hops.toGroupOps, inv_inv Hops.toGroupOps, Hops.mul_comm c, Hops.mul_assoc]
  one_mul := by
    intro ⟨a, b⟩
    simp only [Bool.false_eq_true, ↓reduceIte, Hops.one_mul]
  mul_one := by
    intro ⟨a, b⟩
    cases b
    · simp only [Bool.false_eq_true, ↓reduceIte, Hops.mul_one]
    · simp only [↓reduceIte, Bool.not_false, inv_one Hops.toGroupOps, Hops.mul_one]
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

/-- Theorem 7 (Generalized Dihedral Oriented Collapse, Theorem 4.1(1)):
    For ANY abstract abelian group H, no oriented product-free subset S of Dih(H)
    can contain any reflection (h, true) in sH! Hence S is contained in H. -/
theorem dih_inv_pf_contained_in_base {H : Type} (Hops : AbGroupOps H) (S : H × Bool → Prop)
    (hInvPF : IsInvPF (dihOps Hops) S) (h : H) : ¬ S (h, true) := by
  intro ht
  have hinv := hInvPF.2 (h, true) ht
  exact hinv ht

/-- Generalized dicyclic group Dic(A, z) = A x Bool with z in A satisfying z^2 = 1:
    (a, false) = a, (a, true) = a*x, where x^2 = z and x*a = a^{-1}*x. -/
def dicOps {A : Type} (Aops : AbGroupOps A) (z : A) (hz2 : Aops.mul z z = Aops.one) :
    GroupOps (A × Bool) where
  one := (Aops.one, false)
  mul := fun ⟨a, ba⟩ ⟨b, bb⟩ =>
    if ba then
      if bb then (Aops.mul (Aops.mul a (Aops.inv b)) z, false)
      else (Aops.mul a (Aops.inv b), true)
    else
      (Aops.mul a b, bb)
  inv := fun ⟨a, b⟩ =>
    if b then (Aops.mul z a, true) else (Aops.inv a, false)
  mul_assoc := by
    intro ⟨a, ba⟩ ⟨b, bb⟩ ⟨c, bc⟩
    have hz_inv : Aops.inv z = z := inv_eq_of_mul_eq_one Aops.toGroupOps hz2
    cases ba <;> cases bb <;> cases bc <;>
    simp only [Bool.false_eq_true, ↓reduceIte, Prod.mk.injEq, and_true]
    · exact Aops.mul_assoc a b c
    · exact Aops.mul_assoc a b c
    · exact Aops.mul_assoc a b (Aops.inv c)
    · rw [Aops.mul_assoc, Aops.mul_assoc, Aops.mul_assoc]
    · rw [inv_mul_rev Aops.toGroupOps, Aops.mul_comm (Aops.inv c), Aops.mul_assoc]
    · rw [inv_mul_rev Aops.toGroupOps, Aops.mul_comm (Aops.inv c), Aops.mul_assoc, Aops.mul_assoc, Aops.mul_assoc, Aops.mul_assoc]
    · rw [inv_mul_rev Aops.toGroupOps, inv_inv Aops.toGroupOps, Aops.mul_comm c,
          Aops.mul_assoc, Aops.mul_assoc, Aops.mul_comm z c, Aops.mul_assoc, Aops.mul_assoc]
    · rw [inv_mul_rev Aops.toGroupOps, inv_mul_rev Aops.toGroupOps, inv_inv Aops.toGroupOps, hz_inv]
      calc Aops.mul (Aops.mul (Aops.mul a (Aops.inv b)) z) c
          = Aops.mul a (Aops.mul (Aops.inv b) (Aops.mul z c)) := by
              rw [Aops.mul_assoc, Aops.mul_assoc]
        _ = Aops.mul a (Aops.mul z (Aops.mul c (Aops.inv b))) := by
              rw [Aops.mul_comm z c, ← Aops.mul_assoc (Aops.inv b) c z,
                  Aops.mul_comm (Aops.inv b) c, Aops.mul_comm (Aops.mul c (Aops.inv b)) z]
  one_mul := by
    intro ⟨a, b⟩
    simp only [Bool.false_eq_true, ↓reduceIte, Aops.one_mul]
  mul_one := by
    intro ⟨a, b⟩
    cases b
    · simp only [Bool.false_eq_true, ↓reduceIte, Aops.mul_one]
    · simp only [↓reduceIte, Bool.false_eq_true, inv_one Aops.toGroupOps, Aops.mul_one]
  mul_inv := by
    intro ⟨a, b⟩
    cases b
    · simp only [Bool.false_eq_true, ↓reduceIte, Aops.mul_inv]
    · simp only [↓reduceIte, Prod.mk.injEq, and_true]
      have hz_inv : Aops.inv z = z := inv_eq_of_mul_eq_one Aops.toGroupOps hz2
      rw [inv_mul_rev Aops.toGroupOps, hz_inv]
      calc Aops.mul (Aops.mul a (Aops.mul (Aops.inv a) z)) z
          = Aops.mul (Aops.mul (Aops.mul a (Aops.inv a)) z) z := by rw [← Aops.mul_assoc a (Aops.inv a) z]
        _ = Aops.mul z z := by rw [Aops.mul_inv, Aops.one_mul]
        _ = Aops.one := hz2
  inv_mul := by
    intro ⟨a, b⟩
    cases b
    · simp only [Bool.false_eq_true, ↓reduceIte, Aops.inv_mul]
    · simp only [↓reduceIte, Prod.mk.injEq, and_true]
      calc Aops.mul (Aops.mul (Aops.mul z a) (Aops.inv a)) z
          = Aops.mul (Aops.mul z (Aops.mul a (Aops.inv a))) z := by rw [Aops.mul_assoc z a (Aops.inv a)]
        _ = Aops.mul z z := by rw [Aops.mul_inv, Aops.mul_one]
        _ = Aops.one := hz2

/-- Theorem 8 (Generalized Dicyclic Four-Set Pairwise Disjointness Engine, Theorem 4.1(2)):
    For ANY abstract abelian group A with involution z (z^2 = 1), ANY oriented product-free
    subset S = U u Vx of Dic(A, z), and ANY v in V (i.e. S (v, true)), ALL SIX pairwise
    intersections among the four subsets V, zV, vU, vU^{-1} of A are EMPTY!
    (Immediately forcing 2|V| + 2|U| <= |A|, hence |S| = |U| + |V| <= |A|/2 = |Dic(A,z)|/4!) -/
theorem dic_inv_pf_four_sets_disjoint {A : Type} (Aops : AbGroupOps A) (z : A)
    (hz2 : Aops.mul z z = Aops.one) (S : A × Bool → Prop)
    (hInvPF : IsInvPF (dicOps Aops z hz2) S) (v : A) (hv : S (v, true)) :
    let U := fun a : A => S (a, false)
    let V := fun a : A => S (a, true)
    -- (1) V cap zV = empty
    (∀ a : A, V a → ¬ V (Aops.mul z a)) ∧
    -- (2) V cap vU = empty
    (∀ u : A, U u → ¬ V (Aops.mul v u)) ∧
    -- (3) V cap vU^{-1} = empty
    (∀ u : A, U u → ¬ V (Aops.mul v (Aops.inv u))) ∧
    -- (4) zV cap vU = empty
    (∀ v' u : A, V v' → U u → Aops.mul z v' ≠ Aops.mul v u) ∧
    -- (5) zV cap vU^{-1} = empty
    (∀ v' u : A, V v' → U u → Aops.mul z v' ≠ Aops.mul v (Aops.inv u)) ∧
    -- (6) vU cap vU^{-1} = empty
    (∀ u1 u2 : A, U u1 → U u2 → Aops.mul v u1 ≠ Aops.mul v (Aops.inv u2)) := by
  intro U V
  rcases hInvPF with ⟨hPF, hOri⟩
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (1) V cap zV = empty: (a, true)^{-1} = (z*a, true)
    intro a ha
    exact hOri (a, true) ha
  · -- (2) V cap vU = empty: (u, false) * (v, true) = (u*v, true) = (v*u, true)
    intro u hu hvu
    have hprod := hPF (u, false) (v, true) hu hv
    change ¬ S (Aops.mul u v, true) at hprod
    rw [Aops.mul_comm u v] at hprod
    exact hprod hvu
  · -- (3) V cap vU^{-1} = empty: (v, true) * (u, false) = (v*u^{-1}, true)
    intro u hu hvui
    exact hPF (v, true) (u, false) hv hu hvui
  · -- (4) zV cap vU = empty: z*v' = v*u => (v'*v^{-1}*z) = u => (v', true)*(v, true) = (u, false)
    intro v' u hv' hu heq
    have hprod := hPF (v', true) (v, true) hv' hv
    change ¬ S (Aops.mul (Aops.mul v' (Aops.inv v)) z, false) at hprod
    have hcalc : Aops.mul (Aops.mul v' (Aops.inv v)) z = u := by
      calc Aops.mul (Aops.mul v' (Aops.inv v)) z
          = Aops.mul (Aops.mul z v') (Aops.inv v) := by
              rw [Aops.mul_comm (Aops.mul v' (Aops.inv v)) z, ← Aops.mul_assoc]
        _ = Aops.mul (Aops.mul v u) (Aops.inv v) := by rw [heq]
        _ = Aops.mul u (Aops.mul v (Aops.inv v)) := by
              rw [Aops.mul_comm v u, Aops.mul_assoc]
        _ = u := by rw [Aops.mul_inv, Aops.mul_one]
    rw [hcalc] at hprod
    exact hprod hu
  · -- (5) zV cap vU^{-1} = empty: z*v' = v*u^{-1} => v*(v')^{-1}*z = u => (v, true)*(v', true) = (u, false)
    intro v' u hv' hu heq
    have hprod := hPF (v, true) (v', true) hv hv'
    change ¬ S (Aops.mul (Aops.mul v (Aops.inv v')) z, false) at hprod
    have hcalc : Aops.mul (Aops.mul v (Aops.inv v')) z = u := by
      have h1 : Aops.mul z (Aops.mul v' u) = v := by
        calc Aops.mul z (Aops.mul v' u)
            = Aops.mul (Aops.mul z v') u := (Aops.mul_assoc z v' u).symm
          _ = Aops.mul (Aops.mul v (Aops.inv u)) u := by rw [heq]
          _ = v := by rw [Aops.mul_assoc, Aops.inv_mul, Aops.mul_one]
      have h2 : Aops.mul v (Aops.inv v') = Aops.mul z u := by
        calc Aops.mul v (Aops.inv v')
            = Aops.mul (Aops.mul z (Aops.mul v' u)) (Aops.inv v') := by rw [h1]
          _ = Aops.mul z (Aops.mul (Aops.mul u v') (Aops.inv v')) := by
                rw [Aops.mul_assoc, Aops.mul_comm v' u]
          _ = Aops.mul z (Aops.mul u (Aops.mul v' (Aops.inv v'))) := by
                rw [Aops.mul_assoc u v' (Aops.inv v')]
          _ = Aops.mul z u := by rw [Aops.mul_inv, Aops.mul_one]
      calc Aops.mul (Aops.mul v (Aops.inv v')) z
          = Aops.mul (Aops.mul z u) z := by rw [h2]
        _ = Aops.mul u (Aops.mul z z) := by rw [Aops.mul_comm z u, Aops.mul_assoc]
        _ = u := by rw [hz2, Aops.mul_one]
    rw [hcalc] at hprod
    exact hprod hu
  · -- (6) vU cap vU^{-1} = empty: v*u1 = v*u2^{-1} => u1 = u2^{-1}, contradicting IsOriented!
    intro u1 u2 hu1 hu2 heq
    have h1 := mul_left_cancel Aops.toGroupOps heq
    have h2 := hOri (u2, false) hu2
    change ¬ S (Aops.inv u2, false) at h2
    rw [← h1] at h2
    exact h2 hu1

#print axioms pf_disjoint_translate
#print axioms half_order_rigidity_subgroup
#print axioms inv_pf_three_sets_disjoint
#print axioms third_order_rigidity_normal_subgroup
#print axioms pullback_preserves_pf_sym_inv
#print axioms sym_pf_zero_iff_exp_three
#print axioms dih_inv_pf_contained_in_base
#print axioms dic_inv_pf_four_sets_disjoint

end OrientedProductFreeDichotomy
