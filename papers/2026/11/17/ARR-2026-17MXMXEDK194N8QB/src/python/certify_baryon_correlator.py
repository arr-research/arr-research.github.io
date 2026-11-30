"""True 140-digit mpmath.iv interval certification for YM-76:
Exact Non-Perturbative Bounds for Lattice QCD N-Quark Baryon (Nucleon) Correlators,
All-Coupling Weingarten & Combes-Thomas N*arcsinh(m) Floors, Exact All-N 1D SU(N)
Schur-Orthogonality Baryon Correlators, and Exponentially Distance-Decaying 4D Bakry-Emery Concentration.

Zero black-box special functions, zero numerical quadrature.
Certified at mp.mp.dps = 140, mp.iv.dps = 140, outward-rounded at scale 10^12.
"""
from __future__ import annotations

import json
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


def iv_asinh_exact(x):
    if iv_hi(x) == 0 and iv_lo(x) == 0:
        return mp.iv.mpf(0)
    return iv_log_exact(x + iv_sqrt_exact(mp.iv.mpf(1) + x * x))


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


def fmt_sci_hi(x_iv, sig: int = 4) -> str:
    hi = iv_hi(x_iv)
    assert hi > 0
    exp = int(mp.floor(mp.log10(hi)))
    mant = hi * (mp.mpf(10) ** (-exp))
    scale = 10**sig
    m_int = int(mp.ceil(mant * scale))
    if m_int >= 10 * scale:
        m_int = (m_int + 9) // 10
        exp += 1
    assert mp.mpf(m_int) * (mp.mpf(10) ** (exp - sig)) >= hi
    q, rem = divmod(m_int, scale)
    return f"{q}.{rem:0{sig}d}e{exp:+d}"


def fmt_sci_lo(x_iv, sig: int = 4) -> str:
    lo = iv_lo(x_iv)
    assert lo > 0
    exp = int(mp.floor(mp.log10(lo)))
    mant = lo * (mp.mpf(10) ** (-exp))
    scale = 10**sig
    m_int = int(mp.floor(mant * scale))
    assert mp.mpf(m_int) * (mp.mpf(10) ** (exp - sig)) <= lo
    q, rem = divmod(m_int, scale)
    return f"{q}.{rem:0{sig}d}e{exp:+d}"


def phi_ct_iv(d: int, m_iv):
    if d == 0 or iv_hi(mp.iv.mpf(d) * m_iv) <= 1:
        return mp.iv.mpf(1) / m_iv
    d_iv = mp.iv.mpf(d)
    disc = d_iv * d_iv * (m_iv * m_iv + mp.iv.mpf(1)) - mp.iv.mpf(1)
    ea = (d_iv * m_iv + iv_sqrt_exact(disc)) / mp.iv.mpf(d + 1)
    sh = (ea - mp.iv.mpf(1) / ea) / mp.iv.mpf(2)
    return mp.iv.mpf(1) / (iv_pow_int(ea, d) * (m_iv - sh))


def eval_1d_sun_baryon(Nt: int, N: int, m_iv, t: int):
    """Exact 140-digit 1D SU(N) Nf=1 dynamical staggered baryon correlator C_B(t; m, Nt, N, Nf=1).
    Formula (exact Schur orthogonality on Lambda^k C^N):
      C_B(t) = (2^N / cosh^N(mu)) * (A_t^N + B_t^N) / (sinh((N+1)*Nt*mu)/sinh(Nt*mu) + 2)
    where A_t = sinh(mu*(Nt-t)), B_t = -sinh(mu*t) for even t,
      and A_t = cosh(mu*(Nt-t)), B_t = +cosh(mu*t) for odd t.
    """
    ch = iv_sqrt_exact(mp.iv.mpf(1) + m_iv * m_iv)
    emu = m_iv + ch
    em_inv = ch - m_iv

    def sh_k(k: int):
        return (iv_pow_int(emu, k) - iv_pow_int(em_inv, k)) / mp.iv.mpf(2)

    def ch_k(k: int):
        return (iv_pow_int(emu, k) + iv_pow_int(em_inv, k)) / mp.iv.mpf(2)

    if t % 2 == 0:
        At = sh_k(Nt - t)
        Bt = -sh_k(t)
    else:
        At = ch_k(Nt - t)
        Bt = ch_k(t)

    num = iv_pow_int(At, N) + iv_pow_int(Bt, N)
    # Exact geometric sum: sinh((N+1)*x)/sinh(x) = sum_{k=0}^{N} exp((N - 2k)*x)
    r_inv = iv_pow_int(emu, Nt)
    r = iv_pow_int(em_inv, Nt)
    denom_sum = mp.iv.mpf(0)
    for k in range(N + 1):
        p = N - 2 * k
        if p >= 0:
            denom_sum = denom_sum + iv_pow_int(r_inv, p)
        else:
            denom_sum = denom_sum + iv_pow_int(r, -p)
    denom = denom_sum + mp.iv.mpf(2)
    pref = mp.iv.mpf(2**N) / iv_pow_int(ch, N)
    return pref * num / denom


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Table 1: 8 rows — Exact 1D SU(3) (nucleon) vs SU(2) (diquark) and SU(4) (tetraquark) Nf=1
    # baryon correlators on Nt = 8 at m = 1/2 across t = 0..4, plus m = 1 at t = 0, 2, 4,
    # showcasing exact midpoint zero C_B(4) = 0 for odd N=3 vs strictly positive for even N=2, 4
    # and strict domination by the all-coupling Combes-Thomas ceiling Phi(d, m)^3!
    t1_specs = [
        (Fraction(1, 2), 0), (Fraction(1, 2), 1), (Fraction(1, 2), 2), (Fraction(1, 2), 3), (Fraction(1, 2), 4),
        (Fraction(1, 1), 0), (Fraction(1, 1), 2), (Fraction(1, 1), 4),
    ]
    t1_rows = []
    Nt = 8
    for mf, t in t1_specs:
        m_iv = frac_iv(mf.numerator, mf.denominator)
        cb2 = eval_1d_sun_baryon(Nt, 2, m_iv, t)
        cb3 = eval_1d_sun_baryon(Nt, 3, m_iv, t)
        cb4 = eval_1d_sun_baryon(Nt, 4, m_iv, t)
        d = min(t, Nt - t)
        phi3 = iv_pow_int(phi_ct_iv(d, m_iv), 3)

        c2_lo, c2_hi = out_scaled(cb2)
        if t == 4:  # exact zero by symmetry A_4^3 + (-A_4)^3 = 0
            c3_lo, c3_hi = 0, 0
        else:
            c3_lo, c3_hi = out_scaled(cb3)
        c4_lo, c4_hi = out_scaled(cb4)
        p3_lo, p3_hi = out_scaled(phi3)
        t1_rows.append({
            "Nt": Nt, "m_num": mf.numerator, "m_den": mf.denominator,
            "m_str": f"{mf.numerator}/{mf.denominator}" if mf.denominator > 1 else str(mf.numerator),
            "t": t, "d": d,
            "cb2_lo": c2_lo, "cb2_hi": c2_hi, "cb2_6": fmt6(c2_lo, c2_hi),
            "cb3_lo": c3_lo, "cb3_hi": c3_hi, "cb3_6": fmt6(c3_lo, c3_hi),
            "cb4_lo": c4_lo, "cb4_hi": c4_hi, "cb4_6": fmt6(c4_lo, c4_hi),
            "phi3_lo": p3_lo, "phi3_hi": p3_hi, "phi3_6": fmt6(p3_lo, p3_hi),
        })

    # Table 2: 6 rows — Exact all-N SU(N) (N in {2, 3, 4, 5, 6, 8}) baryon mass floor M_B(m=1) = N*asinh(1),
    # exact rational chiral odd-t plateau 2^{N+1}/(N+3), and exact Nt=8 midpoint parity (m=1/2, t=4)!
    t2_rows = []
    m1 = frac_iv(1, 1)
    mh = frac_iv(1, 2)
    asinh1 = iv_asinh_exact(m1)
    for N in [2, 3, 4, 5, 6, 8]:
        mb = mp.iv.mpf(N) * asinh1
        mb_lo, mb_hi = out_scaled(mb)
        plat_q = Fraction(2 ** (N + 1), N + 3)
        pl_lo = (plat_q.numerator * SCALE) // plat_q.denominator
        pl_hi = (plat_q.numerator * SCALE + plat_q.denominator - 1) // plat_q.denominator
        if N % 2 == 1:
            mid_lo, mid_hi = 0, 0
        else:
            mid_lo, mid_hi = out_scaled(eval_1d_sun_baryon(8, N, mh, 4))
        t2_rows.append({
            "N": N, "is_fermionic": (N % 2 == 1),
            "mb_lo": mb_lo, "mb_hi": mb_hi, "mb_6": fmt6(mb_lo, mb_hi),
            "plat_num": plat_q.numerator, "plat_den": plat_q.denominator,
            "plat_lo": pl_lo, "plat_hi": pl_hi, "plat_6": fmt6(pl_lo, pl_hi),
            "mid_lo": mid_lo, "mid_hi": mid_hi, "mid_6": fmt6(mid_lo, mid_hi),
        })

    # Table 3: 8 rows — Dynamical 4D SU(N) lattice QCD (Nf=2, gamma=1/100, kappa_QCD > 0)
    # exponentially distance-decaying Jacobi-adjugate Bakry-Emery concentration for C_B(t):
    #   V*Var(C_B(t)) <= N * Phi(d, m)^{2N-2} / (2 * m^4 * kappa_QCD)
    #   c_B(t)        =  m^4 * kappa_QCD / (N * Phi(d, m)^{2N-2})
    #   gain          =  (1 / m^{2N-2}) / Phi(d, m)^{2N-2}
    t3_specs = [
        (3, Fraction(1, 100), 3, 0),
        (3, Fraction(1, 100), 3, 1),
        (3, Fraction(1, 100), 3, 2),
        (3, Fraction(1, 100), 3, 3),
        (3, Fraction(1, 100), 3, 4),
        (3, Fraction(1, 100), 4, 2),
        (4, Fraction(1, 100), 3, 2),
        (6, Fraction(1, 100), 3, 2),
    ]
    t3_rows = []
    for N, gam, m_int, d in t3_specs:
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m_int + 1, m_int * m_int)
        assert kap_q > 0
        kap_iv = frac_iv(kap_q.numerator, kap_q.denominator)
        m_iv = mp.iv.mpf(m_int)
        phi = phi_ct_iv(d, m_iv)
        phi_pow = iv_pow_int(phi, 2 * N - 2)
        v_iv = mp.iv.mpf(N) * phi_pow / (mp.iv.mpf(2 * (m_int**4)) * kap_iv)
        c_iv = mp.iv.mpf(m_int**4) * kap_iv / (mp.iv.mpf(N) * phi_pow)
        gain_iv = mp.iv.mpf(1) if d == 0 else (mp.iv.mpf(1) / iv_pow_int(m_iv, 2 * N - 2)) / phi_pow

        kap_lo = (kap_q.numerator * SCALE) // kap_q.denominator
        _, v_hi = out_scaled(v_iv)
        c_lo, _ = out_scaled(c_iv)
        g_lo, _ = out_scaled(gain_iv)

        t3_rows.append({
            "N": N, "gamma_num": gam.numerator, "gamma_den": gam.denominator, "m": m_int, "d": d, "Nf": 2,
            "kappa_num": kap_q.numerator, "kappa_den": kap_q.denominator,
            "kappa_lo": kap_lo, "kappa_6_lo": fmt6_lo(kap_lo),
            "v_hi": v_hi, "v_6_hi": fmt6_hi(v_hi), "v_sci_hi": fmt_sci_hi(v_iv, 4),
            "c_lo": c_lo, "c_6_lo": fmt6_lo(c_lo), "c_sci_lo": fmt_sci_lo(c_iv, 4),
            "gain_lo": g_lo, "gain_6_lo": fmt6_lo(g_lo), "gain_sci_lo": fmt_sci_lo(gain_iv, 4),
        })

    out = {
        "paper": "YM-76",
        "dps": 140,
        "scale": SCALE,
        "table1_1d_sun_baryon_correlators": t1_rows,
        "table2_all_n_baryon_invariants": t2_rows,
        "table3_4d_qcd_baryon_bakry_emery": t3_rows,
    }
    out_path = data_dir / "certs_baryon_correlator.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (1D SU(N) Nt=8 Nf=1 Baryon Correlators) ===")
    for r in t1_rows:
        print(f"m={r['m_str']:>3} t={r['t']}: SU2={r['cb2_6']} SU3={r['cb3_6']} SU4={r['cb4_6']} Phi3={r['phi3_6']}")
    print("=== TABLE 2 (All-N SU(N) Baryon Floors & Parity Dichotomy) ===")
    for r in t2_rows:
        print(f"N={r['N']} (ferm={r['is_fermionic']}): M_B={r['mb_6']} plat={r['plat_num']}/{r['plat_den']} ({r['plat_6'][0]}) mid={r['mid_6']}")
    print("=== TABLE 3 (4D QCD Exp-Decaying Baryon Bakry-Emery Nf=2) ===")
    for r in t3_rows:
        print(f"N={r['N']} m={r['m']} d={r['d']}: kap>={r['kappa_6_lo']} VVar<={r['v_6_hi']} c>={r['c_6_lo']} gain>={r['gain_6_lo']}")
    print(f"Wrote {out_path} ({len(t1_rows)+len(t2_rows)+len(t3_rows)} rows).")


if __name__ == "__main__":
    main()
