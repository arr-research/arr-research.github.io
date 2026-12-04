"""
100% Directed-Rounding Interval (`mpmath.iv`) + Exact-Q LDL^T Certificate Generator
for Localized Weil Positivity Through Support a = 0.90 (`ARR-2026-7XT7AB8WJP9QPTGT` v2).

Zero quadrature! Zero pre-refactor NPZ files! Zero float64 in proof paths!
Computes every matrix entry from scratch in outward-rounded `mpmath.iv` interval arithmetic:
  1. Exact global orthonormal Legendre basis on (-1, 1) where A_2 = diag(H_n) is exact diagonal.
  2. Exact Schur-test piecewise-constant operator norm bound rho_prime(a) for T_prime^(a).
  3. Exact truncated smooth archimedean kernel K_P^(a) via exact Fraction Bernoulli polynomials
     + exact Hilbert-Schmidt tail bound eps_K on ||P_{H1} K_P P_{H1}||
     + global smooth remainder bound r_sm(a, Pmax) subtracted globally on all of L^2(-1, 1).
  4. Exact Bonnet 4-term Legendre shift recurrence in `mpmath.iv` for all translation inner
     products <T_prime phi_j, phi_q> and <T_prime phi_j, T_prime phi_k> (zero quadrature).
  5. Exact Telescoping Infinite-Tail Parseval Identity for V^2 (zero tail truncation at 8192).
  6. Multiband Schur complement on [N, M) + infinite-tail Cauchy-Schwarz majorant on [M, infty).
  7. Exports exact dyadic-rational Schur lower-bound matrices M_pi - delta_pi*I and verifies
     strict positive definiteness M_pi - (delta_pi + s_pi)*I > 0 via EXACT-Q LDL^T (`Fraction`),
     plus full Hilbert-space block coercivity transport in exact `Fraction` arithmetic!
"""

import hashlib
import json
import math
import time
from fractions import Fraction
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def iv_from_frac(fr: Fraction):
    return mp.iv.mpf(fr.numerator) / mp.iv.mpf(fr.denominator)


def _mpf_tuple_to_frac(t) -> Fraction:
    """Convert an mpmath raw tuple (sign, man, exp, bc) losslessly to Python Fraction."""
    sign, man, exp, _bc = t
    if man == 0:
        return Fraction(0)
    val = -man if sign else man
    if exp >= 0:
        return Fraction(val << exp, 1)
    return Fraction(val, 1 << (-exp))


def iv_endpoints_frac(iv_val) -> tuple[Fraction, Fraction]:
    """Return exact lossless (lo, hi) dyadic Fractions from an mpmath ivmpf."""
    lo_t, hi_t = iv_val._mpi_
    return _mpf_tuple_to_frac(lo_t), _mpf_tuple_to_frac(hi_t)


def iv_upper_frac(iv_val, bits: int = 128) -> Fraction:
    """Return a clean dyadic Fraction >= iv_val.b (strictly outward upper bound)."""
    _lo, exact_hi = iv_endpoints_frac(iv_val)
    scale = 1 << bits
    num = exact_hi.numerator * scale
    den = exact_hi.denominator
    q, r = divmod(num, den)
    if r > 0:
        q += 1
    return Fraction(q, scale)


def iv_lower_frac(iv_val, bits: int = 128) -> Fraction:
    """Return a clean dyadic Fraction <= iv_val.a (strictly outward lower bound)."""
    exact_lo, _hi = iv_endpoints_frac(iv_val)
    scale = 1 << bits
    num = exact_lo.numerator * scale
    den = exact_lo.denominator
    q, _r = divmod(num, den)
    return Fraction(q, scale)


def iv_mid_and_rad_frac(iv_val, bits: int = 140):
    """
    Round iv_val to a clean dyadic midpoint `m = k / 2^bits` and return `(m, rad)`
    as exact Fractions such that `[m - rad, m + rad]` strictly encloses `[iv_val.a, iv_val.b]`.
    """
    lo, hi = iv_endpoints_frac(iv_val)
    mid_exact = (lo + hi) / 2
    scale = 1 << bits
    k = (mid_exact.numerator * scale + mid_exact.denominator // 2) // mid_exact.denominator
    m = Fraction(k, scale)
    rad = max(hi - m, m - lo)
    rscale = 1 << 128
    rnum = rad.numerator * rscale
    rden = rad.denominator
    rq, rr = divmod(rnum, rden)
    if rr > 0:
        rq += 1
    return m, Fraction(rq, rscale)


def bernoulli_numbers(max_n: int) -> list[Fraction]:
    nums = []
    work = [Fraction(0)] * (max_n + 1)
    for m in range(max_n + 1):
        work[m] = Fraction(1, m + 1)
        for j in range(m, 0, -1):
            work[j - 1] = j * (work[j - 1] - work[j])
        nums.append(work[0])
    if max_n >= 1:
        nums[1] = Fraction(-1, 2)
    return nums


def bernoulli_poly(n: int, x: Fraction, bs: list[Fraction]) -> Fraction:
    return sum(Fraction(math.comb(n, j)) * bs[j] * (x ** (n - j)) for j in range(n + 1))


def iv_legendre_vals(max_deg: int, x):
    P = [mp.iv.mpf(1)]
    if max_deg >= 1:
        P.append(x)
    for d in range(1, max_deg):
        P.append(((2 * d + 1) * x * P[d] - d * P[d - 1]) / (d + 1))
    return P


def iv_shift_integrals(N_rows: int, M_cols: int, c, d, alpha, beta):
    """
    Exact directed-rounding interval matrix I[j][k] = int_c^d P_j(x - alpha) P_k(x - beta) dx
    for 0 <= j < N_rows, 0 <= k < M_cols via the exact 4-term Bonnet recurrence (ZERO quadrature).
    Recurrence runs over k = 0 .. M_cols - 1 (always pass the smaller dimension as M_cols!).
    """
    Jmax = N_rows + M_cols + 1
    Pc = iv_legendre_vals(Jmax + 1, c - alpha)
    Pd = iv_legendre_vals(Jmax + 1, d - alpha)
    row_prev = None
    row_cur = [mp.iv.mpf(0)] * (Jmax + 1)
    row_cur[0] = d - c
    for j in range(1, Jmax + 1):
        row_cur[j] = ((Pd[j + 1] - Pd[j - 1]) - (Pc[j + 1] - Pc[j - 1])) / (2 * j + 1)

    delta = alpha - beta
    out = [[mp.iv.mpf(0)] * M_cols for _ in range(N_rows)]
    for j in range(N_rows):
        out[j][0] = row_cur[j]

    for k in range(0, M_cols - 1):
        top_j = Jmax - k - 1
        row_nxt = [mp.iv.mpf(0)] * (top_j + 1)
        c1 = mp.iv.mpf(2 * k + 1) / (k + 1)
        c2 = mp.iv.mpf(k) / (k + 1)
        val0 = c1 * (row_cur[1] + delta * row_cur[0])
        if k > 0:
            val0 -= c2 * row_prev[0]
        row_nxt[0] = val0
        for j in range(1, top_j + 1):
            xj = (mp.iv.mpf(j + 1) * row_cur[j + 1] + mp.iv.mpf(j) * row_cur[j - 1]) / (2 * j + 1)
            val = c1 * (xj + delta * row_cur[j])
            if k > 0:
                val -= c2 * row_prev[j]
            row_nxt[j] = val
        row_prev = row_cur
        row_cur = row_nxt
        for j in range(N_rows):
            out[j][k + 1] = row_cur[j]
    return out


def exact_ldl_verify(mat: list[list[Fraction]]) -> tuple[bool, list[Fraction]]:
    """
    Exact-Q unpivoted LDL^T factorization over Fraction.
    Returns (True, D) iff mat = L D L^T with strictly positive D[i] > 0 for all i.
    """
    n = len(mat)
    L = [[Fraction(0)] * n for _ in range(n)]
    D = [Fraction(0)] * n
    for j in range(n):
        s = mat[j][j]
        for k in range(j):
            s -= L[j][k] * L[j][k] * D[k]
        if s <= 0:
            return False, D
        D[j] = s
        L[j][j] = Fraction(1)
        inv_dj = Fraction(1) / s
        for i in range(j + 1, n):
            t = mat[i][j]
            for k in range(j):
                t -= L[i][k] * L[j][k] * D[k]
            L[i][j] = t * inv_dj
    return True, D


def certify_support(
    a_str: str,
    N: int,
    M: int,
    Pmax: int,
    eta_frac: Fraction,
    iv_dps: int,
    mid_bits: int,
    write_output: bool = True,
):
    t0 = time.time()
    mp.iv.dps = iv_dps
    mp.mp.dps = iv_dps  # only used for exploratory s_pi target selection (never for proof!)

    a_frac = Fraction(a_str)
    a_iv = iv_from_frac(a_frac)
    pi_iv = mp.iv.pi
    gamma_iv = mp.iv.euler
    log2_iv = mp.iv.log(2)
    c_a_iv = mp.iv.log(a_iv) + mp.iv.log(2 * pi_iv) + gamma_iv

    # 1. Exact rational global smooth remainder bound r_sm(a, Pmax)
    ratio = 2 * a_frac / 3
    h_tail = Fraction(2, 3) * (ratio ** (Pmax + 1)) / (1 - ratio)
    fe = Pmax + 1 if (Pmax + 1) % 2 == 0 else Pmax + 2
    cosh_tail = Fraction(2) * (a_frac ** fe) / math.factorial(fe) / (1 - a_frac * a_frac / ((fe + 1) * (fe + 2)))
    r_sm_frac = 2 * a_frac * (h_tail + cosh_tail)

    # 2. Exact active prime powers and Schur row-sum norm bound rho_prime(a) in mp.iv
    terms = []
    max_n_check = int(math.exp(2 * float(a_frac))) + 2
    for n in range(2, max_n_check + 1):
        tmp = n
        pf = None
        for d in range(2, int(math.sqrt(n)) + 1):
            if tmp % d == 0:
                pf = d
                while tmp % d == 0:
                    tmp //= d
                break
        if pf is None:
            lam_iv = mp.iv.log(n)
        elif tmp == 1:
            lam_iv = mp.iv.log(pf)
        else:
            continue
        h_iv = mp.iv.log(n) / a_iv
        if h_iv.b < 2:
            terms.append((n, lam_iv / mp.iv.sqrt(n), h_iv))
        elif h_iv.a <= 2:
            raise ValueError(f"Ambiguous channel boundary for n={n} at a={a_str}")

    # Rigorous breakpoint ordering for piecewise-constant Schur test & G_T_tot subintervals
    raw_pts = [mp.iv.mpf(-1), mp.iv.mpf(1)]
    for _, _, h_iv in terms:
        raw_pts.append(1 - h_iv)
        raw_pts.append(-1 + h_iv)
    # Sort by midpoint and verify strict non-overlap between distinct breakpoints
    raw_pts.sort(key=lambda z: z.mid)
    pts = [raw_pts[0]]
    for pt in raw_pts[1:]:
        if pt.a <= pts[-1].b:
            raise ValueError("Overlapping breakpoint intervals — increase iv_dps!")
        pts.append(pt)

    # Rigorous Schur-test row-sum bound across every subinterval [pts[s], pts[s+1]]
    rho_prime_iv = mp.iv.mpf(0)
    sub_active = []
    for s_idx in range(len(pts) - 1):
        lo, hi = pts[s_idx], pts[s_idx + 1]
        act_m = []
        act_p = []
        row_sum = mp.iv.mpf(0)
        for n, w_iv, h_iv in terms:
            # Active T_h: x - h >= -1  <=>  x >= -1 + h
            if lo.a >= (-1 + h_iv).a - mp.mpf(10) ** (-(iv_dps - 5)) and (lo + hi).mid / 2 - h_iv.mid > -1:
                assert lo.a >= (-1 + h_iv).a - mp.mpf(10) ** (-(iv_dps - 20))
                act_m.append((n, w_iv, h_iv))
                row_sum += w_iv
            # Active T_{-h}: x + h <= 1  <=>  x <= 1 - h
            if hi.b <= (1 - h_iv).b + mp.mpf(10) ** (-(iv_dps - 5)) and (lo + hi).mid / 2 + h_iv.mid < 1:
                assert hi.b <= (1 - h_iv).b + mp.mpf(10) ** (-(iv_dps - 20))
                act_p.append((n, w_iv, h_iv))
                row_sum += w_iv
        sub_active.append((lo, hi, act_m, act_p))
        if row_sum.b > rho_prime_iv.b:
            rho_prime_iv = row_sum

    # 3. Exact smooth kernel K_P^(a) in mp.iv
    bs = bernoulli_numbers(Pmax + 2)
    scoeffs_frac = []
    scoeffs_iv = []
    for p in range(Pmax + 1):
        hc = bernoulli_poly(p + 1, Fraction(3, 4), bs) * (2 ** p) / math.factorial(p + 1)
        cc = -Fraction(2, (2 ** p) * math.factorial(p)) if p % 2 == 0 else Fraction(0)
        cf = -a_frac * (hc + cc) * (a_frac ** p)
        scoeffs_frac.append(cf)
        scoeffs_iv.append(iv_from_frac(cf))

    # Exact rational ||K_P||_HS^2 = sum_{p1, p2} c_{p1} c_{p2} * 2^{p1+p2+3} / ((p1+p2+1)(p1+p2+2))
    hs_tot_sq_frac = Fraction(0)
    for p1 in range(Pmax + 1):
        c1 = scoeffs_frac[p1]
        for p2 in range(Pmax + 1):
            r = p1 + p2
            hs_tot_sq_frac += c1 * scoeffs_frac[p2] * Fraction(1 << (r + 3), (r + 1) * (r + 2))
    hs_tot_sq_iv = iv_from_frac(hs_tot_sq_frac)

    Kdeg = max(M, N + Pmax + 1)
    work_sz = Kdeg + 2
    norms_iv = [mp.iv.sqrt(mp.iv.mpf(2 * d + 1) / 2) for d in range(work_sz)]
    links_iv = [mp.iv.mpf(d + 1) / mp.iv.sqrt(mp.iv.mpf((2 * d + 1) * (2 * d + 3))) for d in range(work_sz - 1)]

    mons_iv = [[mp.iv.mpf(0)] * work_sz]
    mons_iv[0][0] = mp.iv.sqrt(2)
    for _ in range(Pmax):
        prev = mons_iv[-1]
        cur = [mp.iv.mpf(0)] * work_sz
        for d in range(work_sz - 1):
            if prev[d + 1] != 0:
                cur[d] += links_iv[d] * prev[d + 1]
            if prev[d] != 0:
                cur[d + 1] += links_iv[d] * prev[d]
        mons_iv.append(cur)

    Kcols = [[mp.iv.mpf(0)] * Kdeg for _ in range(N)]
    for p in range(0, Pmax + 1, 2):
        cp = scoeffs_iv[p]
        for lp in range(p + 1):
            rp = p - lp
            w = cp * math.comb(p, lp) * ((-1) ** rp)
            ml, mr = mons_iv[lp], mons_iv[rp]
            for j in range(min(N, rp + 1)):
                if mr[j] == 0:
                    continue
                wj = w * mr[j]
                for q in range(lp % 2, lp + 1, 2):
                    if ml[q] != 0:
                        Kcols[j][q] += wj * ml[q]
    for j in range(N):
        std = {j: norms_iv[j]}
        for step in range(1, Pmax + 2):
            nxt = {}
            for d, val in std.items():
                if d == 0:
                    nxt[0] = nxt.get(0, mp.iv.mpf(0)) + val
                    nxt[1] = nxt.get(1, mp.iv.mpf(0)) + val
                else:
                    inv = val / (2 * d + 1)
                    nxt[d + 1] = nxt.get(d + 1, mp.iv.mpf(0)) + inv
                    nxt[d - 1] = nxt.get(d - 1, mp.iv.mpf(0)) - inv
            std = nxt
            p = step - 1
            if p % 2 == 1 and p <= Pmax:
                cp = scoeffs_iv[p]
                fac = 2 * math.factorial(p)
                for q, val in std.items():
                    if q < Kdeg:
                        Kcols[j][q] += cp * fac * val / norms_iv[q]
                for lp in range(p + 1):
                    rp = p - lp
                    if j > rp:
                        continue
                    w = -cp * math.comb(p, lp) * ((-1) ** rp) * mons_iv[rp][j]
                    if w == 0:
                        continue
                    ml = mons_iv[lp]
                    for q in range(lp % 2, lp + 1, 2):
                        if ml[q] != 0:
                            Kcols[j][q] += w * ml[q]

    # Exact HS tail bound on ||P_{H1} K_P P_{H1}|| <= sqrt(hs_tot_sq - hs_00 - 2*hs_01)
    hs_00 = mp.iv.mpf(0)
    hs_01 = mp.iv.mpf(0)
    for j in range(N):
        for q in range(j % 2, N, 2):
            hs_00 += Kcols[j][q] * Kcols[j][q]
        for q in range(N if (N - j) % 2 == 0 else N + 1, Kdeg, 2):
            hs_01 += Kcols[j][q] * Kcols[j][q]
    hs_11_sq = hs_tot_sq_iv - hs_00 - 2 * hs_01
    if hs_11_sq.b < 0:
        raise ValueError("Negative HS upper bound — impossible!")
    eps_K_iv = mp.iv.sqrt(mp.iv.mpf([0, hs_11_sq.b]))

    # Harmonic numbers H_q and exact lower bounds d_q = H_q - c_a - rho_prime - eps_K
    H_iv = [mp.iv.mpf(0)]
    for q in range(1, M + 2):
        H_iv.append(H_iv[-1] + mp.iv.mpf(1) / q)
    shift_floor_iv = c_a_iv + rho_prime_iv + eps_K_iv
    d_N_iv = H_iv[N] - shift_floor_iv
    d_M_iv = H_iv[M] - shift_floor_iv
    assert d_N_iv.a > 0, f"d_N not positive: {d_N_iv}"

    # 4. Exact V entries in mp.iv
    V_diag = []
    for j in range(N):
        s = mp.iv.mpf(1) - log2_iv
        for m in range(1, j + 1):
            s += mp.iv.mpf(1) / (m * (2 * m - 1) * (2 * m + 1))
        V_diag.append(s)

    def Ventry(j: int, q: int):
        if (j + q) % 2 != 0:
            return mp.iv.mpf(0)
        if j == q:
            return V_diag[j]
        return mp.iv.sqrt(mp.iv.mpf((2 * j + 1) * (2 * q + 1))) / (abs(q - j) * (q + j + 1))

    # 5. Exact Bonnet shift recurrence in mp.iv for Tcols (N x M) — ZERO quadrature!
    Tcols = [[mp.iv.mpf(0)] * M for _ in range(N)]
    for _n, w_iv, h_iv in terms:
        # I1[q][j] = int_{-1+h}^1 P_q(x) P_j(x - h) dx   (M rows, N cols -> only N steps!)
        I1 = iv_shift_integrals(M, N, -1 + h_iv, mp.iv.mpf(1), mp.iv.mpf(0), h_iv)
        # I2[q][j] = int_{-1+h}^1 P_q(x - h) P_j(x) dx
        I2 = iv_shift_integrals(M, N, -1 + h_iv, mp.iv.mpf(1), h_iv, mp.iv.mpf(0))
        for j in range(N):
            nj = w_iv * norms_iv[j]
            for q in range(j % 2, M, 2):
                Tcols[j][q] += nj * norms_iv[q] * (I1[q][j] + I2[q][j])

    # 6. Exact Bonnet shift recurrence in mp.iv for G_T_tot = <T_prime phi_j, T_prime phi_k> — ZERO quadrature!
    G_T_tot = [[mp.iv.mpf(0)] * N for _ in range(N)]
    for lo, hi, act_m, act_p in sub_active:
        shifts = [(w_iv, h_iv) for _, w_iv, h_iv in act_m] + [(w_iv, -h_iv) for _, w_iv, h_iv in act_p]
        ns = len(shifts)
        for u_idx in range(ns):
            wu, au = shifts[u_idx]
            for v_idx in range(u_idx, ns):
                wv, av = shifts[v_idx]
                Iuv = iv_shift_integrals(N, N, lo, hi, au, av)
                cuv = wu * wv
                if u_idx == v_idx:
                    for j in range(N):
                        for k in range(j, N, 2):
                            val = cuv * norms_iv[j] * norms_iv[k] * Iuv[j][k]
                            G_T_tot[j][k] += val
                            if j != k:
                                G_T_tot[k][j] += val
                else:
                    for j in range(N):
                        for k in range(j, N, 2):
                            val = cuv * norms_iv[j] * norms_iv[k] * (Iuv[j][k] + Iuv[k][j])
                            G_T_tot[j][k] += val
                            if j != k:
                                G_T_tot[k][j] += val

    # 7. Exact Parseval tail G_T_far = G_T_tot - sum_{q < M} Tcols[j][q] * Tcols[k][q]
    G_T_far = [[mp.iv.mpf(0)] * N for _ in range(N)]
    for j in range(N):
        for k in range(j, N, 2):
            s = G_T_tot[j][k]
            for q in range(j % 2, M, 2):
                s -= Tcols[j][q] * Tcols[k][q]
            G_T_far[j][k] = s
            G_T_far[k][j] = s

    # 8. Exact Telescoping Infinite-Tail Parseval Identity for G_VK_far
    def V2_tail_iv(j: int, k: int, M_cut: int):
        q0 = M_cut if (M_cut - j) % 2 == 0 else M_cut + 1
        if j == k:
            r0 = (q0 - j) // 2
            m0 = (q0 + j) // 2
            s_even = (pi_iv * pi_iv) / 24
            for r in range(1, r0):
                s_even -= mp.iv.mpf(1) / (4 * r * r)
            s_odd = (pi_iv * pi_iv) / 8
            for m in range(m0):
                s_odd -= mp.iv.mpf(1) / ((2 * m + 1) ** 2)
            return s_even - s_odd
        aa, bb = min(j, k), max(j, k)
        t1 = mp.iv.mpf(0)
        for r in range((q0 - bb) // 2, (q0 - aa) // 2):
            t1 += mp.iv.mpf(1) / (2 * r)
        t2 = mp.iv.mpf(0)
        for m in range((q0 + aa) // 2, (q0 + bb) // 2):
            t2 -= mp.iv.mpf(1) / (2 * m + 1)
        return mp.iv.sqrt(mp.iv.mpf((2 * aa + 1) * (2 * bb + 1))) / (bb * (bb + 1) - aa * (aa + 1)) * (t1 + t2)

    G_VK_far = [[mp.iv.mpf(0)] * N for _ in range(N)]
    for j in range(N):
        for k in range(j, N, 2):
            s = V2_tail_iv(j, k, M)
            for q in range(M if (M - j) % 2 == 0 else M + 1, Kdeg, 2):
                vjq, vkq = Ventry(j, q), Ventry(k, q)
                kjq, kkq = Kcols[j][q], Kcols[k][q]
                s += vjq * kkq + kjq * vkq + kjq * kkq
            G_VK_far[j][k] = s
            G_VK_far[k][j] = s

    # 9. Assemble interval Schur matrix S in mp.iv
    S = [[mp.iv.mpf(0)] * N for _ in range(N)]
    for j in range(N):
        S[j][j] = H_iv[j] - c_a_iv
        for k in range(j, N, 2):
            val = Ventry(j, k) + Kcols[j][k] - Tcols[j][k]
            S[j][k] += val
            if j != k:
                S[k][j] += val

    # Subtract mid-band [N, M) using exact positive lower endpoint of d_q!
    for q in range(N, M):
        dq_lo = mp.iv.mpf((H_iv[q] - shift_floor_iv).a)
        assert dq_lo.a > 0
        inv_dq = mp.iv.mpf(1) / dq_lo
        vq = [Ventry(j, q) + Kcols[j][q] - Tcols[j][q] for j in range(N)]
        for j in range(q % 2, N, 2):
            vj = vq[j] * inv_dq
            for k in range(j, N, 2):
                val = vj * vq[k]
                S[j][k] -= val
                if j != k:
                    S[k][j] -= val

    # Subtract infinite-tail Cauchy-Schwarz majorant on [M, infty) using positive lower endpoint of d_M!
    dM_lo = mp.iv.mpf(d_M_iv.a)
    eta_iv = iv_from_frac(eta_frac)
    c_T = (1 + eta_iv) / dM_lo
    c_VK = (1 + 1 / eta_iv) / dM_lo
    for j in range(N):
        for k in range(j, N, 2):
            val = c_VK * G_VK_far[j][k] + c_T * G_T_far[j][k]
            S[j][k] -= val
            if j != k:
                S[k][j] -= val

    # Trace upper bound on ||B_pi||^2 for Lemma 5.3 block coercivity transport!
    tr_e_iv = mp.iv.mpf(0)
    tr_o_iv = mp.iv.mpf(0)
    for j in range(N):
        tj = (1 + 1 / eta_iv) * G_VK_far[j][j] + (1 + eta_iv) * G_T_far[j][j]
        for q in range(N if (N - j) % 2 == 0 else N + 1, M, 2):
            vjq = Ventry(j, q) + Kcols[j][q] - Tcols[j][q]
            tj += vjq * vjq
        if j % 2 == 0:
            tr_e_iv += tj
        else:
            tr_o_iv += tj

    # 10. Extract EXACT dyadic-rational symmetric matrices + Weyl/Gershgorin radius + exact-Q LDL^T!
    d_N_lo_q = iv_lower_frac(d_N_iv, bits=96)
    d_M_lo_q = iv_lower_frac(d_M_iv, bits=96)
    rho_prime_hi_q = iv_upper_frac(rho_prime_iv, bits=96)
    eps_K_hi_q = iv_upper_frac(eps_K_iv, bits=96)
    b_e_sq_hi_q = iv_upper_frac(tr_e_iv, bits=96)
    b_o_sq_hi_q = iv_upper_frac(tr_o_iv, bits=96)
    b_e_hi_q = iv_upper_frac(mp.iv.sqrt(mp.iv.mpf([0, tr_e_iv.b])), bits=96)
    b_o_hi_q = iv_upper_frac(mp.iv.sqrt(mp.iv.mpf([0, tr_o_iv.b])), bits=96)

    sectors = {}
    for label, parity, b_hi_q in [("even", 0, b_e_hi_q), ("odd", 1, b_o_hi_q)]:
        idxs = list(range(parity, N, 2))
        dim = len(idxs)
        M_q = [[Fraction(0)] * dim for _ in range(dim)]
        R_q = [[Fraction(0)] * dim for _ in range(dim)]
        for i_loc, j in enumerate(idxs):
            for k_loc in range(i_loc, dim):
                k = idxs[k_loc]
                m_f, r_f = iv_mid_and_rad_frac(S[j][k], bits=mid_bits)
                M_q[i_loc][k_loc] = m_f
                M_q[k_loc][i_loc] = m_f
                R_q[i_loc][k_loc] = r_f
                R_q[k_loc][i_loc] = r_f

        # Exact Weyl/Gershgorin radius delta_pi = max_i sum_j R_q[i][j]
        delta_q = max(sum(R_q[i]) for i in range(dim))

        # Exploratory midpoint eigenvalue to pick clean exact rational target s_pi (NOT part of proof!)
        M_mp = mp.matrix([[mp.mpf(M_q[i][k].numerator) / mp.mpf(M_q[i][k].denominator) for k in range(dim)] for i in range(dim)])
        evs, _ = mp.eigh(M_mp)
        ev_min = evs[0]
        margin = ev_min - mp.mpf(delta_q.numerator) / mp.mpf(delta_q.denominator)
        assert margin > 0, f"a={a_str} {label}: margin <= 0! ev_min={mp.nstr(ev_min, 5)}, delta={mp.nstr(float(delta_q), 5)}"

        # Pick clean decimal-rational s_pi at ~99.5% of margin (3 sig digits)
        exp10 = int(mp.floor(mp.log10(margin)))
        mant = int(mp.floor(margin * (mp.mpf(10) ** (3 - exp10)) * mp.mpf('0.995')))
        s_q = Fraction(mant, 10 ** (3 - exp10)) if (3 - exp10) >= 0 else Fraction(mant * (10 ** (exp10 - 3)), 1)

        # RIGOROUS EXACT-Q LDL^T CERTIFICATION of M_q - (delta_q + s_q) * I > 0 !!
        shift_q = delta_q + s_q
        A_cert = [[M_q[i][k] - (shift_q if i == k else Fraction(0)) for k in range(dim)] for i in range(dim)]
        ok_ldl, D_ldl = exact_ldl_verify(A_cert)
        assert ok_ldl, f"a={a_str} {label}: Exact-Q LDL^T FAILED for s_q={float(s_q):.6e}!"

        # Exact-Q full Hilbert-space coercivity transport (Lemma 5.3) minus global r_sm!
        # c_full = 1 / ((1 + b/d)^2 / s + 1/d) - r_sm
        one_plus_bd = Fraction(1) + b_hi_q / d_N_lo_q
        denom_q = (one_plus_bd * one_plus_bd) / s_q + Fraction(1) / d_N_lo_q
        full_before_rsm_q = Fraction(1) / denom_q
        full_cert_q = full_before_rsm_q - r_sm_frac
        assert full_cert_q > 0, f"a={a_str} {label}: full_cert_q <= 0!"

        sectors[label] = {
            "dim": dim,
            "delta_q": f"{delta_q.numerator}/{delta_q.denominator}",
            "delta_approx": mp.nstr(mp.mpf(delta_q.numerator) / mp.mpf(delta_q.denominator), 6),
            "s_schur_q": f"{s_q.numerator}/{s_q.denominator}",
            "s_schur_approx": mp.nstr(mp.mpf(s_q.numerator) / mp.mpf(s_q.denominator), 6),
            "b_upper_q": f"{b_hi_q.numerator}/{b_hi_q.denominator}",
            "b_upper_approx": mp.nstr(mp.mpf(b_hi_q.numerator) / mp.mpf(b_hi_q.denominator), 6),
            "full_before_rsm_q": f"{full_before_rsm_q.numerator}/{full_before_rsm_q.denominator}",
            "full_cert_q": f"{full_cert_q.numerator}/{full_cert_q.denominator}",
            "full_cert_approx": mp.nstr(mp.mpf(full_cert_q.numerator) / mp.mpf(full_cert_q.denominator), 6),
            "ldl_min_pivot_approx": mp.nstr(min(mp.mpf(x.numerator) / mp.mpf(x.denominator) for x in D_ldl), 6),
            "ldl_verified": True,
            "M_q_upper_tri": [
                [f"{M_q[i][k].numerator}/{M_q[i][k].denominator}" for k in range(i, dim)]
                for i in range(dim)
            ],
        }

    dt = time.time() - t0
    cert_obj = {
        "a": a_str,
        "N": N,
        "M": M,
        "Pmax": Pmax,
        "eta": f"{eta_frac.numerator}/{eta_frac.denominator}",
        "iv_dps": iv_dps,
        "mid_bits": mid_bits,
        "active_prime_powers": [n for n, _, _ in terms],
        "rho_prime_upper_q": f"{rho_prime_hi_q.numerator}/{rho_prime_hi_q.denominator}",
        "rho_prime_approx": mp.nstr(mp.mpf(rho_prime_hi_q.numerator) / mp.mpf(rho_prime_hi_q.denominator), 8),
        "eps_K_H1_upper_q": f"{eps_K_hi_q.numerator}/{eps_K_hi_q.denominator}",
        "eps_K_H1_approx": mp.nstr(mp.mpf(eps_K_hi_q.numerator) / mp.mpf(eps_K_hi_q.denominator), 6),
        "r_sm_q": f"{r_sm_frac.numerator}/{r_sm_frac.denominator}",
        "r_sm_approx": mp.nstr(mp.mpf(r_sm_frac.numerator) / mp.mpf(r_sm_frac.denominator), 6),
        "d_N_lower_q": f"{d_N_lo_q.numerator}/{d_N_lo_q.denominator}",
        "d_N_approx": mp.nstr(mp.mpf(d_N_lo_q.numerator) / mp.mpf(d_N_lo_q.denominator), 8),
        "d_M_lower_q": f"{d_M_lo_q.numerator}/{d_M_lo_q.denominator}",
        "d_M_approx": mp.nstr(mp.mpf(d_M_lo_q.numerator) / mp.mpf(d_M_lo_q.denominator), 8),
        "generation_seconds": round(dt, 2),
        "sectors": sectors,
    }
    tag = a_str.replace(".", "")
    out_path = DATA_DIR.joinpath(f"weil_cert_a{tag}.json")
    raw_bytes = (json.dumps(cert_obj, indent=2) + "\n").encode("utf-8")
    if write_output:
        out_path.write_bytes(raw_bytes)
    sha = hashlib.sha256(raw_bytes).hexdigest()
    print(
        f"CERT_PASS a={a_str} [{dt:.1f}s] (N={N}, M={M}, P={Pmax}, iv_dps={iv_dps}): "
        f"EVEN Schur>={sectors['even']['s_schur_approx']} Full>={sectors['even']['full_cert_approx']} (delta={sectors['even']['delta_approx']}) | "
        f"ODD Schur>={sectors['odd']['s_schur_approx']} Full>={sectors['odd']['full_cert_approx']} | sha256={sha[:16]}...",
        flush=True,
    )
    return cert_obj


def main():
    configs = [
        ("0.72", 44, 80, 60, Fraction(7, 20), 110, 140),
        ("0.80", 52, 96, 80, Fraction(7, 20), 130, 150),
        ("0.85", 76, 140, 95, Fraction(7, 20), 160, 160),
        ("0.90", 92, 172, 124, Fraction(7, 20), 190, 170),
    ]
    summary = []
    for cfg in configs:
        c = certify_support(*cfg)
        summary.append({
            "a": c["a"],
            "N": c["N"],
            "M": c["M"],
            "Pmax": c["Pmax"],
            "iv_dps": c["iv_dps"],
            "active_prime_powers": c["active_prime_powers"],
            "d_N_approx": c["d_N_approx"],
            "d_M_approx": c["d_M_approx"],
            "eps_K_H1_approx": c["eps_K_H1_approx"],
            "r_sm_approx": c["r_sm_approx"],
            "even_schur_approx": c["sectors"]["even"]["s_schur_approx"],
            "even_full_approx": c["sectors"]["even"]["full_cert_approx"],
            "even_delta_approx": c["sectors"]["even"]["delta_approx"],
            "odd_schur_approx": c["sectors"]["odd"]["s_schur_approx"],
            "odd_full_approx": c["sectors"]["odd"]["full_cert_approx"],
            "odd_delta_approx": c["sectors"]["odd"]["delta_approx"],
            "generation_seconds": c["generation_seconds"],
        })
    DATA_DIR.joinpath("weil_certificates_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print("ALL_4_SUPPORTS_CERTIFIED_IN_MPMATH_IV_AND_EXACT_Q_LDL=True")


if __name__ == "__main__":
    main()
