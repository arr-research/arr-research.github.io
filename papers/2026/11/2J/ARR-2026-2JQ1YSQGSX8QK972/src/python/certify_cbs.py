"""YM-97: Exact 140-digit purely algebraic & exact-rational certification for
Exact Non-Perturbative Bounds for the Baryon-Strangeness Correlation C_BS
in Lattice QCD (ARR-2026-2JQ1YSQGSX8QK972).

Zero black-box special functions, zero numerical quadrature, zero float() formatting.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-baryon-strangeness-correlation-cbs-bounds")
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


def T_cheb(k: int, x: Fraction) -> Fraction:
    if k == 0:
        return Fraction(1)
    if k == 1:
        return x
    t0, t1 = Fraction(1), x
    for _ in range(2, k + 1):
        t0, t1 = t1, 2 * x * t1 - t0
    return t1


def c_of(m: Fraction, Nt: int) -> Fraction:
    assert Nt % 2 == 0 and Nt >= 4
    return T_cheb(Nt // 2, Fraction(1) + 2 * m * m)


# ---------------------------------------------------------------------------
# Exact 1D SU(3) (2+1)-flavor and (1+1)-flavor C_BS polynomials
# ---------------------------------------------------------------------------
def cbs_1plus1(cu: Fraction, cs: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Exact 1D SU(3) (1+1)-flavor (16 N_ss, 16 N_us, C_BS^{(1+1)} = 1 + N_us/N_ss)."""
    nss16 = (
        8 * cs**2 * cu**2 + 4 * cs**2 * cu - 2 * cs**2
        + 16 * cs * cu**2 + 8 * cs * cu - 4 * cs
        + 36 * cu**3 - 2 * cu**2 - 19 * cu + 10
    )
    nus16 = (
        -8 * cs**2 * cu**2 + 8 * cs**2 * cu + 2 * cs**2
        + 8 * cs * cu**2 - 8 * cs * cu - 2 * cs
        + 2 * cu**2 - 2 * cu - 1
    )
    assert nss16 > 0
    return nss16, nus16, Fraction(1) + nus16 / nss16


def cbs_2plus1(cu: Fraction, cs: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Exact 1D SU(3) (2+1)-flavor (256 N_ss, 256 N_us, C_BS^{(2+1)} = 1 + 2 N_us/N_ss)."""
    nss256 = (
        cs**2 * (256 * cu**5 + 192 * cu**4 - 64 * cu**3 + 48 * cu**2 + 64 * cu - 20)
        + cs * (512 * cu**5 + 384 * cu**4 - 128 * cu**3 + 96 * cu**2 + 128 * cu - 40)
        + 576 * cu**6 - 64 * cu**5 - 320 * cu**4 + 640 * cu**3 + 100 * cu**2 - 244 * cu + 83
    )
    nus256 = (
        cs**2 * (-128 * cu**5 + 192 * cu**4 + 32 * cu**3 - 96 * cu**2 + 16 * cu + 4)
        + cs * (128 * cu**5 - 192 * cu**4 - 32 * cu**3 + 96 * cu**2 - 16 * cu - 4)
        + 32 * cu**5 - 32 * cu**4 - 32 * cu**3 + 16 * cu**2 + 2 * cu - 1
    )
    assert nss256 > 0
    return nss256, nus256, Fraction(1) + 2 * nus256 / nss256


def cbs_2plus1_heavy_s(cu: Fraction) -> Fraction:
    """Exact lim_{cs -> inf} C_BS^{(2+1)}(cu, cs)."""
    num = 3 * (48 * cu**4 - 12 * cu**2 + 8 * cu - 1)
    den = 64 * cu**5 + 48 * cu**4 - 16 * cu**3 + 12 * cu**2 + 16 * cu - 5
    assert den > 0
    return num / den


def cbs_1plus1_heavy_s(cu: Fraction) -> Fraction:
    """Exact lim_{cs -> inf} C_BS^{(1+1)}(cu, cs)."""
    return (6 * cu) / (4 * cu**2 + 2 * cu - 1)


def main() -> None:
    # TABLE 1: 10 exact rational 1D SU(3) (2+1)-flavor C_BS benchmarks across ALL regimes:
    #   Rows 1-4: chiral/light u,d + increasing m_s showing strict monotone rise from 723/733 (< 1),
    #             crossing exact C_BS = 1 at c_s = 3/2, into baryon-enhanced C_BS > 1 (up to 129/119)!
    #   Rows 5-7: degenerate Nf=3 diagonal m_u = m_s showing unconditional C_BS < 1 (kaon suppression -> 0)!
    #   Rows 8-10: non-degenerate intermediate/heavy quarks showing C_BS < 1 and comparison with (1+1)-flavor!
    t1_specs = [
        ("m", Fraction(0),     Fraction(0),    4),  # chiral SU(3) exact 723/733 < 1
        ("c", Fraction(1),     Fraction(3, 2), 0),  # EXACT rational crossing c_u=1, c_s=3/2 -> C_BS == 1!
        ("m", Fraction(0),     Fraction(1, 2), 4),  # c_u=1, c_s=7/2 -> C_BS > 1 (baryon!)
        ("m", Fraction(0),     Fraction(1),    4),  # c_u=1, c_s=17  -> C_BS > 1 (approaching 129/119!)
        ("m", Fraction(1, 10), Fraction(1),    4),  # light non-zero m_u=1/10, m_s=1 -> STILL C_BS > 1!
        ("m", Fraction(1, 4),  Fraction(1, 4), 4),  # degenerate Nf=3 m=1/4 -> C_BS < 1
        ("m", Fraction(1, 2),  Fraction(1, 2), 4),  # degenerate Nf=3 m=1/2 -> C_BS < 1
        ("m", Fraction(1),     Fraction(1),    4),  # degenerate Nf=3 m=1 -> strong kaon suppression!
        ("m", Fraction(1, 2),  Fraction(1),    4),  # non-degenerate heavy-ish -> C_BS < 1
        ("m", Fraction(1, 2),  Fraction(1),    6),  # Nt=6 non-degenerate -> C_BS < 1
    ]
    table1 = []
    for idx, (mode, a, b, Nt) in enumerate(t1_specs, 1):
        if mode == "m":
            cu, cs = c_of(a, Nt), c_of(b, Nt)
            label = f"({a}, {b}, {Nt})"
        else:
            cu, cs = a, b
            label = f"c=({cu}, {cs})"
        _, _, c21 = cbs_2plus1(cu, cs)
        _, _, c11 = cbs_1plus1(cu, cs)
        assert c21 > 0 and c11 > 0
        if mode == "c" and cu == 1 and cs == Fraction(3, 2):
            assert c21 == Fraction(1)
        regime = "exact (=1)" if c21 == 1 else ("baryon (>1)" if c21 > 1 else "kaon (<1)")
        table1.append({
            "row": idx, "spec": label, "cu_frac": f"{cu.numerator}/{cu.denominator}",
            "cs_frac": f"{cs.numerator}/{cs.denominator}",
            "cbs21_frac": f"{c21.numerator}/{c21.denominator}",
            "cbs11_frac": f"{c11.numerator}/{c11.denominator}",
            "cbs21_lo_1e6": frac_floor_1e6(c21), "cbs21_hi_1e6": frac_ceil_1e6(c21),
            "cbs11_lo_1e6": frac_floor_1e6(c11), "cbs11_hi_1e6": frac_ceil_1e6(c11),
            "cbs21_str": f"[{format_fixed6_int(frac_floor_1e6(c21))}, {format_fixed6_int(frac_ceil_1e6(c21))}]",
            "cbs11_str": f"[{format_fixed6_int(frac_floor_1e6(c11))}, {format_fixed6_int(frac_ceil_1e6(c11))}]",
            "regime": regime,
        })

    # TABLE 2: 6 exact rational heavy-strange limit (c_s -> inf) benchmarks comparing
    # lim_{c_s->inf} C_BS^{(2+1)}(c_u, c_s) vs lim_{c_s->inf} C_BS^{(1+1)}(c_u, c_s)
    t2_cus = [
        Fraction(1),         # chiral light: 129/119 vs 6/5 = 1.200000
        Fraction(11, 10),    # near-chiral: > 1 in both!
        Fraction(5, 4),      # flavor-number sign split: > 1 in (2+1), < 1 in (1+1)!
        Fraction(3, 2),      # intermediate: < 1 in both
        Fraction(2),         # moderately heavy: < 1 in both
        Fraction(5),         # heavy light-quark: ~ 9/(4 cu) vs 3/(2 cu)
    ]
    table2 = []
    for idx, cu in enumerate(t2_cus, 1):
        c21_inf = cbs_2plus1_heavy_s(cu)
        c11_inf = cbs_1plus1_heavy_s(cu)
        assert c21_inf > 0 and c11_inf > 0
        table2.append({
            "row": idx, "cu": str(cu),
            "c21_inf_frac": f"{c21_inf.numerator}/{c21_inf.denominator}",
            "c11_inf_frac": f"{c11_inf.numerator}/{c11_inf.denominator}",
            "c21_inf_lo_1e6": frac_floor_1e6(c21_inf), "c21_inf_hi_1e6": frac_ceil_1e6(c21_inf),
            "c11_inf_lo_1e6": frac_floor_1e6(c11_inf), "c11_inf_hi_1e6": frac_ceil_1e6(c11_inf),
            "c21_inf_str": f"[{format_fixed6_int(frac_floor_1e6(c21_inf))}, {format_fixed6_int(frac_ceil_1e6(c21_inf))}]",
            "c11_inf_str": f"[{format_fixed6_int(frac_floor_1e6(c11_inf))}, {format_fixed6_int(frac_ceil_1e6(c11_inf))}]",
            "sign21": "> 1" if c21_inf > 1 else "< 1",
            "sign11": "> 1" if c11_inf > 1 else "< 1",
        })

    # TABLE 3: 8 certified 4D dynamical (2+1)-flavor Bakry-Emery bounds:
    #   kappa_{2+1} = N*(1/2 - 24*gamma) - (m_u + 1)/m_u^2 - (m_s + 1)/(2 m_s^2) > 0
    #   |-3 chi_BS - chi_ss| = 2|chi_us| <= 4352 / (kappa_{2+1} m_u^2 m_s^2 (m_u^2+16)(m_s^2+16))
    #   0 <= <chi_s^{conn}> - chi_ss     <= 2176 / (kappa_{2+1} m_s^4 (m_s^2+16)^2)
    #   NV Var(Delta Sigma_{us})         <= 2*(B_Sigma^*(m_u) + B_Sigma^*(m_s)) / kappa_{2+1}  [O(m^{-10})!!]
    #   Gain compares O(m^{-10}) midpoint Delta Sigma_{us} variance ceiling vs classic (m_u^{-4}+m_s^{-4})/kappa!
    t3_specs = [
        (3, Fraction(4),  Fraction(4),  Fraction(1, 200)),
        (3, Fraction(4),  Fraction(6),  Fraction(1, 200)),
        (3, Fraction(4),  Fraction(8),  Fraction(1, 200)),
        (3, Fraction(6),  Fraction(8),  Fraction(1, 200)),
        (3, Fraction(6),  Fraction(12), Fraction(1, 200)),
        (3, Fraction(8),  Fraction(12), Fraction(1, 100)),
        (3, Fraction(10), Fraction(12), Fraction(1, 100)),
        (2, Fraction(6),  Fraction(8),  Fraction(1, 100)),
    ]
    table3 = []
    for idx, (N, mu, ms, gamma) in enumerate(t3_specs, 1):
        kappa = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - (mu + 1) / (mu * mu) - (ms + 1) / (2 * ms * ms)
        assert kappa > 0
        dev_bs_hi = Fraction(4352) / (kappa * mu**2 * ms**2 * (mu**2 + 16) * (ms**2 + 16))
        s_gap_hi = Fraction(2176) / (kappa * ms**4 * (ms**2 + 16)**2)
        def b_star(m: Fraction) -> Fraction:
            m2 = m * m
            return min(Fraction(27) / (128 * m**4), Fraction(1024) * (m2 + 8)**2 / (m**6 * (m2 + 16)**4))
        var_dsig_mid = 2 * (b_star(mu) + b_star(ms)) / kappa
        var_dsig_classic = (Fraction(1) / mu**4 + Fraction(1) / ms**4) / kappa
        gain_dsig = var_dsig_classic / var_dsig_mid
        gain_iv = iv_from_frac(gain_dsig)
        table3.append({
            "row": idx, "N": N, "m_u": str(mu), "m_s": str(ms), "gamma": str(gamma),
            "kappa_lo_1e6": frac_floor_1e6(kappa),
            "dev_bs_hi_1e12": -((-(dev_bs_hi.numerator * 10**12)) // dev_bs_hi.denominator),
            "s_gap_hi_1e12": -((-(s_gap_hi.numerator * 10**12)) // s_gap_hi.denominator),
            "var_dsig_hi_1e12": -((-(var_dsig_mid.numerator * 10**12)) // var_dsig_mid.denominator),
            "gain_lo_1e3": int(mp.floor(iv_lo(gain_iv) * mp.mpf(1000))),
            "kappa_lo_str": format_fixed6_int(frac_floor_1e6(kappa)),
            "dev_bs_hi_sci": format_sci3_outward(iv_hi(iv_from_frac(dev_bs_hi)), "up"),
            "s_gap_hi_sci": format_sci3_outward(iv_hi(iv_from_frac(s_gap_hi)), "up"),
            "var_dsig_hi_sci": format_sci3_outward(iv_hi(iv_from_frac(var_dsig_mid)), "up"),
            "gain_lo_str": f"{int(mp.floor(iv_lo(gain_iv) * 10)) // 10}.{int(mp.floor(iv_lo(gain_iv) * 10)) % 10}",
        })

    out = {
        "paper_id": "ARR-2026-2JQ1YSQGSX8QK972",
        "dps": 140,
        "table1_1d_cbs": table1,
        "table2_heavy_s_limit": table2,
        "table3_4d_be_2p1": table3,
    }
    (DATA_DIR / "certs_cbs.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (1D SU(3) (2+1)-Flavor vs (1+1)-Flavor C_BS Benchmarks) ===")
    for r in table1:
        print(f"R{r['row']:02d} {r['spec']:>14}: C21={r['cbs21_str']} C11={r['cbs11_str']} ({r['regime']})")
    print("\n=== TABLE 2 (Heavy-Strange Limit c_s -> inf of C_BS) ===")
    for r in table2:
        print(f"R{r['row']:02d} cu={r['cu']:>5}: C21_inf={r['c21_inf_str']} ({r['sign21']}) C11_inf={r['c11_inf_str']} ({r['sign11']})")
    print("\n=== TABLE 3 (4D Dynamical (2+1)-Flavor Bakry-Emery Bounds) ===")
    for r in table3:
        print(f"R{r['row']:02d} SU({r['N']}) ({r['m_u']:>2},{r['m_s']:>2}) g={r['gamma']:>5}: kap>={r['kappa_lo_str']} |-3xBS-xss|<={r['dev_bs_hi_sci']} s_gap<={r['s_gap_hi_sci']} Var(dS)<={r['var_dsig_hi_sci']} (gain>={r['gain_lo_str']}x)")


if __name__ == "__main__":
    main()
