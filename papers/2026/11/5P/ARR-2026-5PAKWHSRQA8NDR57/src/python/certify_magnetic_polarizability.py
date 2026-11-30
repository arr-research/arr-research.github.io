"""YM-93: Exact 140-digit purely algebraic & exact-rational certification for
Lattice QCD in External Magnetic Fields: All-Coupling Charged-Pion Diamagnetic Inequalities,
Exact Rational-Flux Staggered Harper-Hofstadter Magnetic Catalysis, and Uniform-in-B
4D Bakry-Emery Concentration (ARR-2026-5PAKWHSRQA8NDR57).

Zero black-box special functions, zero numerical quadrature, zero float() formatting.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-charged-pion-magnetic-polarizability-bounds")
DATA_DIR = WORK / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_from_frac(q: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(q.numerator) / mp.iv.mpf(q.denominator)


def iv_pow_int(x: mp.iv.mpf, n: int) -> mp.iv.mpf:
    res = mp.iv.mpf(1)
    base = x
    k = n
    while k > 0:
        if k & 1:
            res = res * base
        base = base * base
        k >>= 1
    return res


def format_fixed6_int(n_int: int) -> str:
    sign = "-" if n_int < 0 else ""
    a = abs(n_int)
    q, r = divmod(a, 1_000_000)
    return f"{sign}{q}.{r:06d}"


def format_sci3_outward(val: mp.mpf, direction: str) -> str:
    assert val > 0
    exp = int(mp.floor(mp.log10(val)))
    scaled = val * (mp.mpf(10) ** (3 - exp))
    m_int = int(mp.ceil(scaled)) if direction == "up" else int(mp.floor(scaled))
    if m_int >= 10000:
        m_int //= 10
        exp += 1
    elif m_int < 1000:
        exp -= 1
        scaled = val * (mp.mpf(10) ** (3 - exp))
        m_int = int(mp.ceil(scaled)) if direction == "up" else int(mp.floor(scaled))
    q, r = divmod(m_int, 1000)
    return f"{q}.{r:03d}e{exp:+03d}"


def floor_int_1e6(x: mp.mpf) -> int:
    return int(mp.floor(x * mp.mpf(1_000_000)))


def ceil_int_1e6(x: mp.mpf) -> int:
    return int(mp.ceil(x * mp.mpf(1_000_000)))


def frac_floor_1e6(q: Fraction) -> int:
    return (q.numerator * 1_000_000) // q.denominator


def frac_ceil_1e6(q: Fraction) -> int:
    return -((-(q.numerator * 1_000_000)) // q.denominator)


def iv_log_rat(q: Fraction) -> mp.iv.mpf:
    """Compute ln(q) for rational q > 1 purely algebraically via repeated interval sqrt
    argument reduction and Taylor series ln((1+z)/(1-z)) = 2 * sum z^{2j+1}/(2j+1)."""
    assert q > 1
    x = iv_from_frac(q)
    k = 0
    while iv_hi(x) > mp.mpf("1.05"):
        x = mp.iv.sqrt(x)
        k += 1
    z = (x - mp.iv.mpf(1)) / (x + mp.iv.mpf(1))
    z2 = z * z
    term = z
    s = mp.iv.mpf(0)
    for j in range(80):
        s = s + term / mp.iv.mpf(2 * j + 1)
        term = term * z2
    z_hi = iv_hi(abs(z))
    rem = (z_hi ** 161) / (mp.mpf(161) * (mp.mpf(1) - z_hi * z_hi))
    return mp.iv.mpf(2 ** (k + 1)) * (s + mp.iv.mpf([-rem, rem]))


def T_cheb(k: int, x: Fraction) -> Fraction:
    if k == 0:
        return Fraction(1)
    if k == 1:
        return x
    t0, t1 = Fraction(1), x
    for _ in range(2, k + 1):
        t0, t1 = t1, 2 * x * t1 - t0
    return t1


def U_cheb(k: int, x: Fraction) -> Fraction:
    if k < 0:
        return Fraction(0)
    if k == 0:
        return Fraction(1)
    if k == 1:
        return 2 * x
    u0, u1 = Fraction(1), 2 * x
    for _ in range(2, k + 1):
        u0, u1 = u1, 2 * x * u1 - u0
    return u1


def s_odd(b: int, x: Fraction) -> Fraction:
    if b == 0:
        return Fraction(1)
    if b == 1:
        return 2 * x + 1
    v0, v1 = Fraction(1), 2 * x + 1
    for _ in range(2, b + 1):
        v0, v1 = v1, 2 * x * v1 - v0
    return v1


def c_odd(a: int, x: Fraction) -> Fraction:
    if a == 0:
        return Fraction(1)
    if a == 1:
        return 2 * x - 1
    v0, v1 = Fraction(1), 2 * x - 1
    for _ in range(2, a + 1):
        v0, v1 = v1, 2 * x * v1 - v0
    return v1


def F0_rat(m2: Fraction, Nt: int) -> Fraction:
    """Exact anti-periodic 1D Matsubara sum F_0(sqrt(m2)) = (1/Nt) sum_r 1/(m2 + sin^2(omega_r))."""
    assert Nt % 2 == 0 and Nt >= 4
    K = Nt // 2
    x = Fraction(1) + 2 * m2
    if K % 2 == 0:
        return Fraction(2) * U_cheb(K // 2 - 1, x) / T_cheb(K // 2, x)
    return s_odd((K - 1) // 2, x) / ((Fraction(1) + m2) * c_odd((K - 1) // 2, x))


def det1d_sq_rat(m2: Fraction, Nt: int) -> Fraction:
    """Exact product prod_{r=0}^{Nt-1} (m2 + sin^2(omega_r)) = 2^{2(1-Nt)} * (cosh(Nt * asinh(sqrt(m2))) + 1)
    = 2^{2-Nt} * (T_{Nt/2}(1 + 2 m2) + 1) / 2^{Nt - 1}? Wait: let's check exact identity!
    prod_{r=0}^{Nt-1} (m2 + sin^2((2r+1)pi/Nt)) = [det D_{1D}(sqrt(m2))]^2
    where det D_{1D}(mu) = 2^{1-Nt} * (cosh(Nt * asinh(mu)) + 1) for even Nt!
    Check Nt=4, m2=0: sin^2(pi/4, 3pi/4, 5pi/4, 7pi/4) = (1/2)^4 = 1/16.
    cosh(0)+1 = 2; 2^{1-4} * 2 = 2/8 = 1/4; (1/4)^2 = 1/16! YES!
    And cosh(Nt * asinh(sqrt(m2))) = T_{Nt/2}(1 + 2 m2)!"""
    x = Fraction(1) + 2 * m2
    d1 = Fraction(1, 2 ** (Nt - 1)) * (T_cheb(Nt // 2, x) + Fraction(1))
    return d1 * d1


def sig_2d_exact(L: int, phi_tag: str, m: Fraction) -> tuple[Fraction, Fraction, Fraction, int, int]:
    """Return (Sigma(Phi), DeltaSigma(Phi), base_ratio, ratio_exp, denom_2V) for 2D LxL Harper-Hofstadter.
    det(m^2 - D(0)^2) / det(m^2 - D(Phi)^2) = base_ratio^{ratio_exp}, so Delta f = (ratio_exp/(2V)) ln(base_ratio)."""
    m2 = m * m
    if L == 4:
        sig0 = (Fraction(1) / m + 2 * m / (m2 + 1) + m / (m2 + 2)) / 4
        if phi_tag == "pi/2":
            sig = (Fraction(1) / m + m / (m2 + 2)) / 2
            ds = sig - sig0
            assert ds == Fraction(1) / (2 * m * (m2 + 1) * (m2 + 2))
            # det(0)/det(pi/2) = [(m^2+1)^2 / (m^2 (m^2+2))]^4, 2V = 32 => 4/32 = 1/8
            base_rat = ((m2 + 1) ** 2) / (m2 * (m2 + 2))
            return sig, ds, base_rat, 4, 32
    if L == 6:
        sig0 = (4 / m + 16 * m / (m2 + Fraction(3, 4)) + 16 * m / (m2 + Fraction(3, 2))) / 36
        if phi_tag == "pi/3":
            sig = (Fraction(1) / m + 2 * m / (m2 + Fraction(3, 2))) / 3
            ds = sig - sig0
            assert ds == Fraction(1) / (4 * m * (m2 + Fraction(3, 4)) * (m2 + Fraction(3, 2)))
            # det(0)/det(pi/3) = [(m^2+3/4)^2 / (m^2 (m^2+3/2))]^8, 2V = 72 => 8/72 = 1/9
            base_rat = ((m2 + Fraction(3, 4)) ** 2) / (m2 * (m2 + Fraction(3, 2)))
            return sig, ds, base_rat, 8, 72
        if phi_tag == "2pi/3":
            sig = (Fraction(1) / m + m * (2 * m2 + 3) / (m2 * m2 + 3 * m2 + Fraction(3, 2))) / 3
            ds = sig - sig0
            # det(0)/det(2pi/3) = [(m^2+3/4)^16 (m^2+3/2)^16] / [m^16 (m^4+3m^2+3/2)^12]
            # = [ ((m^2+3/4)^4 (m^2+3/2)^4) / (m^4 (m^4+3m^2+3/2)^3) ]^4, 2V = 72 => 4/72 = 1/18
            base_rat = (((m2 + Fraction(3, 4)) ** 4) * ((m2 + Fraction(3, 2)) ** 4)) / (
                (m2 ** 2) * ((m2 * m2 + 3 * m2 + Fraction(3, 2)) ** 3)
            )
            return sig, ds, base_rat, 4, 72
    raise ValueError((L, phi_tag))


def sig_3d_exact(L: int, phi_tag: str, Nt: int, m: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Return (Sigma_3D(Phi), DeltaSigma_3D(Phi), det_ratio_3D_per_4) on L x L x Nt."""
    m2 = m * m
    if L == 4 and phi_tag == "pi/2":
        f0 = F0_rat(m2, Nt)
        f1 = F0_rat(m2 + 1, Nt)
        f2 = F0_rat(m2 + 2, Nt)
        sig0 = m * (f0 + 2 * f1 + f2) / 4
        sig = m * (f0 + f2) / 2
        d0, d1, d2 = det1d_sq_rat(m2, Nt), det1d_sq_rat(m2 + 1, Nt), det1d_sq_rat(m2 + 2, Nt)
        # det(0)/det(pi/2) = [d1^2 / (d0 * d2)]^4; 2 * V3 = 2 * 16 * Nt => exp/(2V) = 4/(32 Nt) = 1/(8 Nt)
        base_rat = (d1 * d1) / (d0 * d2)
        return sig, sig - sig0, base_rat
    if L == 6 and phi_tag == "pi/3":
        f0 = F0_rat(m2, Nt)
        f34 = F0_rat(m2 + Fraction(3, 4), Nt)
        f32 = F0_rat(m2 + Fraction(3, 2), Nt)
        sig0 = m * (4 * f0 + 16 * f34 + 16 * f32) / 36
        sig = m * (f0 + 2 * f32) / 3
        d0, d34, d32 = det1d_sq_rat(m2, Nt), det1d_sq_rat(m2 + Fraction(3, 4), Nt), det1d_sq_rat(m2 + Fraction(3, 2), Nt)
        # det(0)/det(pi/3) = [d34^2 / (d0 * d32)]^8; 2 * V3 = 72 Nt => 8/(72 Nt) = 1/(9 Nt)
        base_rat = (d34 * d34) / (d0 * d32)
        return sig, sig - sig0, base_rat
    raise ValueError((L, phi_tag, Nt))


def b_charged_pion_4d_iv(d: int, m: Fraction) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """Exact universal-in-(B, q_u, q_d, N_tau) 4D gradient constant B_{pi+}(d, m)
    using exact circle Schur supremum S_T(d, alpha) = max(2d, d + 1 + 2/(e^{2 alpha} - 1))
    and shared temporal-link prefactor 2 * (1 + 2 * e^{2 alpha})."""
    m_iv = iv_from_frac(m)
    b_base = mp.iv.mpf(2) / iv_pow_int(m_iv, 6)
    if d == 0:
        return b_base, b_base
    best_iv = b_base
    two_d = mp.mpf(2 * d)
    for num in range(1, 40):
        s_q = m * Fraction(num, 40)
        s_iv = iv_from_frac(s_q)
        e_a = s_iv + mp.iv.sqrt(mp.iv.mpf(1) + s_iv * s_iv)
        e_2a = e_a * e_a
        e_neg_a = mp.iv.sqrt(mp.iv.mpf(1) + s_iv * s_iv) - s_iv
        M_a = mp.iv.mpf(1) / (m_iv - s_iv)
        S_0 = mp.iv.mpf(d + 1) + mp.iv.mpf(2) / (e_2a - mp.iv.mpf(1))
        if iv_hi(S_0) <= two_d:
            S_T = mp.iv.mpf(2 * d)
        elif iv_lo(S_0) >= two_d:
            S_T = S_0
        else:
            S_T = mp.iv.mpf([min(two_d, iv_lo(S_0)), max(two_d, iv_hi(S_0))])
        cand = mp.iv.mpf(2) * (mp.iv.mpf(1) + mp.iv.mpf(2) * e_2a) * iv_pow_int(M_a, 6) * iv_pow_int(e_neg_a, 4 * d) * (S_T * S_T)
        if iv_hi(cand) < iv_hi(best_iv):
            best_iv = cand
    return best_iv, b_base


def main() -> None:
    # TABLE 1: 10 exact rational 2D Harper-Hofstadter magnetic catalysis & diamagnetic free-energy rows
    t1_specs = [
        (4, "pi/2",  Fraction(1, 4)),
        (4, "pi/2",  Fraction(1, 2)),
        (4, "pi/2",  Fraction(1)),
        (4, "pi/2",  Fraction(2)),
        (6, "pi/3",  Fraction(1, 2)),
        (6, "2pi/3", Fraction(1, 2)),
        (6, "pi/3",  Fraction(1)),
        (6, "2pi/3", Fraction(1)),
        (6, "pi/3",  Fraction(2)),
        (6, "2pi/3", Fraction(2)),
    ]
    table1 = []
    for idx, (L, phi_tag, m) in enumerate(t1_specs, 1):
        sig, ds, base_rat, rexp, d2v = sig_2d_exact(L, phi_tag, m)
        assert ds > 0 and base_rat > 1
        df_iv = iv_from_frac(Fraction(rexp, d2v)) * iv_log_rat(base_rat)
        table1.append({
            "row": idx, "L": L, "phi": phi_tag, "m": str(m),
            "sigma_frac": f"{sig.numerator}/{sig.denominator}",
            "dsigma_frac": f"{ds.numerator}/{ds.denominator}",
            "base_rat_frac": f"{base_rat.numerator}/{base_rat.denominator}",
            "df_coeff": f"{Fraction(rexp, d2v).numerator}/{Fraction(rexp, d2v).denominator}",
            "sigma_lo_1e6": frac_floor_1e6(sig), "sigma_hi_1e6": frac_ceil_1e6(sig),
            "dsigma_lo_1e6": frac_floor_1e6(ds), "dsigma_hi_1e6": frac_ceil_1e6(ds),
            "df_lo_1e6": floor_int_1e6(iv_lo(df_iv)), "df_hi_1e6": ceil_int_1e6(iv_hi(df_iv)),
            "sigma_str": f"[{format_fixed6_int(frac_floor_1e6(sig))}, {format_fixed6_int(frac_ceil_1e6(sig))}]",
            "dsigma_str": f"[{format_fixed6_int(frac_floor_1e6(ds))}, {format_fixed6_int(frac_ceil_1e6(ds))}]",
            "df_str": f"[{format_fixed6_int(floor_int_1e6(iv_lo(df_iv)))}, {format_fixed6_int(ceil_int_1e6(iv_hi(df_iv)))}]",
        })

    # TABLE 2: 6 exact rational 3D finite-temperature (LxLxNt) Harper-Hofstadter catalysis & diamagnetism rows
    t2_specs = [
        (4, "pi/2", 4, Fraction(1, 2)),
        (4, "pi/2", 6, Fraction(1, 2)),
        (4, "pi/2", 4, Fraction(1)),
        (6, "pi/3", 4, Fraction(1, 2)),
        (6, "pi/3", 6, Fraction(1, 2)),
        (6, "pi/3", 4, Fraction(1)),
    ]
    table2 = []
    for idx, (L, phi_tag, Nt, m) in enumerate(t2_specs, 1):
        sig, ds, base_rat = sig_3d_exact(L, phi_tag, Nt, m)
        assert ds > 0 and base_rat > 1
        coeff = Fraction(1, 8 * Nt) if L == 4 else Fraction(1, 9 * Nt)
        df_iv = iv_from_frac(coeff) * iv_log_rat(base_rat)
        table2.append({
            "row": idx, "L": L, "phi": phi_tag, "Nt": Nt, "m": str(m),
            "sigma_frac": f"{sig.numerator}/{sig.denominator}",
            "dsigma_frac": f"{ds.numerator}/{ds.denominator}",
            "sigma_lo_1e6": frac_floor_1e6(sig), "sigma_hi_1e6": frac_ceil_1e6(sig),
            "dsigma_lo_1e6": frac_floor_1e6(ds), "dsigma_hi_1e6": frac_ceil_1e6(ds),
            "df_lo_1e6": floor_int_1e6(iv_lo(df_iv)), "df_hi_1e6": ceil_int_1e6(iv_hi(df_iv)),
            "sigma_str": f"[{format_fixed6_int(frac_floor_1e6(sig))}, {format_fixed6_int(frac_ceil_1e6(sig))}]",
            "dsigma_str": f"[{format_fixed6_int(frac_floor_1e6(ds))}, {format_fixed6_int(frac_ceil_1e6(ds))}]",
            "df_str": f"[{format_fixed6_int(floor_int_1e6(iv_lo(df_iv)))}, {format_fixed6_int(ceil_int_1e6(iv_hi(df_iv)))}]",
        })

    # TABLE 3: 8 certified 4D uniform-in-B Bakry-Emery magnetic catalysis & charged-pion concentration rows
    t3_specs = [
        (3, Fraction(2), 2, Fraction(1, 200)),
        (3, Fraction(2), 4, Fraction(1, 200)),
        (3, Fraction(3), 2, Fraction(1, 200)),
        (3, Fraction(3), 4, Fraction(1, 200)),
        (3, Fraction(3), 6, Fraction(1, 200)),
        (3, Fraction(4), 4, Fraction(1, 100)),
        (3, Fraction(4), 6, Fraction(1, 100)),
        (2, Fraction(3), 4, Fraction(1, 100)),
    ]
    table3 = []
    for idx, (N, m, d, gamma) in enumerate(t3_specs, 1):
        # Nf = 2 (u and d with arbitrary electric charges q_u, q_d and arbitrary magnetic field B)
        kappa = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - (m + 1) / (m * m)
        assert kappa > 0
        var_dsig = Fraction(2) / ((m ** 4) * kappa)
        kap_iv = iv_from_frac(kappa)
        b_iv, b_base_iv = b_charged_pion_4d_iv(d, m)
        var_cp_iv = b_iv / kap_iv
        c_cp_iv = kap_iv / (mp.iv.mpf(2) * b_iv)
        gain_iv = mp.iv.mpf(1) if b_iv is b_base_iv else (b_base_iv / b_iv)
        table3.append({
            "row": idx, "N": N, "m": str(m), "d": d, "gamma": str(gamma),
            "kappa_lo_1e6": frac_floor_1e6(kappa),
            "var_dsig_hi_1e6": frac_ceil_1e6(var_dsig),
            "var_cp_hi_1e18": int(mp.ceil(iv_hi(var_cp_iv) * mp.mpf(10**18))),
            "c_cp_lo_1e3": int(mp.floor(iv_lo(c_cp_iv) * mp.mpf(1000))),
            "gain_lo_1e3": int(mp.floor(iv_lo(gain_iv) * mp.mpf(1000))),
            "kappa_lo_str": format_fixed6_int(frac_floor_1e6(kappa)),
            "var_dsig_hi_str": format_fixed6_int(frac_ceil_1e6(var_dsig)),
            "var_cp_hi_sci": format_sci3_outward(iv_hi(var_cp_iv), "up"),
            "c_cp_lo_sci": format_sci3_outward(iv_lo(c_cp_iv), "down"),
            "gain_lo_sci": format_sci3_outward(iv_lo(gain_iv), "down"),
        })

    out = {
        "paper_id": "ARR-2026-5PAKWHSRQA8NDR57",
        "dps": 140,
        "table1_2d_hh": table1,
        "table2_3d_hh": table2,
        "table3_4d_be": table3,
    }
    (DATA_DIR / "certs_magnetic_polarizability.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (2D Exact Harper-Hofstadter Magnetic Catalysis & Diamagnetism) ===")
    for r in table1:
        print(f"R{r['row']:02d} {r['L']}x{r['L']} Phi={r['phi']:>5} m={r['m']:>3}: Sig={r['sigma_frac']:>10} {r['sigma_str']} dSig={r['dsigma_frac']:>10} {r['dsigma_str']} df={r['df_str']}")
    print("\n=== TABLE 2 (3D Finite-T Harper-Hofstadter Magnetic Catalysis & Diamagnetism) ===")
    for r in table2:
        print(f"R{r['row']:02d} {r['L']}x{r['L']}x{r['Nt']} Phi={r['phi']:>4} m={r['m']:>3}: Sig={r['sigma_str']} dSig={r['dsigma_str']} df={r['df_str']}")
    print("\n=== TABLE 3 (4D Uniform-in-B Bakry-Emery Catalysis & Charged-Pion Bounds) ===")
    for r in table3:
        print(f"R{r['row']:02d} SU({r['N']}) m={r['m']} d={r['d']} g={r['gamma']:>5}: kap>={r['kappa_lo_str']} Var(dSig)<={r['var_dsig_hi_str']} Var(Cpi+)<={r['var_cp_hi_sci']} cH>={r['c_cp_lo_sci']}")


if __name__ == "__main__":
    main()
