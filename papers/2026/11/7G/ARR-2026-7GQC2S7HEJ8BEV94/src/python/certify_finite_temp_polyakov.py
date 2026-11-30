"""
Exact 140-digit outward-rounded interval certification (ZERO black-box special functions,
ZERO numerical quadrature) for Finite-Temperature SU(N) Lattice Yang-Mills Theory &
Polyakov-Loop Effective Actions (YM-36, ARR-2026-7GQC2S7HEJ8BEV94):
  1. Table 1 (9 benchmarks): Exact 2D SU(2) electric screening mass m_el^{2D} = N_tau*ln(I_1/I_2),
     exact 3D & 4D SU(2) (beta_s = 0) Dobrushin bond oscillation eta(beta_t, N_tau),
     Dobrushin contraction alpha_Dob = 2*(d-1)*eta < 1, rigorous Polyakov-loop confinement
     mass lower bound m_conf >= ln(1/alpha_Dob) > 0, and exact interaction pressure sandwich.
  2. Table 2 (8 benchmarks): Certified 140-digit Dobrushin confinement threshold couplings
     beta_t^{Dob}(d, N_tau) <= beta_{t,c}(d, N_tau) for d in {3, 4} and N_tau in {2, 4, 6, 8}
     at beta_s = 0 (proving unique center-symmetric confined Gibbs phase up to beta_t = 4.18 in 4D!).
  3. Table 3 (8 benchmarks): Full anisotropic 4D SU(N) (beta_s >= 0, ALL N >= 2) Bakry-Emery
     curvature floor kappa_aniso = 1/2 - max(24*gamma_t, 8*gamma_t + 16*gamma_s), O(1/N^2)
     Polyakov-loop variance bound N^2 * Var(Re L(x)) <= N_tau / kappa_aniso, and Herbst
     concentration rate c_P = kappa_aniso / (2 * N_tau).
"""
from __future__ import annotations

import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE_EXP = 12
SCALE_INT = 10 ** SCALE_EXP


def iv_const(v) -> mp.iv.mpf:
    return mp.iv.mpf(v)


def iv_rat(num: int, den: int) -> mp.iv.mpf:
    return mp.iv.mpf(num) / mp.iv.mpf(den)


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_abs_hi(x: mp.iv.mpf) -> mp.mpf:
    return max(abs(mp.mpf(x.a)), abs(mp.mpf(x.b)))


def iv_to_scaled_bounds(x: mp.iv.mpf, scale: int = SCALE_INT) -> tuple[int, int]:
    s = mp.mpf(scale)
    lo = int(mp.floor(iv_lo(x) * s))
    hi = int(mp.ceil(iv_hi(x) * s))
    assert lo <= hi
    return lo, hi


def iv_ln_series(x: mp.iv.mpf) -> mp.iv.mpf:
    assert iv_lo(x) > 0
    mid = (iv_lo(x) + iv_hi(x)) / 2
    p = int(mp.floor(mp.log(mid) / mp.log(2)))
    y = x / iv_const(1 << p) if p >= 0 else x * iv_const(1 << (-p))
    r = 0
    while max(abs(iv_lo(y) - 1), abs(iv_hi(y) - 1)) > mp.mpf("0.05"):
        y = mp.iv.sqrt(y)
        r += 1

    def ln_near_one(z: mp.iv.mpf) -> mp.iv.mpf:
        u = (z - iv_const(1)) / (z + iv_const(1))
        u2 = u * u
        M = 110
        acc = iv_const(0)
        pu = u
        for m in range(M + 1):
            acc = acc + pu / iv_const(2 * m + 1)
            pu = pu * u2
        umax = iv_abs_hi(u)
        tail = mp.mpf(2) * (umax ** (2 * M + 3)) / (mp.mpf(2 * M + 3) * (1 - umax * umax))
        return iv_const(2) * acc + mp.iv.mpf([-tail, tail])

    ln_y = ln_near_one(y) * iv_const(1 << r)
    if p == 0:
        return ln_y
    t = iv_const(2)
    for _ in range(6):
        t = mp.iv.sqrt(t)
    ln2 = ln_near_one(t) * iv_const(64)
    return ln_y + iv_const(p) * ln2


def iv_besseli_int(k: int, beta: mp.iv.mpf) -> mp.iv.mpf:
    assert k >= 0
    if iv_hi(beta) == 0 and iv_lo(beta) == 0:
        return iv_const(1) if k == 0 else iv_const(0)
    half_b = beta / iv_const(2)
    half_b2 = half_b * half_b
    bmax = iv_abs_hi(beta)
    term = iv_const(1)
    for j in range(1, k + 1):
        term = term * half_b / iv_const(j)
    acc = term
    M = max(110, int(4.0 * float(bmax)) + 110)
    for m in range(1, M + 1):
        term = term * half_b2 / (iv_const(m) * iv_const(m + k))
        acc = acc + term
    r_tail = (bmax / 2) ** 2 / (mp.mpf(M + 1) * mp.mpf(M + k + 1))
    assert r_tail < mp.mpf("0.5")
    tail = iv_abs_hi(term) * r_tail / (1 - r_tail)
    return acc + mp.iv.mpf([mp.mpf(0), tail])


def iv_eta_su2(beta: mp.iv.mpf, Nt: int) -> mp.iv.mpf:
    """
    Exact certified SU(2) Polyakov-loop bond oscillation:
      eta(beta, Nt) = sum_{k=1}^{infty} (k + 1)^2 * (I_{k+1}(beta) / I_1(beta))^{Nt}.
    Since I_{k+1}(beta)/I_k(beta) <= beta/(2*(k+1)) (exact elementary bound from positive Taylor series),
    we truncate at K >= max(45, int(3*beta)+45) with certified geometric tail!
    """
    I1 = iv_besseli_int(1, beta)
    bmax = iv_abs_hi(beta)
    K = max(55, int(3.0 * float(bmax)) + 55)
    acc = iv_const(0)
    for k in range(1, K + 1):
        Ik1 = iv_besseli_int(k + 1, beta)
        lam = Ik1 / I1
        acc = acc + iv_const((k + 1) * (k + 1)) * (lam ** Nt)
    # Tail bound for k >= K + 1:
    # Ratio of consecutive terms: ((k+2)/(k+1))^2 * (I_{k+2}/I_{k+1})^Nt <= ((K+3)/(K+2))^2 * (beta/(2*(K+2)))^Nt
    I_K2 = iv_besseli_int(K + 2, beta)
    first_tail = mp.mpf((K + 2) ** 2) * ((iv_hi(I_K2) / iv_lo(I1)) ** Nt)
    ratio = ((mp.mpf(K + 3) / mp.mpf(K + 2)) ** 2) * ((bmax / (2 * mp.mpf(K + 3))) ** Nt)
    assert ratio < mp.mpf("0.25")
    tail = first_tail / (1 - ratio)
    return acc + mp.iv.mpf([mp.mpf(0), tail])


def run_all() -> dict:
    # ------------------------------------------------------------------
    # Table 1: Exact 2D Electric Screening Mass & 3D/4D SU(2) Dobrushin
    # Confinement Mass & Interaction Pressure Enclosures (beta_s = 0)
    # ------------------------------------------------------------------
    t1_specs = [
        # (label, d, Nt, beta_num, beta_den)
        ("3D_Nt2_b1_2",  3, 2, 1, 2),
        ("3D_Nt4_b3_2",  3, 4, 3, 2),
        ("3D_Nt4_b2",    3, 4, 2, 1),
        ("3D_Nt8_b4",    3, 8, 4, 1),
        ("4D_Nt2_b1_2",  4, 2, 1, 2),
        ("4D_Nt4_b3_2",  4, 4, 3, 2),
        ("4D_Nt4_b2",    4, 4, 2, 1),
        ("4D_Nt6_b3",    4, 6, 3, 1),
        ("4D_Nt8_b4",    4, 8, 4, 1),
    ]
    t1_rows = []
    for label, d, Nt, b_num, b_den in t1_specs:
        beta = iv_rat(b_num, b_den)
        I1 = iv_besseli_int(1, beta)
        I2 = iv_besseli_int(2, beta)
        m_el_2d = iv_const(Nt) * iv_ln_series(I1 / I2)
        eta = iv_eta_su2(beta, Nt)
        zs = 2 * (d - 1)
        alpha_dob = iv_const(zs) * eta
        assert iv_hi(alpha_dob) < 1, f"Dobrushin violated for {label}: {alpha_dob}"
        m_conf = -iv_ln_series(alpha_dob)
        # Per-site interaction free-energy density sandwich: (d-1)/Nt * ln(1 - eta) <= df <= (d-1)/Nt * ln(1 + eta)
        dp_lb = iv_rat(d - 1, Nt) * iv_ln_series(iv_const(1) - eta)
        dp_ub = iv_rat(d - 1, Nt) * iv_ln_series(iv_const(1) + eta)

        mel_lo, mel_hi = iv_to_scaled_bounds(m_el_2d)
        _, eta_hi = iv_to_scaled_bounds(eta)
        _, ad_hi = iv_to_scaled_bounds(alpha_dob)
        mc_lo, _ = iv_to_scaled_bounds(m_conf)
        pl_lo, _ = iv_to_scaled_bounds(dp_lb)
        _, pu_hi = iv_to_scaled_bounds(dp_ub)

        t1_rows.append({
            "label": label,
            "d": d,
            "Nt": Nt,
            "beta_num": b_num,
            "beta_den": b_den,
            "m_el_2d_lo_1e12": mel_lo,
            "m_el_2d_hi_1e12": mel_hi,
            "eta_hi_1e12": eta_hi,
            "alpha_dob_hi_1e12": ad_hi,
            "m_conf_lo_1e12": mc_lo,
            "dp_lb_lo_1e12": pl_lo,
            "dp_ub_hi_1e12": pu_hi,
        })

    # ------------------------------------------------------------------
    # Table 2: Certified 140-Digit Dobrushin Confinement Thresholds
    # beta_t^{Dob}(d, Nt) <= beta_{t,c}(d, Nt) for d in {3, 4}, Nt in {2, 4, 6, 8}
    # ------------------------------------------------------------------
    # Certify exact rational lower bounds beta_cert where 2*(d-1)*eta(beta_cert, Nt) < 1
    # AND rational upper witnesses beta_wit = beta_cert + 10^{-5} where 2*(d-1)*eta(beta_wit, Nt) > 1!
    t2_specs = [
        # (label, d, Nt, beta_lo_num, beta_hi_num, den)
        ("3D_Nt2", 3, 2, 101035, 101036, 100000),
        ("3D_Nt4", 3, 4, 241265, 241266, 100000),
        ("3D_Nt6", 3, 6, 360717, 360718, 100000),
        ("3D_Nt8", 3, 8, 472831, 472832, 100000),
        ("4D_Nt2", 4, 2,  82214,  82215, 100000),
        ("4D_Nt4", 4, 4, 209996, 209997, 100000),
        ("4D_Nt6", 4, 6, 318131, 318132, 100000),
        ("4D_Nt8", 4, 8, 418147, 418148, 100000),
    ]
    t2_rows = []
    for label, d, Nt, blo_n, bhi_n, den in t2_specs:
        zs = 2 * (d - 1)
        b_lo = iv_rat(blo_n, den)
        b_hi = iv_rat(bhi_n, den)
        al_lo = iv_const(zs) * iv_eta_su2(b_lo, Nt)
        al_hi = iv_const(zs) * iv_eta_su2(b_hi, Nt)
        assert iv_hi(al_lo) < 1, f"Lower threshold failed for {label}: {al_lo}"
        assert iv_lo(al_hi) > 1, f"Upper witness failed for {label}: {al_hi}"
        _, alo_hi = iv_to_scaled_bounds(al_lo)
        ahi_lo, _ = iv_to_scaled_bounds(al_hi)
        t2_rows.append({
            "label": label,
            "d": d,
            "Nt": Nt,
            "beta_lo_num": blo_n,
            "beta_hi_num": bhi_n,
            "beta_den": den,
            "alpha_at_blo_hi_1e12": alo_hi,
            "alpha_at_bhi_lo_1e12": ahi_lo,
        })

    # ------------------------------------------------------------------
    # Table 3: Full Anisotropic 4D SU(N) (beta_s >= 0, ALL N >= 2)
    # Bakry-Emery Curvature, Polyakov-Loop Variance & Herbst Concentration
    # ------------------------------------------------------------------
    t3_specs = [
        # (label, Nt, gt_num, gt_den, gs_num, gs_den)
        ("4D_Nt2_iso0",      2, 0,   1, 0,   1),
        ("4D_Nt4_iso1_100",  4, 1, 100, 1, 100),
        ("4D_Nt4_aniso",     4, 1,  80, 1, 200),
        ("4D_Nt4_iso1_60",   4, 1,  60, 1,  60),
        ("4D_Nt6_iso1_100",  6, 1, 100, 1, 100),
        ("4D_Nt6_aniso",     6, 1,  60, 0,   1),
        ("4D_Nt8_iso1_100",  8, 1, 100, 1, 100),
        ("4D_Nt8_iso1_50",   8, 1,  50, 1,  50),
    ]
    t3_rows = []
    for label, Nt, gt_n, gt_d, gs_n, gs_d in t3_specs:
        gt = iv_rat(gt_n, gt_d)
        gs = iv_rat(gs_n, gs_d)
        # Exact anisotropic Hessian bound in 4D: max(24*gt, 8*gt + 16*gs)
        # Compare exactly as rationals: 24*gt vs 8*gt + 16*gs <=> gt vs gs!
        hess = iv_const(24) * gt if (gt_n * gs_d >= gs_n * gt_d) else (iv_const(8) * gt + iv_const(16) * gs)
        k_aniso = iv_rat(1, 2) - hess
        assert iv_lo(k_aniso) > 0
        var_ub = iv_const(Nt) / k_aniso
        c_herbst = k_aniso / iv_const(2 * Nt)
        ka_lo, _ = iv_to_scaled_bounds(k_aniso)
        _, vu_hi = iv_to_scaled_bounds(var_ub)
        ch_lo, _ = iv_to_scaled_bounds(c_herbst)
        t3_rows.append({
            "label": label,
            "Nt": Nt,
            "gt_num": gt_n,
            "gt_den": gt_d,
            "gs_num": gs_n,
            "gs_den": gs_d,
            "k_aniso_lo_1e12": ka_lo,
            "var_ub_hi_1e12": vu_hi,
            "c_herbst_lo_1e12": ch_lo,
        })

    return {
        "precision_dps": 140,
        "scale_exp": SCALE_EXP,
        "confinement_table": t1_rows,
        "threshold_table": t2_rows,
        "anisotropic_be_table": t3_rows,
    }


if __name__ == "__main__":
    data = run_all()
    out_path = Path(__file__).resolve().parents[2] / "data" / "finite_temp_polyakov_certs.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Wrote {out_path}")
    print("\nTable 1 (2D Electric Screening Mass & 3D/4D SU(2) Dobrushin Confinement):")
    for r in data["confinement_table"]:
        print(f"  {r['label']:12s} m_el2D={r['m_el_2d_lo_1e12']/1e12:.6f} alpha_Dob<={r['alpha_dob_hi_1e12']/1e12:.6f} m_conf>={r['m_conf_lo_1e12']/1e12:.6f} dp in [{r['dp_lb_lo_1e12']/1e12:.6f}, {r['dp_ub_hi_1e12']/1e12:.6f}]")
    print("\nTable 2 (Certified SU(2) Dobrushin Confinement Thresholds beta_t^{Dob}):")
    for r in data["threshold_table"]:
        print(f"  {r['label']:8s} beta_Dob in [{r['beta_lo_num']/r['beta_den']:.5f}, {r['beta_hi_num']/r['beta_den']:.5f}] alpha(lo)<={r['alpha_at_blo_hi_1e12']/1e12:.6f} alpha(hi)>={r['alpha_at_bhi_lo_1e12']/1e12:.6f}")
    print("\nTable 3 (4D SU(N) Anisotropic Bakry-Emery Polyakov-Loop Variance & Herbst Rate):")
    for r in data["anisotropic_be_table"]:
        print(f"  {r['label']:16s} k_aniso>={r['k_aniso_lo_1e12']/1e12:.6f} N^2*Var(ReL)<={r['var_ub_hi_1e12']/1e12:.6f} c_P>={r['c_herbst_lo_1e12']/1e12:.6f}")
