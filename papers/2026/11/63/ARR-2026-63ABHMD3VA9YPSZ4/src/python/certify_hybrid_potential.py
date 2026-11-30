"""140-digit interval-arithmetic certifier for YM-66 (ARR-2026-63ABHMD3VA9YPSZ4):
Exact Non-Perturbative Bounds for Static Hybrid (QQbar-g) Gluonic-Excitation
Potentials, Exact SU(2) Two-Staple Tube Hybrid Gaps, and 4D Bakry-Emery
Hybrid-Loop Concentration in SU(N) Lattice Gauge Theory and QCD.

Zero black-box special functions, zero numerical quadrature:
All modified Bessel functions I_nu(beta) and exact two-staple SU(2) tube
character sums are enclosed with rigorous tail remainders in 140-digit
mpmath.iv interval arithmetic.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_hybrid_potential.json"


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_rat(num: int, den: int = 1) -> mp.iv.mpf:
    return mp.iv.mpf(num) / mp.iv.mpf(den)


def floor_scale(x: mp.iv.mpf) -> int:
    return int(mp.floor(iv_lo(x) * SCALE))


def ceil_scale(x: mp.iv.mpf) -> int:
    return int(mp.ceil(iv_hi(x) * SCALE))


def besseli_iv(nu: int, beta: mp.iv.mpf, n_terms: int = 100) -> mp.iv.mpf:
    """Rigorous enclosure of I_nu(beta) via exact power series + geometric tail."""
    half_b = beta / mp.iv.mpf(2)
    x2 = half_b * half_b
    term = mp.iv.mpf(1)
    for j in range(1, nu + 1):
        term = term * half_b / mp.iv.mpf(j)
    total = term
    for k in range(1, n_terms):
        term = term * x2 / mp.iv.mpf(k * (nu + k))
        total = total + term
    next_term = term * x2 / mp.iv.mpf(n_terms * (nu + n_terms))
    r_hi = iv_hi(x2) / mp.mpf((n_terms + 1) * (nu + n_terms + 1))
    assert r_hi < mp.mpf("0.5")
    tail_hi = iv_hi(next_term) / (mp.mpf(1) - r_hi)
    return total + mp.iv.mpf([mp.mpf(0), tail_hi])


def su2_tube_hybrid_iv(bt: mp.iv.mpf, bs: mp.iv.mpf, n_max: int = 40) -> tuple[mp.iv.mpf, mp.iv.mpf, mp.iv.mpf]:
    """Exact two-staple 4-plaquette SU(2) closed tube (Theorem 3.1):
      Z = sum_{n>=0} (n+1)^2 c_n(bt)^2 c_n(bs)^2
      C_{Sigma_g^+} = (1/(4Z)) sum_{n>=0} (n+1)(n+2) c_n(bt) c_{n+1}(bt) (c_n(bs) + c_{n+1}(bs))^2
      C_{Pi_u}      = (1/(4Z)) sum_{n>=0} (n+1)(n+2) c_n(bt) c_{n+1}(bt) (c_n(bs) - c_{n+1}(bs))^2
      Delta E_hyb   = ln(C_{Sigma_g^+} / C_{Pi_u}) > 0
    where c_n(beta) = (2/beta) I_{n+1}(beta).
    """
    ct = [(mp.iv.mpf(2) / bt) * besseli_iv(n + 1, bt) for n in range(n_max + 2)]
    cs = [(mp.iv.mpf(2) / bs) * besseli_iv(n + 1, bs) for n in range(n_max + 2)]

    z_sum = mp.iv.mpf(0)
    num_sig = mp.iv.mpf(0)
    num_pi = mp.iv.mpf(0)
    for n in range(n_max + 1):
        d = mp.iv.mpf(n + 1)
        z_sum = z_sum + (d * d) * (ct[n] * ct[n]) * (cs[n] * cs[n])
        w = mp.iv.mpf((n + 1) * (n + 2)) * ct[n] * ct[n + 1]
        s_plus = cs[n] + cs[n + 1]
        s_minus = cs[n] - cs[n + 1]
        assert iv_lo(s_minus) > 0
        num_sig = num_sig + w * (s_plus * s_plus)
        num_pi = num_pi + w * (s_minus * s_minus)

    # Rigorous tail remainders for n >= n_max + 1:
    # c_n(b) = (2/b) I_{n+1}(b) <= (b/2)^n / (n+1)! * exp(b^2/4)
    bt_hi, bs_hi = iv_hi(bt), iv_hi(bs)
    exp_t = mp.exp((bt_hi * bt_hi) / mp.mpf(4))
    exp_s = mp.exp((bs_hi * bs_hi) / mp.mpf(4))
    n0 = n_max + 1
    ct_b = ((bt_hi / mp.mpf(2)) ** n0) / mp.factorial(n0 + 1) * exp_t
    cs_b = ((bs_hi / mp.mpf(2)) ** n0) / mp.factorial(n0 + 1) * exp_s
    qt = bt_hi / mp.mpf(2 * (n0 + 2))
    qs = bs_hi / mp.mpf(2 * (n0 + 2))
    q_comb = mp.mpf(2) * (qt * qt) * (qs * qs)  # factor 2 absorbs ((n+2)/(n+1))^2 <= 2
    assert q_comb < mp.mpf("0.1")
    z_tail = mp.mpf((n0 + 1) ** 2) * (ct_b ** 2) * (cs_b ** 2) / (mp.mpf(1) - q_comb)
    # In num_sig and num_pi, (c_n +/- c_{n+1})^2 <= 4 c_n^2 and c_n c_{n+1} <= c_n^2
    num_tail = mp.mpf(4 * (n0 + 1) * (n0 + 2)) * (ct_b ** 2) * (cs_b ** 2) / (mp.mpf(1) - q_comb)

    z_enc = z_sum + mp.iv.mpf([mp.mpf(0), z_tail])
    sig_enc = (num_sig + mp.iv.mpf([mp.mpf(0), num_tail])) / (mp.iv.mpf(4) * z_enc)
    pi_enc = (num_pi + mp.iv.mpf([mp.mpf(0), num_tail])) / (mp.iv.mpf(4) * z_enc)
    gap_enc = mp.iv.log(sig_enc / pi_enc)
    assert iv_lo(pi_enc) > 0 and iv_lo(gap_enc) > 0
    return sig_enc, pi_enc, gap_enc


def main() -> None:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): Exact two-staple 4-plaquette SU(2) closed tube
    # ground-state C_{Sigma_g^+}, hybrid C_{Pi_u}, and strictly positive
    # hybrid gluonic-excitation gap Delta E_hyb = ln(C_{Sigma_g^+}/C_{Pi_u})
    # across isotropic (beta_tau = beta_s = beta) and anisotropic couplings
    # (Theorem 3.1).
    # ------------------------------------------------------------------
    t1_cases = [
        (1, 1, 1, 1, "1", "1"),
        (2, 1, 1, 1, "2", "1"),
        (2, 1, 2, 1, "2", "2"),
        (3, 1, 3, 1, "3", "3"),
        (4, 1, 2, 1, "4", "2"),
        (4, 1, 4, 1, "4", "4"),
        (5, 1, 5, 1, "5", "5"),
        (6, 1, 6, 1, "6", "6"),
    ]
    table1 = []
    for bt_n, bt_d, bs_n, bs_d, bt_l, bs_l in t1_cases:
        bt = iv_rat(bt_n, bt_d)
        bs = iv_rat(bs_n, bs_d)
        csig, cpi, gap = su2_tube_hybrid_iv(bt, bs)
        table1.append({
            "bt_num": bt_n, "bt_den": bt_d, "bt_label": bt_l,
            "bs_num": bs_n, "bs_den": bs_d, "bs_label": bs_l,
            "c_sig_lo_12": floor_scale(csig), "c_sig_hi_12": ceil_scale(csig),
            "c_pi_lo_12": floor_scale(cpi), "c_pi_hi_12": ceil_scale(cpi),
            "gap_lo_12": floor_scale(gap), "gap_hi_12": ceil_scale(gap),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact 2D SU(2) T=0 static-slice hybrid overlap ratio
    # C_{Pi_u}(r, 0) / C_{Sigma_g^+}(r, 0) = tanh(r * sigma_2D(beta))
    # where sigma_2D(beta) = ln(I_1(beta)/I_2(beta)) (Theorem 3.1(1)).
    # ------------------------------------------------------------------
    t2_cases = [
        (2, 1, 1),
        (2, 1, 2),
        (3, 1, 1),
        (3, 1, 2),
        (4, 1, 1),
        (4, 1, 3),
    ]
    table2 = []
    for b_n, b_d, r in t2_cases:
        b = iv_rat(b_n, b_d)
        u = besseli_iv(2, b) / besseli_iv(1, b)
        u2r = u ** (2 * r)
        c_sig0 = (mp.iv.mpf(1) + u2r) / mp.iv.mpf(2)
        c_pi0 = (mp.iv.mpf(1) - u2r) / mp.iv.mpf(2)
        rat0 = c_pi0 / c_sig0
        assert iv_lo(rat0) > 0 and iv_hi(rat0) < 1
        table2.append({
            "beta_num": b_n, "beta_den": b_d, "beta_label": f"{b_n}",
            "r": r,
            "c_sig0_lo_12": floor_scale(c_sig0), "c_sig0_hi_12": ceil_scale(c_sig0),
            "c_pi0_lo_12": floor_scale(c_pi0), "c_pi0_hi_12": ceil_scale(c_pi0),
            "ratio0_lo_12": floor_scale(rat0), "ratio0_hi_12": ceil_scale(rat0),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Dynamical 4D SU(N) lattice QCD (N_f = 2) Bakry-Emery
    # spatially averaged hybrid Wilson-loop estimator concentration at
    # r = 2, T = 2 (perimeter L_per = 2r + 2T + 4 = 12 for displaced staple
    # loops C_{++} and C_{+-}; Theorem 4.1):
    #   For any single closed loop of perimeter P_L links (no link repeated
    #   twice in a single loop when r, T >= 1, N_tau, N_s >= 4):
    #   Wait: in spatially+temporally averaged estimator W_hat = (1/V) sum_x W(x),
    #   let a loop have k_mu links in direction mu (sum_mu k_mu = P_L).
    #   Each link of direction mu appears in exactly k_mu translates, contributing
    #   V * (k_mu / (sqrt(N) V))^2 = k_mu^2 / (N V).
    #   For C_{++}(r, T) (2r links in dir 1, 2T links in dir 4, 4 links in dir 2):
    #     sum k_mu^2 = (2r)^2 + (2T)^2 + 4^2 = 4 r^2 + 4 T^2 + 16.
    #   For C_{+-}(r, T) (2r links in dir 1, 2T links in dir 4, 4 links in dir 2):
    #     same directional link count: sum k_mu^2 = 4 r^2 + 4 T^2 + 16!
    #   Therefore by triangle inequality on C_hyb = (C_{++} +/- C_{+-})/2:
    #     ||grad C_hat_{Sigma_g^+ / Pi_u}(r, T)||_HS^2 <= (4 r^2 + 4 T^2 + 16) / (N V)!
    #   At r = 1, T = 1: 4 + 4 + 16 = 24 -> ||grad||^2 <= 24 / (N V)!
    #   V * Var <= 24 / (N kappa_QCD), Herbst rate c_hyb = N kappa_QCD / 48!
    # ------------------------------------------------------------------
    t3_cases = [
        (3, 2, 1, 200, 3, 1, 1, 1),
        (3, 2, 1, 100, 3, 1, 1, 1),
        (3, 2, 1, 100, 4, 1, 1, 1),
        (3, 2, 1, 80,  4, 1, 1, 1),
        (4, 2, 1, 100, 3, 1, 1, 1),
        (4, 2, 1, 100, 4, 1, 1, 1),
        (6, 2, 1, 100, 3, 1, 1, 1),
        (8, 2, 1, 100, 3, 1, 1, 1),
    ]
    table3 = []
    for N, Nf, g_num, g_den, m_num, m_den, r, T in t3_cases:
        gamma = iv_rat(g_num, g_den)
        m = iv_rat(m_num, m_den)
        kap = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma) - mp.iv.mpf(Nf) * (m + mp.iv.mpf(1)) / (mp.iv.mpf(2) * m * m)
        assert iv_lo(kap) > 0
        K_loop = 4 * r * r + 4 * T * T + 16
        var_ub = mp.iv.mpf(K_loop) / (mp.iv.mpf(N) * kap)
        c_hyb = (mp.iv.mpf(N) * kap) / mp.iv.mpf(2 * K_loop)
        assert iv_lo(c_hyb) > 0
        table3.append({
            "N": N, "Nf": Nf,
            "gamma_num": g_num, "gamma_den": g_den, "gamma_label": f"{g_num}/{g_den}",
            "m_num": m_num, "m_den": m_den, "m_label": f"{m_num}",
            "r": r, "T": T, "K_loop": K_loop,
            "kappa_lo_12": floor_scale(kap),
            "v_var_ub_hi_12": ceil_scale(var_ub),
            "c_hyb_lo_12": floor_scale(c_hyb),
        })

    payload = {
        "paper_id": "ARR-2026-63ABHMD3VA9YPSZ4",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_su2_tube_hybrid_gap": table1,
        "table2_2d_t0_overlap": table2,
        "table3_4d_qcd_hybrid_conc": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")


if __name__ == "__main__":
    main()
