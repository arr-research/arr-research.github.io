"""True 140-digit mpmath.iv interval certification for YM-77:
Exact Non-Perturbative Bounds for Lattice Yang-Mills Gluon Energy-Momentum Tensor Correlators:
All-Coupling O_h Shear-Bulk Reflection-Positivity Duality, Exact SU(2) Temporal Gauge-Cylinder
Transport-Plateau & Casimir-Ratio Correlators, and 4D Bakry-Emery Concentration Ceilings.

Zero black-box special functions, zero numerical quadrature.
Certified at mp.mp.dps = 140, mp.iv.dps = 140, outward-rounded at scale 10^12.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
SCALE_IV = mp.iv.mpf(SCALE)


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def frac_iv(num: int, den: int = 1):
    return mp.iv.mpf(num) / mp.iv.mpf(den)


def iv_sqrt_exact(x):
    a = iv_lo(x); b = iv_hi(x)
    assert a > 0
    y_lo = mp.mpf(1) if a < 1 else mp.mpf(a)
    for _ in range(36):
        y_lo = (y_lo + a / y_lo) / 2
    y_hi = mp.mpf(1) if b < 1 else mp.mpf(b)
    for _ in range(36):
        y_hi = (y_hi + b / y_hi) / 2
    eps = mp.mpf(10) ** (-130)
    y_lo *= (1 - eps); y_hi *= (1 + eps)
    assert iv_hi(mp.iv.mpf(y_lo) * mp.iv.mpf(y_lo)) <= a
    assert iv_lo(mp.iv.mpf(y_hi) * mp.iv.mpf(y_hi)) >= b
    return mp.iv.mpf([y_lo, y_hi])


def iv_pow_int(x, n: int):
    res = mp.iv.mpf(1); base = x; k = n
    while k > 0:
        if k & 1:
            res = res * base
        base = base * base
        k >>= 1
    return res


def iv_log_exact(x):
    assert iv_lo(x) > 0
    y = x; k = 0
    while iv_hi(y) > mp.mpf("1.001") or iv_lo(y) < mp.mpf("0.999"):
        y = iv_sqrt_exact(y); k += 1
    t = (y - mp.iv.mpf(1)) / (y + mp.iv.mpf(1))
    t2 = t * t; term = t; s = mp.iv.mpf(0); M = 45
    for n in range(M + 1):
        s = s + term / mp.iv.mpf(2 * n + 1)
        term = term * t2
    t_abs_hi = max(abs(iv_lo(t)), abs(iv_hi(t)))
    rem = (t_abs_hi ** (2 * M + 3)) / ((2 * M + 3) * (1 - t_abs_hi * t_abs_hi))
    return mp.iv.mpf(2 ** (k + 1)) * mp.iv.mpf([iv_lo(s) - rem, iv_hi(s) + rem])


def iv_exp_exact(x):
    """Exact interval exp(x) via halving + Taylor series with rigorous remainder."""
    k = 0
    y = x
    while max(abs(iv_lo(y)), abs(iv_hi(y))) > mp.mpf("0.01"):
        y = y / mp.iv.mpf(2)
        k += 1
    s = mp.iv.mpf(1); term = mp.iv.mpf(1); M = 45
    for n in range(1, M + 1):
        term = term * y / mp.iv.mpf(n)
        s = s + term
    y_abs = max(abs(iv_lo(y)), abs(iv_hi(y)))
    rem = (y_abs ** (M + 1)) / (mp.mpf(math.factorial(M + 1)) * (1 - y_abs / (M + 2)))
    res = mp.iv.mpf([iv_lo(s) - rem, iv_hi(s) + rem])
    for _ in range(k):
        res = res * res
    return res


def iv_besseli_exact(n: int, beta_iv, K: int = 90):
    """Zero-black-box 140-digit interval enclosure of I_n(beta) via exact power series + geometric tail."""
    half = beta_iv / mp.iv.mpf(2)
    h2 = half * half
    term = iv_pow_int(half, n) / mp.iv.mpf(math.factorial(n))
    s = term
    for k in range(1, K + 1):
        term = term * h2 / mp.iv.mpf(k * (n + k))
        s = s + term
    h2_hi = iv_hi(h2)
    ratio = h2_hi / mp.mpf((K + 1) * (n + K + 1))
    assert ratio < mp.mpf("0.5"), f"Increase K for n={n}, beta={iv_hi(beta_iv)}"
    next_hi = iv_hi(term) * ratio
    tail_hi = next_hi / (1 - ratio)
    return mp.iv.mpf([iv_lo(s), iv_hi(s) + tail_hi])


def iv_cn_exact(n: int, beta_iv, K: int = 90):
    """Exact interval c_n(beta) = (2/beta) I_n(beta) = sum_{k>=0} (beta/2)^{n-1+2k} / (k! (n+k)!)."""
    return (mp.iv.mpf(2) / beta_iv) * iv_besseli_exact(n, beta_iv, K=K)


def eval_cylinder_observables(beta_iv, Nt: int, nmax: int = 45):
    """Exact 140-digit interval enclosures for Z_cyl, C_{1/2}(t), C_1(t), C_1^{plat} with rigorous n > nmax tail."""
    cs = [iv_cn_exact(n, beta_iv) for n in range(1, nmax + 3)]
    # Rigorous tail bound for n > nmax:
    # I_n(beta) <= (beta/2)^n / n! * exp(beta^2 / (4*(n+1))), so c_n(beta) <= (beta/2)^{n-1} / n! * exp(beta^2 / 4).
    b_hi = iv_hi(beta_iv)
    exp_fac = iv_hi(iv_exp_exact((beta_iv * beta_iv) / mp.iv.mpf(4)))
    half_hi = b_hi / 2
    n0 = nmax + 1
    c_n0_ub = (half_hi ** (n0 - 1)) / mp.mpf(math.factorial(n0)) * exp_fac
    step_r = half_hi / mp.mpf(n0 + 1)
    assert step_r < mp.mpf("0.25"), "Increase nmax for large beta"
    # Each term n^2 c_n^Nt shrinks by at least ((n+1)/n)^2 * step_r^Nt < 2 * step_r^Nt
    q_z = mp.mpf(2) * (step_r ** Nt)
    assert q_z < mp.mpf("0.1")
    z_tail = (mp.mpf(n0 * n0) * (c_n0_ub ** Nt)) / (1 - q_z)

    Z_main = mp.iv.mpf(0)
    for n in range(1, nmax + 1):
        Z_main = Z_main + mp.iv.mpf(n * n) * iv_pow_int(cs[n - 1], Nt)
    Z_iv = mp.iv.mpf([iv_lo(Z_main), iv_hi(Z_main) + z_tail])

    # Tail for numerator of C_{1/2} and C_1 is bounded by 4 * z_tail (since n(n+1) <= 2 n^2, c_{n+1} <= c_n)
    num_tail_half = mp.mpf(4) * z_tail
    num_tail_adj = mp.mpf(6) * z_tail

    c1_pow = iv_pow_int(cs[0], Nt)
    plat_iv = (mp.iv.mpf(1) - c1_pow / Z_iv) / mp.iv.mpf(27)

    def c_half(t: int):
        if t == 0:
            return frac_iv(1, 4)
        s_num = mp.iv.mpf(0)
        for n in range(1, nmax):
            term = iv_pow_int(cs[n - 1], Nt - t) * iv_pow_int(cs[n], t) + iv_pow_int(cs[n], Nt - t) * iv_pow_int(cs[n - 1], t)
            s_num = s_num + mp.iv.mpf(n * (n + 1)) * term
        num_iv = mp.iv.mpf([iv_lo(s_num), iv_hi(s_num) + num_tail_half])
        return num_iv / (mp.iv.mpf(8) * Z_iv)

    def c_adj(t: int):
        if t == 0:
            return frac_iv(1, 9)
        s_num = mp.iv.mpf(0)
        for n in range(2, nmax + 1):
            s_num = s_num + mp.iv.mpf(n * n) * iv_pow_int(cs[n - 1], Nt)
        for n in range(1, nmax - 1):
            term = iv_pow_int(cs[n - 1], Nt - t) * iv_pow_int(cs[n + 1], t) + iv_pow_int(cs[n + 1], Nt - t) * iv_pow_int(cs[n - 1], t)
            s_num = s_num + mp.iv.mpf(n * (n + 2)) * term
        num_iv = mp.iv.mpf([iv_lo(s_num), iv_hi(s_num) + num_tail_adj])
        return num_iv / (mp.iv.mpf(27) * Z_iv)

    return cs, Z_iv, plat_iv, c_half, c_adj


def out_scaled(x) -> tuple[int, int]:
    lo_f = iv_lo(x * SCALE_IV)
    hi_f = iv_hi(x * SCALE_IV)
    lo_i = int(mp.floor(lo_f))
    hi_i = int(mp.ceil(hi_f))
    assert mp.mpf(lo_i) <= lo_f and mp.mpf(hi_i) >= hi_f
    return lo_i, hi_i


def fmt6_lo(x12: int) -> str:
    q, rem = divmod(x12 // 10**6, 10**6)
    return f"{q}.{rem:06d}"


def fmt6_hi(x12: int) -> str:
    q, rem = divmod((x12 + 10**6 - 1) // 10**6, 10**6)
    return f"{q}.{rem:06d}"


def fmt6(lo12: int, hi12: int) -> tuple[str, str]:
    return fmt6_lo(lo12), fmt6_hi(hi12)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Table 1: 8 rows — Exact SU(2) temporal gauge-cylinder correlators on Nt = 6
    # at beta in {1, 2, 4}: C_{1/2}(t), C_1(t), transport plateau C_1^{plat}, and transport-subtracted
    # Meyer-Kubo midpoint ceiling at t = 3!
    t1_specs = [
        (Fraction(1, 1), 1), (Fraction(1, 1), 3),
        (Fraction(2, 1), 1), (Fraction(2, 1), 2), (Fraction(2, 1), 3),
        (Fraction(4, 1), 1), (Fraction(4, 1), 2), (Fraction(4, 1), 3),
    ]
    t1_rows = []
    Nt = 6
    cache = {}
    for bf, t in t1_specs:
        if bf not in cache:
            b_iv = frac_iv(bf.numerator, bf.denominator)
            cache[bf] = eval_cylinder_observables(b_iv, Nt, nmax=45)
        cs, Z_iv, plat_iv, c_half, c_adj = cache[bf]
        ch_lo, ch_hi = out_scaled(c_half(t))
        ca_lo, ca_hi = out_scaled(c_adj(t))
        pl_lo, pl_hi = out_scaled(plat_iv)
        # Transport-subtracted midpoint ratio bound: at t=3, (C_1(3) - plat) <= sech(M_1 * Nt / 2) * (1/9 - plat)
        # sech(3 M_1) = 2 / ((I_1/I_3)^3 + (I_3/I_1)^3)
        r13 = cs[0] / cs[2]
        sech1 = mp.iv.mpf(2) / (iv_pow_int(r13, 3) + mp.iv.mpf(1) / iv_pow_int(r13, 3))
        ceil1 = plat_iv + sech1 * (frac_iv(1, 9) - plat_iv)
        c1_lo, c1_hi = out_scaled(ceil1)
        t1_rows.append({
            "Nt": Nt, "beta_num": bf.numerator, "beta_den": bf.denominator,
            "beta_str": str(bf.numerator) if bf.denominator == 1 else f"{bf.numerator}/{bf.denominator}",
            "t": t,
            "ch_lo": ch_lo, "ch_hi": ch_hi, "ch_6": fmt6(ch_lo, ch_hi),
            "ca_lo": ca_lo, "ca_hi": ca_hi, "ca_6": fmt6(ca_lo, ca_hi),
            "plat_lo": pl_lo, "plat_hi": pl_hi, "plat_6": fmt6(pl_lo, pl_hi),
            "kubo_ceil_lo": c1_lo, "kubo_ceil_hi": c1_hi, "kubo_ceil_6": fmt6(c1_lo, c1_hi),
        })

    # Table 2: 6 rows — Exact SU(2) temporal gauge-cylinder mass gaps M_{1/2}(beta), M_1(beta),
    # and Casimir mass ratio M_1(beta)/M_{1/2}(beta) flowing monotonically from 2 to 8/3 across beta in {1/2, 1, 2, 4, 8, 16}!
    t2_betas = [Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(4, 1), Fraction(8, 1), Fraction(16, 1)]
    t2_rows = []
    for bf in t2_betas:
        b_iv = frac_iv(bf.numerator, bf.denominator)
        I1 = iv_besseli_exact(1, b_iv, K=110)
        I2 = iv_besseli_exact(2, b_iv, K=110)
        I3 = iv_besseli_exact(3, b_iv, K=110)
        m_half = iv_log_exact(I1 / I2)
        m_adj = iv_log_exact(I1 / I3)
        ratio = m_adj / m_half
        mh_lo, mh_hi = out_scaled(m_half)
        ma_lo, ma_hi = out_scaled(m_adj)
        ra_lo, ra_hi = out_scaled(ratio)
        t2_rows.append({
            "beta_num": bf.numerator, "beta_den": bf.denominator,
            "beta_str": str(bf.numerator) if bf.denominator == 1 else f"{bf.numerator}/{bf.denominator}",
            "mhalf_lo": mh_lo, "mhalf_hi": mh_hi, "mhalf_6": fmt6(mh_lo, mh_hi),
            "madj_lo": ma_lo, "madj_hi": ma_hi, "madj_6": fmt6(ma_lo, ma_hi),
            "ratio_lo": ra_lo, "ratio_hi": ra_hi, "ratio_6": fmt6(ra_lo, ra_hi),
        })

    # Table 3: 8 rows — 4D SU(N) pure Yang-Mills (Nf=0) & dynamical QCD (Nf=2, m=3) Bakry-Emery
    # all-t spatial shear/bulk correlator ceilings & quadratic 2-point estimator concentration:
    #   Ns^3 C_shear^sp(t) <= 24 / (N * kappa)
    #   Ns^3 C_bulk^sp(t)  <= 48 / (N * kappa)
    #   V Var(O_shear(t))  <= 384 / (N * kappa)
    #   c_shear            =  N * kappa / 768
    t3_specs = [
        (2, 0, Fraction(1, 100), 0),
        (3, 0, Fraction(1, 100), 0),
        (3, 0, Fraction(1, 60), 0),
        (3, 2, Fraction(1, 100), 3),
        (3, 2, Fraction(1, 100), 4),
        (4, 0, Fraction(1, 100), 0),
        (4, 2, Fraction(1, 100), 3),
        (6, 2, Fraction(1, 100), 3),
    ]
    t3_rows = []
    for N, Nf, gam, m_int in t3_specs:
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam)
        if Nf > 0:
            kap_q -= Fraction(Nf * (m_int + 1), 2 * m_int * m_int)
        assert kap_q > 0
        sh_q = Fraction(24, N) / kap_q
        osh_q = Fraction(384, N) / kap_q
        c_q = Fraction(N, 768) * kap_q

        kap_lo = (kap_q.numerator * SCALE) // kap_q.denominator
        sh_hi = (sh_q.numerator * SCALE + sh_q.denominator - 1) // sh_q.denominator
        osh_hi = (osh_q.numerator * SCALE + osh_q.denominator - 1) // osh_q.denominator
        c_lo = (c_q.numerator * SCALE) // c_q.denominator
        t3_rows.append({
            "N": N, "Nf": Nf, "gamma_num": gam.numerator, "gamma_den": gam.denominator, "m": m_int,
            "kappa_num": kap_q.numerator, "kappa_den": kap_q.denominator,
            "kappa_lo": kap_lo, "kappa_6_lo": fmt6_lo(kap_lo),
            "sh_hi": sh_hi, "sh_6_hi": fmt6_hi(sh_hi),
            "osh_hi": osh_hi, "osh_6_hi": fmt6_hi(osh_hi),
            "c_lo": c_lo, "c_6_lo": fmt6_lo(c_lo),
        })

    out = {
        "paper": "YM-77",
        "dps": 140,
        "scale": SCALE,
        "table1_cylinder_correlators": t1_rows,
        "table2_casimir_mass_ratios": t2_rows,
        "table3_4d_emt_bakry_emery": t3_rows,
    }
    out_path = data_dir / "certs_gluon_emt.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (SU(2) Nt=6 Cylinder Fundamental & Adjoint + Transport Plateau) ===")
    for r in t1_rows:
        print(f"beta={r['beta_str']} t={r['t']}: C1/2={r['ch_6']} C1={r['ca_6']} plat={r['plat_6']} kubo_ceil={r['kubo_ceil_6']}")
    print("=== TABLE 2 (Exact SU(2) Mass Gaps & Casimir Ratio 2 -> 8/3) ===")
    for r in t2_rows:
        print(f"beta={r['beta_str']:>4}: M1/2={r['mhalf_6']} M1={r['madj_6']} M1/M1/2={r['ratio_6']}")
    print("=== TABLE 3 (4D YM & QCD Bakry-Emery Shear/Bulk Correlator & Estimator Ceilings) ===")
    for r in t3_rows:
        print(f"N={r['N']} Nf={r['Nf']} gam={r['gamma_num']}/{r['gamma_den']} m={r['m']}: kap>={r['kappa_6_lo']} Ns3*Csh<={r['sh_6_hi']} VVar(Osh)<={r['osh_6_hi']} c_sh>={r['c_6_lo']}")
    print(f"Wrote {out_path} ({len(t1_rows)+len(t2_rows)+len(t3_rows)} rows).")


if __name__ == "__main__":
    main()
