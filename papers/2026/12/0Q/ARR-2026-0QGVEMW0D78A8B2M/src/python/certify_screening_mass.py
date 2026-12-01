"""YM-98: Exact 140-digit purely algebraic & exact-rational certification for
Exact Non-Perturbative Bounds for Finite-Temperature Spatial Screening Correlators
and Thermal Screening Masses in Lattice QCD (ARR-2026-0QGVEMW0D78A8B2M).

Zero black-box special functions, zero numerical quadrature, zero float() formatting.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-thermal-screening-mass-spatial-correlator-bounds")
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
# Purely algebraic 140-digit interval elementary functions (ZERO black-box!)
# ---------------------------------------------------------------------------
def atan_small_iv(x: mp.iv.mpf, terms: int = 160) -> mp.iv.mpf:
    """Certified interval arctan(x) for |x| <= 1/4 via alternating Taylor series."""
    s = mp.iv.mpf(0)
    x2 = x * x
    p = x
    for k in range(terms):
        term = p / mp.iv.mpf(2 * k + 1)
        s = s + term if k % 2 == 0 else s - term
        p = p * x2
    rem = iv_hi(abs(p)) / mp.mpf(2 * terms + 1)
    return s + mp.iv.mpf([-rem, rem])


def pi_iv() -> mp.iv.mpf:
    """Certified 140-digit pi via Machin's formula: pi = 16 atan(1/5) - 4 atan(1/239)."""
    return mp.iv.mpf(16) * atan_small_iv(mp.iv.mpf(1) / 5) - mp.iv.mpf(4) * atan_small_iv(mp.iv.mpf(1) / 239)


def sin_iv(x: mp.iv.mpf, terms: int = 80) -> mp.iv.mpf:
    """Certified interval sin(x) for |x| <= pi via Taylor series with rigorous Lagrange remainder."""
    s = mp.iv.mpf(0)
    x2 = x * x
    p = x
    fact = mp.iv.mpf(1)
    for k in range(terms):
        if k > 0:
            p = p * x2
            fact = fact * mp.iv.mpf((2 * k) * (2 * k + 1))
        term = p / fact
        s = s + term if k % 2 == 0 else s - term
    rem = iv_hi(abs(p * x2)) / iv_lo(fact * mp.iv.mpf((2 * terms) * (2 * terms + 1)))
    return s + mp.iv.mpf([-rem, rem])


def ln_iv(y: mp.iv.mpf, terms: int = 180) -> mp.iv.mpf:
    """Certified interval ln(y) for y > 0 via halving/squaring reduction to u = (v-1)/(v+1), |u| <= 1/3."""
    assert iv_lo(y) > 0
    # Reduce v = y * 2^(-k) into [0.75, 1.5], then atanh series ln(v) = 2 sum u^{2n+1}/(2n+1)
    # First compute ln(2) via ln(2) = 2 atanh(1/3)
    def ln_near1(v: mp.iv.mpf) -> mp.iv.mpf:
        u = (v - 1) / (v + 1)
        u2 = u * u
        p = u
        s = mp.iv.mpf(0)
        for k in range(terms):
            s = s + p / mp.iv.mpf(2 * k + 1)
            p = p * u2
        u_hi = iv_hi(abs(u))
        rem = mp.mpf(2) * (u_hi ** (2 * terms + 1)) / (mp.mpf(2 * terms + 1) * (mp.mpf(1) - u_hi * u_hi))
        return mp.iv.mpf(2) * s + mp.iv.mpf([-rem, rem])

    ln2 = ln_near1(mp.iv.mpf(2))
    k = 0
    v = y
    while iv_lo(v) > mp.mpf("1.5"):
        v = v / 2
        k += 1
    while iv_hi(v) < mp.mpf("0.75"):
        v = v * 2
        k -= 1
    return ln_near1(v) + mp.iv.mpf(k) * ln2


def arcsinh_iv(x: mp.iv.mpf) -> mp.iv.mpf:
    """Certified interval arcsinh(x) = ln(x + sqrt(1 + x^2)) for x >= 0."""
    return ln_iv(x + mp.iv.sqrt(mp.iv.mpf(1) + x * x))


# ---------------------------------------------------------------------------
# Exact rational Chebyshev spatial screening propagator (Nz = 4K)
# ---------------------------------------------------------------------------
def TU_val(n: int, x: Fraction) -> tuple[Fraction, Fraction]:
    if n < 0:
        return Fraction(0), Fraction(0)
    if n == 0:
        return Fraction(1), Fraction(1)
    t0, t1 = Fraction(1), x
    u0, u1 = Fraction(1), 2 * x
    for _ in range(2, n + 1):
        t0, t1 = t1, 2 * x * t1 - t0
        u0, u1 = u1, 2 * x * u1 - u0
    return t1, u1


def scr_1d_exact(Nz: int, z: int, a: Fraction) -> Fraction:
    """Exact rational (1/Nz) sum_{kz} (a |A(z)|^2 + |B(z)|^2) for Nz = 4K and rational a > 0."""
    assert Nz % 4 == 0 and a > 0
    K = Nz // 4
    x = Fraction(1) + 2 * a
    _, UK1 = TU_val(K - 1, x)

    def A_even(j: int) -> Fraction:
        T, _ = TU_val(abs(K - j), x)
        return T / (2 * a * (1 + a) * UK1)

    if z % 2 == 0:
        A = A_even(z // 2)
        return a * A * A
    j = z // 2
    B = (A_even(j + 1) - A_even(j)) / 2
    return B * B


# Exact rational temporal Matsubara sin^2(p_t) spectra:
#   (Nt, sector_q) -> list of (sin^2(p_t), multiplicity)
TEMP_SPECTRA: dict[tuple[int, int], list[tuple[Fraction, int]]] = {
    (2, 0): [(Fraction(1), 2)],                                   # trivial center q=0: sin^2(pi/2)=1
    (2, 1): [(Fraction(1, 4), 2)],                                # Z_3 center q=+-1 (SU(3)): sin^2(5pi/6)=1/4
    (4, 0): [(Fraction(1, 2), 4)],                                # trivial center q=0: sin^2(pi/4)=1/2
    (6, 0): [(Fraction(1, 4), 4), (Fraction(1), 2)],              # trivial center q=0: sin^2(pi/6)=1/4, sin^2(pi/2)=1
}

# Exact rational transverse spatial sin^2(2*pi*k/Nx) spectra:
SPAT_SPECTRA: dict[int, list[tuple[Fraction, int]]] = {
    1: [(Fraction(0), 1)],                                        # 2D (no extra transverse spatial axis)
    4: [(Fraction(0), 2), (Fraction(1), 2)],                      # 3D with Nx=4
    6: [(Fraction(0), 2), (Fraction(3, 4), 4)],                   # 3D with Nx=6
}


def free_screening_exact(Nx: int, Nz: int, Nt: int, q_sec: int, m: Fraction, z: int) -> Fraction:
    """Exact rational 2D (Nx=1) or 3D (Nx in {4,6}) spatial screening correlator C_pi^{scr}(z)."""
    assert Nx in SPAT_SPECTRA and (Nt, q_sec) in TEMP_SPECTRA
    m2 = m * m
    total = Fraction(0)
    for sx2, mx in SPAT_SPECTRA[Nx]:
        for st2, mt in TEMP_SPECTRA[(Nt, q_sec)]:
            total += mx * mt * scr_1d_exact(Nz, z, m2 + sx2 + st2)
    return total / (Nx * Nt)


def main() -> None:
    PI = pi_iv()

    # TABLE 1: 10 exact rational 2D & 3D spatial screening correlator benchmarks (INCLUDING m = 0 CHIRAL LIMIT!)
    # Spec: (Nx, Nz, Nt, q_sec, m, z) -> computes C(z), C(z+1), m_eff(z->z+1) = ln(C(z)/C(z+1)), and Matsubara floor!
    t1_specs = [
        (1, 12, 4, 0, Fraction(0),    2),  # 2D chiral limit m=0, Nt=4 (trivial center)
        (1, 16, 4, 0, Fraction(0),    4),  # 2D chiral limit m=0, Nt=4, z=4 (tight convergence to 1.3170!)
        (1, 12, 6, 0, Fraction(0),    2),  # 2D chiral limit m=0, Nt=6
        (4, 12, 4, 0, Fraction(0),    2),  # 3D chiral limit m=0, 4x12x4
        (1, 12, 2, 0, Fraction(0),    2),  # 2D chiral limit m=0, Nt=2, trivial center q=0 (floor 2 arcsinh(1) = 1.7627)
        (1, 12, 2, 1, Fraction(0),    2),  # 2D chiral limit m=0, Nt=2, Z_3 center q=+-1 (floor 2 arcsinh(1/2) = 0.9624!)
        (4, 12, 2, 1, Fraction(0),    2),  # 3D chiral limit m=0, Nt=2, Z_3 center q=+-1
        (1, 12, 4, 0, Fraction(1, 2), 2),  # 2D massive m=1/2, Nt=4
        (4, 12, 4, 0, Fraction(1, 2), 2),  # 3D massive m=1/2, 4x12x4
        (6, 12, 6, 0, Fraction(1),    2),  # 3D massive m=1, 6x12x6
    ]
    table1 = []
    for idx, (Nx, Nz, Nt, q_sec, m, z) in enumerate(t1_specs, 1):
        cz = free_screening_exact(Nx, Nz, Nt, q_sec, m, z)
        cz1 = free_screening_exact(Nx, Nz, Nt, q_sec, m, z + 1)
        assert cz > cz1 > 0
        meff_iv = ln_iv(iv_from_frac(cz) / iv_from_frac(cz1))
        wmin2 = min(st2 for st2, _ in TEMP_SPECTRA[(Nt, q_sec)])
        floor_iv = mp.iv.mpf(2) * arcsinh_iv(mp.iv.sqrt(iv_from_frac(m * m + wmin2)))
        assert iv_lo(meff_iv) >= iv_hi(floor_iv)
        dim_lbl = f"{Nz}x{Nt}" if Nx == 1 else f"{Nx}x{Nz}x{Nt}"
        sec_lbl = "q=0" if q_sec == 0 else "Z3"
        table1.append({
            "row": idx, "geom": dim_lbl, "Nx": Nx, "Nz": Nz, "Nt": Nt, "q_sec": q_sec, "sec": sec_lbl,
            "m": str(m), "z": z,
            "cz_frac": f"{cz.numerator}/{cz.denominator}",
            "cz_lo_1e6": frac_floor_1e6(cz), "cz_hi_1e6": frac_ceil_1e6(cz),
            "meff_lo_1e6": int(mp.floor(iv_lo(meff_iv) * 1_000_000)),
            "meff_hi_1e6": int(mp.ceil(iv_hi(meff_iv) * 1_000_000)),
            "floor_lo_1e6": int(mp.floor(iv_lo(floor_iv) * 1_000_000)),
            "cz_str": f"[{format_fixed6_int(frac_floor_1e6(cz))}, {format_fixed6_int(frac_ceil_1e6(cz))}]",
            "meff_str": f"[{format_fixed6_int(int(mp.floor(iv_lo(meff_iv) * 1_000_000)))}, {format_fixed6_int(int(mp.ceil(iv_hi(meff_iv) * 1_000_000)))}]",
            "floor_str": format_fixed6_int(int(mp.floor(iv_lo(floor_iv) * 1_000_000))),
        })

    # TABLE 2: 6 certified 140-digit SU(3) Matsubara screening-mass floor benchmarks comparing
    # trivial deconfined center q = 0 (omega_min = sin(pi/Nt)) vs Z_3 center q = +-1 (omega_min = sin(pi/(3 Nt)))!
    t2_specs = [
        (4, Fraction(0)),
        (6, Fraction(0)),
        (8, Fraction(0)),
        (12, Fraction(0)),
        (4, Fraction(1, 2)),
        (6, Fraction(1, 2)),
    ]
    table2 = []
    for idx, (Nt, m) in enumerate(t2_specs, 1):
        w0 = sin_iv(PI / mp.iv.mpf(Nt))
        w1 = sin_iv(PI / mp.iv.mpf(3 * Nt))
        m2_iv = iv_from_frac(m * m)
        m0_iv = mp.iv.mpf(2) * arcsinh_iv(mp.iv.sqrt(m2_iv + w0 * w0))
        m1_iv = mp.iv.mpf(2) * arcsinh_iv(mp.iv.sqrt(m2_iv + w1 * w1))
        ratio_iv = m0_iv / m1_iv
        assert iv_lo(m0_iv) > iv_hi(m1_iv) > 0
        table2.append({
            "row": idx, "Nt": Nt, "m": str(m),
            "m0_lo_1e6": int(mp.floor(iv_lo(m0_iv) * 1_000_000)),
            "m0_hi_1e6": int(mp.ceil(iv_hi(m0_iv) * 1_000_000)),
            "m1_lo_1e6": int(mp.floor(iv_lo(m1_iv) * 1_000_000)),
            "m1_hi_1e6": int(mp.ceil(iv_hi(m1_iv) * 1_000_000)),
            "ratio_lo_1e6": int(mp.floor(iv_lo(ratio_iv) * 1_000_000)),
            "ratio_hi_1e6": int(mp.ceil(iv_hi(ratio_iv) * 1_000_000)),
            "m0_str": f"[{format_fixed6_int(int(mp.floor(iv_lo(m0_iv) * 1_000_000)))}, {format_fixed6_int(int(mp.ceil(iv_hi(m0_iv) * 1_000_000)))}]",
            "m1_str": f"[{format_fixed6_int(int(mp.floor(iv_lo(m1_iv) * 1_000_000)))}, {format_fixed6_int(int(mp.ceil(iv_hi(m1_iv) * 1_000_000)))}]",
            "ratio_str": f"[{format_fixed6_int(int(mp.floor(iv_lo(ratio_iv) * 1_000_000)))}, {format_fixed6_int(int(mp.ceil(iv_hi(ratio_iv) * 1_000_000)))}]",
        })

    # TABLE 3: 8 certified 4D dynamical Bakry-Emery 4 arcsinh(m) spatial-screening concentration benchmarks
    # Purely algebraic optimization over rational grid s = (k/40) * m (1 <= k <= 39):
    #   r = sqrt(1 + s^2), E = r + s = e^alpha, coth(alpha) = r/s
    #   B_scr(m, z; s) = 2 * (1 + 2 * E^2) * (2*z + r/s)^2 / ((m - s)^6 * E^(4*z))
    #   (valid uniformly on every finite even periodic torus T_{Nz} for all 1 <= d(z) <= Nz/2,
    #    using (E^2 - 1)(r/s) = 2*r*E > 2 to dominate d_* = d(z)+1 by e^{-alpha(d(z)-1)}(2*d(z) + r/s)!)
    #   B_scr^{naive}(m) = 2 / m^6
    #   kappa_QCD = N*(1/2 - 24*gamma) - Nf*(m + 1)/(2*m^2) > 0
    #   NV Var_QCD(C_pi^{scr}(z)) <= B_scr^*(m, z) / kappa_QCD
    t3_specs = [
        (3, 2, Fraction(2), 4, Fraction(1, 200)),
        (3, 2, Fraction(2), 5, Fraction(1, 200)),
        (3, 2, Fraction(3), 4, Fraction(1, 200)),
        (3, 2, Fraction(4), 4, Fraction(1, 200)),
        (3, 2, Fraction(4), 6, Fraction(1, 200)),
        (3, 2, Fraction(6), 4, Fraction(1, 100)),
        (3, 2, Fraction(6), 6, Fraction(1, 100)),
        (2, 2, Fraction(4), 6, Fraction(1, 100)),
    ]
    table3 = []
    for idx, (N, Nf, m, z, gamma) in enumerate(t3_specs, 1):
        kappa = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - Fraction(Nf) * (m + 1) / (2 * m * m)
        assert kappa > 0
        m_iv = iv_from_frac(m)
        kap_iv = iv_from_frac(kappa)
        best_k = 1
        best_B_iv = None
        for k in range(1, 40):
            s_iv = iv_from_frac(Fraction(k, 40) * m)
            r_iv = mp.iv.sqrt(mp.iv.mpf(1) + s_iv * s_iv)
            E_iv = r_iv + s_iv
            coth_iv = r_iv / s_iv
            B_iv = (
                mp.iv.mpf(2) * (mp.iv.mpf(1) + mp.iv.mpf(2) * E_iv * E_iv)
                * (mp.iv.mpf(2 * z) + coth_iv) ** 2
                / (((m_iv - s_iv) ** 6) * (E_iv ** (4 * z)))
            )
            if best_B_iv is None or iv_hi(B_iv) < iv_hi(best_B_iv):
                best_B_iv = B_iv
                best_k = k
        assert best_B_iv is not None
        var_hi_iv = best_B_iv / kap_iv
        b_naive_iv = mp.iv.mpf(2) / (m_iv ** 6)
        gain_iv = b_naive_iv / best_B_iv
        assert iv_lo(gain_iv) > mp.mpf(1)
        log10_gain_lo_1e3 = int(mp.floor(iv_lo(ln_iv(gain_iv) / ln_iv(mp.iv.mpf(10))) * 1000))
        table3.append({
            "row": idx, "N": N, "Nf": Nf, "m": str(m), "z": z, "gamma": str(gamma), "best_k": best_k,
            "kappa_lo_1e6": frac_floor_1e6(kappa),
            "log10_var_hi_1e3": int(mp.ceil(iv_hi(ln_iv(var_hi_iv) / ln_iv(mp.iv.mpf(10))) * 1000)),
            "log10_gain_lo_1e3": log10_gain_lo_1e3,
            "kappa_lo_str": format_fixed6_int(frac_floor_1e6(kappa)),
            "var_hi_sci": format_sci3_outward(iv_hi(var_hi_iv), "up"),
            "gain_lo_sci": format_sci3_outward(iv_lo(gain_iv), "down"),
        })

    out = {
        "paper_id": "ARR-2026-0QGVEMW0D78A8B2M",
        "dps": 140,
        "table1_exact_scr": table1,
        "table2_matsubara_floors": table2,
        "table3_4d_be_scr": table3,
    }
    (DATA_DIR / "certs_screening_mass.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (Exact Rational 2D & 3D Spatial Screening Correlators incl. m=0 Chiral Limit) ===")
    for r in table1:
        print(f"R{r['row']:02d} {r['geom']:>8} {r['sec']:>3} m={r['m']:>3} z={r['z']}: C(z)={r['cz_str']} m_eff={r['meff_str']} >= floor {r['floor_str']}")
    print("\n=== TABLE 2 (SU(3) Matsubara Chiral/Massive Screening Mass Floors: q=0 vs Z_3) ===")
    for r in table2:
        print(f"R{r['row']:02d} Nt={r['Nt']:2d} m={r['m']:>3}: M_scr(q=0)={r['m0_str']} M_scr(Z3)={r['m1_str']} ratio={r['ratio_str']}")
    print("\n=== TABLE 3 (4D Bakry-Emery 4 arcsinh(m) Spatial Screening Concentration) ===")
    for r in table3:
        print(f"R{r['row']:02d} SU({r['N']}) m={r['m']} z={r['z']} g={r['gamma']:>5} (k={r['best_k']:2d}): kap>={r['kappa_lo_str']} NV*Var<={r['var_hi_sci']} gain>={r['gain_lo_sci']}x")


if __name__ == "__main__":
    main()
