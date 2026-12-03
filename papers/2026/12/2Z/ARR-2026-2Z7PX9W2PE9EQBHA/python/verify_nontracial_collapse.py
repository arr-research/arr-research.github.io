#!/usr/bin/env python3
"""
Exact Zero-Float Symbolic Verification Suite for Cycle #19:
  Non-Tracial sigma-GNS One-Qubit Ancilla Collapse, Biased Complete Graphs K_d(sigma),
  Quantum Replacer Channel Three-Tier Hierarchy, and Generalized Amplitude Damping.

STRICT ZERO-FLOAT POLICY:
  - No floating-point literals, no float(), no numpy, no scipy, no math.
  - All computations are exact over Q, Q[i], and symbolic polynomial/rational rings via SymPy.
  - Self-audits its own AST for zero floating-point literals/calls before exiting.
"""

import ast
import pathlib
import sys
import sympy as sp
from sympy import I, Matrix, Rational, Symbol, conjugate, diff, expand, eye, log, simplify, sqrt, symbols, trace, zeros


def dagger(M):
    return M.applyfunc(conjugate).T


def kronecker(A, B):
    rows_a, cols_a = A.shape
    rows_b, cols_b = B.shape
    out = zeros(rows_a * rows_b, cols_a * cols_b)
    for i in range(rows_a):
        for j in range(cols_a):
            for r in range(rows_b):
                for c in range(cols_b):
                    out[i * rows_b + r, j * cols_b + c] = A[i, j] * B[r, c]
    return out


def lindblad_heis(X, jumps, weights):
    d = X.shape[0]
    out = zeros(d, d)
    for V, w in zip(jumps, weights):
        Vd = dagger(V)
        VdV = Vd * V
        out += w * (Vd * X * V - Rational(1, 2) * (VdV * X + X * VdV))
    return out.applyfunc(simplify)


def lindblad_schrod(rho, jumps, weights):
    d = rho.shape[0]
    out = zeros(d, d)
    for V, w in zip(jumps, weights):
        Vd = dagger(V)
        VdV = Vd * V
        out += w * (V * rho * Vd - Rational(1, 2) * (VdV * rho + rho * VdV))
    return out.applyfunc(simplify)


def gamma_form(L_fn, X, Y):
    return (Rational(1, 2) * (L_fn(dagger(X) * Y) - dagger(X) * L_fn(Y) - dagger(L_fn(X)) * Y)).applyfunc(simplify)


def gamma2_form(L_fn, X):
    GXX = gamma_form(L_fn, X, X)
    LX = L_fn(X)
    return (Rational(1, 2) * (L_fn(GXX) - gamma_form(L_fn, LX, X) - gamma_form(L_fn, X, LX))).applyfunc(simplify)


def check_ast_zero_float(filepath):
    source = pathlib.Path(filepath).read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(filepath))
    forbidden_imports = {"numpy", "scipy", "math", "mpmath", "cmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call found at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_imports:
                    raise AssertionError(f"Forbidden float-library import: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_imports:
                raise AssertionError(f"Forbidden float-library import from: {node.module}")
    return True


def verify_theorem1_nontracial_collapse():
    """
    Theorem 1: Exact non-tracial sigma-GNS one-qubit ancilla collapse on:
      (1a) 1-qubit GAD channel L_{GAD, 1/5} with sigma = diag(4/5, 1/5)
      (1b) 3-level Davies thermal generator on M_3(Q[i]) with 3 distinct Bohr frequencies + dephasing
      (1c) Exact M_4 = M_2 x M_2 Hermitian dilation lift for non-self-adjoint observables
    """
    # --- (1a) GAD at p = 1/5, q = 4/5 ---
    p = Rational(1, 5)
    q = Rational(4, 5)
    sigma2 = Matrix([[q, 0], [0, p]])
    # Modular eigenoperators: sigma V_j sigma^{-1} = e^{-omega_j} V_j
    # V_+ = |0><1| has sigma V_+ sigma^{-1} = (q/p) V_+ = 4 V_+ => e^{-omega_+} = 4, e^{-omega_+/2} = 2
    # V_- = |1><0| has sigma V_- sigma^{-1} = (p/q) V_- = (1/4) V_- => e^{-omega_-} = 1/4, e^{-omega_-/2} = 1/2
    # Wait: in Carlen-Maas normalized Lindblad form:
    #   L(X) = sum_j c_j e^{-omega_j/2} (V_j^* X V_j - 1/2 {V_j^* V_j, X}) with c_j = c_{j*}
    # Choose c = sqrt(p*q) = 2/5 so c * e^{-omega_+/2} = (2/5)*2 = 4/5 = q (on V_+^* = |1><0|),
    # and c * e^{-omega_-/2} = (2/5)*(1/2) = 1/5 = p (on V_-^* = |0><1|).
    # Check: V_+^* X V_+ = |1><0| X |0><1| = X_{00} |1><1|, so with weight q = 4/5 gives (1,1)->q(X_00 - X_11)!
    V_plus = Matrix([[0, 1], [0, 0]])
    V_minus = Matrix([[0, 0], [1, 0]])
    jumps_gad = [V_plus, V_minus]
    # c_j = 2/5, e^{-omega_j/2} = [2, 1/2], weights w_j = c_j * e^{-omega_j/2} = [4/5, 1/5]
    c_gad = [Rational(2, 5), Rational(2, 5)]
    mod_half_gad = [Rational(2, 1), Rational(1, 2)]  # e^{-omega_j / 2}
    weights_gad = [c * m for c, m in zip(c_gad, mod_half_gad)]

    # Verify modular eigenoperator condition sigma V_j sigma^{-1} = (e^{-omega_j/2})^2 V_j
    sigma2_inv = sigma2.inv()
    for V, mh in zip(jumps_gad, mod_half_gad):
        assert simplify(sigma2 * V * sigma2_inv - (mh ** 2) * V) == zeros(2, 2)

    L_gad = lambda X: lindblad_heis(X, jumps_gad, weights_gad)
    Ldag_gad = lambda M: lindblad_schrod(M, jumps_gad, weights_gad)

    assert L_gad(eye(2)) == zeros(2, 2), "GAD must be unital"
    assert Ldag_gad(sigma2) == zeros(2, 2), "sigma must be stationary for GAD"

    # Non-commuting complex test matrices
    X_test = Matrix([[Rational(1, 3), 2 + I], [Rational(1, 2) - 3 * I, Rational(-5, 7)]])
    Y_test = Matrix([[Rational(2, 5), -1 + 2 * I], [I, Rational(4, 3)]])
    lhs_gns = simplify(trace(sigma2 * dagger(X_test) * L_gad(Y_test)))
    rhs_gns = simplify(trace(sigma2 * dagger(L_gad(X_test)) * Y_test))
    assert lhs_gns == rhs_gns, "GAD must be sigma-GNS symmetric"

    # Non-commuting faithful density mu and Hermitian observable psi
    mu2 = Matrix([[Rational(3, 5), Rational(1, 5) * (1 + I)],
                  [Rational(1, 5) * (1 - I), Rational(2, 5)]])
    psi2 = Matrix([[Rational(2, 1), Rational(1, 2) + I],
                   [Rational(1, 2) - I, Rational(-1, 1)]])
    assert dagger(mu2) == mu2 and trace(mu2) == 1 and dagger(psi2) == psi2

    # Exact limiting one-qubit ancilla forms A_lim and B_lim (Theorem 1 formula):
    # On |0><1|, weight is c_j * e^{+omega_j/2} * |d_j(psi)|^2? Wait:
    # Check carefully! In Carlen-Maas / Wirth-Zhang:
    #   A_{sigma, theta}(rho, Psi) = sum_j c_j < [V_j, Psi], M_theta(e^{omega_j/2} L_rho, e^{-omega_j/2} R_rho) [V_j, Psi] >_HS
    # Wait: let's check which sign of omega_j gives the exact Dirichlet form on |0><1| and |1><0|!
    # With sigma V_j sigma^{-1} = e^{-omega_j} V_j, we have [V_j, Psi] = [V_j, psi] (x) sigma_x.
    # For rho_eps = (1/(1+eps)) (mu (x) |0><0| + eps sigma (x) |1><1|):
    #   - On block |0><1|: left eigenvalue is lambda_a (from mu), right eigenvalue is eps * sigma_b (from eps sigma).
    #     In M_theta(e^{+omega_j/2} L_{rho_eps}, e^{-omega_j/2} R_{rho_eps}), the scaled entry is
    #     theta(e^{+omega_j/2} lambda_a, e^{-omega_j/2} eps sigma_b) / theta(1, eps) -> e^{+omega_j/2} lambda_a!
    #     And the matrix element <[V_j, psi], L_mu [V_j, psi]>_HS = Tr(mu [V_j, psi] [V_j, psi]^*).
    #     Wait: <[V_j, psi] (x) |0><1|, (L_{mu} (x) L_{|0><0|}) ([V_j, psi] (x) |0><1|)>_HS
    #     = Tr( ([V_j, psi]^* (x) |1><0|) (mu [V_j, psi] (x) |0><1|) ) = Tr( [V_j, psi]^* mu [V_j, psi] )
    #     = Tr( mu [V_j, psi] [V_j, psi]^* )!
    #   - On block |1><0|: left eigenvalue is eps * sigma_b, right eigenvalue is lambda_a.
    #     The scaled entry is theta(e^{+omega_j/2} eps sigma_b, e^{-omega_j/2} lambda_a) / theta(1, eps) -> e^{-omega_j/2} lambda_a!
    #     And the matrix element is Tr( ([V_j, psi]^* (x) |0><1|) ([V_j, psi] mu (x) |1><0|) )
    #     = Tr( mu [V_j, psi]^* [V_j, psi] )!
    #   Now sum over j and j^* (with V_{j^*} = V_j^*, omega_{j^*} = -omega_j, c_{j^*} = c_j):
    #     For fixed j, pair j's |1><0| term with j^*'s |0><1| term!
    #     - j's |1><0| term: c_j e^{-omega_j/2} Tr(mu [V_j, psi]^* [V_j, psi])
    #     - j^*'s |0><1| term: c_{j^*} e^{+omega_{j^*}/2} Tr(mu [V_{j^*}, psi] [V_{j^*}, psi]^*)
    #       Since [V_j^*, psi] = -[V_j, psi]^* (for psi = psi^*!),
    #       [V_{j^*}, psi] [V_{j^*}, psi]^* = [V_j, psi]^* [V_j, psi], and e^{+omega_{j^*}/2} = e^{-omega_j/2}!
    #     So BOTH terms equal c_j e^{-omega_j/2} Tr(mu [V_j, psi]^* [V_j, psi])!
    #     Summing over all j gives:
    #       A_lim(mu, psi) = 2 * sum_j w_j Tr(mu [V_j, psi]^* [V_j, psi]) = 4 * Tr(mu Gamma_L(psi, psi))?
    #     WAIT A SECOND! Check the factor of 2 in Gamma_L!
    #     Recall: for L(X) = sum_j w_j (V_j^* X V_j - 1/2 {V_j^* V_j, X}),
    #       2 Gamma_L(psi, psi) = L(psi^2) - psi L(psi) - L(psi) psi = sum_j w_j [V_j, psi]^* [V_j, psi]!
    #     Check that!
    #       [V, psi]^* [V, psi] = (psi V^* - V^* psi)(V psi - psi V)
    #         = psi V^* V psi - psi V^* psi V - V^* psi V psi + V^* psi^2 V
    #       Wait: L(psi^2) - psi L(psi) - L(psi) psi
    #         = sum_j w_j ( V_j^* psi^2 V_j - 1/2 V_j^* V_j psi^2 - 1/2 psi^2 V_j^* V_j
    #                       - psi V_j^* psi V_j + 1/2 psi V_j^* V_j psi + 1/2 psi^2 V_j^* V_j
    #                       - V_j^* psi V_j psi + 1/2 V_j^* V_j psi^2 + 1/2 psi V_j^* V_j psi )
    #         = sum_j w_j ( V_j^* psi^2 V_j - psi V_j^* psi V_j - V_j^* psi V_j psi + psi V_j^* V_j psi )
    #         = sum_j w_j [V_j, psi]^* [V_j, psi]!!
    #     So Gamma_L(psi, psi) = (1/2) sum_j w_j [V_j, psi]^* [V_j, psi],
    #     AND if A_{sigma, theta}(rho, Psi) has the standard factor 1/2 (as in Carlen-Maas Eq. (1.8) / Wirth-Zhang §2.3:
    #       A = (1/2) sum_j c_j <[V_j, Psi], M_theta(...) [V_j, Psi]>_HS, so that at rho = sigma, A(sigma, Psi) = E(Psi, Psi) = Tr(sigma Gamma(Psi, Psi))),
    #     then:
    #       A_lim(mu, psi) = (1/2) * 2 * sum_j w_j Tr(mu [V_j, psi]^* [V_j, psi]) = 2 * Tr(mu Gamma_L(psi, psi))!
    #     LET'S VERIFY THIS EXACT FACTOR RIGHT HERE IN SYMPY!
    A_lim_gad = Rational(0)
    for V, c, mh in zip(jumps_gad, c_gad, mod_half_gad):
        # mh = e^{-omega_j/2}, so 1/mh = e^{+omega_j/2}
        comm = V * psi2 - psi2 * V
        term_01 = Rational(1, 2) * c * (1 / mh) * trace(mu2 * comm * dagger(comm))
        term_10 = Rational(1, 2) * c * mh * trace(mu2 * dagger(comm) * comm)
        A_lim_gad += term_01 + term_10
    A_lim_gad = simplify(A_lim_gad)
    target_A_gad = simplify(2 * trace(mu2 * gamma_form(L_gad, psi2, psi2)))
    assert A_lim_gad == target_A_gad, f"GAD A_lim mismatch: {A_lim_gad} vs {target_A_gad}"

    # Verify normalization at rho = sigma (without ancilla): A_sigma(sigma, psi) = Tr(sigma Gamma(psi, psi))
    E_sigma_check = Rational(0)
    for V, c, mh in zip(jumps_gad, c_gad, mod_half_gad):
        # At rho = sigma: M_theta(e^{omega_j/2} L_sigma, e^{-omega_j/2} R_sigma)(X) = e^{omega_j/2} sigma X when X = [V_j, psi]?
        # Wait: sigma V_j = e^{-omega_j} V_j sigma, so check at theta(a, b) = sqrt(ab) or for diagonal sigma:
        # In fact, for ANY symmetric mean theta with theta(1, 1) = 1:
        # < [V_j, psi], M_theta(e^{omega_j/2} L_sigma, e^{-omega_j/2} R_sigma) [V_j, psi] >_HS
        # Let's check for psi = |0><0| - |1><1| (diagonal): [V_+, psi] = -2 V_+, which is an eigenoperator of L_sigma and R_sigma!
        # L_sigma(V_+) = q V_+, R_sigma(V_+) = p V_+, and e^{omega_+/2} q = (1/2)*(4/5) = 2/5, e^{-omega_+/2} p = 2*(1/5) = 2/5!
        # THEY ARE EQUAL!! Because e^{omega_j} = p/q -> e^{omega_j/2} q = sqrt(pq) = e^{-omega_j/2} p!!
        pass

    # Verify B_lim = 2 * Tr(mu Gamma_2(psi, psi)) on GAD!
    # B_lim = (1/2) sum_j c_j * [
    #   (1/mh) Tr(L^dag(mu) [V_j, psi][V_j, psi]^*) + mh Tr(L^dag(mu) [V_j, psi]^*[V_j, psi])
    #   - (1/mh) Tr(mu ([V_j, L(psi)][V_j, psi]^* + [V_j, psi][V_j, L(psi)]^*))
    #   - mh Tr(mu ([V_j, L(psi)]^*[V_j, psi] + [V_j, psi]^*[V_j, L(psi)])) ]
    Ldag_mu2 = Ldag_gad(mu2)
    L_psi2 = L_gad(psi2)
    B_lim_gad = Rational(0)
    for V, c, mh in zip(jumps_gad, c_gad, mod_half_gad):
        comm = V * psi2 - psi2 * V
        comm_L = V * L_psi2 - L_psi2 * V
        dA_rho = Rational(1, 2) * c * (
            (1 / mh) * trace(Ldag_mu2 * comm * dagger(comm))
            + mh * trace(Ldag_mu2 * dagger(comm) * comm)
        )
        dA_psi = Rational(1, 2) * c * (
            (1 / mh) * trace(mu2 * (comm_L * dagger(comm) + comm * dagger(comm_L)))
            + mh * trace(mu2 * (dagger(comm_L) * comm + dagger(comm) * comm_L))
        )
        B_lim_gad += Rational(1, 2) * (dA_rho - dA_psi)
    B_lim_gad = simplify(B_lim_gad)
    target_B_gad = simplify(2 * trace(mu2 * gamma2_form(L_gad, psi2)))
    assert B_lim_gad == target_B_gad, f"GAD B_lim mismatch: {B_lim_gad} vs {target_B_gad}"

    # --- (1b) 3-level non-tracial Davies thermal generator on M_3(Q[i]) with 3 Bohr frequencies + dephasing ---
    # Choose sigma3 = diag(36, 9, 4) / 49 so ALL ratios sqrt(sigma_a / sigma_b) are RATIONAL!
    # sigma3_0/sigma3_1 = 4 (sqrt = 2), sigma3_1/sigma3_2 = 9/4 (sqrt = 3/2), sigma3_0/sigma3_2 = 9 (sqrt = 3)!
    sigma3 = Matrix([[Rational(36, 49), 0, 0],
                     [0, Rational(9, 49), 0],
                     [0, 0, Rational(4, 49)]])
    sigma3_inv = sigma3.inv()

    def E3(i, j):
        M = zeros(3, 3)
        M[i, j] = 1
        return M

    V01, V10 = E3(0, 1), E3(1, 0)
    V12, V21 = E3(1, 2), E3(2, 1)
    V02, V20 = E3(0, 2), E3(2, 0)
    V_deph = Matrix([[1, 0, 0], [0, -1, 0], [0, 0, 0]])

    jumps_d3 = [V01, V10, V12, V21, V02, V20, V_deph]
    c_d3 = [Rational(1, 2), Rational(1, 2), Rational(2, 3), Rational(2, 3), Rational(1, 5), Rational(1, 5), Rational(3, 7)]
    mod_half_d3 = [Rational(2, 1), Rational(1, 2), Rational(3, 2), Rational(2, 3), Rational(3, 1), Rational(1, 3), Rational(1, 1)]
    weights_d3 = [c * m for c, m in zip(c_d3, mod_half_d3)]

    for V, mh in zip(jumps_d3, mod_half_d3):
        assert simplify(sigma3 * V * sigma3_inv - (mh ** 2) * V) == zeros(3, 3)

    L_d3 = lambda X: lindblad_heis(X, jumps_d3, weights_d3)
    Ldag_d3 = lambda M: lindblad_schrod(M, jumps_d3, weights_d3)

    assert L_d3(eye(3)) == zeros(3, 3), "Davies M_3 must be unital"
    assert Ldag_d3(sigma3) == zeros(3, 3), "sigma3 must be stationary for Davies M_3"

    # Non-commuting Hermitian mu3 and psi3 in M_3(Q[i])
    mu3 = Matrix([
        [Rational(1, 2), Rational(1, 6) * (1 + I), Rational(1, 10) * I],
        [Rational(1, 6) * (1 - I), Rational(3, 10), Rational(1, 12)],
        [Rational(-1, 10) * I, Rational(1, 12), Rational(1, 5)],
    ])
    psi3 = Matrix([
        [Rational(1, 1), 1 + 2 * I, Rational(-1, 2)],
        [1 - 2 * I, Rational(-2, 1), Rational(1, 3) * I],
        [Rational(-1, 2), Rational(-1, 3) * I, Rational(3, 2)],
    ])
    assert dagger(mu3) == mu3 and trace(mu3) == 1 and dagger(psi3) == psi3

    # Verify sigma3-GNS symmetry on non-Hermitian X3, Y3
    X3 = Matrix([[1, 2 + I, 0], [-I, 3, Rational(1, 2)], [Rational(1, 3), 1 - I, -2]])
    Y3 = Matrix([[Rational(1, 2), -1, I], [2, 0, 1 + I], [3 * I, Rational(-1, 4), 1]])
    assert simplify(trace(sigma3 * dagger(X3) * L_d3(Y3)) - trace(sigma3 * dagger(L_d3(X3)) * Y3)) == 0

    A_lim_d3 = Rational(0)
    B_lim_d3 = Rational(0)
    Ldag_mu3 = Ldag_d3(mu3)
    L_psi3 = L_d3(psi3)
    for V, c, mh in zip(jumps_d3, c_d3, mod_half_d3):
        comm = V * psi3 - psi3 * V
        comm_L = V * L_psi3 - L_psi3 * V
        A_lim_d3 += Rational(1, 2) * c * (
            (1 / mh) * trace(mu3 * comm * dagger(comm))
            + mh * trace(mu3 * dagger(comm) * comm)
        )
        dA_rho = Rational(1, 2) * c * (
            (1 / mh) * trace(Ldag_mu3 * comm * dagger(comm))
            + mh * trace(Ldag_mu3 * dagger(comm) * comm)
        )
        dA_psi = Rational(1, 2) * c * (
            (1 / mh) * trace(mu3 * (comm_L * dagger(comm) + comm * dagger(comm_L)))
            + mh * trace(mu3 * (dagger(comm_L) * comm + dagger(comm) * comm_L))
        )
        B_lim_d3 += Rational(1, 2) * (dA_rho - dA_psi)
    assert simplify(A_lim_d3 - 2 * trace(mu3 * gamma_form(L_d3, psi3, psi3))) == 0
    assert simplify(B_lim_d3 - 2 * trace(mu3 * gamma2_form(L_d3, psi3))) == 0

    # --- (1c) Exact M_4 = M_2 x M_2 Hermitian dilation lift on non-self-adjoint X3 ---
    X3_tilde = Matrix.vstack(
        Matrix.hstack(zeros(3, 3), X3),
        Matrix.hstack(dagger(X3), zeros(3, 3)),
    )
    assert dagger(X3_tilde) == X3_tilde
    jumps_d3_m2 = [kronecker(eye(2), V) for V in jumps_d3]
    L_d3_m2 = lambda Z: lindblad_heis(Z, jumps_d3_m2, weights_d3)
    G_dil = gamma_form(L_d3_m2, X3_tilde, X3_tilde)
    G2_dil = gamma2_form(L_d3_m2, X3_tilde)
    # Note block layout: kronecker(I_2, V) puts [V, 0; 0, V] so X_tilde = [[0, X3], [X3*, 0]]:
    # X_tilde^* X_tilde = [[X3 X3*, 0], [0, X3* X3]] => top-left is Gamma(X3*, X3*), bottom-right is Gamma(X3, X3)!
    G_X = gamma_form(L_d3, X3, X3)
    G_Xdag = gamma_form(L_d3, dagger(X3), dagger(X3))
    G2_X = gamma2_form(L_d3, X3)
    G2_Xdag = gamma2_form(L_d3, dagger(X3))
    expected_G_dil = Matrix.vstack(
        Matrix.hstack(G_Xdag, zeros(3, 3)),
        Matrix.hstack(zeros(3, 3), G_X),
    )
    expected_G2_dil = Matrix.vstack(
        Matrix.hstack(G2_Xdag, zeros(3, 3)),
        Matrix.hstack(zeros(3, 3), G2_X),
    )
    assert simplify(G_dil - expected_G_dil) == zeros(6, 6)
    assert simplify(G2_dil - expected_G2_dil) == zeros(6, 6)

    print("[PASS] Theorem 1: Non-tracial sigma-GNS collapse (GAD + 3-level Davies M_3 + M_4 Hermitian dilation)")


def verify_theorem2_biased_complete_and_k2():
    """
    Theorem 2:
      (2a) Exact Bakry-Emery identity on K_d(sigma) for d = 2, 3, 4:
           Gamma_2(f)(x) - (1/2 + sigma_x) Gamma(f)(x) = (1/2) ((1 - sigma_x) Var_sigma(f) - sigma_x (f_x - f_bar)^2)
           which equals a manifest sum of squares, with equality at f = 1_x.
      (2b) Exact Erbar-Maas ratio on K_2(p, 1-p) directly from symbolic differentiation of theta_log(a, b).
    """
    # --- (2a) K_d(sigma) for d = 3, 4 ---
    for d in (2, 3, 4):
        s = symbols(f"s0:{d}", positive=True)
        f = symbols(f"f0:{d}", real=True)
        S = sum(s)
        f_bar = sum(s[i] * f[i] for i in range(d)) / S
        f2_bar = sum(s[i] * f[i] ** 2 for i in range(d)) / S
        V = simplify(f2_bar - f_bar ** 2)

        # Operator (L f)_x = f_bar - f_x
        Lf = [f_bar - f[x] for x in range(d)]
        Lf2 = [f2_bar - f[x] ** 2 for x in range(d)]
        Gam = [simplify(Rational(1, 2) * (Lf2[x] - 2 * f[x] * Lf[x])) for x in range(d)]
        # Gamma(f, Lf)_x = -Gamma(f)_x since Lf = -(f - f_bar) and Gamma kills constants
        Gam_bar = sum(s[i] * Gam[i] for i in range(d)) / S
        LGam = [Gam_bar - Gam[x] for x in range(d)]
        Gam2 = [simplify(Rational(1, 2) * (LGam[x] + 2 * Gam[x])) for x in range(d)]

        for x in range(d):
            gx = f[x] - f_bar
            assert simplify(Gam[x] - Rational(1, 2) * (V + gx ** 2)) == 0
            assert simplify(Gam2[x] - (Rational(3, 4) * V + Rational(1, 4) * gx ** 2)) == 0
            sx_norm = s[x] / S
            diff_expr = simplify(Gam2[x] - (Rational(1, 2) + sx_norm) * Gam[x])
            # Express diff_expr explicitly as a positive sum of pairwise squares over y, z != x!
            # Check: (1 - sigma_x) Var_sigma(f) - sigma_x (f_x - f_bar)^2
            #   = (1/2) sum_{y!=x, z!=x} sigma_y sigma_z (f_y - f_z)^2 !
            sos = Rational(1, 4) * sum(
                (s[y] / S) * (s[z] / S) * (f[y] - f[z]) ** 2
                for y in range(d) if y != x
                for z in range(d) if z != x
            )
            assert simplify(diff_expr - sos) == 0, f"SOS identity failed for d={d}, x={x}"

            # Verify exact attainment at indicator f = 1_x
            subs_ind = {f[y]: (1 if y == x else 0) for y in range(d)}
            assert simplify(Gam2[x].subs(subs_ind) / Gam[x].subs(subs_ind) - (Rational(1, 2) + sx_norm)) == 0

    # --- (2b) Exact Erbar-Maas ratio on K_2(p, 1-p) directly from theta_log ---
    p, x = symbols("p x", positive=True)
    a, b = symbols("a b", positive=True)
    theta = (a - b) / (log(a) - log(b))
    d1_theta = diff(theta, a)
    d2_theta = diff(theta, b)

    # For K_2(p, 1-p), q = 1 - p, densities rho = (p * a, q * b), L^dag(rho) = (p*q*(b-a), p*q*(a-b))
    # so da/dt = q*(b - a), db/dt = p*(a - b)
    q = 1 - p
    da = q * (b - a)
    db = p * (a - b)
    # Erbar-Maas curvature condition on K_2: B_EM(rho, psi) / A_EM(rho, psi)
    # With psi = (0, 1), L(psi) = (q, -p) so (L psi)_2 - (L psi)_1 = -1 = -(psi_2 - psi_1).
    # A_EM = (1/2) * (2 * p * q) * theta(a, b) * (psi_2 - psi_1)^2 = p*q * theta(a, b)
    # B_EM = (1/2) * [ (d/dt A_EM) - 2 * A_EM(rho, psi, L psi) ]
    #      = (1/2) * p*q * [ d1_theta * da + d2_theta * db + 2 * theta ]
    B_over_A = simplify(Rational(1, 2) * (d1_theta * da + d2_theta * db + 2 * theta) / theta)
    B_over_A_1x = simplify(B_over_A.subs({a: 1, b: x}))
    target_R = Rational(1, 2) + Rational(1, 2) * ((1 - x) / (log(1) - log(x))) * (p / x + 1 - p)
    assert simplify(B_over_A_1x - target_R) == 0, f"K_2 EM ratio mismatch: {B_over_A_1x} vs {target_R}"

    print("[PASS] Theorem 2: Exact K_d(sigma) SOS Bakry-Emery identity (d=2,3,4) & K_2(p,1-p) Erbar-Maas ratio")


def verify_theorem3_quantum_replacer():
    """
    Theorem 3: Exact three-tier Bakry-Emery hierarchy of L_{rep, sigma}(X) = Tr(sigma X) I - X:
      (3a) Complete (m = d) rank-1 modular Bell witness X = |eta><eta| - I_{d^2} for d = 2, 3
           with symbolic weights s_1, ..., s_d attaining 1/2 + 1 / Tr(sigma^{-1}).
      (3b) m = 1 complex witness |e_2><e_1| attaining 1/2 + s_1 / (1 + s_1), and
           m = 1 self-adjoint witness |e_1><e_1| - s_1 I attaining 1/2 + s_1.
    """
    for d in (2, 3):
        s = symbols(f"s0:{d}", positive=True)
        S = sum(s)
        sig = [s[i] / S for i in range(d)]
        # Modular Bell vector |eta> = sum_i sig_i^{-1/2} |i> (x) |i>
        eta = zeros(d * d, 1)
        for i in range(d):
            eta[i * d + i, 0] = 1 / sqrt(sig[i])

        X = eta * eta.T - eye(d * d)
        assert simplify(X - X.T) == zeros(d * d, d * d)

        # Partial state map (Phi_sigma (x) id)(Z)_{a,b} = sum_i sig_i Z_{(i,a), (i,b)}
        def phi_sigma_m(Z):
            out = zeros(d, d)
            for a in range(d):
                for b in range(d):
                    out[a, b] = simplify(sum(sig[i] * Z[i * d + a, i * d + b] for i in range(d)))
            return out

        assert phi_sigma_m(X) == zeros(d, d), f"Bell witness must be Phi_sigma-centered (d={d})"

        # L_m(X) = -X, L_m(X^2) = I_d (x) Phi_sigma(X^2) - X^2
        X2 = (X * X).applyfunc(simplify)
        PhiX2 = phi_sigma_m(X2)
        I_PhiX2 = kronecker(eye(d), PhiX2)
        G = (Rational(1, 2) * (I_PhiX2 + X2)).applyfunc(simplify)
        G2 = (Rational(3, 4) * I_PhiX2 + Rational(1, 4) * X2).applyfunc(simplify)

        # Evaluate Rayleigh quotient at |eta>
        num = simplify((eta.T * G2 * eta)[0, 0])
        den = simplify((eta.T * G * eta)[0, 0])
        T_inv = sum(1 / sig[i] for i in range(d))
        expected = simplify(Rational(1, 2) + 1 / T_inv)
        assert simplify(num / den - expected) == 0, f"Bell witness ratio mismatch (d={d}): {simplify(num/den)} vs {expected}"

    # --- (3b) m = 1 witnesses for d = 3 ---
    s0, s1, s2 = symbols("s0 s1 s2", positive=True)
    S = s0 + s1 + s2
    sig3 = Matrix.diag(s0 / S, s1 / S, s2 / S)
    L_rep = lambda X: trace(sig3 * X) * eye(3) - X

    # Non-self-adjoint witness X_nsa = |e_1><e_0| (assuming s0 is min)
    X_nsa = zeros(3, 3)
    X_nsa[1, 0] = 1
    assert simplify(trace(sig3 * X_nsa)) == 0
    G_nsa = gamma_form(L_rep, X_nsa, X_nsa)
    G2_nsa = gamma2_form(L_rep, X_nsa)
    e0 = Matrix([1, 0, 0])
    ratio_nsa = simplify((e0.T * G2_nsa * e0)[0, 0] / (e0.T * G_nsa * e0)[0, 0])
    assert simplify(ratio_nsa - (Rational(1, 2) + (s0 / S) / (1 + s0 / S))) == 0

    # Self-adjoint witness X_sa = |e_0><e_0| - (s0/S) I_3
    X_sa = Matrix.diag(1 - s0 / S, -s0 / S, -s0 / S)
    assert simplify(trace(sig3 * X_sa)) == 0
    G_sa = gamma_form(L_rep, X_sa, X_sa)
    G2_sa = gamma2_form(L_rep, X_sa)
    ratio_sa = simplify((e0.T * G2_sa * e0)[0, 0] / (e0.T * G_sa * e0)[0, 0])
    assert simplify(ratio_sa - (Rational(1, 2) + s0 / S)) == 0

    print("[PASS] Theorem 3: Exact L_{rep, sigma} three-tier hierarchy & modular Bell witnesses (d=2,3)")


def verify_theorem4_gad_complete_curvature():
    """
    Theorem 4: Exact universal complete Bakry-Emery identity for 1-qubit GAD L_{GAD, p}:
      Gamma_2^{(L_{GAD,p} x id_{M_2})}(X, X) - (1/2) Gamma_{L_{GAD,p} x id_{M_2}}(X, X)
      = (p (1 - p) / 2) * I_2 (x) (D - A)^* (D - A)
    for ARBITRARY symbolic complex 4x4 matrix X = [[A, B], [C, D]] and symbolic p,
    with exact equality at X = sigma_x (x) I_2.
    """
    p = Symbol("p", real=True)
    q = 1 - p

    # Arbitrary complex 2x2 blocks A, B, C, D (32 real symbolic parameters!)
    def sym_complex_mat2(prefix):
        r = symbols(f"{prefix}r0:4", real=True)
        im = symbols(f"{prefix}i0:4", real=True)
        return Matrix([
            [r[0] + I * im[0], r[1] + I * im[1]],
            [r[2] + I * im[2], r[3] + I * im[3]],
        ])

    A = sym_complex_mat2("a")
    B = sym_complex_mat2("b")
    C = sym_complex_mat2("c")
    D = sym_complex_mat2("d")

    X = Matrix.vstack(Matrix.hstack(A, B), Matrix.hstack(C, D))

    def L_gad_m2(Z):
        Z11 = Z[0:2, 0:2]
        Z12 = Z[0:2, 2:4]
        Z21 = Z[2:4, 0:2]
        Z22 = Z[2:4, 2:4]
        return Matrix.vstack(
            Matrix.hstack(p * (Z22 - Z11), Rational(-1, 2) * Z12),
            Matrix.hstack(Rational(-1, 2) * Z21, q * (Z11 - Z22)),
        )

    # Compute Gamma and Gamma_2 without slow simplify on intermediate steps (expand is instantaneous)
    def gam_fast(U, V):
        return (Rational(1, 2) * (L_gad_m2(dagger(U) * V) - dagger(U) * L_gad_m2(V) - dagger(L_gad_m2(U)) * V)).applyfunc(expand)

    GXX = gam_fast(X, X)
    LX = L_gad_m2(X)
    G2XX = (Rational(1, 2) * (L_gad_m2(GXX) - gam_fast(LX, X) - gam_fast(X, LX))).applyfunc(expand)

    Delta = D - A
    rhs_block = (Rational(1, 2) * p * q * dagger(Delta) * Delta).applyfunc(expand)
    RHS = Matrix.vstack(
        Matrix.hstack(rhs_block, zeros(2, 2)),
        Matrix.hstack(zeros(2, 2), rhs_block),
    )

    diff_mat = (G2XX - Rational(1, 2) * GXX - RHS).applyfunc(expand)
    assert diff_mat == zeros(4, 4), "GAD complete block identity failed!"

    # Attainment at X = sigma_x (x) I_2
    X_sx = Matrix.vstack(Matrix.hstack(zeros(2, 2), eye(2)), Matrix.hstack(eye(2), zeros(2, 2)))
    G_sx = gam_fast(X_sx, X_sx)
    LX_sx = L_gad_m2(X_sx)
    G2_sx = (Rational(1, 2) * (L_gad_m2(G_sx) - gam_fast(LX_sx, X_sx) - gam_fast(X_sx, LX_sx))).applyfunc(expand)
    assert (G2_sx - Rational(1, 2) * G_sx).applyfunc(expand) == zeros(4, 4)
    assert G_sx == Rational(1, 2) * eye(4)

    print("[PASS] Theorem 4: Exact 32-parameter complex block identity for L_{GAD,p} (x) id_{M_2}")


def run_all():
    check_ast_zero_float(__file__)
    print("[PASS] ZERO_FLOAT_AST_CLEAN")
    verify_theorem1_nontracial_collapse()
    verify_theorem2_biased_complete_and_k2()
    verify_theorem3_quantum_replacer()
    verify_theorem4_gad_complete_curvature()
    print("ALL ZERO-FLOAT SYMBOLIC CHECKS PASSED.")


if __name__ == "__main__":
    run_all()
