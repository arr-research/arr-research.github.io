#!/usr/bin/env python3
"""
Exact high-precision verification and publication-grade figure generation for:
  "Exact Hierarchical Karp-Arrhenius Spectrum, Cut-Balanced Dual Selection,
   and the Degeneracy-Acceleration Dichotomy for Entropic Optimal Transport"
"""
from __future__ import annotations

import json
import math
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Works both in project tree (src/) and archived AIRR deposit (src/python/)
_HERE = Path(__file__).resolve()
ROOT = _HERE.parents[2] if _HERE.parent.name == "python" else _HERE.parents[1]
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"
DATA_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)

# 420-digit decimal precision for ultra-small epsilon Sinkhorn Newton solves (exp(-4/0.005) ~ 1e-347)
getcontext().prec = 420


# ============================================================================
# 1. Exact Hierarchical Karp Contraction (float64 & exact rational Fraction)
# ============================================================================
def min_mean_cycle_float(W: np.ndarray):
    m = W.shape[0]
    dp = np.full((m + 1, m), np.inf)
    dp[0, :] = 0.0
    for k in range(1, m + 1):
        for v in range(m):
            dp[k, v] = np.min(dp[k - 1, :] + W[:, v])
    mu = min(
        max((dp[m, v] - dp[k, v]) / (m - k) for k in range(m))
        for v in range(m)
        if np.isfinite(dp[m, v])
    )
    Ws = W - mu
    D = np.minimum(Ws, np.where(np.eye(m, dtype=bool), 0.0, np.inf))
    for k in range(m):
        D = np.minimum(D, D[:, k : k + 1] + D[k : k + 1, :])
    adj = (D + D.T) <= 1e-10
    vis = [False] * m
    sccs = []
    for i in range(m):
        if not vis[i]:
            comp = [j for j in range(m) if adj[i, j]]
            for j in comp:
                vis[j] = True
            sccs.append(comp)
    h = -np.min(D, axis=0)
    return float(mu), h, sccs


def hierarchical_karp_float(C: np.ndarray):
    n = C.shape[0]
    f = np.zeros(n, dtype=float)
    clusters = [[i] for i in range(n)]
    levels = []
    spec = []
    while len(clusters) > 1:
        m = len(clusters)
        Wc = np.full((m, m), np.inf)
        for a in range(m):
            for b in range(m):
                if a != b:
                    Wc[a, b] = min(
                        C[u, v] - f[u] + f[v] for u in clusters[a] for v in clusters[b]
                    )
        mu, h, sccs = min_mean_cycle_float(Wc)
        for a in range(m):
            for u in clusters[a]:
                f[u] += h[a]
        new_clusters = [[u for a in comp for u in clusters[a]] for comp in sccs]
        mult = len(clusters) - len(new_clusters)
        levels.append((mu, mult))
        spec.extend([mu] * mult)
        clusters = new_clusters
    f -= f[0]
    # Verify exact cut balance across all 2^n - 2 cuts
    Cbar = C - f[:, None] + f[None, :]
    max_imbal = 0.0
    max_cut = 0.0
    for mask in range(1, (1 << n) - 1):
        S = [i for i in range(n) if (mask >> i) & 1]
        Sc = [i for i in range(n) if not ((mask >> i) & 1)]
        out_m = min(Cbar[i, j] for i in S for j in Sc)
        in_m = min(Cbar[i, j] for i in Sc for j in S)
        max_imbal = max(max_imbal, abs(out_m - in_m))
        max_cut = max(max_cut, min(out_m, in_m))
    return f, levels, sorted(spec, reverse=True), max_imbal, max_cut


def min_mean_cycle_exact_Q(W: list[list[Fraction | None]]):
    """Zero-float exact rational Karp algorithm over Q."""
    m = len(W)
    dp: list[list[Fraction | None]] = [[None] * m for _ in range(m + 1)]
    for v in range(m):
        dp[0][v] = Fraction(0)
    for k in range(1, m + 1):
        for v in range(m):
            best = None
            for u in range(m):
                if dp[k - 1][u] is not None and W[u][v] is not None:
                    cand = dp[k - 1][u] + W[u][v]
                    if best is None or cand < best:
                        best = cand
            dp[k][v] = best
    mu = None
    for v in range(m):
        if dp[m][v] is not None:
            mx = None
            for k in range(m):
                if dp[k][v] is not None:
                    val = (dp[m][v] - dp[k][v]) / (m - k)
                    if mx is None or val > mx:
                        mx = val
            if mx is not None and (mu is None or mx < mu):
                mu = mx
    assert mu is not None
    # Floyd-Warshall on W - mu in exact Q
    D: list[list[Fraction | None]] = [[None] * m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            if i == j:
                D[i][j] = Fraction(0)
            elif W[i][j] is not None:
                D[i][j] = W[i][j] - mu
    for k in range(m):
        for i in range(m):
            for j in range(m):
                if D[i][k] is not None and D[k][j] is not None:
                    cand = D[i][k] + D[k][j]
                    if D[i][j] is None or cand < D[i][j]:
                        D[i][j] = cand
    vis = [False] * m
    sccs = []
    for i in range(m):
        if not vis[i]:
            comp = [
                j
                for j in range(m)
                if D[i][j] is not None and D[j][i] is not None and D[i][j] + D[j][i] == 0
            ]
            for j in comp:
                vis[j] = True
            sccs.append(comp)
    h = [-min(D[u][v] for u in range(m) if D[u][v] is not None) for v in range(m)]
    for u in range(m):
        for v in range(m):
            if u != v and W[u][v] is not None:
                assert W[u][v] - h[u] + h[v] >= mu
    return mu, h, sccs


def hierarchical_karp_exact_Q(C_int: list[list[int]]):
    n = len(C_int)
    C = [[Fraction(C_int[i][j]) for j in range(n)] for i in range(n)]
    f = [Fraction(0)] * n
    clusters = [[i] for i in range(n)]
    levels: list[tuple[Fraction, int]] = []
    while len(clusters) > 1:
        m = len(clusters)
        Wc: list[list[Fraction | None]] = [[None] * m for _ in range(m)]
        for a in range(m):
            for b in range(m):
                if a != b:
                    Wc[a][b] = min(
                        C[u][v] - f[u] + f[v] for u in clusters[a] for v in clusters[b]
                    )
        mu, h, sccs = min_mean_cycle_exact_Q(Wc)
        for a in range(m):
            for u in clusters[a]:
                f[u] += h[a]
        new_clusters = [[u for a in comp for u in clusters[a]] for comp in sccs]
        levels.append((mu, len(clusters) - len(new_clusters)))
        clusters = new_clusters
    f0 = f[0]
    f = [x - f0 for x in f]
    # Zero-float exact verification of cut balance on all 2^n - 2 cuts
    cut_vals = set()
    for mask in range(1, (1 << n) - 1):
        S = [i for i in range(n) if (mask >> i) & 1]
        Sc = [i for i in range(n) if not ((mask >> i) & 1)]
        out_m = min(C[i][j] - f[i] + f[j] for i in S for j in Sc)
        in_m = min(C[i][j] - f[i] + f[j] for i in Sc for j in S)
        assert out_m == in_m, f"Exact Q cut imbalance on {S}: {out_m} vs {in_m}"
        cut_vals.add(out_m)
    assert cut_vals == {lv[0] for lv in levels}
    return f, levels


# ============================================================================
# 2. High-Precision (180-digit Decimal) Newton EOT Solver & Exact Jacobi SVD
# ============================================================================
def dec_solve(A: list[list[Decimal]], b: list[Decimal]) -> list[Decimal]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        p = M[col][col]
        for r in range(col + 1, n):
            fac = M[r][col] / p
            for c in range(col, n + 1):
                M[r][c] -= fac * M[col][c]
    x = [Decimal(0)] * n
    for r in range(n - 1, -1, -1):
        s = M[r][n] - sum(M[r][c] * x[c] for c in range(r + 1, n))
        x[r] = s / M[r][r]
    return x


def dec_sym_eigs(L: list[list[Decimal]], sweeps: int = 80) -> list[Decimal]:
    n = len(L)
    A = [row[:] for row in L]
    prec = getcontext().prec
    tol_off = Decimal(10) ** (-(prec - 20))
    tol_skp = Decimal(10) ** (-(prec - 15))
    for _ in range(sweeps):
        off = max((abs(A[i][j]) for i in range(n) for j in range(i + 1, n)), default=Decimal(0))
        if off < tol_off:
            break
        for p in range(n):
            for q in range(p + 1, n):
                apq = A[p][q]
                if abs(apq) < tol_skp:
                    continue
                tau = (A[q][q] - A[p][p]) / (Decimal(2) * apq)
                if tau >= 0:
                    t = Decimal(1) / (tau + (Decimal(1) + tau * tau).sqrt())
                else:
                    t = -Decimal(1) / (-tau + (Decimal(1) + tau * tau).sqrt())
                c = Decimal(1) / (Decimal(1) + t * t).sqrt()
                s = t * c
                app, aqq = A[p][p], A[q][q]
                A[p][p] = app - t * apq
                A[q][q] = aqq + t * apq
                A[p][q] = Decimal(0)
                A[q][p] = Decimal(0)
                for r in range(n):
                    if r != p and r != q:
                        arp, arq = A[r][p], A[r][q]
                        A[r][p] = c * arp - s * arq
                        A[p][r] = A[r][p]
                        A[r][q] = s * arp + c * arq
                        A[q][r] = A[r][q]
    return sorted(A[i][i] for i in range(n))


def eot_decimal_newton(C_in, a_in, b_in, eps_flt: float, f_init=None, g_init=None):
    old_prec = getcontext().prec
    use_prec = 420 if eps_flt <= 0.015 else 150
    getcontext().prec = use_prec
    tol_res = Decimal(10) ** (-(use_prec - 50))
    m = len(a_in)
    n = len(b_in)
    eps = Decimal(str(eps_flt))
    C = [[Decimal(str(float(C_in[i][j]))) for j in range(n)] for i in range(m)]
    a = [Decimal(str(float(x))) for x in a_in]
    b = [Decimal(str(float(x))) for x in b_in]
    # Normalize a, b sums to exact 1
    sa, sb = sum(a), sum(b)
    a = [x / sa for x in a]
    b = [x / sb for x in b]
    if f_init is not None and g_init is not None:
        ln_a = a[0].ln()
        f = [Decimal(str(float(f_init[i]))) for i in range(m)]
        g = [Decimal(str(float(g_init[j]))) + eps * ln_a for j in range(n)]
    elif f_init is not None and m == n:
        ln_a = a[0].ln()
        f = [Decimal(str(float(f_init[i]))) for i in range(m)]
        g = [-f[i] + eps * ln_a for i in range(n)]
    else:
        f = [Decimal(0)] * m
        g = [Decimal(0)] * n
        la = [x.ln() for x in a]
        lb = [x.ln() for x in b]
        for _ in range(150):
            for j in range(n):
                vals = [(f[i] - C[i][j]) / eps for i in range(m)]
                mx = max(vals)
                s = sum((v - mx).exp() for v in vals)
                g[j] = eps * (lb[j] - mx - s.ln())
            for i in range(m):
                vals = [(g[j] - C[i][j]) / eps for j in range(n)]
                mx = max(vals)
                s = sum((v - mx).exp() for v in vals)
                f[i] = eps * (la[i] - mx - s.ln())
    sh = g[-1]
    g = [x - sh for x in g]
    f = [x + sh for x in f]
    err = Decimal(1)
    for _ in range(80):
        P = [[((f[i] + g[j] - C[i][j]) / eps).exp() for j in range(n)] for i in range(m)]
        rs = [sum(P[i]) for i in range(m)]
        cs = [sum(P[i][j] for i in range(m)) for j in range(n)]
        res = [rs[i] - a[i] for i in range(m)] + [cs[j] - b[j] for j in range(n - 1)]
        err = max(abs(x) for x in res)
        if err < tol_res:
            break
        N = m + n - 1
        H = [[Decimal(0)] * N for _ in range(N)]
        for i in range(m):
            H[i][i] = rs[i]
            for j in range(n - 1):
                H[i][m + j] = P[i][j]
                H[m + j][i] = P[i][j]
        for j in range(n - 1):
            H[m + j][m + j] = cs[j]
        delta = dec_solve(H, [-eps * x for x in res])
        step = Decimal(1)
        for _ in range(30):
            ft = [f[i] + step * delta[i] for i in range(m)]
            gt = [g[j] + (step * delta[m + j] if j < n - 1 else Decimal(0)) for j in range(n)]
            mx = max((ft[i] + gt[j] - C[i][j]) / eps for i in range(m) for j in range(n))
            if mx < Decimal(80):
                Pt = [[((ft[i] + gt[j] - C[i][j]) / eps).exp() for j in range(n)] for i in range(m)]
                ert = max(
                    max(abs(sum(Pt[i]) - a[i]) for i in range(m)),
                    max(abs(sum(Pt[i][j] for i in range(m)) - b[j]) for j in range(n)),
                )
                if ert < err or ert < tol_res:
                    f, g = ft, gt
                    break
            step /= Decimal(2)
    P = [[((f[i] + g[j] - C[i][j]) / eps).exp() for j in range(n)] for i in range(m)]
    f0 = f[0]
    f_norm = [float(x - f0) for x in f]
    # Cancellation-free symmetric gap matrix L = I - Da^{-1/2} P Db^{-1} P^T Da^{-1/2}
    # Diagonal: 1 - (1/a_i) sum_k P_ik^2 / b_k
    # Since a_i = sum_k P_ik and b_k = sum_r P_rk,
    # a_i - sum_k P_ik^2 / b_k = sum_k P_ik (1 - P_ik / b_k) = sum_k (P_ik / b_k) * sum_{r != i} P_rk!
    sqa = [x.sqrt() for x in a]
    L = [[Decimal(0)] * m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            if i == j:
                s = Decimal(0)
                for k in range(n):
                    other = sum(P[r][k] for r in range(m) if r != i)
                    s += P[i][k] * other / b[k]
                L[i][i] = s / a[i]
            else:
                s = sum(P[i][k] * P[j][k] / b[k] for k in range(n))
                L[i][j] = -s / (sqa[i] * sqa[j])
    eigs = dec_sym_eigs(L)
    gaps = [e for e in eigs[1:]]
    exps = [float(-eps * e.ln()) for e in gaps]
    getcontext().prec = old_prec
    return f_norm, gaps, exps, float(err)


def sinkhorn_float_fast(C: np.ndarray, a: np.ndarray, b: np.ndarray, eps: float):
    """Fast float64 Newton solver for moderate eps (used for larger n sweeps)."""
    m, n = C.shape
    f = np.zeros(m)
    g = np.zeros(n)
    la, lb = np.log(a), np.log(b)
    for _ in range(250):
        M = (f[:, None] - C) / eps
        mx = M.max(axis=0)
        g = eps * (lb - mx - np.log(np.exp(M - mx).sum(axis=0)))
        M2 = (g[None, :] - C) / eps
        mx2 = M2.max(axis=1)
        f = eps * (la - mx2 - np.log(np.exp(M2 - mx2[:, None]).sum(axis=1)))
    sh = g[-1]
    g -= sh
    f += sh
    for _ in range(60):
        P = np.exp((f[:, None] + g[None, :] - C) / eps)
        rs, cs = P.sum(axis=1), P.sum(axis=0)
        res = np.concatenate([rs - a, cs[:-1] - b[:-1]])
        if np.max(np.abs(res)) < 1e-13:
            break
        H = np.zeros((m + n - 1, m + n - 1))
        H[:m, :m] = np.diag(rs)
        H[:m, m:] = P[:, :-1]
        H[m:, :m] = P[:, :-1].T
        H[m:, m:] = np.diag(cs[:-1])
        delta = np.linalg.solve(H + 1e-15 * np.eye(m + n - 1), -eps * res)
        step = 1.0
        cur = np.max(np.abs(res))
        while step > 1e-8:
            ft = f + step * delta[:m]
            gt = g.copy()
            gt[:-1] += step * delta[m:]
            Zt = (ft[:, None] + gt[None, :] - C) / eps
            if np.max(Zt) < 50:
                Pt = np.exp(Zt)
                ert = max(np.max(np.abs(Pt.sum(axis=1) - a)), np.max(np.abs(Pt.sum(axis=0) - b)))
                if ert < cur or ert < 1e-13:
                    f, g = ft, gt
                    break
            step *= 0.5
        else:
            break
    P = np.exp((f[:, None] + g[None, :] - C) / eps)
    # Cancellation-free L = I - Da^{-1/2} P Db^{-1} P^T Da^{-1/2}
    L = np.zeros((m, m))
    sqa = np.sqrt(a)
    for i in range(m):
        for j in range(m):
            if i == j:
                other = P.sum(axis=0) - P[i, :]
                L[i, i] = np.sum(P[i, :] * other / b) / a[i]
            else:
                L[i, j] = -np.sum(P[i, :] * P[j, :] / b) / (sqa[i] * sqa[j])
    eigs = np.linalg.eigvalsh(L)
    return P, f - f[0], eigs[1:]


# ============================================================================
# 3. Run All Verification Suites
# ============================================================================
def main():
    summary: dict = {}

    # ------------------------------------------------------------------
    # Suite A (Theorem 2.1): Degeneracy-Acceleration & 2x2 Birkhoff Sharpness
    # ------------------------------------------------------------------
    rng = np.random.default_rng(2026)
    max_2x2_err = 0.0
    for _ in range(25):
        C2 = rng.uniform(0.0, 6.0, (2, 2))
        Delta = abs(C2[0, 1] + C2[1, 0] - C2[0, 0] - C2[1, 1])
        eps = float(rng.uniform(0.2, 2.0))
        _, _, gaps = sinkhorn_float_fast(C2, np.array([0.5, 0.5]), np.array([0.5, 0.5]), eps)
        rho_emp = 1.0 - float(gaps[0])
        rho_exact = math.tanh(Delta / (4.0 * eps)) ** 2
        max_2x2_err = max(max_2x2_err, abs(rho_emp - rho_exact))
    assert max_2x2_err < 1e-12, f"2x2 error {max_2x2_err}"

    # Connected 2-regular cycle degenerate support vs unique matching
    deg_cycle_table = []
    for n in [4, 6, 8, 10]:
        C_deg = np.full((n, n), 10.0)
        for i in range(n):
            C_deg[i, i] = 0.0
            C_deg[i, (i + 1) % n] = 0.0
        an = np.ones(n) / n
        _, _, gaps = sinkhorn_float_fast(C_deg, an, an, 0.1)
        rho_emp = 1.0 - float(gaps[0])
        rho_lim = math.cos(math.pi / n) ** 2
        birkhoff = math.tanh(20.0 / (4.0 * 0.1)) ** 2
        err = abs(rho_emp - rho_lim)
        assert err < 1e-12
        deg_cycle_table.append(
            {
                "n": n,
                "eps": 0.1,
                "rho_loc": rho_emp,
                "limit_cos2_pi_over_n": rho_lim,
                "abs_err": err,
                "birkhoff_bound": birkhoff,
                "gap_loc": 1.0 - rho_emp,
                "gap_birkhoff": 1.0 - birkhoff,
            }
        )

    # Exact bipartite Dirichlet form & metastable multiplicity c(G*) check
    mult_checks = []
    for c_comp in [1, 2, 3, 6]:
        n = 6
        block_sz = n // c_comp
        P0 = np.zeros((n, n))
        for blk in range(c_comp):
            lo, hi = blk * block_sz, (blk + 1) * block_sz
            for i in range(lo, hi):
                for j in range(lo, hi):
                    P0[i, j] = 1.0 / (n * block_sz)
        a6 = np.ones(n) / n
        J0 = (n * n) * (P0 @ P0.T)
        eigs0 = np.linalg.eigvalsh(np.eye(n) - J0)
        zero_mult = int(np.sum(eigs0 < 1e-12))
        assert zero_mult == c_comp
        # Check Dirichlet form on random x
        x = rng.normal(size=n)
        lhs = float(x @ ((a6[:, None] * (np.eye(n) - J0)) @ x))
        y = (P0.T @ x) / a6
        rhs = float(np.sum(P0 * (x[:, None] - y[None, :]) ** 2))
        assert abs(lhs - rhs) < 1e-14
        mult_checks.append(
            {
                "n": n,
                "components_c": c_comp,
                "ker_dim_I_minus_J0": zero_mult,
                "metastable_count_c_minus_1": zero_mult - 1,
                "dirichlet_identity_err": abs(lhs - rhs),
            }
        )

    summary["theorem_2_1"] = {
        "max_2x2_birkhoff_sharpness_err": max_2x2_err,
        "connected_2reg_cycle_table": deg_cycle_table,
        "metastable_multiplicity_checks": mult_checks,
    }

    # ------------------------------------------------------------------
    # Suite B (Theorems 3.1 & 4.1): Exact Q 5x5 Benchmark + 30 Random Trials
    # ------------------------------------------------------------------
    # Construct a crisp integer 5x5 benchmark with 3 exact rational Karp levels:
    # Level 1 (mu_1 = 3/2, mult 2): {0,1,2} forms a 3-cycle 0->1 (1), 1->2 (2), 2->0 (3/2*3-3=3/2? Use integers: 1+2+3=6 => mean 2? Better: 1+1+2=4? Want exact 3/2, 5/2, 4!)
    # Let {0,1,2}: 0->1 (1), 1->2 (1), 2->0 (5/2? No, integer 2-cycles & 3-cycles!)
    # Use: {0,1} has 0->1 (1), 1->0 (2) -> mean 3/2 (mult 1)
    #      {2,3} has 2->3 (2), 3->2 (1) -> mean 3/2 (mult 1)  => Total Level 1 mult = 2, mu_1 = 3/2!
    # Next level merges {0,1} and {2,3}: set 1->2 (3), 3->0 (2) => after level 1 f = (0, -1/2, 0, 1/2):
    #   Cbar(1,2) = 3 - (-1/2) + 0 = 7/2, Cbar(3,0) = 2 - 1/2 + 0 = 3/2? Wait: want mean 5/2!
    #   Check sum around supernode 2-cycle {0,1} <-> {2,3}: (C[1,2]-f1+f2) + (C[3,0]-f3+f0) = C[1,2]+C[3,0] - (f1-f0) + (f2-f3)
    #   With C[0,1]=1, C[1,0]=2: f0-f1 = 1 - 3/2 = -1/2 -> f1 = 1/2 (check: 1 - 0 + 1/2 = 3/2, 2 - 1/2 + 0 = 3/2! YES!)
    #   With C[2,3]=2, C[3,2]=1: f2-f3 = 2 - 3/2 = +1/2 -> f3 = f2 - 1/2 (check: 2 - 0 + (-1/2) = 3/2, 1 - (-1/2) + 0 = 3/2! YES!)
    #   So (C[1,2] - 1/2 + 0) + (C[3,0] - (-1/2) + 0) = C[1,2] + C[3,0]!
    #   Pick C[1,2] = 2, C[3,0] = 3 => sum = 5, mean = 5/2 (mult 1)!
    #   Wait: check if 0->1->2->3->0 has mean (1+2+2+3)/4 = 2 > 3/2! No 3/2 interference!
    # Finally merge {0,1,2,3} with {4} at mu_3 = 4 (mult 1):
    #   After level 2, f_0=0, f_1=1/2, f_2=1, f_3=1/2 (check: 2 - 1/2 + 1 = 5/2, 3 - 1/2 + 0 = 5/2! EXACT!)
    #   Pick C[0,4] = 3, C[4,0] = 5 => (3 - 0 + f4) + (5 - f4 + 0) = 8, mean = 4 (mult 1), f4 = 1!
    # Set all other off-diagonal entries to 12.
    C_bench_int = [
        [0, 1, 12, 12, 3],
        [2, 0, 2, 12, 12],
        [12, 12, 0, 2, 12],
        [3, 12, 1, 0, 12],
        [5, 12, 12, 12, 0],
    ]
    f_Q, levels_Q = hierarchical_karp_exact_Q(C_bench_int)
    assert levels_Q == [
        (Fraction(3, 2), 2),
        (Fraction(5, 2), 1),
        (Fraction(4, 1), 1),
    ], f"Unexpected exact Q levels: {levels_Q}"
    spec_bench_Q = [4.0, 2.5, 1.5, 1.5]

    # Run 180-digit Decimal Newton on C_bench_int across eps = 0.20 down to 0.005!
    bench_eps_list = [0.20, 0.10, 0.05, 0.02, 0.01, 0.005]
    bench_rows = []
    f_Q_flt = [float(x) for x in f_Q]
    a5 = [0.2] * 5
    for eps in bench_eps_list:
        f_eps, gaps, exps, err = eot_decimal_newton(C_bench_int, a5, a5, eps, f_init=f_Q_flt)
        f_diff = max(abs(f_eps[i] - f_Q_flt[i]) for i in range(5))
        s_diff = max(abs(exps[i] - spec_bench_Q[i]) for i in range(4))
        bench_rows.append(
            {
                "eps": eps,
                "newton_err": err,
                "f_inf_err": f_diff,
                "exponents": exps,
                "max_spec_err": s_diff,
            }
        )
    assert bench_rows[-1]["f_inf_err"] < 1e-10
    assert bench_rows[-1]["max_spec_err"] < 0.015

    # 30 random 4x4 and 5x5 trials for cut-balance & 10 high-precision Sinkhorn checks
    rand_max_imbal = 0.0
    rand_max_cut_muK_err = 0.0
    rand_decimal_checks = []
    rng2 = np.random.default_rng(777)
    for t in range(30):
        n = 4 if t < 15 else 5
        C_r = rng2.uniform(0.8, 8.0, (n, n))
        np.fill_diagonal(C_r, 0.0)
        f_k, lvls, spec_k, imbal, mcut = hierarchical_karp_float(C_r)
        rand_max_imbal = max(rand_max_imbal, imbal)
        rand_max_cut_muK_err = max(rand_max_cut_muK_err, abs(mcut - lvls[-1][0]))
        if t in [0, 1, 2, 15, 16, 17, 18, 19]:
            an = [1.0 / n] * n
            f_e1, _, exps1, _ = eot_decimal_newton(C_r, an, an, 0.02, f_init=f_k)
            f_e2, _, exps2, _ = eot_decimal_newton(C_r, an, an, 0.008, f_init=f_k)
            f_d1 = max(abs(f_e1[i] - f_k[i]) for i in range(n))
            f_d2 = max(abs(f_e2[i] - f_k[i]) for i in range(n))
            s_d2 = max(abs(exps2[i] - spec_k[i]) for i in range(n - 1))
            assert f_d2 < f_d1 + 1e-12
            rand_decimal_checks.append(
                {
                    "trial": t,
                    "n": n,
                    "num_levels": len(lvls),
                    "karp_spec": spec_k,
                    "eps_0008_exps": exps2,
                    "f_err_002": f_d1,
                    "f_err_0008": f_d2,
                    "spec_err_0008": s_d2,
                }
            )
    assert rand_max_imbal < 1e-13
    assert rand_max_cut_muK_err < 1e-13

    summary["theorems_3_1_and_4_1"] = {
        "exact_Q_benchmark_C": C_bench_int,
        "exact_Q_f_star": [str(x) for x in f_Q],
        "exact_Q_levels": [[str(mu), mult] for mu, mult in levels_Q],
        "benchmark_decimal_convergence": bench_rows,
        "random_30_trials_max_cut_imbalance": rand_max_imbal,
        "random_30_trials_max_cut_vs_muK_err": rand_max_cut_muK_err,
        "random_8_decimal_checks": rand_decimal_checks,
    }

    # ------------------------------------------------------------------
    # Suite C (Theorem 5.1): 1D Quadratic, Asymmetric L-Cycles, Monge delta
    # ------------------------------------------------------------------
    quad_rows = []
    for n in [4, 6, 8, 10]:
        idx = np.arange(n)
        C_q = (idx[:, None] - idx[None, :]).astype(float) ** 2
        an = [1.0 / n] * n
        eps = 0.12
        _, gaps, _, _ = eot_decimal_newton(C_q, an, an, eps, f_init=[0.0] * n)
        gap_emp = float(gaps[0])
        pref_exact = 4.0 * (1.0 - math.cos(math.pi / n))
        gap_pred = pref_exact * math.exp(-1.0 / eps)
        # Birkhoff bound: 1 - tanh^2((n-1)^2 / (2*eps)) = sech^2((n-1)^2 / (2*eps))
        x_b = Decimal((n - 1) ** 2) / (Decimal(2) * Decimal(str(eps)))
        gap_birkhoff = Decimal(4) / ((x_b.exp() + (-x_b).exp()) ** 2)
        log10_sep = float((Decimal(str(gap_emp)) / gap_birkhoff).log10())
        rel_err = abs(gap_emp - gap_pred) / gap_pred
        assert rel_err < 0.015, f"Quad rel err {rel_err}"
        quad_rows.append(
            {
                "n": n,
                "eps": eps,
                "gap_emp": gap_emp,
                "gap_pred": gap_pred,
                "rel_err": rel_err,
                "birkhoff_exponent": (n - 1) ** 2,
                "true_exponent": 1,
                "log10_speedup_over_birkhoff": log10_sep,
            }
        )

    cycle_rows = []
    cycle_specs = [
        (3, [1.0, 2.0, 6.0]),
        (4, [1.0, 3.0, 2.0, 6.0]),
        (5, [1.0, 2.0, 4.0, 3.0, 5.0]),
        (6, [1.0, 4.0, 2.0, 5.0, 3.0, 3.0]),
    ]
    for L, weights in cycle_specs:
        wbar = sum(weights) / L
        C_c = np.full((L, L), 40.0)
        for i in range(L):
            C_c[i, i] = 0.0
            C_c[i, (i + 1) % L] = weights[i]
        # Construct exact cut-balanced potential for L-cycle
        f_c = [0.0]
        for i in range(L - 1):
            f_c.append(f_c[-1] + wbar - weights[i])
        aL = [1.0 / L] * L
        eps = 0.25
        _, gaps, _, _ = eot_decimal_newton(C_c, aL, aL, eps, f_init=f_c)
        gap_emp = float(gaps[0])
        p = math.exp(-wbar / eps) / (1.0 + math.exp(-wbar / eps))
        gap_exact = 4.0 * (math.sin(math.pi / L) ** 2) * p * (1.0 - p)
        rel_err = abs(gap_emp - gap_exact) / gap_exact
        assert rel_err < 1e-10, f"Cycle rel err {rel_err}"
        cycle_rows.append(
            {
                "L": L,
                "weights": weights,
                "wbar": wbar,
                "eps": eps,
                "gap_emp": gap_emp,
                "gap_exact": gap_exact,
                "rel_err": rel_err,
            }
        )

    monge_rows = []
    n_m = 6
    idx = np.arange(n_m)
    C_q6 = (idx[:, None] - idx[None, :]).astype(float) ** 2
    b6 = np.full(n_m, 1.0 / n_m)
    for delta in [0.05, 0.02, 0.005, 0.001]:
        a_d = np.full(n_m, 1.0 / n_m)
        a_d[0] += delta
        a_d[-1] -= delta
        P0 = np.zeros((n_m, n_m))
        P0[0, 0] = 1.0 / n_m
        for i in range(1, n_m):
            P0[i, i] = 1.0 / n_m - delta
        for i in range(n_m - 1):
            P0[i, i + 1] = delta
        S0 = (P0 / np.sqrt(a_d)[:, None]) / np.sqrt(b6)[None, :]
        sv = np.linalg.svd(S0, compute_uv=False)
        gap0 = 1.0 - float(sv[1] ** 2)
        base = 2.0 * (1.0 - math.cos(math.pi / n_m)) * n_m * delta * (1.0 - n_m * delta)
        lb = base / (1.0 + n_m * delta)
        ub = base / (1.0 - 8.0 * (delta ** 2) * (math.cos(math.pi / (2.0 * n_m)) ** 2))
        assert lb < gap0 < ub, f"Sandwich failed: {lb} < {gap0} < {ub}"
        # Verify EOT at eps = 0.02 converges to gap0 (vs 1e-22 freeze at delta=0!)
        f_tree = [-float(i) for i in range(n_m)]
        g_tree = [float(j) for j in range(n_m)]
        _, gaps_e, _, _ = eot_decimal_newton(
            C_q6, list(a_d), list(b6), 0.02, f_init=f_tree, g_init=g_tree
        )
        gap_eps = float(gaps_e[0])
        assert abs(gap_eps - gap0) / gap0 < 1e-12
        monge_rows.append(
            {
                "n": n_m,
                "delta": delta,
                "gap_limit_J0": gap0,
                "gap_eps_002": gap_eps,
                "analytic_lb": lb,
                "analytic_ub": ub,
            }
        )

    summary["theorem_5_1"] = {
        "quadratic_1d_birkhoff_separation": quad_rows,
        "asymmetric_L_cycles": cycle_rows,
        "monge_spanning_tree_acceleration": monge_rows,
    }

    with open(DATA_DIR / "verification_summary.json", "w", encoding="utf-8") as fp:
        json.dump(summary, fp, indent=2)

    # ========================================================================
    # 4. Generate 3 Bespoke 300-DPI Publication Figures
    # ========================================================================
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.size": 9.5,
            "axes.labelsize": 10,
            "axes.titlesize": 10.5,
            "legend.fontsize": 8.0,
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "axes.grid": True,
            "grid.alpha": 0.28,
            "grid.linestyle": "--",
        }
    )

    # --- Figure 1: Degeneracy-Acceleration Dichotomy & Monge Spanning-Tree Rescue ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    inv_eps = np.linspace(1.0, 12.0, 23)
    n6 = 6
    a6_u = np.ones(n6) / n6
    C_deg6 = np.full((n6, n6), 2.0)
    for i in range(n6):
        C_deg6[i, i] = 0.0
        C_deg6[i, (i + 1) % n6] = 0.0
    C_uniq6 = np.full((n6, n6), 2.0)
    for i in range(n6):
        C_uniq6[i, i] = 0.0
        C_uniq6[i, (i + 1) % n6] = 1.0
        C_uniq6[(i + 1) % n6, i] = 1.0

    gaps_deg, gaps_uniq, gaps_birk = [], [], []
    for ie in inv_eps:
        ep = 1.0 / ie
        _, _, gd = sinkhorn_float_fast(C_deg6, a6_u, a6_u, ep)
        _, _, gu = sinkhorn_float_fast(C_uniq6, a6_u, a6_u, ep)
        gaps_deg.append(float(gd[0]))
        gaps_uniq.append(float(gu[0]))
        # Birkhoff max cross-ratio for C_deg6 is 4.0 -> 1 - tanh^2(4/(4*ep)) = sech^2(1/ep)
        gaps_birk.append(1.0 / (math.cosh(ie) ** 2))

    ax1.semilogy(inv_eps, gaps_deg, "o-", color="#1b7837", lw=2.0, ms=4.5,
                 label=r"Connected degenerate ($c=1$): $\to \sin^2(\pi/6) = 1/4$")
    ax1.axhline(0.25, color="#1b7837", ls=":", lw=1.3, alpha=0.8)
    ax1.semilogy(inv_eps, gaps_uniq, "s-", color="#b2182b", lw=2.0, ms=4.5,
                 label=r"Unique optimal matching ($c=6$): $\Theta(e^{-1/\varepsilon})$")
    ax1.semilogy(inv_eps, gaps_birk, "^--", color="#4d4d4d", lw=1.6, ms=4.0,
                 label=r"Birkhoff–Hilbert bound $\mathrm{sech}^2(1/\varepsilon)$")
    ax1.set_xlabel(r"Inverse regularization $1/\varepsilon$")
    ax1.set_ylabel(r"Sinkhorn spectral gap $1 - \rho_{\mathrm{loc}}(\varepsilon)$")
    ax1.set_title(r"(a) Degeneracy–Acceleration Dichotomy ($n = 6$)")
    ax1.set_ylim(1e-11, 2.0)
    ax1.legend(loc="lower left", framealpha=0.95)

    # Panel (b): Monge spanning-tree delta-perturbation rescuing 1D quadratic OT
    inv_eps_b = np.linspace(1.0, 20.0, 20)
    deltas = [0.02, 0.005, 0.001, 0.0]
    cols_b = ["#2166ac", "#4393c3", "#d6604d", "#67001f"]
    markers_b = ["o", "s", "D", "v"]
    for dval, col, mk in zip(deltas, cols_b, markers_b):
        a_d = np.full(n6, 1.0 / n6)
        a_d[0] += dval
        a_d[-1] -= dval
        ys = []
        f_in = [-float(i) for i in range(n6)] if dval > 0 else [0.0] * n6
        g_in = [float(j) for j in range(n6)] if dval > 0 else None
        for ie in inv_eps_b:
            ep = 1.0 / ie
            _, g_dec, _, _ = eot_decimal_newton(
                C_q6, list(a_d), list(b6), ep, f_init=f_in, g_init=g_in
            )
            ys.append(float(g_dec[0]))
        lbl = (
            rf"Spanning tree $\delta = {dval:g}$ ($c = 1$, uniform)"
            if dval > 0
            else r"Uniform marginals $\delta = 0$ ($c = 6$, $e^{-1/\varepsilon}$)"
        )
        ax2.semilogy(inv_eps_b, ys, marker=mk, color=col, lw=1.9, ms=4.2, label=lbl)
        if dval > 0:
            # Draw exact analytic sandwich horizontal band
            base = 2.0 * (1.0 - math.cos(math.pi / n6)) * n6 * dval * (1.0 - n6 * dval)
            lb = base / (1.0 + n6 * dval)
            ub = base / (1.0 - 8.0 * dval * dval * math.cos(math.pi / (2.0 * n6)) ** 2)
            ax2.axhspan(lb, ub, color=col, alpha=0.14)
    ax2.set_xlabel(r"Inverse regularization $1/\varepsilon$")
    ax2.set_ylabel(r"Sinkhorn spectral gap $1 - \rho_{\mathrm{loc}}(\varepsilon)$")
    ax2.set_title(r"(b) Monge Spanning-Tree Rescue on $C_{ij}=(i-j)^2$ ($n = 6$)")
    ax2.set_ylim(1e-10, 1.0)
    ax2.legend(loc="lower left", framealpha=0.95)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_degeneracy_acceleration_dichotomy.png", dpi=300)
    plt.close(fig)

    # --- Figure 2: Full Hierarchical Karp-Arrhenius Spectrum & Dual Selection ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    eps_grid = [0.20, 0.14, 0.10, 0.07, 0.05, 0.035, 0.02, 0.012, 0.008, 0.005]
    e_curves = [[], [], [], []]
    for ep in eps_grid:
        _, _, exps, _ = eot_decimal_newton(C_bench_int, a5, a5, ep, f_init=f_Q_flt)
        for k in range(4):
            e_curves[k].append(exps[k])
    c_spec = ["#b2182b", "#d95f02", "#2166ac", "#1b7837"]
    m_spec = ["o", "s", "^", "v"]
    lbl_spec = [
        r"$r=2$: $-\varepsilon\ln\gamma_2(\varepsilon) \to \mu_3 = 4$ (mult. 1)",
        r"$r=3$: $-\varepsilon\ln\gamma_3(\varepsilon) \to \mu_2 = 5/2$ (mult. 1)",
        r"$r=4$: $-\varepsilon\ln\gamma_4(\varepsilon) \to \mu_1 = 3/2$ (mult. 2)",
        r"$r=5$: $-\varepsilon\ln\gamma_5(\varepsilon) \to \mu_1 = 3/2$ (mult. 2)",
    ]
    for k in range(4):
        ax1.plot(eps_grid, e_curves[k], marker=m_spec[k], color=c_spec[k], lw=1.9, ms=4.8, label=lbl_spec[k])
    for mu_val, col in [(4.0, "#b2182b"), (2.5, "#d95f02"), (1.5, "#2166ac")]:
        ax1.axhline(mu_val, color=col, ls="--", lw=1.2, alpha=0.75)
    ax1.set_xlabel(r"Entropic regularization $\varepsilon$")
    ax1.set_ylabel(r"Effective Arrhenius exponent $-\varepsilon\ln(1 - \lambda_r(J_\varepsilon))$")
    ax1.set_title(r"(a) Exact Hierarchical Karp Spectrum on $5 \times 5$ Benchmark")
    ax1.set_xlim(0.0, 0.21)
    ax1.set_ylim(1.0, 4.35)
    ax1.legend(loc="lower right", framealpha=0.95)

    # Panel (b): Exponential convergence ||f_eps - f*||_inf -> 0
    eps_f = [0.20, 0.14, 0.10, 0.07, 0.05, 0.03, 0.02, 0.012, 0.008]
    inv_eps_f = [1.0 / e for e in eps_f]
    # Plot exact benchmark + 3 random 5x5 matrices
    rng3 = np.random.default_rng(777)
    f_bench_errs = []
    for ep in eps_f:
        fe, _, _, _ = eot_decimal_newton(C_bench_int, a5, a5, ep, f_init=f_Q_flt)
        f_bench_errs.append(max(1e-16, max(abs(fe[i] - f_Q_flt[i]) for i in range(5))))
    ax2.semilogy(inv_eps_f, f_bench_errs, "o-", color="#b2182b", lw=2.2, ms=5.0,
                 label=r"Exact $\mathbb{Q}$ benchmark ($5\times 5$, $K=3$ levels)")
    rand_cols = ["#2166ac", "#1b7837", "#7570b3"]
    for idx_r, col in enumerate(rand_cols):
        C_tmp = rng3.uniform(0.8, 8.0, (5, 5))
        np.fill_diagonal(C_tmp, 0.0)
        f_k, lvls, _, _, _ = hierarchical_karp_float(C_tmp)
        errs_r = []
        for ep in eps_f:
            fe, _, _, _ = eot_decimal_newton(C_tmp, a5, a5, ep, f_init=f_k)
            errs_r.append(max(1e-16, max(abs(fe[i] - f_k[i]) for i in range(5))))
        ax2.semilogy(inv_eps_f, errs_r, "s--", color=col, lw=1.7, ms=4.2,
                     label=rf"Random $5\times 5$ #{idx_r+1} ($K={len(lvls)}$ levels)")
    ax2.set_xlabel(r"Inverse regularization $1/\varepsilon$")
    ax2.set_ylabel(r"Dual potential error $\|f_\varepsilon - f^*\|_\infty$")
    ax2.set_title(r"(b) Canonical Selection of Cut-Balanced Potential $f_\varepsilon \to f^*$")
    ax2.set_ylim(1e-16, 1.0)
    ax2.legend(loc="lower left", framealpha=0.95)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_hierarchical_karp_arrhenius_spectrum.png", dpi=300)
    plt.close(fig)

    # --- Figure 3: Exponential-in-n^2 Birkhoff Separation & Exact Asymmetric L-Cycles ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    ns_q = np.arange(3, 13)
    eps_fix = 0.25
    true_log10 = []
    birk_log10 = []
    for n in ns_q:
        idx_n = np.arange(n)
        Cq_n = (idx_n[:, None] - idx_n[None, :]).astype(float) ** 2
        an_n = [1.0 / n] * n
        _, g_dec, _, _ = eot_decimal_newton(Cq_n, an_n, an_n, eps_fix, f_init=[0.0] * n)
        true_log10.append(float(g_dec[0].log10()))
        xb = Decimal((int(n) - 1) ** 2) / (Decimal(2) * Decimal(str(eps_fix)))
        gb = Decimal(4) / ((xb.exp() + (-xb).exp()) ** 2)
        birk_log10.append(float(gb.log10()))
    ax1.plot(ns_q, true_log10, "o-", color="#1b7837", lw=2.2, ms=5.5,
             label=r"True Sinkhorn gap: $\approx 4(1-\cos(\pi/n))e^{-1/\varepsilon}$")
    ax1.plot(ns_q, birk_log10, "s--", color="#b2182b", lw=2.0, ms=5.0,
             label=r"Birkhoff–Hilbert bound: $\mathrm{sech}^2\!\left(\frac{(n-1)^2}{2\varepsilon}\right)$")
    ax1.fill_between(ns_q, birk_log10, true_log10, color="#fddbc7", alpha=0.45,
                     label=r"$\Theta(e^{n^2/\varepsilon})$ separation region")
    ax1.set_xlabel(r"Grid size $n$ for 1D quadratic transport $C_{ij}=(i-j)^2$")
    ax1.set_ylabel(r"$\log_{10}(1 - \rho)$ at $\varepsilon = 0.25$")
    ax1.set_title(r"(a) Exponential-in-$n^2$ Gap vs. Birkhoff Bound ($\varepsilon = 0.25$)")
    ax1.legend(loc="lower left", framealpha=0.95)

    # Panel (b): Exact asymmetric L-cycle collapse vs closed-form 4 sin^2(pi/L) p(1-p)
    inv_eps_c = np.linspace(0.5, 4.0, 15)
    c_cols = ["#b2182b", "#2166ac", "#1b7837", "#7570b3"]
    c_mks = ["o", "s", "^", "D"]
    for (L, wts), col, mk in zip(cycle_specs, c_cols, c_mks):
        wb = sum(wts) / L
        C_c = np.full((L, L), 40.0)
        for i in range(L):
            C_c[i, i] = 0.0
            C_c[i, (i + 1) % L] = wts[i]
        f_c = [0.0]
        for i in range(L - 1):
            f_c.append(f_c[-1] + wb - wts[i])
        aL = [1.0 / L] * L
        emp_y = []
        th_y = []
        for ie in inv_eps_c:
            ep = 1.0 / ie
            _, gd, _, _ = eot_decimal_newton(C_c, aL, aL, ep, f_init=f_c)
            emp_y.append(float(gd[0]))
            p = math.exp(-wb * ie) / (1.0 + math.exp(-wb * ie))
            th_y.append(4.0 * (math.sin(math.pi / L) ** 2) * p * (1.0 - p))
        ax2.semilogy(inv_eps_c, th_y, "-", color=col, lw=1.6, alpha=0.8)
        ax2.semilogy(inv_eps_c, emp_y, mk, color=col, ms=4.8,
                     label=rf"$L={L}$ ($\bar{{w}}={wb:.1f}$, asym. weights)")
    ax2.set_xlabel(r"Inverse regularization $1/\varepsilon$")
    ax2.set_ylabel(r"Sinkhorn spectral gap $1 - \rho_{\mathrm{loc}}(\varepsilon)$")
    ax2.set_title(r"(b) Exact Asymmetric $L$-Cycle Law $4\sin^2(\pi/L)\,p(1-p)$")
    ax2.legend(loc="lower left", framealpha=0.95)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_birkhoff_separation_and_cycles.png", dpi=300)
    plt.close(fig)

    print("F9_VERIFY_OK")
    print(f"  2x2_birkhoff_err={max_2x2_err:.3e}")
    print(f"  exact_Q_levels={[(str(m), k) for m, k in levels_Q]}")
    print(f"  bench_eps_0.005_f_err={bench_rows[-1]['f_inf_err']:.3e} spec_err={bench_rows[-1]['max_spec_err']:.5f}")
    print(f"  rand30_max_imbal={rand_max_imbal:.3e} rand30_muK_err={rand_max_cut_muK_err:.3e}")
    print(f"  quad_n10_log10_speedup={quad_rows[-1]['log10_speedup_over_birkhoff']:.2f}")
    print(f"  monge_delta_0.001_gap={monge_rows[-1]['gap_limit_J0']:.6e} in [{monge_rows[-1]['analytic_lb']:.6e}, {monge_rows[-1]['analytic_ub']:.6e}]")


if __name__ == "__main__":
    main()
