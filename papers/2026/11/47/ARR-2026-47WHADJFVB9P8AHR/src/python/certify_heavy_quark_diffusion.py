"""
YM-69: Certified 140-digit interval arithmetic for heavy-quark momentum diffusion
color-electric field correlators G_E(tau), exact SU(2) closed-ring Casimir identity
G_E^{CLM}(beta; N_tau) = (4/beta^2) E_w[C_2(j)], exact Bianchi/Gauss-law ceiling,
and 4D dynamical QCD Bakry-Emery concentration of G_E(0) and G_E^{CLM}(tau).

Zero black-box special functions, zero numerical quadrature.
Both mp.mp.dps = 140 and mp.iv.dps = 140 are enforced explicitly.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
N_BESSEL_TERMS = 120
N_HARMONICS = 65


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(num: int, den: int = 1) -> mp.iv.mpf:
    return mp.iv.mpf(num) / mp.iv.mpf(den)


def scale_lo(x: mp.iv.mpf) -> int:
    return int(mp.floor(iv_lo(x) * SCALE))


def scale_hi(x: mp.iv.mpf) -> int:
    return int(mp.ceil(iv_hi(x) * SCALE))


def bessel_I_iv(nu: int, beta: mp.iv.mpf, n_terms: int = N_BESSEL_TERMS) -> mp.iv.mpf:
    half_b = beta / mp.iv.mpf(2)
    half_b2 = half_b * half_b
    fact_nu = 1
    for j in range(2, nu + 1):
        fact_nu *= j
    term = (half_b ** nu) / mp.iv.mpf(fact_nu)
    total = term
    for k in range(1, n_terms):
        term = term * half_b2 / mp.iv.mpf(k * (k + nu))
        total += term
    next_term = term * half_b2 / mp.iv.mpf(n_terms * (n_terms + nu))
    r = half_b2 / mp.iv.mpf(n_terms * (n_terms + nu))
    assert iv_hi(r) < mp.mpf("0.5")
    tail_hi = iv_hi(next_term / (mp.iv.mpf(1) - r))
    return total + mp.iv.mpf([mp.mpf(0), tail_hi])


def c_n_list_iv(beta: mp.iv.mpf, max_n: int) -> list[mp.iv.mpf]:
    inv_half_b = mp.iv.mpf(2) / beta
    return [inv_half_b * bessel_I_iv(n + 1, beta) for n in range(max_n + 1)]


def ring_tail_bound(beta: mp.iv.mpf, Nt: int, N: int) -> mp.mpf:
    """
    Rigorous upper bound on sum_{n=N}^infty (n+1)^2 * n(n+2) * c_{n-2}(beta)^Nt.
    Bounds tails of Z, Z*G_E(0), and Z*G_E^{CLM}*beta^2 simultaneously.
    """
    b_hi = iv_hi(beta)
    hb = b_hi / mp.mpf(2)
    exp_fac = mp.exp((b_hi * b_hi) / mp.mpf(4))
    m = N - 2
    fact = mp.mpf(1)
    for j in range(2, m + 2):
        fact *= j
    c_m_hi = (hb ** m) / fact * exp_fac
    first = mp.mpf((N + 1) ** 2) * mp.mpf(N * (N + 2)) * (c_m_hi ** Nt)
    ratio = ((mp.mpf(N + 2) / mp.mpf(N)) ** 4) * ((hb / mp.mpf(N)) ** Nt)
    assert ratio < mp.mpf("0.25"), f"Ring tail ratio too large: {ratio}"
    return first / (mp.mpf(1) - ratio) * mp.mpf("1.0001")


def certify_ring_row(Nt: int, beta_frac: Fraction) -> dict:
    """Certify exact SU(2) N_tau-plaquette closed ring G_E(0), G_E^{CLM}, and Gauss-law ratio."""
    beta = iv_frac(beta_frac.numerator, beta_frac.denominator)
    cs = c_n_list_iv(beta, N_HARMONICS + 3)

    tail = ring_tail_bound(beta, Nt, N_HARMONICS)
    tail_iv = mp.iv.mpf([mp.mpf(0), tail])

    Z = mp.iv.mpf(0)
    S_cas = mp.iv.mpf(0)  # sum (n+1)^2 * n(n+2) * c_n^Nt
    S_p2 = mp.iv.mpf(0)   # sum (n+1)^2 * c_n^{Nt-1} * c_n'' = Z * <p_0^2>
    for n in range(N_HARMONICS):
        dn = mp.iv.mpf(n + 1)
        d2 = dn * dn
        c = cs[n]
        c_nm1 = c ** (Nt - 1)
        c_n = c_nm1 * c
        prev2 = mp.iv.mpf(n - 1) * cs[n - 2] if n >= 2 else mp.iv.mpf(0)
        mid2 = mp.iv.mpf(1 if n == 0 else 2) * dn * cs[n]
        next2 = mp.iv.mpf(n + 3) * cs[n + 2]
        cpp = (prev2 + mid2 + next2) / (mp.iv.mpf(4) * dn)
        Z += d2 * c_n
        S_cas += d2 * mp.iv.mpf(n * (n + 2)) * c_n
        S_p2 += d2 * c_nm1 * cpp

    Z += tail_iv
    S_cas += tail_iv
    S_p2 += tail_iv

    ge0 = mp.iv.mpf(1) - S_p2 / Z
    ge_clm = S_cas / (beta * beta * Z)
    # Gauss-law / Bianchi saturation ratio: rho_GL := (N_tau - 1) * G_E^{CLM} / G_E(0) in (0, 1)
    rho_gl = (mp.iv.mpf(Nt - 1) * ge_clm) / ge0

    assert iv_lo(ge0) > 0 and iv_hi(ge0) < 1
    assert iv_lo(ge_clm) > 0
    assert iv_lo(rho_gl) > 0 and iv_hi(rho_gl) < 1, f"rho_gl out of (0,1) at Nt={Nt}, b={beta_frac}"

    return {
        "Nt": Nt,
        "beta": str(beta_frac),
        "beta_num": beta_frac.numerator,
        "beta_den": beta_frac.denominator,
        "ge0_lo": scale_lo(ge0),
        "ge0_hi": scale_hi(ge0),
        "ge_clm_lo": scale_lo(ge_clm),
        "ge_clm_hi": scale_hi(ge_clm),
        "rho_gl_lo": scale_lo(rho_gl),
        "rho_gl_hi": scale_hi(rho_gl),
        "tail_bound": mp.nstr(tail, 8),
    }


def certify_4d_qcd_hq_row(N: int, gamma_num: int, gamma_den: int, Nf: int, m: int, tau: int = 1) -> dict:
    gamma = iv_frac(gamma_num, gamma_den)
    kappa = (
        mp.iv.mpf(N) * (iv_frac(1, 2) - mp.iv.mpf(24) * gamma)
        - mp.iv.mpf(Nf) * iv_frac(m + 1, 2 * m * m)
    )
    assert iv_lo(kappa) > 0

    # G_E(0): L^2 = 16/(3 NV) -> V Var <= 16/(3 N kappa), c_0 = 3 N kappa / 32
    vvar0 = iv_frac(16, 3) / (mp.iv.mpf(N) * kappa)
    c0 = (mp.iv.mpf(3) * mp.iv.mpf(N) * kappa) / mp.iv.mpf(32)
    # G_E^{CLM}(tau): L^2 = (12*(tau+2)^2 + 16)/(3 NV)
    K_tau = 12 * (tau + 2) ** 2 + 16  # 124 at tau = 1
    vvar_t = iv_frac(K_tau, 3) / (mp.iv.mpf(N) * kappa)
    c_t = (mp.iv.mpf(3) * mp.iv.mpf(N) * kappa) / mp.iv.mpf(2 * K_tau)

    return {
        "N": N,
        "gamma": f"{gamma_num}/{gamma_den}",
        "gamma_num": gamma_num,
        "gamma_den": gamma_den,
        "Nf": Nf,
        "m": m,
        "tau": tau,
        "K_tau": K_tau,
        "kappa_lo": scale_lo(kappa),
        "kappa_hi": scale_hi(kappa),
        "VVar0_hi": scale_hi(vvar0),
        "c0_lo": scale_lo(c0),
        "VVar_tau_hi": scale_hi(vvar_t),
        "c_tau_lo": scale_lo(c_t),
    }


def main() -> None:
    # Table 1: 10 exact SU(2) N_tau = 4 closed-ring rows showing intermediate peak of G_E^{CLM}
    # and monotone Gauss-law saturation rho_GL -> 1 as beta -> infinity
    t1_betas = [
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(2, 1),
        Fraction(5, 2),
        Fraction(3, 1),
        Fraction(7, 2),
        Fraction(4, 1),
        Fraction(6, 1),
        Fraction(8, 1),
        Fraction(12, 1),
    ]
    t1 = [certify_ring_row(4, b) for b in t1_betas]

    # Table 2: 4 N_tau-scaling rows at fixed beta = 3 (N_tau = 3, 4, 6, 8)
    t2 = [certify_ring_row(Nt, Fraction(3, 1)) for Nt in [3, 4, 6, 8]]

    # Table 3: 8 dynamical 4D QCD rows (N_f = 2, tau = 1, K_1 = 124)
    qcd_specs = [
        (3, 1, 200, 2, 3),
        (3, 1, 100, 2, 3),
        (3, 1, 100, 2, 4),
        (3, 1, 80,  2, 4),
        (4, 1, 100, 2, 3),
        (4, 1, 100, 2, 4),
        (6, 1, 100, 2, 3),
        (8, 1, 100, 2, 3),
    ]
    t3 = [certify_4d_qcd_hq_row(*spec, tau=1) for spec in qcd_specs]

    out = {
        "scale": SCALE,
        "precision_dps": 140,
        "table1_su2_ring_Nt4": t1,
        "table2_su2_ring_Nt_scaling": t2,
        "table3_4d_qcd_hq_diffusion": t3,
    }
    out_path = Path(__file__).resolve().parents[1] / "data" / "certs_heavy_quark_diffusion.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    print("=== TABLE 1: Exact SU(2) Closed Ring (N_tau = 4) ===")
    for r in t1:
        print(
            f"beta={r['beta']:>4s}  G_E(0)={r['ge0_lo']/SCALE:.6f}  "
            f"G_E^CLM={r['ge_clm_lo']/SCALE:.6f}  rho_GL={r['rho_gl_lo']/SCALE:.6f}  tail={r['tail_bound']}"
        )
    print("\n=== TABLE 2: N_tau Scaling at beta = 3 ===")
    for r in t2:
        print(
            f"Nt={r['Nt']}  G_E(0)={r['ge0_lo']/SCALE:.6f}  "
            f"G_E^CLM={r['ge_clm_lo']/SCALE:.6f}  rho_GL={r['rho_gl_lo']/SCALE:.6f}  tail={r['tail_bound']}"
        )
    print("\n=== TABLE 3: 4D Dynamical QCD Heavy-Quark Electric Concentration (Nf=2, tau=1) ===")
    for r in t3:
        print(
            f"N={r['N']} g={r['gamma']:>5s} m={r['m']}  k>={r['kappa_lo']/SCALE:.6f}  "
            f"VVar0<={r['VVar0_hi']/SCALE:.6f}  c0>={r['c0_lo']/SCALE:.6f}  "
            f"VVar1<={r['VVar_tau_hi']/SCALE:.6f}  c1>={r['c_tau_lo']/SCALE:.6f}"
        )
    print(f"\nTOTAL_ROWS={len(t1)+len(t2)+len(t3)} SAVED={out_path}")


if __name__ == "__main__":
    main()
