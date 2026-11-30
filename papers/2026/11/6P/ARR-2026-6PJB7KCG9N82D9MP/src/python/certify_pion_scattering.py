"""
Exact 140-digit interval arithmetic certification for YM-80:
Exact Non-Perturbative Bounds for Lattice QCD I = 2 Two-Pion Four-Point Correlators:
All-Coupling Direct-Crossed Wick Positivity, Exact 1D SU(N) N_f = 2 Repulsive
Scattering Solutions, and Exponentially Distance-Decaying 4D Bakry-Emery Concentration.

Paper ID: ARR-2026-6PJB7KCG9N82D9MP

ZERO black-box special functions, ZERO numerical quadrature.
All elementary transcendental functions (arcsinh, sinh, cosh, exp) use true 140-digit
mpmath.iv interval arithmetic (BOTH mp.mp.dps = 140 AND mp.iv.dps = 140).
All outward-rounded decimal strings use exact integer divmod arithmetic.
"""

import json
import os
from collections import defaultdict
from fractions import Fraction
import mpmath as mp

# CRITICAL: Set BOTH mp.mp.dps and mp.iv.dps to 140!
mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12


def iv_lo(x):
    return mp.mpf(x.a)


def iv_hi(x):
    return mp.mpf(x.b)


def iv_to_int_bounds(x, scale=SCALE):
    s = mp.iv.mpf(scale)
    xs = x * s
    lo = int(mp.floor(iv_lo(xs)))
    hi = int(mp.ceil(iv_hi(xs)))
    assert lo <= hi, f"Interval inversion: {lo} > {hi}"
    return lo, hi


def fmt6_lo(x12):
    assert x12 >= 0
    lo6 = x12 // 10**6
    q, rem = divmod(lo6, 10**6)
    return f"{q}.{rem:06d}"


def fmt6_hi(x12):
    assert x12 >= 0
    hi6 = (x12 + 10**6 - 1) // 10**6
    q, rem = divmod(hi6, 10**6)
    return f"{q}.{rem:06d}"


def fmt_sci_hi(x_iv, sig=4):
    val = iv_hi(x_iv)
    assert val > 0
    e = int(mp.floor(mp.log10(val)))
    scaled = val * mp.power(10, sig - 1 - e)
    m_int = int(mp.ceil(scaled))
    if m_int >= 10**sig:
        m_int //= 10
        e += 1
    q, rem = divmod(m_int, 10**(sig - 1))
    return f"{q}.{rem:0{sig-1}d}e{e:+03d}"


def fmt_sci_lo(x_iv, sig=4):
    val = iv_lo(x_iv)
    assert val > 0
    e = int(mp.floor(mp.log10(val)))
    scaled = val * mp.power(10, sig - 1 - e)
    m_int = int(mp.floor(scaled))
    if m_int < 10**(sig - 1):
        m_int *= 10
        e -= 1
    q, rem = divmod(m_int, 10**(sig - 1))
    return f"{q}.{rem:0{sig-1}d}e{e:+03d}"


def iv_emu(m_iv):
    """Exact algebraic interval e^{mu} = m + sqrt(m^2 + 1) (zero transcendental calls!)."""
    return m_iv + mp.iv.sqrt(m_iv * m_iv + mp.iv.mpf(1))


def iv_cosh_kmu(emu, k):
    ek = emu ** k
    return (ek + mp.iv.mpf(1) / ek) / mp.iv.mpf(2)


def iv_sinh_kmu(emu, k):
    ek = emu ** k
    return (ek - mp.iv.mpf(1) / ek) / mp.iv.mpf(2)


def iv_phi_combes_thomas(d_int, m_iv):
    """
    Exact Combes-Thomas optimal envelope Phi(d, m) = inf_{0 <= alpha < mu} e^{-alpha d} / (m - sinh alpha).
    For d == 0: Phi(0, m) = 1 / m.
    For d * m <= 1: optimal alpha_* = 0, so Phi(d, m) = 1 / m.
    For d * m > 1: maximizing concave f(alpha) = alpha*d + log(m - sinh alpha) gives
    (d + 1) z^2 - 2 d m z - (d - 1) = 0 with z = e^{alpha_*} > 1:
    z_* = (d m + sqrt(d^2 (m^2 + 1) - 1)) / (d + 1).
    Any valid alpha in [0, mu) yields a rigorous upper bound; evaluating at z_* gives the exact minimum.
    """
    if d_int == 0:
        return mp.iv.mpf(1) / m_iv
    d = mp.iv.mpf(d_int)
    if iv_hi(d * m_iv) <= mp.mpf(1):
        return mp.iv.mpf(1) / m_iv
    disc = d * d * (m_iv * m_iv + mp.iv.mpf(1)) - mp.iv.mpf(1)
    z = (d * m_iv + mp.iv.sqrt(disc)) / (d + mp.iv.mpf(1))
    sinh_a = (z - mp.iv.mpf(1) / z) / mp.iv.mpf(2)
    denom = m_iv - sinh_a
    assert iv_lo(denom) > 0
    return (z ** (-d_int)) / denom


def precompute_su3_crossed_harmonics():
    """
    Exact rational coefficients of the finite k = 0..7 Fourier expansion of the
    SU(3) N_f = 2 crossed-diagram Weyl integral:
    (1/2) * [z1^{+/-k} z2^0] (|Delta|^2 * (p - s cos theta_1)^2 * (c + cos theta_2)^2 * (c + cos theta_3)^2).
    """
    def add_c(d1, d2, scale=Fraction(1)):
        out = defaultdict(Fraction, d1)
        for k, v in d2.items():
            out[k] += v * scale
        return {k: v for k, v in out.items() if v != 0}

    def mul_c(d1, d2):
        out = defaultdict(Fraction)
        for (c1, p1, s1), v1 in d1.items():
            for (c2, p2, s2), v2 in d2.items():
                out[(c1 + c2, p1 + p2, s1 + s2)] += v1 * v2
        return {k: v for k, v in out.items() if v != 0}

    def mul_L(P, Q):
        R = defaultdict(dict)
        for (a1, b1), d1 in P.items():
            for (a2, b2), d2 in Q.items():
                key = (a1 + a2, b1 + b2)
                R[key] = add_c(R[key], mul_c(d1, d2))
        return {k: v for k, v in R.items() if v}

    def pair_v(u, v):
        d = (u[0] - v[0], u[1] - v[1])
        return {
            (0, 0): {(0, 0, 0): Fraction(2)},
            d: {(0, 0, 0): Fraction(-1)},
            (-d[0], -d[1]): {(0, 0, 0): Fraction(-1)},
        }

    z1, z2, z3 = (1, 0), (0, 1), (-1, -1)
    V = mul_L(mul_L(pair_v(z1, z2), pair_v(z1, z3)), pair_v(z2, z3))

    def c_plus_cos(z):
        return {
            (0, 0): {(1, 0, 0): Fraction(1)},
            z: {(0, 0, 0): Fraction(1, 2)},
            (-z[0], -z[1]): {(0, 0, 0): Fraction(1, 2)},
        }

    def num_z(z):
        return {
            (0, 0): {(0, 1, 0): Fraction(1)},
            z: {(0, 0, 1): Fraction(-1, 2)},
            (-z[0], -z[1]): {(0, 0, 1): Fraction(-1, 2)},
        }

    F2 = mul_L(c_plus_cos(z2), c_plus_cos(z2))
    F3 = mul_L(c_plus_cos(z3), c_plus_cos(z3))
    P_cr = mul_L(mul_L(V, mul_L(num_z(z1), num_z(z1))), mul_L(F2, F3))

    harmonics = []
    for k in range(8):
        d = P_cr.get((k, 0), {})
        if k > 0:
            d = add_c(d, P_cr.get((-k, 0), {}))
        harmonics.append({key: val / 2 for key, val in d.items()})
    return harmonics


SU3_CR_HARMONICS = precompute_su3_crossed_harmonics()


def eval_poly_cps(poly, c_iv, p_iv, s_iv):
    acc = mp.iv.mpf(0)
    for (dc, dp, ds), fr in poly.items():
        coeff = mp.iv.mpf(fr.numerator) / mp.iv.mpf(fr.denominator)
        acc += coeff * (c_iv ** dc) * (p_iv ** dp) * (s_iv ** ds)
    return acc


def exact_1d_su3_nf2(m_frac, Nt, t):
    """
    Exact finite closed-form 1D SU(3) N_f = 2 two-pion I = 2 and crossed correlators:
      Z(c) = c^6 - (1/2) c^4 + c^3 + (3/16) c^2 - (3/8) c + 1/8
      <C_{pi pi}^{I=2}(t)> = [(6 c^2 + 3) p^2 + (4 c + 1) p s + (-c^2 + 3 c - 1/4) s^2] / (cosh^4 mu * Z(c))
      <C_cross(t)> = [sum_{k=0}^7 H_k(c, p, s) * f_k(c, sh, q)] / (cosh^4 mu * Z(c))
    where f_k = (-1)^k (c + k sh) q^k / sh^3.
    """
    m_iv = mp.iv.mpf(m_frac.numerator) / mp.iv.mpf(m_frac.denominator)
    emu = iv_emu(m_iv)
    ch = iv_cosh_kmu(emu, 1)
    c = iv_cosh_kmu(emu, Nt)
    sh = iv_sinh_kmu(emu, Nt)
    q = mp.iv.mpf(1) / (emu ** Nt)

    if t % 2 == 0:
        At = iv_sinh_kmu(emu, Nt - t)
        Bt = iv_sinh_kmu(emu, t)
        sgn = mp.iv.mpf(1)
    else:
        At = iv_cosh_kmu(emu, Nt - t)
        Bt = iv_cosh_kmu(emu, t)
        sgn = mp.iv.mpf(-1)
    p = At * At + Bt * Bt
    s = sgn * mp.iv.mpf(2) * At * Bt

    Z = (
        (c ** 6)
        - (mp.iv.mpf(1) / mp.iv.mpf(2)) * (c ** 4)
        + (c ** 3)
        + (mp.iv.mpf(3) / mp.iv.mpf(16)) * (c ** 2)
        - (mp.iv.mpf(3) / mp.iv.mpf(8)) * c
        + (mp.iv.mpf(1) / mp.iv.mpf(8))
    )
    num_i2 = (
        (mp.iv.mpf(6) * c * c + mp.iv.mpf(3)) * p * p
        + (mp.iv.mpf(4) * c + mp.iv.mpf(1)) * p * s
        + (-c * c + mp.iv.mpf(3) * c - mp.iv.mpf(1) / mp.iv.mpf(4)) * s * s
    )
    ch4Z = (ch ** 4) * Z
    c_i2 = num_i2 / ch4Z

    num_cr = mp.iv.mpf(0)
    sh3 = sh ** 3
    for k, poly in enumerate(SU3_CR_HARMONICS):
        hk = eval_poly_cps(poly, c, p, s)
        fk = (mp.iv.mpf((-1) ** k) * (c + mp.iv.mpf(k) * sh) * (q ** k)) / sh3
        num_cr += hk * fk
    c_cr = num_cr / ch4Z
    c_dir = c_i2 + c_cr
    ratio = c_i2 / c_dir
    return c_i2, c_cr, c_dir, ratio


def exact_1d_su2_nf2(m_frac, Nt, t):
    """
    Exact 1D SU(2) N_f = 2 pseudoreality closed form:
      Z(c) = c^4 + (3/2) c^2 + 1/8
      <C_{pi pi}^{I=2}(t)> = <C_cross(t)> = (1/2)<D(t)> = [2 (p^2 + (1/4) s^2)] / (cosh^4 mu * Z(c)).
    """
    m_iv = mp.iv.mpf(m_frac.numerator) / mp.iv.mpf(m_frac.denominator)
    emu = iv_emu(m_iv)
    ch = iv_cosh_kmu(emu, 1)
    c = iv_cosh_kmu(emu, Nt)
    if t % 2 == 0:
        At = iv_sinh_kmu(emu, Nt - t)
        Bt = iv_sinh_kmu(emu, t)
        sgn = mp.iv.mpf(1)
    else:
        At = iv_cosh_kmu(emu, Nt - t)
        Bt = iv_cosh_kmu(emu, t)
        sgn = mp.iv.mpf(-1)
    p = At * At + Bt * Bt
    s = sgn * mp.iv.mpf(2) * At * Bt
    Z = (c ** 4) + (mp.iv.mpf(3) / mp.iv.mpf(2)) * (c ** 2) + (mp.iv.mpf(1) / mp.iv.mpf(8))
    c_i2 = (mp.iv.mpf(2) * (p * p + (mp.iv.mpf(1) / mp.iv.mpf(4)) * s * s)) / ((ch ** 4) * Z)
    return c_i2, c_i2, mp.iv.mpf(2) * c_i2, mp.iv.mpf(1) / mp.iv.mpf(2)


def build_certifications():
    # TABLE 1: Exact 1D SU(3) N_f = 2 two-pion I = 2 scattering benchmarks (10 rows)
    # Shows 0 < R_{I=2} < 2/3 strictly, chiral odd-t approach to 92/151, and large-Nt approach to 2/3!
    t1_specs = [
        (Fraction(1, 5), 4, 1),
        (Fraction(1, 5), 4, 2),
        (Fraction(1, 2), 4, 1),
        (Fraction(1, 2), 4, 2),
        (Fraction(1, 1), 4, 1),
        (Fraction(1, 1), 4, 2),
        (Fraction(1, 2), 6, 1),
        (Fraction(1, 2), 6, 2),
        (Fraction(1, 2), 6, 3),
        (Fraction(1, 1), 6, 3),
    ]
    two_thirds = mp.iv.mpf(2) / mp.iv.mpf(3)
    table1 = []
    for m_f, Nt, t in t1_specs:
        d = min(t, Nt - t)
        m_iv = mp.iv.mpf(m_f.numerator) / mp.iv.mpf(m_f.denominator)
        phi = iv_phi_combes_thomas(d, m_iv)
        # Theorem 1(3) ceiling for same-site SU(3): N(N-1) Phi(d, m)^4 = 6 Phi(d, m)^4
        ct_ceil = mp.iv.mpf(6) * (phi ** 4)
        ci2, ccr, cdir, rat = exact_1d_su3_nf2(m_f, Nt, t)

        assert iv_lo(ci2) > 0 and iv_lo(ccr) > 0
        assert iv_hi(rat) < iv_lo(two_thirds), "R_{I=2} must be strictly < 2/3!"
        assert iv_hi(ci2) <= iv_lo(ct_ceil), "Combes-Thomas ceiling violated!"

        i2_lo, i2_hi = iv_to_int_bounds(ci2)
        cr_lo, cr_hi = iv_to_int_bounds(ccr)
        dr_lo, dr_hi = iv_to_int_bounds(cdir)
        rt_lo, rt_hi = iv_to_int_bounds(rat)
        ct_lo, ct_hi = iv_to_int_bounds(ct_ceil)

        table1.append({
            "m_num": m_f.numerator, "m_den": m_f.denominator,
            "m_str": f"{m_f.numerator}/{m_f.denominator}" if m_f.denominator > 1 else str(m_f.numerator),
            "Nt": Nt, "t": t, "d": d,
            "ci2_lo": i2_lo, "ci2_hi": i2_hi,
            "ccr_lo": cr_lo, "ccr_hi": cr_hi,
            "cdir_lo": dr_lo, "cdir_hi": dr_hi,
            "rat_lo": rt_lo, "rat_hi": rt_hi,
            "ct_lo": ct_lo, "ct_hi": ct_hi,
            "ci2_lo_str": fmt6_lo(i2_lo), "ci2_hi_str": fmt6_hi(i2_hi),
            "ccr_lo_str": fmt6_lo(cr_lo), "ccr_hi_str": fmt6_hi(cr_hi),
            "rat_lo_str": fmt6_lo(rt_lo), "rat_hi_str": fmt6_hi(rt_hi),
            "ct_hi_sci": fmt_sci_hi(ct_ceil),
        })

    # TABLE 2: Exact SU(2) vs SU(3) N_f = 2 chiral odd-t & heavy-mass comparison (6 rows)
    t2_specs = [
        (2, Fraction(1, 10), 4, 1),
        (2, Fraction(1, 2),  4, 1),
        (2, Fraction(1, 1),  6, 3),
        (3, Fraction(1, 10), 4, 1),
        (3, Fraction(1, 2),  8, 1),
        (3, Fraction(2, 1),  6, 3),
    ]
    table2 = []
    for N, m_f, Nt, t in t2_specs:
        if N == 2:
            ci2, ccr, cdir, rat = exact_1d_su2_nf2(m_f, Nt, t)
        else:
            ci2, ccr, cdir, rat = exact_1d_su3_nf2(m_f, Nt, t)
        i2_lo, i2_hi = iv_to_int_bounds(ci2)
        cr_lo, cr_hi = iv_to_int_bounds(ccr)
        rt_lo, rt_hi = iv_to_int_bounds(rat)
        table2.append({
            "N": N, "m_num": m_f.numerator, "m_den": m_f.denominator,
            "m_str": f"{m_f.numerator}/{m_f.denominator}" if m_f.denominator > 1 else str(m_f.numerator),
            "Nt": Nt, "t": t,
            "ci2_lo": i2_lo, "ci2_hi": i2_hi,
            "ccr_lo": cr_lo, "ccr_hi": cr_hi,
            "rat_lo": rt_lo, "rat_hi": rt_hi,
            "ci2_lo_str": fmt6_lo(i2_lo), "ci2_hi_str": fmt6_hi(i2_hi),
            "ccr_lo_str": fmt6_lo(cr_lo), "ccr_hi_str": fmt6_hi(cr_hi),
            "rat_lo_str": fmt6_lo(rt_lo), "rat_hi_str": fmt6_hi(rt_hi),
        })

    # TABLE 3: 4D Bakry-Emery exponentially distance-decaying concentration for C_{pi pi}^{I=2}(t) (8 rows)
    # ||grad_HS C_bar_{pi pi}^{I=2}(t)||_HS^2 <= 8 N (N-1)^2 Phi(d, m)^6 / (V m^4)
    # V * Var(C_bar_{pi pi}^{I=2}(t)) <= 8 N (N-1)^2 Phi(d, m)^6 / (kappa_QCD m^4)
    # Gain(d, m) := (Phi(0, m) / Phi(d, m))^6 = (1 / (m Phi(d, m)))^6
    # Herbst rate per volume: c_{I=2}(d) := kappa_QCD m^4 / (16 N (N-1)^2 Phi(d, m)^6)
    t3_specs = [
        # (N, Nf, gamma_frac, m_frac, d)
        (3, 0, Fraction(1, 100), Fraction(3, 1), 0),
        (3, 0, Fraction(1, 100), Fraction(3, 1), 2),
        (3, 0, Fraction(1, 100), Fraction(3, 1), 4),
        (3, 2, Fraction(1, 100), Fraction(3, 1), 2),
        (3, 2, Fraction(1, 100), Fraction(3, 1), 4),
        (3, 2, Fraction(1, 100), Fraction(4, 1), 4),
        (4, 2, Fraction(1, 100), Fraction(3, 1), 4),
        (2, 2, Fraction(1, 100), Fraction(3, 1), 4),
    ]
    table3 = []
    for N, Nf, g_f, m_f, d in t3_specs:
        if Nf == 0:
            kap_f = Fraction(N, 1) * (Fraction(1, 2) - 24 * g_f)
        else:
            kap_f = Fraction(N, 1) * (Fraction(1, 2) - 24 * g_f) - Fraction(Nf, 1) * (m_f + 1) / (2 * m_f * m_f)
        assert kap_f > 0
        kap_iv = mp.iv.mpf(kap_f.numerator) / mp.iv.mpf(kap_f.denominator)
        m_iv = mp.iv.mpf(m_f.numerator) / mp.iv.mpf(m_f.denominator)
        phi = iv_phi_combes_thomas(d, m_iv)
        phi6 = phi ** 6
        pref = mp.iv.mpf(8 * N * (N - 1) * (N - 1))
        v_var_ceil = pref * phi6 / (kap_iv * (m_iv ** 4))
        c_herbst = kap_iv * (m_iv ** 4) / (mp.iv.mpf(2) * pref * phi6)
        gain = (mp.iv.mpf(1) / (m_iv * phi)) ** 6

        k_lo = (kap_f.numerator * SCALE) // kap_f.denominator
        k_hi = (kap_f.numerator * SCALE + kap_f.denominator - 1) // kap_f.denominator
        phi_lo, phi_hi = iv_to_int_bounds(phi)
        # Store scaled integer bounds for gain (exact integer floor/ceil at scale 1) for Lean 4!
        gain_floor = int(mp.floor(iv_lo(gain)))
        gain_ceil = int(mp.ceil(iv_hi(gain)))
        assert gain_floor <= gain_ceil
        # Store V*Var * 10^24 (since at d=4, V*Var ~ 10^{-14}!)
        S24 = 10**24
        vv_lo, vv_hi = iv_to_int_bounds(v_var_ceil, scale=S24)
        ch_lo, ch_hi = iv_to_int_bounds(c_herbst, scale=10**6)

        table3.append({
            "N": N, "Nf": Nf,
            "gamma_num": g_f.numerator, "gamma_den": g_f.denominator,
            "m_num": m_f.numerator, "m_den": m_f.denominator,
            "d": d,
            "kappa_num": kap_f.numerator, "kappa_den": kap_f.denominator,
            "kappa_lo": k_lo, "kappa_hi": k_hi,
            "phi_lo": phi_lo, "phi_hi": phi_hi,
            "vv24_lo": vv_lo, "vv24_hi": vv_hi,
            "ch6_lo": ch_lo, "ch6_hi": ch_hi,
            "gain_floor": gain_floor, "gain_ceil": gain_ceil,
            "kappa_str": fmt6_lo(k_lo),
            "phi_hi_sci": fmt_sci_hi(phi),
            "v_var_sci": fmt_sci_hi(v_var_ceil),
            "c_herbst_sci": fmt_sci_lo(c_herbst),
            "gain_sci": fmt_sci_lo(gain),
        })

    return {
        "paper_id": "ARR-2026-6PJB7KCG9N82D9MP",
        "scale": SCALE,
        "dps": 140,
        "exact_chiral": {
            "su3_Z": "23/16",
            "su3_C_I2": "16",
            "su3_C_cross": "236/23",
            "su3_D": "604/23",
            "su3_R_I2": "92/151",
            "su2_Z": "21/8",
            "su2_C_I2": "80/21",
            "su2_R_I2": "1/2",
        },
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    os.makedirs(out_dir, exist_ok=True)
    res = build_certifications()
    out_path = os.path.join(out_dir, "certs_pion_scattering.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    print(f"Wrote {out_path}")
    print("\n--- TABLE 1 (1D SU(3) Nf=2 Two-Pion Scattering) ---")
    for r in res["table1"]:
        print(f"m={r['m_str']:3s} Nt={r['Nt']} t={r['t']} | C_I2=[{r['ci2_lo_str']},{r['ci2_hi_str']}] | C_cr=[{r['ccr_lo_str']},{r['ccr_hi_str']}] | R_I2=[{r['rat_lo_str']},{r['rat_hi_str']}] | CT<={r['ct_hi_sci']}")
    print("\n--- TABLE 2 (SU(2) Pseudoreality vs SU(3) Repulsion) ---")
    for r in res["table2"]:
        print(f"N={r['N']} m={r['m_str']:4s} Nt={r['Nt']} t={r['t']} | C_I2=[{r['ci2_lo_str']},{r['ci2_hi_str']}] | C_cr=[{r['ccr_lo_str']},{r['ccr_hi_str']}] | R_I2=[{r['rat_lo_str']},{r['rat_hi_str']}]")
    print("\n--- TABLE 3 (4D Distance-Decaying Bakry-Emery Concentration) ---")
    for r in res["table3"]:
        print(f"N={r['N']} Nf={r['Nf']} m={r['m_num']} d={r['d']} | kap={r['kappa_str']} | Phi<={r['phi_hi_sci']} | V*Var<={r['v_var_sci']} | c_I2>={r['c_herbst_sci']} | Gain>={r['gain_sci']}")
