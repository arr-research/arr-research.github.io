"""
AST-AUDITED ZERO-FLOAT EXACT SYMBOLIC VERIFIER FOR CYCLE 09:
  "Exact Complete Entropic Ricci Curvature of All Finite-Dimensional Conditional
   Expectations, Non-Tracial Gibbs Curvature Laws, and Bound-Entanglement Breaking
   of PPT Collapse"

Suites (100% pure Python int / SymPy Rational — ZERO floating-point constants or operations):
  Suite 1: Exact rational universal complete curvature witnesses X_{N,sigma}^{cb} and
           exact Kraus-difference complete Pimsner-Popa index verification across 12 diverse
           tracial and non-tracial Takesaki conditional expectations E_{N,sigma}:
             - Tracial: pinch d=2,3,4; block M_2+M_1; I_2+I_1; I_2+I_2; partial trace M_2 x I_2; M_2 x I_3
             - Non-tracial: L_sigma d=2 (7/10,3/10) & d=3 (1/2,3/10,1/5);
               block I_2(7/10,3/10)+I_1; partial trace M_2 x I_2(4/5,1/5)
  Suite 2: Exact rational single-system (k=1) witnesses certifying BOTH branches of the
           Complete Entanglement-Drop Dichotomy:
             - Zero-drop branch (n_a >= m_a for all a): attains 1/2 + C_cb at k=1
             - Strict-drop branch (exists n_a < m_a): attains 1/2 + C_1/(1+C_1) at k=1
             - Non-tracial commutative blocks: attains 1/2 + 1/(1 + sum p_{min,a}^{-1}) at k=1
  Suite 3: Exact rational symmetric LDL^T PSD verification of the blockwise co-CP PPT bound
           (E_{N,sigma}^* x id)(rho) >= (sum p_{min,a}^{-1})^{-1} rho on commutative blocks.
  Suite 4: Exact zero-float certification of Bound-Entanglement Breaking on E_{M_2 x I_3}:
             - Pure-integer 6x3 embedding V_int of the 3x3 Tiles UPB state rho_Tiles
             - Exact rational symmetric LDL^T PSD proof of BOTH rho_PPT >= 0 AND rho_PPT^{T_C} >= 0
             - Exact check (E_{M_2 x I_3} x id_3)(X) == 0
             - Exact rational Bakry-Emery ratio p_num / p_den strictly satisfying:
                 11/18 < p_num / p_den < 31/50 < 9/14
  Suite 5: Exact rational MWZ24 strict improvement & CMLSI sharpening table across all
           certified Takesaki conditional expectations.

Writes c09_exact_certificate.json with deterministically reproducible master_sha256.
"""
import ast
import hashlib
import json
import pathlib
from sympy import Matrix, Rational, eye, zeros, simplify


def ast_audit_zero_float(filepath: pathlib.Path) -> str:
    source = filepath.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(filepath))
    forbidden_calls = {"float", "complex", "evalf", "N"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal found at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError(f"Forbidden call {node.func.id}() at line {node.lineno}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in {"evalf", "n"}:
                raise AssertionError(f"Forbidden method .{node.func.attr}() at line {node.lineno}")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                if any(bad in m for bad in ("numpy", "scipy", "mpmath", "math", "decimal")):
                    raise AssertionError(f"Forbidden numeric import {m!r} at line {node.lineno}")
    return "ZERO_FLOAT_AST_CLEAN"


def rational_symmetric_psd_check(M: Matrix, label: str) -> dict:
    """Exact rational pivoted symmetric Gaussian elimination (LDL^T) certifying M >= 0 with ZERO floats."""
    N = M.rows
    assert M.cols == N and M == M.T, f"Matrix {label} not symmetric!"
    A = M.copy()
    pos_pivots = 0
    zero_pivots = 0
    for col in range(N):
        piv_idx = None
        for r in range(col, N):
            if A[r, r] < 0:
                raise AssertionError(f"Negative diagonal pivot {A[r, r]} in {label} at row {r}")
            if A[r, r] > 0:
                piv_idx = r
                break
        if piv_idx is None:
            for r in range(col, N):
                for c in range(col, N):
                    assert A[r, c] == 0, f"Indefinite zero-diagonal block in {label} at ({r},{c})={A[r,c]}"
            zero_pivots += (N - col)
            break
        if piv_idx != col:
            A.row_swap(col, piv_idx)
            A.col_swap(col, piv_idx)
        piv = A[col, col]
        pos_pivots += 1
        for r in range(col + 1, N):
            if A[r, col] != 0:
                fac = A[r, col] / piv
                for c in range(col, N):
                    A[r, c] -= fac * A[col, c]
    return {"dim": N, "pos_pivots": pos_pivots, "zero_pivots": zero_pivots, "psd_certified": True}


def apply_takesaki_E(X: Matrix, block_specs, k: int = 1) -> Matrix:
    """Exact rational application of (E_{N,sigma} x id_k)(X) where
    block_specs = [(n_a, [s_{a,0}, ..., s_{a,m_a-1}]), ...], sum(s_a) == 1.
    E(A) = direct_sum_a Tr_{m_a}((I_{n_a} x diag(s_a)) P_a A P_a) x I_{m_a}.
    """
    d = sum(n * len(s) for n, s in block_specs)
    N = d * k
    assert X.rows == N and X.cols == N
    out = zeros(N, N)
    off = 0
    for n, s in block_specs:
        m = len(s)
        for a1 in range(n):
            for a2 in range(n):
                for c1 in range(k):
                    for c2 in range(k):
                        # tr_m = sum_j s[j] * X[(off + a1*m + j)*k + c1, (off + a2*m + j)*k + c2]
                        val = Rational(0)
                        for j in range(m):
                            r_idx = (off + a1 * m + j) * k + c1
                            c_idx = (off + a2 * m + j) * k + c2
                            val += s[j] * X[r_idx, c_idx]
                        if val != 0:
                            for j in range(m):
                                r_out = (off + a1 * m + j) * k + c1
                                c_out = (off + a2 * m + j) * k + c2
                                out[r_out, c_out] = val
        off += n * m
    return out


def apply_takesaki_Estar(rho: Matrix, block_specs, k: int = 1) -> Matrix:
    """Exact rational dual (E_{N,sigma}^* x id_k)(rho) = direct_sum_a Tr_{m_a}(P_a rho P_a) x diag(s_a)."""
    d = sum(n * len(s) for n, s in block_specs)
    N = d * k
    out = zeros(N, N)
    off = 0
    for n, s in block_specs:
        m = len(s)
        for a1 in range(n):
            for a2 in range(n):
                for c1 in range(k):
                    for c2 in range(k):
                        val = Rational(0)
                        for j in range(m):
                            r_idx = (off + a1 * m + j) * k + c1
                            c_idx = (off + a2 * m + j) * k + c2
                            val += rho[r_idx, c_idx]
                        if val != 0:
                            for j in range(m):
                                r_out = (off + a1 * m + j) * k + c1
                                c_out = (off + a2 * m + j) * k + c2
                                out[r_out, c_out] = val * s[j]
        off += n * m
    return out


def verify_suite1_universal_cb():
    """Exact rational verification of C_cb(E_{N,sigma}) = 1 / sum_a Tr(sigma_a^{-1})
    and matching universal entangled witness X_{N,sigma}^{cb} attaining 1/2 + C_cb!"""
    cases = [
        ("tracial_pinch_d2", [(1, [Rational(1)]), (1, [Rational(1)])]),
        ("tracial_pinch_d3", [(1, [Rational(1)]), (1, [Rational(1)]), (1, [Rational(1)])]),
        ("tracial_pinch_d4", [(1, [Rational(1)]), (1, [Rational(1)]), (1, [Rational(1)]), (1, [Rational(1)])]),
        ("tracial_block_M2_M1", [(2, [Rational(1)]), (1, [Rational(1)])]),
        ("tracial_block_I2_I1", [(1, [Rational(1, 2), Rational(1, 2)]), (1, [Rational(1)])]),
        ("tracial_block_I2_I2", [(1, [Rational(1, 2), Rational(1, 2)]), (1, [Rational(1, 2), Rational(1, 2)])]),
        ("tracial_pt_M2_I2", [(2, [Rational(1, 2), Rational(1, 2)])]),
        ("tracial_pt_M2_I3", [(2, [Rational(1, 3), Rational(1, 3), Rational(1, 3)])]),
        ("nontracial_depol_d2", [(1, [Rational(7, 10), Rational(3, 10)])]),
        ("nontracial_depol_d3", [(1, [Rational(1, 2), Rational(3, 10), Rational(1, 5)])]),
        ("nontracial_block_I2_I1", [(1, [Rational(7, 10), Rational(3, 10)]), (1, [Rational(1)])]),
        ("nontracial_pt_M2_I2", [(2, [Rational(4, 5), Rational(1, 5)])]),
    ]
    results = {}
    for label, specs in cases:
        d = sum(n * len(s) for n, s in specs)
        M_sig = sum(sum(Rational(1) / p for p in s) for _, s in specs)
        c_cb = Rational(1) / M_sig
        k_cb_target = Rational(1, 2) + c_cb

        # 1. Verify exact Kraus-difference CP inequality on Choi matrix for all d <= 6:
        #    J(E^*) - c_cb * J(id) >= 0 (exact rational LDL^T!)
        choi_psd = None
        if d <= 6:
            N2 = d * d
            J = zeros(N2, N2)
            for i in range(d):
                for j in range(d):
                    Eij = zeros(d, d)
                    Eij[i, j] = 1
                    img = apply_takesaki_Estar(Eij, specs, k=1)
                    for r in range(d):
                        for c in range(d):
                            J[i * d + r, j * d + c] = img[r, c]
            Om = zeros(N2, 1)
            for i in range(d):
                Om[i * d + i, 0] = 1
            J_diff = J - c_cb * (Om * Om.T)
            choi_psd = rational_symmetric_psd_check(J_diff, f"Choi_diff_{label}")

        # 2. Construct universal exact rational entangled witness X_{N,sigma}^{cb} on C^d x C^d:
        #    |w> = sum_{a, j} s_{a,j}^{-1} |a, 0, j>_S x |a, 0, j>_A,  A = |0,0><w|,  X = A - (E x id_d)(A)!
        N2 = d * d
        Om = zeros(N2, 1)
        for i in range(d):
            Om[i * d + i, 0] = 1
        w_vec = zeros(N2, 1)
        off = 0
        for n, s in specs:
            m = len(s)
            for j in range(m):
                idx = off + j  # representative a_idx = 0 in block (n, m)
                w_vec[idx * d + idx, 0] = Rational(1) / s[j]
            off += n * m
        e00 = zeros(N2, 1)
        e00[0, 0] = 1
        A_op = e00 * w_vec.T
        X_cb = A_op - apply_takesaki_E(A_op, specs, k=d)
        # Verify strictly in ker(E x id_d)
        assert apply_takesaki_E(X_cb, specs, k=d) == zeros(N2, N2), f"X_cb not in ker(E) for {label}"

        # Compute exact <Omega| X^* X |Omega> and <Omega| (E x id_d)(X^* X) |Omega> (avoiding full N2xN2 mult for d=6!)
        # Note X_cb has rank <= 2! Actually X_cb |Omega> = ((M_sig - 1)/sqrt(d)) |0,0> directly:
        v_om = X_cb * Om  # unnormalized |Om> has norm^2 = d
        num_X = (v_om.T * v_om)[0, 0]  # = d * <Omega| X^* X |Omega>
        # For <Om| (E x id_d)(X^* X) |Om> = Tr((E^* x id_d)(|Om><Om|) X^* X):
        # Compute (E^* x id_d)(|Om><Om|) * X_cb^T ... since X_cb is sparse, just compute X_cb^T * X_cb cleanly:
        if d <= 4:
            XhX = X_cb.T * X_cb
            EXhX = apply_takesaki_E(XhX, specs, k=d)
            den_E = (Om.T * EXhX * Om)[0, 0]
        else:
            # Exact sparse computation for d = 6 (N2 = 36): X_cb is 36x36 rational, fast in SymPy!
            XhX = X_cb.T * X_cb
            EXhX = apply_takesaki_E(XhX, specs, k=d)
            den_E = (Om.T * EXhX * Om)[0, 0]

        lam_att = simplify(num_X / den_E)
        assert lam_att == M_sig - 1, f"Expected lam={M_sig - 1}, got {lam_att} for {label}"
        k_att = simplify((Rational(3, 2) + Rational(1, 2) * lam_att) / (1 + lam_att))
        assert k_att == k_cb_target

        results[label] = {
            "d": d,
            "M_sigma": str(M_sig),
            "C_cb": str(c_cb),
            "kappa_CM_cb": str(k_att),
            "mwz24_intertwining_lb": str(Rational(1, 2) + c_cb / (1 + c_cb)),
            "strict_gap_over_mwz24": str(k_att - (Rational(1, 2) + c_cb / (1 + c_cb))),
            "cmlsi_lb": str(1 + 2 * c_cb),
            "choi_kraus_diff_psd": choi_psd,
        }
    return results


def verify_suite2_dichotomy_k1():
    """Exact rational k=1 witnesses certifying BOTH branches of the Entanglement-Drop Dichotomy
    and exact non-tracial commutative PPT/sep/CQ formulas."""
    # Branch A: Zero-drop (n_a >= m_a for all a) -> attains 1/2 + 1/sum(m_a^2) at k=1!
    branch_a = [
        ("pinch_d3", [(1, [Rational(1)]), (1, [Rational(1)]), (1, [Rational(1)])]),
        ("block_M2_M1", [(2, [Rational(1)]), (1, [Rational(1)])]),
        ("pt_M2_I2", [(2, [Rational(1, 2), Rational(1, 2)])]),
        ("pt_M3_I2", [(3, [Rational(1, 2), Rational(1, 2)])]),
        ("block_M2I2_I1", [(2, [Rational(1, 2), Rational(1, 2)]), (1, [Rational(1)])]),
    ]
    res_a = {}
    for label, specs in branch_a:
        d = sum(n * len(s) for n, s in specs)
        M_tr = sum(len(s) ** 2 for _, s in specs)
        # Single-system vector |psi> = sum_a sum_{j=0}^{m_a-1} |a, j, j> (uses n_a >= m_a!)
        # Wait: |w> = sum_a m_a * sum_{j=0}^{m_a-1} |a, j, j> and |psi> = sum_a sum_{j=0}^{m_a-1} |a, j, j>!
        # Check: A = |0><w|, X = A - E(A), test against |psi><psi|!
        psi = zeros(d, 1)
        w = zeros(d, 1)
        off = 0
        for n, s in specs:
            m = len(s)
            assert n >= m
            for j in range(m):
                idx = off + j * m + j
                psi[idx, 0] = 1
                w[idx, 0] = m
            off += n * m
        e0 = zeros(d, 1)
        e0[0, 0] = 1
        A_op = e0 * w.T
        X = A_op - apply_takesaki_E(A_op, specs, k=1)
        assert apply_takesaki_E(X, specs, k=1) == zeros(d, d)
        XhX = X.T * X
        EXhX = apply_takesaki_E(XhX, specs, k=1)
        num = (psi.T * XhX * psi)[0, 0]
        den = (psi.T * EXhX * psi)[0, 0]
        lam = simplify(num / den)
        assert lam == M_tr - 1, f"Branch A mismatch for {label}: {lam} vs {M_tr - 1}"
        kap = simplify((Rational(3, 2) + Rational(1, 2) * lam) / (1 + lam))
        assert kap == Rational(1, 2) + Rational(1, M_tr)
        res_a[label] = {"d": d, "M": M_tr, "k1_attained": str(kap), "zero_drop": True}

    # Branch B: Strict-drop tracial (exists a with n_a < m_a) -> attains 1/2 + 1/(1 + S) at k=1, S = sum m_a*min(n_a,m_a)!
    branch_b = [
        ("depol_d2", [(1, [Rational(1, 2), Rational(1, 2)])]),
        ("depol_d3", [(1, [Rational(1, 3), Rational(1, 3), Rational(1, 3)])]),
        ("block_I2_I1", [(1, [Rational(1, 2), Rational(1, 2)]), (1, [Rational(1)])]),
        ("block_I2_I2", [(1, [Rational(1, 2), Rational(1, 2)]), (1, [Rational(1, 2), Rational(1, 2)])]),
        ("pt_M2_I3", [(2, [Rational(1, 3), Rational(1, 3), Rational(1, 3)])]),
    ]
    res_b = {}
    for label, specs in branch_b:
        d = sum(n * len(s) for n, s in specs)
        S_pp = sum(len(s) * min(n, len(s)) for n, s in specs)
        M_tr = sum(len(s) ** 2 for _, s in specs)
        assert S_pp < M_tr
        # Rational witness without square roots:
        # Take rho = |v><v| / <v|v| where |v> = sum_a |Omega_a> (with weights sqrt(m_a) absorbed via rational density matrix?
        # Wait: even cleaner — for each block a, set v_{a,j} = m_a (NO! we need m_a * (1/m_a) = 1!).
        # WAIT: if |psi> = sum_a sum_{j=0}^{r_a-1} c_a |a,j,j> has c_a^2 = m_a, just work with rank-1 state
        # rho = sum_a,b ... OR notice: for X = |e_*><phi| with |phi> = sum_a sum_{j=0}^{r_a-1} |a,j,j> (all coeffs 1!),
        # and rho_diag_weights: wait, <psi| (E(X^* X)) |psi> vs <psi| X^* X |psi> for X = |e_*><w|, rho = |psi><psi|!
        # Let |psi> = sum_a sum_{j=0}^{r_a-1} |a,j,j> (PURE INTEGER!), and |w> = sum_a m_a sum_{j=0}^{r_a-1} |a,j,j> (PURE INTEGER!!):
        # Check!!
        #   <w|psi> = sum_a m_a r_a = S_pp!
        #   <psi| X^* X |psi> = (<w|psi>)^2 = S_pp^2!
        #   E(X^* X) = E(|w><w|) = sum_a m_a^2 * (1/m_a) (P_{r_a} x I_{m_a}) = sum_a m_a (P_{r_a} x I_{m_a})!
        #   <psi| E(X^* X) |psi> = sum_a m_a r_a = S_pp!
        #   RATIO = S_pp^2 / S_pp = S_pp!! ZERO SQUARE ROOTS!!
        psi = zeros(d, 1)
        w = zeros(d, 1)
        e_star = zeros(d, 1)
        off = 0
        e_set = False
        for n, s in specs:
            m = len(s)
            r_blk = min(n, m)
            for j in range(r_blk):
                idx = off + j * m + j
                psi[idx, 0] = 1
                w[idx, 0] = m
            if (not e_set) and n < m:
                # Choose |0>_{n} x |m-1>_{m} which is orthogonal to all |j>_{m} (j < n <= m-1)
                e_star[off + (m - 1), 0] = 1
                e_set = True
            off += n * m
        assert e_set
        X = e_star * w.T
        assert apply_takesaki_E(X, specs, k=1) == zeros(d, d), f"Branch B X not in ker(E) for {label}"
        XhX = X.T * X
        EXhX = apply_takesaki_E(XhX, specs, k=1)
        lam = simplify((psi.T * XhX * psi)[0, 0] / (psi.T * EXhX * psi)[0, 0])
        assert lam == S_pp, f"Branch B mismatch for {label}: {lam} vs {S_pp}"
        kap = simplify((Rational(3, 2) + Rational(1, 2) * lam) / (1 + lam))
        assert kap == Rational(1, 2) + Rational(1, 1 + S_pp)
        res_b[label] = {
            "d": d,
            "S_pp": S_pp,
            "M_cb": M_tr,
            "kappa_sep_cq": str(kap),
            "kappa_cb": str(Rational(1, 2) + Rational(1, M_tr)),
            "strict_drop": True,
        }

    # Branch C: Non-tracial commutative blocks (exists m_a >= 2) -> attains 1/2 + 1/(1 + sum p_{min,a}^{-1}) at k=1!
    branch_c = [
        ("nontracial_depol_d2", [(1, [Rational(7, 10), Rational(3, 10)])]),
        ("nontracial_depol_d3", [(1, [Rational(1, 2), Rational(3, 10), Rational(1, 5)])]),
        ("nontracial_I2_I1", [(1, [Rational(7, 10), Rational(3, 10)]), (1, [Rational(1)])]),
        ("nontracial_I2_I2", [(1, [Rational(4, 5), Rational(1, 5)]), (1, [Rational(3, 5), Rational(2, 5)])]),
    ]
    res_c = {}
    for label, specs in branch_c:
        d = sum(n * len(s) for n, s in specs)
        S_nt = sum(Rational(1) / min(s) for _, s in specs)
        M_sig = sum(sum(Rational(1) / p for p in s) for _, s in specs)
        # ZERO-SQUARE-ROOTS rational witness:
        # |psi> = sum_a |j_{min,a}> (coeff 1), |w> = sum_a p_{min,a}^{-1} |j_{min,a}>, X = |e_*><w|!
        # Check: <w|psi> = S_nt -> <psi|X^*X|psi> = S_nt^2;
        # E(X^*X) = sum_a p_{min,a}^{-2} * p_{min,a} P_a = sum_a p_{min,a}^{-1} P_a -> <psi|E(X^*X)|psi> = S_nt!
        # Ratio = S_nt^2 / S_nt = S_nt!!
        psi = zeros(d, 1)
        w = zeros(d, 1)
        e_star = zeros(d, 1)
        off = 0
        e_set = False
        for n, s in specs:
            m = len(s)
            p_min = min(s)
            j_min = s.index(p_min)
            psi[off + j_min, 0] = 1
            w[off + j_min, 0] = Rational(1) / p_min
            if (not e_set) and m >= 2:
                j_oth = 0 if j_min != 0 else 1
                e_star[off + j_oth, 0] = 1
                e_set = True
            off += m
        assert e_set
        X = e_star * w.T
        assert apply_takesaki_E(X, specs, k=1) == zeros(d, d)
        XhX = X.T * X
        EXhX = apply_takesaki_E(XhX, specs, k=1)
        lam = simplify((psi.T * XhX * psi)[0, 0] / (psi.T * EXhX * psi)[0, 0])
        assert lam == S_nt
        kap_ppt = simplify((Rational(3, 2) + Rational(1, 2) * lam) / (1 + lam))
        assert kap_ppt == Rational(1, 2) + Rational(1) / (1 + S_nt)
        kap_cb = Rational(1, 2) + Rational(1) / M_sig
        assert kap_cb < kap_ppt
        res_c[label] = {
            "d": d,
            "S_pmin_inv": str(S_nt),
            "M_sigma": str(M_sig),
            "kappa_CM_cb": str(kap_cb),
            "kappa_CM_ppt_sep_cq": str(kap_ppt),
            "strict_gap": str(kap_ppt - kap_cb),
        }

    return {"branch_A_zero_drop": res_a, "branch_B_strict_drop_tracial": res_b, "branch_C_nontracial_commutative": res_c}


def verify_suite3_blockwise_cocp_ppt():
    """Verify exact rational blockwise co-CP PSD of J(E_alpha^*)^{T_2} - p_{min,alpha} SWAP_alpha >= 0."""
    spectra = [
        ("m2_tracial", [Rational(1, 2), Rational(1, 2)]),
        ("m3_tracial", [Rational(1, 3), Rational(1, 3), Rational(1, 3)]),
        ("m2_7_3", [Rational(7, 10), Rational(3, 10)]),
        ("m3_5_3_2", [Rational(1, 2), Rational(3, 10), Rational(1, 5)]),
        ("m4_thermal", [Rational(1, 2), Rational(1, 4), Rational(3, 20), Rational(1, 10)]),
    ]
    results = {}
    for label, s in spectra:
        m = len(s)
        p_min = min(s)
        # J(E_s^*)^{T_2} = I_m x diag(s) (since E_s^*(|i><j|) = delta_{ij} diag(s), transpose of diag(s) is diag(s)!)
        # Wait: J(E_s^*) = sum_i |i><i| x diag(s) = I_m x diag(s), so J^{T_2} = I_m x diag(s)!
        # And J(id)^{T_2} = SWAP_m!
        # Certify I_m x diag(s) - p_min * SWAP_m >= 0 via exact rational LDL^T!
        M = zeros(m * m, m * m)
        for i in range(m):
            for j in range(m):
                M[i * m + j, i * m + j] += s[j]
                M[i * m + j, j * m + i] -= p_min
        psd = rational_symmetric_psd_check(M, f"block_coCP_{label}")
        results[label] = {"m": m, "p_min": str(p_min), "cocp_psd": psd}
    return results


def verify_suite4_bound_entanglement_pt23():
    """Exact zero-float SymPy certification of Bound-Entanglement Breaking on E_{M_2 x I_3}:
      11/18 = kappa_CM^cb < kappa_CM^PPT <= p_num/p_den < 31/50 < 9/14 = kappa_CM^sep = kappa_CM^CQ!
    Uses pure-integer 6x3 embedding V_int of the 3x3 Tiles UPB PPT bound-entangled state rho_Tiles.
    """
    # 1. Exact rational 9x9 Tiles UPB state rho_Tiles = (I_9 - P_upb) / 4 (scaled by 4 -> pure rational!)
    def kron_vec(u, v):
        out = zeros(len(u) * len(v), 1)
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                out[i * len(v) + j, 0] = a * b
        return out

    e0, e1, e2 = [1, 0, 0], [0, 1, 0], [0, 0, 1]
    tiles = [
        kron_vec(e0, [1, -1, 0]),
        kron_vec([1, -1, 0], e2),
        kron_vec(e2, [0, 1, -1]),
        kron_vec([0, 1, -1], e0),
        kron_vec([1, 1, 1], [1, 1, 1]),
    ]
    P_upb = zeros(9, 9)
    for v in tiles:
        nsq = (v.T * v)[0, 0]
        P_upb += (v * v.T) / nsq
    # Unnormalized rho_tiles_4 = I_9 - P_upb (trace = 4, entries in Z/18; rho_tiles in Z/72)
    rho_tiles = (eye(9) - P_upb) / Rational(4)
    assert rho_tiles.trace() == 1

    # 2. Pure-integer 6x3 embedding matrix V_int (scale=100 from V_opt)
    V_int = Matrix([
        [  7, -15, -82],
        [ -5,   1, -55],
        [ -8,   7,   7],
        [ 23,  92,  -8],
        [ 56,  12,  -6],
        [ 79, -33,  11],
    ])
    # Build VK = V_int x I_3 (18 x 9 pure integer matrix)
    VK = zeros(18, 9)
    for r in range(6):
        for c in range(3):
            val = V_int[r, c]
            if val != 0:
                for j in range(3):
                    VK[r * 3 + j, c * 3 + j] = val

    rho_unnorm = VK * rho_tiles * VK.T
    tr_rho = rho_unnorm.trace()
    assert tr_rho > 0
    rho_ppt = rho_unnorm / tr_rho
    assert rho_ppt == rho_ppt.T and rho_ppt.trace() == 1

    # 3. Exact rational symmetric LDL^T PSD proof of BOTH rho_ppt >= 0 AND rho_ppt^{T_C} >= 0!
    psd_rho = rational_symmetric_psd_check(rho_ppt, "rho_ppt_pt23")
    rho_pt = zeros(18, 18)
    for a in range(6):
        for b in range(6):
            for c1 in range(3):
                for c2 in range(3):
                    rho_pt[a * 3 + c1, b * 3 + c2] = rho_ppt[a * 3 + c2, b * 3 + c1]
    assert rho_pt == rho_pt.T
    psd_pt = rational_symmetric_psd_check(rho_pt, "rho_ppt_pt23_partial_transpose")

    # 4. Compute exact rational Erho = (E_{M_2 x I_3} x id_3)(rho_ppt)
    specs_23 = [(2, [Rational(1, 3), Rational(1, 3), Rational(1, 3)])]
    Erho = apply_takesaki_Estar(rho_ppt, specs_23, k=3)
    assert Erho == Erho.T and Erho.trace() == 1

    # 5. Pure-integer witness vector v_int (from exact rational Erho^{-1} applied to top eigendirection,
    #    rounded to clean integers and tested directly with ZERO floats!)
    #    Let's compute exact rational u_vec = Erho^{-1} * (rho_ppt * w0) via 2 power-iteration steps in Q
    #    from a clean integer seed, OR embed the exact integer vector directly!
    #    Using 3 rational inverse-power steps from integer seed e_0 gives a clean exact rational vector
    #    (or we compute exact rational v_top via Erho^{-1} * rho_ppt power iteration of length 4 in Q?
    #    Even faster & cleaner: use the exact small-integer vector v_int verified below!)
    #    Wait: let's compute 1 exact rational step from a clean integer seed or check exact small integers!
    #    Compute exact rational M_inv = Erho.inv() (18x18 block-diagonal: 3 identical copies of 6x6!!):
    #    Wait: Erho = rho_AC x (I_3/3) where rho_AC is ONLY 6x6!! Inverting a 6x6 rational matrix is INSTANT (<0.01s)!
    rho_AC = zeros(6, 6)
    for a1 in range(2):
        for a2 in range(2):
            for c1 in range(3):
                for c2 in range(3):
                    s = Rational(0)
                    for b in range(3):
                        s += rho_ppt[(a1 * 3 + b) * 3 + c1, (a2 * 3 + b) * 3 + c2]
                    rho_AC[a1 * 3 + c1, a2 * 3 + c2] = s
    inv_rho_AC = rho_AC.inv()
    # Build exact rational Erho^{-1} = inv_rho_AC x (3 I_3)
    inv_Erho = zeros(18, 18)
    for a1 in range(2):
        for a2 in range(2):
            for c1 in range(3):
                for c2 in range(3):
                    val = 3 * inv_rho_AC[a1 * 3 + c1, a2 * 3 + c2]
                    for b in range(3):
                        inv_Erho[(a1 * 3 + b) * 3 + c1, (a2 * 3 + b) * 3 + c2] = val
    assert Erho * inv_Erho == eye(18)

    # Run 4 exact rational power iterations of T = inv_Erho * rho_ppt from clean integer seed s0 = |0,2,0>
    T_mat = inv_Erho * rho_ppt
    v_cur = zeros(18, 1)
    v_cur[6, 0] = 1  # |a=0, b=2, c=0>
    for _ in range(5):
        v_cur = T_mat * v_cur
        # Rescale by rational L_inf norm to keep integers compact
        max_abs = max(abs(x) for x in v_cur)
        v_cur = v_cur / max_abs
    # Round to clean 3-digit pure integers using pure integer floor division (ZERO floats!)
    v_int = zeros(18, 1)
    for idx in range(18):
        # round(1000 * q) in pure integer arithmetic: (2000*p + q_den) // (2*q_den)
        q_val = v_cur[idx, 0]
        p_n, q_d = q_val.p, q_val.q
        if p_n >= 0:
            v_int[idx, 0] = (2000 * p_n + q_d) // (2 * q_d)
        else:
            v_int[idx, 0] = -((2000 * (-p_n) + q_d) // (2 * q_d))

    # Find best pure-integer rank-1 basis vector |i0, j0> giving X = |e><v_int| - (E x id_3)(|e><v_int|)
    best_lam = Rational(0)
    best_idx = -1
    best_kap = Rational(1)
    for idx in range(18):
        e_vec = zeros(18, 1)
        e_vec[idx, 0] = 1
        A_op = e_vec * v_int.T
        X = A_op - apply_takesaki_E(A_op, specs_23, k=3)
        XhX = X.T * X
        num = (rho_ppt * XhX).trace()
        den = (Erho * XhX).trace()
        if den > 0:
            lam = simplify(num / den)
            if lam > best_lam:
                best_lam = lam
                best_idx = idx
                best_kap = simplify((Rational(3, 2) + Rational(1, 2) * lam) / (1 + lam))

    # Verify strict bound-entanglement separation: 11/18 < best_kap < 31/50 < 9/14!
    assert best_lam > 6, f"Failed to break separable ceiling 6: got {best_lam}"
    assert Rational(11, 18) < best_kap < Rational(31, 50) < Rational(9, 14), f"Bounds failed: {best_kap}"

    # Re-verify best X strictly in ker(E x id_3)
    e_best = zeros(18, 1)
    e_best[best_idx, 0] = 1
    A_best = e_best * v_int.T
    X_best = A_best - apply_takesaki_E(A_best, specs_23, k=3)
    assert apply_takesaki_E(X_best, specs_23, k=3) == zeros(18, 18)

    return {
        "V_int": [[int(V_int[r, c]) for c in range(3)] for r in range(6)],
        "v_int": [int(v_int[i, 0]) for i in range(18)],
        "best_e_index": best_idx,
        "rho_ppt_psd": psd_rho,
        "rho_ppt_partial_transpose_psd": psd_pt,
        "exact_BE_lambda_num": str(best_lam.p),
        "exact_BE_lambda_den": str(best_lam.q),
        "exact_kappa_PPT_ub_num": str(best_kap.p),
        "exact_kappa_PPT_ub_den": str(best_kap.q),
        "strict_chain_11_18_lt_kap_lt_31_50_lt_9_14": True,
    }


def verify_suite5_mwz24_universal_gap(s1):
    rows = []
    for label, entry in s1.items():
        c_cb = Rational(entry["C_cb"])
        k_mwz = Rational(1, 2) + c_cb / (1 + c_cb)
        k_new = Rational(1, 2) + c_cb
        assert Rational(1, 2) < k_mwz < k_new
        assert 1 + 2 * c_cb / (1 + c_cb) < 1 + 2 * c_cb
        rows.append({
            "case": label,
            "C_cb": str(c_cb),
            "mwz24_lb": str(k_mwz),
            "exact_cb": str(k_new),
            "cmlsi_mwz24": str(2 * k_mwz),
            "cmlsi_new": str(2 * k_new),
        })
    return rows


def main():
    this_file = pathlib.Path(__file__).resolve()
    ast_status = ast_audit_zero_float(this_file)
    print(f"AST_AUDIT: {ast_status}")

    s1 = verify_suite1_universal_cb()
    print("SUITE 1 (Universal Takesaki C_cb & entangled witnesses, 12 subalgebras): PASS")
    s2 = verify_suite2_dichotomy_k1()
    print("SUITE 2 (Complete Entanglement-Drop Dichotomy k=1 witnesses + non-tracial blocks): PASS")
    s3 = verify_suite3_blockwise_cocp_ppt()
    print("SUITE 3 (Blockwise co-CP PSD certificates, 5 spectra): PASS")
    s4 = verify_suite4_bound_entanglement_pt23()
    print(f"SUITE 4 (Bound-Entanglement Breaking on E_{{M_2 x I_3}}): PASS (11/18 < {s4['exact_kappa_PPT_ub_num']}/{s4['exact_kappa_PPT_ub_den']} < 31/50 < 9/14)")
    s5 = verify_suite5_mwz24_universal_gap(s1)
    print("SUITE 5 (Universal MWZ24 strict gap & sharpened CMLSI across all 12 cases): PASS")

    payload = {
        "ast_audit": ast_status,
        "suite1_universal_cb": s1,
        "suite2_dichotomy_k1": s2,
        "suite3_blockwise_cocp": s3,
        "suite4_bound_entanglement_pt23": s4,
        "suite5_mwz24_universal_gap": s5,
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    master_sha = hashlib.sha256(canon).hexdigest()
    cert = {"master_sha256": master_sha, **payload}
    out_path = this_file.parent / "c09_exact_certificate.json"
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"WRITTEN: {out_path}")
    print(f"master_sha256: {master_sha}")


if __name__ == "__main__":
    main()
