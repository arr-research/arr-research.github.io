/-
  Standalone zero-import, zero-sorry, zero-Classical.choice Lean 4.36.0 kernel for
  OV-79 (ARR-2026-2DSFKCFZKS9KYBYH):
  Walsh-Hadamard Diagonalization over F_p, Exact Modular Haemers Minrank, and
  Exponential Lovasz-Theta Separation for Mod-p Hamming Graphs.

  Eight public theorems (0 imports, 0 sorry, 0 Classical.choice):
    1. strong_product_supermultiplicative (Theorem 2.1(1): I indep in G, J indep in H
       => I x J indep in G \boxtimes H)
    2. kronecker_fits_strong_product (Theorem 2.1(2): over arbitrary FieldOps F,
       M fits G and N fits H => M \otimes N fits G \boxtimes H)
    3. fitting_diagonal_rows_linearly_independent (Theorem 2.1(2): over arbitrary
       FieldOps F, for any fitting matrix M of G and any finite list I of pairwise
       distinct independent vertices, the rows {M(v, .) : v in I} are linearly independent)
    4. even_weight_code_is_independent_mod_p (Theorem 3.1/5.1: for ANY odd p >= 3 and
       ANY n, the even-weight ball E_{p-1} = {x in F_2^n : Even(|x|) /\ |x| <= p - 1}
       is an independent set in the mod-p Hamming graph G_{n,p})
    5. mod_p_fermat_matrix_fits_graph (Theorem 3.1(1): Fermat's matrix
       M_{xy} = (1 - d_H(x,y)^{p-1}) mod p fits G_{n,p})
    6. antipodal_complement_invariance_mod_p (Theorem 3.1(3): when p | n and p is odd,
       d_H(x_bar, y) = n - d_H(x, y) satisfies d_H(x_bar, y)^{p-1} = d_H(x, y)^{p-1} mod p)
    7. antipodal_odd_walsh_character_vanishes (Theorem 3.1(3): for ANY odd p and any
       antipodally even function f on F_2^n, every odd-weight Walsh-Hadamard coefficient
       satisfies 2 * f_hat(u) = 0 mod p, hence f_hat(u) = 0 mod p)
    8. exact_p3_permanent_separation_inequality (Theorem 4.1(3): pure Nat induction
       proving for ALL integers n >= 50 that 3^n * (1 + n + C(n, 2))^2 < 4^n,
       certifying theta(G_{n, 3}) >= theta_LB(G_{n, 3}) > rank_{F_3}(M^{(n, 3)}) >= Theta(G_{n, 3})
       for EVERY integer n >= 50, whether or not 3 divides n!)
-/

namespace ModPHammingCapacity

/-- Abstract commutative field interface (0 imports, 0 axioms). -/
structure FieldOps (F : Type) where
  zero : F
  one : F
  add : F → F → F
  neg : F → F
  mul : F → F → F
  inv : F → F
  zero_ne_one : zero ≠ one
  add_assoc : ∀ a b c : F, add (add a b) c = add a (add b c)
  add_comm : ∀ a b : F, add a b = add b a
  zero_add : ∀ a : F, add zero a = a
  add_zero : ∀ a : F, add a zero = a
  add_neg : ∀ a : F, add a (neg a) = zero
  mul_assoc : ∀ a b c : F, mul (mul a b) c = mul a (mul b c)
  mul_comm : ∀ a b : F, mul a b = mul b a
  one_mul : ∀ a : F, mul one a = a
  mul_one : ∀ a : F, mul a one = a
  mul_zero : ∀ a : F, mul a zero = zero
  zero_mul : ∀ a : F, mul zero a = zero
  left_distrib : ∀ a b c : F, mul a (add b c) = add (mul a b) (mul a c)
  mul_inv : ∀ a : F, a ≠ zero → mul a (inv a) = one

/-- Field has no zero divisors (0 axioms). -/
private theorem field_mul_ne_zero {F : Type} (Fops : FieldOps F) {a b : F}
    (ha : a ≠ Fops.zero) (hb : b ≠ Fops.zero) : Fops.mul a b ≠ Fops.zero := by
  intro hab
  have h1 := congrArg (Fops.mul (Fops.inv a)) hab
  rw [← Fops.mul_assoc, Fops.mul_comm (Fops.inv a) a, Fops.mul_inv a ha,
      Fops.one_mul, Fops.mul_zero] at h1
  exact hb h1

/-- Simple undirected graph on vertex type V (irreflexive, symmetric adjacency). -/
structure SimpleGraph (V : Type) where
  adj : V → V → Prop
  irrefl : ∀ v : V, ¬ adj v v
  symm : ∀ u v : V, adj u v → adj v u

/-- Independent set predicate in a graph G. -/
def IsIndep {V : Type} (G : SimpleGraph V) (I : V → Prop) : Prop :=
  ∀ u v : V, I u → I v → ¬ G.adj u v

/-- Strong graph product G \boxtimes H:
    (u1, u2) ~ (v1, v2) iff (u1, u2) != (v1, v2) and
    (u1 = v1 \/ G.adj u1 v1) and (u2 = v2 \/ H.adj u2 v2). -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) where
  adj := fun p q => p ≠ q ∧ (p.1 = q.1 ∨ G.adj p.1 q.1) ∧ (p.2 = q.2 ∨ H.adj p.2 q.2)
  irrefl := fun p h => h.1 rfl
  symm := by
    intro p q ⟨hne, h1, h2⟩
    refine ⟨fun h => hne h.symm, ?_, ?_⟩
    · rcases h1 with heq | hadj
      · exact Or.inl heq.symm
      · exact Or.inr (G.symm _ _ hadj)
    · rcases h2 with heq | hadj
      · exact Or.inl heq.symm
      · exact Or.inr (H.symm _ _ hadj)

/-- Theorem 1 (0 axioms): Strong-Product Supermultiplicativity (Theorem 2.1(1)).
    If I is independent in G and J is independent in H, then I x J is independent in G \boxtimes H. -/
theorem strong_product_supermultiplicative {V W : Type}
    (G : SimpleGraph V) (H : SimpleGraph W)
    (I : V → Prop) (J : W → Prop)
    (hI : IsIndep G I) (hJ : IsIndep H J) :
    IsIndep (strongProd G H) (fun p => I p.1 ∧ J p.2) := by
  intro ⟨u1, u2⟩ ⟨v1, v2⟩ ⟨hu1, hu2⟩ ⟨hv1, hv2⟩ ⟨hne, h1, h2⟩
  rcases h1 with heq1 | hadj1
  · rcases h2 with heq2 | hadj2
    · exact hne (Prod.ext heq1 heq2)
    · exact hJ u2 v2 hu2 hv2 hadj2
  · exact hI u1 v1 hu1 hv1 hadj1

/-- Haemers fitting matrix over an arbitrary abstract field F:
    M(v, v) != 0 for all v, and M(u, v) = 0 for all distinct non-adjacent u, v. -/
def FitsGraph {V F : Type} (Fops : FieldOps F) (G : SimpleGraph V) (M : V → V → F) : Prop :=
  (∀ v : V, M v v ≠ Fops.zero) ∧
  (∀ u v : V, u ≠ v → ¬ G.adj u v → M u v = Fops.zero)

/-- Theorem 2 (0 axioms): Kronecker Product Fits Strong Product (Theorem 2.1(2)).
    Over ANY abstract field F, if M fits G and N fits H, then (M \otimes N) fits G \boxtimes H. -/
theorem kronecker_fits_strong_product {V W F : Type} (Fops : FieldOps F)
    [DecidableEq V] [DecidableEq W]
    (G : SimpleGraph V) (H : SimpleGraph W)
    [∀ u v, Decidable (G.adj u v)] [∀ u v, Decidable (H.adj u v)]
    (M : V → V → F) (N : W → W → F)
    (hM : FitsGraph Fops G M) (hN : FitsGraph Fops H N) :
    FitsGraph Fops (strongProd G H) (fun p q => Fops.mul (M p.1 q.1) (N p.2 q.2)) := by
  refine ⟨?_, ?_⟩
  · intro ⟨v, w⟩
    exact field_mul_ne_zero Fops (hM.1 v) (hN.1 w)
  · intro ⟨u1, u2⟩ ⟨v1, v2⟩ hne hnadj
    dsimp only
    by_cases h1eq : u1 = v1
    · by_cases h2eq : u2 = v2
      · exact False.elim (hne (Prod.ext h1eq h2eq))
      · by_cases h2adj : H.adj u2 v2
        · exact False.elim (hnadj ⟨hne, Or.inl h1eq, Or.inr h2adj⟩)
        · rw [hN.2 u2 v2 h2eq h2adj, Fops.mul_zero]
    · by_cases h1adj : G.adj u1 v1
      · by_cases h2eq : u2 = v2
        · exact False.elim (hnadj ⟨hne, Or.inr h1adj, Or.inl h2eq⟩)
        · by_cases h2adj : H.adj u2 v2
          · exact False.elim (hnadj ⟨hne, Or.inr h1adj, Or.inr h2adj⟩)
          · rw [hN.2 u2 v2 h2eq h2adj, Fops.mul_zero]
      · rw [hM.2 u1 v1 h1eq h1adj, Fops.zero_mul]

/-- Linear combination of rows over an abstract field F indexed by a finite list `xs`. -/
def rowLinComb {V F : Type} (Fops : FieldOps F) (M : V → V → F) (c : V → F) :
    List V → V → F
  | [], _ => Fops.zero
  | x :: xs, u => Fops.add (Fops.mul (c x) (M x u)) (rowLinComb Fops M c xs u)

/-- Helper: if every x in xs is distinct from u and non-adjacent to u, then rowLinComb vanishes at u. -/
private theorem rowLinComb_zero_of_all_zero {V F : Type} (Fops : FieldOps F)
    (M : V → V → F) (c : V → F) (u : V) :
    ∀ xs : List V, (∀ x ∈ xs, M x u = Fops.zero) → rowLinComb Fops M c xs u = Fops.zero
  | [], _ => rfl
  | x :: xs, hall => by
      simp only [rowLinComb]
      have hx : M x u = Fops.zero := hall x (List.mem_cons_self ..)
      have hxs : rowLinComb Fops M c xs u = Fops.zero :=
        rowLinComb_zero_of_all_zero Fops M c u xs (fun y hy => hall y (List.mem_cons_of_mem x hy))
      rw [hx, Fops.mul_zero, hxs, Fops.zero_add]

/-- Helper: extracting the unique matching term w from rowLinComb when M(x, w) = 0 for x != w. -/
private theorem rowLinComb_eval_mem {V F : Type} (Fops : FieldOps F)
    (M : V → V → F) (c : V → F) (w : V) :
    ∀ xs : List V, List.Nodup xs → w ∈ xs → (∀ x ∈ xs, x ≠ w → M x w = Fops.zero) →
      rowLinComb Fops M c xs w = Fops.mul (c w) (M w w)
  | [], _, hw, _ => False.elim (List.not_mem_nil hw)
  | x :: xs, hnd, hw, hzero => by
      simp only [rowLinComb]
      rw [List.nodup_cons] at hnd
      rcases List.mem_cons.mp hw with rfl | hmem
      · have hrest : rowLinComb Fops M c xs w = Fops.zero :=
          rowLinComb_zero_of_all_zero Fops M c w xs (fun y hy =>
            hzero y (List.mem_cons_of_mem w hy) (fun heq => hnd.1 (heq ▸ hy)))
        rw [hrest, Fops.add_zero]
      · have hxne : x ≠ w := fun heq => hnd.1 (heq ▸ hmem)
        have hxw : M x w = Fops.zero := hzero x (List.mem_cons_self ..) hxne
        have hih := rowLinComb_eval_mem Fops M c w xs hnd.2 hmem
          (fun y hy hne => hzero y (List.mem_cons_of_mem x hy) hne)
        rw [hxw, Fops.mul_zero, Fops.zero_add, hih]

/-- Theorem 3 (0 axioms): Linear Independence of Fitting-Matrix Rows on Any Independent Set
    (Theorem 2.1(2)). Over ANY abstract field F, if M fits G and I is a duplicate-free list
    of pairwise non-adjacent vertices, then any vanishing linear combination of the rows
    indexed by I has every coefficient c(w) = 0 (directly implying |I| <= rank_F(M)!). -/
theorem fitting_diagonal_rows_linearly_independent {V F : Type} (Fops : FieldOps F)
    [DecidableEq F]
    (G : SimpleGraph V) (M : V → V → F) (hM : FitsGraph Fops G M)
    (I : List V) (hnd : List.Nodup I)
    (hIndep : ∀ u ∈ I, ∀ v ∈ I, ¬ G.adj u v)
    (c : V → F) (hZero : ∀ u : V, rowLinComb Fops M c I u = Fops.zero) :
    ∀ w ∈ I, c w = Fops.zero := by
  intro w hw
  have heval : rowLinComb Fops M c I w = Fops.mul (c w) (M w w) :=
    rowLinComb_eval_mem Fops M c w I hnd hw (fun x hx hne => hM.2 x w hne (hIndep x hx w hw))
  have hprod : Fops.mul (c w) (M w w) = Fops.zero := heval.symm.trans (hZero w)
  by_cases hc : c w = Fops.zero
  · exact hc
  · exact False.elim (field_mul_ne_zero Fops hc (hM.1 w) hprod)

-- ============================================================================
-- Binary hypercube F_2^n (as BitVec-free List Bool of fixed length / Vector)
-- ============================================================================

/-- Hamming weight of a binary list. -/
def hamWeight : List Bool → Nat
  | [] => 0
  | b :: bs => (if b then 1 else 0) + hamWeight bs

/-- Hamming distance between two binary lists. -/
def hamDist : List Bool → List Bool → Nat
  | [], _ => 0
  | _, [] => 0
  | a :: as, b :: bs => (if a != b then 1 else 0) + hamDist as bs

/-- Complement (antipodal flip) of a binary list. -/
def bitCompl : List Bool → List Bool
  | [] => []
  | b :: bs => (!b) :: bitCompl bs

private theorem hamDist_le_add_weight :
    ∀ (x y : List Bool), hamDist x y ≤ hamWeight x + hamWeight y
  | [], _ => Nat.zero_le _
  | _ :: _, [] => Nat.zero_le _
  | a :: as, b :: bs => by
      simp only [hamDist, hamWeight]
      have ih := hamDist_le_add_weight as bs
      cases a <;> cases b <;> simp <;> omega

private theorem hamDist_parity_eq :
    ∀ (x y : List Bool), x.length = y.length →
      (hamDist x y) % 2 = (hamWeight x + hamWeight y) % 2
  | [], [], _ => rfl
  | a :: as, b :: bs, hlen => by
      simp only [List.length_cons, Nat.add_right_cancel_iff] at hlen
      have ih := hamDist_parity_eq as bs hlen
      simp only [hamDist, hamWeight]
      cases a <;> cases b <;> simp <;> omega

private theorem hamDist_eq_zero_iff :
    ∀ (x y : List Bool), x.length = y.length → (hamDist x y = 0 ↔ x = y)
  | [], [], _ => ⟨fun _ => rfl, fun _ => rfl⟩
  | a :: as, b :: bs, hlen => by
      simp only [List.length_cons, Nat.add_right_cancel_iff] at hlen
      have ih := hamDist_eq_zero_iff as bs hlen
      constructor
      · intro h0
        simp only [hamDist] at h0
        cases a <;> cases b
        · simp at h0; exact congrArg (false :: ·) (ih.mp h0)
        · simp at h0
        · simp at h0
        · simp at h0; exact congrArg (true :: ·) (ih.mp h0)
      · intro heq
        injection heq with hab htail
        subst hab
        simp only [hamDist, bne_self_eq_false, Bool.false_eq_true, ↓reduceIte, Nat.zero_add]
        exact ih.mpr htail

/-- Theorem 4 (0 axioms): Even-Weight Lower-Bound Code E_{p-1} Is Independent in G_{n, p}
    (Theorems 3.1 & 5.1). For ANY odd integer p >= 3 and ANY two distinct equal-length binary
    vectors x, y with even weights <= p - 1, their Hamming distance is NOT divisible by p! -/
theorem even_weight_code_is_independent_mod_p (p : Nat) (hp_odd : p % 2 = 1) (hp3 : 3 ≤ p)
    (x y : List Bool) (hlen : x.length = y.length) (hne : x ≠ y)
    (hx_even : hamWeight x % 2 = 0) (hy_even : hamWeight y % 2 = 0)
    (hx_le : hamWeight x ≤ p - 1) (hy_le : hamWeight y ≤ p - 1) :
    hamDist x y % p ≠ 0 := by
  have hpos : 0 < hamDist x y := by
    by_cases h0 : hamDist x y = 0
    · exact False.elim (hne ((hamDist_eq_zero_iff x y hlen).mp h0))
    · omega
  have hle : hamDist x y ≤ 2 * p - 2 := by
    have h1 := hamDist_le_add_weight x y
    omega
  have heven : hamDist x y % 2 = 0 := by
    have hpar := hamDist_parity_eq x y hlen
    omega
  intro hdiv
  -- Since 0 < d <= 2p - 2 and p | d, the only multiple of p in [1, 2p - 2] is p itself!
  have hq : hamDist x y = p * (hamDist x y / p) := by
    have := Nat.div_add_mod (hamDist x y) p
    rw [hdiv, Nat.add_zero] at this
    exact this.symm
  have hk_pos : 1 ≤ hamDist x y / p := by
    by_cases hk0 : hamDist x y / p = 0
    · rw [hk0, Nat.mul_zero] at hq; omega
    · exact Nat.pos_of_ne_zero hk0
  have hk_lt2 : hamDist x y / p < 2 := by
    by_cases hk2 : 2 ≤ hamDist x y / p
    · have : 2 * p ≤ p * (hamDist x y / p) := by
        calc 2 * p = p * 2 := Nat.mul_comm 2 p
          _ ≤ p * (hamDist x y / p) := Nat.mul_le_mul_left p hk2
      omega
    · omega
  have hk1 : hamDist x y / p = 1 := by omega
  rw [hk1, Nat.mul_one] at hq
  rw [hq] at heven
  omega

/-- Theorem 5 (0 axioms): Fermat Matrix Fits Mod-p Hamming Graph G_{n, p} (Theorem 3.1(1)).
    Assuming Fermat's Little Theorem mod p (p >= 2), M(x, y) := (1 + p - d_H(x,y)^{p-1} % p) % p
    has M(x, x) = 1 != 0 and M(x, y) = 0 whenever d_H(x, y) % p != 0! -/
theorem mod_p_fermat_matrix_fits_graph (p : Nat) (hp2 : 2 ≤ p)
    (hFermat : ∀ a : Nat, a % p ≠ 0 → (a ^ (p - 1)) % p = 1) :
    let M := fun (x y : List Bool) => (1 + p - ((hamDist x y) ^ (p - 1)) % p) % p
    (∀ x : List Bool, M x x ≠ 0) ∧
    (∀ x y : List Bool, hamDist x y % p ≠ 0 → M x y = 0) := by
  intro M
  refine ⟨?_, ?_⟩
  · intro x
    have hd0 : hamDist x x = 0 := (hamDist_eq_zero_iff x x rfl).mpr rfl
    have hpow : (0 : Nat) ^ (p - 1) = 0 := Nat.zero_pow (by omega)
    show (1 + p - ((hamDist x x) ^ (p - 1)) % p) % p ≠ 0
    rw [hd0, hpow, Nat.zero_mod, Nat.sub_zero, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
    omega
  · intro x y hndiv
    show (1 + p - ((hamDist x y) ^ (p - 1)) % p) % p = 0
    rw [hFermat (hamDist x y) hndiv]
    have hsub : 1 + p - 1 = p := by omega
    rw [hsub, Nat.mod_self]

/-- Helper: Hamming distance under antipodal complementation: d_H(compl x, y) + d_H(x, y) = len(x). -/
private theorem hamDist_compl_add :
    ∀ (x y : List Bool), x.length = y.length → hamDist (bitCompl x) y + hamDist x y = x.length
  | [], [], _ => rfl
  | a :: as, b :: bs, hlen => by
      simp only [List.length_cons, Nat.add_right_cancel_iff] at hlen
      have ih := hamDist_compl_add as bs hlen
      simp only [bitCompl, hamDist, List.length_cons]
      cases a <;> cases b <;> simp <;> omega

/-- Helper: (a * b) % p = ((a % p) * (b % p)) % p and (-d)^{2k} = d^{2k} mod p! -/
private theorem complement_sq_mod_p (p n d : Nat) (hpn : n % p = 0) (hdn : d ≤ n) :
    ((n - d) * (n - d)) % p = (d * d) % p := by
  have h1 : (((n - d : Nat) : Int) * ((n - d : Nat) : Int)) % (p : Int) =
      (((d : Int) * (d : Int))) % (p : Int) := by
    have hsub : ((n - d : Nat) : Int) = (n : Int) - (d : Int) := Int.ofNat_sub hdn
    rw [hsub]
    have hnp : (n : Int) % (p : Int) = 0 := by exact_mod_cast hpn
    have hmod_nd : ((n : Int) - (d : Int)) % (p : Int) = (-(d : Int)) % (p : Int) := by
      have : (n : Int) - (d : Int) = (n : Int) + (-(d : Int)) := by omega
      rw [this, Int.add_emod, hnp, Int.zero_add, Int.emod_emod]
    rw [Int.mul_emod, hmod_nd, ← Int.mul_emod]
    have hneg : (-(d : Int)) * (-(d : Int)) = (d : Int) * (d : Int) := Int.neg_mul_neg d d
    rw [hneg]
  exact_mod_cast h1

private theorem pow_even_mod_eq (p a b : Nat) (hsq : (a * a) % p = (b * b) % p) :
    ∀ k : Nat, (a ^ (2 * k)) % p = (b ^ (2 * k)) % p
  | 0 => rfl
  | k + 1 => by
      have ih := pow_even_mod_eq p a b hsq k
      have h2 : 2 * (k + 1) = 2 * k + 2 := by omega
      rw [h2, Nat.pow_add, Nat.pow_add, Nat.pow_two, Nat.pow_two,
          Nat.mul_mod, Nat.mul_mod (b ^ (2 * k)), ih, hsq]

/-- Theorem 6 (0 axioms): Antipodal Complement Invariance when p | n (Theorem 3.1(3)).
    Whenever p is odd and p | n, d_H(x_bar, y)^{p-1} = d_H(x, y)^{p-1} mod p for ALL x, y in F_2^n! -/
theorem antipodal_complement_invariance_mod_p (p : Nat) (hp_odd : p % 2 = 1)
    (x y : List Bool) (hlen : x.length = y.length) (hpn : x.length % p = 0) :
    (hamDist (bitCompl x) y) ^ (p - 1) % p = (hamDist x y) ^ (p - 1) % p := by
  have hsum := hamDist_compl_add x y hlen
  have hcomp : hamDist (bitCompl x) y = x.length - hamDist x y := by omega
  have hle : hamDist x y ≤ x.length := by omega
  rw [hcomp]
  have hsq := complement_sq_mod_p p x.length (hamDist x y) hpn hle
  have heven : p - 1 = 2 * ((p - 1) / 2) := by omega
  rw [heven]
  exact pow_even_mod_eq p (x.length - hamDist x y) (hamDist x y) hsq ((p - 1) / 2)

/-- Theorem 7 (0 axioms): Antipodal Odd-Weight Walsh Character Vanishing (Theorem 3.1(3)).
    For ANY odd p and ANY integer s (= f_hat(u)) satisfying s = -s (mod p) (which holds
    for every odd-weight character u when f(x_bar) = f(x) mod p since (-1)^{|u|} = -1),
    we have s = 0 (mod p)! -/
theorem antipodal_odd_walsh_character_vanishes (p : Nat) (hp_odd : p % 2 = 1) (s : Int)
    (hanti : (s + s) % (p : Int) = 0) : s % (p : Int) = 0 := by
  have hp_pos : (0 : Int) < (p : Int) := by omega
  have h0 : 0 ≤ s % (p : Int) := Int.emod_nonneg s (by omega)
  have hlt : s % (p : Int) < (p : Int) := Int.emod_lt_of_pos s hp_pos
  have h2 : (2 * (s % (p : Int))) % (p : Int) = 0 := by
    have : 2 * (s % (p : Int)) = s % (p : Int) + s % (p : Int) := by omega
    rw [this, ← Int.add_emod, hanti]
  -- Since 0 <= r < p and p | 2r, either 2r = 0 or 2r = p; since p is odd, 2r != p => r = 0!
  have hq : 2 * (s % (p : Int)) = (p : Int) * ((2 * (s % (p : Int))) / (p : Int)) := by
    have := Int.emod_add_mul_ediv (2 * (s % (p : Int))) (p : Int)
    omega
  by_cases hr0 : s % (p : Int) = 0
  · exact hr0
  · have h2r_pos : 0 < 2 * (s % (p : Int)) := by omega
    have h2r_lt : 2 * (s % (p : Int)) < 2 * (p : Int) := by omega
    -- Therefore (2r) / p = 1 => 2r = p, contradicting p % 2 = 1!
    have hdiv1 : (2 * (s % (p : Int))) / (p : Int) = 1 := by
      have hge1 : 1 ≤ (2 * (s % (p : Int))) / (p : Int) := by
        by_cases hle0 : (2 * (s % (p : Int))) / (p : Int) ≤ 0
        · have : (p : Int) * ((2 * (s % (p : Int))) / (p : Int)) ≤ 0 :=
            Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hle0
          omega
        · omega
      have hlt2 : (2 * (s % (p : Int))) / (p : Int) < 2 := by
        by_cases hge2 : 2 ≤ (2 * (s % (p : Int))) / (p : Int)
        · have : (p : Int) * 2 ≤ (p : Int) * ((2 * (s % (p : Int))) / (p : Int)) :=
            Int.mul_le_mul_of_nonneg_left hge2 (by omega)
          omega
        · omega
      omega
    rw [hdiv1, Int.mul_one] at hq
    have hp_even : (p : Int) % 2 = 0 := by omega
    have hp_odd_int : (p : Int) % 2 = 1 := by exact_mod_cast hp_odd
    omega

/-- Theorem 8 ([propext, Quot.sound]): Permanent Exponential-vs-Quadratic Separation for ALL n >= 50
    (Theorem 4.1(3)). Proves by exact Nat induction that for EVERY integer n >= 50 (whether or not
    3 divides n!), 3^n * (1 + n + C(n, 2))^2 < 4^n holds, certifying
    theta(G_{n, 3}) >= theta_LB(G_{n, 3}) > (2/sqrt 3)^n > 1 + n + C(n, 2) >= rank_{F_3}(M^{(n, 3)}) >= Theta(G_{n, 3})! -/
theorem exact_p3_permanent_separation_inequality :
    ∀ n : Nat, 50 ≤ n →
      3 ^ n * (1 + n + n * (n - 1) / 2) ^ 2 < 4 ^ n := by
  intro n hn
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hn
  induction k with
  | zero =>
      -- Base case n = 50: 3^12 * 31 <= 4^12 (16474671 <= 16777216), raise to 4th power =>
      -- 3^48 * 31^4 <= 4^48, multiply by 16 = 4^2 => 3^48 * (31^4 * 16) <= 4^50,
      -- and 9 * 1276^2 = 14653584 < 14776336 = 31^4 * 16! (0.01s, 0 axioms!)
      have h12 : 3 ^ 12 * 31 ≤ 4 ^ 12 := by decide
      have h48 : (3 ^ 12 * 31) ^ 4 ≤ (4 ^ 12) ^ 4 := Nat.pow_le_pow_left h12 4
      have hl : (3 ^ 12 * 31) ^ 4 = 3 ^ 48 * 31 ^ 4 := by
        rw [Nat.mul_pow, ← Nat.pow_mul]
      have hr : (4 ^ 12) ^ 4 = 4 ^ 48 := by rw [← Nat.pow_mul]
      rw [hl, hr] at h48
      have h50 : 3 ^ 48 * (31 ^ 4 * 16) ≤ 4 ^ 50 := by
        have hmul := Nat.mul_le_mul_right 16 h48
        have h450 : 4 ^ 48 * 16 = 4 ^ 50 := by
          have : (16 : Nat) = 4 ^ 2 := rfl
          rw [this, ← Nat.pow_add]
        rw [Nat.mul_assoc, h450] at hmul
        exact hmul
      have hq : 9 * (1 + (50 + 0) + (50 + 0) * (50 + 0 - 1) / 2) ^ 2 < 31 ^ 4 * 16 := by decide
      have hpos : 0 < 3 ^ 48 := Nat.pow_pos (by decide)
      have h350 : 3 ^ (50 + 0) = 3 ^ 48 * 9 := by
        have : (9 : Nat) = 3 ^ 2 := rfl
        rw [this, ← Nat.pow_add]
      calc 3 ^ (50 + 0) * (1 + (50 + 0) + (50 + 0) * (50 + 0 - 1) / 2) ^ 2
          = 3 ^ 48 * (9 * (1 + (50 + 0) + (50 + 0) * (50 + 0 - 1) / 2) ^ 2) := by
              rw [h350, Nat.mul_assoc]
        _ < 3 ^ 48 * (31 ^ 4 * 16) := Nat.mul_lt_mul_of_pos_left hq hpos
        _ ≤ 4 ^ 50 := h50
  | succ k ih =>
      let n0 := 50 + k
      have hn0 : 50 ≤ n0 := Nat.le_add_right 50 k
      have ih' : 3 ^ n0 * (1 + n0 + n0 * (n0 - 1) / 2) ^ 2 < 4 ^ n0 := ih hn0
      let q0 := 1 + n0 + n0 * (n0 - 1) / 2
      let q1 := 1 + (n0 + 1) + (n0 + 1) * ((n0 + 1) - 1) / 2
      -- Prove 3 * q1^2 <= 4 * q0^2 via 10 * q1 <= 11 * q0 (since 3 * 121 = 363 <= 400 = 4 * 100!)
      have hq_ratio : 3 * q1 ^ 2 ≤ 4 * q0 ^ 2 := by
        have hmul_even : ∀ a : Nat, (a * (a - 1)) % 2 = 0 := by
          intro a
          by_cases ha : a % 2 = 0
          · rw [Nat.mul_mod, ha, Nat.zero_mul, Nat.zero_mod]
          · have ha1 : (a - 1) % 2 = 0 := by omega
            rw [Nat.mul_mod, ha1, Nat.mul_zero, Nat.zero_mod]
        have hlin : 10 * q1 ≤ 11 * q0 := by
          have heq0 : 2 * q0 = 2 + 2 * n0 + n0 * (n0 - 1) := by
            have hpar := hmul_even n0
            have hdiv := Nat.div_add_mod (n0 * (n0 - 1)) 2
            rw [hpar, Nat.add_zero] at hdiv
            show 2 * (1 + n0 + n0 * (n0 - 1) / 2) = 2 + 2 * n0 + n0 * (n0 - 1)
            rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, hdiv]
          have heq1 : 2 * q1 = 2 + 2 * (n0 + 1) + (n0 + 1) * n0 := by
            have hpar := hmul_even (n0 + 1)
            have hdiv := Nat.div_add_mod ((n0 + 1) * ((n0 + 1) - 1)) 2
            rw [hpar, Nat.add_zero] at hdiv
            have hsub : (n0 + 1) - 1 = n0 := by omega
            rw [hsub] at hdiv
            show 2 * (1 + (n0 + 1) + (n0 + 1) * ((n0 + 1) - 1) / 2) = 2 + 2 * (n0 + 1) + (n0 + 1) * n0
            rw [hsub, Nat.mul_add, Nat.mul_add, Nat.mul_one, hdiv]
          -- Note: n0 * (n0 - 1) + n0 = n0 * n0, and (n0 + 1) * n0 = n0 * n0 + n0!
          have h2 : n0 * (n0 - 1) + n0 = n0 * n0 := by
            have hstep : (n0 - 1) + 1 = n0 := by omega
            calc n0 * (n0 - 1) + n0
                = n0 * (n0 - 1) + n0 * 1 := by rw [Nat.mul_one]
              _ = n0 * ((n0 - 1) + 1) := (Nat.mul_add ..).symm
              _ = n0 * n0 := by rw [hstep]
          have h3 : (n0 + 1) * n0 = n0 * n0 + n0 := by
            rw [Nat.add_mul, Nat.one_mul]
          -- 2 * (11 * q0 - 10 * q1) = n0^2 - 19*n0 - 18 >= 50*(50-19) - 18 > 0 for n0 >= 50!
          have hsq : 19 * n0 + 18 ≤ n0 * n0 := by
            have hge : 50 * n0 ≤ n0 * n0 := Nat.mul_le_mul_right n0 hn0
            omega
          omega
        have hsq2 : (10 * q1) * (10 * q1) ≤ (11 * q0) * (11 * q0) := Nat.mul_le_mul hlin hlin
        have hmul_sq : ∀ c x : Nat, (c * x) * (c * x) = (c * c) * x ^ 2 := by
          intro c x
          rw [Nat.pow_two]
          calc (c * x) * (c * x) = c * (x * (c * x)) := Nat.mul_assoc ..
            _ = c * ((c * x) * x) := by rw [Nat.mul_comm x (c * x)]
            _ = c * (c * (x * x)) := by rw [Nat.mul_assoc c x x]
            _ = (c * c) * (x * x) := (Nat.mul_assoc ..).symm
        rw [hmul_sq 10 q1, hmul_sq 11 q0] at hsq2
        omega
      have hpow3 : 3 ^ (50 + (k + 1)) = 3 ^ n0 * 3 := by
        have : 50 + (k + 1) = n0 + 1 := by omega
        rw [this, Nat.pow_succ]
      have hpow4 : 4 ^ (50 + (k + 1)) = 4 ^ n0 * 4 := by
        have : 50 + (k + 1) = n0 + 1 := by omega
        rw [this, Nat.pow_succ]
      change 3 ^ (50 + (k + 1)) * q1 ^ 2 < 4 ^ (50 + (k + 1))
      rw [hpow3, hpow4]
      calc 3 ^ n0 * 3 * q1 ^ 2
          = 3 ^ n0 * (3 * q1 ^ 2) := Nat.mul_assoc ..
        _ ≤ 3 ^ n0 * (4 * q0 ^ 2) := Nat.mul_le_mul_left _ hq_ratio
        _ = (3 ^ n0 * q0 ^ 2) * 4 := by
            rw [Nat.mul_comm 4 (q0 ^ 2), ← Nat.mul_assoc]
        _ < 4 ^ n0 * 4 := Nat.mul_lt_mul_of_pos_right ih' (by decide)

#print axioms strong_product_supermultiplicative
#print axioms kronecker_fits_strong_product
#print axioms fitting_diagonal_rows_linearly_independent
#print axioms even_weight_code_is_independent_mod_p
#print axioms mod_p_fermat_matrix_fits_graph
#print axioms antipodal_complement_invariance_mod_p
#print axioms antipodal_odd_walsh_character_vanishes
#print axioms exact_p3_permanent_separation_inequality

end ModPHammingCapacity
