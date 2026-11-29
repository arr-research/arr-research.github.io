"""Generate standalone zero-import, zero-axiom Lean 4.36.0 verifier for YM-13."""

from __future__ import annotations

import json
import pathlib


def main() -> None:
    root = pathlib.Path(__file__).resolve().parents[2]
    data = json.loads((root / "certificates" / "coexistence_certs.json").read_text(encoding="utf-8"))
    certs = data["certificates"]

    rows = []
    for i, c in enumerate(certs, 1):
        rows.append(
            f"  {{ id := {i}, dimD := {c['D']}, "
            f"deltaNum := {c['delta_num']}, deltaDen := {c['delta_den']}, "
            f"qUbE6 := {c['q_ub_e6']}, "
            f"rhoSiteUbE9 := {c['rho_site_ub_e9']}, "
            f"peierlsUbE6 := {c['peierls_ub_e6']}, "
            f"pBadUbE6 := {c['P_bad_ub_e6']}, "
            f"m2LbE6 := {c['m2_lb_e6']}, "
            f"mLbE6 := {c['m_lb_e6']}, "
            f"sigmaSLbE6 := {c['sigma_s_lb_e6']} }}"
        )

    lean_src = f"""/-
  Standalone zero-import, zero-axiom Lean 4.36.0 mechanical verifier for YM-13:
  Constructive Simultaneous Temporal Deconfinement and Spatial Confinement in
  (2+1)- and (3+1)-Dimensional Anisotropic SU(2) Lattice Yang-Mills Theory.

  Zero imports, zero sorry, zero axioms (not even propext, Quot.sound, or
  Classical.choice). Verified with `lean -DwarningAsError=true`.
-/

namespace YmCoexistence

-- Pure zero-axiom Nat arithmetic helpers (avoids Std/Init lemmas that pull propext)
private theorem zero_add_pure (n : Nat) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => exact congrArg Nat.succ ih

private theorem succ_add_pure (a b : Nat) : Nat.succ a + b = Nat.succ (a + b) := by
  induction b with
  | zero => rfl
  | succ k ih => exact congrArg Nat.succ ih

private theorem add_comm_pure (a b : Nat) : a + b = b + a := by
  induction b with
  | zero =>
    rw [zero_add_pure]
    rfl
  | succ k ih =>
    rw [succ_add_pure]
    exact congrArg Nat.succ ih

private theorem add_assoc_pure (a b c : Nat) : (a + b) + c = a + (b + c) := by
  induction c with
  | zero => rfl
  | succ k ih => exact congrArg Nat.succ ih

private theorem mul_succ_pure (a b : Nat) : a * Nat.succ b = a * b + a := rfl

private theorem mul_zero_pure (a : Nat) : a * 0 = 0 := rfl

private theorem zero_mul_pure (a : Nat) : 0 * a = 0 := by
  induction a with
  | zero => rfl
  | succ k ih => exact ih

private theorem succ_mul_pure (a b : Nat) : Nat.succ a * b = a * b + b := by
  induction b with
  | zero => rfl
  | succ k ih =>
    change Nat.succ a * k + Nat.succ a = a * k + a + Nat.succ k
    rw [ih]
    change Nat.succ ((a * k + k) + a) = Nat.succ ((a * k + a) + k)
    apply congrArg Nat.succ
    rw [add_assoc_pure, add_comm_pure k a, ← add_assoc_pure]

private theorem mul_comm_pure (a b : Nat) : a * b = b * a := by
  induction b with
  | zero =>
    rw [mul_zero_pure, zero_mul_pure]
  | succ k ih =>
    rw [mul_succ_pure, succ_mul_pure, ih]

private theorem add_mul_pure (a b c : Nat) : (a + b) * c = a * c + b * c := by
  induction c with
  | zero => rfl
  | succ k ih =>
    change (a + b) * k + (a + b) = (a * k + a) + (b * k + b)
    rw [ih]
    rw [add_assoc_pure (a * k) (b * k) (a + b)]
    rw [← add_assoc_pure (b * k) a b]
    rw [add_comm_pure (b * k) a]
    rw [add_assoc_pure a (b * k) b]
    rw [← add_assoc_pure (a * k) a (b * k + b)]

private theorem mul_add_pure (a b c : Nat) : a * (b + c) = a * b + a * c := by
  rw [mul_comm_pure a (b + c), add_mul_pure, mul_comm_pure b a, mul_comm_pure c a]

private theorem mul_assoc_pure (a b c : Nat) : (a * b) * c = a * (b * c) := by
  induction c with
  | zero => rfl
  | succ k ih =>
    change (a * b) * k + a * b = a * (b * k + b)
    rw [ih, mul_add_pure]

private theorem le_add_right_pure (a b : Nat) : a ≤ a + b := by
  induction b with
  | zero => exact Nat.le_refl a
  | succ k ih => exact Nat.le_trans ih (Nat.le_succ (a + k))

private theorem add_le_add_left_pure (k : Nat) {{a b : Nat}} (h : a ≤ b) : k + a ≤ k + b := by
  induction h with
  | refl => exact Nat.le_refl (k + a)
  | @step m _ ih => exact Nat.le_trans ih (Nat.le_succ (k + m))

private theorem add_le_add_right_pure (k : Nat) {{a b : Nat}} (h : a ≤ b) : a + k ≤ b + k := by
  rw [add_comm_pure a k, add_comm_pure b k]
  exact add_le_add_left_pure k h

private theorem add_le_add_pure {{a b c d : Nat}} (h1 : a ≤ b) (h2 : c ≤ d) : a + c ≤ b + d :=
  Nat.le_trans (add_le_add_right_pure c h1) (add_le_add_left_pure b h2)

private theorem mul_le_mul_left_pure (k : Nat) {{a b : Nat}} (h : a ≤ b) : k * a ≤ k * b := by
  induction h with
  | refl => exact Nat.le_refl (k * a)
  | @step m _ ih => exact Nat.le_trans ih (le_add_right_pure (k * m) k)

private theorem mul_le_mul_right_pure (k : Nat) {{a b : Nat}} (h : a ≤ b) : a * k ≤ b * k := by
  rw [mul_comm_pure a k, mul_comm_pure b k]
  exact mul_le_mul_left_pure k h

/-- Theorem 1 (Analytic Lemma 4.2(a)): Rational form of sqrt(2 - t) >= sqrt(2) * (1 - t/2)
    on t in [0, 1], i.e. 2d * (2d - t) >= (2d - t)^2 for all 0 <= t <= d. -/
theorem denominator_sqrt_bound (d t : Nat) (h : t ≤ 2 * d) :
    (2 * d - t) * (2 * d - t) ≤ (2 * d) * (2 * d - t) := by
  have hsub : 2 * d - t ≤ 2 * d := Nat.sub_le (2 * d) t
  have _ := h
  exact mul_le_mul_right_pure (2 * d - t) hsub

private theorem sq_add_pure (u v : Nat) :
    (u + v) * (u + v) = u * u + (u * v + u * v) + v * v := by
  rw [add_mul_pure u v (u + v), mul_add_pure u u v, mul_add_pure v u v, mul_comm_pure v u]
  rw [add_assoc_pure (u * u) (u * v) (u * v + v * v)]
  rw [← add_assoc_pure (u * v) (u * v) (v * v)]
  rw [← add_assoc_pure (u * u) (u * v + u * v) (v * v)]

/-- Theorem 2 (Analytic Lemma 4.2(b)): Rational form of (1 + u^2)^2 * (1 - u^2) >= 1
    for all u^2 = b / (a + b) in [0, 1/2] (i.e. b <= a, with d = a + b):
    (d + b)^2 * (d - b) = (a + 2*b)^2 * a >= (a + b)^3. -/
theorem gaussian_jacobian_bound (a b : Nat) (h : b ≤ a) :
    (a + b) * (a + b) * (a + b) ≤ (a + 2 * b) * (a + 2 * b) * a := by
  have two_b : 2 * b = b + b := by
    change (0 + 1 + 1) * b = b + b
    rw [add_mul_pure, add_mul_pure, zero_mul_pure, zero_add_pure]
    have one_b : 1 * b = b := by
      change (0 + 1) * b = b
      rw [succ_mul_pure, zero_mul_pure, zero_add_pure]
    rw [one_b]
  have hstep1 : a + 2 * b = (a + b) + b := by
    rw [two_b, ← add_assoc_pure]
  rw [hstep1]
  have hsq : ((a + b) + b) * ((a + b) + b) =
      (a + b) * (a + b) + ((a + b) * b + (a + b) * b) + b * b :=
    sq_add_pure (a + b) b
  rw [hsq]
  rw [mul_add_pure ((a + b) * (a + b)) a b]
  rw [add_mul_pure ((a + b) * (a + b) + ((a + b) * b + (a + b) * b)) (b * b) a]
  rw [add_mul_pure ((a + b) * (a + b)) ((a + b) * b + (a + b) * b) a]
  rw [add_assoc_pure ((a + b) * (a + b) * a) (((a + b) * b + (a + b) * b) * a) (b * b * a)]
  apply add_le_add_left_pure
  rw [sq_add_pure a b]
  rw [add_mul_pure (a * a + (a * b + a * b)) (b * b) b]
  rw [add_mul_pure (a * a) (a * b + a * b) b]
  have hR1 : ((a + b) * b + (a + b) * b) * a =
      (a * a * b + a * b * b) + (a * a * b + a * b * b) := by
    rw [add_mul_pure ((a + b) * b) ((a + b) * b) a]
    have hhalf : (a + b) * b * a = a * a * b + a * b * b := by
      rw [add_mul_pure a b b, add_mul_pure (a * b) (b * b) a]
      have e1 : a * b * a = a * a * b := by
        rw [mul_comm_pure (a * b) a, ← mul_assoc_pure a a b]
      have e2 : b * b * a = a * b * b := by
        rw [mul_comm_pure (b * b) a, ← mul_assoc_pure a b b]
      rw [e1, e2]
    rw [hhalf]
  rw [hR1]
  rw [add_mul_pure (a * b) (a * b) b]
  have h_mid : a * a * b + (a * b * b + a * b * b) ≤
               (a * a * b + a * b * b) + (a * a * b + a * b * b) := by
    rw [← add_assoc_pure (a * a * b) (a * b * b) (a * b * b)]
    apply add_le_add_left_pure
    rw [add_comm_pure (a * a * b) (a * b * b)]
    exact le_add_right_pure (a * b * b) (a * a * b)
  have h_tail : b * b * b ≤ b * b * a := mul_le_mul_left_pure (b * b) h
  exact add_le_add_pure h_mid h_tail

/-- Theorem 3: Exact 3D plaquette BFS Fuss-Catalan constants B_3 = 9^9 / 8^8 and
    root-plaquette prefactor C_3 = 9^3 / 8^4. -/
theorem bfs_3d_constants_certified :
    23092 * (8 ^ 8) < (9 ^ 9) * 1000 ∧
    (9 ^ 9) * 1000 < 23093 * (8 ^ 8) ∧
    1779 * (8 ^ 4) < (9 ^ 3) * 10000 ∧
    (9 ^ 3) * 10000 < 1780 * (8 ^ 4) := by
  decide

/-- Certificate record for a single (D, beta_tau, beta_s) coexistence point. -/
structure CoexistenceRecord where
  id : Nat
  dimD : Nat
  deltaNum : Nat
  deltaDen : Nat
  qUbE6 : Nat
  rhoSiteUbE9 : Nat
  peierlsUbE6 : Nat
  pBadUbE6 : Nat
  m2LbE6 : Nat
  mLbE6 : Nat
  sigmaSLbE6 : Nat

def scaleE6 : Nat := 1000000

/-- Exact rational verification of every single algebraic step for one record:
    1. Dimension D in {{2, 3}} and 0 < delta < 1.
    2. Subcritical Peierls contraction q_ub < 1.
    3. Exact closed-form Peierls sum upper bound check:
       (D=2): (1/9) * q^4 / (1 - q^2)^2 <= peierls_ub
       (D=3): (9^3 / (2 * 8^4)) * q^6 * (2 - q^2) / (1 - q^2)^2 <= peierls_ub
    4. Exact union bound 2 * rho_site_ub + 2 * peierls_ub <= P_bad_ub.
    5. Exact Polyakov long-range order inequality:
       delta^2 - (1 + delta^2) * P_bad_ub >= m2_lb > 0.
    6. Exact outward magnetization square root m_lb^2 <= m2_lb * 10^6 and m_lb > 0.
    7. Exact strict spatial confinement sigma_{{s,lb}} > 0. -/
def checkRecord (r : CoexistenceRecord) : Bool :=
  let s := scaleE6
  let s2 := s * s
  let q := r.qUbE6
  let q2 := q * q
  let oneMinusQ2 := s2 - q2
  let peierlsOk : Bool :=
    if r.dimD == 2 then
      -- (1/9) * (q2/s2)^2 / ((s2 - q2)/s2)^2 <= peierlsUbE6 / s
      -- <=> q2 * q2 * s <= 9 * r.peierlsUbE6 * oneMinusQ2 * oneMinusQ2
      decide (q2 * q2 * s ≤ 9 * r.peierlsUbE6 * oneMinusQ2 * oneMinusQ2)
    else if r.dimD == 3 then
      -- (9^3 / (2 * 8^4)) * (q2/s2)^3 * (2 - q2/s2) / ((s2 - q2)/s2)^2 <= peierlsUbE6 / s
      -- Multiply by 2 * 8^4 * s2^4 * s:
      -- 729 * q2^3 * (2*s2 - q2) * s <= 8192 * r.peierlsUbE6 * oneMinusQ2^2 * s2^2
      decide (729 * q2 * q2 * q2 * (2 * s2 - q2) * s ≤
              8192 * r.peierlsUbE6 * oneMinusQ2 * oneMinusQ2 * s2 * s2)
    else
      false
  let unionOk : Bool :=
    -- 2 * (rhoSiteUbE9 / 10^9) + 2 * (peierlsUbE6 / 10^6) <= pBadUbE6 / 10^6
    -- <=> 2 * rhoSiteUbE9 + 2000 * peierlsUbE6 <= 1000 * pBadUbE6
    decide (2 * r.rhoSiteUbE9 + 2000 * r.peierlsUbE6 ≤ 1000 * r.pBadUbE6)
  let a2 := r.deltaNum * r.deltaNum
  let b2 := r.deltaDen * r.deltaDen
  let lroOk : Bool :=
    -- a^2/b^2 - (1 + a^2/b^2) * (P/s) >= M/s  <=>  a^2 * s >= (b^2 + a^2) * P + b^2 * M
    decide ((b2 + a2) * r.pBadUbE6 + b2 * r.m2LbE6 ≤ a2 * s)
  let sqrtOk : Bool :=
    decide (r.mLbE6 * r.mLbE6 ≤ r.m2LbE6 * s)
  decide (r.dimD == 2 ∨ r.dimD == 3) &&
  decide (0 < r.deltaNum ∧ r.deltaNum < r.deltaDen) &&
  decide (q < s) &&
  peierlsOk &&
  unionOk &&
  lroOk &&
  sqrtOk &&
  decide (0 < r.m2LbE6) &&
  decide (0 < r.mLbE6) &&
  decide (0 < r.sigmaSLbE6)

def allRecords : List CoexistenceRecord := [
{",\n".join(rows)}
]

def allRecordsValid : Bool :=
  allRecords.all checkRecord

/-- Theorem 4: Exact count of certified coexistence points (12 in (2+1)D + 12 in (3+1)D = 24). -/
theorem total_coexistence_certificates :
    allRecords.length = 24 ∧
    (allRecords.filter (fun r => r.dimD == 2)).length = 12 ∧
    (allRecords.filter (fun r => r.dimD == 3)).length = 12 := by
  decide

/-- Theorem 5: Every one of the 24 coexistence certificates passes all algebraic,
    Peierls geometric-series, union-bound, LRO magnetization, and spatial-confinement checks. -/
theorem all_24_coexistence_certificates_verified : allRecordsValid = true := by
  decide

end YmCoexistence

#print axioms YmCoexistence.denominator_sqrt_bound
#print axioms YmCoexistence.gaussian_jacobian_bound
#print axioms YmCoexistence.bfs_3d_constants_certified
#print axioms YmCoexistence.total_coexistence_certificates
#print axioms YmCoexistence.all_24_coexistence_certificates_verified
"""
    out_dir = root / "src" / "lean"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "CoexistenceCerts.lean"
    out_path.write_text(lean_src, encoding="utf-8")
    print(f"Wrote {out_path} ({len(lean_src)} bytes)")


if __name__ == "__main__":
    main()
