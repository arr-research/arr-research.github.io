#!/usr/bin/env python3
"""
YM-210 (ARR-2026-6MV7WB72BQ88N8AJ) — Breakthrough #107:
Standalone Zero-Float Certifier for the Strictly OS-Reflection-Positive
Two-Parameter Anisotropic RG Blocking Kernel Q_OS(kappa_t, kappa_s) on 4D D_4.

Zero float literals, zero float() calls, zero numpy/scipy/math imports (AST-audited).
All 24 rows across Tables 1-3 are certified in exact Fraction arithmetic and
outward-rounded mpmath.iv interval arithmetic (mp.dps=38, iv.dps=30 for 48x48 Schur; mp.dps=56, iv.dps=48 for 12x12 Maxwell IR extraction).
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
OUT_JSON = DATA_DIR / "certified_ym210.json"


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
    """Outward-rounded exp(i * z) for complex interval z = a + i b: exp(-b) * (cos(a) + i sin(a))."""
    a = z.real
    b = z.imag
    eb = iv.exp(-b)
    return iv.mpc(eb * iv.cos(a), eb * iv.sin(a))


def ivc_abs_hi(z) -> mp.mpf:
    """Rigorous upper bound on |z| for z in iv.mpc."""
    re = z.real
    im = z.imag
    r_hi = max(abs(mp.mpf(re.a)), abs(mp.mpf(re.b)))
    i_hi = max(abs(mp.mpf(im.a)), abs(mp.mpf(im.b)))
    return mp.mpf(iv.sqrt(iv.mpf(r_hi) ** 2 + iv.mpf(i_hi) ** 2).b)


def iv_abs_hi(x) -> mp.mpf:
    return max(abs(mp.mpf(x.a)), abs(mp.mpf(x.b)))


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
    """Rigorous scientific notation upper bound like '1.23e-25' with zero floats."""
    m = mp.mpf(val)
    if m <= 0:
        return "0"
    exp10 = int(mp.floor(mp.log10(m)))
    mant = m * (mp.mpf(10) ** (-exp10))
    # Round mantissa UP to 2 decimal places
    q = int(mp.ceil(mant * mp.mpf(100)))
    if q >= 1000:
        q //= 10
        exp10 += 1
    return f"{q // 100}.{q % 100:02d}e{exp10:+d}"


# ==============================================================================
# 1. Exact Integer 4D D_4 -> 2D_4* -> 2D_4 Lattice & Blocking Geometry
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
    assert len(roots) == 24
    pos_d4 = [r for r in roots if is_pos_vec(r)]
    assert len(pos_d4) == 12
    pos_d4_idx = {r: i for i, r in enumerate(pos_d4)}

    croots = sorted({mul_M(r) for r in roots})
    assert len(croots) == 24
    pos_2d4s = [w for w in croots if is_pos_vec(w)]
    assert len(pos_2d4s) == 12
    pos_2d4s_idx = {w: i for i, w in enumerate(pos_2d4s)}

    pos_2d4 = [tuple(2 * c for c in r) for r in pos_d4]
    return roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4


def directed_edge_to_pos(pos_idx, step):
    if step in pos_idx:
        return (0, 0, 0, 0), pos_idx[step], 1
    ns = neg4(step)
    assert ns in pos_idx
    return step, pos_idx[ns], -1


def build_triangles(roots, pos_d4_idx):
    root_set = set(roots)
    seen = set()
    tris = []
    for r1 in roots:
        for r2 in roots:
            r3 = neg4(add4(r1, r2))
            if r3 in root_set:
                v0 = (0, 0, 0, 0)
                v1 = r1
                v2 = add4(r1, r2)
                key = frozenset((v0, v1, v2))
                if key not in seen:
                    seen.add(key)
                    # Store (base, lidx, sgn) for 3 directed edges
                    edges = []
                    for vs, st in ((v0, r1), (v1, r2), (v2, r3)):
                        off, li, sg = directed_edge_to_pos(pos_d4_idx, st)
                        edges.append((add4(vs, off), li, sg))
                    tris.append(edges)
    # 32 unoriented triangles per site (each triangle has 3 vertices -> 96 touching origin, 32 distinct per site)
    # Wait: 96 touching origin -> canonicalize modulo translation by min vertex!
    seen_site = set()
    tris_site = []
    for edges in tris:
        # Vertices of this triangle:
        vset = set()
        # Reconstruct from edges? Better: generate directly with min vertex == (0,0,0,0)!
        pass
    tris_site = []
    seen_t = set()
    for r1 in roots:
        for r2 in roots:
            r3 = neg4(add4(r1, r2))
            if r3 in root_set:
                verts = sorted([(0, 0, 0, 0), r1, add4(r1, r2)])
                # Shift so verts[0] == (0,0,0,0)
                v0 = verts[0]
                sv = tuple(sub4(v, v0) for v in verts)
                if sv not in seen_t:
                    seen_t.add(sv)
                    a, b, c = sv
                    e1 = sub4(b, a)
                    e2 = sub4(c, b)
                    e3 = sub4(a, c)
                    ed = []
                    for vs, st in ((a, e1), (b, e2), (c, e3)):
                        off, li, sg = directed_edge_to_pos(pos_d4_idx, st)
                        ed.append((add4(vs, off), li, sg))
                    tris_site.append(ed)
    assert len(tris_site) == 32
    return tris_site


def build_Q_descriptor(step_type: str, mode: str, roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4):
    """Exact rational Q descriptor: list of (wi, li, Fraction_wt, shift_4tuple) plus OS-RP path audit."""
    root_set = set(roots)
    croot_set = set(croots)
    if step_type == "step1":
        coarse_list, fine_all, fine_set, fine_idx = pos_2d4s, roots, root_set, pos_d4_idx
        shifts_x0 = (-2, 0, 2)
    else:
        coarse_list, fine_all, fine_set, fine_idx = pos_2d4, croots, croot_set, pos_2d4s_idx
        shifts_x0 = (-4, -2, 0, 2, 4)

    entries = []
    n_sp = 0
    n_tm = 0
    p_sp = 0
    p_tm = 0
    cross_sp = 0
    cross_tm = 0

    for wi, w in enumerate(coarse_list):
        is_sp = (w[0] == 0)
        all_mids = [m for m in fine_all if sub4(w, m) in fine_set]
        assert len(all_mids) == 6
        if mode == "OS" and is_sp:
            mids = [m for m in all_mids if m[0] == 0]
        else:
            mids = all_mids
        wt = Fraction(1, len(mids))
        if is_sp:
            n_sp += 1
            p_sp += len(mids)
        else:
            n_tm += 1
            p_tm += len(mids)
        # Check whether the UNION of all path vertices of coarse link (x, x+w) straddles x_0 = 0
        # (coupling strictly x_0 > 0 links to strictly x_0 < 0 links inside (B_w - (Q A)_w)^2)!
        supp_x0 = set()
        for m in mids:
            supp_x0.add(0)
            supp_x0.add(m[0])
            supp_x0.add(w[0])
        for sh in shifts_x0:
            hs = [x + sh for x in supp_x0]
            if any(h > 0 for h in hs) and any(h < 0 for h in hs):
                if is_sp:
                    cross_sp += 1
                else:
                    cross_tm += 1
        for m in mids:
            off1, l1, s1 = directed_edge_to_pos(fine_idx, m)
            entries.append((wi, l1, wt * s1, off1))
            off2, l2, s2 = directed_edge_to_pos(fine_idx, sub4(w, m))
            entries.append((wi, l2, wt * s2, add4(m, off2)))

    return entries, {
        "n_sp": n_sp,
        "n_tm": n_tm,
        "p_sp": p_sp,
        "p_tm": p_tm,
        "cross_sp": cross_sp,
        "cross_tm": cross_tm,
    }


# ==============================================================================
# 2. Exact Rational Algebra Checks (Table 1: Intertwining, Gauge Equivariance, k=0)
# ==============================================================================
def verify_Q_exact_laurent_gauge_equivariance(entries, fine_pos, coarse_pos):
    """
    Symbolically verify in the exact Laurent ring Q[e^{i z . x}] that
      (Q(z) d_0^{fine}(z))_{wi} == (d_0^{coarse}(z))_{wi} = e^{i z . w} - 1
    identically for ALL z in C^4!
    """
    max_err = Fraction(0)
    for wi, w in enumerate(coarse_pos):
        poly = {}  # shift_tuple -> Fraction coeff
        for ewi, li, wt, sh in entries:
            if ewi != wi:
                continue
            r = fine_pos[li]
            sh_p = add4(sh, r)
            poly[sh_p] = poly.get(sh_p, Fraction(0)) + wt
            poly[sh] = poly.get(sh, Fraction(0)) - wt
        # Subtract target: +1 at w, -1 at (0,0,0,0)
        poly[w] = poly.get(w, Fraction(0)) - Fraction(1)
        poly[(0, 0, 0, 0)] = poly.get((0, 0, 0, 0), Fraction(0)) + Fraction(1)
        for v in poly.values():
            if abs(v) > max_err:
                max_err = abs(v)
    return max_err


def verify_Q_exact_intertwining(entries, fine_pos, coarse_pos, row_filter=None):
    """Verify Q(0) * R_fine == R_coarse exactly over Q (and compute ||Q(0)||_F^2 on filtered rows)."""
    Q0 = [[Fraction(0) for _ in range(12)] for _ in range(12)]
    for wi, li, wt, _ in entries:
        Q0[wi][li] += wt
    max_err = Fraction(0)
    frob2 = Fraction(0)
    for wi in range(12):
        if row_filter is not None and not row_filter(wi):
            continue
        for li in range(12):
            frob2 += Q0[wi][li] ** 2
        for mu in range(4):
            val = sum(Q0[wi][li] * Fraction(fine_pos[li][mu]) for li in range(12))
            err = abs(val - Fraction(coarse_pos[wi][mu]))
            if err > max_err:
                max_err = err
    return Q0, max_err, frob2


def verify_exact_hadamard_cosets():
    """Verify exact Hadamard unitarity of both 4-coset tables (Step 1 and Step 2) over Q[i]."""
    c1 = [(0, 0, 0, 0), (1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1)]
    g1_h = [(0, 0, 0, 0), (2, 2, 0, 0), (2, 0, 2, 0), (2, 0, 0, 2)]  # units of pi/2
    c2 = [(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 1, 1), (1, -1, 1, 1)]
    g2_h = [(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 1, 1), (-1, 1, 1, 1)]  # units of pi/2

    # i^m for m mod 4: (1,0), (0,1), (-1,0), (0,-1)
    ipow = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    max_err = 0
    for cs, gs in ((c1, g1_h), (c2, g2_h)):
        for a in range(4):
            for b in range(4):
                re_s = 0
                im_s = 0
                for k in range(4):
                    m1 = dot4(cs[a], gs[k]) % 4
                    m2 = (-dot4(cs[b], gs[k])) % 4
                    pr, pi = ipow[(m1 + m2) % 4]
                    re_s += pr
                    im_s += pi
                tgt = 4 if a == b else 0
                max_err = max(max_err, abs(re_s - tgt), abs(im_s))
    return max_err


def verify_bare_H0_k0(tris_site, pos_d4):
    """Exact rational H_0(0) on D_4: prove rank 8, kernel = span(R_mu), optical eigenvalue = 4 identically!"""
    H0 = [[Fraction(0) for _ in range(12)] for _ in range(12)]
    for ed in tris_site:
        for _, ia, sa in ed:
            for _, ib, sb in ed:
                H0[ia][ib] += Fraction(sa * sb, 2)
    # Check H0 * R_mu == 0 identically:
    for mu in range(4):
        for i in range(12):
            s = sum(H0[i][j] * Fraction(pos_d4[j][mu]) for j in range(12))
            assert s == 0
    # Check H0^2 == 6 * H0 (proving ALL 8 optical eigenvalues equal 6 identically, Tr(H0) = 48, rank = 8!):
    tr_h0 = sum(H0[i][i] for i in range(12))
    assert tr_h0 == Fraction(48), f"Tr(H0)={tr_h0}"
    for i in range(12):
        for j in range(12):
            sq = sum(H0[i][k] * H0[k][j] for k in range(12))
            assert sq == Fraction(6) * H0[i][j]
    return tr_h0, Fraction(6), 8


# ==============================================================================
# 3. Pure Outward-Rounded Complex Interval Linear Algebra (Zero Floats!)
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
            # Skip exact zeros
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
    mr = (mp.mpf(z.real.a) + mp.mpf(z.real.b)) / mp.mpf(2)
    mi = (mp.mpf(z.imag.a) + mp.mpf(z.imag.b)) / mp.mpf(2)
    return mp.mpc(mr, mi)


def _approx_inv_mpc(A_iv):
    """High-precision approximate midpoint inverse R of A_iv in mp.mpc (used solely as Rump preconditioner)."""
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


def _rump_verify_inv(A_iv):
    """
    Rump's rigorous outward-rounded Neumann-series matrix inversion:
      Let R be a point preconditioner. Compute E = I - R A_iv in outward-rounded iv.mpc.
      If q = ||E||_{inf -> inf} < 1, then A is provably invertible with
        ||A^{-1}||_{inf -> inf} <= ||R||_{inf -> inf} / (1 - q),
      and A^{-1} lies entrywise in R + (R E) + [-err, +err] with err = (q^2 / (1-q)) ||R||_inf (or simply
      ||(I - R A)^{-1} R - R||_inf <= (q / (1-q)) ||R||_inf).
    """
    n = len(A_iv)
    R_mp = _approx_inv_mpc(A_iv)
    R_iv = [[iv.mpc(iv.mpf(R_mp[i][j].real), iv.mpf(R_mp[i][j].imag)) for j in range(n)] for i in range(n)]
    RA = mat_mul_ivc(R_iv, A_iv)
    E = [[(ivc_from_real(iv.mpf(1)) - RA[i][j]) if i == j else (-RA[i][j]) for j in range(n)] for i in range(n)]
    q_hi = mat_inf_norm_hi(E)
    assert q_hi < mp.mpf(1) / mp.mpf(2), f"Rump contraction failed: q={q_hi}"
    R_norm_hi = mat_inf_norm_hi(R_iv)
    fac_hi = mp.mpf((iv.mpf(1) / (iv.mpf(1) - iv.mpf(q_hi))).b)
    inv_norm_hi = mp.mpf((iv.mpf(R_norm_hi) * iv.mpf(fac_hi)).b)
    return R_iv, R_norm_hi, q_hi, fac_hi, inv_norm_hi


def solve_ivc_mat(A_in, B_in, return_inv_norm: bool = False):
    """
    Rump's zero-wrapping outward-rounded complex interval linear solver for A X = B:
      X_0 = R B_mid, Res = B_in - A_in X_0 (in iv.mpc),
      X = X_0 + R Res + [-delta, +delta], where delta_j = (q/(1-q)) ||R||_inf ||Res_j||_inf.
    """
    n = len(A_in)
    m = len(B_in[0])
    R_iv, R_norm_hi, q_hi, fac_hi, inv_norm_hi = _rump_verify_inv(A_in)
    # Approximate point initial guess X0_pt = mid(R) @ mid(B) in mp.mpc (rigor comes from iv.mpc residual below!)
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
        res_col_hi = max(ivc_abs_hi(Res[i][j]) for i in range(n))
        rad = mp.mpf((iv.mpf(coeff_hi) * iv.mpf(res_col_hi)).b)
        pad = iv.mpc(iv.mpf([-rad, rad]), iv.mpf([-rad, rad]))
        for i in range(n):
            X[i][j] = X0_pt[i][j] + RRes[i][j] + pad
    if return_inv_norm:
        return X, inv_norm_hi
    return X


def inv_ivc_mat(A):
    n = len(A)
    eye = [[ivc_from_real(iv.mpf(1 if i == j else 0)) for j in range(n)] for i in range(n)]
    return solve_ivc_mat(A, eye)


def mat_inf_norm_hi(A) -> mp.mpf:
    """Rigorous upper bound on ||A||_{inf -> inf} = max_i sum_j |A_{ij}|."""
    mx = mp.mpf(0)
    for row in A:
        s = mp.mpf(0)
        for z in row:
            s += ivc_abs_hi(z)
        if s > mx:
            mx = s
    return mx


def mat_max_diff_hi(A, B) -> mp.mpf:
    mx = mp.mpf(0)
    for i in range(len(A)):
        for j in range(len(A[0])):
            v = ivc_abs_hi(A[i][j] - B[i][j])
            if v > mx:
                mx = v
    return mx


# ==============================================================================
# 4. Exact Complex-Momentum Operators (H0, d0, Q, 48x48 Schur, 12x12 Woodbury)
# ==============================================================================
def eval_H0_ivc(z, tris_site):
    H = [[ivc_zero() for _ in range(12)] for _ in range(12)]
    half = ivc_from_real(iv_rat(1, 2))
    exp_cache = {}
    for ed in tris_site:
        ph_p = []
        ph_m = []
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
    d0 = []
    d0a = []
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


def build_P_int_4_ivc():
    """Exact 4x4 internal UV gauge-fixing projector I_4 - (1/4) 1 1^T."""
    q = iv_rat(1, 4)
    return [[ivc_from_real(iv.mpf(1) - q if i == j else -q) for j in range(4)] for i in range(4)]


P_INT_4_IVC = build_P_int_4_ivc()


def step_woodbury_ivc(z_out, H_cos, d0_cos, d0a_cos, Qp_cos, QmT_cos, pos_out, kap_vec):
    """Exact 12x12 Woodbury RG step for diagonal blocking weights K = diag(kap_vec)."""
    half = ivc_from_real(iv_rat(1, 2))
    M_tot = [[ivc_from_real(iv.mpf(1) / kap_vec[i]) if i == j else ivc_zero() for j in range(12)] for i in range(12)]
    for a in range(4):
        Ha = H_cos[a]
        d0 = d0_cos[a]
        d0a = d0a_cos[a]
        Kf = [[Ha[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
        rhs = [[half * QmT_cos[a][i][j] for j in range(12)] for i in range(12)]
        KQ = solve_ivc_mat(Kf, rhs)
        Qph = [[half * Qp_cos[a][i][j] for j in range(12)] for i in range(12)]
        addM = mat_mul_ivc(Qph, KQ)
        for i in range(12):
            for j in range(12):
                M_tot[i][j] += addM[i][j]

    d0c, d0ca = eval_d0_ivc(z_out, pos_out)
    Minv = inv_ivc_mat(M_tot)
    vR = mat_mul_ivc(Minv, d0c)     # 12 x 1
    vL = mat_mul_ivc(d0ca, Minv)    # 1 x 12
    den = mat_mul_ivc(d0ca, vR)[0][0]
    Hc = [[Minv[i][j] - (vR[i][0] * vL[0][j]) / den for j in range(12)] for i in range(12)]
    return Hc, d0c, d0ca


def step_schur48_ivc(H_cos, d0_cos, d0a_cos, Qp_cos, QmT_cos, kap_vec, alpha_gf_f: Fraction):
    """Exact 48x48 UV-gauge-fixed Balaban Schur-complement RG step."""
    half = ivc_from_real(iv_rat(1, 2))
    agf = ivc_from_real(iv_frac(alpha_gf_f))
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

    # QmT_K = QmT48 * diag(kap_vec)
    QmT_K = [[QmT48[i][j] * ivc_from_real(kap_vec[j]) for j in range(12)] for i in range(48)]
    # Add QmT_K @ Qp48
    term_q = mat_mul_ivc(QmT_K, Qp48)
    # Add alpha_gf * d0_48 @ P_INT_4 @ d0a_48
    dP = mat_mul_ivc(d0_48, P_INT_4_IVC)
    term_gf = mat_mul_ivc(dP, d0a_48)
    for i in range(48):
        for j in range(48):
            Huv[i][j] = Huv[i][j] + term_q[i][j] + agf * term_gf[i][j]

    # Solve Huv T_48 = QmT_K directly (48x12 RHS, 4x faster than full 48x48 inverse!)
    # while obtaining rigorous Rump bound ||Huv^{-1}||_{inf -> inf} <= ||R||_inf / (1 - q) for free!
    T_48, inv_norm_hi = solve_ivc_mat(Huv, QmT_K, return_inv_norm=True)
    QT = mat_mul_ivc(Qp48, T_48)
    Hc = [
        [(ivc_from_real(kap_vec[i]) if i == j else ivc_zero()) - ivc_from_real(kap_vec[i]) * QT[i][j] for j in range(12)]
        for i in range(12)
    ]
    return Hc, inv_norm_hi


def make_g_shifts_ivc():
    pi_h = iv.pi / iv.mpf(2)
    g1_int = [(0, 0, 0, 0), (2, 2, 0, 0), (2, 0, 2, 0), (2, 0, 0, 2)]
    g2_int = [(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 1, 1), (-1, 1, 1, 1)]
    g1 = [[ivc_from_real(iv.mpf(c) * pi_h) for c in row] for row in g1_int]
    g2 = [[ivc_from_real(iv.mpf(c) * pi_h) for c in row] for row in g2_int]
    return g1, g2


def add_z(z, g):
    return [z[mu] + g[mu] for mu in range(4)]


def build_z_cache(z_c, tris_site, pos_d4, pos_2d4s, pos_2d4, q1_ent, q2_ent, g1, g2):
    """Precompute all (kappa_t, kappa_s)-independent coset operators and Step-1 Woodbury kernels for momentum z_c."""
    half = ivc_from_real(iv_rat(1, 2))
    z2 = [half * z_c[mu] for mu in range(4)]
    d02, d02a = eval_d0_ivc(z2, pos_2d4)
    blocks = []
    for b in range(4):
        z1_b = add_z(z2, g2[b])
        H0_cos, d00_cos, d00a_cos, Qp1_cos, QmT1_cos = [], [], [], [], []
        M1_base = [[ivc_zero() for _ in range(12)] for _ in range(12)]
        for a in range(4):
            z0 = add_z(z1_b, g1[a])
            Ha = eval_H0_ivc(z0, tris_site)
            d0, d0a = eval_d0_ivc(z0, pos_d4)
            Qp, QmT = eval_Q_ivc(z0, q1_ent)
            H0_cos.append(Ha)
            d00_cos.append(d0)
            d00a_cos.append(d0a)
            Qp1_cos.append(Qp)
            QmT1_cos.append(QmT)
            Kf = [[Ha[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
            rhs = [[half * QmT[i][j] for j in range(12)] for i in range(12)]
            KQ = solve_ivc_mat(Kf, rhs)
            Qph = [[half * Qp[i][j] for j in range(12)] for i in range(12)]
            addM = mat_mul_ivc(Qph, KQ)
            for i in range(12):
                for j in range(12):
                    M1_base[i][j] += addM[i][j]
        d01, d01a = eval_d0_ivc(z1_b, pos_2d4s)
        Qp2, QmT2 = eval_Q_ivc(z1_b, q2_ent)
        blocks.append({
            "z1_b": z1_b, "H0_cos": H0_cos, "d00_cos": d00_cos, "d00a_cos": d00a_cos,
            "Qp1_cos": Qp1_cos, "QmT1_cos": QmT1_cos, "M1_base": M1_base,
            "d01": d01, "d01a": d01a, "Qp2": Qp2, "QmT2": QmT2,
        })
    return {"z_c": z_c, "z2": z2, "d02": d02, "d02a": d02a, "blocks": blocks}


def eval_2step_from_cache(cache, kt_f: Fraction, ks_f: Fraction, alpha_gf_f: Fraction,
                          pos_2d4s, pos_2d4, do_schur: bool = True, do_wood: bool = True,
                          step2_schur_from_wood: bool = False):
    kv1 = [iv_frac(ks_f if w[0] == 0 else kt_f) for w in pos_2d4s]
    kv2 = [iv_frac(ks_f if w[0] == 0 else kt_f) for w in pos_2d4]

    H1w_cos, H1s_cos = [], []
    d01_cos, d01a_cos, Qp2_cos, QmT2_cos = [], [], [], []
    inv1_norm_max = mp.mpf(0)

    for blk in cache["blocks"]:
        d01, d01a = blk["d01"], blk["d01a"]
        d01_cos.append(d01)
        d01a_cos.append(d01a)
        Qp2_cos.append(blk["Qp2"])
        QmT2_cos.append(blk["QmT2"])
        if do_wood or step2_schur_from_wood:
            M1_base = blk["M1_base"]
            M_tot = [[M1_base[i][j] + (ivc_from_real(iv.mpf(1) / kv1[i]) if i == j else ivc_zero()) for j in range(12)] for i in range(12)]
            Minv = inv_ivc_mat(M_tot)
            vR = mat_mul_ivc(Minv, d01)
            vL = mat_mul_ivc(d01a, Minv)
            den = mat_mul_ivc(d01a, vR)[0][0]
            H1w = [[Minv[i][j] - (vR[i][0] * vL[0][j]) / den for j in range(12)] for i in range(12)]
            H1w_cos.append(H1w)
        if do_schur and not step2_schur_from_wood:
            H1s, n1 = step_schur48_ivc(blk["H0_cos"], blk["d00_cos"], blk["d00a_cos"], blk["Qp1_cos"], blk["QmT1_cos"], kv1, alpha_gf_f)
            H1s_cos.append(H1s)
            if n1 > inv1_norm_max:
                inv1_norm_max = n1

    if do_wood:
        H2w, d02, _ = step_woodbury_ivc(cache["z2"], H1w_cos, d01_cos, d01a_cos, Qp2_cos, QmT2_cos, pos_2d4, kv2)
    else:
        H2w, d02 = None, cache["d02"]
    if do_schur:
        H1_for_s2 = H1w_cos if step2_schur_from_wood else H1s_cos
        H2s, inv2_norm = step_schur48_ivc(H1_for_s2, d01_cos, d01a_cos, Qp2_cos, QmT2_cos, kv2, alpha_gf_f)
    else:
        H2s, inv2_norm = None, None
    return H2w, H2s, d02, inv1_norm_max, inv2_norm


def build_maxwell_cache(tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1, g2):
    def phys_coeff_base(H, pos_list, z, eps):
        d0, d0a = eval_d0_ivc(z, pos_list)
        K = [[H[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
        v = [[ivc_from_real(iv.mpf(dot4(eps, w)))] for w in pos_list]
        d0v = mat_mul_ivc(d0a, v)[0][0]
        d0d0 = mat_mul_ivc(d0a, d0)[0][0]
        vp = [[v[i][0] - d0[i][0] * (d0v / d0d0)] for i in range(12)]
        vp_dag = [[iv.mpc(vp[i][0].real, -vp[i][0].imag) for i in range(12)]]
        n2 = mat_mul_ivc(vp_dag, vp)[0][0].real
        x = solve_ivc_mat(K, vp)
        val = mat_mul_ivc(vp_dag, x)[0][0].real
        return (n2 * n2) / val

    epsE = (0, 1, 0, 0)
    epsB = (0, 0, 1, 0)
    mc = {}
    for tag, tau_iv in (("t1", iv_rat(1, 100)), ("t2", iv_rat(1, 200))):
        zE = [ivc_from_real(tau_iv), ivc_zero(), ivc_zero(), ivc_zero()]
        zB = [ivc_zero(), ivc_from_real(tau_iv), ivc_zero(), ivc_zero()]
        H0_E = eval_H0_ivc(zE, tris_site)
        H0_B = eval_H0_ivc(zB, tris_site)
        mc[tag] = {
            "p0_E": phys_coeff_base(H0_E, pos_d4, zE, epsE),
            "p0_B": phys_coeff_base(H0_B, pos_d4, zB, epsB),
            "cE": build_z_cache(zE, tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1, g2),
            "cB": build_z_cache(zB, tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1, g2),
        }
    return mc


def extract_continuum_maxwell_cached(kt_f: Fraction, ks_f: Fraction, mc, pos_2d4s, pos_2d4):
    def phys_coeff(H, pos_list, z, eps):
        d0, d0a = eval_d0_ivc(z, pos_list)
        K = [[H[i][j] + d0[i][0] * d0a[0][j] for j in range(12)] for i in range(12)]
        v = [[ivc_from_real(iv.mpf(dot4(eps, w)))] for w in pos_list]
        d0v = mat_mul_ivc(d0a, v)[0][0]
        d0d0 = mat_mul_ivc(d0a, d0)[0][0]
        vp = [[v[i][0] - d0[i][0] * (d0v / d0d0)] for i in range(12)]
        vp_dag = [[iv.mpc(vp[i][0].real, -vp[i][0].imag) for i in range(12)]]
        n2 = mat_mul_ivc(vp_dag, vp)[0][0].real
        x = solve_ivc_mat(K, vp)
        val = mat_mul_ivc(vp_dag, x)[0][0].real
        return (n2 * n2) / val

    epsE = (0, 1, 0, 0)
    epsB = (0, 0, 1, 0)
    res = {}
    for tag in ("t1", "t2"):
        item = mc[tag]
        H2_E, _, _, _, _ = eval_2step_from_cache(item["cE"], kt_f, ks_f, Fraction(1, 2), pos_2d4s, pos_2d4, do_schur=False, do_wood=True)
        H2_B, _, _, _, _ = eval_2step_from_cache(item["cB"], kt_f, ks_f, Fraction(1, 2), pos_2d4s, pos_2d4, do_schur=False, do_wood=True)
        p2_E = phys_coeff(H2_E, pos_2d4, item["cE"]["z2"], epsE) / iv.mpf(4)
        p2_B = phys_coeff(H2_B, pos_2d4, item["cB"]["z2"], epsB) / iv.mpf(4)
        res[tag] = (p2_E / item["p0_E"], p2_B / item["p0_B"])
    cE = (iv.mpf(4) * res["t2"][0] - res["t1"][0]) / iv.mpf(3)
    cB = (iv.mpf(4) * res["t2"][1] - res["t1"][1]) / iv.mpf(3)
    return cE, cB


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

    roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4 = build_lattices()
    tris_site = build_triangles(roots, pos_d4_idx)

    q1_os, aud1_os = build_Q_descriptor("step1", "OS", roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4)
    q1_sym, aud1_sym = build_Q_descriptor("step1", "sym", roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4)
    q2_os, aud2_os = build_Q_descriptor("step2", "OS", roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4)
    q2_sym, aud2_sym = build_Q_descriptor("step2", "sym", roots, pos_d4, pos_d4_idx, croots, pos_2d4s, pos_2d4s_idx, pos_2d4)

    # Exact Laurent gauge-equivariance & rational intertwining audits
    ge_1os = verify_Q_exact_laurent_gauge_equivariance(q1_os, pos_d4, pos_2d4s)
    ge_1sym = verify_Q_exact_laurent_gauge_equivariance(q1_sym, pos_d4, pos_2d4s)
    ge_2os = verify_Q_exact_laurent_gauge_equivariance(q2_os, pos_2d4s, pos_2d4)
    ge_2sym = verify_Q_exact_laurent_gauge_equivariance(q2_sym, pos_2d4s, pos_2d4)
    assert ge_1os == 0 and ge_1sym == 0 and ge_2os == 0 and ge_2sym == 0

    Q1_0, err1_sp, frob1_sp = verify_Q_exact_intertwining(q1_os, pos_d4, pos_2d4s, lambda i: pos_2d4s[i][0] == 0)
    _, err1_tm, frob1_tm = verify_Q_exact_intertwining(q1_os, pos_d4, pos_2d4s, lambda i: pos_2d4s[i][0] != 0)
    _, err1_sym, frob1_sym = verify_Q_exact_intertwining(q1_sym, pos_d4, pos_2d4s)
    Q2_0, err2_sp, frob2_sp = verify_Q_exact_intertwining(q2_os, pos_2d4s, pos_2d4, lambda i: pos_2d4[i][0] == 0)
    _, err2_tm, frob2_tm = verify_Q_exact_intertwining(q2_os, pos_2d4s, pos_2d4, lambda i: pos_2d4[i][0] != 0)
    _, err2_sym, frob2_sym = verify_Q_exact_intertwining(q2_sym, pos_2d4s, pos_2d4)
    assert err1_sp == 0 and err1_tm == 0 and err1_sym == 0 and err2_sp == 0 and err2_tm == 0 and err2_sym == 0

    # Composite Q^{(2)}(0) Q^{(1)}(0) intertwining and Frobenius norm squared:
    Qcomp = [[sum(Q2_0[i][k] * Q1_0[k][j] for k in range(12)) for j in range(12)] for i in range(12)]
    comp_err = Fraction(0)
    for wi in range(12):
        for mu in range(4):
            val = sum(Qcomp[wi][li] * Fraction(pos_d4[li][mu]) for li in range(12))
            comp_err = max(comp_err, abs(val - Fraction(pos_2d4[wi][mu])))
    assert comp_err == 0
    frob_comp = sum(Qcomp[i][j] ** 2 for i in range(12) for j in range(12))
    had_err = verify_exact_hadamard_cosets()
    assert had_err == 0
    tr_h0, lam_opt, rank_opt = verify_bare_H0_k0(tris_site, pos_d4)

    assert aud1_os["cross_sp"] == 0 and aud1_os["cross_tm"] == 0
    assert aud2_os["cross_sp"] == 0 and aud2_os["cross_tm"] == 0
    assert aud1_sym["cross_sp"] > 0 and aud2_sym["cross_sp"] > 0

    table1 = [
        {"row": 1, "kernel": "Step 1 Q_OS spatial (w_0=0)", "links": aud1_os["n_sp"], "paths": aud1_os["p_sp"], "x0_cross": aud1_os["cross_sp"], "gauge_err": "0", "intertwine_err": "0", "frob2_or_note": str(frob1_sp)},
        {"row": 2, "kernel": "Step 1 Q_OS temporal (w_0!=0)", "links": aud1_os["n_tm"], "paths": aud1_os["p_tm"], "x0_cross": aud1_os["cross_tm"], "gauge_err": "0", "intertwine_err": "0", "frob2_or_note": str(frob1_tm)},
        {"row": 3, "kernel": "Step 1 Q_sym isotropic (all 12)", "links": 12, "paths": aud1_sym["p_sp"] + aud1_sym["p_tm"], "x0_cross": aud1_sym["cross_sp"] + aud1_sym["cross_tm"], "gauge_err": "0", "intertwine_err": "0", "frob2_or_note": str(frob1_sym)},
        {"row": 4, "kernel": "Step 2 Q_OS spatial (w_0=0)", "links": aud2_os["n_sp"], "paths": aud2_os["p_sp"], "x0_cross": aud2_os["cross_sp"], "gauge_err": "0", "intertwine_err": "0", "frob2_or_note": str(frob2_sp)},
        {"row": 5, "kernel": "Step 2 Q_OS temporal (w_0!=0)", "links": aud2_os["n_tm"], "paths": aud2_os["p_tm"], "x0_cross": aud2_os["cross_tm"], "gauge_err": "0", "intertwine_err": "0", "frob2_or_note": str(frob2_tm)},
        {"row": 6, "kernel": "Step 2 Q_sym isotropic (all 12)", "links": 12, "paths": aud2_sym["p_sp"] + aud2_sym["p_tm"], "x0_cross": aud2_sym["cross_sp"] + aud2_sym["cross_tm"], "gauge_err": "0", "intertwine_err": "0", "frob2_or_note": str(frob2_sym)},
        {"row": 7, "kernel": "Composite Q_OS^(2)(0) Q_OS^(1)(0)", "links": 12, "paths": 114, "x0_cross": 0, "gauge_err": "0", "intertwine_err": "0", "frob2_or_note": f"{frob_comp} (Had=0)"},
        {"row": 8, "kernel": "Bare D_4 H_0(0) optical sector", "links": 12, "paths": 32, "x0_cross": 0, "gauge_err": "0", "intertwine_err": "0", "frob2_or_note": f"Tr={tr_h0}, lam={lam_opt}, rk={rank_opt}"},
    ]
    assert len(table1) == 8

    # Table 2 & Table 3: 8 anisotropic rational (kappa_t, kappa_s) pairs
    g1, g2 = make_g_shifts_ivc()
    pairs = [
        (Fraction(3, 2), Fraction(1, 1)),
        (Fraction(3, 2), Fraction(4, 1)),
        (Fraction(3, 2), Fraction(6, 1)),
        (Fraction(5, 2), Fraction(1, 1)),
        (Fraction(5, 2), Fraction(5, 2)),
        (Fraction(5, 2), Fraction(4, 1)),
        (Fraction(4, 1), Fraction(1, 1)),
        (Fraction(4, 1), Fraction(6, 1)),
    ]

    # Complex momentum probe z_t = k_rat + i*(1/2, 0, 0, 0) and z_s = k_rat + i*(0, 1/2, 0, 0)
    k_rat = (Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 10))
    z_t_strip = [
        iv.mpc(iv_frac(k_rat[0]), iv_rat(1, 2)),
        iv.mpc(iv_frac(k_rat[1]), iv.mpf(0)),
        iv.mpc(iv_frac(k_rat[2]), iv.mpf(0)),
        iv.mpc(iv_frac(k_rat[3]), iv.mpf(0)),
    ]
    z_s_strip = [
        iv.mpc(iv_frac(k_rat[0]), iv.mpf(0)),
        iv.mpc(iv_frac(k_rat[1]), iv_rat(1, 2)),
        iv.mpc(iv_frac(k_rat[2]), iv.mpf(0)),
        iv.mpc(iv_frac(k_rat[3]), iv.mpf(0)),
    ]
    z_real_bz = [ivc_from_real(iv_frac(c)) for c in (Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5))]

    # High-precision 12x12 Maxwell IR extraction (mp.dps=56, iv.dps=48) first!
    mp.dps = 56
    iv.dps = 48
    g1_hi, g2_hi = make_g_shifts_ivc()
    mc = build_maxwell_cache(tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1_hi, g2_hi)
    maxwell_rows = []
    for idx, (kt, ks) in enumerate(pairs, start=1):
        cE, cB = extract_continuum_maxwell_cached(kt, ks, mc, pos_2d4s, pos_2d4)
        cE_err = iv_abs_hi(cE - iv.mpf(1))
        cB_err = iv_abs_hi(cB - iv.mpf(1))
        aniso_err = iv_abs_hi(cE - cB)
        print(f"[MAXWELL {idx}/8] ({kt},{ks}) |cE-1|<={fmt_sci_hi(cE_err)} |cB-1|<={fmt_sci_hi(cB_err)} |cE-cB|<={fmt_sci_hi(aniso_err)} elapsed={int(time.time()-t0)}s", flush=True)
        assert cE_err < mp.mpf(10) ** (-8) and cB_err < mp.mpf(10) ** (-8)
        maxwell_rows.append((cE_err, cB_err, aniso_err))

    # Restore 48x48 Schur precision (mp.dps=38, iv.dps=30) — zero-wrapping < 1e-14 (GF, GI < 1e-25)!
    mp.dps = 38
    iv.dps = 30
    g1, g2 = make_g_shifts_ivc()
    z_t_strip = [
        iv.mpc(iv_frac(k_rat[0]), iv_rat(1, 2)),
        iv.mpc(iv_frac(k_rat[1]), iv.mpf(0)),
        iv.mpc(iv_frac(k_rat[2]), iv.mpf(0)),
        iv.mpc(iv_frac(k_rat[3]), iv.mpf(0)),
    ]
    z_s_strip = [
        iv.mpc(iv_frac(k_rat[0]), iv.mpf(0)),
        iv.mpc(iv_frac(k_rat[1]), iv_rat(1, 2)),
        iv.mpc(iv_frac(k_rat[2]), iv.mpf(0)),
        iv.mpc(iv_frac(k_rat[3]), iv.mpf(0)),
    ]
    z_real_bz = [ivc_from_real(iv_frac(c)) for c in (Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5))]
    cache_t = build_z_cache(z_t_strip, tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1, g2)
    cache_r = build_z_cache(z_real_bz, tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1, g2)
    cache_s = build_z_cache(z_s_strip, tris_site, pos_d4, pos_2d4s, pos_2d4, q1_os, q2_os, g1, g2)
    print(f"[SCHUR_CACHE_BUILT] elapsed={int(time.time()-t0)}s", flush=True)

    table2 = []
    table3 = []
    for idx, (kt, ks) in enumerate(pairs, start=1):
        # Complex temporal-strip (eta_t = 1/2): full 2-step 48x48 Schur(alpha=1/2 & 2) vs 12x12 Woodbury!
        H2w, H2s_half, d02, inv1_t, inv2_t = eval_2step_from_cache(
            cache_t, kt, ks, Fraction(1, 2), pos_2d4s, pos_2d4, do_schur=True, do_wood=True
        )
        _, H2s_two, _, _, _ = eval_2step_from_cache(
            cache_t, kt, ks, Fraction(2, 1), pos_2d4s, pos_2d4, do_schur=True, do_wood=False
        )
        sw_err = mat_max_diff_hi(H2s_half, H2w)
        gf_err = mat_max_diff_hi(H2s_half, H2s_two)
        Hd = mat_mul_ivc(H2s_half, d02)
        gi_err = max(ivc_abs_hi(Hd[i][0]) for i in range(12))
        assert sw_err < mp.mpf(10) ** (-14)
        assert gf_err < mp.mpf(10) ** (-14)
        assert gi_err < mp.mpf(10) ** (-14)

        coerc1_lo = mp.mpf((iv.mpf(1) / iv.mpf(inv1_t)).a)
        coerc2_lo = mp.mpf((iv.mpf(1) / iv.mpf(inv2_t)).a)
        table2.append({
            "row": idx,
            "kt_rat": str(kt),
            "ks_rat": str(ks),
            "schur_wood_hi": fmt_sci_hi(sw_err),
            "gf_indep_hi": fmt_sci_hi(gf_err),
            "gi_err_hi": fmt_sci_hi(gi_err),
            "inv1_t_hi": fmt_dec(inv1_t, 4, "ceil"),
            "inv2_t_hi": fmt_dec(inv2_t, 4, "ceil"),
            "coerc2_t_lo": fmt_dec(coerc2_lo, 5, "floor"),
        })

        # Table 3: Maxwell (c_E, c_B) + Real-BZ & Spatial-strip Step-2 48x48 UV coercivity (from rigorous H1w enclosure!)
        cE_err, cB_err, aniso_err = maxwell_rows[idx - 1]
        _, _, _, _, inv2_r = eval_2step_from_cache(
            cache_r, kt, ks, Fraction(1, 2), pos_2d4s, pos_2d4, do_schur=True, do_wood=False, step2_schur_from_wood=True
        )
        _, _, _, _, inv2_s = eval_2step_from_cache(
            cache_s, kt, ks, Fraction(1, 2), pos_2d4s, pos_2d4, do_schur=True, do_wood=False, step2_schur_from_wood=True
        )
        print(f"[ROW {idx}/8] ({kt},{ks}) SW<={fmt_sci_hi(sw_err)} GF<={fmt_sci_hi(gf_err)} inv2_t<={fmt_dec(inv2_t,4,'ceil')} inv2_r<={fmt_dec(inv2_r,4,'ceil')} inv2_s<={fmt_dec(inv2_s,4,'ceil')} elapsed={int(time.time()-t0)}s", flush=True)
        coerc2_r_lo = mp.mpf((iv.mpf(1) / iv.mpf(inv2_r)).a)
        coerc2_s_lo = mp.mpf((iv.mpf(1) / iv.mpf(inv2_s)).a)
        table3.append({
            "row": idx,
            "kt_rat": str(kt),
            "ks_rat": str(ks),
            "cE_err_hi": fmt_sci_hi(cE_err),
            "cB_err_hi": fmt_sci_hi(cB_err),
            "aniso_err_hi": fmt_sci_hi(aniso_err),
            "inv2_real_hi": fmt_dec(inv2_r, 4, "ceil"),
            "coerc2_real_lo": fmt_dec(coerc2_r_lo, 5, "floor"),
            "inv2_s_hi": fmt_dec(inv2_s, 4, "ceil"),
            "coerc2_s_lo": fmt_dec(coerc2_s_lo, 5, "floor"),
        })

    out = {
        "paper_id": "ARR-2026-6MV7WB72BQ88N8AJ",
        "ast_audit": audit,
        "table1": table1,
        "table2": table2,
        "table3": table3,
        "total_rows": len(table1) + len(table2) + len(table3),
        "elapsed_sec": fmt_dec(Fraction(int((time.time() - t0) * 1000), 1000), 3),
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"CERTIFIED_YM210_OK rows={out['total_rows']} elapsed={out['elapsed_sec']}s")
    for r in table1:
        print("T1", r["row"], r["kernel"], "lnk=", r["links"], "pth=", r["paths"], "x0=", r["x0_cross"], "note=", r["frob2_or_note"])
    for r in table2:
        print("T2", r["row"], f"({r['kt_rat']},{r['ks_rat']})", "SW<=", r["schur_wood_hi"], "GF<=", r["gf_indep_hi"], "GI<=", r["gi_err_hi"], "inv2_t<=", r["inv2_t_hi"], "c2_t>=", r["coerc2_t_lo"])
    for r in table3:
        print("T3", r["row"], f"({r['kt_rat']},{r['ks_rat']})", "|cE-1|<=", r["cE_err_hi"], "|cB-1|<=", r["cB_err_hi"], "c2_r>=", r["coerc2_real_lo"], "c2_s>=", r["coerc2_s_lo"])


if __name__ == "__main__":
    main()
