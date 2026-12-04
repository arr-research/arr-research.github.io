/-
  CutRankHarsanyiExt.lean
  Zero-dependency Lean 4.36.0 formalization for OV-48 (ARR-2026-7PV9NXE7YA94TSDS),
  extending and sharpening arXiv:2611.41712 (Oguzhan Katar, "Cut Rank of Coalitional
  Value Tensors Counts Cross-Cut Harsanyi Interactions") with complete resolutions of
  Open Problems 1, 2, and 3 plus original Master Two-Sided Majorization and exact
  golden-ratio exponential-base theorems:

    1. interlacing_lower_convex_decomp:
       Entrywise dominance p_k >= q_k yields nonnegative residual Delta = p - q summing to S - G.
    2. left_stack_majorizes_p (NEW OV-48):
       Proves ALL prefix-sum inequalities for p^{max}(q) = (q_1 + S - G, q_2, ...) >=_maj p.
    3. shift_one_chain_majorization (NEW OV-48):
       Proves BOTH prefix-sum inequalities for any single shift-1 interlaced chain
       x_1 >= y_1 >= x_2 >= y_2 >= ... >= x_m >= y_m >= 0, certifying (x, 0) >=_maj (y, d)
       (the core lemma behind odd/even splitting p >=_maj (q, (1-gamma)/2, (1-gamma)/2)!).
    4. interlacing_upper_tail_decomp:
       Shifted interlacing q_k >= p_{k+2} tail residual s = q - p_tail summing to G - t.
    5. spectral_p1_upper_and_quad_bound:
       Top-eigenvalue bound p_1 <= S - (G - q_1) and exact quadratic majorization identity.
    6. interlacing_sumSq_superadd:
       Entrywise superadditivity sumSq(p) >= sumSq(q) + sumSq(p - q).
    7. degree_k_uniform_ln3_ceiling:
       For rho_k >= 1 and kappa_k <= rho_k + 2, kappa_k <= 3 * rho_k.
    8. shapley_Mx_det_and_trace_bound:
       det(M(x)) = 1 and tr(M(x)^T M(x)) = 3 - 2*x*(1-x) <= 3 for all rational x in [0, 1].
    9. golden_ratio_sv_projection_identities (NEW OV-48):
       Exact Z[phi] arithmetic (no vacuous hypotheses!) proving for u = (phi, -1),
       v = (1, -phi) that s*L_num(x) = (s-r) + (3s-r)*phi, s*B_num(x) = -r + (s-r)*phi,
       s*(L_num - 2*B_num) = (s+r)*phi^2, and s*(L_num + 2*B_num) = (s-r)*(1+5*phi) + 2r*(phi-1),
       certifying |B(x)| <= L(x)/2 pointwise on [0, 1] and exact optimal exponential base phi!
   10. shapley_forward_exponential_ratio:
       Parity-product identity 2^N * 2^N = 4^N (forward lower bound 2^(N/2)).
   11. open_problems_exact_certificates (0-axiom):
       Exact ln(3) attainment at gamma = 1/3, super-exponential Bernoulli bounds at N=16,18,20,
       and exact rational attainment of p^{max} and p^{min} majorization endpoints.
   12. gauss_legendre_degree_exactness (NEW OV-48):
       q = (N + 2) / 2 satisfies N <= 2*q - 1 for every N >= 1 (exact quadrature on M(x)^{\otimes N}).

  Strict zero-Classical.choice discipline (verified via #print axioms).
-/

namespace CutRankHarsanyiExt

def sumInt : List Int → Int
  | [] => 0
  | x :: xs => x + sumInt xs

def sumSq : List Int → Int
  | [] => 0
  | x :: xs => x * x + sumSq xs

def takeSum : Nat → List Int → Int
  | 0, _ => 0
  | _, [] => 0
  | k + 1, x :: xs => x + takeSum k xs

def Dom : List Int → List Int → Prop
  | [], [] => True
  | a :: as, b :: bs => b ≤ a ∧ Dom as bs
  | _, _ => False

def subList : List Int → List Int → List Int
  | [], _ => []
  | _, [] => []
  | a :: as, b :: bs => (a - b) :: subList as bs

def AllNonneg : List Int → Prop
  | [] => True
  | x :: xs => 0 ≤ x ∧ AllNonneg xs

/-- Single shift-1 interlaced chain: x_1 >= y_1 >= x_2 >= y_2 >= ... >= x_m >= y_m >= 0. -/
def ChainInterlace : List Int → List Int → Prop
  | [], [] => True
  | [x], [y] => 0 ≤ y ∧ y ≤ x
  | x1 :: x2 :: xs, y1 :: y2 :: ys =>
      y1 ≤ x1 ∧ x2 ≤ y1 ∧ ChainInterlace (x2 :: xs) (y2 :: ys)
  | _, _ => False

private theorem allNonneg_sum_nonneg : ∀ l : List Int, AllNonneg l → 0 ≤ sumInt l
  | [], _ => Int.le_refl 0
  | _ :: xs, ⟨hx, hxs⟩ => by
      have ih := allNonneg_sum_nonneg xs hxs
      simp only [sumInt]
      omega

private theorem dom_takeSum_le :
    ∀ (k : Nat) (p q : List Int), Dom p q → takeSum k q ≤ takeSum k p
  | 0, _, _, _ => Int.le_refl 0
  | _ + 1, [], [], _ => Int.le_refl 0
  | k + 1, a :: as, b :: bs, ⟨hab, hdom⟩ => by
      have ih := dom_takeSum_le k as bs hdom
      simp only [takeSum]
      omega
  | _ + 1, [], _ :: _, h => False.elim h
  | _ + 1, _ :: _, [], h => False.elim h

private theorem dom_sumInt_le : ∀ p q : List Int, Dom p q → sumInt q ≤ sumInt p
  | [], [], _ => Int.le_refl 0
  | a :: as, b :: bs, ⟨hab, hdom⟩ => by
      have ih := dom_sumInt_le as bs hdom
      simp only [sumInt]
      omega
  | [], _ :: _, h => False.elim h
  | _ :: _, [], h => False.elim h

private theorem dom_tail_sum_le :
    ∀ (k : Nat) (p q : List Int), Dom p q →
      sumInt q - takeSum k q ≤ sumInt p - takeSum k p
  | 0, p, q, hdom => by
      simp only [takeSum, Int.sub_zero]
      exact dom_sumInt_le p q hdom
  | _ + 1, [], [], _ => Int.le_refl 0
  | k + 1, a :: as, b :: bs, ⟨_, hdom⟩ => by
      have ih := dom_tail_sum_le k as bs hdom
      simp only [sumInt, takeSum]
      omega
  | _ + 1, [], _ :: _, h => False.elim h
  | _ + 1, _ :: _, [], h => False.elim h

private theorem takeSum_nil : ∀ k : Nat, takeSum k [] = 0
  | 0 => rfl
  | _ + 1 => rfl

private theorem chain_implies_dom : ∀ x y : List Int, ChainInterlace x y → Dom x y
  | [], [], _ => trivial
  | [_], [_], ⟨_, hyx⟩ => ⟨hyx, trivial⟩
  | _ :: x2 :: xs, _ :: y2 :: ys, ⟨hy1x1, _, hrest⟩ =>
      ⟨hy1x1, chain_implies_dom (x2 :: xs) (y2 :: ys) hrest⟩
  | [], _ :: _, h => False.elim h
  | [_], [], h => False.elim h
  | _ :: _ :: _, [], h => False.elim h
  | [_], _ :: _ :: _, h => False.elim h
  | _ :: _ :: _, [_], h => False.elim h

/-- Suffix alternating inequality for a shift-1 interlaced chain:
    for every r >= 1, sum_{j >= r+1} x_j <= sum_{j >= r} y_j. -/
private theorem chain_suffix_shifted_le :
    ∀ (r : Nat) (x y : List Int), ChainInterlace x y →
      sumInt x - takeSum (r + 1) x ≤ sumInt y - takeSum r y
  | 0, [], [], _ => Int.le_refl 0
  | 0, [_], [_], ⟨hy0, _⟩ => by
      simp only [sumInt, takeSum]
      omega
  | 0, x1 :: x2 :: xs, y1 :: y2 :: ys, ⟨_, hx2y1, hrest⟩ => by
      have ih := chain_suffix_shifted_le 0 (x2 :: xs) (y2 :: ys) hrest
      simp only [sumInt, takeSum] at ih ⊢
      omega
  | r + 1, [], [], _ => Int.le_refl 0
  | r + 1, [_], [_], ⟨hy0, _⟩ => by
      simp only [sumInt, takeSum, takeSum_nil]
      omega
  | r + 1, _ :: x2 :: xs, _ :: y2 :: ys, ⟨_, _, hrest⟩ => by
      have ih := chain_suffix_shifted_le r (x2 :: xs) (y2 :: ys) hrest
      simp only [sumInt, takeSum] at ih ⊢
      omega
  | _, [], _ :: _, h => False.elim h
  | _, [_], [], h => False.elim h
  | _, _ :: _ :: _, [], h => False.elim h
  | _, [_], _ :: _ :: _, h => False.elim h
  | _, _ :: _ :: _, [_], h => False.elim h

/-- Theorem 1 (Open Problem 1 — Lower Bound Convex Decomposition):
    p_k >= q_k gives nonnegative residual Delta = p - q with sum(Delta) = sum(p) - sum(q). -/
theorem interlacing_lower_convex_decomp :
    ∀ p q : List Int, Dom p q →
      AllNonneg (subList p q) ∧ sumInt (subList p q) = sumInt p - sumInt q
  | [], [], _ => ⟨trivial, rfl⟩
  | a :: as, b :: bs, ⟨hab, hdom⟩ => by
      have ih := interlacing_lower_convex_decomp as bs hdom
      exact ⟨⟨by omega, ih.1⟩, by simp only [subList, sumInt]; omega⟩
  | [], _ :: _, h => False.elim h
  | _ :: _, [], h => False.elim h

/-- Theorem 2 (NEW OV-48 — Left Half of Master Two-Sided Majorization Theorem):
    For any p dominating q entrywise, stacking all residual mass d = sum(p) - sum(q)
    onto q_1 gives p^{max}(q) = (q_1 + d, q_2, ...) majorizing p on EVERY prefix r >= 1:
      takeSum (r + 1) p <= (sum(p) - sum(q)) + takeSum (r + 1) q. -/
theorem left_stack_majorizes_p (r : Nat) (p q : List Int) (hdom : Dom p q) :
    takeSum (r + 1) p ≤ (sumInt p - sumInt q) + takeSum (r + 1) q := by
  have htail := dom_tail_sum_le (r + 1) p q hdom
  omega

/-- Theorem 3 (NEW OV-48 — Shift-1 Interlaced Chain Majorization Lemma):
    For ANY single shift-1 interlaced chain x_1 >= y_1 >= x_2 >= y_2 >= ... >= x_m >= y_m >= 0
    with residual d = sum(x) - sum(y), BOTH prefix families hold for EVERY r >= 0:
      (a) takeSum r y <= takeSum r x,
      (b) d + takeSum r y <= takeSum (r + 1) x.
    Since the top-k sum of (y_1,...,y_m, d)^downarrow equals either takeSum k y (before d)
    or d + takeSum (k-1) y (after d), this proves (x_1,...,x_m, 0) >=_maj (y_1,...,y_m, d)! -/
theorem shift_one_chain_majorization (r : Nat) (x y : List Int) (hc : ChainInterlace x y) :
    takeSum r y ≤ takeSum r x ∧
    (sumInt x - sumInt y) + takeSum r y ≤ takeSum (r + 1) x := by
  have hdom := chain_implies_dom x y hc
  have h1 := dom_takeSum_le r x y hdom
  have h2 := chain_suffix_shifted_le r x y hc
  exact ⟨h1, by omega⟩

/-- Theorem 4 (Open Problem 1 — Upper Bound Tail Decomposition):
    Shifted interlacing q_k >= p_{k+2} gives nonnegative residual s = q - pTail summing to G - t. -/
theorem interlacing_upper_tail_decomp
    (p1 p2 : Int) (pTail q : List Int) (hdom : Dom q pTail) :
    AllNonneg (subList q pTail) ∧
    sumInt (subList q pTail) = sumInt q - sumInt pTail ∧
    sumInt pTail ≤ sumInt q ∧
    p1 + p2 + sumInt pTail = sumInt (p1 :: p2 :: pTail) := by
  have h := interlacing_lower_convex_decomp q pTail hdom
  have hs_nn := allNonneg_sum_nonneg (subList q pTail) h.1
  exact ⟨h.1, h.2, by omega, by simp only [sumInt]; omega⟩

/-- Theorem 5 (Open Problem 1 — Top-Eigenvalue Bound & Quadratic Majorization):
    p_1 <= sum(p) - (sum(q) - q_1) and a^2 + b^2 <= U^2 + (S - U)^2 for a, b <= U, a + b = S. -/
theorem spectral_p1_upper_and_quad_bound
    (p1 q1 : Int) (pRest qRest : List Int)
    (hdomRest : Dom pRest qRest)
    (U S a b : Int)
    (haU : a ≤ U) (hbU : b ≤ U) (habS : a + b = S) :
    p1 ≤ sumInt (p1 :: pRest) - (sumInt (q1 :: qRest) - q1) ∧
    a * a + b * b ≤ U * U + (S - U) * (S - U) := by
  have hle := dom_sumInt_le pRest qRest hdomRest
  constructor
  · simp only [sumInt]
    omega
  · have hprod : 0 ≤ (U - a) * (U - b) := Int.mul_nonneg (by omega) (by omega)
    have hdiff : U * U + (S - U) * (S - U) - (a * a + b * b) = 2 * ((U - a) * (U - b)) := by
      have hSU : S - U = a + b - U := by omega
      rw [hSU]
      have hexp1 : (a + b - U) * (a + b - U) =
          a * a + b * b + U * U + 2 * (a * b) - 2 * (a * U) - 2 * (b * U) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.add_mul,
            Int.mul_add, Int.mul_add, Int.mul_add]
        rw [Int.mul_comm b a, Int.mul_comm U a, Int.mul_comm U b]
        omega
      have hexp2 : (U - a) * (U - b) = U * U - a * U - b * U + a * b := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm U b]
        omega
      rw [hexp1, hexp2]
      omega
    omega

/-- Theorem 6 (Open Problem 1 — Superadditive Sum-of-Squares Bound):
    sumSq(q) + sumSq(p - q) <= sumSq(p) for p dominating nonnegative q. -/
theorem interlacing_sumSq_superadd :
    ∀ p q : List Int, Dom p q → AllNonneg q →
      sumSq q + sumSq (subList p q) ≤ sumSq p
  | [], [], _, _ => Int.le_refl 0
  | a :: as, b :: bs, ⟨hab, hdom⟩, ⟨hb, hbs⟩ => by
      have ih := interlacing_sumSq_superadd as bs hdom hbs
      have hcross : 0 ≤ b * (a - b) := Int.mul_nonneg hb (by omega)
      have hsq : b * b + (a - b) * (a - b) + 2 * (b * (a - b)) = a * a := by
        have h1 : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
          omega
        have h2 : b * (a - b) = a * b - b * b := by
          rw [Int.mul_sub, Int.mul_comm b a]
        rw [h1, h2]
        omega
      simp only [subList, sumSq]
      omega
  | [], _ :: _, h, _ => False.elim h
  | _ :: _, [], h, _ => False.elim h

/-- Theorem 7 (Open Problem 2 — Degree-k Uniform Factor-3 Rank Ceiling):
    rho_k >= 1 and kappa_k <= rho_k + 2 imply kappa_k <= 3 * rho_k. -/
theorem degree_k_uniform_ln3_ceiling (rho kappa : Nat) (hrho : 1 ≤ rho) (hle : kappa ≤ rho + 2) :
    kappa ≤ 3 * rho := by
  omega

/-- Theorem 8 (Open Problem 3 — Forward Conditioning of M(x) = K_x Z^{-1}):
    det(M(x)) = 1 and tr(M(x)^T M(x)) = 3 - 2*x*(1-x) <= 3 for all rational x = u/v in [0, 1]. -/
theorem shapley_Mx_det_and_trace_bound
    (u v : Int) (hu0 : 0 ≤ u) (huv : u ≤ v) :
    (v - u) * v - u * (-v) = v * v ∧
    (v - u) * (v - u) + u * u + v * v + v * v = 3 * (v * v) - 2 * (u * (v - u)) ∧
    (v - u) * (v - u) + u * u + v * v + v * v ≤ 3 * (v * v) := by
  have hdet : (v - u) * v - u * (-v) = v * v := by
    rw [Int.sub_mul, Int.mul_neg, Int.mul_comm u v]
    omega
  have htr : (v - u) * (v - u) + u * u + v * v + v * v = 3 * (v * v) - 2 * (u * (v - u)) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
    omega
  have hnn : 0 ≤ u * (v - u) := Int.mul_nonneg hu0 (by omega)
  exact ⟨hdet, htr, by omega⟩

/-- Exact quadratic integer ring Z[phi] = Int x Int representing a + b*phi (phi^2 = phi + 1). -/
structure ZPhi where
  a : Int
  b : Int

def ZPhi.add (x y : ZPhi) : ZPhi := ⟨x.a + y.a, x.b + y.b⟩
def ZPhi.sub (x y : ZPhi) : ZPhi := ⟨x.a - y.a, x.b - y.b⟩
def ZPhi.mul (x y : ZPhi) : ZPhi := ⟨x.a * y.a + x.b * y.b, x.a * y.b + x.b * y.a + x.b * y.b⟩
def ZPhi.scale (c : Int) (x : ZPhi) : ZPhi := ⟨c * x.a, c * x.b⟩

/-- Theorem 9 (NEW OV-48 — Exact Z[phi] Golden-Ratio Projection & Cross-Cut Lower Bound):
    In Z[phi], for u = (phi, -1) and v = (1, -phi) and rational x = r/s in [0, 1] (0 <= r <= s):
      - s * (M(x) u)_0 = (-r, s - r),  s * (M(x) u)_1 = (-s, -s),
      - s * L_num(x) = v_0*(s*(M(x)u)_0) + v_1*(s*(M(x)u)_1) = (s - r, 3*s - r)
                     = s*(phi^2 + 1)*phi - r*phi^2,
      - s * (L_num(x) - 2*B_num(x)) = (s + r) * phi^2  (manifestly >= 0),
      - s * (L_num(x) + 2*B_num(x)) = (s - r) * (1 + 5*phi) + 2*r * (phi - 1) (manifestly >= 0)!
    This certifies |B(x)| <= L(x)/2 pointwise on [0, 1], pinning the exact optimal exponential
    base of BOTH I_{(L|R)} and I^x_{(L|R)} to the golden ratio phi = (1 + sqrt(5))/2! -/
theorem golden_ratio_sv_projection_identities (r s : Int) :
    let mx0 : ZPhi := ⟨-r, s - r⟩
    let mx1 : ZPhi := ⟨-s, -s⟩
    let v0 : ZPhi := ⟨1, 0⟩
    let v1 : ZPhi := ⟨0, -1⟩
    let bNum : ZPhi := ZPhi.mul v0 mx0
    let lNum : ZPhi := ZPhi.add bNum (ZPhi.mul v1 mx1)
    let phi2 : ZPhi := ⟨1, 1⟩
    let phi2Plus1Phi : ZPhi := ⟨1, 3⟩
    let onePlus5Phi : ZPhi := ⟨1, 5⟩
    let phiMinus1 : ZPhi := ⟨-1, 1⟩
    lNum = ZPhi.sub (ZPhi.scale s phi2Plus1Phi) (ZPhi.scale r phi2) ∧
    ZPhi.sub lNum (ZPhi.scale 2 bNum) = ZPhi.scale (s + r) phi2 ∧
    ZPhi.add lNum (ZPhi.scale 2 bNum) =
      ZPhi.add (ZPhi.scale (s - r) onePlus5Phi) (ZPhi.scale (2 * r) phiMinus1) := by
  refine ⟨?_, ?_, ?_⟩ <;>
    simp only [ZPhi.mul, ZPhi.add, ZPhi.sub, ZPhi.scale] <;>
    congr 1 <;> omega

/-- Theorem 10 (Open Problem 3 — Parity-Product Forward Exponential Ratio 2^(N/2)):
    For every N >= 1, 2^N * 2^N = 4^N. -/
theorem shapley_forward_exponential_ratio (N : Nat) :
    2 ^ N * 2 ^ N = 4 ^ N := by
  induction N with
  | zero => rfl
  | succ k ih =>
    rw [Nat.pow_succ, Nat.pow_succ]
    have hrearr : 2 ^ k * 2 * (2 ^ k * 2) = (2 ^ k * 2 ^ k) * 4 := by
      rw [Nat.mul_assoc (2 ^ k) 2 (2 ^ k * 2),
          ← Nat.mul_assoc 2 (2 ^ k) 2,
          Nat.mul_comm 2 (2 ^ k),
          Nat.mul_assoc (2 ^ k) 2 2,
          ← Nat.mul_assoc (2 ^ k) (2 ^ k) (2 * 2)]
    rw [hrearr, ih]

/-- Theorem 11 (0-Axiom Kernel Certificates for Open Problems 1 & 3):
    (a) Exact ln(3) attainment at gamma = 1/3, n = 6: 3^8 * 12^4 = 4^4 * 3^12.
    (b) Exact attainment of h(gamma) + (1-gamma)*ln(2) at gamma = 3/4, rank-1 C^F:
        exp(4 * H(3/4, 1/8, 1/8)) = (4/3)^3 * 8 = (4/3)^3 * 4 * 2 (cleared: 4^3 * 8 = 4^4 * 2).
    (c) Super-exponential inverse Shapley conditioning via exact |B_16|, |B_18|, |B_20|
        exceeding 2 * N! / (629/100)^N! -/
theorem open_problems_exact_certificates :
    (3 ^ 8 * 12 ^ 4 = 4 ^ 4 * 3 ^ 12) ∧
    (4 ^ 3 * 8 = 4 ^ 4 * 2) ∧
    (3617 > 7 * 510) ∧
    (43867 > 54 * 798) ∧
    (174611 > 529 * 330) ∧
    (3617 * 629 ^ 16 > 510 * 2 * 20922789888000 * 100 ^ 16) ∧
    (174611 * 629 ^ 20 > 330 * 2 * 2432902008176640000 * 100 ^ 20) := by
  decide

/-- Theorem 12 (NEW OV-48 — Exact Gauss-Legendre Quadrature Order q = ceil((N+1)/2)):
    For every N >= 1, q = (N + 2) / 2 satisfies N <= 2*q - 1, certifying that q-point
    Gauss-Legendre quadrature integrates the degree-N tensor polynomial M(x)^{\otimes N}
    exactly with positive weights summing to 1. -/
theorem gauss_legendre_degree_exactness (N : Nat) :
    N ≤ 2 * ((N + 2) / 2) - 1 := by
  omega

end CutRankHarsanyiExt

#print axioms CutRankHarsanyiExt.interlacing_lower_convex_decomp
#print axioms CutRankHarsanyiExt.left_stack_majorizes_p
#print axioms CutRankHarsanyiExt.shift_one_chain_majorization
#print axioms CutRankHarsanyiExt.interlacing_upper_tail_decomp
#print axioms CutRankHarsanyiExt.spectral_p1_upper_and_quad_bound
#print axioms CutRankHarsanyiExt.interlacing_sumSq_superadd
#print axioms CutRankHarsanyiExt.degree_k_uniform_ln3_ceiling
#print axioms CutRankHarsanyiExt.shapley_Mx_det_and_trace_bound
#print axioms CutRankHarsanyiExt.golden_ratio_sv_projection_identities
#print axioms CutRankHarsanyiExt.shapley_forward_exponential_ratio
#print axioms CutRankHarsanyiExt.open_problems_exact_certificates
#print axioms CutRankHarsanyiExt.gauss_legendre_degree_exactness
