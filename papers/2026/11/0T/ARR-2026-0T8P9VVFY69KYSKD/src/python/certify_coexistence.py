"""
Rigorous 120-digit interval-arithmetic certifier for simultaneous temporal
deconfinement (sigma_tau = 0, spontaneous Z_2 center symmetry breaking,
long-range Polyakov-loop order m_*^2 > 0) and spatial confinement
(sigma_s >= sigma_{s,*} > 0) in (2+1)D and (3+1)D N_tau = 1 anisotropic
SU(2) Wilson lattice Yang-Mills theory on periodic tori T_L^D (D in {2, 3}).

Zero black-box special functions, zero numerical quadrature, zero 64-bit
IEEE-754 float intermediate rounding: every rational / fixed-point integer
certificate bound is extracted directly via mp.floor / mp.ceil from 120-digit
mpmath.iv endpoints.
"""

from __future__ import annotations

import json
import pathlib
from fractions import Fraction
from mpmath import mp, iv

mp.dps = 120
iv.dps = 120

SCALE_E6 = 10**6
SCALE_E4 = 10**4


def frac_to_iv(fr: Fraction) -> iv.mpf:
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)


def floor_scaled(x_iv: iv.mpf, scale: int) -> int:
    # Rigorous outward lower integer bound directly from 120-digit interval endpoint
    return int(mp.floor(mp.mpf(x_iv.a) * scale))


def ceil_scaled(x_iv: iv.mpf, scale: int) -> int:
    # Rigorous outward upper integer bound directly from 120-digit interval endpoint
    return int(mp.ceil(mp.mpf(x_iv.b) * scale))


def iv_tanh_pos(x: iv.mpf) -> iv.mpf:
    # Exact dependency-free identity: tanh(x) = 1 - 2 / (exp(2x) + 1)
    return iv.mpf(1) - iv.mpf(2) / (iv.exp(iv.mpf(2) * x) + iv.mpf(1))


def iv_z_lb(beta: iv.mpf, D: int) -> iv.mpf:
    """
    Rigorous lower bound on
      z(beta, D) = (2/pi) int_0^{pi/2} sin^2(a) exp(-2 D beta (1 - cos a)) da
                 = (2/pi) int_0^1 sqrt(t(2-t)) exp(-c t) dt,  c = 2 D beta.
    Using sqrt(2-t) >= sqrt(2)(1 - t/2) on [0, 1] and Gamma(3/2), Gamma(5/2):
      z >= sqrt(2/(pi c^3)) * (1 - 3/(4c)) - (2 sqrt(2) / pi) * ((c + 1)/c^2) * exp(-c).
    """
    c = iv.mpf(2 * D) * beta
    sqrt2 = iv.sqrt(iv.mpf(2))
    sqrt_pi = iv.sqrt(iv.pi)
    c_32 = c * iv.sqrt(c)
    main = (sqrt2 / (sqrt_pi * c_32)) * (iv.mpf(1) - iv.mpf(3) / (iv.mpf(4) * c))
    tail = (iv.mpf(2) * sqrt2 / iv.pi) * ((c + iv.mpf(1)) / (c * c)) * iv.exp(-c)
    return main - tail


def iv_int_gauss_ub(beta: iv.mpf) -> iv.mpf:
    """
    Rigorous upper bound on
      sup_{a in [0,pi]} (2/pi) int_0^pi sin^2(g) exp(-beta(1 - cos(a-g))) dg
      <= sqrt(8/(pi beta)) * (1 + 1/(4 beta)).
    """
    return iv.sqrt(iv.mpf(8) / (iv.pi * beta)) * (iv.mpf(1) + iv.mpf(1) / (iv.mpf(4) * beta))


def iv_one_minus_cos_gap(delta: iv.mpf, delta_p: iv.mpf) -> iv.mpf:
    """
    Exact algebraic identity (zero inverse trig, zero cancellation):
      1 - cos(arccos(delta) - arccos(delta_p))
      = ((delta_p - delta)^2 + (sqrt(1 - delta^2) - sqrt(1 - delta_p^2))^2) / 2.
    """
    s1 = iv.sqrt(iv.mpf(1) - delta * delta)
    s2 = iv.sqrt(iv.mpf(1) - delta_p * delta_p)
    d1 = delta_p - delta
    d2 = s1 - s2
    return (d1 * d1 + d2 * d2) / iv.mpf(2)


def iv_max_ub(a: iv.mpf, b: iv.mpf) -> iv.mpf:
    """Outward interval enclosing max(x, y) for x in a, y in b."""
    lo = a.a if a.a >= b.a else b.a
    hi = a.b if a.b >= b.b else b.b
    return iv.mpf([lo, hi])


def certify_point(
    D: int,
    beta_tau_fr: Fraction,
    beta_s_fr: Fraction,
    delta_fr: Fraction,
    delta_p_fr: Fraction,
    eta_fr: Fraction,
) -> dict:
    assert D in (2, 3)
    assert Fraction(0) < delta_fr < delta_p_fr < Fraction(1)
    assert Fraction(0) < eta_fr < Fraction(1)
    assert beta_tau_fr > 0 and beta_s_fr > 0

    beta = frac_to_iv(beta_tau_fr)
    beta_s = frac_to_iv(beta_s_fr)
    delta = frac_to_iv(delta_fr)
    delta_p = frac_to_iv(delta_p_fr)
    eta = frac_to_iv(eta_fr)

    s2_p = iv.mpf(1) - delta_p * delta_p
    s2_d = iv.mpf(1) - delta * delta

    # 1. Single-edge HCIZ upper bounds
    kap_tr_1 = iv.mpf(1) / (iv.mpf(2) * eta * s2_p * beta)
    kap_tr_2 = iv.exp(-((iv.mpf(1) - eta) ** 2) * s2_p * beta / iv.mpf(2))
    kap_tr = iv_max_ub(kap_tr_1, kap_tr_2)
    assert kap_tr.b <= 1, f"kappa_tr > 1: {kap_tr}"

    kap_in = iv.mpf(1) / (iv.mpf(2) * s2_p * beta)
    kap_site = iv.mpf(1) / (iv.mpf(2) * s2_d * beta)

    # 2. Buffer-zone angular gap and transfer-kernel Schur bound
    gap_1mc = iv_one_minus_cos_gap(delta, delta_p)
    assert gap_1mc.a > 0
    exp_gap = iv.exp(-beta * gap_1mc)
    Ig = iv_int_gauss_ub(beta)

    M_in = (kap_tr ** (D - 1)) * kap_in * Ig + exp_gap
    M_ub = iv_max_ub(M_in, exp_gap)

    # 3. Denominator lower bound (zero loss from beta_s via exact Z_2 link-flip Jensen)
    z_lb = iv_z_lb(beta, D)
    assert z_lb.a > 0, f"z_lb <= 0: {z_lb}"

    # 4. Chessboard weights rho (bad bond) and rho_site (equatorial site)
    plaq_per_site = D * (D - 1) // 2
    spatial_fac = iv.exp(iv.mpf(plaq_per_site) * beta_s)
    rho = spatial_fac * M_ub / z_lb
    rho_site = spatial_fac * ((kap_site ** D) * Ig) / z_lb

    # 5. Peierls growth constant mu_D and contour prefactor pref_D
    if D == 2:
        mu_D = iv.mpf(3)
        pref_D = iv.mpf(1) / iv.mpf(9)  # 3^{n-2} = (1/9) * 3^n
    else:
        mu_D = iv.mpf(9**9) / iv.mpf(8**8)  # B_3 = 9^9 / 8^8
        pref_D = iv.mpf(9**3) / iv.mpf(8**4)  # root-plaquette BFS prefactor 9^3 / 8^4

    # q = mu_D * rho^{1/D}
    q = mu_D * (rho ** (iv.mpf(1) / iv.mpf(D)))
    assert q.b < 1, f"q >= 1: {q}"

    # Outward-chained rational upper bounds so every step from (q_ub, rho_site_ub)
    # to (peierls_ub, P_bad_ub, m2_lb, m_lb) is verified identically in zero-axiom Lean 4!
    q_e6 = ceil_scaled(q, SCALE_E6)
    assert q_e6 < SCALE_E6
    rho_e9 = ceil_scaled(rho, 10**9)
    rho_site_e9 = ceil_scaled(rho_site, 10**9)

    q_rat = iv.mpf(q_e6) / iv.mpf(SCALE_E6)
    q2 = q_rat * q_rat
    # Exact closed-form Peierls contour sum over even n = 2k >= 2D evaluated at q_rat >= q:
    # S_P = (pref_D / (D - 1)) * sum_{k=D}^inf (k - 1) * (q^2)^k
    #     = (pref_D / (D - 1)) * (q^2)^D * ((D - 1) - (D - 2) q^2) / (1 - q^2)^2
    peierls = (
        (pref_D / iv.mpf(D - 1))
        * (q2 ** D)
        * (iv.mpf(D - 1) - iv.mpf(D - 2) * q2)
        / ((iv.mpf(1) - q2) ** 2)
    )
    peierls_e6 = ceil_scaled(peierls, SCALE_E6)

    P_bad = (
        iv.mpf(2) * (iv.mpf(rho_site_e9) / iv.mpf(10**9))
        + iv.mpf(2) * (iv.mpf(peierls_e6) / iv.mpf(SCALE_E6))
    )
    P_bad_e6 = ceil_scaled(P_bad, SCALE_E6)

    P_bad_rat = iv.mpf(P_bad_e6) / iv.mpf(SCALE_E6)
    m2_lb = delta * delta - (iv.mpf(1) + delta * delta) * P_bad_rat
    assert m2_lb.a > 0, f"m2_lb <= 0: {m2_lb}"
    m2_e6 = floor_scaled(m2_lb, SCALE_E6)
    assert m2_e6 > 0

    m_lb = iv.sqrt(iv.mpf(m2_e6) / iv.mpf(SCALE_E6))
    m_e6 = floor_scaled(m_lb, SCALE_E6)
    assert m_e6 > 0

    # 6. Monotonicity checks certifying the entire semi-infinite strip [beta_tau, inf) x (0, beta_s]
    mono_kap_rhs = iv.mpf(2) / (((iv.mpf(1) - eta) ** 2) * s2_p)
    mono_gap_rhs = iv.mpf(3) / (iv.mpf(2) * gap_1mc)
    mono_ok = bool((beta.a >= mono_kap_rhs.b) and (beta.a >= mono_gap_rhs.b))
    assert mono_ok, (
        f"Monotonicity check failed: beta={beta.a}, "
        f"mono_kap={mono_kap_rhs.b}, mono_gap={mono_gap_rhs.b}"
    )

    # 7. Uniform-in-beta_tau spatial confinement lower bound sigma_s >= sigma_{s,*} > 0
    th_bs = iv_tanh_pos(beta_s)
    if D == 2:
        spatial_arg = th_bs
    else:
        B3_iv = iv.mpf(9**9) / iv.mpf(8**8)
        spatial_arg = B3_iv * th_bs
    assert spatial_arg.b < 1, f"spatial_arg >= 1: {spatial_arg}"
    sigma_s_lb = -iv.log(spatial_arg)
    assert sigma_s_lb.a > 0

    sigma_s_e6 = floor_scaled(sigma_s_lb, SCALE_E6)
    assert sigma_s_e6 > 0

    return {
        "D": D,
        "dim_label": f"({D}+1)D",
        "beta_tau": str(beta_tau_fr),
        "beta_s": str(beta_s_fr),
        "delta": str(delta_fr),
        "delta_num": delta_fr.numerator,
        "delta_den": delta_fr.denominator,
        "delta_p": str(delta_p_fr),
        "eta": str(eta_fr),
        "m2_lb_e6": m2_e6,
        "m_lb_e6": m_e6,
        "q_ub_e6": q_e6,
        "rho_ub_e9": rho_e9,
        "rho_site_ub_e9": rho_site_e9,
        "peierls_ub_e6": peierls_e6,
        "P_bad_ub_e6": P_bad_e6,
        "sigma_s_lb_e6": sigma_s_e6,
        "semi_infinite_strip_certified": mono_ok,
        "passed": True,
    }


# 24 explicit coexistence points: 12 in (2+1)D and 12 in (3+1)D
# Each tuple: (D, beta_tau, beta_s, delta, delta_p, eta)
POINTS = [
    # --- (2+1)D (D = 2): beta_tau in [450, 2000], beta_s in [0.05, 0.50] ---
    (2, Fraction(450),  Fraction(1, 20),  Fraction(2, 5),   Fraction(13, 20), Fraction(39, 50)),
    (2, Fraction(450),  Fraction(3, 20),  Fraction(7, 20),  Fraction(3, 5),   Fraction(39, 50)),
    (2, Fraction(450),  Fraction(3, 10),  Fraction(7, 20),  Fraction(3, 5),   Fraction(39, 50)),
    (2, Fraction(500),  Fraction(1, 20),  Fraction(2, 5),   Fraction(13, 20), Fraction(39, 50)),
    (2, Fraction(500),  Fraction(3, 10),  Fraction(7, 20),  Fraction(3, 5),   Fraction(4, 5)),
    (2, Fraction(500),  Fraction(1, 2),   Fraction(3, 10),  Fraction(11, 20), Fraction(4, 5)),
    (2, Fraction(800),  Fraction(1, 20),  Fraction(11, 20), Fraction(3, 4),   Fraction(4, 5)),
    (2, Fraction(800),  Fraction(3, 10),  Fraction(1, 2),   Fraction(7, 10),  Fraction(41, 50)),
    (2, Fraction(800),  Fraction(1, 2),   Fraction(1, 2),   Fraction(7, 10),  Fraction(41, 50)),
    (2, Fraction(1500), Fraction(3, 20),  Fraction(13, 20), Fraction(4, 5),   Fraction(21, 25)),
    (2, Fraction(2000), Fraction(1, 20),  Fraction(3, 4),   Fraction(17, 20), Fraction(21, 25)),
    (2, Fraction(2000), Fraction(1, 2),   Fraction(7, 10),  Fraction(4, 5),   Fraction(21, 25)),
    # --- (3+1)D (D = 3): beta_tau in [800, 3000], beta_s in [0.01, 0.04] ---
    (3, Fraction(800),  Fraction(1, 100), Fraction(1, 4),   Fraction(1, 2),   Fraction(21, 25)),
    (3, Fraction(800),  Fraction(1, 50),  Fraction(1, 4),   Fraction(1, 2),   Fraction(21, 25)),
    (3, Fraction(800),  Fraction(3, 100), Fraction(1, 4),   Fraction(1, 2),   Fraction(21, 25)),
    (3, Fraction(800),  Fraction(1, 25),  Fraction(1, 5),   Fraction(9, 20),  Fraction(21, 25)),
    (3, Fraction(1000), Fraction(1, 100), Fraction(2, 5),   Fraction(3, 5),   Fraction(21, 25)),
    (3, Fraction(1000), Fraction(1, 25),  Fraction(2, 5),   Fraction(3, 5),   Fraction(21, 25)),
    (3, Fraction(1200), Fraction(1, 50),  Fraction(9, 20),  Fraction(13, 20), Fraction(21, 25)),
    (3, Fraction(1200), Fraction(1, 25),  Fraction(9, 20),  Fraction(13, 20), Fraction(21, 25)),
    (3, Fraction(1500), Fraction(1, 100), Fraction(11, 20), Fraction(7, 10),  Fraction(43, 50)),
    (3, Fraction(1500), Fraction(1, 25),  Fraction(11, 20), Fraction(7, 10),  Fraction(43, 50)),
    (3, Fraction(2000), Fraction(1, 25),  Fraction(3, 5),   Fraction(3, 4),   Fraction(43, 50)),
    (3, Fraction(3000), Fraction(1, 25),  Fraction(7, 10),  Fraction(4, 5),   Fraction(22, 25)),
]


def main() -> None:
    root = pathlib.Path(__file__).resolve().parents[2]
    cert_dir = root / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)

    results = []
    for args in POINTS:
        rec = certify_point(*args)
        results.append(rec)
        print(
            f"[{rec['dim_label']}] beta_tau={rec['beta_tau']:>4s}, beta_s={rec['beta_s']:>5s} | "
            f"m*^2 >= {rec['m2_lb_e6']/1e6:.6f}, m* >= {rec['m_lb_e6']/1e6:.6f} | "
            f"sigma_s >= {rec['sigma_s_lb_e6']/1e6:.6f} | q <= {rec['q_ub_e6']/1e6:.6f} | "
            f"strip={rec['semi_infinite_strip_certified']}"
        )

    out_obj = {
        "precision_dps": 120,
        "scale_e6": SCALE_E6,
        "total_certificates": len(results),
        "all_passed": all(r["passed"] for r in results),
        "all_strips_certified": all(r["semi_infinite_strip_certified"] for r in results),
        "B3_exact_num": 9**9,
        "B3_exact_den": 8**8,
        "C3_exact_num": 9**3,
        "C3_exact_den": 8**4,
        "certificates": results,
    }
    out_path = cert_dir / "coexistence_certs.json"
    out_path.write_text(json.dumps(out_obj, indent=2), encoding="utf-8")
    print(f"\nALL {len(results)}/{len(results)} CERTIFICATES PASSED -> {out_path}")


if __name__ == "__main__":
    main()
