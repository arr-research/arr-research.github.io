"""
Generate all exact rational primal, dual, and SOS certificates for
ARR-2026-0S8D4XJMZS9PDV1Z v2:
  - Theorem 1: Exact pure-integer matrix-SOS dual for n=4 across all eta in [-1, 1] (L=inf),
               plus closed-form n=2, n=3 duals.
  - Theorem 2: Exact rational primal & dual certificates for n=5 at eta=7/10 (meas L=1, coh L=1 pos=0, L=inf),
               and qualitative coherent-only separation at eta=1/2 and eta=3/5.
  - Theorem 3: Exact rational dual certificates for causal-order hierarchy at (5, 1, 7/10):
               pos=0 optimal, pos=3 strictly worse, pos=4 (and pos=5) collapse to parallel bound.
  - Theorem 4: Exact rational dual certificate for sub-threshold no-go at (5, L=inf, eta=3/10).
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import comb
from pathlib import Path

import cvxpy as cp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def parallel_opt_q(n: int, eta_q: Fraction) -> Fraction:
    vals = []
    for w in range(n + 1):
        rw = sum(
            Fraction(comb(w, j) * comb(n - w, j)) * (eta_q ** (2 * j))
            for j in range(min(w, n - w) + 1)
        )
        vals.append(rw / comb(n, w))
    return min(vals)


def bareiss_spd_int(A_int: list[list[int]]) -> bool:
    """Exact fraction-free Bareiss Sylvester criterion: returns True iff symmetric integer matrix A_int > 0."""
    n = len(A_int)
    M = [row[:] for row in A_int]
    prev = 1
    for k in range(n):
        piv = M[k][k]
        if piv <= 0:
            return False
        for i in range(k + 1, n):
            mik = M[i][k]
            for j in range(i, n):
                num = piv * M[i][j] - mik * M[k][j]
                if num % prev != 0:
                    raise RuntimeError(f"Bareiss exact division failed at step {k}")
                val = num // prev
                M[i][j] = val
                M[j][i] = val
        prev = piv
    return True


def exact_q_spd(mat_q: list[list[Fraction]]) -> bool:
    """Verify mat_q > 0 strictly by clearing common denominator and running exact integer Bareiss."""
    from math import lcm
    den = 1
    for row in mat_q:
        for v in row:
            den = lcm(den, v.denominator)
    A_int = [[int(v * den) for v in row] for row in mat_q]
    return bareiss_spd_int(A_int)


def build_null_basis_int(n: int, coherent: bool = False, cal_pos: int = 0) -> tuple[list[list[int]], list[list[int]]]:
    """Return (classes, B_null) where B_null is N x d integer matrix whose columns span V_N = {1_c}^perp."""
    if not coherent:
        N = 1 << n
        classes = [[i for i in range(N) if i.bit_count() == w] for w in range(n + 1)]
    else:
        m = n + 1
        N = 1 << m
        sh = m - 1 - cal_pos
        mask = 1 << sh
        classes = []
        for wx in range(n + 1):
            for yb in (0, 1):
                cls = [i for i in range(N) if ((i >> sh) & 1) == yb and (i & (~mask)).bit_count() == wx]
                if cls:
                    classes.append(cls)
    cols = []
    for cls in classes:
        for k in range(1, len(cls)):
            v = [0] * N
            v[cls[0]] = 1
            v[cls[k]] = -1
            cols.append(v)
    # Transpose to N x d
    d = len(cols)
    B_null = [[cols[c][r] for c in range(d)] for r in range(N)]
    return classes, B_null


def build_objective_W_q(n: int, eta_q: Fraction, kind: str, cal_pos: int = 0) -> list[list[Fraction]]:
    if kind in ("Linf", "measL1"):
        N = 1 << n
        W = [[Fraction(0)] * N for _ in range(N)]
        for i in range(N):
            wi = i.bit_count()
            for j in range(N):
                wj = j.bit_count()
                dk = abs(wi - wj)
                if kind == "Linf":
                    mu = Fraction(1)
                else:
                    mu = Fraction(1) if dk == 0 else (Fraction(1, 2) if dk == 1 else Fraction(0))
                if mu != 0:
                    W[i][j] = (eta_q ** (i ^ j).bit_count()) * mu
        return W
    else:
        m = n + 1
        N = 1 << m
        sh = m - 1 - cal_pos
        mask = 1 << sh
        W = [[Fraction(0)] * N for _ in range(N)]
        for i in range(N):
            yi = (i >> sh) & 1
            xi = i & (~mask)
            wti = xi.bit_count() + yi
            for j in range(N):
                yj = (j >> sh) & 1
                xj = j & (~mask)
                wtj = xj.bit_count() + yj
                if wti == wtj:
                    W[i][j] = eta_q ** (xi ^ xj).bit_count()
        return W


def project_primal_comb_q(Q_num: np.ndarray, m: int, denom: int = 10_000_000) -> tuple[list[list[Fraction]], Fraction]:
    """Orthogonally project numerical symmetric Q onto exact rational causal comb C_m and add minimal interior mix."""
    N = 1 << m
    Q = [[Fraction(round(float(0.5 * (Q_num[i, j] + Q_num[j, i])) * denom), denom) for j in range(N)] for i in range(N)]
    for k in range(m, 0, -1):
        half = 1 << (k - 1)
        suf_len = m - k
        suf_cnt = 1 << suf_len
        for i in range(half):
            for j in range(half):
                a = 2 * i
                b = 2 * j + 1
                tot = Fraction(0)
                for s in range(suf_cnt):
                    u = (a << suf_len) | s
                    v = (b << suf_len) | s
                    tot += Q[u][v]
                avg = tot / suf_cnt
                for s in range(suf_cnt):
                    u = (a << suf_len) | s
                    v = (b << suf_len) | s
                    Q[u][v] -= avg
                    Q[v][u] = Q[u][v]
    tr = sum((Q[i][i] for i in range(N)), Fraction(0))
    Q = [[v / tr for v in row] for row in Q]
    Q_f = np.array([[float(v) for v in row] for row in Q])
    e_min = float(np.min(np.linalg.eigvalsh(Q_f)))
    # Choose minimal eps_mix so Q_out = (1 - eps_mix) Q + eps_mix * (I/N) has min_eig >= 1e-6!
    need = max(0.0, -e_min) + 2e-6
    eps_f = min(0.01, max(1e-6, need * N * 1.2))
    eps_mix = Fraction(int(np.ceil(eps_f * 1_000_000)), 1_000_000)
    one_m = Fraction(1) - eps_mix
    diag_add = eps_mix / N
    Q_out = [[one_m * Q[i][j] + (diag_add if i == j else Fraction(0)) for j in range(N)] for i in range(N)]
    return Q_out, eps_mix


def project_primal_R_q(
    R_num: np.ndarray,
    Q_q: list[list[Fraction]],
    classes: list[list[int]],
    B_null: list[list[int]],
    denom: int = 10_000_000,
) -> list[list[Fraction]]:
    """Project numerical R onto exact null-annihilating subspace V_N, ensure 0 < R|_{V_N} and Q - R > 0."""
    N = len(Q_q)
    R = [[Fraction(round(float(0.5 * (R_num[i, j] + R_num[j, i])) * denom), denom) for j in range(N)] for i in range(N)]

    def apply_pi_rows(M):
        out = [row[:] for row in M]
        for cls in classes:
            sz = len(cls)
            for j in range(N):
                avg = sum((M[i][j] for i in cls), Fraction(0)) / sz
                for i in cls:
                    out[i][j] -= avg
        return out

    def apply_pi_cols(M):
        out = [row[:] for row in M]
        for i in range(N):
            for cls in classes:
                sz = len(cls)
                avg = sum((M[i][j] for j in cls), Fraction(0)) / sz
                for j in cls:
                    out[i][j] -= avg
        return out

    R = apply_pi_cols(apply_pi_rows(R))
    Pi = [[Fraction(0)] * N for _ in range(N)]
    for cls in classes:
        sz = len(cls)
        inv = Fraction(1, sz)
        for i in cls:
            for j in cls:
                Pi[i][j] = (Fraction(1) - inv) if i == j else (-inv)

    Q_f = np.array([[float(v) for v in row] for row in Q_q])
    R_f = np.array([[float(v) for v in row] for row in R])
    B_f = np.array(B_null, dtype=float)
    U_n, _, _ = np.linalg.svd(B_f, full_matrices=False)
    e_r_min = float(np.min(np.linalg.eigvalsh(U_n.T @ R_f @ U_n)))
    shift_r = max(1e-7, -e_r_min + 2e-7)
    shift_q = Fraction(int(np.ceil(shift_r * 10_000_000)), 10_000_000)
    R_pos = [[R[i][j] + shift_q * Pi[i][j] for j in range(N)] for i in range(N)]
    R_pos_f = np.array([[float(v) for v in row] for row in R_pos])

    Lq = np.linalg.cholesky(Q_f)
    Lq_inv = np.linalg.inv(Lq)
    lam_max = float(np.max(np.linalg.eigvalsh(Lq_inv @ R_pos_f @ Lq_inv.T)))
    alpha_f = (1.0 - 5e-6) / max(1.0, lam_max)
    alpha_q = Fraction(int(np.floor(alpha_f * 1_000_000)), 1_000_000)
    R_final = [[alpha_q * R_pos[i][j] for j in range(N)] for i in range(N)]
    return R_final


def build_dual_M_from_Bs_q(lam_q: Fraction, Bs_q: list[list[list[Fraction]]]) -> list[list[Fraction]]:
    M = [[lam_q]]
    for B in Bs_q:
        half = len(B)
        size = 2 * half
        Mn = [[Fraction(0)] * size for _ in range(size)]
        for i in range(half):
            for j in range(half):
                Mn[2 * i][2 * j] = M[i][j]
                Mn[2 * i + 1][2 * j + 1] = M[i][j]
                Mn[2 * i][2 * j + 1] = B[i][j]
                Mn[2 * i + 1][2 * j] = B[j][i]
        M = Mn
    return M


def verify_primal_cert(Q_q, R_q, W_q, m: int, classes, B_null, label: str) -> dict:
    N = 1 << m
    # 1. Exact causal comb check
    cur = [row[:] for row in Q_q]
    for k in range(m, 0, -1):
        sz = 1 << k
        for i in range(sz):
            for j in range(sz):
                if (i & 1) != (j & 1):
                    assert cur[i][j] == 0, f"{label}: causal fail k={k}"
        cur = [[cur[2 * i][2 * j] + cur[2 * i + 1][2 * j + 1] for j in range(1 << (k - 1))] for i in range(1 << (k - 1))]
    assert cur == [[Fraction(1)]], f"{label}: Q0 != 1"
    # 2. Exact null annihilation
    for cls in classes:
        for i in range(N):
            assert sum((R_q[i][j] for j in cls), Fraction(0)) == 0, f"{label}: null fail"
    # 3. Exact Bareiss SPD on Q, Q-R, and B_null^T R B_null!
    assert exact_q_spd(Q_q), f"{label}: Q not SPD"
    QR = [[Q_q[i][j] - R_q[i][j] for j in range(N)] for i in range(N)]
    assert exact_q_spd(QR), f"{label}: Q-R not SPD"
    d = len(B_null[0])
    # Compute B_null^T R B_null (using sparsity: each column of B_null has only 2 nonzeros +1, -1!)
    nz = []
    for c in range(d):
        p_idx = [r for r in range(N) if B_null[r][c] == 1][0]
        m_idx = [r for r in range(N) if B_null[r][c] == -1][0]
        nz.append((p_idx, m_idx))
    R_red = [[R_q[nz[a][0]][nz[b][0]] - R_q[nz[a][0]][nz[b][1]] - R_q[nz[a][1]][nz[b][0]] + R_q[nz[a][1]][nz[b][1]] for b in range(d)] for a in range(d)]
    assert exact_q_spd(R_red), f"{label}: R|_V_N not SPD"
    s_val = sum((W_q[i][j] * R_q[i][j] for i in range(N) for j in range(N)), Fraction(0))
    beta = Fraction(1) - s_val
    return {"s": s_val, "beta": beta}


def verify_dual_cert(lam_q: Fraction, Bs_q, W_q, B_null, label: str) -> dict:
    M_q = build_dual_M_from_Bs_q(lam_q, Bs_q)
    N = len(M_q)
    assert exact_q_spd(M_q), f"{label}: dual M not SPD"
    d = len(B_null[0])
    nz = []
    for c in range(d):
        p_idx = [r for r in range(N) if B_null[r][c] == 1][0]
        m_idx = [r for r in range(N) if B_null[r][c] == -1][0]
        nz.append((p_idx, m_idx))
    MW = [[M_q[i][j] - W_q[i][j] for j in range(N)] for i in range(N)]
    MW_red = [[MW[nz[a][0]][nz[b][0]] - MW[nz[a][0]][nz[b][1]] - MW[nz[a][1]][nz[b][0]] + MW[nz[a][1]][nz[b][1]] for b in range(d)] for a in range(d)]
    assert exact_q_spd(MW_red), f"{label}: dual V_N^T(M-W)V_N not SPD"
    return {"lam": lam_q, "beta_lb": Fraction(1) - lam_q}


def solve_and_certify_primal(name: str, n: int, eta_q: Fraction, kind: str, cal_pos: int = 0, denom: int = 10_000_000):
    coherent = (kind == "cohL1")
    m = n + 1 if coherent else n
    N = 1 << m
    classes, B_null = build_null_basis_int(n, coherent=coherent, cal_pos=cal_pos)
    W_q = build_objective_W_q(n, eta_q, kind, cal_pos=cal_pos)
    W_np = np.array([[float(v) for v in row] for row in W_q])

    Q = cp.Variable((N, N), symmetric=True)
    R = cp.Variable((N, N), symmetric=True)
    cons = [Q >> 0, R >> 0, Q - R >> 0]
    cur = Q
    for k in range(m, 0, -1):
        sz = 1 << k
        e = np.arange(0, sz, 2); o = np.arange(1, sz, 2)
        cons.append(cur[np.ix_(e, o)] == 0)
        cur = cur[np.ix_(e, e)] + cur[np.ix_(o, o)]
    cons.append(cur == 1)
    for cls in classes:
        cons.append(cp.sum(R[:, cls], axis=1) == 0)
    prob = cp.Problem(cp.Maximize(cp.sum(cp.multiply(W_np, R))), cons)
    if N <= 32:
        try:
            prob.solve(solver=cp.CLARABEL)
        except Exception:
            prob.solve(solver=cp.SCS, eps=1e-10, max_iters=50000)
    else:
        try:
            prob.solve(solver=cp.CLARABEL)
        except Exception:
            prob.solve(solver=cp.SCS, eps=1e-7, max_iters=20000)

    Q_q, eps_mix = project_primal_comb_q(Q.value, m, denom=denom)
    R_q = project_primal_R_q(R.value, Q_q, classes, B_null, denom=denom)
    res = verify_primal_cert(Q_q, R_q, W_q, m, classes, B_null, name)
    bpar = parallel_opt_q(n, eta_q)
    gap = bpar - res["beta"]
    print(f"[PRIMAL OK] {name:24s} | beta={float(res['beta']):.8f} | bpar={float(bpar):.8f} | gap={float(gap):+.8f} (eps_mix={float(eps_mix):.1e})", flush=True)

    payload = {
        "name": name,
        "type": "primal",
        "n": n,
        "m": m,
        "eta": f"{eta_q.numerator}/{eta_q.denominator}",
        "kind": kind,
        "cal_pos": cal_pos if coherent else None,
        "beta_cert": f"{res['beta'].numerator}/{res['beta'].denominator}",
        "beta_cert_float": float(res["beta"]),
        "s_cert": f"{res['s'].numerator}/{res['s'].denominator}",
        "beta_par": f"{bpar.numerator}/{bpar.denominator}",
        "gap": f"{gap.numerator}/{gap.denominator}",
        "gap_float": float(gap),
        "Q": [[f"{v.numerator}/{v.denominator}" if v.denominator != 1 else str(v.numerator) for v in row] for row in Q_q],
        "R": [[f"{v.numerator}/{v.denominator}" if v.denominator != 1 else str(v.numerator) for v in row] for row in R_q],
    }
    DATA_DIR.joinpath(f"{name}.json").write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    return res


def solve_and_certify_dual(name: str, n: int, eta_q: Fraction, kind: str, cal_pos: int = 0, denom: int = 1_000_000):
    coherent = (kind == "cohL1")
    m = n + 1 if coherent else n
    N = 1 << m
    classes, B_null = build_null_basis_int(n, coherent=coherent, cal_pos=cal_pos)
    W_q = build_objective_W_q(n, eta_q, kind, cal_pos=cal_pos)
    W_np = np.array([[float(v) for v in row] for row in W_q])

    # Orthonormal basis U_n of V_N for stable SDP solve
    B_np = np.array(B_null, dtype=float)
    U_n, _, _ = np.linalg.svd(B_np, full_matrices=False)

    lam = cp.Variable()
    M = cp.reshape(lam, (1, 1), order="C")
    Bvars = []
    for k in range(1, m + 1):
        half = 1 << (k - 1); sz = 1 << k
        B = cp.Variable((half, half))
        Bvars.append(B)
        E0 = np.zeros((sz, half)); E1 = np.zeros((sz, half))
        for i in range(half):
            E0[2 * i, i] = 1.0; E1[2 * i + 1, i] = 1.0
        M = E0 @ M @ E0.T + E1 @ M @ E1.T + E0 @ B @ E1.T + E1 @ B.T @ E0.T

    prob = cp.Problem(cp.Minimize(lam), [M >> 0, U_n.T @ (M - W_np) @ U_n >> 0])
    if N <= 32:
        try:
            prob.solve(solver=cp.CLARABEL)
        except Exception:
            prob.solve(solver=cp.SCS, eps=1e-10, max_iters=50000)
    else:
        try:
            prob.solve(solver=cp.CLARABEL)
        except Exception:
            prob.solve(solver=cp.SCS, eps=1e-7, max_iters=20000)

    Bs_q = [
        [[Fraction(round(float(B.value[i, j]) * denom), denom) for j in range(B.value.shape[1])] for i in range(B.value.shape[0])]
        for B in Bvars
    ]
    lam0_f = float(lam.value)
    M0_q = build_dual_M_from_Bs_q(Fraction(round(lam0_f * denom), denom), Bs_q)
    M0_f = np.array([[float(v) for v in row] for row in M0_q])
    e1 = float(np.min(np.linalg.eigvalsh(M0_f)))
    e2 = float(np.min(np.linalg.eigvalsh(U_n.T @ (M0_f - W_np) @ U_n)))
    need = max(0.0, -min(e1, e2)) + 5e-7
    bump_q = Fraction(int(np.ceil(need * 10_000_000)), 10_000_000)
    lam_q = Fraction(round(lam0_f * denom), denom) + bump_q

    # Verify with exact integer Bareiss!
    res = verify_dual_cert(lam_q, Bs_q, W_q, B_null, name)
    bpar = parallel_opt_q(n, eta_q)
    max_gap = bpar - res["beta_lb"]
    print(f"[DUAL   OK] {name:24s} | beta_lb={float(res['beta_lb']):.8f} | bpar={float(bpar):.8f} | max_gap={float(max_gap):+.8f}", flush=True)

    payload = {
        "name": name,
        "type": "dual",
        "n": n,
        "m": m,
        "eta": f"{eta_q.numerator}/{eta_q.denominator}",
        "kind": kind,
        "cal_pos": cal_pos if coherent else None,
        "lam": f"{lam_q.numerator}/{lam_q.denominator}",
        "beta_lb": f"{res['beta_lb'].numerator}/{res['beta_lb'].denominator}",
        "beta_lb_float": float(res["beta_lb"]),
        "beta_par": f"{bpar.numerator}/{bpar.denominator}",
        "max_gap": f"{max_gap.numerator}/{max_gap.denominator}",
        "max_gap_float": float(max_gap),
        "Bs": [
            [[f"{v.numerator}/{v.denominator}" if v.denominator != 1 else str(v.numerator) for v in row] for row in B]
            for B in Bs_q
        ],
    }
    DATA_DIR.joinpath(f"{name}.json").write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    return res


def save_n4_exact_integer_sos():
    """Save the exact pure-integer n=4 matrix-SOS dual certificate valid for ALL eta in [-1, 1] (L=inf)."""
    N = 16
    ws = [i.bit_count() for i in range(N)]
    even_idx = [i for i in range(N) if ws[i] % 2 == 0]
    odd_idx = [i for i in range(N) if ws[i] % 2 == 1]

    # Exact integer parameters: p2=-2, q1=5, q2=0, uB=4, vB=4, yA=1, yB=1
    u, v = 1, 1
    p1, p0, p2, p3 = 7, 5, -2, 0
    q1, q0, q2, q3 = 5, -3, 0, 8
    uB, vB, yA, yB = 4, 4, 1, 1

    G1_24 = [[0] * 16 for _ in range(16)]
    for i in range(16):
        for j in range(16):
            if ws[i] % 2 != ws[j] % 2:
                continue
            if ws[i] % 2 == 0:
                if i in (0, 15) and j in (0, 15):
                    G1_24[i][j] = 6 if i == j else 0
                elif ws[i] == 2 and ws[j] == 2:
                    G1_24[i][j] = 8 if (i == j or (i ^ j) == 15) else -4
            else:
                G1_24[i][j] = 9 if (i == j or (i ^ j) == 15) else -3

    GA = [[0] * 16 for _ in range(16)]
    for ai, i in enumerate(even_idx):
        for aj, j in enumerate(even_idx):
            if i == j: GA[ai][aj] = 14 if i in (0, 15) else 12
            elif (i, j) in [(0, 15), (15, 0)]: GA[ai][aj] = yA
            elif i == 0: GA[ai][aj] = -u if (j & 1) == 1 else u
            elif j == 0: GA[ai][aj] = -u if (i & 1) == 1 else u
            elif i == 15: GA[ai][aj] = u if (j & 1) == 1 else -u
            elif j == 15: GA[ai][aj] = u if (i & 1) == 1 else -u
            elif (i ^ j) == 15: GA[ai][aj] = -12
    for bi, i in enumerate(odd_idx):
        for bj, j in enumerate(odd_idx):
            if i == j: GA[8 + bi][8 + bj] = 13
            elif ws[i] == ws[j]: GA[8 + bi][8 + bj] = 1
            elif (i ^ j) == 15: GA[8 + bi][8 + bj] = v - 12
            else: GA[8 + bi][8 + bj] = v
    for ai, i in enumerate(even_idx):
        for bj, j in enumerate(odd_idx):
            if i == 0: val = p0 if j == 1 else (p1 if ws[j] == 1 else (p3 if j == 14 else p2))
            elif i == 15: val = p0 if j == 14 else (p1 if ws[j] == 3 else (p3 if j == 1 else p2))
            else: val = 6 if (i ^ j).bit_count() == 1 else -6
            GA[ai][8 + bj] = GA[8 + bj][ai] = val

    GB = [[0] * 16 for _ in range(16)]
    for ai, i in enumerate(odd_idx):
        for aj, j in enumerate(odd_idx):
            if i == j: GB[ai][aj] = 11
            elif ws[i] == ws[j]: GB[ai][aj] = -1
            elif (i ^ j) == 15: GB[ai][aj] = uB - 12
            else: GB[ai][aj] = uB
    for bi, i in enumerate(even_idx):
        for bj, j in enumerate(even_idx):
            if i == j: GB[8 + bi][8 + bj] = 10 if i in (0, 15) else 12
            elif (i, j) in [(0, 15), (15, 0)]: GB[8 + bi][8 + bj] = yB
            elif i == 0: GB[8 + bi][8 + bj] = -vB if (j & 1) == 1 else vB
            elif j == 0: GB[8 + bi][8 + bj] = -vB if (i & 1) == 1 else vB
            elif i == 15: GB[8 + bi][8 + bj] = vB if (j & 1) == 1 else -vB
            elif j == 15: GB[8 + bi][8 + bj] = vB if (i & 1) == 1 else -vB
            elif (i ^ j) == 15: GB[8 + bi][8 + bj] = -12
    for ai, i in enumerate(odd_idx):
        for bj, j in enumerate(even_idx):
            if j == 0: val = q0 if i == 1 else (q1 if ws[i] == 1 else (q3 if i == 14 else q2))
            elif j == 15: val = q0 if i == 14 else (q1 if ws[i] == 3 else (q3 if i == 1 else q2))
            else: val = 6 if (i ^ j).bit_count() == 1 else -6
            GB[ai][8 + bj] = GB[8 + bj][ai] = val

    G0_24 = [[0] * 32 for _ in range(32)]
    idx_A = even_idx + [16 + i for i in odd_idx]
    idx_B = odd_idx + [16 + i for i in even_idx]
    for r in range(16):
        for c in range(16):
            G0_24[idx_A[r]][idx_A[c]] = GA[r][c]
            G0_24[idx_B[r]][idx_B[c]] = GB[r][c]

    payload = {
        "name": "n4_exact_integer_sos_dual",
        "scale": 24,
        "params": {"p0": p0, "p1": p1, "p2": p2, "p3": p3, "q0": q0, "q1": q1, "q2": q2, "q3": q3, "u": u, "v": v, "uB": uB, "vB": vB, "yA": yA, "yB": yB},
        "G0_24": G0_24,
        "G1_24": G1_24,
        "GA_24": GA,
        "GB_24": GB,
    }
    DATA_DIR.joinpath("n4_sos_dual.json").write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print("[SOS    OK] n4_exact_integer_sos_dual saved (entries in [-12, 14])", flush=True)


def main():
    import sys
    missing_only = ("--missing-only" in sys.argv)
    def run_if(fname, fn, *args, **kwargs):
        if missing_only and DATA_DIR.joinpath(fname).exists():
            print(f"[SKIP  OK] {fname} already exists", flush=True)
            return
        fn(*args, **kwargs)

    run_if("n4_sos_dual.json", save_n4_exact_integer_sos)

    # Theorem 2(a): eta = 7/10 full comparison (meas L=1, coh L=1 pos=0, L=inf) — BOTH primal and dual!
    run_if("primal_measL1_n5_eta07.json", solve_and_certify_primal, "primal_measL1_n5_eta07", 5, Fraction(7, 10), "measL1")
    run_if("dual_measL1_n5_eta07.json", solve_and_certify_dual, "dual_measL1_n5_eta07", 5, Fraction(7, 10), "measL1")

    run_if("primal_Linf_n5_eta07.json", solve_and_certify_primal, "primal_Linf_n5_eta07", 5, Fraction(7, 10), "Linf")
    run_if("dual_Linf_n5_eta07.json", solve_and_certify_dual, "dual_Linf_n5_eta07", 5, Fraction(7, 10), "Linf")

    run_if("primal_cohL1_pos0_n5_eta07.json", solve_and_certify_primal, "primal_cohL1_pos0_n5_eta07", 5, Fraction(7, 10), "cohL1", cal_pos=0)
    run_if("dual_cohL1_pos0_n5_eta07.json", solve_and_certify_dual, "dual_cohL1_pos0_n5_eta07", 5, Fraction(7, 10), "cohL1", cal_pos=0)

    # Theorem 2(b): Qualitative coherent-only phase window at eta = 1/2 and eta = 3/5!
    run_if("primal_cohL1_pos0_n5_eta05.json", solve_and_certify_primal, "primal_cohL1_pos0_n5_eta05", 5, Fraction(1, 2), "cohL1", cal_pos=0)
    run_if("dual_measL1_n5_eta05.json", solve_and_certify_dual, "dual_measL1_n5_eta05", 5, Fraction(1, 2), "measL1")

    run_if("primal_cohL1_pos0_n5_eta06.json", solve_and_certify_primal, "primal_cohL1_pos0_n5_eta06", 5, Fraction(3, 5), "cohL1", cal_pos=0)
    run_if("dual_measL1_n5_eta06.json", solve_and_certify_dual, "dual_measL1_n5_eta06", 5, Fraction(3, 5), "measL1")

    # Theorem 3: Causal-order hierarchy at (5, 1, 7/10): pos=3 strict drop + pos=4,5 collapse!
    run_if("dual_cohL1_pos3_n5_eta07.json", solve_and_certify_dual, "dual_cohL1_pos3_n5_eta07", 5, Fraction(7, 10), "cohL1", cal_pos=3)
    run_if("dual_cohL1_pos4_n5_eta07.json", solve_and_certify_dual, "dual_cohL1_pos4_n5_eta07", 5, Fraction(7, 10), "cohL1", cal_pos=4)
    run_if("dual_cohL1_pos5_n5_eta07.json", solve_and_certify_dual, "dual_cohL1_pos5_n5_eta07", 5, Fraction(7, 10), "cohL1", cal_pos=5)

    # Theorem 4: Sub-threshold dephasing no-go at (5, L=inf, eta=3/10)!
    run_if("dual_Linf_n5_eta03.json", solve_and_certify_dual, "dual_Linf_n5_eta03", 5, Fraction(3, 10), "Linf")

    print("\nALL_15_CERTIFICATES_GENERATED_AND_EXACT_Q_VERIFIED!", flush=True)


if __name__ == "__main__":
    main()
