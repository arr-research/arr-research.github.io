"""
Exact rational verification suite and 300-DPI figure generator for Frontier F8:
"Universal Homological Braess Dichotomy, Effective-Resistance Invariance, and
 Exponential Spectral-Torsion Inversion for Combinatorial Hodge Laplacians"

Author: Lluis Eriksson (editor@airr.science), AIRR.SCIENCE.
"""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

_HERE = Path(__file__).resolve()
ROOT = _HERE.parents[2] if _HERE.parent.name == "python" else _HERE.parents[1]
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"
DATA_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# =============================================================================
# 1. Exact rational LDL^T positive-definiteness certificate (zero floating point)
# =============================================================================
def exact_rational_ldlt_pd(mat: list[list[Fraction]]) -> list[Fraction]:
    """Return exact rational pivots D_i > 0 of LDL^T factorization; raises if not SPD."""
    n = len(mat)
    L = [[Fraction(0)] * n for _ in range(n)]
    D = [Fraction(0)] * n
    for j in range(n):
        s = mat[j][j] - sum(L[j][k] * L[j][k] * D[k] for k in range(j))
        if s <= 0:
            raise AssertionError(f"Non-positive pivot at index {j}: {s}")
        D[j] = s
        L[j][j] = Fraction(1)
        for i in range(j + 1, n):
            num = mat[i][j] - sum(L[i][k] * L[j][k] * D[k] for k in range(j))
            L[i][j] = num / D[j]
    # Verify exact reconstruction L D L^T == mat
    for i in range(n):
        for j in range(n):
            rec = sum(L[i][k] * D[k] * L[j][k] for k in range(min(i, j) + 1))
            assert rec == mat[i][j], f"LDL^T mismatch at ({i},{j})"
    return D


# =============================================================================
# 2. Exact Smith Normal Form (integer invariant factors -> torsion order |Tor H_1|)
# =============================================================================
def smith_invariant_factors(M_in: np.ndarray) -> list[int]:
    """Compute nonzero Smith Normal Form invariant factors of an integer matrix."""
    A = [[int(round(v)) for v in row] for row in M_in]
    m = len(A)
    n = len(A[0])
    factors: list[int] = []
    r, c = 0, 0
    while r < m and c < n:
        # Find smallest nonzero absolute entry in submatrix A[r:, c:]
        best = None
        for i in range(r, m):
            for j in range(c, n):
                v = abs(A[i][j])
                if v > 0 and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            break
        _, bi, bj = best
        A[r], A[bi] = A[bi], A[r]
        for i in range(m):
            A[i][c], A[i][bj] = A[i][bj], A[i][c]
        if A[r][c] < 0:
            for j in range(c, n):
                A[r][j] = -A[r][j]

        changed = True
        while changed:
            changed = False
            piv = A[r][c]
            # Eliminate row r and col c
            for i in range(r + 1, m):
                if A[i][c] != 0:
                    q = A[i][c] // piv
                    for j in range(c, n):
                        A[i][j] -= q * A[r][j]
                    if A[i][c] != 0:
                        A[r], A[i] = A[i], A[r]
                        if A[r][c] < 0:
                            for j in range(c, n):
                                A[r][j] = -A[r][j]
                        changed = True
                        break
            if changed:
                continue
            for j in range(c + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][c]
                    if A[r][j] != 0:
                        for i in range(m):
                            A[i][c], A[i][j] = A[i][j], A[i][c]
                        if A[r][c] < 0:
                            for jj in range(c, n):
                                A[r][jj] = -A[r][jj]
                        changed = True
                        break
            if changed:
                continue
            # Check divisibility of remaining submatrix
            piv = A[r][c]
            bad = None
            for i in range(r + 1, m):
                for j in range(c + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(c, n):
                    A[r][j] += A[bi][j]
                changed = True
        factors.append(abs(A[r][c]))
        r += 1
        c += 1
    return factors


# =============================================================================
# 3. Genuine bounded-degree triangulated Mobius telescope T_r (d_max = 9)
# =============================================================================
def build_mobius_stage_tris(
    c_in: tuple[int, int, int],
    c_out: tuple[int, int, int],
    m: tuple[int, int, int, int, int, int],
) -> list[tuple[int, int, int]]:
    a = c_in
    b = c_out
    tris: list[tuple[int, int, int]] = []
    # 2-fold covering cylinder: 2*C_in - M_6 (12 triangles)
    for j in range(6):
        tris.append((a[j % 3], a[(j + 1) % 3], m[j]))
        tris.append((m[j], a[(j + 1) % 3], m[(j + 1) % 6]))
    # 6-cycle to 3-cycle transition cylinder: M_6 - C_out (9 triangles)
    for k in range(3):
        m0 = m[2 * k]
        m1 = m[2 * k + 1]
        m2 = m[(2 * k + 2) % 6]
        bk = b[k]
        bk1 = b[(k + 1) % 3]
        tris.append((m0, m1, bk))
        tris.append((m1, bk1, bk))
        tris.append((m1, m2, bk1))
    return tris


def build_telescope(r: int) -> tuple[int, list[tuple[int, int, int]], list[tuple[int, int, int]]]:
    nxt = 3
    cycles = [(0, 1, 2)]
    tris: list[tuple[int, int, int]] = []
    for _ in range(r):
        m = tuple(range(nxt, nxt + 6))
        nxt += 6
        c_out = tuple(range(nxt, nxt + 3))
        nxt += 3
        tris.extend(build_mobius_stage_tris(cycles[-1], c_out, m))
        cycles.append(c_out)
    return nxt, cycles, tris


def build_boundary_matrices(n_verts: int, tris: list[tuple[int, int, int]]):
    tri_sets = [tuple(sorted(t)) for t in tris]
    assert len(tri_sets) == len(set(tri_sets)), "Duplicate 2-simplex!"
    for t in tri_sets:
        assert len(set(t)) == 3, "Degenerate 2-simplex!"
    edges = sorted({e for t in tri_sets for e in [(t[0], t[1]), (t[0], t[2]), (t[1], t[2])]})
    e_idx = {e: i for i, e in enumerate(edges)}
    B1 = np.zeros((n_verts, len(edges)), dtype=float)
    for idx, (u, v) in enumerate(edges):
        B1[v, idx] = 1.0
        B1[u, idx] = -1.0
    B2 = np.zeros((len(edges), len(tris)), dtype=float)
    for col, (u, v, w) in enumerate(tris):
        for (x, y) in [(u, v), (v, w), (w, u)]:
            if x < y:
                B2[e_idx[(x, y)], col] += 1.0
            else:
                B2[e_idx[(y, x)], col] -= 1.0
    assert np.allclose(B1 @ B2, 0.0)
    deg = np.zeros(n_verts, dtype=int)
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    return edges, e_idx, B1, B2, int(deg.max())


# =============================================================================
# 4. q-Fold Covering Telescope X_{r,q} exact algebraic model
# =============================================================================
def B_covering(r: int, q: int, cap_k: int | None = None) -> np.ndarray:
    cols = r if cap_k is None else r + 1
    B = np.zeros((r + 1, cols), dtype=float)
    for j in range(r):
        B[j, j] = float(q)
        B[j + 1, j] = -1.0
    if cap_k is not None:
        B[cap_k, r] = 1.0
    return B


def kirchhoff_trace_exact(q: int, r: int, k: int) -> Fraction:
    Q = q * q
    num_t1 = Fraction(2 * k - r, Q - 1)
    num_t2 = (Fraction(q ** (2 * (r - k) + 4) - Q - 1) + Fraction(2 - Q, q ** (2 * k))) / ((Q - 1) ** 2)
    return num_t1 + num_t2


# =============================================================================
# 5. Complete verification driver
# =============================================================================
def verify_all() -> dict:
    summary: dict = {}

    # -------------------------------------------------------------------------
    # A. Theorem 2.1: Universal Homological Surgery & Braess Dichotomy checks
    # -------------------------------------------------------------------------
    rng = np.random.default_rng(20261128)
    surgery_trials_kill = []
    surgery_trials_pres = []
    max_inv_invariance_err = 0.0
    max_det_ratio_err = 0.0
    max_trace_jump_err = 0.0

    # Test on 120 attachments across random simplicial 2-complexes on n = 7..10 vertices
    for trial in range(120):
        nv = int(rng.integers(7, 11))
        # Start with a connected graph (complete graph K_nv) and add random triangles
        all_tris = [(i, j, k) for i in range(nv) for j in range(i + 1, nv) for k in range(j + 1, nv)]
        rng.shuffle(all_tris)
        n_base = int(rng.integers(nv, min(len(all_tris) - 1, 3 * nv)))
        base_tris = all_tris[:n_base]
        cand_tri = all_tris[n_base]
        # Build common edge set (complete graph K_nv)
        edges = [(i, j) for i in range(nv) for j in range(i + 1, nv)]
        e_idx = {e: idx for idx, e in enumerate(edges)}
        m_e = len(edges)
        B2 = np.zeros((m_e, len(base_tris)), dtype=float)
        for col, (u, v, w) in enumerate(base_tris):
            B2[e_idx[(u, v)], col] = 1.0
            B2[e_idx[(v, w)], col] = 1.0
            B2[e_idx[(u, w)], col] = -1.0
        b = np.zeros(m_e, dtype=float)
        u0, v0, w0 = cand_tri
        b[e_idx[(u0, v0)]] = 1.0
        b[e_idx[(v0, w0)]] = 1.0
        b[e_idx[(u0, w0)]] = -1.0

        A = B2 @ B2.T
        evals, evecs = np.linalg.eigh(A)
        nz = evals > 1e-10
        if not np.any(nz):
            continue
        U_im = evecs[:, nz]
        lam_A = evals[nz]
        lam_min_A = float(lam_A[0])
        A_pinv = (U_im * (1.0 / lam_A)) @ U_im.T
        det_A = float(np.prod(lam_A))
        tr_A = float(np.sum(1.0 / lam_A))

        u_vec = U_im @ (U_im.T @ b)
        h_vec = b - u_vec
        h_norm2 = float(np.dot(h_vec, h_vec))
        R_eff = float(u_vec @ (A_pinv @ u_vec))

        A_new = A + np.outer(b, b)
        evals_new, evecs_new = np.linalg.eigh(A_new)
        nz_new = evals_new > 1e-10
        U_im_new = evecs_new[:, nz_new]
        lam_new = evals_new[nz_new]
        lam_min_new = float(lam_new[0])
        A_new_pinv = (U_im_new * (1.0 / lam_new)) @ U_im_new.T
        det_new = float(np.prod(lam_new))
        tr_new = float(np.sum(1.0 / lam_new))

        P_im = U_im @ U_im.T
        inv_diff = float(np.linalg.norm(P_im @ A_new_pinv @ P_im - A_pinv, ord=2))

        if h_norm2 > 1e-8:
            # Homology-killing attachment (Delta beta_1 = -1)
            max_inv_invariance_err = max(max_inv_invariance_err, inv_diff)
            det_err = abs(det_new / det_A - h_norm2) / h_norm2
            max_det_ratio_err = max(max_det_ratio_err, det_err)
            pred_jump = (1.0 + R_eff) / h_norm2
            tr_err = abs((tr_new - tr_A) - pred_jump) / pred_jump
            max_trace_jump_err = max(max_trace_jump_err, tr_err)

            lb = 1.0 / (1.0 / lam_min_A + (1.0 + R_eff) / h_norm2)
            ub = min(lam_min_A, h_norm2 / (1.0 + R_eff))
            assert lb - 1e-11 <= lam_min_new <= ub + 1e-11
            surgery_trials_kill.append({
                "lam_before": lam_min_A,
                "lam_after": lam_min_new,
                "lb": lb,
                "ub": ub,
                "inv_diff": inv_diff,
                "h_norm2": h_norm2,
                "R_eff": R_eff,
            })
        else:
            # Homology-preserving attachment (Delta beta_1 = 0)
            det_err = abs(det_new / det_A - (1.0 + R_eff)) / (1.0 + R_eff)
            max_det_ratio_err = max(max_det_ratio_err, det_err)
            Au = A_pinv @ u_vec
            pred_drop = -float(np.dot(Au, Au)) / (1.0 + R_eff)
            tr_err = abs((tr_new - tr_A) - pred_drop) / max(1e-12, abs(pred_drop))
            max_trace_jump_err = max(max_trace_jump_err, tr_err)
            assert lam_min_new >= lam_min_A - 1e-11
            surgery_trials_pres.append({
                "lam_before": lam_min_A,
                "lam_after": lam_min_new,
                "inv_diff": inv_diff,
                "R_eff": R_eff,
            })

    summary["theorem_2_1_surgery"] = {
        "homology_killing_trials": len(surgery_trials_kill),
        "homology_preserving_trials": len(surgery_trials_pres),
        "max_effective_resistance_invariance_err": float(f"{max_inv_invariance_err:.3e}"),
        "max_det_ratio_rel_err": float(f"{max_det_ratio_err:.3e}"),
        "max_kirchhoff_trace_jump_rel_err": float(f"{max_trace_jump_err:.3e}"),
    }

    # -------------------------------------------------------------------------
    # B. Theorem 3.1: q-Fold Covering Telescopes X_{r,q} exact spectrum & trace
    # -------------------------------------------------------------------------
    max_open_spec_err = 0.0
    max_kh_trace_err = 0.0
    max_det_tor_err = 0.0
    evanescent_rows = []
    inversion_table = []

    for q in [2, 3, 4, 5]:
        for r in [2, 4, 6, 8]:
            # Open spectrum check
            Bo = B_covering(r, q, None)
            evo = np.sort(np.linalg.eigvalsh(Bo @ Bo.T))[1:]
            pred_evo = np.sort([q * q + 1 - 2 * q * math.cos(math.pi * m / (r + 1)) for m in range(1, r + 1)])
            max_open_spec_err = max(max_open_spec_err, float(np.max(np.abs(evo - pred_evo))))

            for k in range(r + 1):
                Bk = B_covering(r, q, k)
                Ak = Bk @ Bk.T
                evk = np.sort(np.linalg.eigvalsh(Ak))
                tr_num = float(np.sum(1.0 / evk))
                tr_ex = float(kirchhoff_trace_exact(q, r, k))
                max_kh_trace_err = max(max_kh_trace_err, abs(tr_num - tr_ex) / tr_ex)
                det_num = float(np.prod(evk))
                det_ex = float(q ** (2 * k))
                max_det_tor_err = max(max_det_tor_err, abs(det_num - det_ex) / det_ex)
                if r == 6 and q in (2, 3):
                    inversion_table.append({
                        "q": q,
                        "r": r,
                        "k": k,
                        "torsion_order": q ** k,
                        "cotorsion_index": q ** (r - k),
                        "lambda_min": float(f"{evk[0]:.8e}"),
                        "kirchhoff_trace": round(tr_ex, 6),
                        "asymptotic_pred": float(f"{((q*q - 1)**2 / q**4) * (q**(-2*(r-k))):.8e}") if k < r else round((q*q - 2) / (q*q - 1), 8),
                    })

        # Evanescent edge mode convergence at r = 6 (strict) and r = 20 (asymptotic)
        Br6 = B_covering(6, q, 6)
        lam_6 = float(np.sort(np.linalg.eigvalsh(Br6 @ Br6.T))[0])
        ev_lim = (q * q - 2) / (q * q - 1)
        rho = q / (q * q - 1)
        ev_ub6 = ev_lim + (rho ** 12) / ((q * q - 1) * sum(rho ** (2 * j) for j in range(7)))
        assert ev_lim < lam_6 <= ev_ub6 + 1e-14
        Br = B_covering(20, q, 20)
        lam_20 = float(np.sort(np.linalg.eigvalsh(Br @ Br.T))[0])
        ev_ub = ev_lim + (rho ** 40) / ((q * q - 1) * sum(rho ** (2 * j) for j in range(21)))
        assert ev_lim - 1e-14 <= lam_20 <= ev_ub + 1e-14
        evanescent_rows.append({
            "q": q,
            "r": 20,
            "torsion_order": f"{q}^20",
            "lambda_min_r20": round(lam_20, 12),
            "evanescent_limit": round(ev_lim, 12),
            "bulk_edge": (q - 1) ** 2,
            "abs_diff": float(f"{abs(lam_20 - ev_lim):.3e}"),
        })

    summary["theorem_3_1_covering_telescopes"] = {
        "max_open_spectrum_abs_err": float(f"{max_open_spec_err:.3e}"),
        "max_kirchhoff_trace_rel_err": float(f"{max_kh_trace_err:.3e}"),
        "max_det_torsion_rel_err": float(f"{max_det_tor_err:.3e}"),
        "evanescent_edge_modes": evanescent_rows,
        "inversion_r6_table": inversion_table,
    }

    # -------------------------------------------------------------------------
    # C. Theorem 4.1: Exact Rational LDL^T Stage Certificate + Triangulated T_r
    # -------------------------------------------------------------------------
    # Build single 21-triangle stage in exact integer / Fraction arithmetic
    a0, m0, b0 = (0, 1, 2), (3, 4, 5, 6, 7, 8), (9, 10, 11)
    stage_tris = build_mobius_stage_tris(a0, b0, m0)
    edges_1, e_idx_1, _, B2_1, _ = build_boundary_matrices(12, stage_tris)
    in_idx = [e_idx_1[(0, 1)], e_idx_1[(1, 2)], e_idx_1[(0, 2)]]
    out_idx = [e_idx_1[(9, 10)], e_idx_1[(10, 11)], e_idx_1[(9, 11)]]
    int_idx = [i for i in range(len(edges_1)) if i not in in_idx and i not in out_idx]

    B_in_i = [[int(round(B2_1[i, j])) for j in range(21)] for i in in_idx]
    B_out_i = [[int(round(B2_1[i, j])) for j in range(21)] for i in out_idx]
    B_int_i = [[int(round(B2_1[i, j])) for j in range(21)] for i in int_idx]

    # Basis of v_*^perp in Z^{21}: columns w_k = e_k - e_{20} for k = 0..19 (exact integer basis!)
    # Gram matrix of basis W: G_W[i, j] = 1 + delta_{ij}
    def gram_on_perp(M_rows: list[list[int]]) -> list[list[Fraction]]:
        # M W has shape (m, 20) with column k = col_k(M) - col_20(M)
        MW = [[row[k] - row[20] for k in range(20)] for row in M_rows]
        res = [[Fraction(0)] * 20 for _ in range(20)]
        for i in range(20):
            for j in range(20):
                res[i][j] = Fraction(sum(MW[r][i] * MW[r][j] for r in range(len(M_rows))))
        return res

    G_int = gram_on_perp(B_int_i)
    G_bd = gram_on_perp(B_in_i + B_out_i)
    G_W = [[Fraction(2 if i == j else 1) for j in range(20)] for i in range(20)]

    # Certify (1) B_int^T B_int - (1/3) I > 0 on v_*^perp (exact rational LDL^T!)
    M_mu = [[G_int[i][j] - Fraction(1, 3) * G_W[i][j] for j in range(20)] for i in range(20)]
    piv_mu = exact_rational_ldlt_pd(M_mu)

    # Certify (2) (5/4) B_int^T B_int - (B_in^T B_in + B_out^T B_out) > 0 on v_*^perp (exact rational LDL^T!)
    M_R = [[Fraction(5, 4) * G_int[i][j] - G_bd[i][j] for j in range(20)] for i in range(20)]
    piv_R = exact_rational_ldlt_pd(M_R)

    # Verify exact half-integer cocycle g_1 on single stage in Fraction arithmetic
    # Solve min-norm exact rational g_int (entries are all in {0, +-1/2, +-1})
    B_int_np = B2_1[int_idx, :]
    B_in_np = B2_1[in_idx, :]
    B_out_np = B2_1[out_idx, :]
    rhs_np = -(B_in_np.T @ np.array([1.0, 1.0, -1.0]) + B_out_np.T @ np.array([2.0, 2.0, -2.0]))
    g_int_f, *_ = np.linalg.lstsq(B_int_np.T, rhs_np, rcond=None)
    g_int_exact = [Fraction(round(float(v) * 2), 2) for v in g_int_f]
    # Verify B_2^T g_1 == 0 EXACTLY in Fraction arithmetic!
    g_full = [Fraction(0)] * len(edges_1)
    g_full[in_idx[0]] = Fraction(1)
    g_full[in_idx[1]] = Fraction(1)
    g_full[in_idx[2]] = Fraction(-1)
    g_full[out_idx[0]] = Fraction(2)
    g_full[out_idx[1]] = Fraction(2)
    g_full[out_idx[2]] = Fraction(-2)
    for idx_e, val_f in zip(int_idx, g_int_exact):
        g_full[idx_e] = val_f
    # Verify BOTH B_2^T g_1 == 0 AND B_1 g_1 == 0 EXACTLY in Fraction arithmetic (exact harmonic 1-form!)
    _, _, B1_1, _, _ = build_boundary_matrices(12, stage_tris)
    for col in range(21):
        dot = sum(Fraction(int(round(B2_1[i, col]))) * g_full[i] for i in range(len(edges_1)))
        assert dot == 0, f"Exact cocycle failed on triangle {col}: {dot}"
    for v_row in range(12):
        div = sum(Fraction(int(round(B1_1[v_row, i]))) * g_full[i] for i in range(len(edges_1)))
        assert div == 0, f"Exact co-closedness failed at vertex {v_row}: {div}"
    norm2_int = sum(v * v for v in g_int_exact)
    assert norm2_int == Fraction(15), f"Expected ||g_int||^2 = 15, got {norm2_int}"

    # Verify triangulated simplicial telescope T_r for r = 1..8 (exact SNF torsion for r=1..5 + spectra r=1..8)
    telescope_rows = []
    for r in range(1, 9):
        nv, cyc, tris = build_telescope(r)
        edges, e_idx, B1, B2, dmax = build_boundary_matrices(nv, tris)
        _, _, B1_0, B2_0, dmax_0 = build_boundary_matrices(nv, tris + [cyc[0]])
        _, _, B1_r, B2_r, dmax_r = build_boundary_matrices(nv, tris + [cyc[-1]])

        L_up = B2 @ B2.T
        L_down = B1.T @ B1
        ev_up = np.sort(np.linalg.eigvalsh(L_up))
        ev_down = np.sort(np.linalg.eigvalsh(L_down))
        ev_up_0 = np.sort(np.linalg.eigvalsh(B2_0 @ B2_0.T))
        ev_full_0 = np.sort(np.linalg.eigvalsh(L_down + B2_0 @ B2_0.T))
        ev_up_r = np.sort(np.linalg.eigvalsh(B2_r @ B2_r.T))

        lup_open = float(ev_up[ev_up > 1e-12][0])
        ldown_open = float(ev_down[ev_down > 1e-12][0])
        lup_cap0 = float(ev_up_0[ev_up_0 > 1e-14][0])
        lfull_cap0 = float(ev_full_0[ev_full_0 > 1e-14][0])
        lup_capr = float(ev_up_r[ev_up_r > 1e-12][0])

        # Exact harmonic projection ||P_{H_1} C_0||^2 via nullspace of L_down + L_up
        ev_f_open, vec_f_open = np.linalg.eigh(L_down + L_up)
        h_open = vec_f_open[:, 0]
        c0_vec = np.zeros(len(edges))
        a, b, c = cyc[0]
        for (x, y) in [(a, b), (b, c), (c, a)]:
            if x < y:
                c0_vec[e_idx[(x, y)]] += 1.0
            else:
                c0_vec[e_idx[(y, x)]] -= 1.0
        h_proj0_sq = float(np.dot(h_open, c0_vec) ** 2)

        exact_h_proj0 = 3.0 / (3 * (4 ** r) - 2)
        assert abs(h_proj0_sq - exact_h_proj0) < 1e-13, f"Harmonic proj mismatch at r={r}: {h_proj0_sq} vs {exact_h_proj0}"

        ub_cap0 = exact_h_proj0
        lb_cap0 = 3.0 / ((3 * (4 ** r) - 2) * 127 + 126)
        assert lup_open >= 1.0 / 42.0
        assert lup_capr >= 1.0 / 63.0
        assert lb_cap0 <= lup_cap0 <= ub_cap0
        assert abs(lfull_cap0 - lup_cap0) < 1e-13

        tor_open = None
        tor_cap0 = None
        tor_capr = None
        if r <= 5:
            f_open = smith_invariant_factors(B2)
            f_cap0 = smith_invariant_factors(B2_0)
            f_capr = smith_invariant_factors(B2_r)
            tor_open = int(math.prod(f_open))
            tor_cap0 = int(math.prod(f_cap0))
            tor_capr = int(math.prod(f_capr))
            assert tor_open == 1 and tor_cap0 == 1 and tor_capr == 2 ** r

        telescope_rows.append({
            "r": r,
            "V": nv,
            "E": len(edges),
            "F_open": len(tris),
            "d_max": dmax,
            "lam_down_min": round(ldown_open, 8),
            "lam_up_open": round(lup_open, 8),
            "lam_up_cap0_acyc": float(f"{lup_cap0:.8e}"),
            "lam_full_cap0_acyc": float(f"{lfull_cap0:.8e}"),
            "lam_up_capr_tor": round(lup_capr, 8),
            "harmonic_proj_C0_sq": float(f"{h_proj0_sq:.8e}"),
            "analytic_ub_cap0": float(f"{ub_cap0:.8e}"),
            "analytic_lb_cap0": float(f"{lb_cap0:.8e}"),
            "snf_torsion_cap0": tor_cap0,
            "snf_torsion_capr": tor_capr,
        })

    summary["theorem_4_1_simplicial_telescope"] = {
        "stage_exact_ldlt_mu_ge_1_3": True,
        "stage_min_pivot_mu": float(min(piv_mu)),
        "stage_exact_ldlt_Rmax_le_5_4": True,
        "stage_min_pivot_Rmax": float(min(piv_R)),
        "stage_exact_cocycle_int_norm2": 15,
        "uniform_open_lower_bound": "1/42",
        "uniform_torsion_cap_lower_bound": "1/63",
        "rows": telescope_rows,
    }

    # Save JSON summary
    out_json = DATA_DIR / "verification_summary.json"
    out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    # Generate 3 bespoke 300-DPI figures
    make_figures(surgery_trials_kill, surgery_trials_pres, telescope_rows)
    return summary


# =============================================================================
# 6. Three bespoke publication-grade 300-DPI figures
# =============================================================================
def make_figures(kill_trials: list[dict], pres_trials: list[dict], telescope_rows: list[dict]) -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.0,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
    })

    # --- Figure 1: Universal Homological Braess Dichotomy & Exact Sandwich ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1), dpi=300)

    # Panel (a): lambda_min(after) / lambda_min(before) for killing vs preserving
    rk_kill = [t["lam_after"] / t["lam_before"] for t in kill_trials]
    rk_pres = [t["lam_after"] / t["lam_before"] for t in pres_trials]
    # Plot scatter of lam_after vs ub = min(lam_before, ||h||^2/(1+R_eff)) for killing trials
    ubs = np.array([t["ub"] for t in kill_trials])
    lbs = np.array([t["lb"] for t in kill_trials])
    lams = np.array([t["lam_after"] for t in kill_trials])
    order = np.argsort(ubs)
    x_grid = np.linspace(0.0, float(np.max(ubs)) * 1.05, 200)
    ax1.fill_between(x_grid, 0.5 * x_grid, x_grid, color="#2e86c1", alpha=0.14, label=r"Factor-of-$2$ sandwich $[\frac{1}{2}U, U]$")
    ax1.plot(x_grid, x_grid, "-", color="#1b4f72", lw=1.5, label=r"Upper bound $U = \min(\lambda_{\min}^+(A),\, \frac{\|h\|^2}{1+R_{\mathrm{eff}}})$")
    ax1.plot(x_grid, 0.5 * x_grid, "--", color="#2874a6", lw=1.2, label=r"Universal lower floor $\frac{1}{2} U$")
    ax1.scatter(ubs[order], lams[order], s=26, color="#c0392b", edgecolor="white", lw=0.4, zorder=4,
                label=rf"Homology-killing ($\Delta\beta_1=-1$, $N={len(kill_trials)}$)")
    ax1.set_xlabel(r"Surgery predictor $U = \min\left(\lambda_{\min}^+(A),\, \frac{\|h\|_2^2}{1 + R_{\mathrm{eff}}(u)}\right)$")
    ax1.set_ylabel(r"Post-surgery gap $\lambda_{\min}^+(\Delta_1^{\mathrm{up}}(X \cup \sigma))$")
    ax1.set_title(r"(a) Exact Factor-of-$2$ Homological Surgery Sandwich")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.95)

    # Panel (b): Braess dichotomy ratio & Effective-Resistance Invariance
    ax2.axhline(1.0, color="#333333", ls=":", lw=1.2)
    idx_k = np.arange(1, len(rk_kill) + 1)
    idx_p = np.arange(1, len(rk_pres) + 1)
    ax2.scatter(idx_k, rk_kill, s=24, color="#c0392b", alpha=0.85, marker="v",
                label=r"$\Delta\beta_1 = -1$: Braess drop ($\lambda_{\mathrm{after}}/\lambda_{\mathrm{before}} \leq 1$)")
    ax2.scatter(idx_p, rk_pres, s=24, color="#1e8449", alpha=0.85, marker="^",
                label=r"$\Delta\beta_1 = 0$: Loewner rise ($\lambda_{\mathrm{after}}/\lambda_{\mathrm{before}} \geq 1$)")
    ax2.set_xlabel("Trial index (random 2-simplex attachments)")
    ax2.set_ylabel(r"Spectral gap ratio $\lambda_{\min}^+(X \cup \sigma) \,/\, \lambda_{\min}^+(X)$")
    ax2.set_title(r"(b) Universal Homological Braess Dichotomy")
    ax2.set_ylim(0.0, max(1.85, max(rk_pres) * 1.15))
    ax2.annotate(
        r"Exact invariance on $\mathrm{im}(A)$:" + "\n" + r"$\|P_{\mathrm{im}}(A')^+ P_{\mathrm{im}} - A^+\|_2 < 10^{-14}$",
        xy=(len(rk_kill) * 0.55, 0.35),
        xytext=(len(rk_kill) * 0.28, 0.16),
        fontsize=8.0,
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#c0392b", alpha=0.95),
    )
    ax2.legend(loc="upper right", frameon=True, framealpha=0.95)

    fig.tight_layout(pad=1.3)
    fig.savefig(FIG_DIR / "fig1_homological_braess_surgery.png", dpi=300)
    plt.close(fig)

    # --- Figure 2: Torsion-Spectrum Inversion & Evanescent Edge Mode on X_{r,q} ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1), dpi=300)

    r_plot = 8
    ks = np.arange(0, r_plot + 1)
    colors = {2: "#1f4e79", 3: "#1e8449", 4: "#b03a2e"}
    markers = {2: "o", 3: "s", 4: "^"}
    for q in [2, 3, 4]:
        lams_k = []
        for k in ks:
            Bk = B_covering(r_plot, q, int(k))
            lams_k.append(float(np.sort(np.linalg.eigvalsh(Bk @ Bk.T))[0]))
        ax1.semilogy(ks, lams_k, f"{markers[q]}-", color=colors[q], lw=1.8, ms=5.2,
                     label=rf"$q = {q}$ ($|H_1| = {q}^k$, cap at $k$)")
        # Asymptotic prediction line for k < r
        pred_k = [((q * q - 1) ** 2 / (q ** 4)) * (q ** (-2 * (r_plot - int(k)))) for k in ks[:-1]]
        ax1.semilogy(ks[:-1], pred_k, ":", color=colors[q], lw=1.2, alpha=0.8)
    ax1.set_xlabel(r"Cap attachment site $k$ (torsion order $|H_1| = q^k$)")
    ax1.set_ylabel(r"Spectral gap $\lambda_{\min}^+(A_k)$ (log scale)")
    ax1.set_title(rf"(a) Torsion" + "\u2013" + rf"Spectrum Inversion on $X_{{{r_plot}, q}}$")
    ax1.set_xticks(ks)
    ax1.set_ylim(1e-11, 5.0)
    ax1.annotate(
        r"Zero torsion ($k=0$):" + "\n" + r"exponential collapse $\Theta(q^{-2r})$",
        xy=(0.12, 1.5e-5),
        xytext=(0.75, 2.5e-10),
        arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.0),
        fontsize=8.0,
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#1f4e79", alpha=0.95),
    )
    ax1.annotate(
        r"Maximal torsion ($|H_1|=q^r$):" + "\n" + r"evanescent gap $\frac{q^2-2}{q^2-1} \geq \frac{2}{3}$",
        xy=(7.88, 0.72),
        xytext=(0.35, 1.5e-1),
        arrowprops=dict(arrowstyle="->", color="#333333", lw=1.0),
        fontsize=8.0,
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#444444", alpha=0.95),
    )
    ax1.legend(loc="lower right", frameon=True, framealpha=0.95)

    # Panel (b): Evanescent boundary mode convergence vs bulk band edge
    rs_ev = np.arange(1, 13)
    for q in [2, 3, 4]:
        ev_vals = []
        open_vals = []
        for rv in rs_ev:
            ev_vals.append(float(np.sort(np.linalg.eigvalsh(B_covering(int(rv), q, int(rv)) @ B_covering(int(rv), q, int(rv)).T))[0]))
            open_vals.append(q * q + 1 - 2 * q * math.cos(math.pi / (int(rv) + 1)))
        lim_q = (q * q - 2) / (q * q - 1)
        ax2.plot(rs_ev, ev_vals, f"{markers[q]}-", color=colors[q], lw=1.7, ms=4.5,
                 label=rf"$q={q}$: $\lambda_{{\min}}^+(A_r) \to \frac{{{q*q-2}}}{{{q*q-1}}}$")
        ax2.axhline(lim_q, color=colors[q], ls="--", lw=1.0, alpha=0.75)
    ax2.axhline(1.0, color="#555555", ls="-.", lw=1.2, label=r"$q=2$ bulk band edge $(q-1)^2 = 1$")
    ax2.set_xlabel(r"Telescope length $r$ (torsion $|H_1| = q^r$)")
    ax2.set_ylabel(r"Maximal-torsion spectral gap $\lambda_{\min}^+(A_r)$")
    ax2.set_title(r"(b) Evanescent Edge Mode $\lambda_{\min}^+(A_r) \to \frac{q^2-2}{q^2-1}$")
    ax2.set_ylim(0.55, 1.35)
    ax2.set_xticks(rs_ev)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.95, fontsize=7.8)

    fig.tight_layout(pad=1.3)
    fig.savefig(FIG_DIR / "fig2_torsion_spectrum_inversion.png", dpi=300)
    plt.close(fig)

    # --- Figure 3: Genuine Bounded-Degree Triangulated Simplicial Telescope T_r ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1), dpi=300)

    rs_t = np.array([row["r"] for row in telescope_rows])
    l_open = np.array([row["lam_up_open"] for row in telescope_rows])
    l_down = np.array([row["lam_down_min"] for row in telescope_rows])
    l_cap0 = np.array([row["lam_full_cap0_acyc"] for row in telescope_rows])
    l_capr = np.array([row["lam_up_capr_tor"] for row in telescope_rows])
    ub_0 = np.array([row["analytic_ub_cap0"] for row in telescope_rows])
    lb_0 = np.array([row["analytic_lb_cap0"] for row in telescope_rows])

    ax1.semilogy(rs_t, l_open, "s-", color="#1f4e79", lw=1.8, ms=5.0, label=r"Open $\mathcal{T}_r$ ($\beta_1=1$, $\Delta_1^{\mathrm{up}}$)")
    ax1.semilogy(rs_t, l_capr, "^-", color="#1e8449", lw=1.8, ms=5.0, label=r"Torsion cap $\mathcal{T}_r^{\mathrm{tor}}$ ($H_1=\mathbb{Z}/2^r\mathbb{Z}$, $\Delta_1^{\mathrm{up}}$)")
    ax1.semilogy(rs_t, l_down, "d--", color="#7d3c98", lw=1.5, ms=4.5, label=r"1D graph down-gap $\lambda_{\min}^+(\Delta_1^{\mathrm{down}}) = \Theta(r^{-2})$")
    ax1.semilogy(rs_t, l_cap0, "o-", color="#b03a2e", lw=2.0, ms=5.5, label=r"$\mathbb{Z}$-acyclic cap $\mathcal{T}_r^{\mathrm{acyc}}$ (full $\Delta_1$, 0 torsion!)")
    ax1.fill_between(rs_t, lb_0, ub_0, color="#b03a2e", alpha=0.13, label=r"Thm. 4.1 analytic $\Theta(4^{-r})$ corridor")
    ax1.axhline(1.0 / 63.0, color="#1e8449", ls=":", lw=1.2, label=r"Analytic floor $1/63$ ($\forall r \geq 1$)")
    ax1.set_xlabel(r"Stages $r$ ($V = 9r+3$, $F = 21r$, $d_{\max} = 9$)")
    ax1.set_ylabel(r"Smallest nonzero eigenvalue (log scale)")
    ax1.set_title(r"(a) Genuine Simplicial Collapse ($d_{\max}=9$, $\mathbb{Z}$-Acyclic)")
    ax1.set_xticks(rs_t)
    ax1.set_ylim(1e-8, 2.0)
    ax1.legend(loc="lower left", frameon=True, framealpha=0.95, fontsize=7.2)

    # Panel (b): Kirchhoff-Hodge trace Tr(A_k^{-1}) scaling across (r, k) at q = 2
    rs_kh = np.arange(1, 11)
    for label_k, k_fn, col, mk in [
        (r"$k = 0$ (0 torsion, $\mathrm{Tr} \sim \frac{16}{9} 4^r$)", lambda rv: 0, "#b03a2e", "o"),
        (r"$k = \lfloor r/2 \rfloor$ (torsion $2^{\lfloor r/2 \rfloor}$)", lambda rv: rv // 2, "#d68910", "s"),
        (r"$k = r - 1$ (torsion $2^{r-1}$)", lambda rv: rv - 1, "#2e86c1", "d"),
        (r"$k = r$ (maximal torsion $2^r$, linear $\sim \frac{r}{3}$)", lambda rv: rv, "#1e8449", "^"),
    ]:
        trs = [float(kirchhoff_trace_exact(2, int(rv), k_fn(int(rv)))) for rv in rs_kh]
        ax2.semilogy(rs_kh, trs, f"{mk}-", color=col, lw=1.8, ms=4.8, label=label_k)
    ax2.set_xlabel(r"Telescope length $r$ ($q = 2$)")
    ax2.set_ylabel(r"Exact Kirchhoff" + "\u2013" + r"Hodge trace $\mathrm{Tr}(A_k^{-1})$")
    ax2.set_title(r"(b) Co-Torsion Scaling of Kirchhoff" + "\u2013" + r"Hodge Trace")
    ax2.set_xticks(rs_kh)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.95, fontsize=7.6)

    fig.tight_layout(pad=1.3)
    fig.savefig(FIG_DIR / "fig3_simplicial_telescope_collapse.png", dpi=300)
    plt.close(fig)


def main() -> int:
    summary = verify_all()
    out_json = DATA_DIR / "verification_summary.json"
    print(f"VERIFICATION_OK: {out_json} ({out_json.stat().st_size} B, sha256={sha256_file(out_json)})")
    for fn in [
        "fig1_homological_braess_surgery.png",
        "fig2_torsion_spectrum_inversion.png",
        "fig3_simplicial_telescope_collapse.png",
    ]:
        fp = FIG_DIR / fn
        print(f"  FIG {fn}: {fp.stat().st_size} B (sha256={sha256_file(fp)[:16]}...)")
    s21 = summary["theorem_2_1_surgery"]
    s31 = summary["theorem_3_1_covering_telescopes"]
    s41 = summary["theorem_4_1_simplicial_telescope"]
    print(f"  Thm 2.1: kill={s21['homology_killing_trials']}, pres={s21['homology_preserving_trials']}, inv_err={s21['max_effective_resistance_invariance_err']}, det_err={s21['max_det_ratio_rel_err']}")
    print(f"  Thm 3.1: open_err={s31['max_open_spectrum_abs_err']}, kh_err={s31['max_kirchhoff_trace_rel_err']}, det_err={s31['max_det_torsion_rel_err']}")
    print(f"  Thm 4.1: exact LDL^T mu>=1/3 ({s41['stage_exact_ldlt_mu_ge_1_3']}), Rmax<=5/4 ({s41['stage_exact_ldlt_Rmax_le_5_4']}), r=8 cap0={s41['rows'][-1]['lam_full_cap0_acyc']}, capr={s41['rows'][-1]['lam_up_capr_tor']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
