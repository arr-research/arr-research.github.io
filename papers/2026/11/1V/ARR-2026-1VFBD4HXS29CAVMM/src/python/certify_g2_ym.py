"""Certified 140-digit interval arithmetic generator for YM-29:
Exact All-Coupling Non-Perturbative Bounds for Exceptional G2 Lattice Yang-Mills Theory.

CRITICAL PRECISION RULE: sets BOTH mp.mp.dps = 140 AND mp.iv.dps = 140.
Zero black-box special functions, zero numerical quadrature, zero IEEE-754 intermediate rounding.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
IV = mp.iv


def iv_from_int(n: int):
    return IV.mpf(n)


def iv_from_rat(num: int, den: int):
    return IV.mpf(num) / IV.mpf(den)


def floor_1e12(x) -> int:
    """Exact outward floor of lower endpoint of mpmath.iv interval at scale 10^12."""
    val = mp.mpf(x.a) * mp.mpf(SCALE)
    return int(mp.floor(val))


def ceil_1e12(x) -> int:
    """Exact outward ceil of upper endpoint of mpmath.iv interval at scale 10^12."""
    val = mp.mpf(x.b) * mp.mpf(SCALE)
    return int(mp.ceil(val))


def fmt6_lo(n_1e12: int) -> str:
    """Outward downward rounding to 6 decimal places from 10^12 integer."""
    # floor(n / 10^6)
    q = n_1e12 // 10**6
    sign = "-" if q < 0 else ""
    aq = abs(q)
    return f"{sign}{aq // 10**6}.{aq % 10**6:06d}"


def fmt6_hi(n_1e12: int) -> str:
    """Outward upward rounding to 6 decimal places from 10^12 integer."""
    q = -((-n_1e12) // 10**6)
    sign = "-" if q < 0 else ""
    aq = abs(q)
    return f"{sign}{aq // 10**6}.{aq % 10**6:06d}"


def iv_besseli_series(nu: int, x):
    """Rigorous 140-digit mpmath.iv enclosure of modified Bessel function I_nu(x) for integer nu >= 0, x >= 0.
    Uses exact Taylor series sum_{m=0}^{M-1} (x/2)^{nu+2m} / (m! (nu+m)!) with rigorous geometric tail bound.
    """
    n = abs(nu)
    if mp.mpf(x.b) == 0:
        return IV.mpf(1) if n == 0 else IV.mpf(0)
    xh = x / IV.mpf(2)
    xh2 = xh * xh
    # Term m=0: (x/2)^n / n!
    term = (xh ** n) / IV.mpf(math.factorial(n))
    total = term
    xh2_hi = mp.mpf(xh2.b)
    m = 0
    while True:
        m += 1
        term = term * xh2 / IV.mpf(m * (n + m))
        total = total + term
        # Ratio of next term to current term is xh2 / ((m+1)*(n+m+1))
        ratio_hi = xh2_hi / mp.mpf((m + 1) * (n + m + 1))
        if ratio_hi < mp.mpf("0.5"):
            rem_hi = mp.mpf(term.b) * ratio_hi / (mp.mpf(1) - ratio_hi)
            if rem_hi < mp.mpf("1e-132") * max(mp.mpf(1), mp.mpf(total.a)):
                total = total + IV.mpf([mp.mpf(0), rem_hi])
                break
    return total


def bessel_upper_envelope(r: int, x_hi: mp.mpf) -> mp.mpf:
    """Elementary rigorous upper bound I_{|r|}(x) <= (x/2)^{|r|} / |r|! * exp(x^2 / (4(|r|+1))) for x <= x_hi."""
    ar = abs(r)
    if x_hi == 0:
        return mp.mpf(1) if ar == 0 else mp.mpf(0)
    xh = x_hi / mp.mpf(2)
    return (xh ** ar) / mp.mpf(math.factorial(ar)) * mp.exp((xh * xh) / mp.mpf(ar + 1))


def build_weyl_g2():
    """Return all 12 elements (A, det) of Weyl group W(G2) acting on Cartan weight coords (a, b)."""
    def ip(u, v):
        return 2 * u[0] * v[0] - u[0] * v[1] - u[1] * v[0] + 2 * u[1] * v[1]

    def refl(alpha, mu):
        k = (2 * ip(mu, alpha)) // ip(alpha, alpha)
        return (mu[0] - k * alpha[0], mu[1] - k * alpha[1])

    def refl_mat(alpha):
        c0 = refl(alpha, (1, 0))
        c1 = refl(alpha, (0, 1))
        return ((c0[0], c1[0]), (c0[1], c1[1]))

    def mat_mul(A, B):
        return (
            (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
        )

    R1 = refl_mat((0, 1))
    R2 = refl_mat((1, -1))
    I2 = ((1, 0), (0, 1))
    Wmap = {I2: 1}
    q = [I2]
    while q:
        A = q.pop()
        for R in (R1, R2):
            B = mat_mul(R, A)
            if B not in Wmap:
                Wmap[B] = -Wmap[A]
                q.append(B)
    assert len(Wmap) == 12
    return Wmap


W_G2 = build_weyl_g2()
RHO_G2 = (3, 2)


def apply_w(A, mu):
    return (A[0][0] * mu[0] + A[0][1] * mu[1], A[1][0] * mu[0] + A[1][1] * mu[1])


def g2_dim(p: int, q: int) -> int:
    return (p + 1) * (q + 1) * (p + q + 2) * (p + 2 * q + 3) * (p + 3 * q + 4) * (2 * p + 3 * q + 5) // 120


def compute_g2_chars(beta_iv, reps=((0, 0), (1, 0), (0, 1), (2, 0))):
    """Compute exact 140-digit mpmath.iv enclosures of c_{(p,q)}(beta) for requested G2 irreps
    via the exact 12-term Weyl-Bessel triple-product identity with rigorous tail remainder.
    """
    x_iv = (IV.mpf(2) * beta_iv) / IV.mpf(7)
    x_hi = mp.mpf(x_iv.b)
    exp_b7 = IV.exp(beta_iv / IV.mpf(7))

    # Determine all required (m, n) shifts = (lam + rho) - w(rho)
    shifts = {}
    max_shift = 0
    for (p, q) in reps:
        lam_rho = (p + 2 * q + 3, p + q + 2)
        for A, detw in W_G2.items():
            wr = apply_w(A, RHO_G2)
            mn = (lam_rho[0] - wr[0], lam_rho[1] - wr[1])
            shifts[mn] = None
            max_shift = max(max_shift, abs(mn[0]), abs(mn[1]))

    # Choose K so that tail sum_{|k| > K} I_{m-k}(x) I_{n-k}(x) I_k(x) < 1e-132
    K = max(25, int(math.ceil(2.5 * float(x_hi))) + max_shift + 30)
    while True:
        # Tail upper bound for |k| > K: I_{m-k} <= I_0(x), I_{n-k} <= I_0(x), and I_k <= envelope(k)
        # Even tighter: for k >= K+1 > max_shift, |m-k| >= k - max_shift >= 1, |n-k| >= k - max_shift >= 1
        if K > max_shift + 2:
            r0 = K + 1 - max_shift
            # term at k=K+1 bounded by env(r0)^2 * env(K+1); ratio for k -> k+1 bounded by (x_hi/2)^3 / ((r0+1)^2 (K+2))
            xh = x_hi / mp.mpf(2)
            ratio = (xh ** 3) / mp.mpf((r0 + 1) * (r0 + 1) * (K + 2))
            if ratio < mp.mpf("0.5"):
                t0 = (bessel_upper_envelope(r0, x_hi) ** 2) * bessel_upper_envelope(K + 1, x_hi)
                tail_bound = mp.mpf(2) * t0 / (mp.mpf(1) - ratio)
                if tail_bound < mp.mpf("1e-132"):
                    break
        K += 15

    # Precompute I_nu(x_iv) for 0 <= nu <= K + max_shift
    max_nu = K + max_shift
    I_cache = [iv_besseli_series(nu, x_iv) for nu in range(max_nu + 1)]

    def get_I(r: int):
        return I_cache[abs(r)]

    # Evaluate w_hat(m, n) for all unique shifts
    tail_iv = IV.mpf([mp.mpf(0), tail_bound])
    for (m, n) in shifts:
        s = IV.mpf(0)
        for k in range(-K, K + 1):
            s = s + get_I(m - k) * get_I(n - k) * get_I(k)
        shifts[(m, n)] = exp_b7 * (s + tail_iv)

    out = {}
    for (p, q) in reps:
        lam_rho = (p + 2 * q + 3, p + q + 2)
        tot = IV.mpf(0)
        for A, detw in W_G2.items():
            wr = apply_w(A, RHO_G2)
            mn = (lam_rho[0] - wr[0], lam_rho[1] - wr[1])
            if detw == 1:
                tot = tot + shifts[mn]
            else:
                tot = tot - shifts[mn]
        out[(p, q)] = tot
    return out


def optimize_alpha_float(d: int, beta_val: float) -> float:
    """Heuristic grid/ternary search (in float) to pick a clean rational witness alpha for Table 2."""
    # Purely chooses a fixed rational witness alpha; the bound itself is valid for ANY alpha >= 0
    # and is rigorously certified in 140-digit mpmath.iv!
    import scipy.special as sp

    def P1p_f(a: float) -> float:
        if a <= 0:
            return 0.0
        # Fast float evaluation of c00, c10
        x = 2.0 * a / 7.0
        K = max(20, int(2.5 * x) + 15)
        I_c = [float(sp.iv(nu, x)) for nu in range(K + 12)]
        cache = {}

        def wh(m, n):
            key = (m, n)
            if key not in cache:
                s = 0.0
                for k in range(-K, K + 1):
                    s += I_c[abs(m - k)] * I_c[abs(n - k)] * I_c[abs(k)]
                cache[key] = math.exp(a / 7.0) * s
            return cache[key]

        def cpq(p, q):
            lr = (p + 2 * q + 3, p + q + 2)
            return sum(detw * wh(lr[0] - apply_w(A, RHO_G2)[0], lr[1] - apply_w(A, RHO_G2)[1]) for A, detw in W_G2.items())

        c0 = cpq(0, 0)
        c7 = cpq(1, 0)
        return c7 / (7.0 * c0), math.log(c0)

    def obj(a: float) -> float:
        if a <= 1e-9:
            return 0.0
        p1, lc = P1p_f(a)
        return (d - 1) * beta_val * (p1 ** 2) + ((d - 1) * (d - 2) / 2.0) * beta_val * (p1 ** 4) - (d - 1) * (a * p1 - lc)

    # Coarse scan on [0, 7*beta + 10]
    best_a, best_v = 0.0, -1e9
    hi = max(10.0, 7.0 * beta_val + 10.0)
    for i in range(1, 250):
        a = hi * i / 250.0
        v = obj(a)
        if v > best_v:
            best_v, best_a = v, a
    # Golden refinement
    lo_a = max(0.0, best_a - hi / 120.0)
    hi_a = best_a + hi / 120.0
    for _ in range(30):
        m1 = lo_a + (hi_a - lo_a) / 3.0
        m2 = hi_a - (hi_a - lo_a) / 3.0
        if obj(m1) < obj(m2):
            lo_a = m1
        else:
            hi_a = m2
    return round((lo_a + hi_a) / 2.0, 4)


def main():
    root = Path(__file__).resolve().parents[2]
    cert_dir = root / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)

    # =========================================================================
    # TABLE 1: Exact 2D G2 Thermodynamics, String Tensions, Casimir Ratio & Octonion Gluelump Norm (8 rows)
    # =========================================================================
    t1_betas = [(1, 2), (1, 1), (2, 1), (4, 1), (7, 1), (10, 1), (14, 1), (21, 1)]
    table1 = []
    for num, den in t1_betas:
        b_iv = iv_from_rat(num, den)
        ch = compute_g2_chars(b_iv, reps=((0, 0), (1, 0), (0, 1), (2, 0)))
        c00, c10, c01, c20 = ch[(0, 0)], ch[(1, 0)], ch[(0, 1)], ch[(2, 0)]
        f2d = IV.log(c00)
        u7 = c10 / (IV.mpf(7) * c00)
        u14 = c01 / (IV.mpf(14) * c00)
        sig7 = -IV.log(u7)
        sig14 = -IV.log(u14)
        casimir_ratio = sig14 / sig7
        # Exact 4-term octonion gluelump norm^2: 1/6 - c10/(12 c00) + c01/(12 c00) - c20/(36 c00)
        vnorm2 = iv_from_rat(1, 6) - c10 / (IV.mpf(12) * c00) + c01 / (IV.mpf(12) * c00) - c20 / (IV.mpf(36) * c00)

        # Verify positive width and tiny interval width (< 1e-120)
        assert mp.mpf(sig7.a) > 0 and mp.mpf(sig14.a) > 0 and mp.mpf(vnorm2.a) > 0
        assert mp.mpf(f2d.b) - mp.mpf(f2d.a) < mp.mpf("1e-120")

        row = {
            "beta_num": num,
            "beta_den": den,
            "beta_str": f"{num}/{den}" if den > 1 else f"{num}",
            "f2d_lo_1e12": floor_1e12(f2d),
            "f2d_hi_1e12": ceil_1e12(f2d),
            "u7_lo_1e12": floor_1e12(u7),
            "u7_hi_1e12": ceil_1e12(u7),
            "sig7_lo_1e12": floor_1e12(sig7),
            "sig7_hi_1e12": ceil_1e12(sig7),
            "sig14_lo_1e12": floor_1e12(sig14),
            "sig14_hi_1e12": ceil_1e12(sig14),
            "ratio_lo_1e12": floor_1e12(casimir_ratio),
            "ratio_hi_1e12": ceil_1e12(casimir_ratio),
            "vnorm2_lo_1e12": floor_1e12(vnorm2),
            "vnorm2_hi_1e12": ceil_1e12(vnorm2),
        }
        table1.append(row)

    # =========================================================================
    # TABLE 2: All-Coupling 3D & 4D G2 Free-Energy and Plaquette Enclosures (8 rows)
    # =========================================================================
    t2_specs = [
        (3, 1, 1, 1, 10),
        (3, 4, 1, 1, 2),
        (3, 14, 1, 2, 1),
        (3, 24, 1, 2, 1),
        (4, 1, 1, 1, 10),
        (4, 4, 1, 1, 2),
        (4, 14, 1, 2, 1),
        (4, 20, 1, 2, 1),
    ]
    table2 = []
    for d, bnum, bden, dnum, dden in t2_specs:
        b_iv = iv_from_rat(bnum, bden)
        del_iv = iv_from_rat(dnum, dden)
        ch_b = compute_g2_chars(b_iv, reps=((0, 0), (1, 0)))
        c00_b = ch_b[(0, 0)]
        f_slice = IV.mpf(d - 1) * IV.log(c00_b)

        # Optimize variational witness alpha for axial-gauge link tilting
        alpha_opt = optimize_alpha_float(d, bnum / bden)
        a_num = int(round(alpha_opt * 10000))
        a_den = 10000
        a_iv = iv_from_rat(a_num, a_den)
        if a_num > 0:
            ch_a = compute_g2_chars(a_iv, reps=((0, 0), (1, 0)))
            p1_a = ch_a[(1, 0)] / (IV.mpf(7) * ch_a[(0, 0)])
            f_var = (
                IV.mpf(d - 1) * b_iv * (p1_a ** 2)
                + iv_from_rat((d - 1) * (d - 2), 2) * b_iv * (p1_a ** 4)
                - IV.mpf(d - 1) * (a_iv * p1_a - IV.log(ch_a[(0, 0)]))
            )
        else:
            f_var = IV.mpf(0)

        if mp.mpf(f_var.a) >= mp.mpf(f_slice.a):
            f_lo = f_var
            branch = "axial-var"
            alpha_used_num, alpha_used_den = a_num, a_den
        else:
            f_lo = f_slice
            branch = "2d-slice"
            alpha_used_num, alpha_used_den = 0, 1

        n_planes = d * (d - 1) // 2
        # RIGOROUS d-way Holder + axial-gauge upper bound: f_d(beta) <= (d - 1) ln c_{(0,0)}((d/2) * beta)
        ch_hb = compute_g2_chars(iv_from_rat(d, 2) * b_iv, reps=((0, 0),))
        f_ub = IV.mpf(d - 1) * IV.log(ch_hb[(0, 0)])

        # Secant plaquette bounds via convexity of f_d(beta):
        # (f_lo(b) - f_ub(b - del)) / (n_planes * del) <= P_d(b) <= (f_ub(b + del) - f_lo(b)) / (n_planes * del)
        ch_bm = compute_g2_chars(iv_from_rat(d, 2) * (b_iv - del_iv), reps=((0, 0),))
        ch_bp = compute_g2_chars(iv_from_rat(d, 2) * (b_iv + del_iv), reps=((0, 0),))
        f_ub_bm = IV.mpf(d - 1) * IV.log(ch_bm[(0, 0)])
        f_ub_bp = IV.mpf(d - 1) * IV.log(ch_bp[(0, 0)])

        p_lo_raw = (f_lo - f_ub_bm) / (IV.mpf(n_planes) * del_iv)
        # Convexity floor: since f_d(0) = 0, f_d'(0) = 0, and f_d is convex, P_d(beta) >= f_d(beta)/(n_planes * beta) >= f_lo / (n_planes * beta) > 0
        p_lo_conv = f_lo / (IV.mpf(n_planes) * b_iv)
        p_lo = p_lo_raw if mp.mpf(p_lo_raw.a) >= mp.mpf(p_lo_conv.a) else p_lo_conv
        p_hi_raw = (f_ub_bp - f_lo) / (IV.mpf(n_planes) * del_iv)
        p_hi = p_hi_raw if mp.mpf(p_hi_raw.b) <= mp.mpf(1) else IV.mpf(1)

        assert mp.mpf(f_lo.a) > 0 and mp.mpf(f_ub.a) >= mp.mpf(f_lo.b)
        assert mp.mpf(p_lo.a) > 0 and mp.mpf(p_hi.b) <= mp.mpf(1)

        table2.append({
            "d": d,
            "beta_num": bnum,
            "beta_den": bden,
            "delta_num": dnum,
            "delta_den": dden,
            "branch": branch,
            "alpha_num": alpha_used_num,
            "alpha_den": alpha_used_den,
            "alpha_str": f"{alpha_used_num / alpha_used_den:.4f}" if alpha_used_num > 0 else "0",
            "f_lo_1e12": floor_1e12(f_lo),
            "f_ub_1e12": ceil_1e12(f_ub),
            "p_lo_1e12": floor_1e12(p_lo),
            "p_ub_1e12": ceil_1e12(p_hi),
        })

    # =========================================================================
    # TABLE 3: Octonion-Gluelump String Breaking (d=3,4) & Bakry-Emery LSI Curvature (8 rows)
    # =========================================================================
    # Rows 1-4: All-coupling octonion-gluelump fundamental potential ceiling V_7(R) <= 8*sig7_2D(beta) + (9/7)*N_loc(d)*beta
    # Rows 5-8: Exact G2 Bakry-Emery curvature kappa = 1 - 8(d-1)beta/7 and sharp variance bound 18/(49*kappa)
    t3_sb_specs = [
        (3, 1, 2),
        (3, 1, 1),
        (3, 2, 1),
        (4, 1, 1),
    ]
    table3_sb = []
    for d, bnum, bden in t3_sb_specs:
        b_iv = iv_from_rat(bnum, bden)
        ch = compute_g2_chars(b_iv, reps=((0, 0), (1, 0)))
        u7 = ch[(1, 0)] / (IV.mpf(7) * ch[(0, 0)])
        sig7 = -IV.log(u7)
        n_loc = 2 * (8 * d - 19)  # 10 in 3D, 26 in 4D
        v_ub = IV.mpf(8) * sig7 + iv_from_rat(9 * n_loc, 7) * b_iv
        s7_ub = ceil_1e12(sig7)
        v7_ub = max(ceil_1e12(v_ub), 8 * s7_ub + (9 * n_loc * bnum * SCALE + 7 * bden - 1) // (7 * bden))
        table3_sb.append({
            "kind": "string_breaking",
            "d": d,
            "beta_num": bnum,
            "beta_den": bden,
            "beta_str": f"{bnum}/{bden}" if bden > 1 else f"{bnum}",
            "n_loc": n_loc,
            "sig7_2d_ub_1e12": s7_ub,
            "v7_ub_1e12": v7_ub,
        })

    t3_be_specs = [
        (2, 1, 2),   # beta_max = 7/8 = 0.875
        (3, 1, 4),   # beta_max = 7/16 = 0.4375
        (4, 1, 8),   # beta_max = 7/24 = 0.291667
        (4, 1, 6),   # beta = 1/6 < 7/24 -> kappa = 3/7, var_ub = 6/7 < 1
    ]
    table3_be = []
    for d, bnum, bden in t3_be_specs:
        # Exact rational arithmetic for kappa_G2 = 1 - 8(d-1)beta/7 and var_ub = 18 / (49 * kappa)
        b_iv = iv_from_rat(bnum, bden)
        hess_iv = iv_from_rat(8 * (d - 1), 7) * b_iv
        kap_iv = IV.mpf(1) - hess_iv
        assert mp.mpf(kap_iv.a) > 0
        var_iv = iv_from_rat(18, 49) / kap_iv
        kap_lo = floor_1e12(kap_iv)
        # Exact Lean-safe ceiling ensuring 49 * var_hi * kap_lo >= 18 * SCALE^2
        var_hi = max(ceil_1e12(var_iv), (18 * SCALE * SCALE + 49 * kap_lo - 1) // (49 * kap_lo))
        table3_be.append({
            "kind": "bakry_emery",
            "d": d,
            "beta_num": bnum,
            "beta_den": bden,
            "beta_str": f"{bnum}/{bden}",
            "hess_ub_1e12": ceil_1e12(hess_iv),
            "kap_lo_1e12": kap_lo,
            "var_ub_1e12": var_hi,
        })

    payload = {
        "paper_id": "ARR-2026-1VFBD4HXS29CAVMM",
        "precision": {"mp_dps": 140, "iv_dps": 140, "scale": SCALE},
        "table1": table1,
        "table2": table2,
        "table3_sb": table3_sb,
        "table3_be": table3_be,
    }
    out_path = cert_dir / "g2_ym_certs.json"
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("=== TABLE 1 (2D G2 Exact Thermodynamics & Octonion Gluelump) ===")
    for r in table1:
        print(
            f"beta={r['beta_str']:>4}  f2D=[{fmt6_lo(r['f2d_lo_1e12'])}, {fmt6_hi(r['f2d_hi_1e12'])}]  "
            f"sig7={fmt6_lo(r['sig7_lo_1e12'])}  sig14={fmt6_lo(r['sig14_lo_1e12'])}  "
            f"ratio={fmt6_lo(r['ratio_lo_1e12'])}  <||v||^2>={fmt6_lo(r['vnorm2_lo_1e12'])}"
        )
    print("=== TABLE 2 (3D/4D G2 Free-Energy & Plaquette Enclosures) ===")
    for r in table2:
        print(
            f"d={r['d']} beta={r['beta_num']:>2} ({r['branch']:>9} a={r['alpha_str']:>6})  "
            f"f=[{fmt6_lo(r['f_lo_1e12'])}, {fmt6_hi(r['f_ub_1e12'])}]  "
            f"P=[{fmt6_lo(r['p_lo_1e12'])}, {fmt6_hi(r['p_ub_1e12'])}]"
        )
    print("=== TABLE 3A (d>=3 Octonion-Gluelump String Breaking) ===")
    for r in table3_sb:
        print(
            f"d={r['d']} beta={r['beta_str']:>4} N_loc={r['n_loc']:>2}  "
            f"sig7_2D_ub={fmt6_hi(r['sig7_2d_ub_1e12'])}  V7_ub={fmt6_hi(r['v7_ub_1e12'])}"
        )
    print("=== TABLE 3B (G2 Bakry-Emery Curvature & Plaquette Variance) ===")
    for r in table3_be:
        print(
            f"d={r['d']} beta={r['beta_str']:>4}  hess_ub={fmt6_hi(r['hess_ub_1e12'])}  "
            f"kap_lo={fmt6_lo(r['kap_lo_1e12'])}  var_ub={fmt6_hi(r['var_ub_1e12'])}"
        )
    print("YM29_CERTS_GENERATED_OK")


if __name__ == "__main__":
    main()
