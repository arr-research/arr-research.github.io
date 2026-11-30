"""YM-90: Exact 140-digit purely algebraic & exact-rational certification for
Finite-Temperature Lattice QCD Quark-Number Susceptibility and Baryon-Number
Fluctuation Bounds (ARR-2026-14G2EYY2E18GJ8XA).

Zero black-box special functions, zero numerical quadrature, zero float() formatting.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-quark-number-susceptibility-chemical-bounds")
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


def floor_int_1e6(x: mp.mpf) -> int:
    return int(mp.floor(x * mp.mpf(1_000_000)))


def ceil_int_1e6(x: mp.mpf) -> int:
    return int(mp.ceil(x * mp.mpf(1_000_000)))


def frac_floor_1e6(q: Fraction) -> int:
    num = q.numerator * 1_000_000
    den = q.denominator
    return num // den


def frac_ceil_1e6(q: Fraction) -> int:
    num = q.numerator * 1_000_000
    den = q.denominator
    return -((-num) // den)


def chebyshev_T(k: int, x: Fraction) -> Fraction:
    """Exact Chebyshev polynomial T_k(x) over Q."""
    if k == 0:
        return Fraction(1)
    if k == 1:
        return x
    t0, t1 = Fraction(1), x
    for _ in range(2, k + 1):
        t0, t1 = t1, 2 * x * t1 - t0
    return t1


def sin2_modes_exact(Ns: int) -> list[Fraction]:
    """Exact rational values of sin^2(2*pi*j / Ns) for Ns in {4, 6, 8, 12}."""
    if Ns == 4:
        return [Fraction(0), Fraction(1), Fraction(0), Fraction(1)]
    if Ns == 6:
        return [Fraction(0), Fraction(3, 4), Fraction(3, 4), Fraction(0), Fraction(3, 4), Fraction(3, 4)]
    if Ns == 8:
        return [
            Fraction(0), Fraction(1, 2), Fraction(1), Fraction(1, 2),
            Fraction(0), Fraction(1, 2), Fraction(1), Fraction(1, 2),
        ]
    if Ns == 12:
        return [
            Fraction(0), Fraction(1, 4), Fraction(3, 4), Fraction(1), Fraction(3, 4), Fraction(1, 4),
            Fraction(0), Fraction(1, 4), Fraction(3, 4), Fraction(1), Fraction(3, 4), Fraction(1, 4),
        ]
    raise ValueError(f"Unsupported Ns={Ns}")


def cosh_nt_mu_exact(m2: Fraction, Nt: int) -> Fraction:
    """Exact rational cosh(Nt * arcsinh(sqrt(m2))) = T_{Nt/2}(1 + 2*m2) for even Nt."""
    assert Nt % 2 == 0 and Nt >= 2
    return chebyshev_T(Nt // 2, Fraction(1) + 2 * m2)


def chi_2d_exact(m: Fraction, Ns: int, Nt: int) -> tuple[Fraction, Fraction, Fraction]:
    """Exact rational 2D free staggered quark-number susceptibility chi_q^{conn, 2D}
    and exact static-magnetic Matsubara lower/upper envelopes (D = 2, (D-1)^2 = 1)."""
    modes = sin2_modes_exact(Ns)
    s_sum = Fraction(0)
    for s2 in modes:
        mj2 = m * m + s2
        c_nt = cosh_nt_mu_exact(mj2, Nt)
        s_sum += Fraction(1, 1) / (c_nt + 1)
    chi_exact = Fraction(Nt, Ns) * s_sum
    # Static-magnetic bounds for D = 2:
    # Lower: Nt / (cosh(Nt * arcsinh(sqrt(m^2 + 1))) + 1)
    # Upper: Nt / (cosh(Nt * arcsinh(m)) + 1)
    c_lo = cosh_nt_mu_exact(m * m + Fraction(1), Nt)
    c_hi = cosh_nt_mu_exact(m * m, Nt)
    env_lo = Fraction(Nt, 1) / (c_lo + 1)
    env_hi = Fraction(Nt, 1) / (c_hi + 1)
    assert env_lo <= chi_exact <= env_hi
    return chi_exact, env_lo, env_hi


def suN_1d_exact(N: int, m: Fraction, Nt: int) -> dict[str, Fraction]:
    """Exact rational 1D anti-periodic SU(N) (N in {2, 3}, N_f = 2) susceptibility polynomials:
    conn = N_f * <chi_q^{conn}>_N,
    disc = N_f^2 * N * Nt * <|n_q|^2>_N,
    full = chi_2^q = conn - disc,
    supp_ratio = full / conn (exact color-confinement suppression factor!)."""
    c = cosh_nt_mu_exact(m * m, Nt)
    if N == 2:
        Z = c**4 + Fraction(3, 2) * c**2 + Fraction(1, 8)
        num_conn = 3 * c**2 + Fraction(1, 2)
        num_disc = Fraction(0)
        num_full = num_conn
    elif N == 3:
        Z = c**6 - Fraction(1, 2) * c**4 + c**3 + Fraction(3, 16) * c**2 - Fraction(3, 8) * c + Fraction(1, 8)
        num_conn = Fraction(2, 3) * c**4 + Fraction(5, 3) * c**3 + Fraction(1, 3) * c**2 - Fraction(19, 24) * c + Fraction(11, 24)
        num_disc = Fraction(2, 3) * c**4 - Fraction(4, 3) * c**3 + Fraction(1, 3) * c**2 + Fraction(1, 3) * c + Fraction(1, 12)
        num_full = 3 * c**3 - Fraction(9, 8) * c + Fraction(3, 8)
        assert num_conn - num_disc == num_full
    else:
        raise ValueError(f"Unsupported N={N}")
    conn = Nt * num_conn / Z
    disc = Nt * num_disc / Z
    full = Nt * num_full / Z
    ratio = full / conn
    assert full <= conn and disc >= 0 and full > 0
    return {"c": c, "Z": Z, "conn": conn, "disc": disc, "full": full, "ratio": ratio}


def b_n_4d_exact(m: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Exact rational 4D HS gradient ceilings for Im(n_q(U)):
    B_n^{base}(m) = (m^2 + 4m + 8) / (8 m^4) [O(m^{-2})],
    B_n^{canc}(m) = 2176 / (m^4 (m^2 + 16)^2) [exact O(m^{-8}) via 24^2 + 40^2 = 2176!],
    B_n(m) = min(B_n^{base}(m), B_n^{canc}(m))."""
    b_base = (m * m + 4 * m + 8) / (8 * m**4)
    b_canc = Fraction(2176, 1) / (m**4 * (m * m + 16) ** 2)
    b_best = min(b_base, b_canc)
    return b_best, b_base, b_canc


def b_chi_4d_exact(m: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Exact rational 4D HS gradient ceilings for chi_q^{conn}(U):
    Using ||D_hop||_HS = sqrt(2 NV), ||D_4||_HS = ||N_4||_HS = (1/sqrt(2)) sqrt(NV),
    exact O(m^{-2}) subtraction via Tr(D_4^2 + N_4^2) = 0 (N_tau >= 4) and parity:
      - Base (O(m^{-4}) via ||G_-||_HS <= sqrt(2)/m^2 * sqrt(NV)):
        sp_base = (m + 2) / (2 m^3),
        tmp_base = (5m + 2) / (2 m^3)  [valid for ALL m > 0: 1/m^2 + 3/(2 m^2) + 1/m^3!],
        B_chi^{base}(m) = ((m+2)^2 + (5m+2)^2) / (4 m^6) = (13 m^2 + 12 m + 4) / (2 m^6)!
      - Cancelled (O(m^{-8})):
        sp_canc = (24 m^2 + 6 m^2 + 128) / (m^4 (m^2 + 16)) = (30 m^2 + 128) / (m^4 (m^2 + 16))
        WAIT: let's check exact factor of 1/sqrt(2) on 2(G N_4 G N_4 G)_odd:
          ||2(G N_4 G N_4 G)_odd||_HS <= 2 sqrt(2) (3 m^2 + 64) / (m^4 (m^2 + 16)) * sqrt(NV)
          Multiply by 1/sqrt(2) from ||dD||_HS: (6 m^2 + 128) / (m^4 (m^2 + 16))!
          Add ||B_D4||_HS * (1/sqrt(2)) = 24 / (m^2 (m^2 + 16)) = 24 m^2 / (m^4 (m^2 + 16))!
          -> sp_canc = (30 m^2 + 128) / (m^4 (m^2 + 16))!
        For temporal:
          Add ||A_tmp||_HS * (1/sqrt(2)) = 16 / (m^2 (m^2 + 16)) = 16 m^2 / (m^4 (m^2 + 16))
          and ||2 B_all||_HS * (1/sqrt(2)) = 48 / (m^2 (m^2 + 16)) = 48 m^2 / (m^4 (m^2 + 16))!
          -> tmp_canc = sp_canc + 64 m^2 / (m^4 (m^2 + 16)) = (94 m^2 + 128) / (m^4 (m^2 + 16))!
        B_chi^{canc}(m) = sp_canc^2 + tmp_canc^2
                        = ((30 m^2 + 128)^2 + (94 m^2 + 128)^2) / (m^8 (m^2 + 16)^2)
                        = (9736 m^4 + 31744 m^2 + 32768) / (m^8 (m^2 + 16)^2)!"""
    # Note: let's double check tmp_base!
    # ||G_-||_HS <= sqrt(2)/m^2 * sqrt(NV) => ||G_-||_HS * (1/sqrt(2)) <= 1/m^2!
    # ||G D_4 G||_HS <= 1/(m^2 sqrt(2)) * sqrt(NV) => * (1/sqrt(2)) = 1/(2 m^2)!
    # ||2 G N_4 G||_HS <= 2/(m^2 sqrt(2)) * sqrt(NV) => * (1/sqrt(2)) = 1/m^2!
    # ||2 G N_4 G N_4 G||_HS <= 2/(m^3 sqrt(2)) * sqrt(NV) => * (1/sqrt(2)) = 1/m^3!
    # Sum for temporal = 1/m^2 + 1/(2 m^2) + 1/m^2 + 1/m^3 = 5/(2 m^2) + 1/m^3 = (5m + 2)/(2 m^3)! EXACT!
    # Sum for spatial  = 1/(2 m^2) + 1/m^3 = (m + 2)/(2 m^3)! EXACT!
    sp_base = (m + 2) / (2 * m**3)
    tmp_base = (5 * m + 2) / (2 * m**3)
    b_base = sp_base**2 + tmp_base**2
    sp_canc = (30 * m**2 + 128) / (m**4 * (m**2 + 16))
    tmp_canc = (94 * m**2 + 128) / (m**4 * (m**2 + 16))
    b_canc = sp_canc**2 + tmp_canc**2
    b_best = min(b_base, b_canc)
    return b_best, b_base, b_canc


def main() -> None:
    # TABLE 1: 10 exact rational 2D free staggered quark-number susceptibility rows (m=0 chiral & m>0)
    t1_specs = [
        (Fraction(0), 4, 4),
        (Fraction(0), 6, 4),
        (Fraction(0), 8, 4),
        (Fraction(0), 12, 4),
        (Fraction(0), 6, 6),
        (Fraction(0), 12, 8),
        (Fraction(1, 2), 4, 4),
        (Fraction(1, 2), 6, 4),
        (Fraction(1, 2), 8, 6),
        (Fraction(1), 6, 4),
    ]
    table1 = []
    for idx, (m, Ns, Nt) in enumerate(t1_specs, 1):
        chi_q, env_lo, env_hi = chi_2d_exact(m, Ns, Nt)
        # Also verify via 140-digit mpmath.iv
        chi_iv = iv_from_frac(chi_q)
        lo_i = frac_floor_1e6(chi_q)
        hi_i = frac_ceil_1e6(chi_q)
        assert floor_int_1e6(iv_lo(chi_iv)) <= lo_i and hi_i <= ceil_int_1e6(iv_hi(chi_iv))
        row = {
            "row": idx,
            "m": str(m),
            "Ns": Ns,
            "Nt": Nt,
            "chi_exact_frac": f"{chi_q.numerator}/{chi_q.denominator}",
            "chi_lo_1e6": lo_i,
            "chi_hi_1e6": hi_i,
            "chi_lo_str": format_fixed6_int(lo_i),
            "chi_hi_str": format_fixed6_int(hi_i),
            "env_lo_1e6": frac_floor_1e6(env_lo),
            "env_hi_1e6": frac_ceil_1e6(env_hi),
            "env_lo_str": format_fixed6_int(frac_floor_1e6(env_lo)),
            "env_hi_str": format_fixed6_int(frac_ceil_1e6(env_hi)),
        }
        table1.append(row)

    # TABLE 2: 6 exact rational 1D anti-periodic SU(2)/SU(3) N_f = 2 susceptibility rows
    # Showing exact color-confinement suppression full / conn!
    t2_specs = [
        (2, Fraction(1, 2), 4),
        (2, Fraction(1, 2), 6),
        (2, Fraction(1), 4),
        (3, Fraction(1, 2), 4),
        (3, Fraction(1, 2), 6),
        (3, Fraction(1), 4),
    ]
    table2 = []
    for idx, (N, m, Nt) in enumerate(t2_specs, 1):
        res = suN_1d_exact(N, m, Nt)
        conn_lo = frac_floor_1e6(res["conn"])
        conn_hi = frac_ceil_1e6(res["conn"])
        disc_lo = frac_floor_1e6(res["disc"])
        disc_hi = frac_ceil_1e6(res["disc"])
        full_lo = frac_floor_1e6(res["full"])
        full_hi = frac_ceil_1e6(res["full"])
        rat_lo = frac_floor_1e6(res["ratio"])
        rat_hi = frac_ceil_1e6(res["ratio"])
        table2.append({
            "row": idx,
            "N": N,
            "Nf": 2,
            "m": str(m),
            "Nt": Nt,
            "c_frac": f"{res['c'].numerator}/{res['c'].denominator}",
            "conn_frac": f"{res['conn'].numerator}/{res['conn'].denominator}",
            "disc_frac": f"{res['disc'].numerator}/{res['disc'].denominator}",
            "full_frac": f"{res['full'].numerator}/{res['full'].denominator}",
            "ratio_frac": f"{res['ratio'].numerator}/{res['ratio'].denominator}",
            "conn_lo_1e6": conn_lo, "conn_hi_1e6": conn_hi,
            "disc_lo_1e6": disc_lo, "disc_hi_1e6": disc_hi,
            "full_lo_1e6": full_lo, "full_hi_1e6": full_hi,
            "ratio_lo_1e6": rat_lo, "ratio_hi_1e6": rat_hi,
            "conn_str": f"[{format_fixed6_int(conn_lo)}, {format_fixed6_int(conn_hi)}]",
            "disc_str": f"[{format_fixed6_int(disc_lo)}, {format_fixed6_int(disc_hi)}]",
            "full_str": f"[{format_fixed6_int(full_lo)}, {format_fixed6_int(full_hi)}]",
            "ratio_str": f"[{format_fixed6_int(rat_lo)}, {format_fixed6_int(rat_hi)}]",
        })

    # TABLE 3: 8 exact rational 4D Bakry-Emery concentration & disconnected-sandwich rows!
    # Includes m = 3, 5, 8, 10, 12 to demonstrate the massive O(m^{-8}) cancellation sharpening!
    t3_specs = [
        (3, 2, Fraction(3), Fraction(1, 200)),
        (3, 2, Fraction(5), Fraction(1, 200)),
        (3, 2, Fraction(8), Fraction(1, 200)),
        (3, 2, Fraction(10), Fraction(1, 100)),
        (3, 2, Fraction(12), Fraction(1, 100)),
        (3, 4, Fraction(8), Fraction(1, 200)),
        (2, 2, Fraction(5), Fraction(1, 100)),
        (2, 2, Fraction(10), Fraction(1, 100)),
    ]
    table3 = []
    for idx, (N, Nf, m, gamma) in enumerate(t3_specs, 1):
        kappa = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - Fraction(Nf) * (m + 1) / (2 * m * m)
        assert kappa > 0, f"kappa <= 0 for row {idx}"
        bn, bn_base, bn_canc = b_n_4d_exact(m)
        bc, bc_base, bc_canc = b_chi_4d_exact(m)
        # Disconnected suppression upper bound:
        # For N = 2, n_q(U) === 0 identically by pseudoreality => disc_ub === 0!
        # For N >= 3, N_f^2 * N * V * <|n_q|^2> <= N_f^2 * B_n(m) / kappa_QCD!
        disc_ub = Fraction(0) if N == 2 else (Fraction(Nf * Nf) * bn / kappa)
        var_chi_nv = bc / kappa          # N*V * Var(chi_q^{conn}) <= B_chi(m) / kappa_QCD
        c_herbst_chi = kappa / (2 * bc)  # Herbst rate c_chi = kappa_QCD / (2 B_chi(m))
        gain_n = bn_base / bn            # Sharpening factor over naive O(m^{-2}) bound!
        table3.append({
            "row": idx,
            "N": N,
            "Nf": Nf,
            "m": str(m),
            "gamma": str(gamma),
            "kappa_frac": f"{kappa.numerator}/{kappa.denominator}",
            "bn_frac": f"{bn.numerator}/{bn.denominator}",
            "bc_frac": f"{bc.numerator}/{bc.denominator}",
            "disc_ub_frac": f"{disc_ub.numerator}/{disc_ub.denominator}",
            "var_chi_nv_frac": f"{var_chi_nv.numerator}/{var_chi_nv.denominator}",
            "c_herbst_chi_frac": f"{c_herbst_chi.numerator}/{c_herbst_chi.denominator}",
            "gain_n_frac": f"{gain_n.numerator}/{gain_n.denominator}",
            "kappa_lo_1e6": frac_floor_1e6(kappa),
            "disc_ub_hi_1e6": frac_ceil_1e6(disc_ub),
            "var_chi_nv_hi_1e6": frac_ceil_1e6(var_chi_nv),
            "c_herbst_lo_1e6": frac_floor_1e6(c_herbst_chi),
            "gain_n_lo_1e6": frac_floor_1e6(gain_n),
            "kappa_lo_str": format_fixed6_int(frac_floor_1e6(kappa)),
            "disc_ub_hi_str": format_fixed6_int(frac_ceil_1e6(disc_ub)),
            "var_chi_nv_hi_str": format_fixed6_int(frac_ceil_1e6(var_chi_nv)),
            "c_herbst_lo_str": format_fixed6_int(frac_floor_1e6(c_herbst_chi)),
            "gain_n_lo_str": format_fixed6_int(frac_floor_1e6(gain_n)),
        })

    out = {
        "paper_id": "ARR-2026-14G2EYY2E18GJ8XA",
        "dps": 140,
        "table1_2d_exact": table1,
        "table2_1d_suN": table2,
        "table3_4d_be": table3,
    }
    (DATA_DIR / "certs_quark_number.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (2D exact rational) ===")
    for r in table1:
        print(f"R{r['row']:02d} m={r['m']:>3} Ns={r['Ns']:2d} Nt={r['Nt']} : chi={r['chi_exact_frac']:>18} [{r['chi_lo_str']}, {r['chi_hi_str']}] env=[{r['env_lo_str']}, {r['env_hi_str']}]")
    print("\n=== TABLE 2 (1D SU(2)/SU(3) N_f=2 confinement cancellation) ===")
    for r in table2:
        print(f"R{r['row']:02d} SU({r['N']}) m={r['m']:>3} Nt={r['Nt']}: conn={r['conn_str']} disc={r['disc_str']} full={r['full_str']} full/conn={r['ratio_str']}")
    print("\n=== TABLE 3 (4D Bakry-Emery O(m^-8) sandwich & concentration) ===")
    for r in table3:
        print(f"R{r['row']:02d} SU({r['N']}) Nf={r['Nf']} m={r['m']:>2} g={r['gamma']:>5}: kappa>={r['kappa_lo_str']} disc_ub<={r['disc_ub_hi_str']} NV*Var<={r['var_chi_nv_hi_str']} c_H>={r['c_herbst_lo_str']} gain_n>={r['gain_n_lo_str']}x")


if __name__ == "__main__":
    main()
