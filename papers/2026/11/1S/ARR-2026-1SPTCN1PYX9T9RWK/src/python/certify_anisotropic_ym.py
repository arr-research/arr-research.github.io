"""
140-digit zero-quadrature mpmath.iv certification for YM-21:
Exact All-Coupling Anisotropic Lattice Yang-Mills Theory (beta_s != beta_t):
Strict Two-Sided Spatial/Temporal String-Tension Hierarchy, Hamiltonian
Kogut-Susskind Limit Enclosures, and Directional Bakry-Emery Curvature.

Zero black-box special functions, zero numerical quadrature, direct mp.floor/mp.ceil
outward integer rounding at scale 10^12.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from mpmath import iv, mp

SCALE = 10**12
mp.dps = 140
iv.dps = 140


def iv_frac(f: Fraction) -> iv.mpf:
    return iv.mpf(f.numerator) / iv.mpf(f.denominator)


def floor_scaled(x: iv.mpf, scale: int = SCALE) -> int:
    return int(mp.floor(mp.mpf(x.a) * scale))


def ceil_scaled(x: iv.mpf, scale: int = SCALE) -> int:
    return int(mp.ceil(mp.mpf(x.b) * scale))


def fmt_floor_dec(x: iv.mpf, digits: int = 6) -> str:
    s = 10**digits
    val = int(mp.floor(mp.mpf(x.a) * s))
    sign = "-" if val < 0 else ""
    av = abs(val)
    return f"{sign}{av // s}.{av % s:0{digits}d}"


def fmt_ceil_dec(x: iv.mpf, digits: int = 6) -> str:
    s = 10**digits
    val = int(mp.ceil(mp.mpf(x.b) * s))
    sign = "-" if val < 0 else ""
    av = abs(val)
    return f"{sign}{av // s}.{av % s:0{digits}d}"


def bessel_i_iv(nu: int, x: iv.mpf) -> iv.mpf:
    """Zero-black-box Maclaurin series + geometric tail bound for I_nu(x), nu in Z, x >= 0."""
    n = abs(int(nu))
    if mp.mpf(x.b) == 0:
        return iv.mpf(1) if n == 0 else iv.mpf(0)
    half_x = x / iv.mpf(2)
    half_x2 = half_x * half_x
    fact = mp.mpf(1)
    for k in range(1, n + 1):
        fact *= k
    term = (half_x ** n) / iv.mpf(fact)
    total = term
    k = 0
    x2_hi = mp.mpf(half_x2.b)
    while True:
        k += 1
        term = term * half_x2 / iv.mpf(k * (n + k))
        total += term
        ratio = x2_hi / (mp.mpf(k + 1) * mp.mpf(n + k + 1))
        if ratio < mp.mpf("0.5"):
            tail_hi = mp.mpf(term.b) * ratio / (mp.mpf(1) - ratio)
            if tail_hi < mp.mpf("1e-125"):
                return total + iv.mpf([mp.mpf(0), tail_hi])


def tanh_iv(x: iv.mpf) -> iv.mpf:
    e2x = iv.exp(iv.mpf(2) * x)
    return (e2x - iv.mpf(1)) / (e2x + iv.mpf(1))


def det_small_iv(mat: list[list[iv.mpf]]) -> iv.mpf:
    n = len(mat)
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        a, b, c = mat[0]
        d, e, f = mat[1]
        g, h, i = mat[2]
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    if n == 4:
        res = iv.mpf(0)
        for col in range(4):
            sub = [[mat[r][c] for c in range(4) if c != col] for r in range(1, 4)]
            t = mat[0][col] * det_small_iv(sub)
            res = res + t if col % 2 == 0 else res - t
        return res
    raise ValueError(f"Unsupported N={n}")


def su_n_c0_and_u1_iv(N: int, alpha: iv.mpf) -> tuple[iv.mpf, iv.mpf]:
    if N == 2:
        if mp.mpf(alpha.b) == 0:
            return iv.mpf(1), iv.mpf(0)
        i1 = bessel_i_iv(1, alpha)
        i2 = bessel_i_iv(2, alpha)
        return (iv.mpf(2) / alpha) * i1, i2 / i1

    x = alpha / iv.mpf(N)
    if mp.mpf(x.b) == 0:
        return iv.mpf(1), iv.mpf(0)

    x_hi = mp.mpf(x.b)
    q_max = max(35, int(mp.ceil(3.0 * x_hi)) + 30)
    bcache: dict[int, iv.mpf] = {}

    def get_I(k: int) -> iv.mpf:
        ak = abs(k)
        if ak not in bcache:
            bcache[ak] = bessel_i_iv(ak, x)
        return bcache[ak]

    def get_Ip(k: int) -> iv.mpf:
        return (get_I(k - 1) + get_I(k + 1)) / iv.mpf(2)

    z_sum = iv.mpf(0)
    dz_dx_sum = iv.mpf(0)
    for q in range(q_max + 1):
        M = [[get_I(l - j + q) for l in range(N)] for j in range(N)]
        dv = det_small_iv(M)
        ddv = iv.mpf(0)
        for r in range(N):
            Mr = [[get_Ip(l - j + q) if j == r else M[j][l] for l in range(N)] for j in range(N)]
            ddv += det_small_iv(Mr)
        mult = iv.mpf(1) if q == 0 else iv.mpf(2)
        z_sum += mult * dv
        dz_dx_sum += mult * ddv

    m0 = q_max + 1 - (N - 1)
    assert m0 >= 10
    base_a = (x_hi / 2) ** m0 / mp.factorial(m0) * mp.exp(x_hi * x_hi / (4 * (m0 + 1)))
    ratio_a = (x_hi / 2) / mp.mpf(m0 + 1)
    assert ratio_a < mp.mpf("0.25")
    had_z = mp.mpf(2) * (mp.mpf(N) ** (mp.mpf(N) / 2)) * (base_a ** N) / (mp.mpf(1) - ratio_a ** N)

    m1 = m0 - 1
    base_d = (x_hi / 2) ** m1 / mp.factorial(m1) * mp.exp(x_hi * x_hi / (4 * (m1 + 1)))
    ratio_d = (x_hi / 2) / mp.mpf(m1 + 1)
    had_dz = (
        mp.mpf(2) * mp.mpf(N) * (mp.mpf(N) ** (mp.mpf(N) / 2))
        * base_d * (base_a ** (N - 1)) / (mp.mpf(1) - ratio_d * (ratio_a ** (N - 1)))
    )
    assert had_z < mp.mpf("1e-100") and had_dz < mp.mpf("1e-100")

    c0 = z_sum + iv.mpf([-had_z, had_z])
    dz_dx = dz_dx_sum + iv.mpf([-had_dz, had_dz])
    u1 = dz_dx / (iv.mpf(N) * c0)
    return c0, u1


def aniso_kraft_polys_iv(d: int, rho_s: iv.mpf, rho_t: iv.mpf) -> tuple[iv.mpf, iv.mpf, iv.mpf]:
    """
    Exact anisotropic odd-subset branching polynomials:
      F_t(rho_t)           = (rho_t / 2) * [(1+rho_t)^(2d-3) - (1-rho_t)^(2d-3)]
      F_s^(t)(rho_s,rho_t) = (rho_t / 2) * [(1+rho_t)*(1+rho_s)^(2d-4) - (1-rho_t)*(1-rho_s)^(2d-4)]
      F_s^(s)(rho_s,rho_t) = (rho_s / 2) * [(1+rho_t)^2*(1+rho_s)^(2d-5) - (1-rho_t)^2*(1-rho_s)^(2d-5)]
    """
    one = iv.mpf(1)
    half = iv.mpf(1) / iv.mpf(2)
    Ft = half * rho_t * ((one + rho_t) ** (2 * d - 3) - (one - rho_t) ** (2 * d - 3))
    Fst = half * rho_t * (
        (one + rho_t) * ((one + rho_s) ** (2 * d - 4))
        - (one - rho_t) * ((one - rho_s) ** (2 * d - 4))
    )
    Fss = half * rho_s * (
        ((one + rho_t) ** 2) * ((one + rho_s) ** (2 * d - 5))
        - ((one - rho_t) ** 2) * ((one - rho_s) ** (2 * d - 5))
    )
    return Ft, Fst, Fss


def f_aniso_tP_iv(d: int, N: int, beta_t: iv.mpf) -> iv.mpf:
    c0_t, _ = su_n_c0_and_u1_iv(N, beta_t)
    return iv.mpf(d - 1) * iv.log(c0_t)


def f_aniso_sP_iv(d: int, N: int, beta_s: iv.mpf) -> iv.mpf:
    # Exact axial-gauge lower bound along spatial axis 1: (d - 2) spatial planes contain axis 1
    c0_s, _ = su_n_c0_and_u1_iv(N, beta_s)
    return iv.mpf(d - 2) * iv.log(c0_s)


def f_aniso_tGB_iv(d: int, N: int, beta_s: iv.mpf, beta_t: iv.mpf, h: iv.mpf) -> iv.mpf:
    c0, u_n = su_n_c0_and_u1_iv(N, iv.mpf(N) * h)
    lam_n = iv.mpf(N) * h * u_n - iv.log(c0)
    n_s = (d - 1) * (d - 2) // 2
    return iv.mpf(d - 1) * beta_t * (u_n ** 2) + iv.mpf(n_s) * beta_s * (u_n ** 4) - iv.mpf(d - 1) * lam_n


def f_aniso_holder_iv(d: int, N: int, beta_s: iv.mpf, beta_t: iv.mpf, w: iv.mpf) -> iv.mpf:
    """
    Weighted 1-temporal + (d-1)-spatial axial-gauge Holder upper bound:
      (d-1)*w * ln c0(beta_t / w) + (d-2)*(1-w) * ln c0((d-1)*beta_s / (2*(1-w)))
    """
    one = iv.mpf(1)
    c0_t, _ = su_n_c0_and_u1_iv(N, beta_t / w)
    c0_s, _ = su_n_c0_and_u1_iv(N, (iv.mpf(d - 1) / (iv.mpf(2) * (one - w))) * beta_s)
    return iv.mpf(d - 1) * w * iv.log(c0_t) + iv.mpf(d - 2) * (one - w) * iv.log(c0_s)


def f_aniso_ks_hi_iv(d: int, N: int, beta_s: iv.mpf, beta_t: iv.mpf) -> iv.mpf:
    """Exact Kogut-Susskind pointwise spatial-plaquette upper bound."""
    c0_t, _ = su_n_c0_and_u1_iv(N, beta_t)
    n_s = (d - 1) * (d - 2) // 2
    return iv.mpf(d - 1) * iv.log(c0_t) + iv.mpf(n_s) * beta_s


def certify_table1() -> list[dict]:
    """
    Table 1: 8 strict two-sided anisotropic string-tension hierarchy certificates in 3D & 4D SU(2):
      - 4 rows with beta_t >> beta_s certifying: 0 < sigma_t_lo <= sigma_t_hi < sigma_s_lo
      - 4 rows with beta_s >> beta_t certifying: 0 < sigma_s_lo <= sigma_s_hi < sigma_t_lo
    """
    # Part A (beta_t > beta_s): certify sigma_t_lo > 0, sigma_t_hi = -ln P_t_lo, sigma_s_lo > sigma_t_hi!
    # P_t_lo = (f_tP(beta_t) - f_hi(beta_s, 0)) / ((d - 1) * beta_t)
    # where f_hi(beta_s, 0) = (d - 2) * ln c0(SU(2), (d-1)/2 * beta_s)
    specs_t_dom = [
        # (d, beta_s, beta_t, rho_s, rho_t)
        (3, Fraction(1, 50000), Fraction(1, 20), Fraction(30, 100), Fraction(52, 100)),
        (3, Fraction(1, 50000), Fraction(3, 40), Fraction(28, 100), Fraction(54, 100)),
        (4, Fraction(1, 500000), Fraction(1, 100), Fraction(26, 100), Fraction(38, 100)),
        (4, Fraction(1, 500000), Fraction(1, 60), Fraction(24, 100), Fraction(38, 100)),
    ]
    # Part B (beta_s > beta_t): certify sigma_s_lo > 0, sigma_s_hi = -ln P_s_lo, sigma_t_lo > sigma_s_hi!
    # P_s_lo = (f_sP(beta_s) - f_hi(0, beta_t)) / (C(d-1,2) * beta_s)
    # where f_hi(0, beta_t) = (d - 1) * ln c0(SU(2), beta_t)
    specs_s_dom = [
        (3, Fraction(1, 20), Fraction(1, 50000), Fraction(58, 100), Fraction(42, 100)),
        (3, Fraction(3, 40), Fraction(1, 50000), Fraction(58, 100), Fraction(42, 100)),
        (4, Fraction(1, 100), Fraction(1, 1000000), Fraction(38, 100), Fraction(34, 100)),
        (4, Fraction(1, 60), Fraction(1, 1000000), Fraction(38, 100), Fraction(34, 100)),
    ]

    rows = []
    for mode, specs in [("sigma_s > sigma_t", specs_t_dom), ("sigma_t > sigma_s", specs_s_dom)]:
        for d, bs_fr, bt_fr, rs_fr, rt_fr in specs:
            bs = iv_frac(bs_fr)
            bt = iv_frac(bt_fr)
            rs = iv_frac(rs_fr)
            rt = iv_frac(rt_fr)
            Ft, Fst, Fss = aniso_kraft_polys_iv(d, rs, rt)
            assert mp.mpf(Ft.b) <= 1, f"Ft={Ft} > 1 for {d}, {rs_fr}, {rt_fr}"
            assert mp.mpf(Fst.b) <= 1, f"Fst={Fst} > 1 for {d}, {rs_fr}, {rt_fr}"
            assert mp.mpf(Fss.b) <= 1, f"Fss={Fss} > 1 for {d}, {rs_fr}, {rt_fr}"

            ts = tanh_iv(bs)
            tt = tanh_iv(bt)
            as_iv = ts / (rs ** 4)
            at_iv = tt / (rt ** 4)
            assert mp.mpf(as_iv.b) < 1 and mp.mpf(at_iv.b) < 1, f"alpha >= 1: {as_iv}, {at_iv}"

            sig_s_lo = -iv.log(as_iv)
            sig_t_lo = -iv.log(at_iv)

            if mode == "sigma_s > sigma_t":
                # Upper bound on sigma_t via P_t_lo
                c0_s0, _ = su_n_c0_and_u1_iv(2, (iv.mpf(d - 1) / iv.mpf(2)) * bs)
                f_hi_0 = iv.mpf(d - 2) * iv.log(c0_s0)
                f_lo_t = f_aniso_tP_iv(d, 2, bt)
                p_lo = (f_lo_t - f_hi_0) / (iv.mpf(d - 1) * bt)
                assert mp.mpf(p_lo.a) > 0
                sig_small_hi = -iv.log(p_lo)
                assert mp.mpf(sig_t_lo.a) > 0
                assert mp.mpf(sig_small_hi.b) < mp.mpf(sig_s_lo.a), (
                    f"Hierarchy failed: sig_t_hi={sig_small_hi} vs sig_s_lo={sig_s_lo}"
                )
                rows.append({
                    "mode": mode,
                    "d": d,
                    "beta_s": str(bs_fr),
                    "beta_t": str(bt_fr),
                    "rho_s": f"{float(rs_fr):.2f}",
                    "rho_t": f"{float(rt_fr):.2f}",
                    "sig_small_lo_scaled": floor_scaled(sig_t_lo),
                    "sig_small_hi_scaled": ceil_scaled(sig_small_hi),
                    "sig_large_lo_scaled": floor_scaled(sig_s_lo),
                    "sig_small_lo_dec": fmt_floor_dec(sig_t_lo, 6),
                    "sig_small_hi_dec": fmt_ceil_dec(sig_small_hi, 6),
                    "sig_large_lo_dec": fmt_floor_dec(sig_s_lo, 6),
                })
            else:
                # Upper bound on sigma_s via P_s_lo
                c0_t0, _ = su_n_c0_and_u1_iv(2, bt)
                f_hi_0 = iv.mpf(d - 1) * iv.log(c0_t0)
                f_lo_s = f_aniso_sP_iv(d, 2, bs)
                n_s = (d - 1) * (d - 2) // 2
                p_lo = (f_lo_s - f_hi_0) / (iv.mpf(n_s) * bs)
                assert mp.mpf(p_lo.a) > 0
                sig_small_hi = -iv.log(p_lo)
                assert mp.mpf(sig_s_lo.a) > 0
                assert mp.mpf(sig_small_hi.b) < mp.mpf(sig_t_lo.a), (
                    f"Hierarchy failed: sig_s_hi={sig_small_hi} vs sig_t_lo={sig_t_lo}"
                )
                rows.append({
                    "mode": mode,
                    "d": d,
                    "beta_s": str(bs_fr),
                    "beta_t": str(bt_fr),
                    "rho_s": f"{float(rs_fr):.2f}",
                    "rho_t": f"{float(rt_fr):.2f}",
                    "sig_small_lo_scaled": floor_scaled(sig_s_lo),
                    "sig_small_hi_scaled": ceil_scaled(sig_small_hi),
                    "sig_large_lo_scaled": floor_scaled(sig_t_lo),
                    "sig_small_lo_dec": fmt_floor_dec(sig_s_lo, 6),
                    "sig_small_hi_dec": fmt_ceil_dec(sig_small_hi, 6),
                    "sig_large_lo_dec": fmt_floor_dec(sig_t_lo, 6),
                })
    return rows


def best_h_tgb(d: int, N: int, bs_fr: Fraction, bt_fr: Fraction) -> Fraction:
    bs, bt = float(bs_fr), float(bt_fr)
    n_s = (d - 1) * (d - 2) // 2
    # Asymptotic h* ~ (2 bt + 2(d-2) bs) / N
    h_est = max(0.2, (2.0 * bt + 2.0 * (d - 2) * bs) / N)
    lo = max(0.05, 0.2 * h_est)
    hi = max(1.0, 1.8 * h_est + 1.0)
    mp.dps = 25

    def quick_val(hv: float) -> float:
        x = mp.mpf(hv)
        if N == 2:
            i1 = mp.besseli(1, 2 * x)
            i2 = mp.besseli(2, 2 * x)
            c0 = i1 / x
            u = i2 / i1
        else:
            qm = max(20, int(2.5 * hv) + 15)
            bc = {k0: mp.besseli(k0, x) for k0 in range(qm + N + 3)}
            def gI(idx: int) -> mp.mpf:
                return bc[abs(idx)]
            def gIp(idx: int) -> mp.mpf:
                return (gI(idx - 1) + gI(idx + 1)) / 2
            zs = mp.mpf(0)
            dzs = mp.mpf(0)
            for q in range(qm + 1):
                M = mp.matrix([[gI(l - j + q) for l in range(N)] for j in range(N)])
                dv = mp.det(M)
                ddv = mp.mpf(0)
                for r in range(N):
                    Mr = mp.matrix([[gIp(l - j + q) if j == r else M[j, l] for l in range(N)] for j in range(N)])
                    ddv += mp.det(Mr)
                mult = 1 if q == 0 else 2
                zs += mult * dv
                dzs += mult * ddv
            c0 = zs
            u = dzs / (N * zs)
        lam = N * x * u - mp.log(c0)
        return float((d - 1) * bt * (u ** 2) + n_s * bs * (u ** 4) - (d - 1) * lam)

    best_h = Fraction(max(1, int(round(h_est * 100))), 100)
    best_v = -1e100
    for s in range(25):
        cf = lo + (hi - lo) * s / 24.0
        c = Fraction(max(1, int(round(cf * 100))), 100)
        v = quick_val(float(c))
        if v > best_v:
            best_v = v
            best_h = c
    center = int(round(float(best_h) * 100))
    span = max(2, int(round((hi - lo) * 100 / 24.0)))
    for dh in range(-span, span + 1, max(1, span // 5)):
        c = Fraction(max(1, center + dh), 100)
        v = quick_val(float(c))
        if v > best_v:
            best_v = v
            best_h = c
    mp.dps = 140
    iv.dps = 140
    return best_h


def certify_table2() -> list[dict]:
    """
    Table 2: 8 all-coupling anisotropic free-energy enclosures (per site) across
    3D & 4D SU(2), SU(3), SU(4), including deep Hamiltonian Kogut-Susskind anisotropy
    xi = sqrt(beta_t / beta_s) up to 30 showing O(1/xi) relative enclosure width!
    """
    specs = [
        # (d, N, beta_s, beta_t, w_holder)
        (3, 2, Fraction(1, 1), Fraction(4, 1), Fraction(75, 100)),
        (3, 2, Fraction(1, 10), Fraction(10, 1), Fraction(97, 100)),
        (4, 2, Fraction(1, 1), Fraction(4, 1), Fraction(68, 100)),
        (4, 2, Fraction(1, 4), Fraction(16, 1), Fraction(94, 100)),
        (4, 2, Fraction(1, 30), Fraction(30, 1), Fraction(99, 100)),
        (4, 3, Fraction(1, 2), Fraction(8, 1), Fraction(85, 100)),
        (4, 3, Fraction(1, 10), Fraction(20, 1), Fraction(98, 100)),
        (4, 4, Fraction(1, 2), Fraction(12, 1), Fraction(90, 100)),
    ]
    rows = []
    for d, N, bs_fr, bt_fr, w_fr in specs:
        bs = iv_frac(bs_fr)
        bt = iv_frac(bt_fr)
        w = iv_frac(w_fr)
        h_fr = best_h_tgb(d, N, bs_fr, bt_fr)
        h_iv = iv_frac(h_fr)

        f_tp = f_aniso_tP_iv(d, N, bt)
        f_tgb = f_aniso_tGB_iv(d, N, bs, bt, h_iv)
        if mp.mpf(f_tgb.a) >= mp.mpf(f_tp.a):
            lb_method = "tGB"
            f_lo = f_tgb
            w_lb_str = f"{float(h_fr):.2f}"
        else:
            lb_method = "tP"
            f_lo = f_tp
            w_lb_str = "---"

        f_hold = f_aniso_holder_iv(d, N, bs, bt, w)
        f_ks = f_aniso_ks_hi_iv(d, N, bs, bt)
        if mp.mpf(f_hold.b) <= mp.mpf(f_ks.b):
            ub_method = "Hold"
            f_hi = f_hold
            w_ub_str = f"{float(w_fr):.2f}"
        else:
            ub_method = "KS"
            f_hi = f_ks
            w_ub_str = "---"

        n_s = (d - 1) * (d - 2) // 2
        e_cl_fr = Fraction(d - 1, 1) * bt_fr + Fraction(n_s, 1) * bs_fr
        e_cl = iv_frac(e_cl_fr)
        gap = f_hi - f_lo
        assert mp.mpf(f_lo.a) < mp.mpf(f_hi.b) < mp.mpf(e_cl.a)

        rows.append({
            "d": d,
            "N": N,
            "beta_s": str(bs_fr),
            "beta_t": str(bt_fr),
            "bs_num": bs_fr.numerator,
            "bs_den": bs_fr.denominator,
            "bt_num": bt_fr.numerator,
            "bt_den": bt_fr.denominator,
            "lb_method": lb_method,
            "ub_method": ub_method,
            "h_witness": w_lb_str,
            "w_witness": w_ub_str,
            "f_lo_scaled": floor_scaled(f_lo),
            "f_hi_scaled": ceil_scaled(f_hi),
            "e_cl_scaled": floor_scaled(e_cl),
            "gap_hi_scaled": ceil_scaled(gap),
            "f_lo_dec": fmt_floor_dec(f_lo, 6),
            "f_hi_dec": fmt_ceil_dec(f_hi, 6),
            "e_cl_dec": fmt_floor_dec(e_cl, 6),
            "gap_hi_dec": fmt_ceil_dec(gap, 6),
        })
    return rows


def certify_table3() -> dict:
    """
    Table 3:
      Part A (4 rows): Directional anisotropic Bakry-Emery Ricci curvature
        kappa_t = N/2 - 8(d-1) beta_t / N,
        kappa_s = N/2 - (8 beta_t + 8(d-2) beta_s) / N,
        kappa_aniso = min(kappa_t, kappa_s) > 0, Var_ub = 4 / (N * kappa_aniso).
      Part B (4 rows): All-coupling weak-coupling temporal string-tension upper bounds
        sigma_t_hi = -ln P_t_lo across 4D SU(2), SU(3), SU(4) at anisotropic beta_t >> beta_s.
    """
    be_specs = [
        (3, 2, Fraction(1, 32), Fraction(1, 16)),
        (4, 4, Fraction(1, 8), Fraction(1, 4)),
        (4, 10, Fraction(1, 2), Fraction(3, 2)),
        (4, 10, Fraction(2, 1), Fraction(1, 2)),
    ]
    be_rows = []
    for d, N, bs_fr, bt_fr in be_specs:
        kt = Fraction(N, 2) - Fraction(8 * (d - 1), N) * bt_fr
        ks = Fraction(N, 2) - Fraction(8, N) * bt_fr - Fraction(8 * (d - 2), N) * bs_fr
        k_aniso = min(kt, ks)
        assert k_aniso > 0
        var_ub = Fraction(4, N) / k_aniso
        be_rows.append({
            "d": d,
            "N": N,
            "beta_s": str(bs_fr),
            "beta_t": str(bt_fr),
            "bs_num": bs_fr.numerator,
            "bs_den": bs_fr.denominator,
            "bt_num": bt_fr.numerator,
            "bt_den": bt_fr.denominator,
            "kt_lo_scaled": floor_scaled(iv_frac(kt)),
            "ks_lo_scaled": floor_scaled(iv_frac(ks)),
            "k_aniso_lo_scaled": floor_scaled(iv_frac(k_aniso)),
            "var_ub_hi_scaled": ceil_scaled(iv_frac(var_ub)),
            "k_aniso_lo_dec": fmt_floor_dec(iv_frac(k_aniso), 6),
            "var_ub_hi_dec": fmt_ceil_dec(iv_frac(var_ub), 6),
        })

    # Part B: Temporal plaquette-to-tension upper bounds sigma_t <= -ln P_t_lo
    # using convexity in beta_t at fixed beta_s:
    # P_t_lo >= sup_{bt0 in [0, bt)} (f_lo(bs, bt) - f_hi(bs, bt0)) / ((d-1)*(bt - bt0))
    pt_specs = [
        # (d, N, beta_s, beta_t, beta_t0)
        (4, 2, Fraction(1, 4), Fraction(16, 1), Fraction(4, 1)),
        (4, 2, Fraction(1, 30), Fraction(30, 1), Fraction(6, 1)),
        (4, 3, Fraction(1, 10), Fraction(20, 1), Fraction(4, 1)),
        (4, 4, Fraction(1, 2), Fraction(12, 1), Fraction(2, 1)),
    ]
    pt_rows = []
    for d, N, bs_fr, bt_fr, bt0_fr in pt_specs:
        bs = iv_frac(bs_fr)
        bt = iv_frac(bt_fr)
        bt0 = iv_frac(bt0_fr)
        h_fr = best_h_tgb(d, N, bs_fr, bt_fr)
        f_lo = f_aniso_tGB_iv(d, N, bs, bt, iv_frac(h_fr))
        f_tp = f_aniso_tP_iv(d, N, bt)
        if mp.mpf(f_tp.a) > mp.mpf(f_lo.a):
            f_lo = f_tp
        f_hi_0 = f_aniso_ks_hi_iv(d, N, bs, bt0)
        p_t_lo = (f_lo - f_hi_0) / (iv.mpf(d - 1) * (bt - bt0))
        assert mp.mpf(p_t_lo.a) > 0 and mp.mpf(p_t_lo.b) < 1
        sig_t_hi = -iv.log(p_t_lo)
        pt_rows.append({
            "d": d,
            "N": N,
            "beta_s": str(bs_fr),
            "beta_t": str(bt_fr),
            "beta_t0": str(bt0_fr),
            "p_t_lo_scaled": floor_scaled(p_t_lo),
            "sig_t_hi_scaled": ceil_scaled(sig_t_hi),
            "p_t_lo_dec": fmt_floor_dec(p_t_lo, 6),
            "sig_t_hi_dec": fmt_ceil_dec(sig_t_hi, 6),
        })

    return {"bakry_emery": be_rows, "temporal_tension_ub": pt_rows}


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    t1 = certify_table1()
    t2 = certify_table2()
    t3 = certify_table3()
    payload = {
        "scale": SCALE,
        "precision_dps": 140,
        "table1_strict_hierarchy": t1,
        "table2_anisotropic_enclosures": t2,
        "table3_bakry_and_tension_ub": t3,
    }
    out_path = root / "certificates" / "anisotropic_ym_certs.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== TABLE 1: Strict Two-Sided Anisotropic String-Tension Hierarchy (8 rows) ===")
    for r in t1:
        print(
            f"[{r['mode']}] d={r['d']} bs={r['beta_s']:>8} bt={r['beta_t']:>8} "
            f"(rs={r['rho_s']}, rt={r['rho_t']})  "
            f"0 < {r['sig_small_lo_dec']} <= {r['sig_small_hi_dec']} < {r['sig_large_lo_dec']}"
        )
    print("\n=== TABLE 2: All-Coupling Anisotropic Free-Energy Enclosures (8 rows) ===")
    for r in t2:
        print(
            f"d={r['d']} SU({r['N']}) bs={r['beta_s']:>4} bt={r['beta_t']:>2} "
            f"[{r['lb_method']:3s} h={r['h_witness']:>5} | {r['ub_method']:4s} w={r['w_witness']:>4}] "
            f"f_lo={r['f_lo_dec']}  f_hi={r['f_hi_dec']}  E_cl={r['e_cl_dec']}  gap={r['gap_hi_dec']}"
        )
    print("\n=== TABLE 3A: Directional Anisotropic Bakry-Emery Curvature (4 rows) ===")
    for r in t3["bakry_emery"]:
        print(f"d={r['d']} SU({r['N']:2d}) bs={r['beta_s']:>4} bt={r['beta_t']:>4}  k_aniso={r['k_aniso_lo_dec']}  Var_ub={r['var_ub_hi_dec']}")
    print("\n=== TABLE 3B: Anisotropic Temporal Tension Upper Bounds (4 rows) ===")
    for r in t3["temporal_tension_ub"]:
        print(f"d={r['d']} SU({r['N']}) bs={r['beta_s']:>4} bt={r['beta_t']:>2} (bt0={r['beta_t0']})  P_t_lo={r['p_t_lo_dec']}  sig_t_hi={r['sig_t_hi_dec']}")
    print(f"\nALL_24_YM21_CERTS_PASSED -> {out_path}")


if __name__ == "__main__":
    main()
