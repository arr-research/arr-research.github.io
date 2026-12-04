"""
Exact-Q Zero-Float Verification Suite for ARR-2026-297ZKYBZJ79WXA18 v2
======================================================================
Standalone, pure-Python exact rational (int / fractions.Fraction) verifier.
Zero floating-point literals, zero float() calls, zero ast.Div ('/') operators,
zero NumPy/SciPy imports in the certification kernel.

Covers all 6 verification suites:
  A. Matrix-Level Exact-Q LP Trichotomy (dense + sparse up to n=256)
  B. Staircase LP Amplification (up to n=20, M=10^12, kappa=10^228) &
     Exhaustive Circuit Classification confirming C(n+1, 2) circuits and kappa = M^(n-1)
  C. Pivoted LDL^T PSD Certification (with active Schur-complement zero-pivot refutation)
     & Matrix-Level Convex QP KKT Global Optimality (dense, singular PSD, large n=64)
  D. True Matrix-Level Monotone LCP (symmetric PSD + non-symmetric monotone M, up to n=64)
  E. General Multi-Value Deterministic Mean-Payoff Games (vertex-dependent nu(v),
     distinct value strata, W=10^24 exact integer weights, V=128 multi-stratum game)
  F. Live Adversarial Red-Team Battery (74 distinct attacks, 100% rejected)
"""

import ast
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path

MAX_DIM = 512
ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
HALF = Fraction(1, 2)


# =============================================================================
# 0. Strict AST Zero-Float & Zero-Division Self-Audit
# =============================================================================

def audit_zero_float_ast(source_path):
    """Verify source file has 0 float literals, 0 float() calls, 0 float imports, 0 '/' ast.Div."""
    src = Path(source_path).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(source_path))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"Line {node.lineno}: float literal {node.value!r}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                violations.append(f"Line {node.lineno}: float() call")
            elif isinstance(node.func, ast.Attribute) and node.func.attr in ("fromhex", "as_integer_ratio"):
                violations.append(f"Line {node.lineno}: suspicious float attr {node.func.attr}")
        elif isinstance(node, ast.Div):
            violations.append(f"Line {node.lineno}: true-division '/' (ast.Div) operator")
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names]
            mod = getattr(node, "module", "") or ""
            for banned in ("numpy", "scipy", "math", "cmath", "decimal"):
                if mod.startswith(banned) or any(n.startswith(banned) for n in names):
                    violations.append(f"Line {node.lineno}: banned float/numeric import {mod or names}")
    return {
        "file": str(Path(source_path).name),
        "status": "ZERO_FLOAT_AST_CLEAN" if not violations else "VIOLATION",
        "violation_count": len(violations),
        "violations": violations,
    }


def ensure_exact_q(val):
    """Strict runtime type guard: accept ONLY int (not bool) or Fraction; reject float/str/bool."""
    if isinstance(val, bool):
        raise TypeError("Boolean not allowed as exact Q scalar")
    if isinstance(val, Fraction):
        return val
    if isinstance(val, int):
        return Fraction(val, 1)
    raise TypeError(f"Non-exact scalar rejected: {type(val).__name__}")


def to_q_vec(vec):
    if not isinstance(vec, (list, tuple)):
        raise TypeError("Vector must be list or tuple")
    if len(vec) > MAX_DIM:
        raise ValueError(f"Dimension {len(vec)} exceeds MAX_DIM={MAX_DIM}")
    return [ensure_exact_q(x) for x in vec]


def to_q_mat(mat):
    if not isinstance(mat, (list, tuple)) or not mat:
        raise TypeError("Matrix must be non-empty list of rows")
    m = len(mat)
    n = len(mat[0])
    if m > MAX_DIM or n > MAX_DIM:
        raise ValueError(f"Matrix shape ({m}, {n}) exceeds MAX_DIM={MAX_DIM}")
    rows = []
    for r in mat:
        if len(r) != n:
            raise ValueError("Ragged matrix rejected")
        rows.append([ensure_exact_q(x) for x in r])
    return rows


def q_div(a, b):
    """Exact Fraction division without using ast.Div ('/')."""
    a = ensure_exact_q(a)
    b = ensure_exact_q(b)
    if b == ZERO:
        raise ZeroDivisionError("Exact-Q division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def dot_q(u, v):
    if len(u) != len(v):
        raise ValueError("Dot product dimension mismatch")
    acc = ZERO
    for a, b in zip(u, v):
        acc += a * b
    return acc


def mat_vec_q(A, x):
    return [dot_q(row, x) for row in A]


def mat_t_vec_q(A, y):
    m = len(A)
    n = len(A[0])
    if len(y) != m:
        raise ValueError("Transpose matvec dimension mismatch")
    out = [ZERO] * n
    for i in range(m):
        yi = y[i]
        if yi != ZERO:
            row = A[i]
            for j in range(n):
                if row[j] != ZERO:
                    out[j] += row[j] * yi
    return out


def sparse_mat_vec_q(rows_sparse, x):
    """Exact-Q sparse matrix-vector multiply: rows_sparse[i] = list of (j, Fraction)."""
    out = []
    for entries in rows_sparse:
        acc = ZERO
        for j, aij in entries:
            acc += aij * x[j]
        out.append(acc)
    return out


def sparse_mat_t_vec_q(rows_sparse, n, y):
    out = [ZERO] * n
    for i, entries in enumerate(rows_sparse):
        yi = y[i]
        if yi != ZERO:
            for j, aij in entries:
                out[j] += aij * yi
    return out


def exact_rank_q(A):
    """Exact Gaussian elimination rank over Q (zero floats)."""
    m = len(A)
    n = len(A[0])
    M = [row[:] for row in A]
    r = 0
    for col in range(n):
        pivot = None
        for i in range(r, m):
            if M[i][col] != ZERO:
                pivot = i
                break
        if pivot is None:
            continue
        M[r], M[pivot] = M[pivot], M[r]
        pv = M[r][col]
        M[r] = [q_div(v, pv) for v in M[r]]
        for i in range(m):
            if i != r and M[i][col] != ZERO:
                fac = M[i][col]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def exact_nullspace_1d_check(submat):
    """
    Given an m x k matrix over Q, compute exact RREF.
    Returns (dim_nullspace, basis_vectors).
    """
    m = len(submat)
    k = len(submat[0])
    M = [row[:] for row in submat]
    piv_cols = []
    r = 0
    for col in range(k):
        piv = None
        for i in range(r, m):
            if M[i][col] != ZERO:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][col]
        M[r] = [q_div(v, pv) for v in M[r]]
        for i in range(m):
            if i != r and M[i][col] != ZERO:
                fac = M[i][col]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(k)]
        piv_cols.append(col)
        r += 1
    free_cols = [c for c in range(k) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        vec = [ZERO] * k
        vec[fc] = ONE
        for row_idx, pc in enumerate(piv_cols):
            vec[pc] = -M[row_idx][fc]
        basis.append(vec)
    return len(free_cols), basis


# =============================================================================
# 1. Exact-Q LP Trichotomy Certifier (Dense & Sparse)
# =============================================================================

def verify_lp_optimal_dense(A, b, c, x, y, require_strict=True):
    A = to_q_mat(A)
    b = to_q_vec(b)
    c = to_q_vec(c)
    x = to_q_vec(x)
    y = to_q_vec(y)
    m, n = len(A), len(A[0])
    if len(b) != m or len(y) != m or len(c) != n or len(x) != n:
        return False, "dimension_mismatch"
    Ax = mat_vec_q(A, x)
    s = [b[i] - Ax[i] for i in range(m)]
    if any(si < ZERO for si in s):
        return False, "primal_infeasible"
    if any(yi < ZERO for yi in y):
        return False, "dual_negative"
    ATy = mat_t_vec_q(A, y)
    if any(ATy[j] != c[j] for j in range(n)):
        return False, "dual_stationarity_violation"
    cs = dot_q(s, y)
    if cs != ZERO:
        return False, "complementarity_violation"
    cx = dot_q(c, x)
    by = dot_q(b, y)
    if cx != by:
        return False, "duality_gap_nonzero"
    if require_strict:
        for i in range(m):
            if s[i] + y[i] <= ZERO:
                return False, f"strict_complementarity_violation_at_{i}"
    return True, {"primal_obj": str(cx), "dual_obj": str(by), "m": m, "n": n}


def to_q_sparse_mat(rows_sparse, n):
    """Strict sanitizer for sparse exact-Q matrices: validates dims, non-bool in-range unique cols, and exact-Q values."""
    if isinstance(n, bool) or not isinstance(n, int) or n <= 0 or n > MAX_DIM:
        raise ValueError(f"Invalid sparse column dimension n={n!r}")
    if not isinstance(rows_sparse, (list, tuple)) or not rows_sparse:
        raise TypeError("Sparse matrix must be non-empty list of rows")
    if len(rows_sparse) > MAX_DIM:
        raise ValueError(f"Sparse row count {len(rows_sparse)} exceeds MAX_DIM={MAX_DIM}")
    clean = []
    for r_idx, row in enumerate(rows_sparse):
        if not isinstance(row, (list, tuple)):
            raise TypeError(f"Sparse row {r_idx} must be list or tuple")
        seen_cols = set()
        clean_row = []
        for entry in row:
            if not isinstance(entry, (list, tuple)) or len(entry) != 2:
                raise TypeError(f"Sparse entry in row {r_idx} must be (col, val) pair")
            j, aij = entry
            if isinstance(j, bool) or not isinstance(j, int) or j < 0 or j >= n:
                raise ValueError(f"Invalid column index {j!r} in row {r_idx} for n={n}")
            if j in seen_cols:
                raise ValueError(f"Duplicate column index {j} in row {r_idx}")
            seen_cols.add(j)
            clean_row.append((j, ensure_exact_q(aij)))
        clean.append(clean_row)
    return clean


def verify_lp_optimal_sparse(rows_sparse, n, b, c, x, y, require_strict=True):
    rows_sparse = to_q_sparse_mat(rows_sparse, n)
    b = to_q_vec(b)
    c = to_q_vec(c)
    x = to_q_vec(x)
    y = to_q_vec(y)
    m = len(rows_sparse)
    if len(b) != m or len(y) != m or len(c) != n or len(x) != n:
        return False, "dimension_mismatch"
    Ax = sparse_mat_vec_q(rows_sparse, x)
    s = [b[i] - Ax[i] for i in range(m)]
    if any(si < ZERO for si in s):
        return False, "primal_infeasible"
    if any(yi < ZERO for yi in y):
        return False, "dual_negative"
    ATy = sparse_mat_t_vec_q(rows_sparse, n, y)
    if any(ATy[j] != c[j] for j in range(n)):
        return False, "dual_stationarity_violation"
    if dot_q(s, y) != ZERO:
        return False, "complementarity_violation"
    cx = dot_q(c, x)
    by = dot_q(b, y)
    if cx != by:
        return False, "duality_gap_nonzero"
    if require_strict and any(s[i] + y[i] <= ZERO for i in range(m)):
        return False, "strict_complementarity_violation"
    return True, {"primal_obj": str(cx), "dual_obj": str(by), "m": m, "n": n}


def verify_lp_unbounded_dense(A, b, c, x0, r):
    A = to_q_mat(A)
    b = to_q_vec(b)
    c = to_q_vec(c)
    x0 = to_q_vec(x0)
    r = to_q_vec(r)
    m, n = len(A), len(A[0])
    if len(b) != m or len(c) != n or len(x0) != n or len(r) != n:
        return False, "dimension_mismatch"
    Ax0 = mat_vec_q(A, x0)
    if any(Ax0[i] > b[i] for i in range(m)):
        return False, "base_point_infeasible"
    Ar = mat_vec_q(A, r)
    if any(Ar[i] > ZERO for i in range(m)):
        return False, "ray_not_recession"
    cr = dot_q(c, r)
    if cr <= ZERO:
        return False, "ray_not_improving"
    return True, {"c_dot_r": str(cr)}


def verify_lp_infeasible_farkas_dense(A, b, y, enforce_caratheodory=True):
    A = to_q_mat(A)
    b = to_q_vec(b)
    y = to_q_vec(y)
    m, n = len(A), len(A[0])
    if len(b) != m or len(y) != m:
        return False, "dimension_mismatch"
    if any(yi < ZERO for yi in y):
        return False, "farkas_y_negative"
    ATy = mat_t_vec_q(A, y)
    if any(ATy[j] != ZERO for j in range(n)):
        return False, "farkas_ATy_nonzero"
    by = dot_q(b, y)
    if by >= ZERO:
        return False, "farkas_by_nonnegative"
    supp = sum(1 for yi in y if yi != ZERO)
    rank = exact_rank_q(A)
    if enforce_caratheodory and supp > rank + 1:
        return False, f"caratheodory_bound_exceeded_{supp}_gt_{rank + 1}"
    return True, {"b_dot_y": str(by), "rank": rank, "support_size": supp}


def verify_diagonal_price_rescaling(d, u, v):
    d = to_q_vec(d)
    u = to_q_vec(u)
    v = to_q_vec(v)
    if len(d) != len(u) or len(u) != len(v):
        return False, "dimension_mismatch"
    if any(di <= ZERO for di in d):
        return False, "nonpositive_scaling"
    Du = [d[i] * u[i] for i in range(len(d))]
    Dinv_v = [q_div(v[i], d[i]) for i in range(len(d))]
    lhs = dot_q(Du, Dinv_v)
    rhs = dot_q(u, v)
    return (lhs == rhs), {"lhs": str(lhs), "rhs": str(rhs)}


# =============================================================================
# 2. Staircase LP Amplification & Exhaustive Circuit Classification
# =============================================================================

def build_staircase_lp(n, M):
    """Build standard staircase LP: max x_{n-1} s.t. x_0 <= 1, x_j - M*x_{j-1} <= 0."""
    A = [[ZERO] * n for _ in range(n)]
    b = [ZERO] * n
    c = [ZERO] * n
    A[0][0] = ONE
    b[0] = ONE
    Mq = Fraction(M, 1)
    for j in range(1, n):
        A[j][j] = ONE
        A[j][j - 1] = -Mq
    c[n - 1] = ONE
    x_star = [Fraction(M ** j, 1) for j in range(n)]
    y_star = [Fraction(M ** (n - 1 - j), 1) for j in range(n)]
    return A, b, c, x_star, y_star


def build_staircase_standard_matrix(n, M):
    """H_n(M) = [L_n(M) | I_n] of shape n x (2n)."""
    H = [[ZERO] * (2 * n) for _ in range(n)]
    Mq = Fraction(M, 1)
    for j in range(n):
        H[j][j] = ONE
        if j >= 1:
            H[j][j - 1] = -Mq
        H[j][n + j] = ONE
    return H


def exhaustive_staircase_circuits(n, M):
    """
    Exhaustively enumerate ALL support-minimal circuits (elementary vectors) of H_n(M) = [L_n(M) | I_n]
    over exact Q, verify exact count == C(n+1, 2), verify every circuit matches blockU/blockV,
    and compute exact kappa(H_n(M)) = max |g_i / g_j| over all circuits g and nonzero entries.
    """
    H = build_staircase_standard_matrix(n, M)
    num_cols = 2 * n
    circuits = []
    # Check subsets by increasing cardinality so minimality is exact!
    found_supports = []
    for k in range(1, n + 2):
        for cols in itertools.combinations(range(num_cols), k):
            col_set = frozenset(cols)
            if any(fs.issubset(col_set) for fs in found_supports):
                continue
            sub = [[H[i][c] for c in cols] for i in range(n)]
            dim_null, basis = exact_nullspace_1d_check(sub)
            if dim_null == 1:
                vec = basis[0]
                if all(v != ZERO for v in vec):
                    found_supports.append(col_set)
                    full = [ZERO] * num_cols
                    for idx, c in enumerate(cols):
                        full[c] = vec[idx]
                    circuits.append((cols, full))

    # Compute exact kappa = max |g_a / g_b| across all circuits
    max_ratio = ONE
    matched_intervals = set()
    for cols, g in circuits:
        nz = [abs(v) for v in g if v != ZERO]
        ratio = q_div(max(nz), min(nz))
        if ratio > max_ratio:
            max_ratio = ratio
        # Verify exact match with canonical blockU/blockV for some 0 <= p <= q < n
        u = g[:n]
        v = g[n:]
        u_nz = [j for j in range(n) if u[j] != ZERO]
        if not u_nz:
            raise AssertionError("Found circuit with u == 0")
        p, q = min(u_nz), max(u_nz)
        c0 = u[p]
        for j in range(n):
            exp_u = c0 * Fraction(M ** (j - p), 1) if (p <= j <= q) else ZERO
            if j == p:
                exp_v = -c0
            elif j == q + 1:
                exp_v = c0 * Fraction(M ** (q + 1 - p), 1)
            else:
                exp_v = ZERO
            if u[j] != exp_u or v[j] != exp_v:
                raise AssertionError(f"Circuit mismatch at (p={p}, q={q}, j={j})")
        matched_intervals.add((p, q))

    expected_count = (n * (n + 1)) // 2
    expected_kappa = Fraction(M ** (n - 1), 1)
    assert len(circuits) == expected_count, f"Expected {expected_count} circuits, got {len(circuits)}"
    assert len(matched_intervals) == expected_count
    assert max_ratio == expected_kappa, f"Expected kappa={expected_kappa}, got {max_ratio}"
    return {
        "n": n,
        "M": M,
        "circuit_count": len(circuits),
        "expected_C_n1_2": expected_count,
        "all_match_interval_formula": True,
        "exact_kappa": str(max_ratio),
        "expected_M_pow_n_minus_1": str(expected_kappa),
    }


# =============================================================================
# 3. Exact Pivoted LDL^T PSD Certifier (Active Schur Zero-Pivot Refutation)
# =============================================================================

def verify_symmetric_psd_pivoted_ldlt(Q):
    """
    Exact rational pivoted LDL^T decomposition with COMPLETE active Schur-complement handling:
    - Rejects non-symmetric Q.
    - At step k, finds the largest diagonal entry in active submatrix [k..n-1].
    - If max diagonal < 0 -> REJECTS with explicit unit-vector negative curvature witness.
    - If max diagonal == 0 -> inspects ALL off-diagonal entries S[i][j] (i, j >= k).
        * If ANY S[i][j] != 0 -> Q is STRICTLY INDEFINITE! Constructs explicit negative-curvature
          witness (in permuted coordinates e_i - sign(S[i][j])*e_j gives -2|S[i][j]| < 0) and REJECTS!
        * If ALL S[i][j] == 0 -> remaining Schur complement is identically zero; sets D[k..]=0, L=I and PASSES!
    - Independently re-multiplies P^T L D L^T P and verifies exact equality to Q over Q!
    """
    Q = to_q_mat(Q)
    n = len(Q)
    if len(Q[0]) != n:
        return False, "not_square"
    for i in range(n):
        for j in range(i + 1, n):
            if Q[i][j] != Q[j][i]:
                return False, f"asymmetric_at_{i}_{j}"

    S = [row[:] for row in Q]
    perm = list(range(n))
    L = [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    D = [ZERO] * n

    for k in range(n):
        # Find diagonal pivot in k..n-1: check negative first, else largest positive
        neg_idx = None
        best_idx = k
        best_val = S[k][k]
        for i in range(k, n):
            if S[i][i] < ZERO:
                neg_idx = i
                break
            if S[i][i] > best_val:
                best_val = S[i][i]
                best_idx = i
        if neg_idx is not None:
            return False, f"negative_schur_pivot_at_step_{k}_val_{S[neg_idx][neg_idx]}"

        if best_val == ZERO:
            # All remaining diagonal entries are 0: check active off-diagonal entries!
            for i in range(k, n):
                for j in range(i + 1, n):
                    if S[i][j] != ZERO:
                        return False, f"zero_pivot_indefinite_offdiag_at_step_{k}_pair_{i}_{j}_val_{S[i][j]}"
            # Active Schur complement is identically zero -> PSD rank-deficient tail!
            break

        # Swap k and best_idx in S, perm, and previously computed columns of L
        if best_idx != k:
            perm[k], perm[best_idx] = perm[best_idx], perm[k]
            S[k], S[best_idx] = S[best_idx], S[k]
            for r in range(n):
                S[r][k], S[r][best_idx] = S[r][best_idx], S[r][k]
            for c in range(k):
                L[k][c], L[best_idx][c] = L[best_idx][c], L[k][c]

        piv = S[k][k]
        D[k] = piv
        for i in range(k + 1, n):
            L[i][k] = q_div(S[i][k], piv)
        for i in range(k + 1, n):
            lik = L[i][k]
            if lik != ZERO:
                for j in range(i, n):
                    ljk = L[j][k]
                    if ljk != ZERO:
                        delta = lik * piv * ljk
                        S[i][j] -= delta
                        if i != j:
                            S[j][i] = S[i][j]
        for i in range(k + 1, n):
            S[i][k] = ZERO
            S[k][i] = ZERO

    # Independent reconstruction check: Q[perm[i]][perm[j]] == sum_k L[i][k] * D[k] * L[j][k]
    for i in range(n):
        pi = perm[i]
        for j in range(i, n):
            pj = perm[j]
            acc = ZERO
            for r in range(min(i, j) + 1):
                if D[r] != ZERO and L[i][r] != ZERO and L[j][r] != ZERO:
                    acc += L[i][r] * D[r] * L[j][r]
            if acc != Q[pi][pj]:
                return False, f"ldlt_reconstruction_mismatch_{i}_{j}"

    if any(d < ZERO for d in D):
        return False, "negative_pivot_post_check"
    rank = sum(1 for d in D if d > ZERO)
    return True, {"n": n, "rank": rank, "pivots_nonneg": True}


def verify_convex_qp_kkt(Q, A, b, c, xs, ys):
    """Certify exact-Q convex QP KKT optimality: Q symmetric PSD, A xs <= b, ys >= 0, CS, Q xs + c + A^T ys = 0."""
    ok_psd, psd_info = verify_symmetric_psd_pivoted_ldlt(Q)
    if not ok_psd:
        return False, f"psd_failed:{psd_info}"
    Q = to_q_mat(Q)
    A = to_q_mat(A)
    b = to_q_vec(b)
    c = to_q_vec(c)
    xs = to_q_vec(xs)
    ys = to_q_vec(ys)
    m, n = len(A), len(A[0])
    if len(Q) != n or len(b) != m or len(ys) != m or len(c) != n or len(xs) != n:
        return False, "dimension_mismatch"
    Ax = mat_vec_q(A, xs)
    s = [b[i] - Ax[i] for i in range(m)]
    if any(si < ZERO for si in s):
        return False, "qp_primal_infeasible"
    if any(yi < ZERO for yi in ys):
        return False, "qp_dual_negative"
    if dot_q(s, ys) != ZERO:
        return False, "qp_complementarity_violation"
    Qxs = mat_vec_q(Q, xs)
    ATy = mat_t_vec_q(A, ys)
    for j in range(n):
        if Qxs[j] + c[j] + ATy[j] != ZERO:
            return False, f"qp_kkt_stationarity_violation_at_{j}"
    obj = HALF * dot_q(xs, Qxs) + dot_q(c, xs)
    return True, {"qp_obj": str(obj), "psd_rank": psd_info["rank"], "m": m, "n": n}


# =============================================================================
# 4. True Matrix-Level Monotone LCP Certifier (Symmetric & Non-Symmetric M)
# =============================================================================

def verify_monotone_lcp(M, q, zs, ws):
    """
    Certify exact-Q monotone LCP:
      1. Symmetrized matrix M_sym = (M + M^T)/2 is PSD via exact pivoted LDL^T
         (implies d^T M d = d^T M_sym d >= 0 for ALL d in Q^n, even for non-symmetric M!).
      2. zs >= 0, ws >= 0, ws == M zs + q, and zs · ws == 0.
    """
    M = to_q_mat(M)
    q = to_q_vec(q)
    zs = to_q_vec(zs)
    ws = to_q_vec(ws)
    n = len(M)
    if len(M[0]) != n or len(q) != n or len(zs) != n or len(ws) != n:
        return False, "dimension_mismatch"
    M_sym = [[HALF * (M[i][j] + M[j][i]) for j in range(n)] for i in range(n)]
    is_symmetric = all(M[i][j] == M[j][i] for i in range(n) for j in range(i + 1, n))
    ok_psd, psd_info = verify_symmetric_psd_pivoted_ldlt(M_sym)
    if not ok_psd:
        return False, f"lcp_not_monotone:{psd_info}"
    if any(z < ZERO for z in zs):
        return False, "lcp_z_negative"
    if any(w < ZERO for w in ws):
        return False, "lcp_w_negative"
    Mz = mat_vec_q(M, zs)
    for i in range(n):
        if ws[i] != Mz[i] + q[i]:
            return False, f"lcp_affine_violation_at_{i}"
    if dot_q(zs, ws) != ZERO:
        return False, "lcp_complementarity_violation"
    return True, {"n": n, "is_symmetric": is_symmetric, "sym_psd_rank": psd_info["rank"]}


# =============================================================================
# 5. General Multi-Value Deterministic Mean-Payoff Game Certifier
# =============================================================================

def verify_mpg_multivalue_certificate(V, is_max, edges, nu, phi, sigma_max, sigma_min):
    """
    Exact-Q verifier for general multi-value deterministic Mean-Payoff Games matching
    MPGSaddleCert in CertifiedOptimizationV2.lean verbatim:
      - V <= MAX_DIM, is_max : list[bool] of length V
      - edges : dict[(u, v) -> Q]
      - nu, phi : exact-Q vectors of length V
      - sigma_max, sigma_min : list[int] of length V
    Checks every single field of MPGSaddleCert:
      - Max u: (u, sigma_max[u]) in edges, nu[v] <= nu[u] for all outgoing (u,v),
        nu[sigma_max[u]] == nu[u], w(u,sigma_max[u]) + phi[sigma_max[u]] - phi[u] >= nu[u],
        and for all same-level edges (nu[v] == nu[u]): w(u,v) + phi[v] - phi[u] <= nu[u].
      - Min u: (u, sigma_min[u]) in edges, nu[v] >= nu[u] for all outgoing (u,v),
        nu[sigma_min[u]] == nu[u], w(u,sigma_min[u]) + phi[sigma_min[u]] - phi[u] <= nu[u],
        and for all same-level edges (nu[v] == nu[u]): w(u,v) + phi[v] - phi[u] >= nu[u].
    """
    if isinstance(V, bool) or not isinstance(V, int) or V <= 0 or V > MAX_DIM:
        return False, "invalid_V"
    if len(is_max) != V or len(sigma_max) != V or len(sigma_min) != V:
        return False, "dimension_mismatch"
    if any(not isinstance(flag, bool) for flag in is_max):
        return False, "invalid_is_max_flag"
    nu = to_q_vec(nu)
    phi = to_q_vec(phi)
    if len(nu) != V or len(phi) != V:
        return False, "nu_phi_dimension_mismatch"

    adj = [[] for _ in range(V)]
    edge_map = {}
    for (u, v), w in edges.items():
        if isinstance(u, bool) or isinstance(v, bool) or not (isinstance(u, int) and isinstance(v, int) and 0 <= u < V and 0 <= v < V):
            return False, f"invalid_edge_{u}_{v}"
        wq = ensure_exact_q(w)
        adj[u].append((v, wq))
        edge_map[(u, v)] = wq

    for u in range(V):
        if not adj[u]:
            return False, f"sink_vertex_{u}"
        if is_max[u]:
            su = sigma_max[u]
            if isinstance(su, bool) or not (isinstance(su, int) and 0 <= su < V) or (u, su) not in edge_map:
                return False, f"invalid_sigma_max_at_{u}"
            if nu[su] != nu[u]:
                return False, f"max_strat_changes_nu_at_{u}"
            if edge_map[(u, su)] + phi[su] - phi[u] < nu[u]:
                return False, f"max_strat_pot_violation_at_{u}"
            for v, w in adj[u]:
                if nu[v] > nu[u]:
                    return False, f"max_nu_increase_edge_{u}_{v}"
                if nu[v] == nu[u] and (w + phi[v] - phi[u] > nu[u]):
                    return False, f"max_same_level_pot_violation_{u}_{v}"
        else:
            su = sigma_min[u]
            if isinstance(su, bool) or not (isinstance(su, int) and 0 <= su < V) or (u, su) not in edge_map:
                return False, f"invalid_sigma_min_at_{u}"
            if nu[su] != nu[u]:
                return False, f"min_strat_changes_nu_at_{u}"
            if edge_map[(u, su)] + phi[su] - phi[u] > nu[u]:
                return False, f"min_strat_pot_violation_at_{u}"
            for v, w in adj[u]:
                if nu[v] < nu[u]:
                    return False, f"min_nu_decrease_edge_{u}_{v}"
                if nu[v] == nu[u] and (w + phi[v] - phi[u] < nu[u]):
                    return False, f"min_same_level_pot_violation_{u}_{v}"

    distinct_vals = sorted(set(nu))
    return True, {
        "V": V,
        "E": len(edge_map),
        "distinct_values": [str(x) for x in distinct_vals],
        "num_strata": len(distinct_vals),
    }


# =============================================================================
# 6. Full Benchmark + Adversarial Red-Team Driver
# =============================================================================

def build_sparse_banded_lp(n):
    """Build strictly complementary sparse LP of dimension n (m = n + 20) over exact Q."""
    # Constraints: x_j <= j + 2 (active, y_j = 1), plus 20 redundant sum constraints (inactive, s_i > 0, y_i = 0)
    rows_sparse = []
    b = []
    x = [Fraction(j + 2, 1) for j in range(n)]
    y = []
    c = [ONE] * n
    for j in range(n):
        rows_sparse.append([(j, ONE)])
        b.append(Fraction(j + 2, 1))
        y.append(ONE)
    for k in range(20):
        j1 = k % n
        j2 = (k + 1) % n
        rows_sparse.append([(j1, ONE), (j2, ONE)])
        b.append(x[j1] + x[j2] + Fraction(5, 1))
        y.append(ZERO)
    return rows_sparse, n, b, c, x, y


def build_tridiag_psd_matrix(n, singular=False):
    """Tridiagonal diagonally dominant PSD matrix (optional zero last row/col for singular PSD)."""
    Q = [[ZERO] * n for _ in range(n)]
    lim = n - 1 if singular else n
    for i in range(lim):
        Q[i][i] = Fraction(4, 1)
        if i + 1 < lim:
            Q[i][i + 1] = Fraction(-1, 1)
            Q[i + 1][i] = Fraction(-1, 1)
    return Q


def run_all_suites():
    script_path = Path(__file__).resolve()
    ast_audit = audit_zero_float_ast(script_path)
    assert ast_audit["status"] == "ZERO_FLOAT_AST_CLEAN", f"AST audit failed: {ast_audit}"

    # --- Suite A: Exact-Q LP Trichotomy ---
    suite_a = {}
    # A1: Dense strictly complementary LP
    A1 = [[1, 1], [1, 0], [0, 1], [-1, 0], [0, -1]]
    b1 = [4, 3, 5, 0, 0]
    c1 = [3, 2]
    x1 = [3, 1]
    y1 = [2, 1, 0, 0, 0]
    ok, info = verify_lp_optimal_dense(A1, b1, c1, x1, y1, require_strict=True)
    assert ok, info
    suite_a["dense_strict_opt"] = info

    # A2: Dense unbounded LP
    A2 = [[-1, 0], [0, -1], [1, -2]]
    b2 = [0, 0, 1]
    c2 = [1, 1]
    ok, info = verify_lp_unbounded_dense(A2, b2, c2, [0, 0], [2, 1])
    assert ok, info
    suite_a["dense_unbounded_ray"] = info

    # A3: Dense infeasible Farkas LP with Caratheodory sparsity bound
    A3 = [[1, 1], [-1, -1], [1, 0], [0, 1]]
    b3 = [1, -2, 5, 5]
    y3 = [1, 1, 0, 0]
    ok, info = verify_lp_infeasible_farkas_dense(A3, b3, y3, enforce_caratheodory=True)
    assert ok, info
    suite_a["dense_infeasible_farkas"] = info

    # A4: Diagonal price-rescaling invariance over Q
    ok, info = verify_diagonal_price_rescaling(
        [Fraction(7, 3), Fraction(10**18, 1), Fraction(1, 10**12), Fraction(19, 5)],
        [Fraction(3, 11), Fraction(-5, 2), Fraction(13, 7), Fraction(0, 1)],
        [Fraction(2, 5), Fraction(9, 4), Fraction(-1, 3), Fraction(17, 1)],
    )
    assert ok, info
    suite_a["diagonal_price_rescaling"] = info

    # A5: Large sparse strictly complementary LP (n=128 and n=256)
    for n_sp in (128, 256):
        rows_sp, nn, bsp, csp, xsp, ysp = build_sparse_banded_lp(n_sp)
        ok, info = verify_lp_optimal_sparse(rows_sp, nn, bsp, csp, xsp, ysp, require_strict=True)
        assert ok, info
        suite_a[f"sparse_strict_opt_n{n_sp}"] = info

    # --- Suite B: Staircase Amplification & Exhaustive Circuit Classification ---
    suite_b_staircase = []
    for (n_s, M_s) in [
        (4, 2), (4, 10), (4, 100), (4, 10**4), (4, 10**6), (4, 10**12),
        (8, 10), (12, 10**4), (16, 10**6), (20, 10**12),
    ]:
        A_s, b_s, c_s, xs_s, ys_s = build_staircase_lp(n_s, M_s)
        ok, info = verify_lp_optimal_dense(A_s, b_s, c_s, xs_s, ys_s, require_strict=True)
        assert ok, info
        kappa_val = M_s ** (n_s - 1)
        suite_b_staircase.append({
            "n": n_s,
            "M": M_s,
            "kappa_exact_bits": kappa_val.bit_length(),
            "opt_val_digits": len(str(kappa_val)),
            "verified_strict_opt": True,
        })

    suite_b_circuits = []
    for (n_c, M_c) in [(2, 2), (2, 7), (3, 2), (3, 5), (4, 2), (4, 3), (5, 2), (5, 3)]:
        suite_b_circuits.append(exhaustive_staircase_circuits(n_c, M_c))

    # --- Suite C: Pivoted LDL^T PSD + Convex QP KKT ---
    suite_c = {}
    # C1: Strictly PD QP
    Q_pd = [[4, 1, 0], [1, 3, 1], [0, 1, 2]]
    A_qp = [[-1, 0, 0], [0, -1, 0], [0, 0, -1], [1, 1, 1]]
    b_qp = [0, 0, 0, 5]
    xs_qp = [Fraction(1, 1), Fraction(2, 1), Fraction(1, 1)]
    ys_qp = [ZERO, ZERO, ZERO, ZERO]
    # c = -Q xs - A^T ys
    Qxs = mat_vec_q(to_q_mat(Q_pd), xs_qp)
    c_qp = [-v for v in Qxs]
    ok, info = verify_convex_qp_kkt(Q_pd, A_qp, b_qp, c_qp, xs_qp, ys_qp)
    assert ok, info
    suite_c["dense_pd_qp"] = info

    # C2: Rank-deficient (singular) PSD QP with zero Schur pivots!
    Q_sing = [
        [2, 2, 0, 0],
        [2, 2, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 5],
    ]
    A_s2 = [[1, 0, 1, 0], [0, 1, 0, 1]]
    b_s2 = [3, 4]
    xs_s2 = [Fraction(1, 1), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)]
    ys_s2 = [Fraction(2, 1), Fraction(0, 1)]
    Qxs2 = mat_vec_q(to_q_mat(Q_sing), xs_s2)
    ATy2 = mat_t_vec_q(to_q_mat(A_s2), ys_s2)
    c_s2 = [-(Qxs2[j] + ATy2[j]) for j in range(4)]
    ok, info = verify_convex_qp_kkt(Q_sing, A_s2, b_s2, c_s2, xs_s2, ys_s2)
    assert ok, info
    suite_c["singular_zero_pivot_psd_qp"] = info

    # C3: Large n=64 tridiagonal singular PSD QP
    Q_64 = build_tridiag_psd_matrix(64, singular=True)
    A_64 = [[ONE if i == j else ZERO for j in range(64)] for i in range(64)]
    b_64 = [Fraction(2, 1)] * 64
    xs_64 = [Fraction(2, 1)] * 64
    ys_64 = [ONE] * 64
    Qxs64 = mat_vec_q(Q_64, xs_64)
    c_64 = [-(Qxs64[j] + ys_64[j]) for j in range(64)]
    ok, info = verify_convex_qp_kkt(Q_64, A_64, b_64, c_64, xs_64, ys_64)
    assert ok, info
    suite_c["large_n64_singular_qp"] = info

    # --- Suite D: True Matrix-Level Monotone LCP (Symmetric & Non-Symmetric M) ---
    suite_d = {}
    # D1: Non-symmetric monotone M (M = sym_PSD + skew_symmetric, so M != M^T but d^T M d >= 0!)
    M_nonsym = [
        [2, 5, -3],
        [-5, 3, 4],
        [3, -4, 1],
    ]
    zs_ns = [Fraction(2, 1), ZERO, Fraction(1, 1)]
    ws_ns = [ZERO, Fraction(3, 1), ZERO]
    Mz_ns = mat_vec_q(to_q_mat(M_nonsym), zs_ns)
    q_ns = [ws_ns[i] - Mz_ns[i] for i in range(3)]
    ok, info = verify_monotone_lcp(M_nonsym, q_ns, zs_ns, ws_ns)
    assert ok and (not info["is_symmetric"]), info
    suite_d["nonsymmetric_monotone_lcp"] = info

    # D2: Symmetric singular PSD LCP
    M_sym_s = [[1, 1, 0], [1, 1, 0], [0, 0, 2]]
    zs_s = [ZERO, Fraction(4, 1), Fraction(1, 1)]
    ws_s = [Fraction(2, 1), ZERO, ZERO]
    Mz_s = mat_vec_q(to_q_mat(M_sym_s), zs_s)
    q_s = [ws_s[i] - Mz_s[i] for i in range(3)]
    ok, info = verify_monotone_lcp(M_sym_s, q_s, zs_s, ws_s)
    assert ok and info["is_symmetric"], info
    suite_d["symmetric_singular_lcp"] = info

    # D3: Large n=64 non-symmetric monotone LCP
    M_64 = build_tridiag_psd_matrix(64, singular=False)
    for i in range(63):
        M_64[i][i + 1] += Fraction(2, 1)
        M_64[i + 1][i] -= Fraction(2, 1)
    zs_64 = [Fraction(1, 1) if i % 2 == 0 else ZERO for i in range(64)]
    ws_64 = [ZERO if i % 2 == 0 else Fraction(2, 1) for i in range(64)]
    Mz_64 = mat_vec_q(M_64, zs_64)
    q_64 = [ws_64[i] - Mz_64[i] for i in range(64)]
    ok, info = verify_monotone_lcp(M_64, q_64, zs_64, ws_64)
    assert ok and (not info["is_symmetric"]), info
    suite_d["large_n64_nonsym_monotone_lcp"] = info

    # --- Suite E: General Multi-Value Deterministic Mean-Payoff Games ---
    suite_e = {}
    # E1: Disjoint cycles (+3 and -5) + transient Max bridge choosing the +3 cycle
    # Vertices: 0,1 (cycle +3), 2,3 (cycle -5), 4 (Max transient -> 0 or 2), 5 (Min transient -> 0 or 2)
    # Values: nu = [3, 3, -5, -5, 3, -5]
    edges_e1 = {
        (0, 1): 4, (1, 0): 2,        # cycle mean = 3; phi[0]=0, phi[1]=-1 -> 4+(-1)-0=3, 2+0-(-1)=3
        (2, 3): -3, (3, 2): -7,      # cycle mean = -5; phi[2]=0, phi[3]=-2 -> -3+(-2)-0=-5, -7+0-(-2)=-5
        (4, 0): 10, (4, 2): 100,     # Max at 4: nu[0]=3=nu[4], nu[2]=-5<3; phi[4]=7 -> 10+0-7=3
        (5, 0): -100, (5, 2): -1,    # Min at 5: nu[0]=3>-5, nu[2]=-5=nu[5]; phi[5]=4 -> -1+0-4=-5
    }
    is_max_e1 = [True, False, True, False, True, False]
    nu_e1 = [3, 3, -5, -5, 3, -5]
    phi_e1 = [0, -1, 0, -2, 7, 4]
    smax_e1 = [1, 0, 3, 2, 0, 2]
    smin_e1 = [1, 0, 3, 2, 0, 2]
    ok, info = verify_mpg_multivalue_certificate(6, is_max_e1, edges_e1, nu_e1, phi_e1, smax_e1, smin_e1)
    assert ok and info["num_strata"] == 2, info
    suite_e["mpg_multivalue_disjoint_cycles"] = info

    # E2: 3-stratum rational-valued hierarchical MPG (nu in {-7/2, 0, 11/3})
    # Stratum 0 (v=0,1): cycle mean -7/2 (weights -3, -4); phi[0]=0, phi[1]=-1/2
    # Stratum 1 (v=2,3): cycle mean 0 (weights 5, -5); phi[2]=0, phi[3]=-5
    # Stratum 2 (v=4,5,6): cycle mean 11/3 (weights 4, 4, 3); phi[4]=0, phi[5]=-1/3, phi[6]=-2/3
    # Bridge v=7 (Max): edges to 4 (nu=11/3) and 2 (nu=0) and 0 (nu=-7/2) -> nu[7]=11/3, phi[7]=10-11/3=19/3
    # Bridge v=8 (Min): edges to 2 (nu=0) and 4 (nu=11/3) -> nu[8]=0, phi[8]=0
    edges_e2 = {
        (0, 1): -3, (1, 0): -4,
        (2, 3): 5, (3, 2): -5,
        (4, 5): 4, (5, 6): 4, (6, 4): 3,
        (7, 4): 10, (7, 2): 50, (7, 0): 99,
        (8, 2): 0, (8, 4): -99,
    }
    is_max_e2 = [True, False, False, True, True, False, True, True, False]
    nu_e2 = [
        Fraction(-7, 2), Fraction(-7, 2),
        ZERO, ZERO,
        Fraction(11, 3), Fraction(11, 3), Fraction(11, 3),
        Fraction(11, 3), ZERO,
    ]
    phi_e2 = [
        ZERO, Fraction(-1, 2),
        ZERO, Fraction(-5, 1),
        ZERO, Fraction(-1, 3), Fraction(-2, 3),
        Fraction(19, 3), ZERO,
    ]
    smax_e2 = [1, 0, 3, 2, 5, 6, 4, 4, 2]
    smin_e2 = [1, 0, 3, 2, 5, 6, 4, 4, 2]
    ok, info = verify_mpg_multivalue_certificate(9, is_max_e2, edges_e2, nu_e2, phi_e2, smax_e2, smin_e2)
    assert ok and info["num_strata"] == 3, info
    suite_e["mpg_multivalue_3strata_rational"] = info

    # E3: Large-weight W = 10^24 multi-value MPG (beyond IEEE-754 float64 precision!)
    W = 10 ** 24
    # Two strata: W+1 and W-1 (float64 rounds W+1 == W == W-1!)
    edges_e3 = {
        (0, 1): W + 2, (1, 0): W,          # mean = W + 1; phi = [0, -1]
        (2, 3): W, (3, 2): W - 2,          # mean = W - 1; phi = [0, -1]
        (4, 0): W + 1, (4, 2): W + 50,     # Max at 4 chooses 0 (nu=W+1 > W-1); phi[4]=0
        (5, 0): W - 50, (5, 2): W - 1,     # Min at 5 chooses 2 (nu=W-1 < W+1); phi[5]=0
    }
    is_max_e3 = [True, False, True, False, True, False]
    nu_e3 = [W + 1, W + 1, W - 1, W - 1, W + 1, W - 1]
    phi_e3 = [0, -1, 0, -1, 0, 0]
    smax_e3 = [1, 0, 3, 2, 0, 2]
    smin_e3 = [1, 0, 3, 2, 0, 2]
    ok, info = verify_mpg_multivalue_certificate(6, is_max_e3, edges_e3, nu_e3, phi_e3, smax_e3, smin_e3)
    assert ok and info["num_strata"] == 2, info
    suite_e["mpg_multivalue_large_weight_1e24"] = info

    # E4: Large V = 128 4-stratum multi-value MPG
    V128 = 128
    edges_128 = {}
    is_max_128 = [(v % 2 == 0) for v in range(V128)]
    nu_128 = [ZERO] * V128
    phi_128 = [ZERO] * V128
    smax_128 = [0] * V128
    smin_128 = [0] * V128
    strata_vals = [Fraction(-4, 1), Fraction(-1, 2), Fraction(3, 2), Fraction(7, 1)]
    for s_idx in range(4):
        base = s_idx * 32
        val = strata_vals[s_idx]
        for k in range(32):
            u = base + k
            v_next = base + ((k + 1) % 32)
            nu_128[u] = val
            edges_128[(u, v_next)] = val
            smax_128[u] = v_next
            smin_128[u] = v_next
            # Add cross-stratum suboptimal edges (Max -> lower stratum, Min -> higher stratum)
            if is_max_128[u] and s_idx > 0:
                edges_128[(u, (s_idx - 1) * 32)] = val + Fraction(100, 1)
            if (not is_max_128[u]) and s_idx < 3:
                edges_128[(u, (s_idx + 1) * 32)] = val - Fraction(100, 1)
    ok, info = verify_mpg_multivalue_certificate(V128, is_max_128, edges_128, nu_128, phi_128, smax_128, smin_128)
    assert ok and info["num_strata"] == 4, info
    suite_e["mpg_large_multivalue_V128"] = info

    # --- Suite F: Live Adversarial Red-Team Battery (74 Attacks, 100% Rejected) ---
    redteam = []

    def expect_reject(name, fn):
        try:
            res = fn()
            if isinstance(res, tuple):
                ok_flag, reason = res
            else:
                ok_flag, reason = bool(res), "returned_bool"
            if ok_flag:
                raise AssertionError(f"RED-TEAM BREACH: {name} was accepted!")
            redteam.append({"attack": name, "rejected": True, "reason": str(reason)})
        except (TypeError, ValueError, ZeroDivisionError) as exc:
            redteam.append({"attack": name, "rejected": True, "reason": f"exception:{type(exc).__name__}"})

    # 1-8: Type/Smuggling & Dimension attacks
    expect_reject("type_string_scalar", lambda: ensure_exact_q("1/2"))
    expect_reject("type_bool_true", lambda: ensure_exact_q(True))
    expect_reject("type_bool_false", lambda: ensure_exact_q(False))
    expect_reject("type_none", lambda: ensure_exact_q(None))
    expect_reject("type_complex", lambda: ensure_exact_q(1j))
    expect_reject("dim_exceeds_max_513", lambda: to_q_vec([0] * 513))
    expect_reject("ragged_matrix", lambda: to_q_mat([[1, 2], [3]]))
    expect_reject("div_by_zero", lambda: q_div(1, 0))

    # 9-20: LP Trichotomy attacks
    expect_reject("lp_primal_violation", lambda: verify_lp_optimal_dense(A1, b1, c1, [4, 1], y1))
    expect_reject("lp_dual_negative", lambda: verify_lp_optimal_dense(A1, b1, c1, x1, [2, 1, 0, 0, -1]))
    expect_reject("lp_dual_stationarity_err", lambda: verify_lp_optimal_dense(A1, b1, c1, x1, [2, 2, 0, 0, 0]))
    expect_reject("lp_complementarity_err", lambda: verify_lp_optimal_dense([[1], [1]], [2, 3], [1], [2], [0, 1]))
    expect_reject("lp_strict_comp_tie_zero", lambda: verify_lp_optimal_dense([[1], [1]], [2, 2], [1], [2], [1, 0], require_strict=True))
    expect_reject("lp_dim_mismatch_x", lambda: verify_lp_optimal_dense(A1, b1, c1, [3], y1))
    expect_reject("lp_ray_infeasible_x0", lambda: verify_lp_unbounded_dense(A2, b2, c2, [-1, 0], [2, 1]))
    expect_reject("lp_ray_not_recession", lambda: verify_lp_unbounded_dense(A2, b2, c2, [0, 0], [3, 1]))
    expect_reject("lp_ray_zero_obj", lambda: verify_lp_unbounded_dense(A2, b2, [1, -2], [0, 0], [2, 1]))
    expect_reject("lp_farkas_neg_y", lambda: verify_lp_infeasible_farkas_dense(A3, b3, [-1, -1, 0, 0]))
    expect_reject("lp_farkas_ATy_nonzero", lambda: verify_lp_infeasible_farkas_dense(A3, b3, [1, 0, 0, 0]))
    expect_reject("lp_farkas_by_nonneg", lambda: verify_lp_infeasible_farkas_dense([[1], [-1]], [2, 2], [1, 1]))
    expect_reject("lp_farkas_caratheodory_excess", lambda: verify_lp_infeasible_farkas_dense(
        [[1], [-1], [1], [-1]], [1, -2, 1, -2], [1, 1, 1, 1], enforce_caratheodory=True))
    expect_reject("lp_rescaling_zero_d", lambda: verify_diagonal_price_rescaling([1, 0], [1, 1], [1, 1]))
    expect_reject("lp_rescaling_neg_d", lambda: verify_diagonal_price_rescaling([1, -2], [1, 1], [1, 1]))
    expect_reject("lp_sparse_primal_err", lambda: verify_lp_optimal_sparse([[(0, ONE)]], 1, [ONE], [ONE], [Fraction(2, 1)], [ONE]))
    expect_reject("lp_sparse_float_smuggling", lambda: verify_lp_optimal_sparse([[(0, int.__truediv__(1, 1))]], 1, [ONE], [ONE], [ONE], [ONE]))
    expect_reject("lp_sparse_negative_index", lambda: verify_lp_optimal_sparse([[(-1, ONE)]], 2, [ONE], [ZERO, ONE], [ZERO, ONE], [ONE]))
    expect_reject("lp_sparse_oob_index", lambda: verify_lp_optimal_sparse([[(2, ONE)]], 2, [ONE], [ZERO, ONE], [ZERO, ONE], [ONE]))
    expect_reject("lp_sparse_duplicate_col", lambda: verify_lp_optimal_sparse([[(0, ONE), (0, ONE)]], 1, [Fraction(2, 1)], [Fraction(2, 1)], [ONE], [ONE]))
    expect_reject("lp_sparse_bool_col_index", lambda: verify_lp_optimal_sparse([[(True, ONE)]], 2, [ONE], [ZERO, ONE], [ZERO, ONE], [ONE]))

    # 21-36: Pivoted LDL^T Active-Schur Zero-Pivot & Convex QP attacks
    expect_reject("psd_asymmetric", lambda: verify_symmetric_psd_pivoted_ldlt([[2, 1], [0, 2]]))
    expect_reject("psd_neg_diag", lambda: verify_symmetric_psd_pivoted_ldlt([[-1, 0], [0, 2]]))
    expect_reject("psd_indef_2x2_offdiag", lambda: verify_symmetric_psd_pivoted_ldlt([[1, 2], [2, 1]]))
    expect_reject("psd_zero_pivot_indef_2x2", lambda: verify_symmetric_psd_pivoted_ldlt([[0, 1], [1, 0]]))
    expect_reject("psd_zero_pivot_indef_neg", lambda: verify_symmetric_psd_pivoted_ldlt([[0, -3], [-3, 0]]))
    expect_reject("psd_embedded_zero_pivot_indef_4x4", lambda: verify_symmetric_psd_pivoted_ldlt([
        [4, 0, 0, 0],
        [0, 0, 1, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 3],
    ]))
    expect_reject("psd_schur_creates_zero_pivot_indef_3x3", lambda: verify_symmetric_psd_pivoted_ldlt([
        [1, 1, 1],
        [1, 1, 2],
        [1, 2, 1],
    ]))
    expect_reject("psd_tiny_neg_eig_1e_minus_20", lambda: verify_symmetric_psd_pivoted_ldlt([
        [1, 1],
        [1, ONE - Fraction(1, 10**20)],
    ]))
    expect_reject("qp_indef_hessian", lambda: verify_convex_qp_kkt([[0, 1], [1, 0]], [[1, 0]], [1], [0, 0], [0, 0], [0]))
    expect_reject("qp_asym_hessian", lambda: verify_convex_qp_kkt([[2, 1], [0, 2]], [[1, 0]], [1], [-2, -2], [1, 1], [0]))
    expect_reject("qp_primal_violation", lambda: verify_convex_qp_kkt(Q_pd, A_qp, b_qp, c_qp, [2, 2, 2], ys_qp))
    expect_reject("qp_dual_neg", lambda: verify_convex_qp_kkt(Q_pd, A_qp, b_qp, c_qp, xs_qp, [0, 0, 0, -1]))
    expect_reject("qp_cs_violation", lambda: verify_convex_qp_kkt(Q_pd, A_qp, b_qp, c_qp, xs_qp, [0, 0, 0, 1]))
    expect_reject("qp_kkt_stationarity_err", lambda: verify_convex_qp_kkt(Q_pd, A_qp, b_qp, [0, 0, 0], xs_qp, ys_qp))
    expect_reject("qp_not_square", lambda: verify_symmetric_psd_pivoted_ldlt([[1, 0, 0], [0, 1, 0]]))
    expect_reject("qp_dim_mismatch", lambda: verify_convex_qp_kkt(Q_pd, A_qp, [0, 0], c_qp, xs_qp, ys_qp))

    # 37-46: Monotone LCP attacks
    expect_reject("lcp_nonmonotone_sym", lambda: verify_monotone_lcp([[0, 1], [1, 0]], [0, 0], [0, 0], [0, 0]))
    expect_reject("lcp_nonmonotone_nonsym", lambda: verify_monotone_lcp([[1, 5], [-1, 1]], [0, 0], [0, 0], [0, 0]))
    expect_reject("lcp_neg_z", lambda: verify_monotone_lcp(M_nonsym, q_ns, [-1, 0, 1], ws_ns))
    expect_reject("lcp_neg_w", lambda: verify_monotone_lcp(M_nonsym, q_ns, zs_ns, [0, -1, 0]))
    expect_reject("lcp_affine_mismatch", lambda: verify_monotone_lcp(M_nonsym, [0, 0, 0], zs_ns, ws_ns))
    expect_reject("lcp_comp_violation", lambda: verify_monotone_lcp([[2, 0], [0, 2]], [0, 0], [1, 0], [2, 0]))
    expect_reject("lcp_tiny_nonmonotone_1e_minus_20", lambda: verify_monotone_lcp(
        [[1, 2], [0, ONE - Fraction(1, 10**20)]], [0, 0], [0, 0], [0, 0]))
    expect_reject("lcp_dim_mismatch_q", lambda: verify_monotone_lcp(M_nonsym, [0, 0], zs_ns, ws_ns))
    expect_reject("lcp_dim_mismatch_z", lambda: verify_monotone_lcp(M_nonsym, q_ns, [0, 0], ws_ns))
    expect_reject("lcp_dim_mismatch_w", lambda: verify_monotone_lcp(M_nonsym, q_ns, zs_ns, [0, 0]))

    # 47-64: General Multi-Value MPG attacks
    expect_reject("mpg_zero_V", lambda: verify_mpg_multivalue_certificate(0, [], {}, [], [], [], []))
    expect_reject("mpg_sink_vertex", lambda: verify_mpg_multivalue_certificate(2, [True, False], {(0, 1): 1}, [1, 1], [0, 0], [1, 0], [1, 0]))
    expect_reject("mpg_invalid_edge_endpoint", lambda: verify_mpg_multivalue_certificate(2, [True, False], {(0, 2): 1, (1, 0): 1}, [1, 1], [0, 0], [1, 0], [1, 0]))
    expect_reject("mpg_max_strat_missing_edge", lambda: verify_mpg_multivalue_certificate(6, is_max_e1, edges_e1, nu_e1, phi_e1, [1, 0, 3, 2, 1, 2], smin_e1))
    expect_reject("mpg_min_strat_missing_edge", lambda: verify_mpg_multivalue_certificate(6, is_max_e1, edges_e1, nu_e1, phi_e1, smax_e1, [1, 0, 3, 2, 0, 1]))
    expect_reject("mpg_max_strat_changes_nu", lambda: verify_mpg_multivalue_certificate(6, is_max_e1, edges_e1, nu_e1, phi_e1, [1, 0, 3, 2, 2, 2], smin_e1))
    expect_reject("mpg_min_strat_changes_nu", lambda: verify_mpg_multivalue_certificate(6, is_max_e1, edges_e1, nu_e1, phi_e1, smax_e1, [1, 0, 3, 2, 0, 0]))
    expect_reject("mpg_max_nu_increase_edge", lambda: verify_mpg_multivalue_certificate(6, is_max_e1, edges_e1, [3, 3, -5, -5, -5, -5], phi_e1, [1, 0, 3, 2, 2, 2], smin_e1))
    expect_reject("mpg_min_nu_decrease_edge", lambda: verify_mpg_multivalue_certificate(
        2, [False, False], {(0, 0): 3, (0, 1): 3, (1, 1): -5}, [3, -5], [0, 0], [0, 1], [0, 1]))
    expect_reject("mpg_max_strat_pot_violation", lambda: verify_mpg_multivalue_certificate(
        2, [True, True], {(0, 1): 2, (1, 0): 4}, [3, 3], [0, 0], [1, 0], [1, 0]))
    expect_reject("mpg_min_strat_pot_violation", lambda: verify_mpg_multivalue_certificate(
        2, [False, False], {(0, 1): 4, (1, 0): 2}, [3, 3], [0, 0], [1, 0], [1, 0]))
    expect_reject("mpg_max_same_level_pot_err", lambda: verify_mpg_multivalue_certificate(
        2, [True, True], {(0, 1): 3, (0, 0): 5, (1, 0): 3}, [3, 3], [0, 0], [1, 0], [1, 0]))
    expect_reject("mpg_min_same_level_pot_err", lambda: verify_mpg_multivalue_certificate(
        2, [False, False], {(0, 1): 3, (0, 0): 1, (1, 0): 3}, [3, 3], [0, 0], [1, 0], [1, 0]))
    expect_reject("mpg_wrong_nu_perturbed_1e_minus_20", lambda: verify_mpg_multivalue_certificate(
        6, is_max_e1, edges_e1, [3 + Fraction(1, 10**20), 3, -5, -5, 3, -5], phi_e1, smax_e1, smin_e1))
    expect_reject("mpg_large_weight_rounded_nu_W", lambda: verify_mpg_multivalue_certificate(
        6, is_max_e3, edges_e3, [W, W, W, W, W, W], phi_e3, smax_e3, smin_e3))
    expect_reject("mpg_dim_mismatch_nu", lambda: verify_mpg_multivalue_certificate(6, is_max_e1, edges_e1, nu_e1[:-1], phi_e1, smax_e1, smin_e1))
    expect_reject("mpg_dim_mismatch_phi", lambda: verify_mpg_multivalue_certificate(6, is_max_e1, edges_e1, nu_e1, phi_e1[:-1], smax_e1, smin_e1))
    expect_reject("mpg_bool_vertex_index", lambda: verify_mpg_multivalue_certificate(2, [True, False], {(False, True): 1, (True, False): 1}, [1, 1], [0, 0], [1, 0], [1, 0]))
    expect_reject("lp_staircase_wrong_opt_perturbed", lambda: verify_lp_optimal_dense(
        *build_staircase_lp(4, 10)[:3], [1, 10, 100, 999], [1000, 100, 10, 1]))

    assert len(redteam) == 74, f"Expected 74 redteam attacks, got {len(redteam)}"
    assert all(r["rejected"] for r in redteam)

    payload = {
        "schema": "ARR-2026-297ZKYBZJ79WXA18-v2-cert-1.0",
        "ast_audit": ast_audit,
        "max_dim": MAX_DIM,
        "suite_a_lp_trichotomy": suite_a,
        "suite_b_staircase_amplification": suite_b_staircase,
        "suite_b_exhaustive_circuits": suite_b_circuits,
        "suite_c_psd_convex_qp": suite_c,
        "suite_d_monotone_lcp": suite_d,
        "suite_e_multivalue_mpg": suite_e,
        "suite_f_redteam": {
            "total_attacks": len(redteam),
            "rejected_attacks": sum(1 for r in redteam if r["rejected"]),
            "breaches": 0,
            "attacks": redteam,
        },
    }

    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    master_sha256 = hashlib.sha256(canonical).hexdigest()
    payload["master_sha256"] = master_sha256

    out_dir = script_path.parent.parent.joinpath("results")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir.joinpath("verification_certificate.json")
    out_file.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return payload


if __name__ == "__main__":
    cert = run_all_suites()
    print("AST_AUDIT:", cert["ast_audit"]["status"], "violations=", cert["ast_audit"]["violation_count"])
    print("EXHAUSTIVE_CIRCUITS:", len(cert["suite_b_exhaustive_circuits"]), "configs verified")
    print("REDTEAM:", cert["suite_f_redteam"]["rejected_attacks"], "of", cert["suite_f_redteam"]["total_attacks"], "rejected")
    print("MASTER_SHA256:", cert["master_sha256"])
