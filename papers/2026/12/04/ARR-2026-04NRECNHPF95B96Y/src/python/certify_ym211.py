#!/usr/bin/env python3
"""
YM-211 (ARR-2026-04NRECNHPF95B96Y) — Breakthrough #108 (Round 2):
Standalone Zero-Float Certifier for:
  1. Exact D_4 l_1-shell cardinality N_{D_4}^{l_1}(2s) = (32/3) s(2s^2 + 1),
     closed-form rational tail generating function T_{D_4}(S, q),
     and exact Jacobi-theta l_2-shell law N_{D_4}^{l_2}(2m) = 24 sum_{d|m, 2 not| d} d.
  2. Two-sided outward-rounded Rump Neumann-series certification of the 12x12 Woodbury
     operator M_2(z_2) at z_2 = (1/2)(k_0 + i eta u_hat) for strictly OS-RP Q_OS (kappa = 5/2)
     across four crystallographic complex-strip ray families (+ax0, +ax1, +dg, +fd) at the
     8 discrete strip levels eta in {0, 2/5, 7/10, 9/10, 19/20, 1, 21/20, 11/10}, certifying
     both upper AND lower inverse-norm bounds, nonvanishing scalar gauge denominators,
     strict dominance of +ax1, and two-sided anisotropy ratio enclosures.
  3. Airtight Two-Zone Hybrid discrete summation-by-parts (discrete IBP) + exact closed-form
     outer-tail T_{D_4}(S_1+1, e^{-1}) Combes-Thomas analysis across inner cutoffs S_1 = 4..11
     at delta = 3/50, h(S_1) = 3/(4 S_1), strictly enforcing 2 S_1 h(S_1) = 3/2 < pi/2
     and h(S_1) <= 2 sqrt(3) delta everywhere on the discrete-IBP zone.

Zero float literals, zero float() calls, zero numpy/scipy/math imports (AST-audited).
"""
from __future__ import annotations

import ast
import ctypes
import json
import os
import pathlib
import time
from fractions import Fraction
from mpmath import iv, mp

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
if os.name == "nt":
    try:
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
    except Exception:
        pass

mp.dps = 36
iv.dps = 28

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUT_JSON = DATA_DIR / "certified_ym211.json"


# ==============================================================================
# 0. Zero-Float Interval Helpers
# ==============================================================================
def iv_frac(f: Fraction):
    return iv.mpf(f.numerator) / iv.mpf(f.denominator)


def iv_rat(p: int, q: int = 1):
    return iv.mpf(p) / iv.mpf(q)


def ivc_zero():
    return iv.mpc(iv.mpf(0), iv.mpf(0))


def ivc_from_real(x):
    return iv.mpc(x, iv.mpf(0))


def ivc_exp_i(z):
    a = z.real
    b = z.imag
    eb = iv.exp(-b)
    return iv.mpc(eb * iv.cos(a), eb * iv.sin(a))


def ivc_abs_bounds(z):
    re = z.real
    im = z.imag
    r_hi = max(abs(mp.mpf(re.a)), abs(mp.mpf(re.b)))
    i_hi = max(abs(mp.mpf(im.a)), abs(mp.mpf(im.b)))
    r_lo = mp.mpf(0) if (mp.mpf(re.a) <= 0 <= mp.mpf(re.b)) else min(abs(mp.mpf(re.a)), abs(mp.mpf(re.b)))
    i_lo = mp.mpf(0) if (mp.mpf(im.a) <= 0 <= mp.mpf(im.b)) else min(abs(mp.mpf(im.a)), abs(mp.mpf(im.b)))
    lo = mp.mpf(iv.sqrt(iv.mpf(r_lo) ** 2 + iv.mpf(i_lo) ** 2).a)
    hi = mp.mpf(iv.sqrt(iv.mpf(r_hi) ** 2 + iv.mpf(i_hi) ** 2).b)
    return lo, hi


def ivc_abs_hi(z) -> mp.mpf:
    return ivc_abs_bounds(z)[1]


def ivc_abs_lo(z) -> mp.mpf:
    return ivc_abs_bounds(z)[0]


def fmt_dec(val, digits: int = 5, mode: str = "nearest") -> str:
    scale = 10 ** digits
    if isinstance(val, Fraction):
        num = val.numerator * scale
        den = val.denominator
        neg = num < 0
        num = -num if neg else num
        q, r = divmod(num, den)
        if mode == "nearest" and 2 * r >= den:
            q += 1
        elif mode == "ceil" and not neg and r > 0:
            q += 1
        elif mode == "floor" and neg and r > 0:
            q += 1
        s = f"{q // scale}.{q % scale:0{digits}d}"
        return ("-" + s) if (neg and q > 0) else s
    m = mp.mpf(val)
    neg = m < 0
    am = -m if neg else m
    scaled = am * mp.mpf(scale)
    if mode == "floor":
        q = int(mp.ceil(scaled)) if neg else int(mp.floor(scaled))
    elif mode == "ceil":
        q = int(mp.floor(scaled)) if neg else int(mp.ceil(scaled))
    else:
        q = int(mp.floor(scaled + mp.mpf(1) / mp.mpf(2)))
    s = f"{q // scale}.{q % scale:0{digits}d}"
    return ("-" + s) if (neg and q > 0) else s


def fmt_sci_hi(val: mp.mpf) -> str:
    m = mp.mpf(val)
    if m <= 0:
        return "0"
    exp10 = int(mp.floor(mp.log10(m)))
    mant = m * (mp.mpf(10) ** (-exp10))
    q = int(mp.ceil(mant * mp.mpf(100)))
    if q >= 1000:
        q //= 10
        exp10 += 1
    return f"{q // 100}.{q % 100:02d}e{exp10:+d}"


def fmt_sci_lo(val: mp.mpf) -> str:
    m = mp.mpf(val)
    if m <= 0:
        return "0"
    exp10 = int(mp.floor(mp.log10(m)))
    mant = m * (mp.mpf(10) ** (-exp10))
    q = int(mp.floor(mant * mp.mpf(100)))
    if q < 100:
        q = 100
    return f"{q // 100}.{q % 100:02d}e{exp10:+d}"


# ==============================================================================
# 1. Exact D_4 l_1-Shell & Jacobi-Theta l_2-Shell Combinatorics + Closed-Form Tail
# ==============================================================================
def exact_d4_l1_shell_formula(s: int) -> int:
    assert s >= 1
    num = 32 * s * (2 * s * s + 1)
    assert num % 3 == 0
    return num // 3


def exact_d4_l1_ball_formula(s: int) -> int:
    num = 16 * (s ** 4) + 32 * (s ** 3) + 32 * (s ** 2) + 16 * s
    assert num % 3 == 0
    return 1 + num // 3


def exact_d4_l2_jacobi_formula(m: int) -> int:
    assert m >= 1
    return 24 * sum(d for d in range(1, m + 1) if m % d == 0 and d % 2 != 0)


def exact_d4_tail_rational(S: int, q: Fraction) -> Fraction:
    assert S >= 1 and 0 < q < 1
    omq = Fraction(1, 1) - q
    poly = (
        Fraction(S * (2 * S * S + 1), 1) * (omq ** 3)
        + Fraction(6 * S * S + 6 * S + 3, 1) * q * (omq ** 2)
        + Fraction(12 * S + 12, 1) * (q ** 2) * omq
        + Fraction(12, 1) * (q ** 3)
    )
    return Fraction(32, 3) * (q ** S) * poly / (omq ** 4)


def exact_d4_tail_iv(S: int, q_iv):
    omq = iv.mpf(1) - q_iv
    poly = (
        iv.mpf(S * (2 * S * S + 1)) * (omq ** 3)
        + iv.mpf(6 * S * S + 6 * S + 3) * q_iv * (omq ** 2)
        + iv.mpf(12 * S + 12) * (q_iv ** 2) * omq
        + iv.mpf(12) * (q_iv ** 3)
    )
    return (iv.mpf(32) / iv.mpf(3)) * (q_iv ** S) * poly / (omq ** 4)


def enumerate_d4_shells(max_m: int = 8):
    l1_counts = {m: 0 for m in range(1, max_m + 1)}
    l2_counts = {m: 0 for m in range(1, max_m + 1)}
    R = 2 * max_m
    for x0 in range(-R, R + 1):
        rem0 = R - abs(x0)
        for x1 in range(-rem0, rem0 + 1):
            rem1 = rem0 - abs(x1)
            for x2 in range(-rem1, rem1 + 1):
                rem2 = rem1 - abs(x2)
                for x3 in range(-rem2, rem2 + 1):
                    if ((x0 + x1 + x2 + x3) & 1) != 0:
                        continue
                    n1 = abs(x0) + abs(x1) + abs(x2) + abs(x3)
                    if n1 > 0 and n1 <= 2 * max_m:
                        l1_counts[n1 // 2] += 1
                    n2 = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
                    if n2 > 0 and n2 <= 2 * max_m:
                        l2_counts[n2 // 2] += 1
    return l1_counts, l2_counts


# ==============================================================================
# 2. Exact D_4 -> 2D_4* -> 2D_4 Q_OS Geometry & Two-Sided 12x12 Rump Woodbury Engine
# ==============================================================================
def add4(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2], u[3] + v[3])


def sub4(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2], u[3] - v[3])


def neg4(u):
    return (-u[0], -u[1], -u[2], -u[3])


def dot4(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2] + u[3] * v[3]


def mul_M(x):
    return (x[0] + x[1], x[0] - x[1], x[2] + x[3], x[2] - x[3])


def is_pos_vec(v):
    for c in v:
        if c != 0:
            return c > 0
    return False


def build_lattices():
    roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            for s1 in (-1, 1):
                for s2 in (-1, 1):
                    v = [0, 0, 0, 0]
                    v[i] = s1
                    v[j] = s2
                    roots.append(tuple(v))
    pos_d4 = sorted([v for v in roots if is_pos_vec(v)])
    pos_d4_idx = {v: idx for idx, v in enumerate(pos_d4)}
    croots = sorted(set(mul_M(r) for r in roots))
    pos_2d4s = sorted([v for v in croots if is_pos_vec(v)])
    pos_2d4s_idx = {v: idx for idx, v in enumerate(pos_2d4s)}
    pos_2d4 = [tuple(2 * c for c in r) for r in pos_d4]
    return roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4


def canon_link(x, r, pos_idx):
    if r in pos_idx:
        return x, pos_idx[r], 1
    nr = neg4(r)
    return add4(x, r), pos_idx[nr], -1


def build_triangles(roots, pos_d4_idx):
    rset = set(roots)
    seen = set()
    tris = []
    for r1 in roots:
        for r2 in roots:
            if dot4(r1, r2) == -1 and add4(r1, r2) in rset:
                verts = ((0, 0, 0, 0), r1, add4(r1, r2))
                for k in range(3):
                    anchor = verts[k]
                    shifted = tuple(sorted(sub4(v, anchor) for v in verts))
                    if shifted in seen:
                        break
                else:
                    seen.add(tuple(sorted(verts)))
                    v0, v1, v2 = verts
                    ed = [
                        canon_link(v0, sub4(v1, v0), pos_d4_idx),
                        canon_link(v1, sub4(v2, v1), pos_d4_idx),
                        canon_link(v2, sub4(v0, v2), pos_d4_idx),
                    ]
                    tris.append(ed)
    assert len(tris) == 32
    return tris


def build_Q_os(step: str, roots, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4):
    if step == "step1":
        fine_vecs, fine_idx, coarse_pos = set(roots), pos_d4_idx, pos_2d4s
    else:
        fine_vecs, fine_idx, coarse_pos = set(croots), pos_2d4s_idx, pos_2d4
    entries = []
    for wi, w in enumerate(coarse_pos):
        mids = sorted(m for m in fine_vecs if sub4(w, m) in fine_vecs)
        if w[0] == 0:
            mids = [m for m in mids if m[0] == 0]
        wt = Fraction(1, len(mids))
        for m in mids:
            for base, li, sg in (canon_link((0, 0, 0, 0), m, fine_idx), canon_link(m, sub4(w, m), fine_idx)):
                entries.append((wi, li, wt * sg, base))
    return entries


def mat_mul_ivc(A, B):
    n, klen, m = len(A), len(B), len(B[0])
    C = [[ivc_zero() for _ in range(m)] for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(klen):
            aik = Ai[k]
            if aik.real.a == 0 and aik.real.b == 0 and aik.imag.a == 0 and aik.imag.b == 0:
                continue
            Bk = B[k]
            for j in range(m):
                bkj = Bk[j]
                if bkj.real.a == 0 and bkj.real.b == 0 and bkj.imag.a == 0 and bkj.imag.b == 0:
                    continue
                Ci[j] += aik * bkj
    return C


def _mid_mpc(z):
    return mp.mpc((mp.mpf(z.real.a) + mp.mpf(z.real.b)) / mp.mpf(2), (mp.mpf(z.imag.a) + mp.mpf(z.imag.b)) / mp.mpf(2))


def mat_inf_norm_bounds(A):
    mx_lo = mp.mpf(0)
    mx_hi = mp.mpf(0)
    for row in A:
        s_lo = mp.mpf(0)
        s_hi = mp.mpf(0)
        for z in row:
            lo, hi = ivc_abs_bounds(z)
            s_lo += lo
            s_hi += hi
        if s_lo > mx_lo:
            mx_lo = s_lo
        if s_hi > mx_hi:
            mx_hi = s_hi
    return mx_lo, mx_hi


def mat_inf_norm_hi(A) -> mp.mpf:
    return mat_inf_norm_bounds(A)[1]


def _approx_inv_mpc(A_iv):
    n = len(A_iv)
    A = [[_mid_mpc(A_iv[i][j]) for j in range(n)] for i in range(n)]
    R = [[mp.mpc(1, 0) if i == j else mp.mpc(0, 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        best_r, best_v = col, mp.mpf(-1)
        for r in range(col, n):
            z = A[r][col]
            mag = z.real * z.real + z.imag * z.imag
            if mag > best_v:
                best_v, best_r = mag, r
        assert best_v > 0
        if best_r != col:
            A[col], A[best_r] = A[best_r], A[col]
            R[col], R[best_r] = R[best_r], R[col]
        inv_p = mp.mpc(1, 0) / A[col][col]
        Arow, Rrow = A[col], R[col]
        for j in range(col, n):
            Arow[j] *= inv_p
        for j in range(n):
            Rrow[j] *= inv_p
        for r in range(n):
            if r == col:
                continue
            fac = A[r][col]
            if fac == 0:
                continue
            Ar, Rr = A[r], R[r]
            Ar[col] = mp.mpc(0, 0)
            for j in range(col + 1, n):
                Ar[j] -= fac * Arow[j]
            for j in range(n):
                Rr[j] -= fac * Rrow[j]
    return R


def rump_verify_inv(A_iv):
    """
    Certify invertibility of A_iv via E = I - R A, ||E||_inf <= q_hi < 1/2,
    returning BOTH rigorous lower and upper bounds on ||A^{-1}||_inf:
      ((1 - 2 q_hi)/(1 - q_hi)) * ||R||_inf_lo <= ||A^{-1}||_inf <= (1/(1 - q_hi)) * ||R||_inf_hi.
    """
    n = len(A_iv)
    R_mp = _approx_inv_mpc(A_iv)
    R_iv = [[iv.mpc(iv.mpf(R_mp[i][j].real), iv.mpf(R_mp[i][j].imag)) for j in range(n)] for i in range(n)]
    RA = mat_mul_ivc(R_iv, A_iv)
    E = [[(ivc_from_real(iv.mpf(1)) - RA[i][j]) if i == j else (-RA[i][j]) for j in range(n)] for i in range(n)]
    q_hi = mat_inf_norm_hi(E)
    assert q_hi < mp.mpf(1) / mp.mpf(2), f"Rump q={q_hi}"
    R_norm_lo, R_norm_hi = mat_inf_norm_bounds(R_iv)
    fac_hi = mp.mpf((iv.mpf(1) / (iv.mpf(1) - iv.mpf(q_hi))).b)
    fac_lo = mp.mpf(((iv.mpf(1) - iv.mpf(2) * iv.mpf(q_hi)) / (iv.mpf(1) - iv.mpf(q_hi))).a)
    inv_norm_hi = mp.mpf((iv.mpf(R_norm_hi) * iv.mpf(fac_hi)).b)
    inv_norm_lo = mp.mpf((iv.mpf(R_norm_lo) * iv.mpf(fac_lo)).a)
    assert inv_norm_lo > 0 and inv_norm_lo <= inv_norm_hi
    return R_mp, R_iv, R_norm_hi, q_hi, fac_hi, inv_norm_lo, inv_norm_hi


def solve_ivc_mat(A_in, B_in, return_stats: bool = False):
    n, m = len(A_in), len(B_in[0])
    R_mp, R_iv, R_norm_hi, q_hi, fac_hi, inv_norm_lo, inv_norm_hi = rump_verify_inv(A_in)
    B_mp = [[_mid_mpc(B_in[k][j]) for j in range(m)] for k in range(n)]
    X0_pt = [[ivc_zero() for _ in range(m)] for _ in range(n)]
    for i in range(n):
        Ri = R_mp[i]
        for j in range(m):
            s = mp.mpc(0, 0)
            for k in range(n):
                s += Ri[k] * B_mp[k][j]
            X0_pt[i][j] = iv.mpc(iv.mpf(s.real), iv.mpf(s.imag))
    AX0 = mat_mul_ivc(A_in, X0_pt)
    Res = [[B_in[i][j] - AX0[i][j] for j in range(m)] for i in range(n)]
    RRes = mat_mul_ivc(R_iv, Res)
    X = [[ivc_zero() for _ in range(m)] for _ in range(n)]
    coeff_hi = mp.mpf((iv.mpf(q_hi) * iv.mpf(fac_hi) * iv.mpf(R_norm_hi)).b)
    for j in range(m):
        res_col_hi = max(ivc_abs_hi(Res[i][j]) for i in range(n))
        rad = mp.mpf((iv.mpf(coeff_hi) * iv.mpf(res_col_hi)).b)
        pad = iv.mpc(iv.mpf([-rad, rad]), iv.mpf([-rad, rad]))
        for i in range(n):
            X[i][j] = X0_pt[i][j] + RRes[i][j] + pad
    if return_stats:
        return X, inv_norm_lo, inv_norm_hi, q_hi
    return X


def inv_ivc_mat(A, return_stats: bool = False):
    n = len(A)
    eye = [[ivc_from_real(iv.mpf(1 if i == j else 0)) for j in range(n)] for i in range(n)]
    return solve_ivc_mat(A, eye, return_stats=return_stats)


def eval_H0_ivc(z, tris_site):
    H = [[ivc_zero() for _ in range(12)] for _ in range(12)]
    half = ivc_from_real(iv_rat(1, 2))
    exp_cache = {}
    for ed in tris_site:
        ph_p, ph_m = [], []
        for base, li, sg in ed:
            pair = exp_cache.get(base)
            if pair is None:
                arg = ivc_zero()
                for mu in range(4):
                    if base[mu] != 0:
                        arg += ivc_from_real(iv.mpf(base[mu])) * z[mu]
                pair = (ivc_exp_i(arg), ivc_exp_i(-arg))
                exp_cache[base] = pair
            ep, em = pair
            s_iv = ivc_from_real(iv.mpf(sg))
            ph_p.append((li, s_iv * ep))
            ph_m.append((li, s_iv * em))
        for ia, pa in ph_m:
            for ib, pb in ph_p:
                H[ia][ib] += half * pa * pb
    return H


def eval_d0_ivc(z, pos_list):
    d0, d0a = [], []
    one = ivc_from_real(iv.mpf(1))
    for r in pos_list:
        arg = ivc_zero()
        for mu in range(4):
            if r[mu] != 0:
                arg += ivc_from_real(iv.mpf(r[mu])) * z[mu]
        d0.append([ivc_exp_i(arg) - one])
        d0a.append(ivc_exp_i(-arg) - one)
    return d0, [d0a]


def eval_Q_ivc(z, entries):
    Qp = [[ivc_zero() for _ in range(12)] for _ in range(12)]
    QmT = [[ivc_zero() for _ in range(12)] for _ in range(12)]
    exp_cache = {}
    for wi, li, wt, sh in entries:
        pair = exp_cache.get(sh)
        if pair is None:
            arg = ivc_zero()
            for mu in range(4):
                if sh[mu] != 0:
                    arg += ivc_from_real(iv.mpf(sh[mu])) * z[mu]
            pair = (ivc_exp_i(arg), ivc_exp_i(-arg))
            exp_cache[sh] = pair
        ep, em = pair
        w_iv = ivc_from_real(iv_frac(wt))
        Qp[wi][li] += w_iv * ep
        QmT[li][wi] += w_iv * em
    return Qp, QmT


def make_g_shifts_ivc():
    pi_h = iv.pi / iv.mpf(2)
    g1_int = [(0, 0, 0, 0), (2, 2, 0, 0), (2, 0, 2, 0), (2, 0, 0, 2)]
    g2_int = [(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 1, 1), (-1, 1, 1, 1)]
    return (
        [[ivc_from_real(iv.mpf(c) * pi_h) for c in row] for row in g1_int],
        [[ivc_from_real(iv.mpf(c) * pi_h) for c in row] for row in g2_int],
    )


def add_z(z, g):
    return [z[mu] + g[mu] for mu in range(4)]


def eval_woodbury_2step_certified(z_c, kap_f: Fraction, tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1, g2):
    """
    Certify exact two-sided 12x12 Woodbury inverse-norm bounds on M_2(z_2), where z_2 = (1/2) z_c,
    plus strict Rump invertibility of every intermediate K_0, M_1, K_1 and strict nonvanishing of
    every scalar denominator d_0^{(1)}(-z_{2,b})^T M_1(z_{2,b})^{-1} d_0^{(1)}(z_{2,b}).
    """
    inv_kap = ivc_from_real(iv_frac(Fraction(1, 1) / kap_f))
    half = ivc_from_real(iv_rat(1, 2))
    z2 = [half * z_c[mu] for mu in range(4)]

    H1_cos, d01_cos, d01a_cos, Qp2_cos, QmT2_cos = [], [], [], [], []
    max_q_all = mp.mpf(0)
    min_den_lo = mp.mpf(10 ** 9)

    for b in range(4):
        z2_b = add_z(z2, g2[b])
        M1 = [[inv_kap if i == j else ivc_zero() for j in range(12)] for i in range(12)]
        for a in range(4):
            z0 = add_z(z2_b, g1[a])
            Ha = eval_H0_ivc(z0, tris_site)
            d0, d0a = eval_d0_ivc(z0, pos_d4)
            Qp, QmT = eval_Q_ivc(z0, q1_os)
            Kf = [[Ha[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
            rhs = [[half * QmT[i][j] for j in range(12)] for i in range(12)]
            KQ, _, _, qk0 = solve_ivc_mat(Kf, rhs, return_stats=True)
            if qk0 > max_q_all:
                max_q_all = qk0
            Qph = [[half * Qp[i][j] for j in range(12)] for i in range(12)]
            addM = mat_mul_ivc(Qph, KQ)
            for i in range(12):
                for j in range(12):
                    M1[i][j] += addM[i][j]
        d01, d01a = eval_d0_ivc(z2_b, pos_2d4s)
        M1_inv, _, _, qm1 = inv_ivc_mat(M1, return_stats=True)
        if qm1 > max_q_all:
            max_q_all = qm1
        vR = mat_mul_ivc(M1_inv, d01)
        vL = mat_mul_ivc(d01a, M1_inv)
        den = mat_mul_ivc(d01a, vR)[0][0]
        den_lo = ivc_abs_lo(den)
        assert den_lo > 0, f"Vanishing gauge denominator: {den}"
        if den_lo < min_den_lo:
            min_den_lo = den_lo
        H1 = [[M1_inv[i][j] - (vR[i][0] * vL[0][j]) / den for j in range(12)] for i in range(12)]
        H1_cos.append(H1)
        d01_cos.append(d01)
        d01a_cos.append(d01a)
        Qp2, QmT2 = eval_Q_ivc(z2_b, q2_os)
        Qp2_cos.append(Qp2)
        QmT2_cos.append(QmT2)

    M2 = [[inv_kap if i == j else ivc_zero() for j in range(12)] for i in range(12)]
    for b in range(4):
        Hb = H1_cos[b]
        d0 = d01_cos[b]
        d0a = d01a_cos[b]
        Kf = [[Hb[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
        rhs = [[half * QmT2_cos[b][i][j] for j in range(12)] for i in range(12)]
        KQ, _, _, qk1 = solve_ivc_mat(Kf, rhs, return_stats=True)
        if qk1 > max_q_all:
            max_q_all = qk1
        Qph = [[half * Qp2_cos[b][i][j] for j in range(12)] for i in range(12)]
        addM = mat_mul_ivc(Qph, KQ)
        for i in range(12):
            for j in range(12):
                M2[i][j] += addM[i][j]

    _, m2_lo, m2_hi, qm2 = inv_ivc_mat(M2, return_stats=True)
    if qm2 > max_q_all:
        max_q_all = qm2
    return m2_lo, m2_hi, qm2, max_q_all, min_den_lo


def ast_audit_self():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float)), f"Float literal: {node.value}"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float", "Forbidden float() call"
        if isinstance(node, ast.Import):
            for al in node.names:
                assert al.name.split(".")[0] not in ("numpy", "scipy", "math")
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in ("numpy", "scipy", "math")
    return {"float_literals": 0, "float_calls": 0, "forbidden_imports": 0}


def main():
    t0 = time.time()
    audit = ast_audit_self()

    # ==========================================================================
    # TABLE 1: Exact D_4 l_1-Shell, Jacobi l_2-Shell, & Closed-Form Tail (8 rows)
    # ==========================================================================
    l1_enum, l2_enum = enumerate_d4_shells(8)
    q_bench = Fraction(1, 4)
    total_gen = Fraction(32, 1) * q_bench * ((Fraction(1, 1) + q_bench) ** 2) / ((Fraction(1, 1) - q_bench) ** 4)
    table1 = []
    cum_ball = 1
    partial_sum = Fraction(0, 1)
    for s in range(1, 9):
        n_l1 = exact_d4_l1_shell_formula(s)
        n_l2 = exact_d4_l2_jacobi_formula(s)
        assert l1_enum[s] == n_l1, f"l1 mismatch at s={s}"
        assert l2_enum[s] == n_l2, f"l2 mismatch at s={s}"
        cum_ball += n_l1
        assert cum_ball == exact_d4_l1_ball_formula(s)
        tail_q = exact_d4_tail_rational(s, q_bench)
        assert partial_sum + tail_q == total_gen, f"Tail telescoping mismatch at s={s}"
        table1.append({
            "row": s,
            "s": s,
            "l1_norm": 2 * s,
            "N_l1": n_l1,
            "B_l1": cum_ball,
            "N_l2": n_l2,
            "tail_q14_rat": f"{tail_q.numerator}/{tail_q.denominator}",
            "tail_q14_dec": fmt_dec(tail_q, 5, "nearest"),
            "telesc_err": "0",
        })
        partial_sum += Fraction(n_l1, 1) * (q_bench ** s)
    assert len(table1) == 8
    print(f"[TABLE 1 OK] 8/8 exact rational rows elapsed={int(time.time()-t0)}s", flush=True)

    # ==========================================================================
    # TABLE 2: Two-Sided Rump Woodbury Bounds at z_2 = (1/2)(k_0 + i eta u_hat) (8 rows)
    # ==========================================================================
    roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4 = build_lattices()
    tris_site = build_triangles(roots, pos_d4_idx)
    q1_os = build_Q_os("step1", roots, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4)
    q2_os = build_Q_os("step2", roots, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4)
    g1, g2 = make_g_shifts_ivc()

    kap_f = Fraction(5, 2)
    k_base = [iv_frac(c) for c in (Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 10))]
    inv_sqrt2 = iv.mpf(1) / iv.sqrt(iv.mpf(2))
    half_iv = iv_rat(1, 2)
    ray_dirs = {
        "ax0": (iv.mpf(1), iv.mpf(0), iv.mpf(0), iv.mpf(0)),
        "ax1": (iv.mpf(0), iv.mpf(1), iv.mpf(0), iv.mpf(0)),
        "dg":  (inv_sqrt2, inv_sqrt2, iv.mpf(0), iv.mpf(0)),
        "fd":  (half_iv, half_iv, half_iv, half_iv),
    }
    etas = [
        Fraction(0, 1),
        Fraction(2, 5),
        Fraction(7, 10),
        Fraction(9, 10),
        Fraction(19, 20),
        Fraction(1, 1),
        Fraction(21, 20),
        Fraction(11, 10),
    ]
    table2 = []
    global_max_q = mp.mpf(0)
    global_min_den = mp.mpf(10 ** 9)
    for idx, eta_f in enumerate(etas, start=1):
        eta_iv = iv_frac(eta_f)
        lo_map, hi_map = {}, {}
        row_q_max = mp.mpf(0)
        for rname, uvec in ray_dirs.items():
            z_c = [iv.mpc(k_base[mu], eta_iv * uvec[mu]) for mu in range(4)]
            m2_lo, m2_hi, qm2, q_all, den_lo = eval_woodbury_2step_certified(
                z_c, kap_f, tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1, g2
            )
            lo_map[rname] = m2_lo
            hi_map[rname] = m2_hi
            if q_all > row_q_max:
                row_q_max = q_all
            if q_all > global_max_q:
                global_max_q = q_all
            if den_lo < global_min_den:
                global_min_den = den_lo
        # Rigorous two-sided anisotropy ratio enclosure: L_ax1/U_ax0 <= ||M2_ax1^-1|| / ||M2_ax0^-1|| <= U_ax1/L_ax0
        ratio_lo = mp.mpf((iv.mpf(lo_map["ax1"]) / iv.mpf(hi_map["ax0"])).a)
        ratio_hi = mp.mpf((iv.mpf(hi_map["ax1"]) / iv.mpf(lo_map["ax0"])).b)
        strict_ax1_dom = bool(
            lo_map["ax1"] > hi_map["ax0"] and lo_map["ax1"] > hi_map["dg"] and lo_map["ax1"] > hi_map["fd"]
        )
        if eta_f > 0:
            assert strict_ax1_dom, f"Strict +ax1 dominance failed at eta={eta_f}"
        max_hi = max(hi_map.values())
        coerc_min = mp.mpf((iv.mpf(1) / iv.mpf(max_hi)).a)
        table2.append({
            "row": idx,
            "eta_rat": str(eta_f),
            "eta_dec": fmt_dec(eta_f, 2, "nearest"),
            "m2_ax0_lo": fmt_dec(lo_map["ax0"], 4, "floor"),
            "m2_ax0_hi": fmt_dec(hi_map["ax0"], 4, "ceil"),
            "m2_ax1_lo": fmt_dec(lo_map["ax1"], 4, "floor"),
            "m2_ax1_hi": fmt_dec(hi_map["ax1"], 4, "ceil"),
            "m2_dg_lo": fmt_dec(lo_map["dg"], 4, "floor"),
            "m2_dg_hi": fmt_dec(hi_map["dg"], 4, "ceil"),
            "m2_fd_lo": fmt_dec(lo_map["fd"], 4, "floor"),
            "m2_fd_hi": fmt_dec(hi_map["fd"], 4, "ceil"),
            "ratio_ax1_ax0_lo": fmt_dec(ratio_lo, 4, "floor"),
            "ratio_ax1_ax0_hi": fmt_dec(ratio_hi, 4, "ceil"),
            "strict_ax1_dom": strict_ax1_dom,
            "coerc_min_lo": fmt_dec(coerc_min, 5, "floor"),
            "max_q_hi": fmt_sci_hi(row_q_max),
        })
        print(
            f"[TABLE 2 row {idx}/8] eta={eta_f} ax0=[{table2[-1]['m2_ax0_lo']},{table2[-1]['m2_ax0_hi']}] "
            f"ax1=[{table2[-1]['m2_ax1_lo']},{table2[-1]['m2_ax1_hi']}] ratio=[{table2[-1]['ratio_ax1_ax0_lo']},{table2[-1]['ratio_ax1_ax0_hi']}] "
            f"dom={strict_ax1_dom} q<={table2[-1]['max_q_hi']} elapsed={int(time.time()-t0)}s",
            flush=True,
        )
    assert len(table2) == 8

    # ==========================================================================
    # TABLE 3: Airtight Two-Zone Hybrid Discrete-IBP + Exact T_{D_4} Outer Tail (8 rows)
    # ==========================================================================
    # Canonical simple-pole kernel f_delta(k) = (k - i delta)^{-1} with delta = 3/50,
    # strip rate eta_0 = 1/2 (q = e^{-1}), inner cutoffs S_1 in {4, 5, 6, 7, 8, 9, 10, 11},
    # exact rational admissible step h(S_1) = 3 / (4 S_1):
    #   1. Universal inner-zone Nyquist condition: for EVERY x in D_4 with 2 <= ||x||_1 <= 2 S_1,
    #      h(S_1) * |x_mu| <= h(S_1) * ||x||_1 <= 2 S_1 * (3 / (4 S_1)) = 3/2 < pi/2.
    #   2. Strict global maximizer condition at k = 0:
    #      h(S_1)^2 <= 12 * delta^2  <=>  (25 / (2 S_1))^2 <= 12,
    #      which holds for ALL S_1 >= 4 since (25/8)^2 = 625/64 < 768/64 = 12!
    #   3. Inner zone (1 <= s <= S_1): discrete 2nd-order IBP achieves exact reduction factor
    #      rho_IBP(S_1) = (pi^2 / 8) * delta^2 / (delta^2 + h(S_1)^2) < 1 on every inner shell.
    #   4. Outer infinite tail (s >= S_out = S_1 + 1, ||x||_1 >= 2 S_out): NEVER extrapolates Eq. (8);
    #      uses ONLY the globally valid 0th-order Combes-Thomas tail M_0 * T_{D_4}(S_out, e^{-1})
    #      with M_0 = 1 / delta = 50/3 (and reports exact T_{D_4}(S_out, e^{-1}) & inner-zone sums).
    delta_f = Fraction(3, 50)
    delta_iv = iv_frac(delta_f)
    m0_f = Fraction(1, 1) / delta_f  # exact 50/3
    m0_iv = iv_frac(m0_f)
    c_cont_f = Fraction(2, 1) / (delta_f ** 3)  # exact 250000/27
    c_cont_iv = iv_frac(c_cont_f)
    q_exp1 = iv.exp(-iv.mpf(1))
    # Verify exact 3/2 < pi/2
    assert mp.mpf(iv_rat(3, 2).b) < mp.mpf((iv.pi / iv.mpf(2)).a)
    # Full 0th-order infinite-lattice sum M_0 * T_{D_4}(1, e^{-1}) for honest baseline comparison:
    tail_S1_iv = exact_d4_tail_iv(1, q_exp1)
    m0_total_iv = m0_iv * tail_S1_iv

    table3 = []
    for idx, S1 in enumerate(range(4, 12), start=1):
        S_out = S1 + 1
        h_f = Fraction(3, 4 * S1)
        h_iv = iv_frac(h_f)
        # Strict check: h^2 < 12 delta^2 (unique global max at k = 0)
        assert h_f * h_f < Fraction(12, 1) * delta_f * delta_f
        # Exact rational numerator C_{disc,num} = 2 / (delta * (delta^2 + h^2))
        c_disc_num_f = Fraction(2, 1) / (delta_f * (delta_f * delta_f + h_f * h_f))
        c_disc_num_iv = iv_frac(c_disc_num_f)
        c_disc_eff_iv = (iv.pi ** 2 / iv.mpf(8)) * c_disc_num_iv
        rho_ibp_iv = (iv.pi ** 2 / iv.mpf(8)) * (delta_iv ** 2) / (delta_iv ** 2 + h_iv ** 2)
        assert mp.mpf(rho_ibp_iv.b) < mp.mpf(1)

        # Exact inner-zone geometric weight W_in(S_1) = sum_{s=1}^{S_1} N_{D_4}^{l_1}(2s) * (1 / (2s)^2) * e^{-s}
        w_in_iv = iv.mpf(0)
        for s in range(1, S1 + 1):
            ns = exact_d4_l1_shell_formula(s)
            w_in_iv += iv.mpf(ns) / iv.mpf(4 * s * s) * (q_exp1 ** s)
        # Inner-zone 2nd-order IBP sums: Sigma_in = 16 * C * W_in
        sig_in_cont_iv = iv.mpf(16) * c_cont_iv * w_in_iv
        sig_in_disc_iv = iv.mpf(16) * c_disc_eff_iv * w_in_iv
        # Exact closed-form outer infinite tail T_{D_4}(S_out, e^{-1}) and globally valid 0th-order outer bound:
        tail_out_iv = exact_d4_tail_iv(S_out, q_exp1)
        outer_m0_iv = m0_iv * tail_out_iv
        # Hybrid full-lattice bound (discrete 2nd-order IBP on inner zone 1..S_1 + globally valid 0th-order outer tail):
        hybrid_disc_iv = sig_in_disc_iv + outer_m0_iv
        hybrid_cont_iv = sig_in_cont_iv + outer_m0_iv

        table3.append({
            "row": idx,
            "S1": S1,
            "S_out": S_out,
            "h_rat": f"{h_f.numerator}/{h_f.denominator}",
            "h_over_delta_rat": f"{(h_f / delta_f).numerator}/{(h_f / delta_f).denominator}",
            "rho_ibp_hi": fmt_dec(rho_ibp_iv.b, 5, "ceil"),
            "tail_out_hi": fmt_dec(tail_out_iv.b, 5, "ceil"),
            "outer_m0_hi": fmt_dec(outer_m0_iv.b, 3, "ceil"),
            "sig_in_cont_hi": fmt_sci_hi(sig_in_cont_iv.b),
            "sig_in_disc_hi": fmt_sci_hi(sig_in_disc_iv.b),
            "hybrid_disc_hi": fmt_sci_hi(hybrid_disc_iv.b),
            "hybrid_cont_hi": fmt_sci_hi(hybrid_cont_iv.b),
        })
    assert len(table3) == 8

    out = {
        "paper_id": "ARR-2026-04NRECNHPF95B96Y",
        "ast_audit": audit,
        "woodbury_global_checks": {
            "max_rump_q_all": fmt_sci_hi(global_max_q),
            "min_gauge_den_lo": fmt_sci_lo(global_min_den),
            "all_nonzero_etas_strict_ax1_dom": all(r["strict_ax1_dom"] for r in table2[1:]),
        },
        "ibp_constants": {
            "delta_pole": f"{delta_f.numerator}/{delta_f.denominator}",
            "m0_exact": f"{m0_f.numerator}/{m0_f.denominator}",
            "c_cont_exact": f"{c_cont_f.numerator}/{c_cont_f.denominator}",
            "nyquist_product_exact": "3/2",
            "tail_S1_e_neg1_hi": fmt_dec(tail_S1_iv.b, 4, "ceil"),
            "m0_full_lattice_hi": fmt_dec(m0_total_iv.b, 2, "ceil"),
        },
        "table1": table1,
        "table2": table2,
        "table3": table3,
        "total_rows": len(table1) + len(table2) + len(table3),
        "elapsed_sec": fmt_dec(Fraction(int((time.time() - t0) * 1000), 1000), 3),
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"CERTIFIED_YM211_OK rows={out['total_rows']} elapsed={out['elapsed_sec']}s")
    print("WOODBURY_GLOBAL:", out["woodbury_global_checks"])
    print("IBP:", out["ibp_constants"])
    for r in table3:
        print(
            "T3",
            f"S1={r['S1']}",
            f"S_out={r['S_out']}",
            f"h={r['h_rat']}",
            f"h/d={r['h_over_delta_rat']}",
            f"rho<={r['rho_ibp_hi']}",
            f"T_out<={r['tail_out_hi']}",
            f"M0*T<={r['outer_m0_hi']}",
            f"in_disc<={r['sig_in_disc_hi']}",
            f"in_cont<={r['sig_in_cont_hi']}",
        )


if __name__ == "__main__":
    main()
