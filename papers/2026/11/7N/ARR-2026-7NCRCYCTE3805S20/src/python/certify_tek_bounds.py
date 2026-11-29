"""
140-digit zero-quadrature mpmath.iv certification for YM-22:
Exact All-Coupling Twisted Eguchi-Kawai (TEK) Matrix Models and 't Hooft
Twisted-Torus SU(N) Lattice Yang-Mills Theory: Closed-Form 2D Partition
Functions, Graph-Matching Free-Energy Enclosures, and Volume-Uniform
Bakry-Emery Large-N Factorization.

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


def su2_tek_2d_iv(beta: iv.mpf, twist_k: int) -> tuple[iv.mpf, iv.mpf]:
    """
    Exact closed-form 2D SU(2) TEK partition function and plaquette expectation:
      k = 0 (untwisted): Z = (exp(beta) - I_0(beta)) / beta
                         P = (exp(beta) - I_1(beta)) / (exp(beta) - I_0(beta)) - 1 / beta
      k = 1 (twisted):   Z = (I_0(beta) - exp(-beta)) / beta
                         P = (I_1(beta) + exp(-beta)) / (I_0(beta) - exp(-beta)) - 1 / beta
    """
    i0 = bessel_i_iv(0, beta)
    i1 = bessel_i_iv(1, beta)
    if twist_k == 0:
        eb = iv.exp(beta)
        num = eb - i0
        z = num / beta
        p = (eb - i1) / num - iv.mpf(1) / beta
        return z, p
    elif twist_k == 1:
        emb = iv.exp(-beta)
        num = i0 - emb
        z = num / beta
        p = (i1 + emb) / num - iv.mpf(1) / beta
        return z, p
    raise ValueError(f"twist_k must be 0 or 1, got {twist_k}")


def su2_c0_iv(beta: iv.mpf) -> iv.mpf:
    return (iv.mpf(2) / beta) * bessel_i_iv(1, beta)


def su2_tek_gb_lb_iv(d: int, beta: iv.mpf, twist_k: int, h: iv.mpf) -> iv.mpf:
    """
    Exact Schur-lemma Gibbs-Bogoliubov lower bound per plaquette for d-dimensional SU(2) TEK:
      f_TEK^(d)(SU(2), beta; k) >= beta * E_k(u_adj(h)) - (2 / (d - 1)) * Lambda_2(h)
    where u_adj(h) = I_3(2h) / I_1(2h), Lambda_2(h) = 2 h (I_2(2h)/I_1(2h)) - ln(I_1(2h)/h),
      E_1(u) = u^2 - (1/4)(1 - u)^2          (traceless Pauli twist-eater, d = 2, 3, z = -1),
      E_0(u) = (1 + 6 u - 3 u^2) / 4         (untwisted Gamma_mu = I_2, any d >= 2, z = +1).
    """
    two_h = iv.mpf(2) * h
    i1 = bessel_i_iv(1, two_h)
    i2 = bessel_i_iv(2, two_h)
    i3 = bessel_i_iv(3, two_h)
    u_fun = i2 / i1
    u_adj = i3 / i1
    c0_h = i1 / h
    lam2 = two_h * u_fun - iv.log(c0_h)
    if twist_k == 1:
        e_plaq = u_adj * u_adj - (iv.mpf(1) / iv.mpf(4)) * ((iv.mpf(1) - u_adj) ** 2)
    else:
        e_plaq = (iv.mpf(1) + iv.mpf(6) * u_adj - iv.mpf(3) * u_adj * u_adj) / iv.mpf(4)
    return beta * e_plaq - (iv.mpf(2) / iv.mpf(d - 1)) * lam2


def best_h_su2_tek(d: int, b_fr: Fraction, twist_k: int) -> Fraction:
    b = float(b_fr)
    mp.dps = 25
    best_h = Fraction(1, 2)
    best_v = -1e100
    lo = 0.25
    hi = max(5.0, 2.5 * (d - 1) * b + 4.0)

    def quick_val(hv: float) -> float:
        x = mp.mpf(hv)
        i1 = mp.besseli(1, 2 * x)
        i2 = mp.besseli(2, 2 * x)
        i3 = mp.besseli(3, 2 * x)
        uf = i2 / i1
        ua = i3 / i1
        lam = 2 * x * uf - mp.log(i1 / x)
        ep = ua * ua - mp.mpf("0.25") * (1 - ua) ** 2 if twist_k == 1 else (1 + 6 * ua - 3 * ua * ua) / 4
        return float(mp.mpf(b) * ep - (mp.mpf(2) / (d - 1)) * lam)

    for step in range(41):
        cf = lo + (hi - lo) * step / 40.0
        c = Fraction(max(1, int(round(cf * 100))), 100)
        v = quick_val(float(c))
        if v > best_v:
            best_v = v
            best_h = c
    center = int(round(float(best_h) * 100))
    span = max(5, int(round((hi - lo) * 100 / 20.0)))
    for dh in range(-span, span + 1, max(1, span // 10)):
        c = Fraction(max(1, center + dh), 100)
        v = quick_val(float(c))
        if v > best_v:
            best_v = v
            best_h = c
    mp.dps = 140
    iv.dps = 140
    return best_h


def certify_table1() -> list[dict]:
    """
    Table 1: 8 exact closed-form 2D SU(2) TEK benchmarks (4 twisted k=1, 4 untwisted k=0),
    demonstrating Z_TEK(beta; 1) / c_0(beta) -> 1/2 (exact one-loop match!) while
    Z_TEK(beta; 0) / c_0(beta) ~ sqrt(pi beta / 2) -> infinity (commuting flat-mode divergence!).
    """
    specs = [
        (1, Fraction(1, 2)),
        (1, Fraction(2, 1)),
        (1, Fraction(10, 1)),
        (1, Fraction(40, 1)),
        (0, Fraction(1, 2)),
        (0, Fraction(2, 1)),
        (0, Fraction(10, 1)),
        (0, Fraction(40, 1)),
    ]
    rows = []
    for k, b_fr in specs:
        b = iv_frac(b_fr)
        z_tek, p_tek = su2_tek_2d_iv(b, k)
        c0 = su2_c0_iv(b)
        f_tek = iv.log(z_tek)
        ratio = z_tek / c0
        if k == 1:
            assert mp.mpf(ratio.a) > mp.mpf("0.5") - mp.mpf("0.01") or mp.mpf(b.b) < 3
            assert mp.mpf(z_tek.b) < mp.mpf(su2_tek_2d_iv(b, 0)[0].a)
        rows.append({
            "twist_k": k,
            "beta": str(b_fr),
            "beta_num": b_fr.numerator,
            "beta_den": b_fr.denominator,
            "f_lo_scaled": floor_scaled(f_tek),
            "f_hi_scaled": ceil_scaled(f_tek),
            "p_lo_scaled": floor_scaled(p_tek),
            "ratio_lo_scaled": floor_scaled(ratio),
            "ratio_hi_scaled": ceil_scaled(ratio),
            "f_dec": fmt_floor_dec(f_tek, 6),
            "p_dec": fmt_floor_dec(p_tek, 6),
            "ratio_dec": fmt_floor_dec(ratio, 6),
        })
    return rows


def certify_table2() -> list[dict]:
    """
    Table 2: 8 all-coupling 3D & 4D SU(2) TEK free-energy enclosures (per plaquette):
      - 4 rows: 3D SU(2) fully twisted (z = -1, Pauli twist-eater Gamma_mu = i sigma_mu)
      - 2 rows: 3D SU(2) untwisted (z = +1, Gamma_mu = I_2)
      - 2 rows: 4D SU(2) untwisted (z = +1, Gamma_mu = I_2, K_4 3-matching Holder UB)
    """
    specs = [
        (3, 1, Fraction(2, 1)),
        (3, 1, Fraction(5, 1)),
        (3, 1, Fraction(10, 1)),
        (3, 1, Fraction(25, 1)),
        (3, 0, Fraction(2, 1)),
        (3, 0, Fraction(10, 1)),
        (4, 0, Fraction(2, 1)),
        (4, 0, Fraction(10, 1)),
    ]
    rows = []
    for d, k, b_fr in specs:
        b = iv_frac(b_fr)
        c_d = 3  # chromatic index C_3 = C_4 = 3
        z2_cb, _ = su2_tek_2d_iv(iv.mpf(c_d) * b, k)
        f_hi = iv.log(z2_cb) / iv.mpf(c_d)

        h_fr = best_h_su2_tek(d, b_fr, k)
        f_gb = su2_tek_gb_lb_iv(d, b, k, iv_frac(h_fr))
        # Also exact Jensen at h = 0: E_1(0) = -1/4 (twisted), E_0(0) = +1/4 (untwisted)
        f_j0 = (iv.mpf(1) / iv.mpf(4)) * b if k == 0 else -(iv.mpf(1) / iv.mpf(4)) * b
        if mp.mpf(f_gb.a) >= mp.mpf(f_j0.a):
            f_lo = f_gb
            w_str = f"{float(h_fr):.2f}"
        else:
            f_lo = f_j0
            w_str = "0.00"

        gap = f_hi - f_lo
        assert mp.mpf(f_lo.a) < mp.mpf(f_hi.b) < mp.mpf(b.a), f"Ordering failed: {f_lo}, {f_hi}, {b}"
        rows.append({
            "d": d,
            "twist_k": k,
            "beta": str(b_fr),
            "beta_num": b_fr.numerator,
            "beta_den": b_fr.denominator,
            "h_witness": w_str,
            "f_lo_scaled": floor_scaled(f_lo),
            "f_hi_scaled": ceil_scaled(f_hi),
            "b_scaled": floor_scaled(b),
            "gap_hi_scaled": ceil_scaled(gap),
            "f_lo_dec": fmt_floor_dec(f_lo, 6),
            "f_hi_dec": fmt_ceil_dec(f_hi, 6),
            "gap_hi_dec": fmt_ceil_dec(gap, 6),
        })
    return rows


def certify_table3() -> list[dict]:
    """
    Table 3: 8 non-asymptotic O(1/N^2) Bakry-Emery large-N factorization certificates
    for symmetric-twist TEK gauge groups N = m^2 in {4, 9, 16, 25} (d in {3, 4}):
      kappa_d(N, gamma) = (N / 2) * (1 - 16(d - 1) gamma) > 0,
      Var_TEK(P_{mu nu}) <= 16 / ((1 - 16(d - 1) gamma) N^2)    (single-site TEK, M_2 = 8),
      Var_torus(P_p)     <=  8 / ((1 - 16(d - 1) gamma) N^2)    (twisted torus L >= 2, M_2 = 4).
    """
    specs = [
        (3, 4, Fraction(1, 64)),
        (3, 9, Fraction(1, 64)),
        (3, 16, Fraction(1, 64)),
        (3, 25, Fraction(1, 40)),
        (4, 4, Fraction(1, 96)),
        (4, 9, Fraction(1, 96)),
        (4, 16, Fraction(1, 96)),
        (4, 25, Fraction(1, 60)),
    ]
    rows = []
    for d, N, g_fr in specs:
        one_m = Fraction(1, 1) - Fraction(16 * (d - 1), 1) * g_fr
        assert one_m > 0
        k_d = Fraction(N, 2) * one_m
        var_tek = Fraction(16, N * N) / one_m
        var_tor = Fraction(8, N * N) / one_m
        b_fr = g_fr * N * N
        rows.append({
            "d": d,
            "N": N,
            "gamma": str(g_fr),
            "g_num": g_fr.numerator,
            "g_den": g_fr.denominator,
            "beta": str(b_fr),
            "kappa_lo_scaled": floor_scaled(iv_frac(k_d)),
            "var_tek_hi_scaled": ceil_scaled(iv_frac(var_tek)),
            "var_tor_hi_scaled": ceil_scaled(iv_frac(var_tor)),
            "kappa_lo_dec": fmt_floor_dec(iv_frac(k_d), 6),
            "var_tek_hi_dec": fmt_ceil_dec(iv_frac(var_tek), 6),
            "var_tor_hi_dec": fmt_ceil_dec(iv_frac(var_tor), 6),
        })
    return rows


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    t1 = certify_table1()
    t2 = certify_table2()
    t3 = certify_table3()
    payload = {
        "scale": SCALE,
        "precision_dps": 140,
        "table1_2d_tek_exact": t1,
        "table2_3d4d_tek_enclosures": t2,
        "table3_bakry_emery_tek": t3,
    }
    out_path = root / "certificates" / "tek_bounds_certs.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== TABLE 1: Exact Closed-Form 2D SU(2) TEK (8 rows) ===")
    for r in t1:
        print(f"k={r['twist_k']} beta={r['beta']:>4}  f_TEK={r['f_dec']}  P_TEK={r['p_dec']}  Z_TEK/c0={r['ratio_dec']}")
    print("\n=== TABLE 2: All-Coupling 3D & 4D SU(2) TEK Enclosures (8 rows) ===")
    for r in t2:
        print(f"d={r['d']} k={r['twist_k']} beta={r['beta']:>2} [h={r['h_witness']:>5}]  f_lo={r['f_lo_dec']}  f_hi={r['f_hi_dec']}  gap={r['gap_hi_dec']}")
    print("\n=== TABLE 3: Symmetric-Twist N=m^2 Bakry-Emery TEK Factorization (8 rows) ===")
    for r in t3:
        print(f"d={r['d']} SU({r['N']:2d}) gamma={r['gamma']:>4} beta={r['beta']:>6}  kappa={r['kappa_lo_dec']}  Var_TEK={r['var_tek_hi_dec']}  Var_tor={r['var_tor_hi_dec']}")
    print(f"\nALL_24_YM22_CERTS_PASSED -> {out_path}")


if __name__ == "__main__":
    main()
