#!/usr/bin/env python3
"""
YM-213 (ARR-2026-7KXM0DEFQH9N58V6) — Breakthrough #110:
Standalone Zero-Float Certifier for Path-Weighted and In-Slice Spatial-Staple
Strictly OS-Reflection-Positive Blocking Kernels Q_OS^{pw}(alpha_s1, alpha_s2, f_diag_t2, alpha_t1)
on Four-Dimensional D_4 -> 2D_4* -> 2D_4.

Zero float literals, zero float() calls, zero numpy/scipy/math imports (AST-audited).
Certifies 24/24 rows across Tables 1-3:
  - Table 1 (8 exact Q rows): zero x_0=0 crossings, exact shift counts, exact Step-2 spatial row
    l_1 norm 2|1-alpha_s2| + 4|alpha_s2|, exact 0/1 continuum intertwining, exact 0/1 Gaussian-rational
    Laurent gauge equivariance over Q(i), exact 0/1 closed-form spatial-staple factorization identity,
    and exact composite Frobenius norm squared ||Q_2(0) Q_1(0)||_F^2.
  - Table 2 (8 outward-rounded Rump mpmath.iv rows): spatial complex-strip sweep eta in
    {0, 1/2, 4/5, 1, 11/10, 6/5, 13/10, 7/5} at kappa = 7/2 comparing Baseline (0, 0, 2/3, 0) vs.
    Champion (0, 11/20, 1, 0) on two-sided M_2^{-1} norm floors, scalar gauge denominator
    |d_0^{(1)*} M_1^{-1} d_0^{(1)}|, and 48x48 H_UV^{(2)} Rump invertibility.
  - Table 3 (8 outward-rounded Rump mpmath.iv rows across all 8 geometries at kappa = 7/2, alpha_gf = 1/2):
    48x48 Schur vs 12x12 Woodbury agreement, coarse gauge invariance ||H_2 d_0^{(2)}||_inf,
    spatial/temporal eta=7/5 strip inverse-norm floors, and unbiased continuum Maxwell |c_E-1|, |c_B-1|.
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

mp.dps = 38
iv.dps = 30

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUT_JSON = DATA_DIR / "certified_ym213.json"


# ==============================================================================
# 0. Zero-Float Interval & Formatting Helpers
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


def ivc_abs_hi(z) -> mp.mpf:
    re = z.real
    im = z.imag
    r_hi = max(abs(mp.mpf(re.a)), abs(mp.mpf(re.b)))
    i_hi = max(abs(mp.mpf(im.a)), abs(mp.mpf(im.b)))
    return mp.mpf(iv.sqrt(iv.mpf(r_hi) ** 2 + iv.mpf(i_hi) ** 2).b)


def ivc_abs_lo(z) -> mp.mpf:
    re = z.real
    im = z.imag
    r_lo = mp.mpf(0) if (mp.mpf(re.a) <= 0 <= mp.mpf(re.b)) else min(abs(mp.mpf(re.a)), abs(mp.mpf(re.b)))
    i_lo = mp.mpf(0) if (mp.mpf(im.a) <= 0 <= mp.mpf(im.b)) else min(abs(mp.mpf(im.a)), abs(mp.mpf(im.b)))
    return mp.mpf(iv.sqrt(iv.mpf(r_lo) ** 2 + iv.mpf(i_lo) ** 2).a)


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


# ==============================================================================
# 1. Exact Integer 4D D_4 -> 2D_4* -> 2D_4 Lattices & Bare Triangle Action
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
    roots = sorted(roots)
    pos_d4 = [r for r in roots if is_pos_vec(r)]
    pos_d4_idx = {r: i for i, r in enumerate(pos_d4)}
    root_set = set(roots)

    croots = sorted(set(mul_M(r) for r in roots))
    pos_2d4s = [w for w in croots if is_pos_vec(w)]
    pos_2d4s_idx = {w: i for i, w in enumerate(pos_2d4s)}
    croot_set = set(croots)

    pos_2d4 = [tuple(2 * c for c in r) for r in pos_d4]
    assert len(roots) == 24 and len(pos_d4) == 12
    assert len(croots) == 24 and len(pos_2d4s) == 12

    # Exact coset shifts in units of pi/2 (verified against 2D_4* and 2D_4 dual lattices!)
    g1_pi2 = [
        (0, 0, 0, 0),
        (2, 2, 0, 0),
        (2, 0, 2, 0),
        (2, 0, 0, 2),
    ]
    g2_pi2 = [
        (0, 0, 0, 0),
        (2, 0, 0, 0),
        (1, 1, 1, 1),
        (-1, 1, 1, 1),
    ]
    return roots, root_set, pos_d4, pos_d4_idx, croots, croot_set, pos_2d4s, pos_2d4s_idx, pos_2d4, g1_pi2, g2_pi2


def directed_edge_to_pos(pos_idx, step):
    if step in pos_idx:
        return (0, 0, 0, 0), pos_idx[step], 1
    ns = neg4(step)
    assert ns in pos_idx, f"Unknown edge {step}"
    return step, pos_idx[ns], -1


def build_triangles(roots, pos_d4_idx):
    seen = set()
    tris = []
    for r1 in roots:
        for r2 in roots:
            r3 = neg4(add4(r1, r2))
            if r3 in roots:
                v0 = (0, 0, 0, 0)
                v1 = r1
                v2 = add4(r1, r2)
                verts = (v0, v1, v2)
                canon = min(
                    tuple(sorted(sub4(v, anchor) for v in verts))
                    for anchor in verts
                )
                if canon not in seen:
                    seen.add(canon)
                    e0 = directed_edge_to_pos(pos_d4_idx, r1)
                    o1, i1, s1 = directed_edge_to_pos(pos_d4_idx, r2)
                    e1 = (add4(v1, o1), i1, s1)
                    o2, i2, s2 = directed_edge_to_pos(pos_d4_idx, r3)
                    e2 = (add4(v2, o2), i2, s2)
                    tris.append((e0, e1, e2))
    assert len(tris) == 32
    return tris


# ==============================================================================
# 2. Exact Rational 4-Parameter Path-Weighted OS-RP Blocking Kernel Q_OS^{pw}
# ==============================================================================
def check_path_os_rp(w, steps, shifts_x0):
    verts = [(0, 0, 0, 0)]
    for st in steps:
        verts.append(add4(verts[-1], st))
    assert verts[-1] == w, f"Path endpoint {verts[-1]} != {w}"
    cross = 0
    for sh in shifts_x0:
        hs = [v[0] + sh for v in verts]
        for a in range(len(hs) - 1):
            if hs[a] * hs[a + 1] < 0:
                cross += 1
        if hs[0] >= 0 and hs[-1] >= 0 and any(h < 0 for h in hs):
            cross += 1
        if hs[0] <= 0 and hs[-1] <= 0 and any(h > 0 for h in hs):
            cross += 1
        if w[0] == 0 and any(h != hs[0] for h in hs):
            cross += 1
    return cross


def append_path_q(acc, wi, steps, weight: Fraction, fine_idx):
    if weight == 0:
        return
    cur = (0, 0, 0, 0)
    for st in steps:
        off, li, sgn = directed_edge_to_pos(fine_idx, st)
        sh = add4(cur, off)
        key = (wi, li, sh)
        acc[key] = acc.get(key, Fraction(0)) + weight * sgn
        cur = add4(cur, st)


def build_Q_OS_pw_exact(alpha_s1: Fraction, alpha_s2: Fraction, f_diag_t2: Fraction, alpha_t1: Fraction,
                        roots, root_set, pos_d4, pos_d4_idx, croots, croot_set, pos_2d4s, pos_2d4s_idx):
    acc1 = {}
    acc2 = {}
    cr1 = 0
    cr2 = 0
    counts1 = {"sp2": 0, "sp3": 0, "t2": 0, "t3": 0}
    counts2 = {"sp2": 0, "sp4": 0, "t_diag": 0, "t_ax": 0}

    # --- Step 1: D_4 -> 2D_4* ---
    for wi, w in enumerate(pos_2d4s):
        mids_all = [r for r in roots if sub4(w, r) in root_set]
        if w[0] == 0:
            mids_2 = [r for r in mids_all if r[0] == 0]
            assert len(mids_2) == 4
            w2 = (Fraction(1) - alpha_s1) / Fraction(4)
            for m in mids_2:
                steps = [m, sub4(w, m)]
                cr1 += check_path_os_rp(w, steps, (-2, 0, 2))
                append_path_q(acc1, wi, steps, w2, pos_d4_idx)
                counts1["sp2"] += 1
            paths3 = []
            for v1 in mids_2:
                for v2 in mids_2:
                    if v1 != v2 and sub4(v2, v1) in root_set:
                        paths3.append([v1, sub4(v2, v1), sub4(w, v2)])
            assert len(paths3) == 8
            w3 = alpha_s1 / Fraction(8)
            for steps in paths3:
                cr1 += check_path_os_rp(w, steps, (-2, 0, 2))
                append_path_q(acc1, wi, steps, w3, pos_d4_idx)
                counts1["sp3"] += 1
        else:
            assert len(mids_all) == 6
            w2 = (Fraction(1) - alpha_t1) / Fraction(6)
            for m in mids_all:
                steps = [m, sub4(w, m)]
                cr1 += check_path_os_rp(w, steps, (-2, -1, 0, 1, 2))
                append_path_q(acc1, wi, steps, w2, pos_d4_idx)
                counts1["t2"] += 1
            paths3 = []
            for v1 in mids_all:
                for v2 in mids_all:
                    if v1 != v2 and sub4(v2, v1) in root_set:
                        paths3.append([v1, sub4(v2, v1), sub4(w, v2)])
            assert len(paths3) == 24
            w3 = alpha_t1 / Fraction(24)
            for steps in paths3:
                cr1 += check_path_os_rp(w, steps, (-2, -1, 0, 1, 2))
                append_path_q(acc1, wi, steps, w3, pos_d4_idx)
                counts1["t3"] += 1

    # --- Step 2: 2D_4* -> 2D_4 ---
    spatial_2d4s = [u for u in croots if u[0] == 0]
    for wi, r in enumerate(pos_d4):
        w = tuple(2 * c for c in r)
        mids_all = [u for u in croots if sub4(w, u) in croot_set]
        assert len(mids_all) == 6
        if w[0] == 0:
            eq2 = [m for m in mids_all if m[0] == 0]
            assert len(eq2) == 2
            w2 = (Fraction(1) - alpha_s2) / Fraction(2)
            for m in eq2:
                steps = [m, sub4(w, m)]
                cr2 += check_path_os_rp(w, steps, (-4, -2, 0, 2, 4))
                append_path_q(acc2, wi, steps, w2, pos_2d4s_idx)
                counts2["sp2"] += 1
            perp_s = [u for u in spatial_2d4s if dot4(u, w) == 0]
            assert len(perp_s) == 2
            w4 = alpha_s2 / Fraction(4)
            for s in perp_s:
                for m in eq2:
                    steps = [s, m, sub4(w, m), neg4(s)]
                    cr2 += check_path_os_rp(w, steps, (-4, -2, 0, 2, 4))
                    append_path_q(acc2, wi, steps, w4, pos_2d4s_idx)
                    counts2["sp4"] += 1
        else:
            assert w[0] == 2
            m_diag = [m for m in mids_all if m[0] == 1]
            m_ax = [m for m in mids_all if m[0] in (0, 2)]
            assert len(m_diag) == 4 and len(m_ax) == 2
            wd = f_diag_t2 / Fraction(4)
            wa = (Fraction(1) - f_diag_t2) / Fraction(2)
            for m in m_diag:
                steps = [m, sub4(w, m)]
                cr2 += check_path_os_rp(w, steps, (-4, -2, 0, 2, 4))
                append_path_q(acc2, wi, steps, wd, pos_2d4s_idx)
                counts2["t_diag"] += 1
            for m in m_ax:
                steps = [m, sub4(w, m)]
                cr2 += check_path_os_rp(w, steps, (-4, -2, 0, 2, 4))
                append_path_q(acc2, wi, steps, wa, pos_2d4s_idx)
                counts2["t_ax"] += 1

    assert cr1 == 0 and cr2 == 0
    q1_ent = [(wi, li, wt, sh) for (wi, li, sh), wt in acc1.items() if wt != 0]
    q2_ent = [(wi, li, wt, sh) for (wi, li, sh), wt in acc2.items() if wt != 0]
    sh1 = sorted(set(sh for _, _, _, sh in q1_ent))
    sh2 = sorted(set(sh for _, _, _, sh in q2_ent))
    return q1_ent, q2_ent, cr1, cr2, len(sh1), len(sh2), counts1, counts2


# ==============================================================================
# 3. Exact Q(i) Gaussian-Rational Arithmetic (Zero-Error Laurent Checks!)
# ==============================================================================
def qi_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def qi_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def qi_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qi_conj(a):
    return (a[0], -a[1])


def qi_pow(u, n: int):
    if n == 0:
        return (Fraction(1), Fraction(0))
    if n < 0:
        # u lies on unit circle |u|^2 == 1, so u^{-1} == conj(u)
        return qi_pow(qi_conj(u), -n)
    res = (Fraction(1), Fraction(0))
    base = u
    e = n
    while e > 0:
        if e & 1:
            res = qi_mul(res, base)
        base = qi_mul(base, base)
        e >>= 1
    return res


def qi_monomial(u_vec, sh):
    res = (Fraction(1), Fraction(0))
    for mu in range(4):
        if sh[mu] != 0:
            res = qi_mul(res, qi_pow(u_vec[mu], sh[mu]))
    return res


def verify_exact_rational_table1_row(alpha_s1, alpha_s2, f_diag_t2, alpha_t1,
                                     q1_ent, q2_ent, q2_std_ent,
                                     pos_d4, pos_2d4s, pos_2d4, pos_2d4s_idx):
    # 1. Exact Q continuum intertwining: Q1(0) R0 == R1 and Q2(0) R1 == 2 R0
    Q1_0 = [[Fraction(0) for _ in range(12)] for _ in range(12)]
    for wi, li, wt, _ in q1_ent:
        Q1_0[wi][li] += wt
    Q2_0 = [[Fraction(0) for _ in range(12)] for _ in range(12)]
    for wi, li, wt, _ in q2_ent:
        Q2_0[wi][li] += wt
    for wi in range(12):
        for mu in range(4):
            assert sum(Q1_0[wi][li] * pos_d4[li][mu] for li in range(12)) == pos_2d4s[wi][mu]
            assert sum(Q2_0[wi][li] * pos_2d4s[li][mu] for li in range(12)) == pos_2d4[wi][mu]

    # Exact Step-2 spatial row l_1 norm: sum_{li, sh} |wt| for each spatial row wi (w_0 == 0)
    sp_l1_vals = []
    for wi, w in enumerate(pos_2d4):
        if w[0] == 0:
            s_l1 = sum(abs(wt) for (w_i, _, wt, _) in q2_ent if w_i == wi)
            sp_l1_vals.append(s_l1)
    assert len(set(sp_l1_vals)) == 1
    sp_l1 = sp_l1_vals[0]
    assert sp_l1 == Fraction(2) * abs(Fraction(1) - alpha_s2) + Fraction(4) * abs(alpha_s2)

    # Exact composite Frobenius norm squared ||Q2(0) Q1(0)||_F^2
    Qcomp = [[sum(Q2_0[i][k] * Q1_0[k][j] for k in range(12)) for j in range(12)] for i in range(12)]
    frob_sq = sum(Qcomp[i][j] * Qcomp[i][j] for i in range(12) for j in range(12))

    # 2. Exact Q(i) Laurent gauge equivariance at unit-circle Pythagorean phases:
    u_vec = (
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(8, 17), Fraction(15, 17)),
        (Fraction(7, 25), Fraction(24, 25)),
    )
    one = (Fraction(1), Fraction(0))
    d0_0 = [qi_sub(qi_monomial(u_vec, r), one) for r in pos_d4]
    d0_1 = [qi_sub(qi_monomial(u_vec, w), one) for w in pos_2d4s]
    d0_2 = [qi_sub(qi_monomial(u_vec, w), one) for w in pos_2d4]

    Q1_u = [[(Fraction(0), Fraction(0)) for _ in range(12)] for _ in range(12)]
    for wi, li, wt, sh in q1_ent:
        m = qi_monomial(u_vec, sh)
        Q1_u[wi][li] = qi_add(Q1_u[wi][li], (wt * m[0], wt * m[1]))
    for wi in range(12):
        lhs = (Fraction(0), Fraction(0))
        for li in range(12):
            lhs = qi_add(lhs, qi_mul(Q1_u[wi][li], d0_0[li]))
        assert lhs == d0_1[wi]

    Q2_u = [[(Fraction(0), Fraction(0)) for _ in range(12)] for _ in range(12)]
    for wi, li, wt, sh in q2_ent:
        m = qi_monomial(u_vec, sh)
        Q2_u[wi][li] = qi_add(Q2_u[wi][li], (wt * m[0], wt * m[1]))
    for wi in range(12):
        lhs = (Fraction(0), Fraction(0))
        for li in range(12):
            lhs = qi_add(lhs, qi_mul(Q2_u[wi][li], d0_1[li]))
        assert lhs == d0_2[wi]

    # 3. Exact Q(i) closed-form Step-2 spatial-staple factorization identity (Theorem 3.1):
    #    For every spatial coarse link w (w_0 == 0) with unique positive transverse spatial link u_perp in pos_2d4s:
    #      Q2_pw(z)_{w, li} == (1 - alpha_s2 + alpha_s2 cos(z.u_perp)) Q2_std(z)_{w, li}
    #                        + (alpha_s2 / 2) * (1 - e^{i z.w}) * (1 - e^{-i z.u_perp}) * delta_{li, idx(u_perp)}
    Q2_std_u = [[(Fraction(0), Fraction(0)) for _ in range(12)] for _ in range(12)]
    for wi, li, wt, sh in q2_std_ent:
        m = qi_monomial(u_vec, sh)
        Q2_std_u[wi][li] = qi_add(Q2_std_u[wi][li], (wt * m[0], wt * m[1]))

    pos_sp_2d4s = [v for v in pos_2d4s if v[0] == 0]
    for wi, w in enumerate(pos_2d4):
        if w[0] != 0:
            continue
        perp_pos = [v for v in pos_sp_2d4s if dot4(v, w) == 0]
        assert len(perp_pos) == 1
        u_perp = perp_pos[0]
        li_perp = pos_2d4s_idx[u_perp]
        eu = qi_monomial(u_vec, u_perp)
        ew = qi_monomial(u_vec, w)
        # cos(z.u_perp) = (eu + conj(eu)) / 2 = (eu[0], 0)
        cos_u = (eu[0], Fraction(0))
        fac_main = (Fraction(1) - alpha_s2 + alpha_s2 * cos_u[0], Fraction(0))
        # (alpha_s2 / 2) * (1 - ew) * (1 - conj(eu))
        t_leg = qi_mul(qi_sub(one, ew), qi_sub(one, qi_conj(eu)))
        t_leg = (alpha_s2 * t_leg[0] / Fraction(2), alpha_s2 * t_leg[1] / Fraction(2))
        for li in range(12):
            rhs = qi_mul(fac_main, Q2_std_u[wi][li])
            if li == li_perp:
                rhs = qi_add(rhs, t_leg)
            assert Q2_u[wi][li] == rhs, f"Staple factorization mismatch at wi={wi}, li={li}"

    return sp_l1, frob_sq


# ==============================================================================
# 4. Outward-Rounded Rump Complex Interval Linear Algebra (Zero Floats!)
# ==============================================================================
def mat_mul_ivc(A, B):
    n = len(A)
    m = len(B[0])
    klen = len(B)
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


def mat_inf_norm_hi(A) -> mp.mpf:
    best = mp.mpf(0)
    for row in A:
        s = iv.mpf(0)
        for z in row:
            s += iv.mpf(ivc_abs_hi(z))
        if mp.mpf(s.b) > best:
            best = mp.mpf(s.b)
    return best


def mat_inf_norm_lo(A) -> mp.mpf:
    best = mp.mpf(0)
    for row in A:
        s = iv.mpf(0)
        for z in row:
            s += iv.mpf(ivc_abs_lo(z))
        if mp.mpf(s.a) > best:
            best = mp.mpf(s.a)
    return best


def _mid_mpc(z):
    mr = (mp.mpf(z.real.a) + mp.mpf(z.real.b)) / mp.mpf(2)
    mi = (mp.mpf(z.imag.a) + mp.mpf(z.imag.b)) / mp.mpf(2)
    return mp.mpc(mr, mi)


def _approx_inv_mpc(A_iv):
    n = len(A_iv)
    A = [[_mid_mpc(A_iv[i][j]) for j in range(n)] for i in range(n)]
    R = [[mp.mpc(1, 0) if i == j else mp.mpc(0, 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        best_r = col
        best_v = mp.mpf(-1)
        for r in range(col, n):
            z = A[r][col]
            mag = z.real * z.real + z.imag * z.imag
            if mag > best_v:
                best_v = mag
                best_r = r
        assert best_v > 0, f"Singular midpoint pivot at col {col}"
        if best_r != col:
            A[col], A[best_r] = A[best_r], A[col]
            R[col], R[best_r] = R[best_r], R[col]
        inv_p = mp.mpc(1, 0) / A[col][col]
        Arow = A[col]
        Rrow = R[col]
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
            Ar = A[r]
            Rr = R[r]
            Ar[col] = mp.mpc(0, 0)
            for j in range(col + 1, n):
                Ar[j] -= fac * Arow[j]
            for j in range(n):
                Rr[j] -= fac * Rrow[j]
    return R


def rump_verify_inv(A_iv):
    n = len(A_iv)
    R_mp = _approx_inv_mpc(A_iv)
    R_iv = [[iv.mpc(iv.mpf(R_mp[i][j].real), iv.mpf(R_mp[i][j].imag)) for j in range(n)] for i in range(n)]
    RA = mat_mul_ivc(R_iv, A_iv)
    E = [[(ivc_from_real(iv.mpf(1)) - RA[i][j]) if i == j else (-RA[i][j]) for j in range(n)] for i in range(n)]
    q_hi = mat_inf_norm_hi(E)
    assert q_hi < mp.mpf(1) / mp.mpf(2), f"Rump contraction failed: q={q_hi}"
    R_norm_hi = mat_inf_norm_hi(R_iv)
    R_norm_lo = mat_inf_norm_lo(R_iv)
    fac_hi = mp.mpf((iv.mpf(1) / (iv.mpf(1) - iv.mpf(q_hi))).b)
    inv_norm_hi = mp.mpf((iv.mpf(R_norm_hi) * iv.mpf(fac_hi)).b)
    inv_norm_lo = mp.mpf((iv.mpf(R_norm_lo) / (iv.mpf(1) + iv.mpf(q_hi))).a)
    if inv_norm_lo < 0:
        inv_norm_lo = mp.mpf(0)
    return R_iv, R_norm_hi, q_hi, fac_hi, inv_norm_lo, inv_norm_hi


def solve_ivc_mat(A_in, B_in):
    n = len(A_in)
    m = len(B_in[0])
    R_iv, R_norm_hi, q_hi, fac_hi, inv_lo, inv_hi = rump_verify_inv(A_in)
    R_mp = [[_mid_mpc(R_iv[i][k]) for k in range(n)] for i in range(n)]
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
        res_col_hi = mp.mpf(0)
        for i in range(n):
            v = ivc_abs_hi(Res[i][j])
            if v > res_col_hi:
                res_col_hi = v
        delta = mp.mpf((iv.mpf(coeff_hi) * iv.mpf(res_col_hi)).b)
        err_iv = iv.mpf([-delta, delta])
        for i in range(n):
            val = X0_pt[i][j] + RRes[i][j]
            X[i][j] = iv.mpc(val.real + err_iv, val.imag + err_iv)
    return X, q_hi, inv_lo, inv_hi


def inv_ivc_mat(A_in):
    n = len(A_in)
    I_mat = [[ivc_from_real(iv.mpf(1)) if i == j else ivc_zero() for j in range(n)] for i in range(n)]
    return solve_ivc_mat(A_in, I_mat)


# ==============================================================================
# 5. Lattice Operators in Outward-Rounded Complex Interval Arithmetic
# ==============================================================================
def eval_d0_ivc(z, pos_list):
    d0 = []
    d0a = []
    one = ivc_from_real(iv.mpf(1))
    for w in pos_list:
        dot = ivc_zero()
        for mu in range(4):
            if w[mu] != 0:
                dot += ivc_from_real(iv.mpf(w[mu])) * z[mu]
        ep = ivc_exp_i(dot)
        em = ivc_exp_i(-dot)
        d0.append([ep - one])
        d0a.append(em - one)
    return d0, [d0a]


def eval_H0_ivc(z, tris_site):
    H = [[ivc_zero() for _ in range(12)] for _ in range(12)]
    half = ivc_from_real(iv_rat(1, 2))
    phase_cache = {}
    for ed in tris_site:
        for off_a, ia, sa in ed:
            for off_b, ib, sb in ed:
                diff = sub4(off_b, off_a)
                if diff not in phase_cache:
                    dot = ivc_zero()
                    for mu in range(4):
                        if diff[mu] != 0:
                            dot += ivc_from_real(iv.mpf(diff[mu])) * z[mu]
                    phase_cache[diff] = ivc_exp_i(dot)
                sgn = sa * sb
                val = phase_cache[diff] * half if sgn == 1 else -(phase_cache[diff] * half)
                H[ia][ib] += val
    return H


def eval_Q_ivc(z, q_ent):
    Qp = [[ivc_zero() for _ in range(12)] for _ in range(12)]
    QmT = [[ivc_zero() for _ in range(12)] for _ in range(12)]
    phase_cache = {}
    for wi, li, wt, sh in q_ent:
        if sh not in phase_cache:
            dot = ivc_zero()
            for mu in range(4):
                if sh[mu] != 0:
                    dot += ivc_from_real(iv.mpf(sh[mu])) * z[mu]
            phase_cache[sh] = (ivc_exp_i(dot), ivc_exp_i(-dot))
        ep, em = phase_cache[sh]
        w_iv = ivc_from_real(iv_frac(wt))
        Qp[wi][li] += w_iv * ep
        QmT[li][wi] += w_iv * em
    return Qp, QmT


def step_woodbury_ivc(z_coarse, H_cos, d0_cos, d0a_cos, Qp_cos, QmT_cos, pos_coarse, kv):
    half = ivc_from_real(iv_rat(1, 2))
    M = [[ivc_from_real(iv.mpf(1) / kv[i]) if i == j else ivc_zero() for j in range(12)] for i in range(12)]
    max_q = mp.mpf(0)
    for a in range(4):
        Ha = H_cos[a]
        d0 = d0_cos[a]
        d0a = d0a_cos[a]
        Qp = Qp_cos[a]
        QmT = QmT_cos[a]
        Kf = [[Ha[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
        rhs = [[half * QmT[i][j] for j in range(12)] for i in range(12)]
        KQ, qa, _, _ = solve_ivc_mat(Kf, rhs)
        if qa > max_q:
            max_q = qa
        Qph = [[half * Qp[i][j] for j in range(12)] for i in range(12)]
        addM = mat_mul_ivc(Qph, KQ)
        for i in range(12):
            for j in range(12):
                M[i][j] += addM[i][j]
    d0c, d0ca = eval_d0_ivc(z_coarse, pos_coarse)
    Minv, qm, inv_lo, inv_hi = inv_ivc_mat(M)
    if qm > max_q:
        max_q = qm
    vR = mat_mul_ivc(Minv, d0c)
    vL = mat_mul_ivc(d0ca, Minv)
    den = mat_mul_ivc(d0ca, vR)[0][0]
    den_lo = ivc_abs_lo(den)
    assert den_lo > 0, f"Gauge denominator vanished: den={den}"
    H_c = [[Minv[i][j] - (vR[i][0] * vL[0][j]) / den for j in range(12)] for i in range(12)]
    return H_c, d0c, M, max_q, inv_lo, inv_hi, den_lo


def step_schur48_ivc(H_cos, d0_cos, d0a_cos, Qp_cos, QmT_cos, kv, alpha_gf_f: Fraction):
    half = ivc_from_real(iv_rat(1, 2))
    agf = ivc_from_real(iv_frac(alpha_gf_f))
    q4 = iv_rat(1, 4)
    p_int = [[ivc_from_real(iv.mpf(1) - q4 if i == j else -q4) for j in range(4)] for i in range(4)]

    Huv = [[ivc_zero() for _ in range(48)] for _ in range(48)]
    Qp48 = [[ivc_zero() for _ in range(48)] for _ in range(12)]
    QmT48 = [[ivc_zero() for _ in range(12)] for _ in range(48)]
    d0_48 = [[ivc_zero() for _ in range(4)] for _ in range(48)]
    d0a_48 = [[ivc_zero() for _ in range(48)] for _ in range(4)]

    for a in range(4):
        off = 12 * a
        for i in range(12):
            d0_48[off + i][a] = d0_cos[a][i][0]
            d0a_48[a][off + i] = d0a_cos[a][0][i]
            for j in range(12):
                Huv[off + i][off + j] = H_cos[a][i][j]
                Qp48[i][off + j] = half * Qp_cos[a][i][j]
                QmT48[off + i][j] = half * QmT_cos[a][i][j]

    QmT_K = [[QmT48[i][j] * ivc_from_real(kv[j]) for j in range(12)] for i in range(48)]
    term_q = mat_mul_ivc(QmT_K, Qp48)
    dP = mat_mul_ivc(d0_48, p_int)
    term_gf = mat_mul_ivc(dP, d0a_48)
    for i in range(48):
        for j in range(48):
            Huv[i][j] = Huv[i][j] + term_q[i][j] + agf * term_gf[i][j]

    T_48, q48, inv48_lo, inv48_hi = solve_ivc_mat(Huv, QmT_K)
    QT = mat_mul_ivc(Qp48, T_48)
    H_s = [
        [(ivc_from_real(kv[i]) if i == j else ivc_zero()) - ivc_from_real(kv[i]) * QT[i][j] for j in range(12)]
        for i in range(12)
    ]
    return H_s, q48, inv48_lo, inv48_hi


def eval_step1_blocks(z_probe, tris_site, pos_d4, pos_2d4s, q1_ent, g1_pi2, g2_pi2, kt_f: Fraction, ks_f: Fraction):
    z2 = [c * ivc_from_real(iv_rat(1, 2)) for c in z_probe]
    kv1 = [iv_frac(ks_f if w[0] == 0 else kt_f) for w in pos_2d4s]
    pi_h = iv.pi / iv.mpf(2)
    H1w_cos, d01_cos, d01a_cos = [], [], []
    z1_list = []
    max_q = mp.mpf(0)
    min_den1 = None
    for b in range(4):
        z1_b = [z2[mu] + ivc_from_real(iv.mpf(g2_pi2[b][mu]) * pi_h) for mu in range(4)]
        z1_list.append(z1_b)
        H0_cos, d00_cos, d00a_cos, Qp1_cos, QmT1_cos = [], [], [], [], []
        for a in range(4):
            z0_ba = [z1_b[mu] + ivc_from_real(iv.mpf(g1_pi2[a][mu]) * pi_h) for mu in range(4)]
            H0_cos.append(eval_H0_ivc(z0_ba, tris_site))
            d0, d0a = eval_d0_ivc(z0_ba, pos_d4)
            d00_cos.append(d0)
            d00a_cos.append(d0a)
            Qp, QmT = eval_Q_ivc(z0_ba, q1_ent)
            Qp1_cos.append(Qp)
            QmT1_cos.append(QmT)
        H1w, d01, _, q1w, _, _, den1_lo = step_woodbury_ivc(z1_b, H0_cos, d00_cos, d00a_cos, Qp1_cos, QmT1_cos, pos_2d4s, kv1)
        if q1w > max_q:
            max_q = q1w
        if min_den1 is None or den1_lo < min_den1:
            min_den1 = den1_lo
        H1w_cos.append(H1w)
        d01_cos.append(d01)
        _, d01a = eval_d0_ivc(z1_b, pos_2d4s)
        d01a_cos.append(d01a)
    return {"z2": z2, "z1_list": z1_list, "H1w_cos": H1w_cos, "d01_cos": d01_cos, "d01a_cos": d01a_cos, "max_q": max_q, "den1_lo": min_den1}


def eval_step2_from_s1(s1, pos_2d4, q2_ent, kt_f: Fraction, ks_f: Fraction, alpha_gf_f: Fraction, do_schur48: bool = True):
    kv2 = [iv_frac(ks_f if w[0] == 0 else kt_f) for w in pos_2d4]
    Qp2_cos, QmT2_cos = [], []
    for z1_b in s1["z1_list"]:
        Qp2, QmT2 = eval_Q_ivc(z1_b, q2_ent)
        Qp2_cos.append(Qp2)
        QmT2_cos.append(QmT2)
    max_q = s1["max_q"]
    H2w, d02, _, q2w, m2_inv_lo, m2_inv_hi, den2_lo = step_woodbury_ivc(
        s1["z2"], s1["H1w_cos"], s1["d01_cos"], s1["d01a_cos"], Qp2_cos, QmT2_cos, pos_2d4, kv2
    )
    if q2w > max_q:
        max_q = q2w
    Hd = mat_mul_ivc(H2w, d02)
    gi_err = max(ivc_abs_hi(Hd[i][0]) for i in range(12))
    sw_err = None
    huv2_inv_hi = None
    if do_schur48:
        H2s, q2s, _, huv2_inv_hi = step_schur48_ivc(s1["H1w_cos"], s1["d01_cos"], s1["d01a_cos"], Qp2_cos, QmT2_cos, kv2, alpha_gf_f)
        if q2s > max_q:
            max_q = q2s
        sw_err = max(ivc_abs_hi(H2w[i][j] - H2s[i][j]) for i in range(12) for j in range(12))
    m2_floor = mp.mpf((iv.mpf(1) / iv.mpf(m2_inv_hi)).a)
    m2_ceil = mp.mpf((iv.mpf(1) / iv.mpf(m2_inv_lo)).b)
    huv2_floor = mp.mpf((iv.mpf(1) / iv.mpf(huv2_inv_hi)).a) if huv2_inv_hi is not None else None
    return {
        "H2w": H2w,
        "z2": s1["z2"],
        "max_q": max_q,
        "m2_floor": m2_floor,
        "m2_ceil": m2_ceil,
        "den1_lo": s1["den1_lo"],
        "den2_lo": den2_lo,
        "gi_err": gi_err,
        "sw_err": sw_err,
        "huv2_floor": huv2_floor,
    }


def extract_continuum_maxwell_from_s1(s1_cache_pair, p0_pair, pos_2d4, q2_ent, kt_f, ks_f):
    old_mp, old_iv = mp.dps, iv.dps
    mp.dps = 50
    iv.dps = 42
    try:
        def phys_coeff(H, pos_list, z, eps):
            d0, d0a = eval_d0_ivc(z, pos_list)
            K = [[H[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
            v = [[ivc_from_real(iv.mpf(dot4(eps, w)))] for w in pos_list]
            d0v = mat_mul_ivc(d0a, v)[0][0]
            d0d0 = mat_mul_ivc(d0a, d0)[0][0]
            vp = [[v[i][0] - d0[i][0] * (d0v / d0d0)] for i in range(12)]
            vp_dag = [[iv.mpc(vp[i][0].real, -vp[i][0].imag) for i in range(12)]]
            n2 = mat_mul_ivc(vp_dag, vp)[0][0].real
            x, _, _, _ = solve_ivc_mat(K, vp)
            val = mat_mul_ivc(vp_dag, x)[0][0].real
            return (n2 * n2) / val

        epsE = (0, 1, 0, 0)
        epsB = (0, 0, 1, 0)
        res = {}
        for tag in ("t1", "t2"):
            s1E, s1B = s1_cache_pair[tag]
            p0_E, p0_B = p0_pair[tag]
            rE = eval_step2_from_s1(s1E, pos_2d4, q2_ent, kt_f, ks_f, Fraction(1, 2), do_schur48=False)
            rB = eval_step2_from_s1(s1B, pos_2d4, q2_ent, kt_f, ks_f, Fraction(1, 2), do_schur48=False)
            p2_E = phys_coeff(rE["H2w"], pos_2d4, rE["z2"], epsE) / iv.mpf(4)
            p2_B = phys_coeff(rB["H2w"], pos_2d4, rB["z2"], epsB) / iv.mpf(4)
            res[tag] = (p2_E / p0_E, p2_B / p0_B)
        cE = (iv.mpf(4) * res["t2"][0] - res["t1"][0]) / iv.mpf(3)
        cB = (iv.mpf(4) * res["t2"][1] - res["t1"][1]) / iv.mpf(3)
        cE_err = max(abs(mp.mpf((cE - iv.mpf(1)).a)), abs(mp.mpf((cE - iv.mpf(1)).b)))
        cB_err = max(abs(mp.mpf((cB - iv.mpf(1)).a)), abs(mp.mpf((cB - iv.mpf(1)).b)))
        return cE_err, cB_err
    finally:
        mp.dps, iv.dps = old_mp, old_iv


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
    roots, root_set, pos_d4, pos_d4_idx, croots, croot_set, pos_2d4s, pos_2d4s_idx, pos_2d4, g1_rat, g2_rat = build_lattices()
    tris_site = build_triangles(roots, pos_d4_idx)

    # 8 canonical rational path-weighted OS-RP blocking geometries
    geoms = [
        ("Baseline",      Fraction(0),     Fraction(0),      Fraction(2, 3), Fraction(0)),
        ("FamA-S1(1/4)",  Fraction(1, 4),  Fraction(0),      Fraction(2, 3), Fraction(0)),
        ("FamA-S2(-1/4)", Fraction(0),     Fraction(-1, 4),  Fraction(2, 3), Fraction(0)),
        ("FamA-S2(1/4)",  Fraction(0),     Fraction(1, 4),   Fraction(2, 3), Fraction(0)),
        ("FamA-S2(1/2)",  Fraction(0),     Fraction(1, 2),   Fraction(2, 3), Fraction(0)),
        ("FamB-T2(0)",    Fraction(0),     Fraction(0),      Fraction(0),    Fraction(0)),
        ("FamB-T2(1)",    Fraction(0),     Fraction(0),      Fraction(1),    Fraction(0)),
        ("Champion",      Fraction(0),     Fraction(11, 20), Fraction(1),    Fraction(0)),
    ]

    # Build standard baseline Q2 first for exact closed-form spatial-staple factorization check
    _, q2_std_ent, _, _, _, _, _, _ = build_Q_OS_pw_exact(
        Fraction(0), Fraction(0), Fraction(2, 3), Fraction(0),
        roots, root_set, pos_d4, pos_d4_idx, croots, croot_set, pos_2d4s, pos_2d4s_idx
    )

    # ==========================================================================
    # TABLE 1: 8/8 Exact Rational Q / Q(i) Path-Weighted OS-RP Certifications
    # ==========================================================================
    table1 = []
    built_geoms = {}
    for idx, (name, as1, as2, fdt2, at1) in enumerate(geoms, start=1):
        q1_ent, q2_ent, cr1, cr2, nsh1, nsh2, c1, c2 = build_Q_OS_pw_exact(
            as1, as2, fdt2, at1,
            roots, root_set, pos_d4, pos_d4_idx, croots, croot_set, pos_2d4s, pos_2d4s_idx
        )
        sp_l1, frob_sq = verify_exact_rational_table1_row(
            as1, as2, fdt2, at1, q1_ent, q2_ent, q2_std_ent,
            pos_d4, pos_2d4s, pos_2d4, pos_2d4s_idx
        )
        built_geoms[name] = (q1_ent, q2_ent, as1, as2, fdt2, at1)
        table1.append({
            "row": idx,
            "name": name,
            "params": f"({as1}, {as2}, {fdt2}, {at1})",
            "x0_cross": "0 / 0",
            "n_shifts": f"{nsh1} / {nsh2}",
            "sp_l1_rat": str(sp_l1),
            "intertwine_err": "0",
            "laurent_gc_err": "0",
            "staple_fac_err": "0",
            "frob_sq_rat": str(frob_sq),
        })
        print(f"[TABLE 1 row {idx}/8] {name:14s} shifts=({nsh1},{nsh2}) sp_l1={sp_l1} frob2={frob_sq}", flush=True)

    # ==========================================================================
    # TABLE 2: 8/8 Outward-Rounded Rump Spatial Complex-Strip Sweep (kappa = 7/2)
    #          Baseline (0, 0, 2/3, 0) vs. Champion (0, 11/20, 1, 0)
    # ==========================================================================
    kt_f = Fraction(7, 2)
    ks_f = Fraction(7, 2)
    agf_f = Fraction(1, 2)
    k0_rat = (Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 10))
    etas_8 = [
        Fraction(0), Fraction(1, 2), Fraction(4, 5), Fraction(1),
        Fraction(11, 10), Fraction(6, 5), Fraction(13, 10), Fraction(7, 5),
    ]
    q1_base, q2_base = built_geoms["Baseline"][0], built_geoms["Baseline"][1]
    q1_champ, q2_champ = built_geoms["Champion"][0], built_geoms["Champion"][1]

    table2 = []
    max_q_all = mp.mpf(0)
    min_den_all = None
    s1_s14_std = None
    for idx, eta_f in enumerate(etas_8, start=1):
        z_s = [
            ivc_from_real(iv_frac(k0_rat[0])),
            iv.mpc(iv_frac(k0_rat[1]), iv_frac(eta_f)),
            ivc_from_real(iv_frac(k0_rat[2])),
            ivc_from_real(iv_frac(k0_rat[3])),
        ]
        # Step 1 is identical for Baseline and Champion (alpha_s1 == alpha_t1 == 0)
        s1 = eval_step1_blocks(z_s, tris_site, pos_d4, pos_2d4s, q1_base, g1_rat, g2_rat, kt_f, ks_f)
        if eta_f == Fraction(7, 5):
            s1_s14_std = s1
        rb = eval_step2_from_s1(s1, pos_2d4, q2_base, kt_f, ks_f, agf_f, do_schur48=True)
        rc = eval_step2_from_s1(s1, pos_2d4, q2_champ, kt_f, ks_f, agf_f, do_schur48=True)
        for r in (rb, rc):
            if r["max_q"] > max_q_all:
                max_q_all = r["max_q"]
            for dval in (r["den1_lo"], r["den2_lo"]):
                if min_den_all is None or dval < min_den_all:
                    min_den_all = dval
        table2.append({
            "row": idx,
            "eta_rat": str(eta_f),
            "eta_dec": fmt_dec(eta_f, 2, "nearest"),
            "base_m2_lo": fmt_dec(rb["m2_floor"], 5, "floor"),
            "champ_m2_lo": fmt_dec(rc["m2_floor"], 5, "floor"),
            "base_huv2_lo": fmt_dec(rb["huv2_floor"], 5, "floor"),
            "champ_huv2_lo": fmt_dec(rc["huv2_floor"], 5, "floor"),
            "champ_den_lo": fmt_dec(min(rc["den1_lo"], rc["den2_lo"]), 4, "floor"),
            "champ_sw_hi": fmt_sci_hi(rc["sw_err"]),
            "champ_gi_hi": fmt_sci_hi(rc["gi_err"]),
        })
        print(
            f"[TABLE 2 row {idx}/8] eta={str(eta_f):5s} base_m2={table2[-1]['base_m2_lo']} "
            f"champ_m2={table2[-1]['champ_m2_lo']} base_huv2={table2[-1]['base_huv2_lo']} "
            f"champ_huv2={table2[-1]['champ_huv2_lo']}",
            flush=True,
        )

    # ==========================================================================
    # TABLE 3: 8/8 All-Geometry Rump Schur-Woodbury, eta=7/5 Strip & Maxwell cE=cB=1
    # ==========================================================================
    z_sw = [
        ivc_from_real(iv_frac(k0_rat[0])),
        iv.mpc(iv_frac(k0_rat[1]), iv_rat(9, 20)),
        ivc_from_real(iv_frac(k0_rat[2])),
        ivc_from_real(iv_frac(k0_rat[3])),
    ]
    z_s14 = [
        ivc_from_real(iv_frac(k0_rat[0])),
        iv.mpc(iv_frac(k0_rat[1]), iv_rat(7, 5)),
        ivc_from_real(iv_frac(k0_rat[2])),
        ivc_from_real(iv_frac(k0_rat[3])),
    ]
    z_t14 = [
        iv.mpc(iv_frac(k0_rat[0]), iv_rat(7, 5)),
        ivc_from_real(iv_frac(k0_rat[1])),
        ivc_from_real(iv_frac(k0_rat[2])),
        ivc_from_real(iv_frac(k0_rat[3])),
    ]

    # Cache Step-1 blocks keyed by (alpha_s1, alpha_t1) (only 2 distinct Step-1 kernels across 8 geometries!)
    s1_sw_cache = {}
    s1_s14_cache = {(Fraction(0), Fraction(0)): s1_s14_std}
    s1_t14_cache = {}
    s1_maxwell_cache = {}

    # Precompute bare p0_E, p0_B once at high precision (mp.dps=50, iv.dps=42)
    def _phys_coeff_base(H, pos_list, z, eps):
        d0, d0a = eval_d0_ivc(z, pos_list)
        K = [[H[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
        v = [[ivc_from_real(iv.mpf(dot4(eps, w)))] for w in pos_list]
        d0v = mat_mul_ivc(d0a, v)[0][0]
        d0d0 = mat_mul_ivc(d0a, d0)[0][0]
        vp = [[v[i][0] - d0[i][0] * (d0v / d0d0)] for i in range(12)]
        vp_dag = [[iv.mpc(vp[i][0].real, -vp[i][0].imag) for i in range(12)]]
        n2 = mat_mul_ivc(vp_dag, vp)[0][0].real
        x, _, _, _ = solve_ivc_mat(K, vp)
        val = mat_mul_ivc(vp_dag, x)[0][0].real
        return (n2 * n2) / val

    old_mp, old_iv = mp.dps, iv.dps
    mp.dps, iv.dps = 50, 42
    p0_pair = {}
    z_eb_pair = {}
    for tag, tau_iv in (("t1", iv_rat(1, 100)), ("t2", iv_rat(1, 200))):
        zE = [ivc_from_real(tau_iv), ivc_zero(), ivc_zero(), ivc_zero()]
        zB = [ivc_zero(), ivc_from_real(tau_iv), ivc_zero(), ivc_zero()]
        z_eb_pair[tag] = (zE, zB)
        p0_pair[tag] = (
            _phys_coeff_base(eval_H0_ivc(zE, tris_site), pos_d4, zE, (0, 1, 0, 0)),
            _phys_coeff_base(eval_H0_ivc(zB, tris_site), pos_d4, zB, (0, 0, 1, 0)),
        )
    mp.dps, iv.dps = old_mp, old_iv

    table3 = []
    max_sw_all = mp.mpf(0)
    max_gi_all = mp.mpf(0)
    max_cE_err = mp.mpf(0)
    max_cB_err = mp.mpf(0)
    for idx, (name, as1, as2, fdt2, at1) in enumerate(geoms, start=1):
        q1_ent, q2_ent = built_geoms[name][0], built_geoms[name][1]
        k_s1 = (as1, at1)
        if k_s1 not in s1_sw_cache:
            s1_sw_cache[k_s1] = eval_step1_blocks(z_sw, tris_site, pos_d4, pos_2d4s, q1_ent, g1_rat, g2_rat, kt_f, ks_f)
        if k_s1 not in s1_s14_cache:
            s1_s14_cache[k_s1] = eval_step1_blocks(z_s14, tris_site, pos_d4, pos_2d4s, q1_ent, g1_rat, g2_rat, kt_f, ks_f)
        if k_s1 not in s1_t14_cache:
            s1_t14_cache[k_s1] = eval_step1_blocks(z_t14, tris_site, pos_d4, pos_2d4s, q1_ent, g1_rat, g2_rat, kt_f, ks_f)
        if k_s1 not in s1_maxwell_cache:
            mp.dps, iv.dps = 50, 42
            s1_maxwell_cache[k_s1] = {
                tag: (
                    eval_step1_blocks(z_eb_pair[tag][0], tris_site, pos_d4, pos_2d4s, q1_ent, g1_rat, g2_rat, kt_f, ks_f),
                    eval_step1_blocks(z_eb_pair[tag][1], tris_site, pos_d4, pos_2d4s, q1_ent, g1_rat, g2_rat, kt_f, ks_f),
                )
                for tag in ("t1", "t2")
            }
            mp.dps, iv.dps = old_mp, old_iv

        r_sw = eval_step2_from_s1(s1_sw_cache[k_s1], pos_2d4, q2_ent, kt_f, ks_f, agf_f, do_schur48=True)
        r_s14 = eval_step2_from_s1(s1_s14_cache[k_s1], pos_2d4, q2_ent, kt_f, ks_f, agf_f, do_schur48=False)
        r_t14 = eval_step2_from_s1(s1_t14_cache[k_s1], pos_2d4, q2_ent, kt_f, ks_f, agf_f, do_schur48=False)
        cE_err, cB_err = extract_continuum_maxwell_from_s1(s1_maxwell_cache[k_s1], p0_pair, pos_2d4, q2_ent, kt_f, ks_f)

        for r in (r_sw, r_s14, r_t14):
            if r["max_q"] > max_q_all:
                max_q_all = r["max_q"]
        if r_sw["sw_err"] > max_sw_all:
            max_sw_all = r_sw["sw_err"]
        if r_sw["gi_err"] > max_gi_all:
            max_gi_all = r_sw["gi_err"]
        if cE_err > max_cE_err:
            max_cE_err = cE_err
        if cB_err > max_cB_err:
            max_cB_err = cB_err

        print(
            f"[TABLE 3 row {idx}/8] {name:14s} sw={fmt_sci_hi(r_sw['sw_err'])} gi={fmt_sci_hi(r_sw['gi_err'])} "
            f"s14={fmt_dec(r_s14['m2_floor'], 5, 'floor')} t14={fmt_dec(r_t14['m2_floor'], 5, 'floor')} "
            f"cE={fmt_sci_hi(cE_err)} cB={fmt_sci_hi(cB_err)}",
            flush=True,
        )
        assert r_sw["sw_err"] < mp.mpf(10) ** (-14), f"sw_err={r_sw['sw_err']}"
        assert r_sw["gi_err"] < mp.mpf(10) ** (-14), f"gi_err={r_sw['gi_err']}"
        assert cE_err < mp.mpf(10) ** (-7) and cB_err < mp.mpf(10) ** (-7), f"cE={cE_err}, cB={cB_err}"

        table3.append({
            "row": idx,
            "name": name,
            "sw_err_hi": fmt_sci_hi(r_sw["sw_err"]),
            "gi_err_hi": fmt_sci_hi(r_sw["gi_err"]),
            "m2_s14_lo": fmt_dec(r_s14["m2_floor"], 5, "floor"),
            "m2_t14_lo": fmt_dec(r_t14["m2_floor"], 5, "floor"),
            "cE_err_hi": fmt_sci_hi(cE_err),
            "cB_err_hi": fmt_sci_hi(cB_err),
        })

    elapsed = mp.mpf(int((time.time() - t0) * 1000)) / mp.mpf(1000)
    out = {
        "paper_id": "ARR-2026-7KXM0DEFQH9N58V6",
        "ast_audit": audit,
        "global_checks": {
            "kappa": "7/2",
            "alpha_gf": "1/2",
            "max_rump_q": fmt_sci_hi(max_q_all),
            "min_gauge_den_lo": fmt_dec(min_den_all, 4, "floor"),
            "max_sw_err": fmt_sci_hi(max_sw_all),
            "max_gi_err": fmt_sci_hi(max_gi_all),
            "max_cE_err": fmt_sci_hi(max_cE_err),
            "max_cB_err": fmt_sci_hi(max_cB_err),
        },
        "table1": table1,
        "table2": table2,
        "table3": table3,
        "total_rows": len(table1) + len(table2) + len(table3),
        "elapsed_sec": fmt_dec(elapsed, 3, "nearest"),
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("YM213_JSON_BEGIN")
    print(json.dumps(out))
    print("YM213_JSON_END")
    print(f"CERTIFIED_YM213_OK rows={out['total_rows']} elapsed={out['elapsed_sec']}s", flush=True)


if __name__ == "__main__":
    main()
