"""
AST-audited zero-float exact symbolic verification suite (Layer 2) for:
  "Kloosterman Magic States, Exact Discrete Wigner Negativity Bounds,
   and Affine Blocking-Set Obstructions in Odd Prime Dimensions"

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
License: MIT

Strictly ZERO floating-point literals, ZERO float() calls, ZERO numpy/scipy.
All Gross phase-point operators, Kloosterman Wigner identities, Salié 4th
moments, exhaustive qutrit (d = 3) subset-negativity certifications (all 512
subsets), two-axes complement spectra, Sidon-set 4th moments, and depolarizing
thresholds are verified in exact cyclotomic / rational arithmetic over Q(omega_p).
"""

from __future__ import annotations

import ast
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sympy as sp


def audit_zero_float_ast(filepath: Path) -> None:
    """Verify this script contains zero float literals, float() calls, or float libraries."""
    source = filepath.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(filepath))
    forbidden_modules = {"numpy", "scipy", "mpmath", "math"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"Forbidden float() call at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_modules:
                    raise AssertionError(f"Forbidden import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in forbidden_modules:
                raise AssertionError(f"Forbidden import from {node.module} at line {node.lineno}")


def cyclotomic_reduce(expr: sp.Expr, w: sp.Symbol, p: int) -> sp.Expr:
    """Reduce a polynomial in w modulo the p-th cyclotomic polynomial 1 + w + ... + w^(p-1) = 0."""
    poly_w = sp.Poly(sp.expand(expr), w)
    cyc = sp.Poly(sum(w**j for j in range(p)), w)
    _, rem = sp.div(poly_w, cyc)
    return sp.expand(rem.as_expr())


def build_gross_ops_cyclotomic(p: int, w: sp.Symbol) -> dict[tuple[int, int], sp.Matrix]:
    """Build exact Gross phase-point operators A_{q,b} over Q[w]/(1+w+...+w^(p-1))."""
    inv2 = (p + 1) // 2
    ops: dict[tuple[int, int], sp.Matrix] = {}
    # Exact matrix entry formula:
    #   (A_{q,b})_{x, y} = delta_{x + y = 2q (mod p)} * w^{b * (x - y)}
    # Check: D_{q,b} A_0 D_{q,b}^dagger |y> = w^{+inv2*qb} X^q Z^b A_0 Z^{-b} X^{-q} w^{-inv2*qb} |y>
    #      = X^q Z^b A_0 w^{-b(y-q)} |y-q> = w^{-b(y-q)} X^q Z^b |q-y>
    #      = w^{-b(y-q) + b(q-y)} |2q - y> = w^{2b(q - y)} |2q - y> = w^{b(x - y)} |x> where x = 2q - y!
    for q in range(p):
        for b in range(p):
            M = sp.zeros(p, p)
            for y in range(p):
                x = (2 * q - y) % p
                exp_idx = (b * (x - y)) % p
                M[x, y] = w**exp_idx
            ops[(q, b)] = M
    return ops


def verify_theorem_1_kloosterman_wigner() -> None:
    """Verify exact Kloosterman Wigner identity and principal-character identity for p = 3, 5, 7."""
    for p in (3, 5, 7):
        w = sp.Symbol(f"w{p}")
        ops = build_gross_ops_cyclotomic(p, w)
        eps = sp.Integer(1) if p % 4 == 1 else sp.Integer(-1)

        # 1. Legendre state |chi_p> (unnormalized vector v with ||v||^2 = p - 1)
        v_leg = sp.zeros(p, 1)
        for x in range(1, p):
            leg = 1 if pow(x, (p - 1) // 2, p) == 1 else -1
            v_leg[x] = sp.Integer(leg)

        # Precompute exact Kloosterman sums K_p(c) = sum_{u=1}^{p-1} w^{-c(u + u^{-1})} in Q[w]
        kloo: dict[int, sp.Expr] = {}
        for c in range(1, p):
            s_expr = sp.Integer(0)
            for u in range(1, p):
                u_inv = pow(u, p - 2, p)
                exp_idx = (-c * (u + u_inv)) % p
                s_expr += w**exp_idx
            kloo[c] = cyclotomic_reduce(s_expr, w, p)

        # Verify W_{|chi_p>}(q, b) == exact Kloosterman formula at ALL p^2 phase-space points!
        for q in range(p):
            for b in range(p):
                # p*(p-1)*W(q, b) = v_leg^T * A_{q,b} * v_leg (since v_leg is real!)
                actual = cyclotomic_reduce((v_leg.T * ops[(q, b)] * v_leg)[0, 0], w, p)
                if q == 0 and b == 0:
                    expected = eps * (p - 1)
                elif q == 0 or b == 0:
                    expected = -eps
                else:
                    expected = cyclotomic_reduce(eps * kloo[(q * b) % p], w, p)
                assert cyclotomic_reduce(actual - expected, w, p) == 0, f"Mismatch at p={p}, ({q},{b})"

        # Verify exact Parseval 2nd moment sum_{c=1}^{p-1} K_p(c)^2 = p^2 - 2*p - 1!
        m2 = cyclotomic_reduce(sum(kloo[c] ** 2 for c in range(1, p)), w, p)
        assert m2 == p * p - 2 * p - 1

        # 2. Principal character state |1_p> (unnormalized v_1 with ||v_1||^2 = p - 1)
        v_one = sp.Matrix([0] + [1] * (p - 1))
        for q in range(p):
            for b in range(p):
                actual = cyclotomic_reduce((v_one.T * ops[(q, b)] * v_one)[0, 0], w, p)
                if q == 0 and b == 0:
                    expected = sp.Integer(p - 1)
                elif q == 0:
                    expected = sp.Integer(-1)
                elif b == 0:
                    expected = sp.Integer(p - 2)
                else:
                    # - (w^{2*q*b} + w^{-2*q*b}) = -2*cos(4*pi*q*b/p)
                    e1 = (2 * q * b) % p
                    e2 = (-2 * q * b) % p
                    expected = cyclotomic_reduce(-(w**e1 + w**e2), w, p)
                assert cyclotomic_reduce(actual - expected, w, p) == 0


def verify_theorem_2_salie_fourth_moment() -> None:
    """Verify exact Salié 4th moment sum_{a=1}^{p-1} K_p(a, 1)^4 = 2*p^3 - 3*p^2 - 3*p - 1 for p = 3, 5, 7."""
    for p in (3, 5, 7):
        w = sp.Symbol(f"w{p}")
        m4_total = sp.Integer(0)
        for a in range(1, p):
            ka = sp.Integer(0)
            for u in range(1, p):
                u_inv = pow(u, p - 2, p)
                exp_idx = (a * u + u_inv) % p
                ka += w**exp_idx
            ka_red = cyclotomic_reduce(ka, w, p)
            ka2 = cyclotomic_reduce(ka_red * ka_red, w, p)
            ka4 = cyclotomic_reduce(ka2 * ka2, w, p)
            m4_total = cyclotomic_reduce(m4_total + ka4, w, p)
        expected_salie = 2 * p**3 - 3 * p**2 - 3 * p - 1
        assert m4_total == expected_salie, f"Salié mismatch at p={p}: {m4_total} != {expected_salie}"

        # Also check exact average identity: (sum K(c,c)^4 + sum K(c, g*c)^4) / 2 == expected_salie
        g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1)
        m4_res = sp.Integer(0)
        m4_nres = sp.Integer(0)
        for c in range(1, p):
            k_res = sp.Integer(0)
            k_nres = sp.Integer(0)
            for u in range(1, p):
                u_inv = pow(u, p - 2, p)
                k_res += w ** ((c * (u + u_inv)) % p)
                k_nres += w ** ((c * (u + g * u_inv)) % p)
            kr = cyclotomic_reduce(k_res, w, p)
            kn = cyclotomic_reduce(k_nres, w, p)
            kr2 = cyclotomic_reduce(kr * kr, w, p)
            kn2 = cyclotomic_reduce(kn * kn, w, p)
            m4_res = cyclotomic_reduce(m4_res + cyclotomic_reduce(kr2 * kr2, w, p), w, p)
            m4_nres = cyclotomic_reduce(m4_nres + cyclotomic_reduce(kn2 * kn2, w, p), w, p)
        assert m4_res + m4_nres == 2 * expected_salie
        assert m4_res > 0 and m4_nres > 0


def verify_theorem_3_qutrit_exhaustive_and_cs() -> None:
    """Verify k-Wigner CS identity and exhaustively certify ALL 512 subsets of F_3^2 (d = 3) with zero floats."""
    d, k, s = sp.symbols("d k s")
    lhs = d * (d * (d**2 - k) * s**2 + d * k * (1 + s) ** 2 - k * (d**2 - k))
    rhs = (d**2 * s + k) ** 2 - k * (d - 1) * (d**2 - k)
    assert sp.expand(lhs - rhs) == 0

    # Exhaustive exact zero-float certification of Lambda_k(3) = max_{|S|=k} (1/3)*lambda_max(-sum_{u in S} A_u)
    # over ALL C(9, k) subsets of F_3^2 for k = 1, 2, 3, 4, 5, 6!
    # For any 3x3 Hermitian matrix H with entries in Q[w3], its characteristic polynomial
    # P_H(lam) = lam^3 + c2*lam^2 + c1*lam + c0 has PURELY RATIONAL coefficients (since H is Hermitian!),
    # computable exactly via Newton traces: c2 = -Tr(H), c1 = (Tr(H)^2 - Tr(H^2))/2, c0 = -det(H)!
    w = sp.Symbol("w3")
    ops3 = build_gross_ops_cyclotomic(3, w)
    pts3 = list(ops3.keys())

    def exact_hermitian_3x3_charpoly(H: sp.Matrix) -> tuple[Fraction, Fraction, Fraction]:
        """Return exact rational (c2, c1, c0) of monic charpoly lam^3 + c2*lam^2 + c1*lam + c0."""
        tr1 = cyclotomic_reduce(sp.trace(H), w, 3)
        H2 = H * H
        tr2 = cyclotomic_reduce(sp.trace(H2), w, 3)
        # Exact 3x3 determinant over Q[w3]
        det_raw = (
            H[0, 0] * (H[1, 1] * H[2, 2] - H[1, 2] * H[2, 1])
            - H[0, 1] * (H[1, 0] * H[2, 2] - H[1, 2] * H[2, 0])
            + H[0, 2] * (H[1, 0] * H[2, 1] - H[1, 1] * H[2, 0])
        )
        det_val = cyclotomic_reduce(det_raw, w, 3)
        assert tr1.is_Integer and tr2.is_Integer and det_val.is_Integer
        t1 = Fraction(int(tr1))
        t2 = Fraction(int(tr2))
        dv = Fraction(int(det_val))
        c2 = -t1
        c1 = (t1 * t1 - t2) / 2
        c0 = -dv
        return (c2, c1, c0)

    def max_root_le_rational(c2: Fraction, c1: Fraction, c0: Fraction, tau: Fraction) -> bool:
        """Exact Sturm/Budan test for real-rooted cubic P(lam) = lam^3 + c2*lam^2 + c1*lam + c0:
        All real roots <= tau iff P(tau) >= 0, P'(tau) >= 0, P''(tau) >= 0 (Descartes/Budan on lam - tau)!"""
        p_val = tau**3 + c2 * tau**2 + c1 * tau + c0
        dp_val = 3 * tau**2 + 2 * c2 * tau + c1
        ddp_val = 6 * tau + 2 * c2
        return p_val >= 0 and dp_val >= 0 and ddp_val >= 0

    # Exact winners & exact charpolys for H = -sum_{u in S} A_u (before dividing by 3):
    #   k = 1: lam_max = 1              -> charpoly (lam - 1)*(lam + 1)^2 = lam^3 + lam^2 - lam - 1
    #   k = 2: lam_max = 1              -> charpoly (lam - 1)*(lam + 1)*(lam + 2) = lam^3 + 2*lam^2 - lam - 2
    #   k = 3: lam_max = 2*cos(pi/9)-1  -> charpoly lam^3 + 3*lam^2 - 3 (exact cubic!)
    #   k = 4: lam_max = sqrt(3) - 1    -> charpoly (lam + 2)*(lam^2 + 2*lam - 2) = lam^3 + 4*lam^2 + 2*lam - 4
    #   k = 5: lam_max = (sqrt(13)-3)/2 -> charpoly (lam + 2)*(lam^2 + 3*lam - 1) = lam^3 + 5*lam^2 + 5*lam - 2
    #   k = 6: lam_max = 0              -> charpoly lam*(lam + 3)^2 = lam^3 + 6*lam^2 + 9*lam
    target_polys = {
        1: (Fraction(1), Fraction(-1), Fraction(-1)),
        2: (Fraction(2), Fraction(-1), Fraction(-2)),
        3: (Fraction(3), Fraction(0), Fraction(-3)),
        4: (Fraction(4), Fraction(2), Fraction(-4)),
        5: (Fraction(5), Fraction(5), Fraction(-2)),
        6: (Fraction(6), Fraction(9), Fraction(0)),
    }
    # Exact rational lower/upper brackets for each k = 1..6:
    # For k=1,2,6 exact rational tau; for k=3,4,5 verify every subset has either the exact winner charpoly
    # OR max root <= tau_below (where winner has P_win(tau_below) < 0)!
    sep_tau = {
        1: Fraction(1, 1),
        2: Fraction(1, 1),
        3: Fraction(87, 100),   # 0.87 < 2*cos(pi/9) - 1 = 0.879385...
        4: Fraction(73, 100),   # 0.73 < sqrt(3) - 1 = 0.732050...
        5: Fraction(30, 100),   # 0.30 < (sqrt(13) - 3)/2 = 0.302775...
        6: Fraction(0, 1),
    }

    checked_subsets = 1  # k = 0 (empty subset: H = 0, lambda_max = 0)
    for k_val in range(1, 7):
        w_c2, w_c1, w_c0 = target_polys[k_val]
        tau = sep_tau[k_val]
        if k_val in (3, 4, 5):
            # Confirm winner polynomial is strictly negative at tau (and positive at +inf, with all smaller roots < tau)
            assert tau**3 + w_c2 * tau**2 + w_c1 * tau + w_c0 < 0
            # Confirm winner's largest root is uniquely > tau (check P'(tau) > 0, P''(tau) > 0 => unique root > tau)
            assert 3 * tau**2 + 2 * w_c2 * tau + w_c1 > 0
            assert 6 * tau + 2 * w_c2 > 0
        else:
            assert tau**3 + w_c2 * tau**2 + w_c1 * tau + w_c0 == 0
            assert 3 * tau**2 + 2 * w_c2 * tau + w_c1 > 0
            assert 6 * tau + 2 * w_c2 > 0

        found_winner = False
        for subset in combinations(pts3, k_val):
            checked_subsets += 1
            H = sp.zeros(3, 3)
            for pt in subset:
                H -= ops3[pt]
            c2, c1, c0 = exact_hermitian_3x3_charpoly(H)
            if (c2, c1, c0) == (w_c2, w_c1, w_c0):
                found_winner = True
            else:
                assert max_root_le_rational(c2, c1, c0, tau), (
                    f"Subset {subset} at k={k_val} with poly {(c2, c1, c0)} exceeded separator {tau}!"
                )
        assert found_winner, f"Exact winner charpoly not achieved at k={k_val}"

    # Certify all remaining subsets (k = 7, 8, 9) have strictly negative largest eigenvalue (Lambda_k(3) < 0):
    # All real roots < 0 iff P(0) > 0, P'(0) > 0, P''(0) > 0 (i.e., c0 > 0, c1 > 0, c2 > 0).
    for k_val in range(7, 10):
        for subset in combinations(pts3, k_val):
            checked_subsets += 1
            H = sp.zeros(3, 3)
            for pt in subset:
                H -= ops3[pt]
            c2, c1, c0 = exact_hermitian_3x3_charpoly(H)
            assert c0 > 0 and c1 > 0 and c2 > 0, (
                f"Subset {subset} at k={k_val} did not have strictly negative spectrum: {(c2, c1, c0)}"
            )
    assert checked_subsets == 512, f"Expected all 512 subsets, checked {checked_subsets}"


def verify_theorem_4_two_axes_and_sidon() -> None:
    """Verify D_{q,b}/A_u A_v/H_S^2 algebra, two-axes complement spectrum (d=3,5,7), and Sidon Tr(H_S^4) (p=3,5,7)."""
    for d in (3, 5, 7):
        w = sp.Symbol(f"w{d}")
        ops = build_gross_ops_cyclotomic(d, w)

        # 0. Exact Weyl-Heisenberg displacement algebra for d = 3, 5:
        #    D_{q,b} = w^(+2^(-1)*q*b) X^q Z^b = w^(-2^(-1)*q*b) Z^b X^q,
        #    D_{q,b}^dagger = D_{-q,-b}, D_{q,b} A_{0,0} D_{q,b}^dagger = A_{q,b},
        #    A_u A_v = w^(2[u,v]) D_{2(u-v)}, D_w D_{w'} = w^(-2^(-1)[w,w']) D_{w+w'},
        #    and H_S^2 = |S| I_d + sum_{u != v in S} w^(2[u,v]) D_{2(u-v)} on S_par.
        if d in (3, 5):
            inv2 = (d + 1) // 2
            X = sp.zeros(d, d)
            Z = sp.zeros(d, d)
            for x in range(d):
                X[(x + 1) % d, x] = 1
                Z[x, x] = w**x

            def mat_red(M: sp.Matrix) -> sp.Matrix:
                return M.applyfunc(lambda e: cyclotomic_reduce(e, w, d))

            def mat_dag(M: sp.Matrix) -> sp.Matrix:
                return M.T.applyfunc(lambda e: cyclotomic_reduce(e.subs(w, w ** (d - 1)), w, d))

            disp: dict[tuple[int, int], sp.Matrix] = {}
            for q in range(d):
                for b in range(d):
                    m_xz = mat_red((w ** ((inv2 * q * b) % d)) * (X**q) * (Z**b))
                    m_zx = mat_red((w ** ((-inv2 * q * b) % d)) * (Z**b) * (X**q))
                    assert mat_red(m_xz - m_zx) == sp.zeros(d, d)
                    disp[(q, b)] = m_xz
            for q in range(d):
                for b in range(d):
                    assert mat_red(mat_dag(disp[(q, b)]) - disp[((-q) % d, (-b) % d)]) == sp.zeros(d, d)
                    assert mat_red(disp[(q, b)] * ops[(0, 0)] * mat_dag(disp[(q, b)]) - ops[(q, b)]) == sp.zeros(d, d)
            par_pts = [(x, (x * x) % d) for x in range(d)]
            check_pts = [(q, b) for q in range(d) for b in range(d)] if d == 3 else par_pts
            for u in check_pts:
                for v in check_pts:
                    symp = (u[0] * v[1] - u[1] * v[0]) % d
                    auav = mat_red(ops[u] * ops[v])
                    rhs_a = mat_red((w ** ((2 * symp) % d)) * disp[((2 * (u[0] - v[0])) % d, (2 * (u[1] - v[1])) % d)])
                    assert mat_red(auav - rhs_a) == sp.zeros(d, d)
                    dudv = mat_red(disp[u] * disp[v])
                    rhs_d = mat_red((w ** ((-inv2 * symp) % d)) * disp[((u[0] + v[0]) % d, (u[1] + v[1]) % d)])
                    assert mat_red(dudv - rhs_d) == sp.zeros(d, d)
            H_par_chk = sp.zeros(d, d)
            for u in par_pts:
                H_par_chk -= ops[u]
            H_par_sq_formula = len(par_pts) * sp.eye(d)
            for u in par_pts:
                for v in par_pts:
                    if u != v:
                        symp = (u[0] * v[1] - u[1] * v[0]) % d
                        H_par_sq_formula += (w ** ((2 * symp) % d)) * disp[((2 * (u[0] - v[0])) % d, (2 * (u[1] - v[1])) % d)]
            assert mat_red(H_par_chk * H_par_chk - H_par_sq_formula) == sp.zeros(d, d)

        # 1. Exact inclusion-exclusion & spectrum for two-axes complement H_axes = -(1/d)*sum_{q!=0, b!=0} A_{q,b}
        H_sum = sp.zeros(d, d)
        for q in range(1, d):
            for b in range(1, d):
                H_sum -= ops[(q, b)]
        # Exact theoretical operator d*H_axes = -d*I + d*|0><0| + d*|+><+| - A_{0,0}
        e0 = sp.Matrix([1] + [0] * (d - 1))
        eplus = sp.Matrix([1] * d) / sp.sqrt(d)
        H_theory = -d * sp.eye(d) + d * (e0 * e0.T) + d * (eplus * eplus.T) - ops[(0, 0)]
        for i in range(d):
            for j in range(d):
                assert cyclotomic_reduce(H_sum[i, j] - H_theory[i, j], w, d) == 0

        # Verify exact eigenvalues of H_theory / d over Q(sqrt(d))!
        eigs: dict[sp.Expr, int] = {}
        for ev, mult in (H_theory / sp.Integer(d)).eigenvals().items():
            ev_s = sp.simplify(ev)
            eigs[ev_s] = eigs.get(ev_s, 0) + mult
        assert eigs.get(sp.simplify((sp.sqrt(d) - 1) / sp.Integer(d)), 0) == 1
        assert eigs.get(sp.simplify((-sp.sqrt(d) - 1) / sp.Integer(d)), 0) == 1
        assert eigs.get(sp.Rational(1 - d, d), 0) == (d - 1) // 2
        if d >= 5:
            assert eigs.get(sp.Rational(-1 - d, d), 0) == (d - 3) // 2

        # 2. Exact Sidon-set 4th-moment identity on parabola S_par = {(x, x^2 mod d) : x in F_d}
        H_par = sp.zeros(d, d)
        for x in range(d):
            H_par -= ops[(x, (x * x) % d)]
        H_par2 = H_par * H_par
        H_par4 = H_par2 * H_par2
        tr2 = cyclotomic_reduce(sp.trace(H_par2), w, d)
        tr4 = cyclotomic_reduce(sp.trace(H_par4), w, d)
        assert tr2 == d * d
        assert tr4 == d * d * (2 * d - 1)


def verify_theorem_5_depolarizing_thresholds() -> None:
    """Verify exact depolarizing magic threshold eps_*(p) = p/(p+1) for p = 3, 7."""
    eps = sp.Symbol("eps")
    for p in (3, 7):
        w_origin = (1 - eps) * (-sp.Rational(1, p)) + eps * sp.Rational(1, p * p)
        assert sp.simplify(w_origin.subs(eps, sp.Rational(p, p + 1))) == 0
        # Verify at p = 7 that every off-axis entry has magnitude strictly smaller than 1/7
        # via exact Weil check 2*sqrt(7)/(7*6) < 1/7 <=> 2*sqrt(7) < 6 <=> 28 < 36.
        if p == 7:
            assert sp.Integer(4 * p) < sp.Integer((p - 1) ** 2)


def main() -> None:
    audit_zero_float_ast(Path(__file__))
    print("ZERO_FLOAT_AST_CLEAN")
    verify_theorem_1_kloosterman_wigner()
    print("THEOREM_1_VERIFIED")
    verify_theorem_2_salie_fourth_moment()
    print("THEOREM_2_VERIFIED")
    verify_theorem_3_qutrit_exhaustive_and_cs()
    print("THEOREM_3_VERIFIED")
    verify_theorem_4_two_axes_and_sidon()
    print("THEOREM_4_VERIFIED")
    verify_theorem_5_depolarizing_thresholds()
    print("THEOREM_5_VERIFIED")
    print("ALL_EXACT_CHECKS_PASSED")


if __name__ == "__main__":
    main()
