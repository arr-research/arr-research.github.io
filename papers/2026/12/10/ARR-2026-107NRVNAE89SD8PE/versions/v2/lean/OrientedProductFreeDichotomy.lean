/-
  Standalone zero-import, zero-sorry, zero-Classical.choice Lean 4.36.0 kernel for
  OV-78 (ARR-2026-107NRVNAE89SD8PE, v2):
  Oriented and Symmetric Product-Free Sets in Finite Groups: Exact Third-Order
  Rigidity, Burnside Collapse, Generalized Dihedral/Dicyclic Separation, and
  Benchmark Density Families.

  All 8 original v1 abstract-group theorems are preserved verbatim, and extended with
  a complete zero-Classical.choice finite-cardinality engine over `Fin n` (`cardFin`) plus
  end-to-end finite-group proofs closing every cardinality step without external
  surjectivity hypotheses (22 public theorems total: 12 strictly zero-axiom, 10 using
  only `[propext]`, 0 `Classical.choice`, 0 `Quot.sound`, 0 `sorry`):

  Part I — Abstract group theorems (8 theorems, v1 preserved + 1 new):
    1. pf_disjoint_translate
    2. half_order_rigidity_subgroup
    3. inv_pf_three_sets_disjoint
    4. third_order_rigidity_normal_subgroup
    5. pullback_preserves_pf_sym_inv
    6. sym_pf_zero_iff_exp_three
    7. inv_pf_zero_iff_exp_le_two
    8. dih_inv_pf_contained_in_base
    9. dic_inv_pf_four_sets_disjoint

  Part II — Finite-cardinality library over `Fin n` (6 theorems):
   10. cardFin_bijection
   11. cardFin_disjoint_add
   12. cardFin_three_disjoint_le
   13. cardFin_four_disjoint_le
   14. cardFin_two_compl_eq_of_sum_eq
   15. cardFin_compl_eq_of_sum_eq

  Part III — End-to-end finite-group theorems on `GroupOps (Fin n)` (7 theorems):
   16. mu_le_div_two
   17. half_order_rigidity_end_to_end
   18. mu_inv_le_div_three
   19. third_order_rigidity_end_to_end
   20. involution_pair_bound
   21. dih_inv_pf_card_le_div_six
   22. dic_inv_pf_card_le_half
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

/- ============================================================================
   PART I: ABSTRACT-GROUP STRUCTURAL THEOREMS
   ============================================================================ -/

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
    · exact inv_pf_right_quot_in_H Gops S hInvPF (hsH g h hg hh) hg
    · by_cases hgi : S (Gops.inv g)
      · have hhs : S (Gops.mul h (Gops.inv g)) := hHs (Gops.inv g) h hgi hh
        have hrepr : Gops.mul (Gops.mul g h) (Gops.inv g) =
            Gops.mul (Gops.inv (Gops.inv g)) (Gops.mul h (Gops.inv g)) := by
          rw [inv_inv, Gops.mul_assoc]
        rw [hrepr]
        exact hLeftQuotH (Gops.inv g) (Gops.mul h (Gops.inv g)) hgi hhs
      · exact hHmul (Gops.mul g h) (Gops.inv g) (hHmul g h ⟨hg, hgi⟩ hh) (hHinv g ⟨hg, hgi⟩)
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
    refine ⟨fun x => x = g ∨ x = Gops.inv g, ⟨g, Or.inl rfl⟩, ?_, ?_⟩
    · intro a b ha hb hab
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
      · rcases hab with h1 | h2
        · exact hg1 (hmul_one_inv g h1)
        · have h := congrArg (fun x => Gops.mul x g) h2
          rw [Gops.inv_mul] at h
          exact hg3 h
      · rw [Gops.mul_inv] at hab
        rcases hab with h1 | h2
        · exact hg1 h1.symm
        · exact hinv_ne_one h2.symm
      · rw [Gops.inv_mul] at hab
        rcases hab with h1 | h2
        · exact hg1 h1.symm
        · exact hinv_ne_one h2.symm
      · rcases hab with h1 | h2
        · have h := congrArg (Gops.mul g) h1
          rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul] at h
          have h' := congrArg (Gops.mul g) h
          rw [Gops.mul_inv, ← Gops.mul_assoc] at h'
          exact hg3 h'.symm
        · exact hinv_ne_one (hmul_one_inv (Gops.inv g) h2)
    · intro a ha
      rcases ha with rfl | rfl
      · exact Or.inr rfl
      · rw [inv_inv]; exact Or.inl rfl

/-- Theorem 7 (Exact Classification of mu_inv(G) = 0, Theorem 3.1(3)):
    An arbitrary abstract group G admits a nonempty oriented product-free subset
    IF AND ONLY IF G has an element g with g^2 != 1 (so mu_inv(G) = 0 <-> exp(G) <= 2). -/
theorem inv_pf_zero_iff_exp_le_two {G : Type} (Gops : GroupOps G) :
    (∃ S : G → Prop, (∃ x : G, S x) ∧ IsInvPF Gops S) ↔
      (∃ g : G, Gops.mul g g ≠ Gops.one) := by
  constructor
  · rintro ⟨S, ⟨x, hx⟩, ⟨_, hOri⟩⟩
    refine ⟨x, ?_⟩
    intro hx2
    have hinv : Gops.inv x = x := inv_eq_of_mul_eq_one Gops hx2
    have hno := hOri x hx
    rw [hinv] at hno
    exact hno hx
  · rintro ⟨g, hg2⟩
    refine ⟨fun x => x = g, ⟨g, rfl⟩, ?_, ?_⟩
    · intro a b ha hb hab
      rw [ha, hb] at hab
      have hg1 : g = Gops.one := by
        apply mul_left_cancel Gops (a := g)
        rw [hab, Gops.mul_one]
      rw [hg1, Gops.one_mul] at hg2
      exact hg2 rfl
    · intro a ha hia
      rw [ha] at hia
      have hsq : Gops.mul g g = Gops.one := by
        calc Gops.mul g g = Gops.mul g (Gops.inv g) := by rw [hia]
          _ = Gops.one := Gops.mul_inv g
      exact hg2 hsq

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

/-- Theorem 8 (Generalized Dihedral Oriented Collapse, Theorem 4.1(1)):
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

/-- Theorem 9 (Generalized Dicyclic Four-Set Pairwise Disjointness Engine, Theorem 4.1(2)):
    For ANY abstract abelian group A with involution z (z^2 = 1), ANY oriented product-free
    subset S = U u Vx of Dic(A, z), and ANY v in V (i.e. S (v, true)), ALL SIX pairwise
    intersections among the four subsets V, zV, vU, vU^{-1} of A are EMPTY! -/
theorem dic_inv_pf_four_sets_disjoint {A : Type} (Aops : AbGroupOps A) (z : A)
    (hz2 : Aops.mul z z = Aops.one) (S : A × Bool → Prop)
    (hInvPF : IsInvPF (dicOps Aops z hz2) S) (v : A) (hv : S (v, true)) :
    let U := fun a : A => S (a, false)
    let V := fun a : A => S (a, true)
    (∀ a : A, V a → ¬ V (Aops.mul z a)) ∧
    (∀ u : A, U u → ¬ V (Aops.mul v u)) ∧
    (∀ u : A, U u → ¬ V (Aops.mul v (Aops.inv u))) ∧
    (∀ v' u : A, V v' → U u → Aops.mul z v' ≠ Aops.mul v u) ∧
    (∀ v' u : A, V v' → U u → Aops.mul z v' ≠ Aops.mul v (Aops.inv u)) ∧
    (∀ u1 u2 : A, U u1 → U u2 → Aops.mul v u1 ≠ Aops.mul v (Aops.inv u2)) := by
  intro U V
  rcases hInvPF with ⟨hPF, hOri⟩
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro a ha
    exact hOri (a, true) ha
  · intro u hu hvu
    have hprod := hPF (u, false) (v, true) hu hv
    change ¬ S (Aops.mul u v, true) at hprod
    rw [Aops.mul_comm u v] at hprod
    exact hprod hvu
  · intro u hu hvui
    exact hPF (v, true) (u, false) hv hu hvui
  · intro v' u hv' hu heq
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
  · intro v' u hv' hu heq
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
  · intro u1 u2 hu1 hu2 heq
    have h1 := mul_left_cancel Aops.toGroupOps heq
    have h2 := hOri (u2, false) hu2
    change ¬ S (Aops.inv u2, false) at h2
    rw [← h1] at h2
    exact h2 hu1

/- ============================================================================
   PART II: ZERO-CLASSICAL.CHOICE FINITE-CARDINALITY ENGINE OVER `Fin n`
   ============================================================================ -/

/-- Branch-free Bool-to-Nat conversion avoiding dependent Decidable motives. -/
private def boolToNat : Bool → Nat
  | true => 1
  | false => 0

/-- Auxiliary prefix count of `P : Fin n → Bool` on `{0, ..., k - 1}` for `k ≤ n`. -/
def cardFinAux {n : Nat} (P : Fin n → Bool) : (k : Nat) → k ≤ n → Nat
  | 0, _ => 0
  | k + 1, hk => cardFinAux P k (Nat.le_of_succ_le hk) + boolToNat (P ⟨k, hk⟩)

/-- Exact finite cardinality `|{x : Fin n | P x = true}|` (0 imports, 0 axioms). -/
def cardFin {n : Nat} (P : Fin n → Bool) : Nat :=
  cardFinAux P n (Nat.le_refl n)

private theorem cardFinAux_congr {n : Nat} (P Q : Fin n → Bool)
    (h : ∀ x : Fin n, P x = Q x) :
    ∀ (k : Nat) (hk : k ≤ n), cardFinAux P k hk = cardFinAux Q k hk
  | 0, _ => rfl
  | k + 1, hk => by
    dsimp [cardFinAux]
    rw [h ⟨k, hk⟩, cardFinAux_congr P Q h k (Nat.le_of_succ_le hk)]

private theorem cardFin_congr {n : Nat} (P Q : Fin n → Bool)
    (h : ∀ x : Fin n, P x = Q x) : cardFin P = cardFin Q :=
  cardFinAux_congr P Q h n (Nat.le_refl n)

private theorem cardFinAux_le {n : Nat} (P : Fin n → Bool) :
    ∀ (k : Nat) (hk : k ≤ n), cardFinAux P k hk ≤ k
  | 0, _ => Nat.le_refl 0
  | k + 1, hk => by
    have ih := cardFinAux_le P k (Nat.le_of_succ_le hk)
    dsimp [cardFinAux]
    cases P ⟨k, hk⟩
    · exact Nat.le_trans ih (Nat.le_succ k)
    · exact Nat.succ_le_succ ih

private theorem cardFin_le_n {n : Nat} (P : Fin n → Bool) : cardFin P ≤ n :=
  cardFinAux_le P n (Nat.le_refl n)

private theorem cardFinAux_pos_exists {n : Nat} (P : Fin n → Bool) :
    ∀ (k : Nat) (hk : k ≤ n), 0 < cardFinAux P k hk → ∃ x : Fin n, P x = true
  | 0, _, h => absurd h (Nat.lt_irrefl 0)
  | k + 1, hk, h => by
    dsimp [cardFinAux] at h
    cases hp : P ⟨k, hk⟩
    · rw [hp] at h
      exact cardFinAux_pos_exists P k (Nat.le_of_succ_le hk) h
    · exact ⟨⟨k, hk⟩, hp⟩

private theorem cardFin_pos_exists {n : Nat} (P : Fin n → Bool)
    (h : 0 < cardFin P) : ∃ x : Fin n, P x = true :=
  cardFinAux_pos_exists P n (Nat.le_refl n) h

private theorem cardFinAux_zero_of_false {n : Nat} (P : Fin n → Bool)
    (h : ∀ x : Fin n, P x = false) :
    ∀ (k : Nat) (hk : k ≤ n), cardFinAux P k hk = 0
  | 0, _ => rfl
  | k + 1, hk => by
    dsimp [cardFinAux]
    rw [h ⟨k, hk⟩]
    exact cardFinAux_zero_of_false P h k (Nat.le_of_succ_le hk)

private theorem cardFin_zero_of_false {n : Nat} (P : Fin n → Bool)
    (h : ∀ x : Fin n, P x = false) : cardFin P = 0 :=
  cardFinAux_zero_of_false P h n (Nat.le_refl n)

private theorem cardFinAux_eq_k_imp {n : Nat} (P : Fin n → Bool) :
    ∀ (k : Nat) (hk : k ≤ n), cardFinAux P k hk = k →
      ∀ (j : Nat) (hj : j < k), P ⟨j, Nat.lt_of_lt_of_le hj hk⟩ = true
  | 0, _, _, j, hj => absurd hj (Nat.not_lt_zero j)
  | k + 1, hk, heq, j, hj => by
    have hle := cardFinAux_le P k (Nat.le_of_succ_le hk)
    dsimp [cardFinAux] at heq
    cases hp : P ⟨k, hk⟩
    · rw [hp] at heq
      dsimp [boolToNat] at heq
      rw [Nat.add_zero] at heq
      have hbad : k + 1 ≤ k := heq ▸ hle
      exact absurd hbad (Nat.not_succ_le_self k)
    · rw [hp] at heq
      dsimp [boolToNat] at heq
      have hprev : cardFinAux P k (Nat.le_of_succ_le hk) = k := Nat.succ.inj heq
      cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with
      | inl hlt => exact cardFinAux_eq_k_imp P k (Nat.le_of_succ_le hk) hprev j hlt
      | inr hjk =>
        subst hjk
        exact hp

private theorem cardFin_eq_n_imp {n : Nat} (P : Fin n → Bool)
    (h : cardFin P = n) : ∀ x : Fin n, P x = true := by
  intro ⟨j, hj⟩
  exact cardFinAux_eq_k_imp P n (Nat.le_refl n) h j hj

/-- Point update of a Boolean predicate on `Fin n`. -/
private def updateFin {n : Nat} (P : Fin n → Bool) (i : Fin n) (v : Bool) : Fin n → Bool :=
  fun x => if x = i then v else P x

private theorem ite_eq_left_of {α : Type} {c : Prop} [Decidable c] {a b : α} (h : c) :
    (if c then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem ite_eq_right_of {α : Type} {c : Prop} [Decidable c] {a b : α} (h : ¬ c) :
    (if c then a else b) = b := by
  split
  · contradiction
  · rfl

private theorem cardFinAux_update_ge {n : Nat} (P : Fin n → Bool) (i : Fin n) (v : Bool) :
    ∀ (k : Nat) (hk : k ≤ n), k ≤ i.val →
      cardFinAux (updateFin P i v) k hk = cardFinAux P k hk
  | 0, _, _ => rfl
  | k + 1, hk, hki => by
    have hne : (⟨k, hk⟩ : Fin n) ≠ i := by
      intro heq
      have hval : k = i.val := congrArg Fin.val heq
      have hlt : k < k := hval ▸ hki
      exact Nat.lt_irrefl k hlt
    dsimp [cardFinAux, updateFin]
    rw [ite_eq_right_of hne]
    rw [cardFinAux_update_ge P i v k (Nat.le_of_succ_le hk) (Nat.le_of_succ_le hki)]

private theorem cardFinAux_update_lt {n : Nat} (P : Fin n → Bool) (i : Fin n) (v : Bool) :
    ∀ (k : Nat) (hk : k ≤ n), i.val < k →
      cardFinAux (updateFin P i v) k hk + boolToNat (P i) =
        cardFinAux P k hk + boolToNat v
  | 0, _, hlt => absurd hlt (Nat.not_lt_zero i.val)
  | k + 1, hk, hlt => by
    cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hlt) with
    | inl hlt' =>
      have hne : (⟨k, hk⟩ : Fin n) ≠ i := by
        intro heq
        have hval : k = i.val := congrArg Fin.val heq
        have hbad : k < k := hval ▸ hlt'
        exact Nat.lt_irrefl k hbad
      have ih := cardFinAux_update_lt P i v k (Nat.le_of_succ_le hk) hlt'
      dsimp [cardFinAux, updateFin]
      rw [ite_eq_right_of hne]
      rw [Nat.add_right_comm, ih, Nat.add_right_comm]
    | inr heqv =>
      have hfi : (⟨k, hk⟩ : Fin n) = i := Fin.ext heqv.symm
      have hge := cardFinAux_update_ge P i v k (Nat.le_of_succ_le hk) (Nat.le_of_eq heqv.symm)
      dsimp [cardFinAux, updateFin]
      rw [ite_eq_left_of hfi, hge, hfi]
      exact Nat.add_right_comm _ _ _

private theorem cardFin_update {n : Nat} (P : Fin n → Bool) (i : Fin n) (v : Bool) :
    cardFin (updateFin P i v) + boolToNat (P i) =
      cardFin P + boolToNat v :=
  cardFinAux_update_lt P i v n (Nat.le_refl n) i.isLt

/-- Transposition on `Fin n` swapping `a` and `b`. -/
private def swapFin {n : Nat} (a b x : Fin n) : Fin n :=
  if x = a then b else if x = b then a else x

private theorem swapFin_self {n : Nat} (a b x : Fin n) :
    swapFin a b (swapFin a b x) = x := by
  dsimp [swapFin]
  by_cases hxa : x = a
  · subst hxa
    rw [ite_eq_left_of rfl]
    by_cases hba : b = x
    · subst hba; rw [ite_eq_left_of rfl]
    · rw [ite_eq_right_of hba, ite_eq_left_of rfl]
  · rw [ite_eq_right_of hxa]
    by_cases hxb : x = b
    · subst hxb; rw [ite_eq_left_of rfl, ite_eq_left_of rfl]
    · rw [ite_eq_right_of hxb, ite_eq_right_of hxa, ite_eq_right_of hxb]

private theorem cardFin_swap {n : Nat} (P : Fin n → Bool) (a b : Fin n) :
    cardFin (fun x => P (swapFin a b x)) = cardFin P := by
  by_cases hab : a = b
  · subst hab
    apply cardFin_congr
    intro x
    dsimp [swapFin]
    by_cases hxa : x = a
    · subst hxa; rw [ite_eq_left_of rfl]
    · rw [ite_eq_right_of hxa, ite_eq_right_of hxa]
  · have hpoint : ∀ x : Fin n,
        P (swapFin a b x) = updateFin (updateFin P a (P b)) b (P a) x := by
      intro x
      dsimp [swapFin, updateFin]
      by_cases hxa : x = a
      · subst hxa
        rw [ite_eq_left_of rfl, ite_eq_right_of hab, ite_eq_left_of rfl]
      · rw [ite_eq_right_of hxa]
        by_cases hxb : x = b
        · subst hxb; rw [ite_eq_left_of rfl, ite_eq_left_of rfl]
        · rw [ite_eq_right_of hxb, ite_eq_right_of hxb, ite_eq_right_of hxa]
    rw [cardFin_congr _ _ hpoint]
    have h1 := cardFin_update (updateFin P a (P b)) b (P a)
    have h2 := cardFin_update P a (P b)
    have hba : b ≠ a := fun h => hab h.symm
    have hPb : updateFin P a (P b) b = P b := by
      dsimp [updateFin]; rw [ite_eq_right_of hba]
    rw [hPb] at h1
    have h3 : cardFin (updateFin (updateFin P a (P b)) b (P a)) + boolToNat (P b) =
        cardFin P + boolToNat (P b) := Eq.trans h1 h2
    exact Nat.add_right_cancel h3

private theorem cardFinAux_castSucc {m : Nat} (P : Fin (m + 1) → Bool) :
    ∀ (k : Nat) (hk : k ≤ m),
      cardFinAux (fun x : Fin m => P ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩) k hk =
        cardFinAux P k (Nat.le_succ_of_le hk)
  | 0, _ => rfl
  | k + 1, hk => by
    dsimp [cardFinAux]
    rw [cardFinAux_castSucc P k (Nat.le_of_succ_le hk)]

private theorem cardFin_succ {m : Nat} (P : Fin (m + 1) → Bool) :
    cardFin P = cardFin (fun x : Fin m => P ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩) +
      boolToNat (P ⟨m, Nat.lt_succ_self m⟩) := by
  dsimp [cardFin, cardFinAux]
  rw [cardFinAux_castSucc P m (Nat.le_refl m)]

/-- Theorem 10 (Universal Bijection Invariance of `cardFin`, `[propext]` only):
    For any bijection `(f, g)` on `Fin n` and any predicate `P : Fin n → Bool`,
    `cardFin (P ∘ f) = cardFin P`. -/
theorem cardFin_bijection :
    ∀ {n : Nat} (P : Fin n → Bool) (f g : Fin n → Fin n),
      (∀ x : Fin n, g (f x) = x) →
      (∀ y : Fin n, f (g y) = y) →
      cardFin (fun x => P (f x)) = cardFin P
  | 0, _, _, _, _, _ => rfl
  | m + 1, P, f, g, hgf, hfg => by
    let last : Fin (m + 1) := ⟨m, Nat.lt_succ_self m⟩
    let y0 : Fin (m + 1) := f last
    let f' : Fin (m + 1) → Fin (m + 1) := fun x => swapFin y0 last (f x)
    let g' : Fin (m + 1) → Fin (m + 1) := fun y => g (swapFin y0 last y)
    let Q : Fin (m + 1) → Bool := fun y => P (swapFin y0 last y)
    have hPf : ∀ x : Fin (m + 1), P (f x) = Q (f' x) := by
      intro x
      dsimp [Q, f']
      rw [swapFin_self]
    have hf'_last : f' last = last := by
      dsimp [f', y0, swapFin]
      rw [ite_eq_left_of rfl]
    have hg'_last : g' last = last := by
      have h1 : swapFin y0 last last = y0 := by
        dsimp [swapFin]
        by_cases hly : last = y0
        · rw [ite_eq_left_of hly, hly]
        · rw [ite_eq_right_of hly, ite_eq_left_of rfl]
      dsimp [g', y0]
      rw [h1]
      exact hgf last
    have hgf' : ∀ x, g' (f' x) = x := by
      intro x
      dsimp [f', g']
      rw [swapFin_self, hgf]
    have hfg' : ∀ y, f' (g' y) = y := by
      intro y
      dsimp [f', g']
      rw [hfg, swapFin_self]
    have hf'_lt : ∀ x : Fin m, (f' ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩).val < m := by
      intro x
      have hle : (f' ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩).val ≤ m :=
        Nat.le_of_lt_succ (f' ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩).isLt
      cases Nat.lt_or_eq_of_le hle with
      | inl hlt => exact hlt
      | inr heq =>
        have hf_eq : f' ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩ = last := Fin.ext heq
        have h1 := congrArg g' hf_eq
        rw [hgf', hg'_last] at h1
        have hxm : x.val = m := congrArg Fin.val h1
        have hbad : x.val < m := x.isLt
        rw [hxm] at hbad
        exact absurd hbad (Nat.lt_irrefl m)
    have hg'_lt : ∀ y : Fin m, (g' ⟨y.val, Nat.lt_succ_of_lt y.isLt⟩).val < m := by
      intro y
      have hle : (g' ⟨y.val, Nat.lt_succ_of_lt y.isLt⟩).val ≤ m :=
        Nat.le_of_lt_succ (g' ⟨y.val, Nat.lt_succ_of_lt y.isLt⟩).isLt
      cases Nat.lt_or_eq_of_le hle with
      | inl hlt => exact hlt
      | inr heq =>
        have hg_eq : g' ⟨y.val, Nat.lt_succ_of_lt y.isLt⟩ = last := Fin.ext heq
        have h1 := congrArg f' hg_eq
        rw [hfg', hf'_last] at h1
        have hym : y.val = m := congrArg Fin.val h1
        have hbad : y.val < m := y.isLt
        rw [hym] at hbad
        exact absurd hbad (Nat.lt_irrefl m)
    let fm : Fin m → Fin m := fun x => ⟨(f' ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩).val, hf'_lt x⟩
    let gm : Fin m → Fin m := fun y => ⟨(g' ⟨y.val, Nat.lt_succ_of_lt y.isLt⟩).val, hg'_lt y⟩
    have hgfm : ∀ x : Fin m, gm (fm x) = x := by
      intro x
      apply Fin.ext
      dsimp [fm, gm]
      exact congrArg Fin.val (hgf' ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩)
    have hfgm : ∀ y : Fin m, fm (gm y) = y := by
      intro y
      apply Fin.ext
      dsimp [fm, gm]
      exact congrArg Fin.val (hfg' ⟨y.val, Nat.lt_succ_of_lt y.isLt⟩)
    let Qm : Fin m → Bool := fun y => Q ⟨y.val, Nat.lt_succ_of_lt y.isLt⟩
    have hih := cardFin_bijection Qm fm gm hgfm hfgm
    calc cardFin (fun x => P (f x))
        = cardFin (fun x => Q (f' x)) := cardFin_congr _ _ hPf
      _ = cardFin (fun x : Fin m => Q (f' ⟨x.val, Nat.lt_succ_of_lt x.isLt⟩)) +
            boolToNat (Q (f' last)) := cardFin_succ (fun x => Q (f' x))
      _ = cardFin (fun x : Fin m => Qm (fm x)) + boolToNat (Q last) := by
            rw [hf'_last]
      _ = cardFin Qm + boolToNat (Q last) := by rw [hih]
      _ = cardFin Q := (cardFin_succ Q).symm
      _ = cardFin P := cardFin_swap P y0 last

private theorem cardFinAux_disjoint_add {n : Nat} (P Q : Fin n → Bool)
    (hDisj : ∀ x : Fin n, P x = true → Q x = false) :
    ∀ (k : Nat) (hk : k ≤ n),
      cardFinAux (fun x => P x || Q x) k hk = cardFinAux P k hk + cardFinAux Q k hk
  | 0, _ => rfl
  | k + 1, hk => by
    have ih := cardFinAux_disjoint_add P Q hDisj k (Nat.le_of_succ_le hk)
    dsimp [cardFinAux]
    rw [ih]
    cases hp : P ⟨k, hk⟩
    · cases hq : Q ⟨k, hk⟩
      · rw [Bool.false_or]; rfl
      · rw [Bool.false_or]; exact Nat.add_assoc _ _ _
    · have hq : Q ⟨k, hk⟩ = false := hDisj ⟨k, hk⟩ hp
      rw [hq, Bool.true_or]
      exact Nat.add_right_comm _ _ _

/-- Theorem 11 (Disjoint-Union Additivity of `cardFin`, 0 axioms). -/
theorem cardFin_disjoint_add {n : Nat} (P Q : Fin n → Bool)
    (hDisj : ∀ x : Fin n, P x = true → Q x = false) :
    cardFin (fun x => P x || Q x) = cardFin P + cardFin Q :=
  cardFinAux_disjoint_add P Q hDisj n (Nat.le_refl n)

/-- Theorem 12 (Three Pairwise-Disjoint Subsets Sum Bound, 0 axioms). -/
theorem cardFin_three_disjoint_le {n : Nat} (A B C : Fin n → Bool)
    (hAB : ∀ x : Fin n, A x = true → B x = false)
    (hAC : ∀ x : Fin n, A x = true → C x = false)
    (hBC : ∀ x : Fin n, B x = true → C x = false) :
    cardFin A + cardFin B + cardFin C ≤ n := by
  have h1 := cardFin_disjoint_add A B hAB
  have hAB_C : ∀ x : Fin n, (A x || B x) = true → C x = false := by
    intro x hx
    cases ha : A x
    · rw [ha, Bool.false_or] at hx
      exact hBC x hx
    · exact hAC x ha
  have h2 := cardFin_disjoint_add (fun x => A x || B x) C hAB_C
  rw [h1] at h2
  rw [← h2]
  exact cardFin_le_n (fun x => (A x || B x) || C x)

/-- Theorem 13 (Four Pairwise-Disjoint Subsets Sum Bound, 0 axioms). -/
theorem cardFin_four_disjoint_le {n : Nat} (A B C D : Fin n → Bool)
    (hAB : ∀ x : Fin n, A x = true → B x = false)
    (hAC : ∀ x : Fin n, A x = true → C x = false)
    (hAD : ∀ x : Fin n, A x = true → D x = false)
    (hBC : ∀ x : Fin n, B x = true → C x = false)
    (hBD : ∀ x : Fin n, B x = true → D x = false)
    (hCD : ∀ x : Fin n, C x = true → D x = false) :
    cardFin A + cardFin B + cardFin C + cardFin D ≤ n := by
  have h1 := cardFin_disjoint_add A B hAB
  have hAB_C : ∀ x : Fin n, (A x || B x) = true → C x = false := by
    intro x hx
    cases ha : A x
    · rw [ha, Bool.false_or] at hx; exact hBC x hx
    · exact hAC x ha
  have h2 := cardFin_disjoint_add (fun x => A x || B x) C hAB_C
  have hABC_D : ∀ x : Fin n, ((A x || B x) || C x) = true → D x = false := by
    intro x hx
    cases hab : A x || B x
    · rw [hab, Bool.false_or] at hx; exact hCD x hx
    · cases ha : A x
      · rw [ha, Bool.false_or] at hab; exact hBD x hab
      · exact hAD x ha
  have h3 := cardFin_disjoint_add (fun x => (A x || B x) || C x) D hABC_D
  rw [h1] at h2
  rw [h2] at h3
  rw [← h3]
  exact cardFin_le_n (fun x => ((A x || B x) || C x) || D x)

/-- Theorem 14 (Two-Set Complement Saturation, 0 axioms):
    If disjoint `A, B : Fin n → Bool` satisfy `cardFin A + cardFin B = n`,
    then `B` is identically the complement `!A`. -/
theorem cardFin_two_compl_eq_of_sum_eq {n : Nat} (A B : Fin n → Bool)
    (hAB : ∀ x : Fin n, A x = true → B x = false)
    (hSum : cardFin A + cardFin B = n) :
    ∀ x : Fin n, B x = !A x := by
  have hUnion : cardFin (fun x => A x || B x) = n := by
    rw [cardFin_disjoint_add A B hAB, hSum]
  have hAll := cardFin_eq_n_imp (fun x => A x || B x) hUnion
  intro x
  cases ha : A x
  · have hx := hAll x
    rw [ha, Bool.false_or] at hx
    exact hx
  · exact hAB x ha

/-- Theorem 15 (Three-Set Complement Saturation, 0 axioms):
    If pairwise-disjoint `A, B, C : Fin n → Bool` satisfy `cardFin A + cardFin B + cardFin C = n`,
    then `C` is identically the complement `!(A || B)`. -/
theorem cardFin_compl_eq_of_sum_eq {n : Nat} (A B C : Fin n → Bool)
    (hAB : ∀ x : Fin n, A x = true → B x = false)
    (hAC : ∀ x : Fin n, A x = true → C x = false)
    (hBC : ∀ x : Fin n, B x = true → C x = false)
    (hSum : cardFin A + cardFin B + cardFin C = n) :
    ∀ x : Fin n, C x = !(A x || B x) := by
  have h1 := cardFin_disjoint_add A B hAB
  have hAB_C : ∀ x : Fin n, (A x || B x) = true → C x = false := by
    intro x hx
    cases ha : A x
    · rw [ha, Bool.false_or] at hx; exact hBC x hx
    · exact hAC x ha
  have h2 := cardFin_disjoint_add (fun x => A x || B x) C hAB_C
  have hUnion : cardFin (fun x => (A x || B x) || C x) = n := by
    rw [h2, h1, hSum]
  have hAll := cardFin_eq_n_imp (fun x => (A x || B x) || C x) hUnion
  intro x
  cases hab : A x || B x
  · have hx := hAll x
    rw [hab, Bool.false_or] at hx
    exact hx
  · exact hAB_C x hab

private theorem cardFin_singleton {n : Nat} (a : Fin n) :
    cardFin (fun x : Fin n => decide (x = a)) = 1 := by
  have h0 : cardFin (fun _ : Fin n => false) = 0 :=
    cardFin_zero_of_false _ (fun _ => rfl)
  have hupd := cardFin_update (fun _ : Fin n => false) a true
  rw [h0] at hupd
  have hcongr : ∀ x : Fin n, decide (x = a) = updateFin (fun _ : Fin n => false) a true x := by
    intro x
    dsimp [updateFin]
    by_cases hxa : x = a
    · rw [ite_eq_left_of hxa, decide_eq_true hxa]
    · rw [ite_eq_right_of hxa, decide_eq_false hxa]
  rw [cardFin_congr _ _ hcongr]
  dsimp [boolToNat] at hupd
  exact hupd

/- ============================================================================
   PART III: END-TO-END FINITE-GROUP THEOREMS ON `GroupOps (Fin n)`
   ============================================================================ -/

/-- Theorem 16 (Universal Half-Order Bound on Any Finite Group, Theorem 2.1(1)):
    For every finite group on `Fin n` and every product-free `S : Fin n → Bool`,
    `2 * cardFin S ≤ n` (and hence `cardFin S ≤ n / 2`). -/
theorem mu_le_div_two {n : Nat} (Gops : GroupOps (Fin n)) (S : Fin n → Bool)
    (hPF : IsProductFree Gops (fun x => S x = true)) :
    2 * cardFin S ≤ n := by
  cases hsz : cardFin S with
  | zero => exact Nat.zero_le n
  | succ k =>
    have hpos : 0 < cardFin S := hsz ▸ Nat.succ_pos k
    rcases cardFin_pos_exists S hpos with ⟨s, hs⟩
    let Ls : Fin n → Bool := fun x => S (Gops.mul (Gops.inv s) x)
    have hCardLs : cardFin Ls = cardFin S :=
      cardFin_bijection S (Gops.mul (Gops.inv s)) (Gops.mul s)
        (fun x => by rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul])
        (fun y => by rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul])
    have hDisj : ∀ x : Fin n, S x = true → Ls x = false := by
      intro x hx
      cases hlx : Ls x
      · rfl
      · have hprod : Gops.mul s (Gops.mul (Gops.inv s) x) = x := by
          rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul]
        have hbad := hPF s (Gops.mul (Gops.inv s) x) hs hlx
        rw [hprod] at hbad
        exact False.elim (hbad hx)
    have hAdd := cardFin_disjoint_add S Ls hDisj
    have hLe := cardFin_le_n (fun x => S x || Ls x)
    rw [hAdd, hCardLs] at hLe
    have h2 : 2 * cardFin S = cardFin S + cardFin S := Nat.two_mul (cardFin S)
    rw [← hsz, h2]
    exact hLe

/-- Theorem 17 (End-to-End Half-Order Coset Rigidity on Any Finite Group, Theorem 2.1(1)):
    For any finite group on `Fin n` and product-free `S : Fin n → Bool` with
    `2 * cardFin S = n`, `H := fun x => !S x` is AUTOMATICALLY an index-2 NORMAL subgroup
    (closed under `one`, `mul`, `inv`, conjugation, `cardFin H = cardFin S`), `S` is
    automatically symmetric, and `sH = S` for all `s ∈ S` — with NO external surjectivity
    assumption! -/
theorem half_order_rigidity_end_to_end {n : Nat} (Gops : GroupOps (Fin n)) (S : Fin n → Bool)
    (hPF : IsProductFree Gops (fun x => S x = true))
    (hEq : 2 * cardFin S = n) :
    let H : Fin n → Bool := fun x => !S x
    H Gops.one = true ∧
    cardFin H = cardFin S ∧
    IsSymmetric Gops (fun x => S x = true) ∧
    (∀ s h : Fin n, S s = true → H h = true → S (Gops.mul s h) = true) ∧
    (∀ h1 h2 : Fin n, H h1 = true → H h2 = true → H (Gops.mul h1 h2) = true) ∧
    (∀ h : Fin n, H h = true → H (Gops.inv h) = true) ∧
    (∀ g h : Fin n, H h = true → H (Gops.mul (Gops.mul g h) (Gops.inv g)) = true) := by
  intro H
  have hn_pos : 0 < n := Nat.lt_of_le_of_lt (Nat.zero_le _) Gops.one.isLt
  have hs_pos : 0 < cardFin S := by
    cases hc : cardFin S with
    | zero =>
      rw [hc] at hEq
      have hn0 : 0 = n := hEq
      exact absurd (hn0 ▸ hn_pos) (Nat.lt_irrefl 0)
    | succ k => exact Nat.succ_pos k
  rcases cardFin_pos_exists S hs_pos with ⟨s0, hs0⟩
  have hSurj : ∀ s h : Fin n, S s = true → ¬ (S h = true) →
      ∃ t : Fin n, S t = true ∧ Gops.mul s t = h := by
    intro s h hs hnh
    let Ls : Fin n → Bool := fun x => S (Gops.mul (Gops.inv s) x)
    have hCardLs : cardFin Ls = cardFin S :=
      cardFin_bijection S (Gops.mul (Gops.inv s)) (Gops.mul s)
        (fun x => by rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul])
        (fun y => by rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul])
    have hDisj : ∀ x : Fin n, S x = true → Ls x = false := by
      intro x hx
      cases hlx : Ls x
      · rfl
      · have hprod : Gops.mul s (Gops.mul (Gops.inv s) x) = x := by
          rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul]
        have hbad := hPF s (Gops.mul (Gops.inv s) x) hs hlx
        rw [hprod] at hbad
        exact False.elim (hbad hx)
    have hSum : cardFin S + cardFin Ls = n := by
      rw [hCardLs, ← Nat.two_mul, hEq]
    have hCompl := cardFin_two_compl_eq_of_sum_eq S Ls hDisj hSum h
    have hSf : S h = false := by
      cases hsh : S h
      · rfl
      · exact False.elim (hnh hsh)
    rw [hSf] at hCompl
    refine ⟨Gops.mul (Gops.inv s) h, hCompl, ?_⟩
    rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul]
  have hCore := half_order_rigidity_subgroup Gops (fun x => S x = true) hPF s0 hs0 hSurj
  rcases hCore with ⟨hone, hsH, hmul, hinv, hsym⟩
  have hToNotS : ∀ x : Fin n, H x = true → ¬ (S x = true) := by
    intro x hx hS
    dsimp [H] at hx
    rw [hS] at hx
    exact Bool.noConfusion hx
  have hNotSToH : ∀ x : Fin n, ¬ (S x = true) → H x = true := by
    intro x hns
    dsimp [H]
    cases hsx : S x
    · rfl
    · exact False.elim (hns hsx)
  have hH_card : cardFin H = cardFin S := by
    have hDisjSH : ∀ x : Fin n, S x = true → H x = false := by
      intro x hx; dsimp [H]; rw [hx]; rfl
    have hAll : ∀ x : Fin n, (S x || H x) = true := by
      intro x; dsimp [H]; cases S x <;> rfl
    have hSumSH : cardFin S + cardFin H = n := by
      rw [← cardFin_disjoint_add S H hDisjSH]
      have h1 := cardFin_congr (fun x => S x || H x) (fun _ => true) hAll
      rw [h1]
      clear h1
      suffices ∀ (k : Nat) (hk : k ≤ n), cardFinAux (fun _ : Fin n => true) k hk = k from
        this n (Nat.le_refl n)
      intro k hk
      induction k with
      | zero => rfl
      | succ k' ih =>
        dsimp [cardFinAux, boolToNat]
        rw [ih (Nat.le_of_succ_le hk)]
    have h2 : cardFin S + cardFin S = cardFin S + cardFin H := by
      rw [← Nat.two_mul, hEq, hSumSH]
    exact (Nat.add_left_cancel h2).symm
  have hH1 : H Gops.one = true := hNotSToH Gops.one hone
  have hsH_b : ∀ s h : Fin n, S s = true → H h = true → S (Gops.mul s h) = true :=
    fun s h hs hh => hsH s h hs (hToNotS h hh)
  have hmul_b : ∀ h1 h2 : Fin n, H h1 = true → H h2 = true → H (Gops.mul h1 h2) = true :=
    fun h1 h2 hh1 hh2 => hNotSToH _ (hmul h1 h2 (hToNotS h1 hh1) (hToNotS h2 hh2))
  have hinv_b : ∀ h : Fin n, H h = true → H (Gops.inv h) = true :=
    fun h hh => hNotSToH _ (hinv h (hToNotS h hh))
  have hNorm : ∀ g h : Fin n, H h = true → H (Gops.mul (Gops.mul g h) (Gops.inv g)) = true := by
    intro g h hh
    cases hsg : S g
    · have hgH : H g = true := by dsimp [H]; rw [hsg]; rfl
      exact hmul_b (Gops.mul g h) (Gops.inv g) (hmul_b g h hgH hh) (hinv_b g hgH)
    · have hghS : S (Gops.mul g h) = true := hsH_b g h hsg hh
      have hgiS : S (Gops.inv g) = true := hsym g hsg
      exact hNotSToH _ (hPF (Gops.mul g h) (Gops.inv g) hghS hgiS)
  exact ⟨hH1, hH_card, hsym, hsH_b, hmul_b, hinv_b, hNorm⟩

/-- Theorem 18 (Universal 1/3-Density Bound on Any Finite Group, Theorem 2.1(2)):
    For every finite group on `Fin n` and every oriented product-free `S : Fin n → Bool`,
    `3 * cardFin S ≤ n` (equivalently `cardFin S ≤ n / 3`). -/
theorem mu_inv_le_div_three {n : Nat} (Gops : GroupOps (Fin n)) (S : Fin n → Bool)
    (hInvPF : IsInvPF Gops (fun x => S x = true)) :
    3 * cardFin S ≤ n := by
  cases hsz : cardFin S with
  | zero => exact Nat.zero_le n
  | succ k =>
    have hpos : 0 < cardFin S := hsz ▸ Nat.succ_pos k
    rcases cardFin_pos_exists S hpos with ⟨s, hs⟩
    let Sinv : Fin n → Bool := fun x => S (Gops.inv x)
    let Ls : Fin n → Bool := fun x => S (Gops.mul s x)
    have hCardSinv : cardFin Sinv = cardFin S :=
      cardFin_bijection S Gops.inv Gops.inv (inv_inv Gops) (inv_inv Gops)
    have hCardLs : cardFin Ls = cardFin S :=
      cardFin_bijection S (Gops.mul s) (Gops.mul (Gops.inv s))
        (fun x => by rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul])
        (fun y => by rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul])
    have hDisj3 := inv_pf_three_sets_disjoint Gops (fun x => S x = true) hInvPF s hs
    have hS_Sinv : ∀ x : Fin n, S x = true → Sinv x = false := by
      intro x hx
      cases hix : Sinv x
      · rfl
      · exact False.elim (hDisj3.1 x hx hix)
    have hS_Ls : ∀ x : Fin n, S x = true → Ls x = false := by
      intro x hx
      cases hlx : Ls x
      · rfl
      · have heq : x = Gops.mul (Gops.inv s) (Gops.mul s x) := by
          rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul]
        exact False.elim (hDisj3.2.1 x (Gops.mul s x) hx hlx heq)
    have hSinv_Ls : ∀ x : Fin n, Sinv x = true → Ls x = false := by
      intro x hix
      cases hlx : Ls x
      · rfl
      · have heq : Gops.inv (Gops.inv x) = Gops.mul (Gops.inv s) (Gops.mul s x) := by
          rw [inv_inv, ← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul]
        exact False.elim (hDisj3.2.2 (Gops.inv x) (Gops.mul s x) hix hlx heq)
    have hLe := cardFin_three_disjoint_le S Sinv Ls hS_Sinv hS_Ls hSinv_Ls
    rw [hCardSinv, hCardLs] at hLe
    have h3 : 3 * cardFin S = cardFin S + cardFin S + cardFin S := by
      rw [Nat.succ_mul, Nat.two_mul]
    rw [← hsz, h3]
    exact hLe

/-- Theorem 19 (End-to-End Third-Order Coset Rigidity on Any Finite Group, Theorem 2.1(2)):
    For ANY finite group on `Fin n` and ANY oriented product-free `S : Fin n → Bool` with
    `3 * cardFin S = n`, `H := fun x => !(S x || S (Gops.inv x))` is AUTOMATICALLY an
    index-3 NORMAL subgroup of `G` (deriving `s^{-1}S = H = S s^{-1}` directly from
    finite cardinality saturation, NOT assuming it!), and `S` is a single nontrivial coset
    of `H` (`∀ x, S x = true ↔ H (s0^{-1} x) = true`). -/
theorem third_order_rigidity_end_to_end {n : Nat} (Gops : GroupOps (Fin n)) (S : Fin n → Bool)
    (hInvPF : IsInvPF Gops (fun x => S x = true))
    (hEq : 3 * cardFin S = n) :
    let H : Fin n → Bool := fun x => !(S x || S (Gops.inv x))
    H Gops.one = true ∧
    cardFin H = cardFin S ∧
    (∀ s h : Fin n, S s = true → H h = true → S (Gops.mul s h) = true) ∧
    (∀ s h : Fin n, S s = true → H h = true → S (Gops.mul h s) = true) ∧
    (∀ h1 h2 : Fin n, H h1 = true → H h2 = true → H (Gops.mul h1 h2) = true) ∧
    (∀ h : Fin n, H h = true → H (Gops.inv h) = true) ∧
    (∀ g h : Fin n, H h = true → H (Gops.mul (Gops.mul g h) (Gops.inv g)) = true) ∧
    (∃ s0 : Fin n, S s0 = true ∧ ∀ x : Fin n, S x = true ↔ H (Gops.mul (Gops.inv s0) x) = true) := by
  intro H
  have hn_pos : 0 < n := Nat.lt_of_le_of_lt (Nat.zero_le _) Gops.one.isLt
  have hs_pos : 0 < cardFin S := by
    cases hc : cardFin S with
    | zero =>
      rw [hc] at hEq
      have hn0 : 0 = n := hEq
      exact absurd (hn0 ▸ hn_pos) (Nat.lt_irrefl 0)
    | succ k => exact Nat.succ_pos k
  rcases cardFin_pos_exists S hs_pos with ⟨s0, hs0⟩
  let Sinv : Fin n → Bool := fun x => S (Gops.inv x)
  have hCardSinv : cardFin Sinv = cardFin S :=
    cardFin_bijection S Gops.inv Gops.inv (inv_inv Gops) (inv_inv Gops)
  have hS_Sinv : ∀ x : Fin n, S x = true → Sinv x = false := by
    intro x hx
    cases hix : Sinv x
    · rfl
    · exact False.elim (hInvPF.2 x hx hix)
  have hLeftSurj : ∀ s h : Fin n, S s = true → (¬ (S h = true) ∧ ¬ (S (Gops.inv h) = true)) →
      ∃ u : Fin n, S u = true ∧ Gops.mul (Gops.inv s) u = h := by
    intro s h hs ⟨hnh, hnih⟩
    let Ls : Fin n → Bool := fun x => S (Gops.mul s x)
    have hCardLs : cardFin Ls = cardFin S :=
      cardFin_bijection S (Gops.mul s) (Gops.mul (Gops.inv s))
        (fun x => by rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul])
        (fun y => by rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul])
    have hDisj3 := inv_pf_three_sets_disjoint Gops (fun x => S x = true) hInvPF s hs
    have hS_Ls : ∀ x : Fin n, S x = true → Ls x = false := by
      intro x hx
      cases hlx : Ls x
      · rfl
      · have heq : x = Gops.mul (Gops.inv s) (Gops.mul s x) := by
          rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul]
        exact False.elim (hDisj3.2.1 x (Gops.mul s x) hx hlx heq)
    have hSinv_Ls : ∀ x : Fin n, Sinv x = true → Ls x = false := by
      intro x hix
      cases hlx : Ls x
      · rfl
      · have heq : Gops.inv (Gops.inv x) = Gops.mul (Gops.inv s) (Gops.mul s x) := by
          rw [inv_inv, ← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul]
        exact False.elim (hDisj3.2.2 (Gops.inv x) (Gops.mul s x) hix hlx heq)
    have hSum : cardFin S + cardFin Sinv + cardFin Ls = n := by
      rw [hCardSinv, hCardLs, ← Nat.two_mul, ← Nat.succ_mul, hEq]
    have hCompl := cardFin_compl_eq_of_sum_eq S Sinv Ls hS_Sinv hS_Ls hSinv_Ls hSum h
    have hSf : S h = false := by
      cases hsh : S h
      · rfl
      · exact False.elim (hnh hsh)
    have hSif : Sinv h = false := by
      cases hsi : Sinv h
      · rfl
      · exact False.elim (hnih hsi)
    rw [hSf, hSif] at hCompl
    refine ⟨Gops.mul s h, hCompl, ?_⟩
    rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul]
  have hRightSurj : ∀ s h : Fin n, S s = true → (¬ (S h = true) ∧ ¬ (S (Gops.inv h) = true)) →
      ∃ u : Fin n, S u = true ∧ Gops.mul u (Gops.inv s) = h := by
    intro s h hs ⟨hnh, hnih⟩
    let Rs : Fin n → Bool := fun x => S (Gops.mul x s)
    have hCardRs : cardFin Rs = cardFin S :=
      cardFin_bijection S (fun x => Gops.mul x s) (fun y => Gops.mul y (Gops.inv s))
        (fun x => by rw [Gops.mul_assoc, Gops.mul_inv, Gops.mul_one])
        (fun y => by rw [Gops.mul_assoc, Gops.inv_mul, Gops.mul_one])
    have hS_Rs : ∀ x : Fin n, S x = true → Rs x = false := by
      intro x hx
      cases hrx : Rs x
      · rfl
      · exact False.elim (hInvPF.1 x s hx hs hrx)
    have hSinv_Rs : ∀ x : Fin n, Sinv x = true → Rs x = false := by
      intro x hix
      cases hrx : Rs x
      · rfl
      · have hprod : Gops.mul (Gops.inv x) (Gops.mul x s) = s := by
          rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul]
        have hbad := hInvPF.1 (Gops.inv x) (Gops.mul x s) hix hrx
        rw [hprod] at hbad
        exact False.elim (hbad hs)
    have hSum : cardFin S + cardFin Sinv + cardFin Rs = n := by
      rw [hCardSinv, hCardRs, ← Nat.two_mul, ← Nat.succ_mul, hEq]
    have hCompl := cardFin_compl_eq_of_sum_eq S Sinv Rs hS_Sinv hS_Rs hSinv_Rs hSum h
    have hSf : S h = false := by
      cases hsh : S h
      · rfl
      · exact False.elim (hnh hsh)
    have hSif : Sinv h = false := by
      cases hsi : Sinv h
      · rfl
      · exact False.elim (hnih hsi)
    rw [hSf, hSif] at hCompl
    refine ⟨Gops.mul h s, hCompl, ?_⟩
    rw [Gops.mul_assoc, Gops.mul_inv, Gops.mul_one]
  have hCore := third_order_rigidity_normal_subgroup Gops (fun x => S x = true) hInvPF s0 hs0 hLeftSurj hRightSurj
  rcases hCore with ⟨hH1p, hsHp, hHsp, hHmulp, hHinvp, hNormp⟩
  have hH_iff : ∀ x : Fin n, H x = true ↔ (¬ (S x = true) ∧ ¬ (S (Gops.inv x) = true)) := by
    intro x
    dsimp [H]
    cases S x <;> cases S (Gops.inv x) <;> simp
  have hCardH : cardFin H = cardFin S := by
    let Ls0 : Fin n → Bool := fun x => S (Gops.mul s0 x)
    have hCardLs0 : cardFin Ls0 = cardFin S :=
      cardFin_bijection S (Gops.mul s0) (Gops.mul (Gops.inv s0))
        (fun x => by rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul])
        (fun y => by rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul])
    have hDisj3 := inv_pf_three_sets_disjoint Gops (fun x => S x = true) hInvPF s0 hs0
    have hS_Ls0 : ∀ x : Fin n, S x = true → Ls0 x = false := by
      intro x hx
      cases hlx : Ls0 x
      · rfl
      · have heq : x = Gops.mul (Gops.inv s0) (Gops.mul s0 x) := by
          rw [← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul]
        exact False.elim (hDisj3.2.1 x (Gops.mul s0 x) hx hlx heq)
    have hSinv_Ls0 : ∀ x : Fin n, Sinv x = true → Ls0 x = false := by
      intro x hix
      cases hlx : Ls0 x
      · rfl
      · have heq : Gops.inv (Gops.inv x) = Gops.mul (Gops.inv s0) (Gops.mul s0 x) := by
          rw [inv_inv, ← Gops.mul_assoc, Gops.inv_mul, Gops.one_mul]
        exact False.elim (hDisj3.2.2 (Gops.inv x) (Gops.mul s0 x) hix hlx heq)
    have hSum : cardFin S + cardFin Sinv + cardFin Ls0 = n := by
      rw [hCardSinv, hCardLs0, ← Nat.two_mul, ← Nat.succ_mul, hEq]
    have hEqHLs0 := cardFin_compl_eq_of_sum_eq S Sinv Ls0 hS_Sinv hS_Ls0 hSinv_Ls0 hSum
    have hcongr : ∀ x : Fin n, H x = Ls0 x := fun x => (hEqHLs0 x).symm
    rw [cardFin_congr H Ls0 hcongr, hCardLs0]
  refine ⟨(hH_iff _).2 hH1p, hCardH, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro s h hs hh; exact hsHp s h hs ((hH_iff h).1 hh)
  · intro s h hs hh; exact hHsp s h hs ((hH_iff h).1 hh)
  · intro h1 h2 hh1 hh2; exact (hH_iff _).2 (hHmulp h1 h2 ((hH_iff h1).1 hh1) ((hH_iff h2).1 hh2))
  · intro h hh; exact (hH_iff _).2 (hHinvp h ((hH_iff h).1 hh))
  · intro g h hh; exact (hH_iff _).2 (hNormp g h ((hH_iff h).1 hh))
  · refine ⟨s0, hs0, ?_⟩
    intro x
    constructor
    · intro hx
      apply (hH_iff _).2
      have hDisj3 := inv_pf_three_sets_disjoint Gops (fun y => S y = true) hInvPF s0 hs0
      refine ⟨?_, ?_⟩
      · intro hS
        exact hDisj3.2.1 (Gops.mul (Gops.inv s0) x) x hS hx rfl
      · intro hSi
        have hrepr : Gops.inv (Gops.inv (Gops.mul (Gops.inv s0) x)) = Gops.mul (Gops.inv s0) x := inv_inv Gops _
        exact hDisj3.2.2 (Gops.inv (Gops.mul (Gops.inv s0) x)) x hSi hx hrepr
    · intro hh
      have h1 := hsHp s0 (Gops.mul (Gops.inv s0) x) hs0 ((hH_iff _).1 hh)
      rw [← Gops.mul_assoc, Gops.mul_inv, Gops.one_mul] at h1
      exact h1

/-- Theorem 20 (Universal Involution-Pair Obstruction on Any Finite Group, Theorem 2.1(3)):
    For any finite group on `Fin n` and any oriented product-free `S : Fin n → Bool`,
    letting `I2(x) := (x ≠ 1 ∧ x^2 = 1)`, we have `2 * cardFin S + 1 + cardFin I2 ≤ n`. -/
theorem involution_pair_bound {n : Nat} (Gops : GroupOps (Fin n)) (S : Fin n → Bool)
    (hInvPF : IsInvPF Gops (fun x => S x = true)) :
    let I2 : Fin n → Bool := fun x => decide (x ≠ Gops.one) && decide (Gops.mul x x = Gops.one)
    2 * cardFin S + 1 + cardFin I2 ≤ n := by
  intro I2
  let Sinv : Fin n → Bool := fun x => S (Gops.inv x)
  let E1 : Fin n → Bool := fun x => decide (x = Gops.one)
  have hCardSinv : cardFin Sinv = cardFin S :=
    cardFin_bijection S Gops.inv Gops.inv (inv_inv Gops) (inv_inv Gops)
  have hCardE1 : cardFin E1 = 1 := cardFin_singleton Gops.one
  have h1S : ¬ (S Gops.one = true) := (pf_disjoint_translate Gops _ hInvPF.1).1
  have hS_Sinv : ∀ x, S x = true → Sinv x = false := by
    intro x hx
    cases hix : Sinv x
    · rfl
    · exact False.elim (hInvPF.2 x hx hix)
  have hS_E1 : ∀ x, S x = true → E1 x = false := by
    intro x hx
    dsimp [E1]
    by_cases hxe : x = Gops.one
    · subst hxe; exact False.elim (h1S hx)
    · exact decide_eq_false hxe
  have hS_I2 : ∀ x, S x = true → I2 x = false := by
    intro x hx
    dsimp [I2]
    by_cases hx2 : Gops.mul x x = Gops.one
    · have hinv : Gops.inv x = x := inv_eq_of_mul_eq_one Gops hx2
      have hno := hInvPF.2 x hx
      rw [hinv] at hno
      exact False.elim (hno hx)
    · rw [decide_eq_false hx2, Bool.and_false]
  have hSinv_E1 : ∀ x, Sinv x = true → E1 x = false := by
    intro x hix
    dsimp [E1]
    by_cases hxe : x = Gops.one
    · subst hxe
      dsimp [Sinv] at hix
      rw [inv_one] at hix
      exact False.elim (h1S hix)
    · exact decide_eq_false hxe
  have hSinv_I2 : ∀ x, Sinv x = true → I2 x = false := by
    intro x hix
    dsimp [I2]
    by_cases hx2 : Gops.mul x x = Gops.one
    · have hinv : Gops.inv x = x := inv_eq_of_mul_eq_one Gops hx2
      dsimp [Sinv] at hix
      rw [hinv] at hix
      have hno := hInvPF.2 x hix
      rw [hinv] at hno
      exact False.elim (hno hix)
    · rw [decide_eq_false hx2, Bool.and_false]
  have hE1_I2 : ∀ x, E1 x = true → I2 x = false := by
    intro x hx
    dsimp [E1] at hx
    have hxe : x = Gops.one := of_decide_eq_true hx
    subst hxe
    dsimp [I2]
    have hne : ¬ (Gops.one ≠ Gops.one) := fun h => h rfl
    rw [decide_eq_false hne, Bool.false_and]
  have h4 := cardFin_four_disjoint_le S Sinv E1 I2 hS_Sinv hS_E1 hS_I2 hSinv_E1 hSinv_I2 hE1_I2
  rw [hCardSinv, hCardE1, ← Nat.two_mul] at h4
  exact h4

/-- Theorem 21 (End-to-End Generalized Dihedral 1/6-Density Barrier, Theorem 4.1(1)):
    For any finite abelian group on `Fin n` and any oriented product-free
    `S : Fin n × Bool → Bool` in `Dih(H)`, the reflection slice is empty (`cardFin V = 0`)
    and `3 * (cardFin U + cardFin V) ≤ n` (i.e., `6 * |S| ≤ 2n = |Dih(H)|`). -/
theorem dih_inv_pf_card_le_div_six {n : Nat} (Hops : AbGroupOps (Fin n))
    (S : Fin n × Bool → Bool)
    (hInvPF : IsInvPF (dihOps Hops) (fun x => S x = true)) :
    let U : Fin n → Bool := fun a => S (a, false)
    let V : Fin n → Bool := fun a => S (a, true)
    cardFin V = 0 ∧ 3 * (cardFin U + cardFin V) ≤ n := by
  intro U V
  have hVfalse : ∀ a : Fin n, V a = false := by
    intro a
    cases hva : V a
    · rfl
    · exact False.elim (dih_inv_pf_contained_in_base Hops (fun x => S x = true) hInvPF a hva)
  have hV0 : cardFin V = 0 := cardFin_zero_of_false V hVfalse
  have hU_invPF : IsInvPF Hops.toGroupOps (fun a => U a = true) := by
    refine ⟨?_, ?_⟩
    · intro a b ha hb hab
      exact hInvPF.1 (a, false) (b, false) ha hb hab
    · intro a ha hia
      exact hInvPF.2 (a, false) ha hia
  have hUle := mu_inv_le_div_three Hops.toGroupOps U hU_invPF
  rw [hV0, Nat.add_zero]
  exact ⟨rfl, hUle⟩

/-- Theorem 22 (End-to-End Generalized Dicyclic 1/4-Density Upper Bound, Theorem 4.1(2)):
    For any finite abelian group `A` on `Fin n` with involution `z` (`z^2 = 1`) and
    any oriented product-free `S : Fin n × Bool → Bool` in `Dic(A, z)`,
    `2 * (cardFin U + cardFin V) ≤ n` (equivalently `4 * |S| ≤ 2n = |Dic(A, z)|`). -/
theorem dic_inv_pf_card_le_half {n : Nat} (Aops : AbGroupOps (Fin n)) (z : Fin n)
    (hz2 : Aops.mul z z = Aops.one) (S : Fin n × Bool → Bool)
    (hInvPF : IsInvPF (dicOps Aops z hz2) (fun x => S x = true)) :
    let U : Fin n → Bool := fun a => S (a, false)
    let V : Fin n → Bool := fun a => S (a, true)
    2 * (cardFin U + cardFin V) ≤ n := by
  intro U V
  cases hVsz : cardFin V with
  | zero =>
    have hU_invPF : IsInvPF Aops.toGroupOps (fun a => U a = true) := by
      refine ⟨?_, ?_⟩
      · intro a b ha hb hab
        exact hInvPF.1 (a, false) (b, false) ha hb hab
      · intro a ha hia
        exact hInvPF.2 (a, false) ha hia
    have h3 := mu_inv_le_div_three Aops.toGroupOps U hU_invPF
    rw [Nat.add_zero]
    exact Nat.le_trans (Nat.mul_le_mul_right (cardFin U) (Nat.le_succ 2)) h3
  | succ k =>
    have hVpos : 0 < cardFin V := hVsz ▸ Nat.succ_pos k
    rcases cardFin_pos_exists V hVpos with ⟨v, hv⟩
    have h6 := dic_inv_pf_four_sets_disjoint Aops z hz2 (fun x => S x = true) hInvPF v hv
    rcases h6 with ⟨h1, h2, h3, h4, h5, h6⟩
    have hz_inv : Aops.inv z = z := inv_eq_of_mul_eq_one Aops.toGroupOps hz2
    let zV : Fin n → Bool := fun a => V (Aops.mul z a)
    let vU : Fin n → Bool := fun a => U (Aops.mul (Aops.inv v) a)
    let vUi : Fin n → Bool := fun a => U (Aops.mul v (Aops.inv a))
    have hCard_zV : cardFin zV = cardFin V :=
      cardFin_bijection V (Aops.mul z) (Aops.mul z)
        (fun a => by rw [← Aops.mul_assoc, hz2, Aops.one_mul])
        (fun a => by rw [← Aops.mul_assoc, hz2, Aops.one_mul])
    have hCard_vU : cardFin vU = cardFin U :=
      cardFin_bijection U (Aops.mul (Aops.inv v)) (Aops.mul v)
        (fun a => by rw [← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul])
        (fun a => by rw [← Aops.mul_assoc, Aops.inv_mul, Aops.one_mul])
    have hCard_vUi : cardFin vUi = cardFin U :=
      cardFin_bijection U (fun a => Aops.mul v (Aops.inv a)) (fun b => Aops.mul v (Aops.inv b))
        (fun a => by
          rw [inv_mul_rev Aops.toGroupOps, inv_inv Aops.toGroupOps,
              Aops.mul_comm a (Aops.inv v), ← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul])
        (fun b => by
          rw [inv_mul_rev Aops.toGroupOps, inv_inv Aops.toGroupOps,
              Aops.mul_comm b (Aops.inv v), ← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul])
    have hV_zV : ∀ a, V a = true → zV a = false := by
      intro a ha
      cases hza : zV a
      · rfl
      · exact False.elim (h1 a ha hza)
    have hV_vU : ∀ a, V a = true → vU a = false := by
      intro a ha
      cases hua : vU a
      · rfl
      · have heq : Aops.mul v (Aops.mul (Aops.inv v) a) = a := by
          rw [← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul]
        have hno := h2 (Aops.mul (Aops.inv v) a) hua
        rw [heq] at hno
        exact False.elim (hno ha)
    have hV_vUi : ∀ a, V a = true → vUi a = false := by
      intro a ha
      cases hua : vUi a
      · rfl
      · have heq : Aops.mul v (Aops.inv (Aops.mul v (Aops.inv a))) = a := by
          rw [inv_mul_rev Aops.toGroupOps, inv_inv Aops.toGroupOps,
              Aops.mul_comm a (Aops.inv v), ← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul]
        have hno := h3 (Aops.mul v (Aops.inv a)) hua
        rw [heq] at hno
        exact False.elim (hno ha)
    have hzV_vU : ∀ a, zV a = true → vU a = false := by
      intro a hza
      cases hua : vU a
      · rfl
      · have heq : Aops.mul z (Aops.mul z a) = Aops.mul v (Aops.mul (Aops.inv v) a) := by
          rw [← Aops.mul_assoc, hz2, Aops.one_mul, ← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul]
        exact False.elim (h4 (Aops.mul z a) (Aops.mul (Aops.inv v) a) hza hua heq)
    have hzV_vUi : ∀ a, zV a = true → vUi a = false := by
      intro a hza
      cases hua : vUi a
      · rfl
      · have heq : Aops.mul z (Aops.mul z a) = Aops.mul v (Aops.inv (Aops.mul v (Aops.inv a))) := by
          rw [← Aops.mul_assoc, hz2, Aops.one_mul, inv_mul_rev Aops.toGroupOps,
              inv_inv Aops.toGroupOps, Aops.mul_comm a (Aops.inv v),
              ← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul]
        exact False.elim (h5 (Aops.mul z a) (Aops.mul v (Aops.inv a)) hza hua heq)
    have hvU_vUi : ∀ a, vU a = true → vUi a = false := by
      intro a hua
      cases huia : vUi a
      · rfl
      · have heq : Aops.mul v (Aops.mul (Aops.inv v) a) =
            Aops.mul v (Aops.inv (Aops.mul v (Aops.inv a))) := by
          rw [← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul, inv_mul_rev Aops.toGroupOps,
              inv_inv Aops.toGroupOps, Aops.mul_comm a (Aops.inv v),
              ← Aops.mul_assoc, Aops.mul_inv, Aops.one_mul]
        exact False.elim (h6 (Aops.mul (Aops.inv v) a) (Aops.mul v (Aops.inv a)) hua huia heq)
    have h4le := cardFin_four_disjoint_le V zV vU vUi hV_zV hV_vU hV_vUi hzV_vU hzV_vUi hvU_vUi
    rw [hCard_zV, hCard_vU, hCard_vUi] at h4le
    rw [← hVsz]
    have hEqSum : 2 * (cardFin U + cardFin V) = cardFin V + cardFin V + cardFin U + cardFin U := by
      calc 2 * (cardFin U + cardFin V)
          = (cardFin U + cardFin V) + (cardFin U + cardFin V) := Nat.two_mul _
        _ = (cardFin V + cardFin U) + (cardFin V + cardFin U) := by rw [Nat.add_comm (cardFin U) (cardFin V)]
        _ = ((cardFin V + cardFin U) + cardFin V) + cardFin U := (Nat.add_assoc _ _ _).symm
        _ = (cardFin V + (cardFin U + cardFin V)) + cardFin U := by rw [Nat.add_assoc (cardFin V) (cardFin U) (cardFin V)]
        _ = (cardFin V + (cardFin V + cardFin U)) + cardFin U := by rw [Nat.add_comm (cardFin U) (cardFin V)]
        _ = ((cardFin V + cardFin V) + cardFin U) + cardFin U := by rw [Nat.add_assoc (cardFin V) (cardFin V) (cardFin U)]
    rw [hEqSum]
    exact h4le

#print axioms pf_disjoint_translate
#print axioms half_order_rigidity_subgroup
#print axioms inv_pf_three_sets_disjoint
#print axioms third_order_rigidity_normal_subgroup
#print axioms pullback_preserves_pf_sym_inv
#print axioms sym_pf_zero_iff_exp_three
#print axioms inv_pf_zero_iff_exp_le_two
#print axioms dih_inv_pf_contained_in_base
#print axioms dic_inv_pf_four_sets_disjoint
#print axioms cardFin_bijection
#print axioms cardFin_disjoint_add
#print axioms cardFin_three_disjoint_le
#print axioms cardFin_four_disjoint_le
#print axioms cardFin_two_compl_eq_of_sum_eq
#print axioms cardFin_compl_eq_of_sum_eq
#print axioms mu_le_div_two
#print axioms half_order_rigidity_end_to_end
#print axioms mu_inv_le_div_three
#print axioms third_order_rigidity_end_to_end
#print axioms involution_pair_bound
#print axioms dih_inv_pf_card_le_div_six
#print axioms dic_inv_pf_card_le_half

end OrientedProductFreeDichotomy
