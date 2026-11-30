"""YM-95: Exact 140-digit purely algebraic & exact-rational certification for
Exact All-Coupling Bounds, U(1)_A-O(4) Splitting Identities, Exact 1D SU(2)/SU(3)
Susceptibilities, and O(m^{-10}) Bakry-Emery Concentration for the Staggered
Chiral Susceptibility (ARR-2026-722W3HK99G9VXB5F).

Zero black-box special functions, zero numerical quadrature, zero float() formatting.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-chiral-susceptibility-o4-restoration-bounds")
DATA_DIR = WORK / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_from_frac(q: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(q.numerator) / mp.iv.mpf(q.denominator)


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


def frac_floor_1e6(q: Fraction) -> int:
    return (q.numerator * 1_000_000) // q.denominator


def frac_ceil_1e6(q: Fraction) -> int:
    return -((-(q.numerator * 1_000_000)) // q.denominator)


# ---------------------------------------------------------------------------
# Exact rational 2D free staggered dual-number Chebyshev moments
# ---------------------------------------------------------------------------
def dmul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] * b[0], a[0] * b[1] + a[1] * b[0])


def dsub(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] - b[0], a[1] - b[1])


def ddiv(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] / b[0], (a[1] * b[0] - a[0] * b[1]) / (b[0] * b[0]))


def apbc_1d_moments(N2: int, a: Fraction) -> tuple[Fraction, Fraction]:
    """Exact rational (1/N2) sum_{k=0}^{N2-1} 1/(a + sin^2(pi*(2k+1)/N2)) and its -d/da
    (= (1/N2) sum 1/(a + sin^2)^2) via dual-number Chebyshev recursion."""
    assert N2 % 2 == 0 and N2 >= 2
    n = N2 // 2
    xd = (Fraction(1) + 2 * a, Fraction(2))
    t0, t1 = (Fraction(1), Fraction(0)), xd
    u0, u1 = (Fraction(1), Fraction(0)), (2 * xd[0], 2 * xd[1])
    if n == 1:
        T, U = t1, u0
    else:
        for _ in range(2, n + 1):
            t0, t1 = t1, dsub(dmul((Fraction(2), Fraction(0)), dmul(xd, t1)), t0)
        for _ in range(2, n):
            u0, u1 = u1, dsub(dmul((Fraction(2), Fraction(0)), dmul(xd, u1)), u0)
        T, U = t1, u1
    F = ddiv((2 * U[0], 2 * U[1]), (T[0] + 1, T[1]))
    return F[0], -F[1]


SIN2_TABLE: dict[int, list[tuple[Fraction, int]]] = {
    # Exact (sin^2(2*pi*k/N1), multiplicity) for N1 in {4, 6, 8, 12}
    4:  [(Fraction(0), 2), (Fraction(1), 2)],
    6:  [(Fraction(0), 2), (Fraction(3, 4), 4)],
    8:  [(Fraction(0), 2), (Fraction(1, 2), 4), (Fraction(1), 2)],
    12: [(Fraction(0), 2), (Fraction(1, 4), 4), (Fraction(3, 4), 4), (Fraction(1), 2)],
}


def free_2d_exact(N1: int, N2: int, m: Fraction) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Exact rational (Sigma, chi_pi, chi_delta, chi_pi - chi_delta) on N1 x N2 free staggered torus."""
    assert N1 in SIN2_TABLE and N2 % 2 == 0 and N2 >= 4
    m2 = m * m
    I1 = Fraction(0)
    I2 = Fraction(0)
    for s2, mult in SIN2_TABLE[N1]:
        f0, f1 = apbc_1d_moments(N2, m2 + s2)
        I1 += mult * f0
        I2 += mult * f1
    I1 /= N1  # (1/V) Tr(M) = chi_pi
    I2 /= N1  # (1/V) Tr(M^2)
    sigma = m * I1
    chi_pi = I1
    # chi_delta = (1/V) Tr((-D_hop^2 - m^2) M^2) = (1/V) Tr((M^{-1} - 2 m^2) M^2) = I1 - 2 m^2 I2
    chi_delta = I1 - 2 * m2 * I2
    diff = 2 * m2 * I2  # exact U(1)_A - O(4) splitting chi_pi - chi_delta
    assert diff == chi_pi - chi_delta
    return sigma, chi_pi, chi_delta, diff


# ---------------------------------------------------------------------------
# Exact rational 1D SU(2) and SU(3) Nf = 2 Weyl-integral chiral susceptibilities
# ---------------------------------------------------------------------------
def z2(c: Fraction) -> Fraction:
    return c**4 + Fraction(3, 2) * c**2 + Fraction(1, 8)


def z2p(c: Fraction) -> Fraction:
    return 4 * c**3 + 3 * c


def z2pp(c: Fraction) -> Fraction:
    return 12 * c**2 + 3


def a2(c: Fraction) -> Fraction:
    return 4 * c**2 + 1


def z3(c: Fraction) -> Fraction:
    return c**6 - Fraction(1, 2) * c**4 + c**3 + Fraction(3, 16) * c**2 - Fraction(3, 8) * c + Fraction(1, 8)


def z3p(c: Fraction) -> Fraction:
    return 6 * c**5 - 2 * c**3 + 3 * c**2 + Fraction(3, 8) * c - Fraction(3, 8)


def z3pp(c: Fraction) -> Fraction:
    return 30 * c**4 - 6 * c**2 + 6 * c + Fraction(3, 8)


def a3(c: Fraction) -> Fraction:
    return 9 * c**4 - c**2 + c + Fraction(7, 16)


def exact_1d_nf2(N: int, Nt: int, p: int, q: int) -> dict:
    """Exact rational 1D SU(N) Nf=2 (Sigma, <chi_delta>, chi_ch, chi_disc) at Pythagorean m=(p^2-q^2)/(2pq)."""
    assert N in (2, 3) and Nt % 2 == 0 and Nt >= 2 and p > q > 0
    m = Fraction(p * p - q * q, 2 * p * q)
    r = Fraction(p * p + q * q, 2 * p * q)  # sqrt(1 + m^2) exact!
    eu = Fraction(p, q)
    c = (eu**Nt + eu**(-Nt)) / 2
    s = (eu**Nt - eu**(-Nt)) / 2
    assert c * c - s * s == 1
    if N == 2:
        Z, Zp, Zpp, A = z2(c), z2p(c), z2pp(c), a2(c)
        V_num = 4 * c**4 - c**2 + Fraction(1, 2)
    else:
        Z, Zp, Zpp, A = z3(c), z3p(c), z3pp(c), a3(c)
        V_num = (
            128 * c**8 + 256 * c**7 + 128 * c**6 - 192 * c**5
            - 40 * c**4 + 16 * c**3 + 28 * c**2 + 8 * c + 5
        ) / 64
    assert 4 * A * Z - Zp * Zp == V_num and V_num > 0 and Z > 0
    f_mean = Zp / (2 * N * Z)
    df_mean = (Zpp * Z - Zp * Zp) / (2 * N * Z * Z)
    var_f = V_num / (4 * N * N * Z * Z)
    sigma = (s / r) * f_mean
    dsr_dm = Nt * c / (r * r) - m * s / (r**3)
    s2_r2 = (c * c - 1) / (r * r)
    chi_ch = dsr_dm * f_mean + Nt * s2_r2 * df_mean
    chi_disc = 2 * N * Nt * s2_r2 * var_f
    chi_delta = chi_ch - chi_disc
    assert chi_disc > 0 and chi_ch > chi_delta
    return {
        "N": N, "Nt": Nt, "m": m, "c": c,
        "sigma": sigma, "chi_delta": chi_delta, "chi_ch": chi_ch, "chi_disc": chi_disc,
    }


def main() -> None:
    # TABLE 1: 10 exact rational 2D free staggered benchmarks (D=2, N1, N2 >= 4)
    # Shows sign reversal of chi_delta from > 0 (light m) to < 0 (m >= 1 > 2/sqrt(5) ~ 0.8944),
    # and verifies ALL Jensen & Lah-Ribaric envelopes!
    t1_specs = [
        (4,  4, Fraction(1, 4)),
        (6,  6, Fraction(1, 4)),
        (8,  8, Fraction(1, 2)),
        (12, 8, Fraction(1, 2)),
        (8,  8, Fraction(3, 4)),
        (8,  8, Fraction(1)),
        (12, 8, Fraction(1)),
        (8,  8, Fraction(3, 2)),
        (8,  8, Fraction(2)),
        (12, 8, Fraction(3)),
    ]
    table1 = []
    for idx, (N1, N2, m) in enumerate(t1_specs, 1):
        sig, cpi, cdel, diff = free_2d_exact(N1, N2, m)
        m2 = m * m
        # D = 2 exact Jensen & Lah-Ribaric envelopes (bar_x = D/2 = 1, D^2 = 4):
        diff_j_lo = 2 * m2 / (m2 + 1)**2
        diff_lr_hi = Fraction(3, 2) / m2 + m2 / (2 * (m2 + 4)**2)
        assert diff_j_lo <= diff <= diff_lr_hi
        assert cpi + cdel >= 0 and abs(cdel) <= cpi
        assert -Fraction(1) / m2 <= cdel <= Fraction(1) / (8 * m2)
        if 5 * m2 >= 4:  # m >= 2/sqrt(5) -> concave h(x) on [0, 4]
            cdel_j_hi = (1 - m2) / (m2 + 1)**2
            cdel_lr_lo = -Fraction(3, 4) / m2 + (4 - m2) / (4 * (m2 + 4)**2)
            assert cdel_lr_lo <= cdel <= cdel_j_hi
        table1.append({
            "row": idx, "N1": N1, "N2": N2, "m": str(m),
            "sigma_frac": f"{sig.numerator}/{sig.denominator}",
            "chi_pi_frac": f"{cpi.numerator}/{cpi.denominator}",
            "chi_delta_frac": f"{cdel.numerator}/{cdel.denominator}",
            "diff_frac": f"{diff.numerator}/{diff.denominator}",
            "sigma_lo_1e6": frac_floor_1e6(sig), "sigma_hi_1e6": frac_ceil_1e6(sig),
            "chi_pi_lo_1e6": frac_floor_1e6(cpi), "chi_pi_hi_1e6": frac_ceil_1e6(cpi),
            "chi_delta_lo_1e6": frac_floor_1e6(cdel), "chi_delta_hi_1e6": frac_ceil_1e6(cdel),
            "diff_lo_1e6": frac_floor_1e6(diff), "diff_hi_1e6": frac_ceil_1e6(diff),
            "diff_j_lo_1e6": frac_floor_1e6(diff_j_lo),
            "sigma_str": f"[{format_fixed6_int(frac_floor_1e6(sig))}, {format_fixed6_int(frac_ceil_1e6(sig))}]",
            "chi_delta_str": f"[{format_fixed6_int(frac_floor_1e6(cdel))}, {format_fixed6_int(frac_ceil_1e6(cdel))}]",
            "diff_str": f"[{format_fixed6_int(frac_floor_1e6(diff))}, {format_fixed6_int(frac_ceil_1e6(diff))}]",
            "diff_j_lo_str": format_fixed6_int(frac_floor_1e6(diff_j_lo)),
        })

    # TABLE 2: 6 exact rational 1D SU(2) and SU(3) Nf = 2 chiral susceptibility benchmarks
    t2_specs = [
        (2, 4, 3, 2),  # SU(2), Nt=4, m=5/12 (light, chi_ch > 0, chi_disc large!)
        (2, 2, 2, 1),  # SU(2), Nt=2, m=3/4  (intermediate, chi_ch > 0)
        (2, 4, 3, 1),  # SU(2), Nt=4, m=4/3  (heavy, chi_ch < 0!)
        (3, 4, 3, 2),  # SU(3), Nt=4, m=5/12 (light, chi_ch > 0)
        (3, 2, 2, 1),  # SU(3), Nt=2, m=3/4  (intermediate, chi_delta < 0 yet chi_ch > 0 due to chi_disc!)
        (3, 4, 3, 1),  # SU(3), Nt=4, m=4/3  (heavy, chi_ch < 0!)
    ]
    table2 = []
    for idx, (N, Nt, p, q) in enumerate(t2_specs, 1):
        res = exact_1d_nf2(N, Nt, p, q)
        sig, cdel, cch, cdisc = res["sigma"], res["chi_delta"], res["chi_ch"], res["chi_disc"]
        table2.append({
            "row": idx, "N": N, "Nt": Nt, "m": str(res["m"]),
            "c_frac": f"{res['c'].numerator}/{res['c'].denominator}",
            "sigma_frac": f"{sig.numerator}/{sig.denominator}",
            "chi_delta_frac": f"{cdel.numerator}/{cdel.denominator}",
            "chi_ch_frac": f"{cch.numerator}/{cch.denominator}",
            "chi_disc_frac": f"{cdisc.numerator}/{cdisc.denominator}",
            "sigma_lo_1e6": frac_floor_1e6(sig), "sigma_hi_1e6": frac_ceil_1e6(sig),
            "chi_delta_lo_1e6": frac_floor_1e6(cdel), "chi_delta_hi_1e6": frac_ceil_1e6(cdel),
            "chi_ch_lo_1e6": frac_floor_1e6(cch), "chi_ch_hi_1e6": frac_ceil_1e6(cch),
            "chi_disc_lo_1e6": frac_floor_1e6(cdisc), "chi_disc_hi_1e6": frac_ceil_1e6(cdisc),
            "sigma_str": f"[{format_fixed6_int(frac_floor_1e6(sig))}, {format_fixed6_int(frac_ceil_1e6(sig))}]",
            "chi_delta_str": f"[{format_fixed6_int(frac_floor_1e6(cdel))}, {format_fixed6_int(frac_ceil_1e6(cdel))}]",
            "chi_ch_str": f"[{format_fixed6_int(frac_floor_1e6(cch))}, {format_fixed6_int(frac_ceil_1e6(cch))}]",
            "chi_disc_str": f"[{format_fixed6_int(frac_floor_1e6(cdisc))}, {format_fixed6_int(frac_ceil_1e6(cdisc))}]",
        })

    # TABLE 3: 8 certified 4D Bakry-Emery O(m^{-10}) chiral susceptibility sandwich benchmarks
    # N_f = 2 degenerate staggered flavors (except Row 8: SU(2) Nf=2), D=4 (N_mu >= 4):
    #   kappa_QCD = N*(1/2 - 24*gamma) - Nf*(m + 1)/(2*m^2) > 0
    #   B_Sigma^{mid}(m)  = 1024*(m^2 + 8)^2 / (m^6 * (m^2 + 16)^4)   [O(m^{-10})]
    #   B_Sigma^{spec}(m) = 27 / (128 * m^4)
    #   B_Sigma^{orig}(m) = 1 / (2 * m^4)
    #   B_Sigma^*(m)      = min(B_Sigma^{spec}(m), B_Sigma^{mid}(m))
    #   0 <= chi_disc <= Nf * B_Sigma^*(m) / kappa_QCD
    #   chi_delta^{LR}(m) <= <chi_delta> <= chi_ch <= chi_delta^J(m) + Nf * B_Sigma^*(m) / kappa_QCD
    #   where chi_delta^{LR}(m) = -7/(8 m^2) + (16 - m^2)/(8*(m^2 + 16)^2)
    #         chi_delta^J(m)    = (2 - m^2) / (m^2 + 2)^2 < 0  (for all m >= 4/sqrt(5) ~ 1.789!)
    t3_specs = [
        (3, 1, Fraction(2),  Fraction(1, 200)),  # m=2, Nf=1: B_spec wins (2.37x), chi_ch < 0 ALREADY CERTIFIED!
        (3, 2, Fraction(3),  Fraction(1, 200)),  # m=3, Nf=2: B_mid wins (5.94x), chi_ch < 0!
        (3, 2, Fraction(4),  Fraction(1, 200)),  # m=4, Nf=2: 14.2x gain!
        (3, 2, Fraction(6),  Fraction(1, 200)),  # m=6, Nf=2: 66.3x gain!
        (3, 2, Fraction(8),  Fraction(1, 100)),  # m=8, Nf=2: 246.9x gain!
        (3, 2, Fraction(10), Fraction(1, 100)),  # m=10, Nf=2: 731.5x gain!
        (3, 2, Fraction(12), Fraction(1, 100)),  # m=12, Nf=2: 1994.3x gain!
        (2, 2, Fraction(8),  Fraction(1, 100)),  # SU(2), Nf=2, m=8: 246.9x gain!
    ]
    table3 = []
    for idx, (N, Nf, m, gamma) in enumerate(t3_specs, 1):
        m2 = m * m
        kappa = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - Fraction(Nf) * (m + 1) / (2 * m2)
        assert kappa > 0
        b_mid = Fraction(1024) * (m2 + 8)**2 / (m**6 * (m2 + 16)**4)
        b_spec = Fraction(27) / (128 * m**4)
        b_orig = Fraction(1) / (2 * m**4)
        b_star = min(b_mid, b_spec)
        chi_disc_hi = Fraction(Nf) * b_star / kappa
        gain = b_orig / b_star
        assert 5 * m2 >= 16  # m >= 4/sqrt(5) -> exact concavity of h(x) on [0, 16]!
        cdel_lr_lo = -Fraction(7, 8) / m2 + (16 - m2) / (8 * (m2 + 16)**2)
        cdel_j_hi = (2 - m2) / (m2 + 2)**2
        chi_ch_hi = cdel_j_hi + chi_disc_hi
        assert cdel_lr_lo < cdel_j_hi < 0
        assert chi_ch_hi < 0  # STRICT NEGATIVITY OF FULL 4D QCD chi_ch CERTIFIED ON ALL 8 ROWS!
        gain_iv = iv_from_frac(gain)
        table3.append({
            "row": idx, "N": N, "Nf": Nf, "m": str(m), "gamma": str(gamma),
            "kappa_lo_1e6": frac_floor_1e6(kappa),
            "chi_disc_hi_1e12": -((-(chi_disc_hi.numerator * 10**12)) // chi_disc_hi.denominator),
            "chi_ch_lo_1e6": frac_floor_1e6(cdel_lr_lo),
            "chi_ch_hi_1e6": frac_ceil_1e6(chi_ch_hi),
            "gain_lo_1e3": int(mp.floor(iv_lo(gain_iv) * mp.mpf(1000))),
            "kappa_lo_str": format_fixed6_int(frac_floor_1e6(kappa)),
            "chi_disc_hi_sci": format_sci3_outward(iv_hi(iv_from_frac(chi_disc_hi)), "up"),
            "chi_ch_lo_str": format_fixed6_int(frac_floor_1e6(cdel_lr_lo)),
            "chi_ch_hi_str": format_fixed6_int(frac_ceil_1e6(chi_ch_hi)),
            "gain_lo_str": f"{int(mp.floor(iv_lo(gain_iv) * 10)) // 10}.{int(mp.floor(iv_lo(gain_iv) * 10)) % 10}",
            "branch": "spec" if b_spec < b_mid else "mid",
        })

    out = {
        "paper_id": "ARR-2026-722W3HK99G9VXB5F",
        "dps": 140,
        "table1_2d_free": table1,
        "table2_1d_nf2": table2,
        "table3_4d_be": table3,
    }
    (DATA_DIR / "certs_chiral_susceptibility.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    print("=== TABLE 1 (2D Free Staggered Exact Rational Benchmarks) ===")
    for r in table1:
        print(f"R{r['row']:02d} {r['N1']:2d}x{r['N2']} m={r['m']:>3}: Sig={r['sigma_str']} cdel={r['chi_delta_str']} diff={r['diff_str']} (J>={r['diff_j_lo_str']})")
    print("\n=== TABLE 2 (1D SU(2)/SU(3) Nf=2 Exact Rational Chiral Susceptibility Benchmarks) ===")
    for r in table2:
        print(f"R{r['row']:02d} SU({r['N']}) Nt={r['Nt']} m={r['m']:>4}: Sig={r['sigma_str']} cdel={r['chi_delta_str']} cch={r['chi_ch_str']} cdisc={r['chi_disc_str']}")
    print("\n=== TABLE 3 (4D Bakry-Emery O(m^-10) Chiral Susceptibility Sandwich) ===")
    for r in table3:
        print(f"R{r['row']:02d} SU({r['N']}) Nf={r['Nf']} m={r['m']:>2} g={r['gamma']:>5} [{r['branch']:4s}]: kap>={r['kappa_lo_str']} cdisc<={r['chi_disc_hi_sci']} cch in [{r['chi_ch_lo_str']}, {r['chi_ch_hi_str']}] gain>={r['gain_lo_str']}x")


if __name__ == "__main__":
    main()
