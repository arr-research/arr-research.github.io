"""
True 140-digit outward-rounded interval arithmetic certification for YM-51:
Exact Non-Perturbative Bounds for the Lattice Hadronic Vacuum Polarization (HVP)
Contribution to the Muon Anomalous Magnetic Moment (g-2):
1. All-coupling Weingarten & Combes-Thomas HVP and tail-truncation ceilings.
2. Exact rationalized Bernecker-Meyer / Brodsky-de Rafael pole integral I_QED(s).
3. 4D dynamical N_f=2 Wilson QCD Bakry-Emery HVP window variance & Herbst concentration.

Zero black-box special functions, zero numerical quadrature.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

# CRITICAL: Set BOTH mp.mp.dps and mp.iv.dps to 140.
mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent / "certs_muon_g2_hvp.json"


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(f: Fraction):
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def to_lo_int(x) -> int:
    return int(mp.floor(iv_lo(x) * SCALE))


def to_hi_int(x) -> int:
    return int(mp.ceil(iv_hi(x) * SCALE))


def fmt_lo6(x) -> str:
    v = int(mp.floor(iv_lo(x) * 10**6))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def fmt_hi6(x) -> str:
    v = int(mp.ceil(iv_hi(x) * 10**6))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def iv_geom_t2_tail(r, t_cut: int):
    """Exact closed-form sum_{t = t_cut}^inf t^2 * r^t for 0 < r < 1."""
    om = 1 - r
    return (r**t_cut) * (
        t_cut * t_cut * om * om + (2 * t_cut + 1) * r * om + 2 * r * r
    ) / (om**3)


def iv_geom_t4_sum(r, t_min: int, t_max: int):
    """Exact finite sum_{t = t_min}^{t_max} t^4 * r^t."""
    s = mp.iv.mpf(0)
    for t in range(t_min, t_max + 1):
        s += (mp.iv.mpf(t) ** 4) * (r**t)
    return s


def iv_i_qed(s):
    """
    Exact closed-form rationalized Bernecker-Meyer / Brodsky-de Rafael integral
      I_QED(s) = int_0^1 z^2(1-z)/(z^2 - s z + s) dz
    for s > 4 (all physical hadronic thresholds M > 2 m_mu) and exact s = 4.
    """
    if iv_lo(s) == 4 and iv_hi(s) == 4:
        return 8 * mp.iv.log(2) - mp.iv.mpf(11) / 2
    r = mp.iv.sqrt(s * s - 4 * s)
    zp = (s + r) / 2
    zm = (s - r) / 2
    return (
        mp.iv.mpf(1) / 2
        - s
        + (s * (s - 2) / 2) * mp.iv.log(s)
        - (s * (s * s - 4 * s + 2) / (2 * r)) * mp.iv.log(zp / zm)
    )


def build_certs() -> dict:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): All-coupling 4D Lattice HVP & Large-t Tail Ceilings
    # Normalized per color (C_V / N) and without (alpha_em/pi)^2 factor:
    #   I_HVP(t_cut) := sum_{t >= t_cut} (f_hat_BM(m_mu * t) / m_mu^2) * |C_V(t; U) / N|
    # Using |C_V(t; U)/N| <= (4 / delta_alpha^2) * exp(-2*alpha*t) and
    #   f_hat_BM(u)/m_mu^2 <= min(m_mu^2 t^4 / 36, t^2 / 2).
    # We choose alpha = (1/2) * alpha_max(kappa) where alpha_max = ln((1 - 6*kappa)/(2*kappa)),
    # so exp(alpha) = sqrt((1 - 6*kappa)/(2*kappa)) and delta_alpha = 1 - 6*kappa - sqrt(2*kappa*(1 - 6*kappa)).
    # (kappa_frac, m_mu_frac, t_cut)
    # ------------------------------------------------------------------
    t1_specs = [
        (Fraction(1, 20), Fraction(1, 10), 2),
        (Fraction(1, 20), Fraction(1, 10), 4),
        (Fraction(1, 20), Fraction(1, 10), 6),
        (Fraction(1, 16), Fraction(1, 10), 4),
        (Fraction(1, 16), Fraction(1, 10), 8),
        (Fraction(1, 12), Fraction(1, 10), 6),
        (Fraction(1, 12), Fraction(1, 20), 6),
        (Fraction(1, 10), Fraction(1, 10), 10),
    ]
    table1 = []
    for idx, (kap_f, mmu_f, t_cut) in enumerate(t1_specs, start=1):
        kap = iv_frac(kap_f)
        mmu = iv_frac(mmu_f)
        e_amax = (1 - 6 * kap) / (2 * kap)
        e_a = mp.iv.sqrt(e_amax)
        alpha = mp.iv.log(e_a)
        delta_a = 1 - 6 * kap - 2 * kap * e_a
        assert iv_lo(alpha) > 0 and iv_lo(delta_a) > 0
        r = 1 / (e_a * e_a)  # exp(-2*alpha) = 2*kappa / (1 - 6*kappa)
        # Split tail at t_split = floor(sqrt(18)/m_mu): for t <= t_split use m_mu^2 t^4 / 36, else t^2 / 2
        # Always valid upper bound: sum_{t >= t_cut} min(m_mu^2 t^4 / 36, t^2 / 2) * r^t
        # <= (t^2/2 tail from max(t_cut, t_split+1)) + (m_mu^2/36 finite sum from t_cut to t_split)
        t_split = int(mp.floor(mp.sqrt(18) / iv_hi(mmu)))
        if t_cut <= t_split:
            s_small = (mmu * mmu / 36) * iv_geom_t4_sum(r, t_cut, t_split)
            s_large = iv_geom_t2_tail(r, t_split + 1) / 2
            kernel_tail = s_small + s_large
        else:
            kernel_tail = iv_geom_t2_tail(r, t_cut) / 2
        # Full-sum upper bound from t=1
        s_full = (mmu * mmu / 36) * iv_geom_t4_sum(r, 1, t_split) + iv_geom_t2_tail(r, t_split + 1) / 2
        hvp_tail_ceil = (4 / (delta_a * delta_a)) * kernel_tail
        hvp_full_ceil = (4 / (delta_a * delta_a)) * s_full
        assert iv_hi(hvp_tail_ceil) < iv_lo(hvp_full_ceil)
        table1.append({
            "row": idx,
            "kappa": str(kap_f),
            "m_mu": str(mmu_f),
            "t_cut": t_cut,
            "alpha_lo": to_lo_int(alpha),
            "hvp_full_hi": to_hi_int(hvp_full_ceil),
            "hvp_tail_hi": to_hi_int(hvp_tail_ceil),
            "alpha_lo6": fmt_lo6(alpha),
            "hvp_full_hi6": fmt_hi6(hvp_full_ceil),
            "hvp_tail_hi6": fmt_hi6(hvp_tail_ceil),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact Rationalized QED Pole Integral I_QED(s)
    # Physical & benchmark ratios s = (M / m_mu)^2:
    #   s = 4 (2 m_mu exact threshold), s = 7 (~ (2 m_pi / m_mu)^2),
    #   s = 10, s = 53 (~ (m_rho / m_mu)^2), s = 93 (~ (m_phi / m_mu)^2),
    #   s = 858 (~ (m_{J/psi} / m_mu)^2).
    # Also certify exact ratio 3 * s * I_QED(s) in (1/4, 1) approaching 1 as s -> inf!
    # ------------------------------------------------------------------
    t2_specs = [4, 7, 10, 53, 93, 858]
    table2 = []
    for idx, s_int in enumerate(t2_specs, start=1):
        s_iv = mp.iv.mpf(s_int)
        iq = iv_i_qed(s_iv)
        ratio = 3 * s_iv * iq
        assert iv_lo(iq) > 1 / (12 * iv_hi(s_iv))
        assert iv_hi(iq) < 1 / (3 * iv_lo(s_iv))
        assert mp.mpf("0.25") < iv_lo(ratio) and iv_hi(ratio) < 1
        table2.append({
            "row": idx,
            "s": s_int,
            "i_qed_lo": to_lo_int(iq),
            "i_qed_hi": to_hi_int(iq),
            "ratio_lo": to_lo_int(ratio),
            "ratio_hi": to_hi_int(ratio),
            "i_qed_6": [fmt_lo6(iq), fmt_hi6(iq)],
            "ratio_6": [fmt_lo6(ratio), fmt_hi6(ratio)],
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): 4D Dynamical N_f = 2 Wilson QCD Bakry-Emery
    # HVP Window Curvature kappa_QCD^W, normalized window variance ceiling
    #   V * Var(a_bar_win / N) <= L_tilde^2 / kappa_QCD^W,
    # and Herbst sub-Gaussian rate constant c_win := kappa_QCD^W / (2 * L_tilde^2)
    # where window [t_0, t_1] = [2, 6], m_mu = 1/10, and
    #   L_tilde = (16*kappa / (sqrt(N) * m_W^2 * delta_alpha)) * sum_{t=t0}^{t1} (m_mu^2 t^4 / 36) * exp(-alpha*t).
    # (N, gamma_frac, kappa_frac)
    # ------------------------------------------------------------------
    t3_specs = [
        (2, Fraction(1, 100), Fraction(1, 64)),
        (3, Fraction(1, 100), Fraction(1, 64)),
        (3, Fraction(1, 100), Fraction(1, 48)),
        (3, Fraction(1, 80),  Fraction(1, 64)),
        (4, Fraction(1, 100), Fraction(1, 48)),
        (4, Fraction(1, 100), Fraction(1, 40)),
        (6, Fraction(1, 100), Fraction(1, 40)),
        (6, Fraction(1, 80),  Fraction(1, 40)),
    ]
    mmu_w = iv_frac(Fraction(1, 10))
    t0_w, t1_w = 2, 6
    table3 = []
    for idx, (N, gamma_f, kap_f) in enumerate(t3_specs, start=1):
        ivN = mp.iv.mpf(N)
        ivG = iv_frac(gamma_f)
        kap = iv_frac(kap_f)
        mW = 1 - 8 * kap
        kappa_ym = ivN * (mp.iv.mpf(1) / 2 - 24 * ivG)
        h_fw = 16 * kap / mW + 32 * kap * kap / (mW * mW)
        kappa_qcd = kappa_ym - h_fw
        assert iv_lo(kappa_qcd) > 0, f"kappa_QCD^W <= 0 on row {idx}"

        e_a = mp.iv.sqrt((1 - 6 * kap) / (2 * kap))
        delta_a = 1 - 6 * kap - 2 * kap * e_a
        win_sum = mp.iv.mpf(0)
        for t in range(t0_w, t1_w + 1):
            w_t = (mmu_w * mmu_w * (mp.iv.mpf(t) ** 4)) / 36
            win_sum += w_t / (e_a**t)
        # L_tilde is sqrt(V) * L_{a_bar_win / N}
        L_tilde = (16 * kap / (mp.iv.sqrt(ivN) * mW * mW * delta_a)) * win_sum
        v_var_ceil = (L_tilde * L_tilde) / kappa_qcd
        c_win = kappa_qcd / (2 * L_tilde * L_tilde)
        assert iv_lo(c_win) > 0
        table3.append({
            "row": idx,
            "N": N,
            "gamma": str(gamma_f),
            "kappa": str(kap_f),
            "kappa_qcd_lo": to_lo_int(kappa_qcd),
            "v_var_ceil_hi": to_hi_int(v_var_ceil),
            "c_win_lo": to_lo_int(c_win),
            "kappa_qcd_lo6": fmt_lo6(kappa_qcd),
            "v_var_ceil_hi6": fmt_hi6(v_var_ceil),
            "c_win_lo6": fmt_lo6(c_win),
        })

    data = {
        "paper": "YM-51",
        "scale": SCALE,
        "dps": 140,
        "table1_all_beta_hvp_tail": table1,
        "table2_exact_iqed_poles": table2,
        "table3_be4d_hvp_window": table3,
    }
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(table1)}+{len(table2)}+{len(table3)} = 22 rows, 140-digit mpmath.iv)")
    return data


if __name__ == "__main__":
    build_certs()
