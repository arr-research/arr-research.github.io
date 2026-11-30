"""
Exact 140-digit outward-rounded interval certification (ZERO black-box special functions,
ZERO numerical quadrature) for SU(N) Lattice QCD with Exact Chiral Overlap (Neuberger)
Fermions under Luscher's Admissibility Condition ||I_N - U_p||_op < eps:
  1. Covariant Bochner-Weitzenbock spectral gap mu_min(d, eps) > 0, Chebyshev exponential
     locality decay rate q(d, eps) = (mu_max - mu_min)/(mu_max + mu_min), locality mass
     m_loc = -(1/2) ln q, prefactor C_loc = 2*mu_max/(mu_min*(1 - q)), and quantitative
     topological index stability radius r_top = mu_min / d.
  2. All-coupling Luscher admissible SU(2) free-energy enclosures [f_lo, f_ub] with Nf
     massive overlap quarks (exact determinant bounds m^{n_s*N*Nf*V} <= det D_ov^{(m), Nf} <= 2^{n_s*N*Nf*V})
     using exact backward moment recurrence M_j(a) = (e^{-a} + 2a M_{j+1}(a))/(2j+1) and
     axial-gauge geodesic-ball Schur lower bounds inside B_delta(I_2) (4*delta < theta_eps).
  3. Exact volume-independent overlap fermion HMC force bound ||nabla_e S_f^{ov}||_HS
     <= n_s * Nf * sqrt(N) * (1 - m/2) / (m * mu_min(d, eps)) via Lyapunov representation.
"""
from __future__ import annotations

import json
from pathlib import Path
import mpmath as mp

# CRITICAL: Set BOTH mp.mp.dps and mp.iv.dps to 140 digits!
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
    assert lo <= hi, f"Interval inversion: {lo} > {hi}"
    return lo, hi


def iv_exp_series(x: mp.iv.mpf) -> mp.iv.mpf:
    k = 0
    y = x
    while iv_abs_hi(y) > mp.mpf("0.25"):
        y = y / iv_const(2)
        k += 1
    N = 120
    s = iv_const(1)
    term = iv_const(1)
    for n in range(1, N + 1):
        term = term * y / iv_const(n)
        s = s + term
    rad = iv_abs_hi(y)
    tail = (rad ** (N + 1)) / mp.factorial(N + 1) * mp.mpf(2)
    s = s + mp.iv.mpf([-tail, tail])
    for _ in range(k):
        s = s * s
    return s


def iv_ln_series(x: mp.iv.mpf) -> mp.iv.mpf:
    assert iv_lo(x) > 0
    mid = (iv_lo(x) + iv_hi(x)) / 2
    p = int(mp.floor(mp.log(mid) / mp.log(2)))
    if p >= 0:
        y = x / iv_const(1 << p)
    else:
        y = x * iv_const(1 << (-p))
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


def iv_pi_machin() -> mp.iv.mpf:
    """Self-contained interval pi via Machin's formula: pi/4 = 4*atan(1/5) - atan(1/239)."""
    def atan_inv(q: int) -> mp.iv.mpf:
        x = iv_rat(1, q)
        x2 = x * x
        M = 110
        acc = iv_const(0)
        p = x
        for k in range(M + 1):
            term = p / iv_const(2 * k + 1)
            acc = acc + term if k % 2 == 0 else acc - term
            p = p * x2
        tail = (mp.mpf(1) / mp.mpf(q)) ** (2 * M + 3) / mp.mpf(2 * M + 3)
        return acc + mp.iv.mpf([-tail, tail])
    return iv_const(4) * (iv_const(4) * atan_inv(5) - atan_inv(239))


def iv_sin_cos_series(x: mp.iv.mpf) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """Self-contained interval sin(x), cos(x) for |x| <= 1 via Taylor series."""
    assert iv_abs_hi(x) <= mp.mpf("1.5")
    x2 = x * x
    N = 70
    s_acc = x
    s_term = x
    c_acc = iv_const(1)
    c_term = iv_const(1)
    for k in range(1, N + 1):
        s_term = -s_term * x2 / iv_const((2 * k) * (2 * k + 1))
        s_acc = s_acc + s_term
        c_term = -c_term * x2 / iv_const((2 * k - 1) * (2 * k))
        c_acc = c_acc + c_term
    rad = iv_abs_hi(x)
    s_tail = (rad ** (2 * N + 3)) / mp.factorial(2 * N + 3)
    c_tail = (rad ** (2 * N + 2)) / mp.factorial(2 * N + 2)
    return (
        s_acc + mp.iv.mpf([-s_tail, s_tail]),
        c_acc + mp.iv.mpf([-c_tail, c_tail]),
    )


def iv_arcsin_series(x: mp.iv.mpf) -> mp.iv.mpf:
    """Self-contained interval arcsin(x) for |x| <= 0.1 via positive Maclaurin series."""
    assert iv_abs_hi(x) <= mp.mpf("0.2")
    x2 = x * x
    N = 90
    acc = x
    term = x
    for k in range(1, N + 1):
        # coeff ratio: ((2k-1)^2 / ((2k)*(2k+1))) * x^2
        term = term * iv_const((2 * k - 1) ** 2) * x2 / iv_const(2 * k * (2 * k + 1))
        acc = acc + term
    rad = iv_abs_hi(x)
    r_tail = rad * rad
    tail = iv_abs_hi(term) * r_tail / (1 - r_tail)
    return acc + mp.iv.mpf([-tail, tail])


def iv_M1_backward(a: mp.iv.mpf) -> mp.iv.mpf:
    """
    Purely positive backward recurrence for M_1(a) = int_0^1 u^2 exp(-a u^2) du (ZERO quadrature):
      M_j(a) = (e^{-a} + 2*a*M_{j+1}(a)) / (2j + 1),  with 0 < M_J(a) <= 1/(2J + 1).
    """
    amax = iv_hi(a)
    J = max(180, int(6.0 * float(amax)) + 180)
    ea = iv_exp_series(-a)
    two_a = iv_const(2) * a
    # Exact enclosure at level J: 0 <= M_J(a) <= 1/(2J + 1)
    M = mp.iv.mpf([mp.mpf(0), mp.mpf(1) / mp.mpf(2 * J + 1)])
    for j in range(J - 1, 0, -1):
        M = (ea + two_a * M) / iv_const(2 * j + 1)
    return M


def run_all() -> dict:
    PI = iv_pi_machin()

    # ------------------------------------------------------------------
    # Table 1: Covariant Bochner-Weitzenbock Spectral Gap, Chebyshev Locality,
    # and Quantitative Topological Index Stability Radius (d = 2, 4)
    # ------------------------------------------------------------------
    loc_specs = [
        # (label, d, eps_num, eps_den)
        ("2D_eps_1_10",  2, 1, 10),
        ("2D_eps_1_20",  2, 1, 20),
        ("2D_eps_1_50",  2, 1, 50),
        ("4D_eps_1_35",  4, 1, 35),
        ("4D_eps_1_40",  4, 1, 40),
        ("4D_eps_1_50",  4, 1, 50),
        ("4D_eps_1_80",  4, 1, 80),
        ("4D_eps_1_100", 4, 1, 100),
        ("4D_eps_1_200", 4, 1, 200),
    ]
    locality_rows = []
    for label, d, e_num, e_den in loc_specs:
        eps = iv_rat(e_num, e_den)
        comb = d * (d - 1) // 2
        mu_min_sq = iv_const(1) - iv_const(comb) * (iv_const(5) * eps + (eps * eps) / iv_const(8))
        assert iv_lo(mu_min_sq) > 0, f"Gap nonpositive for {label}: {mu_min_sq}"
        mu_min = mp.iv.sqrt(mu_min_sq)
        mu_max = iv_const(2 * d - 1)
        q = (mu_max - mu_min) / (mu_max + mu_min)
        m_loc = -iv_ln_series(q) / iv_const(2)
        c_loc = iv_const(2) * mu_max / (mu_min * (iv_const(1) - q))
        r_top = mu_min / iv_const(d)

        mm_lo, mm_hi = iv_to_scaled_bounds(mu_min)
        q_lo, q_hi = iv_to_scaled_bounds(q)
        ml_lo, ml_hi = iv_to_scaled_bounds(m_loc)
        cl_lo, cl_hi = iv_to_scaled_bounds(c_loc)
        rt_lo, rt_hi = iv_to_scaled_bounds(r_top)
        assert mm_lo > 0 and q_hi < SCALE_INT and ml_lo > 0 and rt_lo > 0

        locality_rows.append({
            "label": label,
            "d": d,
            "eps_num": e_num,
            "eps_den": e_den,
            "mu_max": 2 * d - 1,
            "mu_min_lo_1e12": mm_lo,
            "mu_min_hi_1e12": mm_hi,
            "q_hi_1e12": q_hi,
            "m_loc_lo_1e12": ml_lo,
            "c_loc_hi_1e12": cl_hi,
            "r_top_lo_1e12": rt_lo,
            "iv_width_mu": float(iv_hi(mu_min) - iv_lo(mu_min)),
        })

    # Exact critical admissibility roots of 1 - C(d,2)*(5*eps + eps^2/8) = 0:
    #   d = 2: eps^2 + 40*eps - 8 = 0  => eps_max(2) = 2*sqrt(102) - 20 ~ 0.199010
    #   d = 4: 3*eps^2 + 120*eps - 4 = 0 => eps_max(4) = 2*(sqrt(903) - 30)/3 ~ 0.033306
    eps_max_2d = iv_const(2) * mp.iv.sqrt(iv_const(102)) - iv_const(20)
    em2_lo, em2_hi = iv_to_scaled_bounds(eps_max_2d)
    eps_max_4d = iv_const(2) * (mp.iv.sqrt(iv_const(903)) - iv_const(30)) / iv_const(3)
    em4_lo, em4_hi = iv_to_scaled_bounds(eps_max_4d)

    # ------------------------------------------------------------------
    # Table 2: All-Coupling Luscher Admissible SU(2) Overlap QCD Free-Energy
    # Enclosures (4D, Nf flavors of massive overlap quarks, m in (0, 2])
    # ------------------------------------------------------------------
    fe_specs = [
        # (label, d, beta_num, beta_den, eps_num, eps_den, m_num, m_den, nf, delta_num, delta_den)
        # Note: theta_eps = 2*arcsin(eps/2) ~ eps, so 4*delta < theta_eps requires delta < eps/4!
        ("4D_b0_e1_40_m1_Nf1",    4, 0,  1, 1, 40,  1, 1, 1, 5, 1000),
        ("4D_b10_e1_40_m1_Nf1",   4, 10, 1, 1, 40,  1, 1, 1, 5, 1000),
        ("4D_b100_e1_40_m1_Nf1",  4, 100,1, 1, 40,  1, 1, 1, 5, 1000),
        ("4D_b1000_e1_40_m1_Nf1", 4, 1000,1,1, 40,  1, 1, 1, 4, 1000),
        ("4D_b10000_e1_40_m1_Nf1",4, 10000,1,1,40,  1, 1, 1, 2, 1000),
        ("4D_b100_e1_40_m0p5_Nf2",4, 100,1, 1, 40,  1, 2, 2, 5, 1000),
        ("4D_b100_e1_100_m1_Nf1", 4, 100,1, 1, 100, 1, 1, 1, 2, 1000),
        ("4D_b1000_e1_100_m1_Nf2",4, 1000,1,1, 100, 1, 1, 2, 2, 1000),
    ]
    free_energy_rows = []
    for label, d, b_num, b_den, e_num, e_den, m_num, m_den, nf, d_num, d_den in fe_specs:
        n_s = 1 << (d // 2)
        N = 2
        beta = iv_rat(b_num, b_den)
        eps = iv_rat(e_num, e_den)
        m_q = iv_rat(m_num, m_den)
        delta = iv_rat(d_num, d_den)

        # Verify strict admissibility 4*delta < theta_eps = 2*arcsin(eps/2)
        theta_eps = iv_const(2) * iv_arcsin_series(eps / iv_const(2))
        assert iv_hi(iv_const(4) * delta) < iv_lo(theta_eps), f"delta too large for {label}"

        # Upper bound: (d-1) * ln( (2*eps^3/pi) * M_1((d/2)*beta*eps^2/2) ) + n_s*N*nf*ln(2)
        b_eff = iv_const(d) * beta / iv_const(2)
        a_eff = b_eff * (eps * eps) / iv_const(2)
        M1_val = iv_M1_backward(a_eff)
        c_adm_ub = (iv_const(2) * (eps ** 3) / PI) * M1_val
        ln2 = iv_ln_series(iv_const(2))
        f_ub = iv_const(d - 1) * iv_ln_series(c_adm_ub) + iv_const(n_s * N * nf) * ln2

        # Lower bound: (d-1)*ln V(delta) - (d-1)*beta*(1 - u1^2)/(1 - q2^2) - C(d-1,2)*beta*(1 - u1^4)/(1 - q4^2) + n_s*N*nf*ln(m_q)
        sin_d, cos_d = iv_sin_cos_series(delta)
        V_d = (delta - sin_d * cos_d) / PI
        u1_d = (iv_const(2) * (sin_d ** 3)) / (iv_const(3) * (delta - sin_d * cos_d))
        sin_2d, _ = iv_sin_cos_series(delta)       # sin(2*delta/2) = sin(delta)
        sin_4d, _ = iv_sin_cos_series(iv_const(2) * delta)  # sin(4*delta/2) = sin(2*delta)
        q2 = (iv_const(2) * sin_2d) / eps
        q4 = (iv_const(2) * sin_4d) / eps
        assert iv_hi(q4) < 1
        n_trans = (d - 1) * (d - 2) // 2
        f_lb = (
            iv_const(d - 1) * iv_ln_series(V_d)
            - iv_const(d - 1) * beta * (iv_const(1) - u1_d ** 2) / (iv_const(1) - q2 ** 2)
            - iv_const(n_trans) * beta * (iv_const(1) - u1_d ** 4) / (iv_const(1) - q4 ** 2)
            + iv_const(n_s * N * nf) * iv_ln_series(m_q)
        )
        assert iv_hi(f_lb) < iv_lo(f_ub), f"FE inversion for {label}: lb={f_lb}, ub={f_ub}"

        flb_lo, _ = iv_to_scaled_bounds(f_lb)
        _, fub_hi = iv_to_scaled_bounds(f_ub)
        free_energy_rows.append({
            "label": label,
            "d": d,
            "beta_num": b_num,
            "beta_den": b_den,
            "eps_num": e_num,
            "eps_den": e_den,
            "m_num": m_num,
            "m_den": m_den,
            "nf": nf,
            "delta_num": d_num,
            "delta_den": d_den,
            "f_lb_lo_1e12": flb_lo,
            "f_ub_hi_1e12": fub_hi,
            "gap_1e12": fub_hi - flb_lo,
            "iv_width_flb": float(iv_hi(f_lb) - iv_lo(f_lb)),
            "iv_width_fub": float(iv_hi(f_ub) - iv_lo(f_ub)),
        })

    # ------------------------------------------------------------------
    # Table 3: Exact Volume-Independent Overlap Fermion HMC Force Bounds
    # ||nabla_e S_f^{ov}(U)||_HS <= n_s * Nf * sqrt(N) * (1 - m/2) / (m * mu_min(4, eps))
    # ------------------------------------------------------------------
    force_specs = [
        # (label, N, nf, eps_num, eps_den, m_num, m_den)
        ("4D_SU2_Nf1_e1_40_m1",    2, 1, 1, 40,  1, 1),
        ("4D_SU2_Nf1_e1_40_m0p2",  2, 1, 1, 40,  1, 5),
        ("4D_SU2_Nf2_e1_50_m0p5",  2, 2, 1, 50,  1, 2),
        ("4D_SU3_Nf1_e1_40_m1",    3, 1, 1, 40,  1, 1),
        ("4D_SU3_Nf2_e1_50_m0p5",  3, 2, 1, 50,  1, 2),
        ("4D_SU3_Nf2_e1_100_m0p1", 3, 2, 1, 100, 1, 10),
        ("4D_SU3_Nf3_e1_100_m0p2", 3, 3, 1, 100, 1, 5),
        ("4D_SU4_Nf2_e1_80_m0p5",  4, 2, 1, 80,  1, 2),
    ]
    force_rows = []
    for label, N, nf, e_num, e_den, m_num, m_den in force_specs:
        d = 4
        n_s = 4
        eps = iv_rat(e_num, e_den)
        m_q = iv_rat(m_num, m_den)
        mu_min_sq = iv_const(1) - iv_const(6) * (iv_const(5) * eps + (eps * eps) / iv_const(8))
        mu_min = mp.iv.sqrt(mu_min_sq)
        force_ub = iv_const(n_s * nf) * mp.iv.sqrt(iv_const(N)) * (iv_const(1) - m_q / iv_const(2)) / (m_q * mu_min)
        mm_lo, _ = iv_to_scaled_bounds(mu_min)
        fu_lo, fu_hi = iv_to_scaled_bounds(force_ub)
        force_rows.append({
            "label": label,
            "N": N,
            "nf": nf,
            "eps_num": e_num,
            "eps_den": e_den,
            "m_num": m_num,
            "m_den": m_den,
            "mu_min_lo_1e12": mm_lo,
            "force_ub_lo_1e12": fu_lo,
            "force_ub_hi_1e12": fu_hi,
            "iv_width_force": float(iv_hi(force_ub) - iv_lo(force_ub)),
        })

    return {
        "precision_dps": 140,
        "scale_exp": SCALE_EXP,
        "eps_max_2d_lo_1e12": em2_lo,
        "eps_max_2d_hi_1e12": em2_hi,
        "eps_max_4d_lo_1e12": em4_lo,
        "eps_max_4d_hi_1e12": em4_hi,
        "locality_table": locality_rows,
        "free_energy_table": free_energy_rows,
        "force_table": force_rows,
    }


if __name__ == "__main__":
    data = run_all()
    out_path = Path(__file__).resolve().parents[2] / "data" / "overlap_qcd_certs.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Wrote {out_path}")
    print(f"eps_max(4D): {data['eps_max_4d_lo_1e12']/1e12:.12f} .. {data['eps_max_4d_hi_1e12']/1e12:.12f}")
    print("\nTable 1 (Spectral gap, Chebyshev locality & topological radius):")
    for r in data["locality_table"]:
        print(f"  {r['label']:14s} mu_min >= {r['mu_min_lo_1e12']/1e12:.6f} q <= {r['q_hi_1e12']/1e12:.6f} m_loc >= {r['m_loc_lo_1e12']/1e12:.6f} r_top >= {r['r_top_lo_1e12']/1e12:.6f}")
    print("\nTable 2 (4D Admissible SU(2) Overlap QCD Free Energy):")
    for r in data["free_energy_table"]:
        print(f"  {r['label']:24s} f in [{r['f_lb_lo_1e12']/1e12:.6f}, {r['f_ub_hi_1e12']/1e12:.6f}] gap={r['gap_1e12']/1e12:.4f}")
    print("\nTable 3 (4D Overlap Fermion HMC Force Bounds):")
    for r in data["force_table"]:
        print(f"  {r['label']:24s} mu_min >= {r['mu_min_lo_1e12']/1e12:.6f} force <= {r['force_ub_hi_1e12']/1e12:.6f}")
