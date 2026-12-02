"""
YM-179 (ARR-2026-7AMMR2RJT19NSB7N) -- 140-Digit Zero-Float Outward-Rounded Certifier:
Uniform All-Rank (SU(N) for Every N >= 2) Infinite-Volume Mass Gap, Log-Sobolev
Inequality, and Gibbs Uniqueness for Four-Dimensional Hypercubic (Z^4) and D_4
Wilson Lattice Yang-Mills Theory.

Strict Zero-Float Discipline:
  - Zero float literals and zero float() calls anywhere in this file (AST-audited).
  - Exact rational inputs via fractions.Fraction and outward-rounded 140-digit
    mpmath.iv interval arithmetic (mp.dps = iv.dps = 140).
  - Certifies 24 rows across Tables 1-3 (8 + 8 + 8), including exact finite-N
    rows AND exact monotone all-N >= N_0 envelopes covering every N >= 2.
"""
from __future__ import annotations

import ast
import hashlib
import json
import pathlib
from fractions import Fraction
from mpmath import iv, mp

mp.dps = 140
iv.dps = 140

OUT_DIR = pathlib.Path(__file__).resolve().parent
OUT_JSON = OUT_DIR / "certified_ym179.json"


def iv_int(n: int):
    return iv.mpf(int(n))


def iv_frac(f: Fraction):
    return iv_int(f.numerator) / iv_int(f.denominator)


def iv_min(a, b):
    return iv.mpf([min(mp.mpf(a.a), mp.mpf(b.a)), min(mp.mpf(a.b), mp.mpf(b.b))])


def dec_lo(x, digits: int = 9) -> str:
    val = mp.mpf(x.a)
    scale = mp.mpf(10) ** digits
    return mp.nstr(mp.floor(val * scale) / scale, digits + 6)


def dec_hi(x, digits: int = 9) -> str:
    val = mp.mpf(x.b)
    scale = mp.mpf(10) ** digits
    return mp.nstr(mp.ceil(val * scale) / scale, digits + 6)


def audit_zero_floats(path: pathlib.Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    n_lit = 0
    n_call = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            n_lit += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                n_call += 1
    return n_lit, n_call


def certify_wilson_row(
    label: str,
    lattice: str,
    k: int,
    nbr: int,
    temporal_nbr: int,
    kappa: Fraction,
    N: int,
    all_N_ge: bool = False,
) -> dict:
    """
    Certify one finite-N or all-(N >= N0) Wilson lattice Yang-Mills row.

    When all_N_ge=True (requires N >= 3):
      Every quantity is scaled by powers of N so that the normalized contraction
      bound is a MONOTONE DECREASING function of N on [N0, inf):
        - rho_BE / N = 1/2 - k * kappa (exact, independent of N)
        - lam1 / N   = ((N^2 - 1)/(N^2 - 2)) * (1/2 - k * kappa) >= (1/2 - k * kappa)
        - lam_free / N = 1 - 1/N^2 >= 1 - 1/N0^2
        - N^2 / (N^2 - 1) <= N0^2 / (N0^2 - 1)
        - N^2 / (N^2 - 2) <= N0^2 / (N0^2 - 2)
        - 1 / N^2 <= 1 / N0^2
      Thus evaluating the normalized Stein-Weingarten quadratic inequality with
      lower bounds on (lam1/N, lam_free/N) and upper bounds on (N^2/(N^2-1),
      N^2/(N^2-2), 1/N) simultaneously certifies EVERY integer rank N >= N0.
    """
    kap = iv_frac(kappa)
    ki = iv_int(k)
    nbri = iv_int(nbr)
    Ni = iv_int(N)
    N2 = iv_int(N * N)
    N2m1 = iv_int(N * N - 1)
    N2m2 = iv_int(N * N - 2)

    # Normalized Bakry-Emery curvature: rho_BE / N = 1/2 - k * kappa
    half = iv_frac(Fraction(1, 2))
    rho_norm = half - ki * kap
    assert mp.mpf(rho_norm.a) > 0, f"{label}: rho_BE <= 0"

    if all_N_ge:
        assert N >= 3, "all_N_ge monotone envelope requires N0 >= 3"
        # Infimum over N >= N0 of lam1 / N is (1/2 - k * kappa)
        lam1_norm = rho_norm
        # Infimum over N >= N0 of lam_free / N is (N0^2 - 1) / N0^2
        lam_free_norm = N2m1 / N2
        # Supremum over N >= N0 of N^2 / (N^2 - 1) and N^2 / (N^2 - 2)
        fac_m1 = N2 / N2m1
        fac_m2 = N2 / N2m2
        inv_N = iv_int(1) / Ni
        inv_N2 = iv_int(1) / N2
    else:
        lam1_norm = (N2m1 / N2m2) * rho_norm
        lam_free_norm = N2m1 / N2
        fac_m1 = N2 / N2m1
        fac_m2 = N2 / N2m2
        inv_N = iv_int(1) / Ni
        inv_N2 = iv_int(1) / N2

    # Infinite-volume Otto-Reznikoff LSI lower bound (normalized by N):
    #   rho_LSI_inf / N >= lam1_norm - nbr * kappa
    rho_lsi_norm = lam1_norm - nbri * kap

    # Step 1: Bound (1/N) ||Im Tr(Z_M)||_{L^2(mu_e)} via exact Stein identity on psi = Im Tr(Z_M):
    #   (1/N) |E[psi]| <= k^2 * kappa * N^2 / (N^2 - 1)
    #   (1/N^2) Var(psi) <= k^2 / (N * lam1) = k^2 / (N^2 * lam1_norm)
    E_psi_over_N = (ki * ki) * kap * fac_m1
    L2_psi_over_N = iv.sqrt((ki * ki) * inv_N2 / lam1_norm + (E_psi_over_N ** 2))

    # Step 2: Bound (1/sqrt(N)) ||phi||_{L^2(mu_e)} for phi = Re Tr(Z) or Im Tr(Z), ||A||_HS = 1:
    #   (1/sqrt(N)) |E[phi]| <= k * kappa * N^2 / (N^2 - 1)
    #   (1/N) Var(phi) <= 1 / (N * lam1) = 1 / (N^2 * lam1_norm)
    E_phi_norm = ki * kap * fac_m1
    L2_phi_norm = iv.sqrt(inv_N2 / lam1_norm + (E_phi_norm ** 2))

    # Step 3: Gradient L^2 norm of Q = h2 + h3:
    #   ||grad h2||_HS <= k pointwise
    #   ||grad h3||_{L^2} <= (1/N)||psi||_{L^2} + (k / sqrt(N)) ||Im Tr Z||_{L^2}
    #                      = L2_psi_over_N + k * L2_phi_norm
    C_Q = ki + L2_psi_over_N + ki * L2_phi_norm

    # Step 4: Normalized Stein-Weingarten quadratic inequality for u = sqrt(N) * sd(g):
    #   A_q * u^2 - b_q * u - G2_const <= 0
    # where b_q = kappa * C_Q / sqrt(lam1_norm) (EXACT cancellation of N!).
    b_q = kap * C_Q / iv.sqrt(lam1_norm)

    if (not all_N_ge) and N == 2:
        # Exact SU(2) Cayley-Hamilton identity: ||grad g||_HS^2 = 1 - (1/2) g^2
        # => E[||grad g||_HS^2] <= 1 - (1/2) Var(g) = 1 - (1/4) u^2 (since u = sqrt(2) v),
        # while the universal constant upper bound on E[||grad g||_HS^2] is 1.
        A_q = lam_free_norm + iv_frac(Fraction(1, 4))
        G2_const = iv_int(1)
        u_hi = (b_q + iv.sqrt(b_q * b_q + iv_int(4) * A_q * G2_const)) / (iv_int(2) * A_q)
        G2_eff = iv_int(1)
    else:
        # Exact N >= 3 Stein identity on F = Re Tr(Z^2):
        #   G2 <= 1/2 + (N^2/(2(N^2-2))) * ((1/N) E[g^2] + kappa * (k + L2_psi_over_N))
        #   with (1/N) E[g^2] = (1/N^2) u^2 + E_phi_norm^2.
        # Put (1 / (2(N^2-2))) u^2 on the LHS:
        c_u2 = iv_frac(Fraction(1, 2)) / N2m2
        G2_stein_const = (
            half
            + half * fac_m2 * (E_phi_norm ** 2)
            + half * fac_m2 * kap * (ki + L2_psi_over_N)
        )
        # Always strictly valid to compare Stein branch against trivial G2 <= 1 branch:
        A_stein = lam_free_norm - c_u2
        assert mp.mpf(A_stein.a) > 0
        u_stein = (b_q + iv.sqrt(b_q * b_q + iv_int(4) * A_stein * G2_stein_const)) / (iv_int(2) * A_stein)
        u_triv = (b_q + iv.sqrt(b_q * b_q + iv_int(4) * lam_free_norm)) / (iv_int(2) * lam_free_norm)
        if mp.mpf(u_stein.b) <= mp.mpf(u_triv.b):
            u_hi = u_stein
            G2_eff = G2_stein_const + c_u2 * (u_hi ** 2)
        else:
            u_hi = u_triv
            G2_eff = iv_int(1)

    # Single-neighbor Dobrushin coefficient c_1 = kappa * u / sqrt(lam1_norm)
    c1 = kap * u_hi / iv.sqrt(lam1_norm)
    alpha_W1 = nbri * c1
    assert mp.mpf(alpha_W1.b) < 1, f"{label}: alpha_W1 >= 1 ({dec_hi(alpha_W1)})"

    # Isotropic exponential decay rate m_iso = log(1 / alpha_W1)
    m_iso = -iv.log(alpha_W1)
    assert mp.mpf(m_iso.a) > 0

    # Anisotropic Osterwalder-Schrader temporal mass gap (ONLY when temporal_nbr > 0):
    #   d_sp * c1 + c1 * (exp(m_phys) + exp(-m_phys)) < d_sp * c1 + 2 * c1 * exp(m_phys) = 1
    #   strictly AT m = m_phys := log((1 - d_sp * c1) / (2 * c1)) > 0.
    if temporal_nbr > 0:
        sp_nbr = iv_int(nbr - temporal_nbr)
        tp_nbr = iv_int(temporal_nbr)
        ratio_t = (iv_int(1) - sp_nbr * c1) / (tp_nbr * c1)
        assert mp.mpf(ratio_t.a) > 1
        m_phys = iv.log(ratio_t)
        m_phys_str = dec_lo(m_phys, 9)
    else:
        m_phys_str = None

    # Classical unfixed Bakry-Emery benchmark kappa_BE = 1 / (2 * (k + nbr_unfixed))
    # True 4D D_4 equilateral-triangle geometry: k = 8 triangles/link, nbr_unfixed = 16 -> 1/48!
    nbr_unfixed = 18 if (lattice.startswith("Z4")) else (12 if lattice.startswith("Z3") else 16)
    kappa_BE_unfixed = Fraction(1, 2 * (k + nbr_unfixed))
    be_ratio = iv_frac(kappa / kappa_BE_unfixed)

    return {
        "label": label,
        "lattice": lattice,
        "k": k,
        "nbr": nbr,
        "temporal_nbr": temporal_nbr,
        "N": N,
        "all_N_ge": all_N_ge,
        "rank_spec": f"all N >= {N}" if all_N_ge else f"SU({N})",
        "kappa_frac": f"{kappa.numerator}/{kappa.denominator}",
        "kappa_dec": dec_lo(kap, 6),
        "be_unfixed_ratio_lo": dec_lo(be_ratio, 6),
        "lam1_norm_lo": dec_lo(lam1_norm, 9),
        "rho_lsi_norm_lo": dec_lo(rho_lsi_norm, 9),
        "lsi_certified": bool(mp.mpf(rho_lsi_norm.a) > 0),
        "C_Q_hi": dec_hi(C_Q, 9),
        "G2_hi": dec_hi(G2_eff, 9),
        "u_hi": dec_hi(u_hi, 9),
        "c1_hi": dec_hi(c1, 9),
        "alpha_W1_hi": dec_hi(alpha_W1, 9),
        "m_iso_lo": dec_lo(m_iso, 9),
        "m_phys_lo": m_phys_str,
    }


def main() -> None:
    this_file = pathlib.Path(__file__).resolve()
    n_lit, n_call = audit_zero_floats(this_file)
    assert n_lit == 0 and n_call == 0, f"Zero-float audit failed: {n_lit}, {n_call}"

    # Table 1 (8 rows): Simultaneous All-Rank 4D Z^4 Temporal-Gauge Wilson Mass Gap
    # Rows T1-R1..R3 (SU(2), SU(3), SU(4)) + T1-R6 (all N >= 5) cover EVERY N >= 2 at kappa = 3/100!
    t1_specs = [
        ("T1-R1", "Z4-tg", 6, 14, 2, Fraction(3, 100), 2, False),
        ("T1-R2", "Z4-tg", 6, 14, 2, Fraction(3, 100), 3, False),
        ("T1-R3", "Z4-tg", 6, 14, 2, Fraction(3, 100), 4, False),
        ("T1-R4", "Z4-tg", 6, 14, 2, Fraction(3, 100), 5, False),
        ("T1-R5", "Z4-tg", 6, 14, 2, Fraction(3, 100), 10, False),
        ("T1-R6", "Z4-tg", 6, 14, 2, Fraction(3, 100), 5, True),
        ("T1-R7", "Z4-tg", 6, 14, 2, Fraction(4, 125), 7, True),
        ("T1-R8", "Z4-tg", 6, 14, 2, Fraction(17, 500), 18, True),
    ]

    # Table 2 (8 rows): Sharp Rational Frontiers (Z^4 Temporal-Gauge & Unfixed-Gauge)
    t2_specs = [
        ("T2-R1", "Z4-tg", 6, 14, 2, Fraction(33, 1000), 2, False),
        ("T2-R2", "Z4-tg", 6, 14, 2, Fraction(303, 10000), 3, False),
        ("T2-R3", "Z4-tg", 6, 14, 2, Fraction(316, 10000), 4, False),
        ("T2-R4", "Z4-tg", 6, 14, 2, Fraction(338, 10000), 10, False),
        ("T2-R5", "Z4-unfixed", 6, 18, 0, Fraction(7, 250), 2, False),
        ("T2-R6", "Z4-unfixed", 6, 18, 0, Fraction(13, 500), 3, False),
        ("T2-R7", "Z4-unfixed", 6, 18, 0, Fraction(13, 500), 4, True),
        ("T2-R8", "Z4-unfixed", 6, 18, 0, Fraction(29, 1000), 12, True),
    ]

    # Table 3 (8 rows): Infinite-Volume Otto-Reznikoff LSI, 4D D_4 Wilson (true k=8, nbr=16), & 3D Z^3 Wilson
    t3_specs = [
        ("T3-R1", "Z4-tg", 6, 14, 2, Fraction(3, 100), 2, False),
        ("T3-R2", "Z4-tg", 6, 14, 2, Fraction(1, 40), 3, False),
        ("T3-R3", "Z4-tg", 6, 14, 2, Fraction(1, 42), 3, True),
        ("T3-R4", "D4-unfixed", 8, 16, 0, Fraction(13, 500), 2, False),
        ("T3-R5", "D4-unfixed", 8, 16, 0, Fraction(1, 40), 5, True),
        ("T3-R6", "D4-unfixed", 8, 16, 0, Fraction(27, 1000), 12, True),
        ("T3-R7", "Z3-tg", 4, 8, 2, Fraction(53, 1000), 2, False),
        ("T3-R8", "Z3-tg", 4, 8, 2, Fraction(49, 1000), 5, True),
    ]

    t1 = [certify_wilson_row(*s) for s in t1_specs]
    t2 = [certify_wilson_row(*s) for s in t2_specs]
    t3 = [certify_wilson_row(*s) for s in t3_specs]

    # Verify LSI rows in Table 3 specifically pass Otto-Reznikoff LSI > 0
    for row in t3[:3]:
        assert row["lsi_certified"], f"{row['label']} failed Otto-Reznikoff LSI"

    payload = {
        "paper_id": "ARR-2026-7AMMR2RJT19NSB7N",
        "dps": 140,
        "ast_float_literals": n_lit,
        "ast_float_calls": n_call,
        "total_rows": len(t1) + len(t2) + len(t3),
        "table1": t1,
        "table2": t2,
        "table3": t3,
    }
    raw = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    OUT_JSON.write_text(raw, encoding="utf-8")
    sha16 = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
    print(f"YM-179 CERTIFIED: {payload['total_rows']}/24 rows | AST_FLOATS={n_lit}/{n_call} | SHA16={sha16}")
    for name, tbl in [("TABLE 1", t1), ("TABLE 2", t2), ("TABLE 3", t3)]:
        print(f"--- {name} ---")
        for r in tbl:
            mp_s = r['m_phys_lo'][:8] if r['m_phys_lo'] is not None else "N/A     "
            print(
                f"  {r['label']} {r['lattice']:10s} {r['rank_spec']:10s} k={r['kappa_frac']:9s} "
                f"({r['be_unfixed_ratio_lo'][:6]}x BE) | aW1<={r['alpha_W1_hi'][:8]} "
                f"| m_iso>={r['m_iso_lo'][:8]} | m_phys>={mp_s} | lsi={r['lsi_certified']} ({r['rho_lsi_norm_lo'][:8]})"
            )


if __name__ == "__main__":
    main()
