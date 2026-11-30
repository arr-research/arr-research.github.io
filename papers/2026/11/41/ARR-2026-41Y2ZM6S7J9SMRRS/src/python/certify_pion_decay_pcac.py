"""True 140-digit mpmath.iv interval certification for YM-70:
Exact Non-Perturbative Bounds for Lattice QCD Pseudoscalar Decay Constants,
Axial Ward-Takahashi (PCAC) Identities, Exact 1D SU(2) Staggered Decay-Constant
Peaks, and 4D Bakry-Emery Axial-Correlator Concentration.

Zero black-box special functions, zero numerical quadrature:
- arsinh(m) and exp(mu) are enclosed via elementary algebraic square root
  e^mu = m + sqrt(1 + m^2) (exact in interval arithmetic via Newton-enclosed sqrt)
  and integer powers (e^mu)^k, so cosh(k*mu) and sinh(k*mu) are PURE ALGEBRAIC
  EXPRESSIONS in m and sqrt(1 + m^2) with ZERO transcendental series needed!
- All bounds are certified at mp.mp.dps = 140, mp.iv.dps = 140 and outward-rounded
  to integer multiples of 10^-12 (and outward 6 decimals for LaTeX tables).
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
    """Elementary Newton-method interval square root (zero black-box special funcs)."""
    a = iv_lo(x)
    b = iv_hi(x)
    assert a > 0, "sqrt requires positive interval"
    # High-precision floating initial guess, then certified outward interval enclosure
    # via monotonicity of y -> y^2 on y > 0:
    # For y_lo > 0 with y_lo^2 <= a and y_hi > 0 with y_hi^2 >= b, sqrt([a, b]) in [y_lo, y_hi].
    g_lo = mp.mpf(a)
    g_hi = mp.mpf(b)
    # 120-digit Newton iterations in mp.mpf, then strictly verified via iv squaring
    y_lo = mp.mpf(1) if a < 1 else mp.mpf(a)
    for _ in range(30):
        y_lo = (y_lo + a / y_lo) / 2
    y_hi = mp.mpf(1) if b < 1 else mp.mpf(b)
    for _ in range(30):
        y_hi = (y_hi + b / y_hi) / 2
    eps = mp.mpf(10) ** (-130)
    y_lo = y_lo * (1 - eps)
    y_hi = y_hi * (1 + eps)
    # Rigorously verify using outward interval multiplication!
    assert iv_hi(mp.iv.mpf(y_lo) * mp.iv.mpf(y_lo)) <= a
    assert iv_lo(mp.iv.mpf(y_hi) * mp.iv.mpf(y_hi)) >= b
    return mp.iv.mpf([y_lo, y_hi])


def iv_pow_int(x, n: int):
    """Exact repeated-squaring integer power in mp.iv."""
    assert n >= 0
    res = mp.iv.mpf(1)
    base = x
    k = n
    while k > 0:
        if k & 1:
            res = res * base
        base = base * base
        k >>= 1
    return res


def out_scaled(x) -> tuple[int, int]:
    """Outward-rounded integer pair (lo, hi) at scale 10^12."""
    lo_f = iv_lo(x * SCALE_IV)
    hi_f = iv_hi(x * SCALE_IV)
    lo_i = int(mp.floor(lo_f))
    hi_i = int(mp.ceil(hi_f))
    # Verify containment with exact integer comparison
    assert mp.mpf(lo_i) <= lo_f
    assert mp.mpf(hi_i) >= hi_f
    return lo_i, hi_i


def fmt6(lo12: int, hi12: int) -> tuple[str, str]:
    lo6 = lo12 // 10**6
    hi6 = (hi12 + 10**6 - 1) // 10**6
    return f"{lo6 / 1e6:.6f}", f"{hi6 / 1e6:.6f}"


def eval_1d_su2_exact(Nt: int, m_frac: Fraction, Nf: int) -> dict:
    """Exact algebraic 140-digit evaluation of 1D SU(2) staggered QCD (Nf in {1, 2}, APBC)."""
    assert Nt >= 4 and Nt % 2 == 0
    assert Nf in (1, 2)
    m = frac_iv(m_frac.numerator, m_frac.denominator)
    ch = iv_sqrt_exact(mp.iv.mpf(1) + m * m)  # cosh(mu) = sqrt(1 + m^2)
    emu = m + ch                              # e^mu = m + sqrt(1 + m^2)
    em_inv = ch - m                           # e^{-mu} = sqrt(1 + m^2) - m
    # Verify exact identity emu * em_inv == 1 within interval
    prod_chk = emu * em_inv
    assert iv_lo(prod_chk) <= 1 <= iv_hi(prod_chk)

    def cosh_k(k: int):
        return (iv_pow_int(emu, k) + iv_pow_int(em_inv, k)) / mp.iv.mpf(2)

    def sinh_k(k: int):
        return (iv_pow_int(emu, k) - iv_pow_int(em_inv, k)) / mp.iv.mpf(2)

    c = cosh_k(Nt)
    s = sinh_k(Nt)
    c2 = c * c
    ch2 = ch * ch

    if Nf == 1:
        Z = c2 + frac_iv(1, 4)
        sig = (s * c) / (ch * Z)
    else:
        Z = c2 * c2 + frac_iv(3, 2) * c2 + frac_iv(1, 8)
        sig = (s * c * (c2 + frac_iv(3, 4))) / (ch * Z)

    cpp = []
    for t in range(Nt):
        if t % 2 == 0:
            s1 = sinh_k(Nt - t)
            s2 = sinh_k(t)
            A = s1 * s1 + s2 * s2
            B = s1 * s2
            num = A if Nf == 1 else (A * (c2 + frac_iv(1, 4)) - c * B)
        else:
            c1 = cosh_k(Nt - t)
            c2t = cosh_k(t)
            A = c1 * c1 + c2t * c2t
            B = c1 * c2t
            num = A if Nf == 1 else (A * (c2 + frac_iv(1, 4)) + c * B)
        cpp.append(num / (ch2 * Z))

    # Verify exact GMOR sum rule m * sum_t C_PP(t) == Sigma!
    gmor_sum = m * sum(cpp, mp.iv.mpf(0))
    diff_gmor = gmor_sum - sig
    assert iv_lo(diff_gmor) <= 0 <= iv_hi(diff_gmor), f"GMOR mismatch: {diff_gmor}"

    I_AP = m * sum((mp.iv.mpf(min(t, Nt - t)) * cpp[t] for t in range(Nt)), mp.iv.mpf(0))
    R_gmor = (mp.iv.mpf(2) * m * I_AP) / sig
    Fpi2 = (mp.iv.mpf(2) * m * I_AP * I_AP) / sig
    cap0 = sig - m * cpp[0]

    return {
        "sig": sig,
        "I_AP": I_AP,
        "R_gmor": R_gmor,
        "Fpi2": Fpi2,
        "cap0": cap0,
        "cpp0": cpp[0],
        "Z": Z,
    }


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Table 1: 10 rows — 1D SU(2) Nf=2 Nt=6 mass scan
    t1_masses = [
        Fraction(1, 20), Fraction(1, 10), Fraction(3, 20), Fraction(1, 4),
        Fraction(7, 20), Fraction(2, 5), Fraction(1, 2), Fraction(7, 10),
        Fraction(1, 1), Fraction(3, 2),
    ]
    t1_rows = []
    for mf in t1_masses:
        res = eval_1d_su2_exact(6, mf, Nf=2)
        sig_lo, sig_hi = out_scaled(res["sig"])
        iap_lo, iap_hi = out_scaled(res["I_AP"])
        rg_lo, rg_hi = out_scaled(res["R_gmor"])
        fp_lo, fp_hi = out_scaled(res["Fpi2"])
        cap0_lo, cap0_hi = out_scaled(res["cap0"])
        t1_rows.append({
            "Nt": 6,
            "Nf": 2,
            "m_num": mf.numerator,
            "m_den": mf.denominator,
            "m_str": f"{mf.numerator}/{mf.denominator}" if mf.denominator > 1 else str(mf.numerator),
            "sig_lo": sig_lo, "sig_hi": sig_hi, "sig_6": fmt6(sig_lo, sig_hi),
            "iap_lo": iap_lo, "iap_hi": iap_hi, "iap_6": fmt6(iap_lo, iap_hi),
            "rg_lo": rg_lo, "rg_hi": rg_hi, "rg_6": fmt6(rg_lo, rg_hi),
            "fpi2_lo": fp_lo, "fpi2_hi": fp_hi, "fpi2_6": fmt6(fp_lo, fp_hi),
            "cap0_lo": cap0_lo, "cap0_hi": cap0_hi,
        })

    # Table 2: 4 rows — Sea-quark chiral screening (Nf=1 vs Nf=2) at m = 1/4 across Nt in {4, 6, 8, 10}
    m_t2 = Fraction(1, 4)
    t2_rows = []
    for Nt in [4, 6, 8, 10]:
        r1 = eval_1d_su2_exact(Nt, m_t2, Nf=1)
        r2 = eval_1d_su2_exact(Nt, m_t2, Nf=2)
        ratio_sig = r2["sig"] / r1["sig"]
        s1_lo, s1_hi = out_scaled(r1["sig"])
        s2_lo, s2_hi = out_scaled(r2["sig"])
        rs_lo, rs_hi = out_scaled(ratio_sig)
        rg1_lo, rg1_hi = out_scaled(r1["R_gmor"])
        rg2_lo, rg2_hi = out_scaled(r2["R_gmor"])
        t2_rows.append({
            "Nt": Nt,
            "m_num": 1, "m_den": 4,
            "sig_nf1_lo": s1_lo, "sig_nf1_hi": s1_hi, "sig_nf1_6": fmt6(s1_lo, s1_hi),
            "sig_nf2_lo": s2_lo, "sig_nf2_hi": s2_hi, "sig_nf2_6": fmt6(s2_lo, s2_hi),
            "ratio_sig_lo": rs_lo, "ratio_sig_hi": rs_hi, "ratio_sig_6": fmt6(rs_lo, rs_hi),
            "rg_nf1_lo": rg1_lo, "rg_nf1_hi": rg1_hi, "rg_nf1_6": fmt6(rg1_lo, rg1_hi),
            "rg_nf2_lo": rg2_lo, "rg_nf2_hi": rg2_hi, "rg_nf2_6": fmt6(rg2_lo, rg2_hi),
        })

    # Table 3: 8 rows — Dynamical 4D SU(N) QCD (Nf=2) Bakry-Emery concentration bounds
    # Exact rational formulas:
    #   kappa_QCD = N*(1/2 - 24*gamma) - 2*(m+1)/(2*m^2) = N*(1/2 - 24*gamma) - (m+1)/m^2
    #   V*Var(Sigma_hat) <= 1 / (2*N*m^4*kappa_QCD),   c_Sigma = N*m^4*kappa_QCD
    #   V*Var(C_PP_hat)  <= 2 / (N*m^6*kappa_QCD),     c_PP    = N*m^6*kappa_QCD / 4
    #   V*Var(C_AP_hat)  <= (m^2 + 4) / (N*m^6*kappa_QCD), c_AP = N*m^6*kappa_QCD / (2*(m^2 + 4))
    t3_specs = [
        (3, Fraction(1, 200), 3),
        (3, Fraction(1, 100), 3),
        (3, Fraction(1, 100), 4),
        (3, Fraction(1, 80), 4),
        (4, Fraction(1, 100), 3),
        (4, Fraction(1, 100), 4),
        (6, Fraction(1, 100), 3),
        (8, Fraction(1, 100), 3),
    ]
    t3_rows = []
    for N, gam, m_int in t3_specs:
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m_int + 1, m_int * m_int)
        assert kap_q > 0
        var_sig_q = Fraction(1, 2 * N * (m_int**4)) / kap_q
        var_pp_q = Fraction(2, N * (m_int**6)) / kap_q
        var_ap_q = Fraction(m_int * m_int + 4, N * (m_int**6)) / kap_q
        c_ap_q = Fraction(N * (m_int**6), 2 * (m_int * m_int + 4)) * kap_q

        # Convert exact fractions to outward-rounded scaled 10^12 integers (EXACT rational floor/ceil!)
        def rat_lo12(f: Fraction) -> int:
            return (f.numerator * SCALE) // f.denominator

        def rat_hi12(f: Fraction) -> int:
            return (f.numerator * SCALE + f.denominator - 1) // f.denominator

        kap_lo = rat_lo12(kap_q)
        vs_hi = rat_hi12(var_sig_q)
        vp_hi = rat_hi12(var_pp_q)
        va_hi = rat_hi12(var_ap_q)
        ca_lo = rat_lo12(c_ap_q)

        # Cross-check with mp.iv
        kap_iv = frac_iv(kap_q.numerator, kap_q.denominator)
        assert out_scaled(kap_iv)[0] <= kap_lo

        t3_rows.append({
            "N": N,
            "gamma_num": gam.numerator,
            "gamma_den": gam.denominator,
            "m": m_int,
            "Nf": 2,
            "kappa_num": kap_q.numerator, "kappa_den": kap_q.denominator,
            "kappa_lo": kap_lo, "kappa_6_lo": f"{(kap_lo // 10**6) / 1e6:.6f}",
            "var_sig_hi": vs_hi, "var_sig_6_hi": f"{((vs_hi + 10**6 - 1) // 10**6) / 1e6:.6f}",
            "var_pp_hi": vp_hi, "var_pp_6_hi": f"{((vp_hi + 10**6 - 1) // 10**6) / 1e6:.6f}",
            "var_ap_hi": va_hi, "var_ap_6_hi": f"{((va_hi + 10**6 - 1) // 10**6) / 1e6:.6f}",
            "c_ap_lo": ca_lo, "c_ap_6_lo": f"{(ca_lo // 10**6) / 1e6:.6f}",
        })

    out = {
        "paper": "YM-70",
        "dps": 140,
        "scale": SCALE,
        "table1_1d_su2_nf2_mass_scan": t1_rows,
        "table2_1d_su2_sea_quark_screening": t2_rows,
        "table3_4d_qcd_bakry_emery": t3_rows,
    }
    out_path = data_dir / "certs_pion_decay_pcac.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (1D SU(2) Nf=2 Nt=6) ===")
    for r in t1_rows:
        print(f"m={r['m_str']:>4}: Sig=[{r['sig_6'][0]}, {r['sig_6'][1]}] I_AP=[{r['iap_6'][0]}, {r['iap_6'][1]}] R=[{r['rg_6'][0]}, {r['rg_6'][1]}] Fpi2=[{r['fpi2_6'][0]}, {r['fpi2_6'][1]}]")
    print("=== TABLE 2 (1D SU(2) Sea-Quark Screening m=1/4) ===")
    for r in t2_rows:
        print(f"Nt={r['Nt']:2d}: Sig1=[{r['sig_nf1_6'][0]}, {r['sig_nf1_6'][1]}] Sig2=[{r['sig_nf2_6'][0]}, {r['sig_nf2_6'][1]}] ratio=[{r['ratio_sig_6'][0]}, {r['ratio_sig_6'][1]}] R1={r['rg_nf1_6'][0]} R2={r['rg_nf2_6'][0]}")
    print("=== TABLE 3 (4D QCD Nf=2) ===")
    for r in t3_rows:
        print(f"N={r['N']} g={r['gamma_num']}/{r['gamma_den']} m={r['m']}: kap>={r['kappa_6_lo']} VVarSig<={r['var_sig_6_hi']} VVarPP<={r['var_pp_6_hi']} VVarAP<={r['var_ap_6_hi']} cAP>={r['c_ap_6_lo']}")
    print(f"Wrote {out_path} ({len(t1_rows)+len(t2_rows)+len(t3_rows)} rows).")


if __name__ == "__main__":
    main()
