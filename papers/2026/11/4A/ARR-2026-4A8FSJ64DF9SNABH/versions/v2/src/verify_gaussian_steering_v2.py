#!/usr/bin/env python3
"""Exact-Q verification suite for ARR-2026-4A8FSJ64DF9SNABH v2.

Zero floating-point operations, zero math/numpy/scipy imports (AST 0/0/0).
Certifies:
  1. Closed-form sparse rational rank-k projectors P_k(alpha) = I_{2k-1} - B_k G^{-1} B_k^T:
     (a) Universal exact-Q M = 2k-1 saturation at alpha = 1/k for k in {2, 3, 4, 5, 6, 8};
     (b) Infinite exact-Q equal-share tight-frame family k = 2*m^2 (alpha = 1/m) for
         m in {1, 2, 3} (k = 2, 8, 18; M = 3, 15, 35) with P_{jj} = k/(2k-1) identically.
  2. Non-isotropic multimode Gaussian steering with unequal Pythagorean-rational squeezings
     a_r in {5/3, 13/5, 17/8, 25/7} (exact rational c_r = sqrt(a_r^2 - 1) in {4/3, 12/5, 15/8, 24/7}):
     explicit exact-Q Schur complement M_j = A - (1/b_j) u_j u_j^T and exact Sylvester/LDL^T
     inertia check proving lambda_min(M_j) < 1 iff eta_j > v / (1 + v), strictly independent
     of all unequal squeezings a_1, ..., a_k > 1.
  3. Exact thermal monogamy collapse ceiling M_max(k, n_th) and critical photon thresholds
     n_th*(k, M) = (2k - M)/(2*(M - k)), plus exact joint thermal-heralding remote Wigner-negativity
     formula pi*W_out(0) = (1 + 2*(1-eta)*n_th - 2*eta*(1-eps)) / (1 + 2*(1-eta)*n_th)^2.
"""
from __future__ import annotations

import ast
import hashlib
import json
import pathlib
from fractions import Fraction


def ast_zero_float_audit(path: pathlib.Path) -> dict:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    banned_imports = 0
    banned = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports += 1
    return {
        "file": path.name,
        "float_literals": float_lits,
        "float_calls": float_calls,
        "banned_imports": banned_imports,
        "clean": (float_lits == 0 and float_calls == 0 and banned_imports == 0),
    }


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    out = [[Fraction(0) for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for r in range(k):
            air = A[i][r]
            if air != 0:
                for j in range(n):
                    brj = B[r][j]
                    if brj != 0:
                        out[i][j] += air * brj
    return out


def mat_trans(A: list[list[Fraction]]) -> list[list[Fraction]]:
    m = len(A)
    n = len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


def mat_rank_q(A: list[list[Fraction]]) -> int:
    rows = [list(r) for r in A]
    nrows = len(rows)
    ncols = len(rows[0]) if nrows else 0
    r = 0
    for c in range(ncols):
        piv = next((i for i in range(r, nrows) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = Fraction(1) / rows[r][c]
        for j in range(c, ncols):
            rows[r][j] *= inv
        for i in range(r + 1, nrows):
            f = rows[i][c]
            if f != 0:
                for j in range(c, ncols):
                    rows[i][j] -= f * rows[r][j]
        r += 1
    return r


def mat_det_q(A: list[list[Fraction]]) -> Fraction:
    n = len(A)
    M = [list(r) for r in A]
    det = Fraction(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        pv = M[c][c]
        det *= pv
        for i in range(c + 1, n):
            f = M[i][c] / pv
            if f != 0:
                for j in range(c, n):
                    M[i][j] -= f * M[c][j]
    return det


def leading_principal_minors(A: list[list[Fraction]]) -> list[Fraction]:
    return [mat_det_q([row[:s] for row in A[:s]]) for s in range(1, len(A) + 1)]


def build_sparse_projector(k: int, alpha: Fraction) -> dict:
    """Build P_k(alpha) = I_{2k-1} - B_k G^{-1} B_k^T over Q and verify all algebraic laws."""
    M = 2 * k - 1
    m = k - 1
    B = [[Fraction(0) for _ in range(m)] for _ in range(M)]
    for r in range(m):
        B[2 * r][r] = Fraction(1)
        B[2 * r + 1][r] = Fraction(-1)
        B[M - 1][r] = alpha
    BT = mat_trans(B)
    G = mat_mul(BT, B)
    a2 = alpha * alpha
    # Check G == 2*I_m + a2*J_m
    for i in range(m):
        for j in range(m):
            expected = (Fraction(2) if i == j else Fraction(0)) + a2
            assert G[i][j] == expected

    c = a2 / (Fraction(2) * (Fraction(2) + m * a2))
    Ginv = [[(Fraction(1, 2) if i == j else Fraction(0)) - c for j in range(m)] for i in range(m)]
    GGinv = mat_mul(G, Ginv)
    for i in range(m):
        for j in range(m):
            assert GGinv[i][j] == (Fraction(1) if i == j else Fraction(0))

    Q = mat_mul(mat_mul(B, Ginv), BT)
    P = [[(Fraction(1) if i == j else Fraction(0)) - Q[i][j] for j in range(M)] for i in range(M)]
    # Verify symmetry, idempotency, trace, rank, and diagonal formulas
    assert P == mat_trans(P)
    assert mat_mul(P, P) == P
    tr = sum(P[i][i] for i in range(M))
    assert tr == Fraction(k)
    rk = mat_rank_q(P)
    assert rk == k

    pair_expected = (Fraction(2) + k * a2) / (Fraction(2) * (Fraction(2) + m * a2))
    apex_expected = Fraction(2) / (Fraction(2) + m * a2)
    for j in range(M - 1):
        assert P[j][j] == pair_expected
    assert P[M - 1][M - 1] == apex_expected

    all_gt_half = all(P[j][j] > Fraction(1, 2) for j in range(M))
    equal_diag = all(P[j][j] == Fraction(k, M) for j in range(M))
    return {
        "k": k,
        "M": M,
        "alpha": f"{alpha.numerator}/{alpha.denominator}",
        "trace": int(tr),
        "rank": rk,
        "pair_diag": f"{pair_expected.numerator}/{pair_expected.denominator}",
        "apex_diag": f"{apex_expected.numerator}/{apex_expected.denominator}",
        "all_diag_gt_half": all_gt_half,
        "equal_share_k_over_2k_minus_1": equal_diag,
    }


def certify_nonisotropic_multimode_steering() -> list[dict]:
    """Explicit exact-Q non-isotropic multimode Schur-complement verification.
    Uses Pythagorean-rational squeezings a_r = (p^2+q^2)/(2pq) so c_r = sqrt(a_r^2-1) = (p^2-q^2)/(2pq) in Q!
    """
    pyth_modes = [
        (Fraction(5, 3), Fraction(4, 3)),      # (5/3)^2 - 1 = (4/3)^2
        (Fraction(13, 5), Fraction(12, 5)),    # (13/5)^2 - 1 = (12/5)^2
        (Fraction(17, 8), Fraction(15, 8)),    # (17/8)^2 - 1 = (15/8)^2
        (Fraction(25, 7), Fraction(24, 7)),    # (25/7)^2 - 1 = (24/7)^2
    ]
    for a_r, c_r in pyth_modes:
        assert a_r * a_r - Fraction(1) == c_r * c_r

    cases = [
        # (name, k, w_row, n_th)
        ("k2_boundary_zeroT", 2, [Fraction(1, 2), Fraction(1, 2)], Fraction(0)),              # eta = 1/2 (boundary)
        ("k2_above_zeroT", 2, [Fraction(3, 5), Fraction(2, 5)], Fraction(0)),              # eta = 13/25 > 1/2
        ("k3_unequal_above_zeroT", 3, [Fraction(1, 2), Fraction(1, 2), Fraction(1, 3)], Fraction(0)),  # eta = 11/18 > 1/2
        ("k3_unequal_thermal_collapse", 3, [Fraction(1, 2), Fraction(1, 2), Fraction(1, 3)], Fraction(1, 2)),  # eta=11/18 < 2/3
        ("k4_unequal_thermal_survives", 4, [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 4)], Fraction(1, 2)),  # eta=13/16 > 2/3
        ("k4_unequal_thermal_boundary", 4, [Fraction(1, 2), Fraction(1, 2), Fraction(3, 10), Fraction(4, 10)], Fraction(1)),  # eta=3/4 == v/(1+v)=3/4, all w_r > 0
    ]
    out = []
    for name, k, w, n_th in cases:
        v = Fraction(1) + 2 * n_th
        a = [pyth_modes[r][0] for r in range(k)]
        c = [pyth_modes[r][1] for r in range(k)]
        eta = sum(wr * wr for wr in w)
        assert Fraction(0) <= eta <= Fraction(1)
        b = (Fraction(1) - eta) * v + sum(w[r] * w[r] * a[r] for r in range(k))
        u = [w[r] * c[r] for r in range(k)]
        # Conditional covariance block M = A - (1/b) u u^T, and shift S = M - I_k
        S = [[(a[i] - Fraction(1) if i == j else Fraction(0)) - (u[i] * u[j]) / b for j in range(k)] for i in range(k)]
        # Since A - I_k > 0 is diagonal PD, Sylvester / Matrix Determinant Lemma gives:
        # det(S) = (prod (a_r - 1)) * (1 - u^T (A - I_k)^{-1} u / b)
        # so S has a negative eigenvalue iff det(S) < 0 iff eta*(1+v) - v > 0!
        # Verify exact determinant AND leading principal minors!
        det_S = mat_det_q(S)
        minors = leading_principal_minors(S)
        prod_a_minus_1 = Fraction(1)
        for ar in a:
            prod_a_minus_1 *= (ar - Fraction(1))
        expected_det = prod_a_minus_1 * (v - eta * (Fraction(1) + v)) / b
        assert det_S == expected_det
        # Check exact squeezing-cancellation identity u^T (A - I)^{-1} u - b == eta*(1+v) - v
        quad_form = sum(u[r] * u[r] / (a[r] - Fraction(1)) for r in range(k))
        assert quad_form - b == eta * (Fraction(1) + v) - v
        # Steering holds iff det_S < 0 (equivalently not all leading minors > 0; for det_S > 0 ALL minors > 0 since rank-1 downdate!)
        steerable = det_S < Fraction(0)
        threshold = v / (Fraction(1) + v)
        assert steerable == (eta > threshold)
        if eta < threshold:
            assert all(mn > Fraction(0) for mn in minors)  # strictly PD => unsteerable
        elif eta == threshold:
            assert det_S == Fraction(0) and all(mn > Fraction(0) for mn in minors[:-1])  # PSD singular => unsteerable
        out.append({
            "case": name,
            "k": k,
            "eta": f"{eta.numerator}/{eta.denominator}",
            "n_th": f"{n_th.numerator}/{n_th.denominator}",
            "threshold_v_over_1_plus_v": f"{threshold.numerator}/{threshold.denominator}",
            "det_M_minus_I": f"{det_S.numerator}/{det_S.denominator}",
            "steerable": steerable,
        })
    return out


def certify_thermal_monogamy_and_wigner() -> dict:
    def m_max(k: int, n_th: Fraction) -> int:
        v = Fraction(1) + 2 * n_th
        # ceil(k*(1+v)/v) - 1 = floor((k*(1+v) - 1) / v) via exact integer arithmetic
        num = k * (v.numerator + v.denominator)
        den = v.numerator
        # ceil(num/den) - 1 = (num - 1) // den
        return (num - 1) // den

    def pi_w0(eta: Fraction, eps: Fraction, n_th: Fraction) -> Fraction:
        A = Fraction(1) + 2 * (Fraction(1) - eta) * n_th
        return (A - 2 * eta * (Fraction(1) - eps)) / (A * A)

    collapse_table = []
    for k in (1, 2, 3, 4, 8):
        row = {"k": k, "m_max_by_nth": {}}
        for n_th in (Fraction(0), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4)):
            row["m_max_by_nth"][f"{n_th.numerator}/{n_th.denominator}"] = m_max(k, n_th)
        assert row["m_max_by_nth"]["0/1"] == 2 * k - 1
        if k >= 2:
            nth_collapse = Fraction(k - 1, 2)
            assert m_max(k, nth_collapse) == k
            assert m_max(k, nth_collapse - Fraction(1, 100)) >= k + 1
        collapse_table.append(row)

    wigner_checks = []
    for k in (2, 3, 4, 8):
        eta = Fraction(k, 2 * k - 1)
        nth_crit = Fraction(1, 2 * (k - 1))
        eps_crit = Fraction(1, 2 * k)
        # Boundary vertices vanish identically:
        assert pi_w0(eta, Fraction(0), nth_crit) == Fraction(0)
        assert pi_w0(eta, eps_crit, Fraction(0)) == Fraction(0)
        # Midpoint of boundary line also vanishes identically:
        assert pi_w0(eta, eps_crit / 2, nth_crit / 2) == Fraction(0)
        # Interior point strictly negative:
        val_in = pi_w0(eta, eps_crit / 4, nth_crit / 4)
        assert val_in < Fraction(0)
        # Exterior point strictly positive:
        val_out = pi_w0(eta, eps_crit * 3 / 4, nth_crit * 3 / 4)
        assert val_out > Fraction(0)
        wigner_checks.append({
            "k": k,
            "eta_tight_frame": f"{eta.numerator}/{eta.denominator}",
            "eps_crit_zero_nth": f"{eps_crit.numerator}/{eps_crit.denominator}",
            "nth_crit_zero_eps": f"{nth_crit.numerator}/{nth_crit.denominator}",
            "piW0_interior_quarter": f"{val_in.numerator}/{val_in.denominator}",
            "piW0_exterior_threequarter": f"{val_out.numerator}/{val_out.denominator}",
        })
    return {"thermal_collapse_table": collapse_table, "wigner_thermal_heralding_checks": wigner_checks}


def main() -> None:
    root = pathlib.Path(__file__).resolve().parents[1]
    ast_res = ast_zero_float_audit(pathlib.Path(__file__).resolve())
    assert ast_res["clean"], f"AST audit failed: {ast_res}"

    # 1(a) Universal rational M = 2k-1 projectors at alpha = 1/k
    universal_rational = [build_sparse_projector(k, Fraction(1, k)) for k in (2, 3, 4, 5, 6, 8)]
    assert all(r["all_diag_gt_half"] for r in universal_rational)

    # 1(b) Infinite exact-Q equal-share tight-frame projectors at k = 2*m^2, alpha = 1/m
    equal_share_rational = [build_sparse_projector(2 * m * m, Fraction(1, m)) for m in (1, 2, 3)]
    assert all(r["equal_share_k_over_2k_minus_1"] and r["all_diag_gt_half"] for r in equal_share_rational)

    # 2. Non-isotropic multimode Gaussian steering exact-Q Schur complements
    noniso = certify_nonisotropic_multimode_steering()

    # 3. Thermal monogamy collapse & remote Wigner-negativity thermal-heralding triangle
    therm_wig = certify_thermal_monogamy_and_wigner()

    lean_path = root / "lean" / "GaussianSteeringMultimode.lean"
    audit_path = root / "data" / "lean_axioms_audit.txt"
    report = {
        "paper_id": "ARR-2026-4A8FSJ64DF9SNABH",
        "version": "v2",
        "ast_audit": ast_res,
        "universal_rational_projectors_alpha_1_over_k": universal_rational,
        "equal_share_rational_projectors_k_2m2": equal_share_rational,
        "nonisotropic_multimode_steering_certificates": noniso,
        "thermal_monogamy_and_wigner": therm_wig,
        "lean_artifact_sha256": hashlib.sha256(lean_path.read_bytes()).hexdigest() if lean_path.exists() else None,
        "lean_axioms_audit_sha256": hashlib.sha256(audit_path.read_bytes()).hexdigest() if audit_path.exists() else None,
    }
    out_path = root / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"AST_AUDIT: {ast_res['float_literals']}/{ast_res['float_calls']}/{ast_res['banned_imports']} CLEAN={ast_res['clean']}")
    print("UNIVERSAL_RATIONAL_PROJECTORS_OK:", [(r["k"], r["M"], r["pair_diag"], r["apex_diag"]) for r in universal_rational])
    print("EQUAL_SHARE_2M2_PROJECTORS_OK:", [(r["k"], r["M"], r["pair_diag"], r["equal_share_k_over_2k_minus_1"]) for r in equal_share_rational])
    print("NONISOTROPIC_STEERING_OK:", [(r["case"], r["eta"], r["steerable"]) for r in noniso])
    print("THERMAL_WIGNER_OK:", len(therm_wig["wigner_thermal_heralding_checks"]), "tight-frame triangles verified")
    print(f"REPORT_SAVED: {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
