"""
Exact 140-digit interval arithmetic certification for YM-78:
Non-Perturbative Bounds for Yang-Mills Wilson Gradient Flow:
All-Coupling Energy Monotonicity, Exact SU(2) Single-Plaquette Flow Relaxation,
and 4D Bakry-Emery Concentration.

Paper ID: ARR-2026-1WPNN388AB912SKV

ZERO black-box special functions, ZERO numerical quadrature.
All modified Bessel functions I_n(beta) are computed from exact power series
with explicit geometric tail bounds at true 140-digit mpmath.iv precision
(BOTH mp.mp.dps = 140 AND mp.iv.dps = 140).
All outward-rounded decimal strings use exact integer divmod arithmetic.
"""

import json
import os
from fractions import Fraction
import mpmath as mp

# CRITICAL: Set BOTH mp.mp.dps and mp.iv.dps to 140!
mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12


def iv_lo(x):
    return mp.mpf(x.a)


def iv_hi(x):
    return mp.mpf(x.b)


def iv_to_int_bounds(x, scale=SCALE):
    s = mp.iv.mpf(scale)
    xs = x * s
    lo = int(mp.floor(iv_lo(xs)))
    hi = int(mp.ceil(iv_hi(xs)))
    assert lo <= hi, f"Interval inversion: {lo} > {hi}"
    return lo, hi


def fmt6_lo(x12):
    """Exact outward-rounded downward 6-decimal string from scale-10^12 integer."""
    if x12 < 0:
        raise ValueError(f"Expected non-negative integer, got {x12}")
    lo6 = x12 // 10**6
    q, rem = divmod(lo6, 10**6)
    return f"{q}.{rem:06d}"


def fmt6_hi(x12):
    """Exact outward-rounded upward 6-decimal string from scale-10^12 integer."""
    if x12 < 0:
        raise ValueError(f"Expected non-negative integer, got {x12}")
    hi6 = (x12 + 10**6 - 1) // 10**6
    q, rem = divmod(hi6, 10**6)
    return f"{q}.{rem:06d}"


def fmt_sci_hi(x_iv, sig=4):
    """Outward-rounded upward scientific notation from mp.iv interval."""
    val = iv_hi(x_iv)
    assert val > 0
    e = int(mp.floor(mp.log10(val)))
    scaled = val * mp.power(10, sig - 1 - e)
    m_int = int(mp.ceil(scaled))
    if m_int >= 10**sig:
        m_int //= 10
        e += 1
    q, rem = divmod(m_int, 10**(sig - 1))
    return f"{q}.{rem:0{sig-1}d}e{e:+03d}"


def iv_bessel_i(n, beta_iv, M=120):
    """
    Rigorous interval enclosure for I_n(beta) = sum_{m=0}^infty (beta/2)^{n+2m} / (m! (n+m)!).
    Uses M terms plus rigorous geometric tail bound.
    """
    assert n >= 0
    if iv_hi(beta_iv) == 0 and iv_lo(beta_iv) == 0:
        return mp.iv.mpf(1) if n == 0 else mp.iv.mpf(0)
    half_b = beta_iv / mp.iv.mpf(2)
    hb2 = half_b * half_b
    # term_0 = (beta/2)^n / n!
    fact_n = mp.iv.mpf(1)
    for k in range(2, n + 1):
        fact_n *= mp.iv.mpf(k)
    term = (half_b ** n) / fact_n
    total = term
    for m in range(1, M + 1):
        term = term * hb2 / mp.iv.mpf(m * (n + m))
        total += term
    # Next term (m = M + 1)
    next_term = term * hb2 / mp.iv.mpf((M + 1) * (n + M + 1))
    # Ratio for subsequent terms is bounded by r = (beta/2)^2 / ((M+2)*(n+M+2))
    r_hi = iv_hi(hb2) / mp.mpf((M + 2) * (n + M + 2))
    assert r_hi < mp.mpf("0.5"), f"Tail ratio too large: {r_hi}"
    tail_hi = iv_hi(next_term) / (mp.mpf(1) - r_hi)
    return total + mp.iv.mpf([mp.mpf(0), tail_hi])


def exact_su2_beta0_ew(t_iv):
    """
    Exact elementary closed form for beta = 0:
    <E_W(t)>_{beta=0} = 2 e^{-8t} (3 + e^{-4t}) / (1 + e^{-4t})^3.
    """
    e4 = mp.iv.exp(-mp.iv.mpf(4) * t_iv)
    e8 = e4 * e4
    num = mp.iv.mpf(2) * e8 * (mp.iv.mpf(3) + e4)
    den = (mp.iv.mpf(1) + e4) ** 3
    return num / den


def exact_su2_beta_gt0_ew(beta_iv, t_iv, K=140):
    """
    Exact all-coupling, all-flow-time Bessel-Poisson series for <E_W(t)>_beta (beta > 0):
    <E_W(t)>_beta = (beta e^{-4t} / I_1(beta)) * [a_0(beta) + 2 sum_{k=1}^infty (-rho)^k a_k(beta)],
    where rho = tanh(2t) = (1 - e^{-4t}) / (1 + e^{-4t}), and
    a_k(beta) = (1/2) I_k - (1/8)(I_{|k-1|} + I_{k+1}) - (1/4)(I_{|k-2|} + I_{k+2}) + (1/8)(I_{|k-3|} + I_{k+3}).
    """
    e4 = mp.iv.exp(-mp.iv.mpf(4) * t_iv)
    rho = (mp.iv.mpf(1) - e4) / (mp.iv.mpf(1) + e4)
    # Precompute I_0 .. I_{K+3}
    I_vals = [iv_bessel_i(m, beta_iv, M=120) for m in range(K + 4)]
    c_half = mp.iv.mpf(1) / mp.iv.mpf(2)
    c_qtr = mp.iv.mpf(1) / mp.iv.mpf(4)
    c_eig = mp.iv.mpf(1) / mp.iv.mpf(8)

    def a_k(k):
        return (
            c_half * I_vals[k]
            - c_eig * (I_vals[abs(k - 1)] + I_vals[k + 1])
            - c_qtr * (I_vals[abs(k - 2)] + I_vals[k + 2])
            + c_eig * (I_vals[abs(k - 3)] + I_vals[k + 3])
        )

    s = a_k(0)
    neg_rho = -rho
    p = mp.iv.mpf(1)
    for k in range(1, K + 1):
        p = p * neg_rho
        s += mp.iv.mpf(2) * p * a_k(k)

    # Rigorous tail bound for k >= K + 1:
    # |a_k(beta)| <= (3/2) * I_{k-3}(beta) <= (3/2) * I_0(beta) * (beta/2)^{k-3} / (k-3)!
    # and |(-rho)^k| <= rho_hi^k <= 1.
    b_half_hi = iv_hi(beta_iv) / mp.mpf(2)
    rho_hi = iv_hi(rho)
    I0_hi = iv_hi(I_vals[0])
    # First omitted index is k = K + 1 -> m0 = K - 2
    m0 = K - 2
    assert m0 >= 10
    ratio = b_half_hi / mp.mpf(m0 + 1)
    assert ratio < mp.mpf("0.5"), f"Series tail ratio too large: {ratio}"
    fact_m0 = mp.factorial(m0)
    first_bound = (mp.mpf(3) * I0_hi * (rho_hi ** (K + 1)) * (b_half_hi ** m0)) / fact_m0
    tail_hi = first_bound / (mp.mpf(1) - ratio)
    s += mp.iv.mpf([-tail_hi, tail_hi])

    pref = beta_iv * e4 / I_vals[1]
    return pref * s, I_vals[0], I_vals[1], I_vals[2]


def exact_su2_ew0_and_ainf(beta_num):
    """Exact <E_W(0)>_beta, A_inf(beta), and D(0) = <4 sin^2 theta>_beta."""
    if beta_num == 0:
        ew0 = mp.iv.mpf(1)
        ainf = mp.iv.mpf(6)
        d0 = mp.iv.mpf(3)
        return ew0, ainf, d0
    b = mp.iv.mpf(beta_num)
    I0 = iv_bessel_i(0, b)
    I1 = iv_bessel_i(1, b)
    I2 = iv_bessel_i(2, b)
    I3 = iv_bessel_i(3, b)
    # <E_W(0)>_beta = 1 - <cos theta>_beta = 1 - I_2(beta)/I_1(beta)
    ew0 = mp.iv.mpf(1) - I2 / I1
    # A_inf(beta) = 4*beta*(I_0/I_1 - 1) - 2
    ainf = mp.iv.mpf(4) * b * (I0 / I1 - mp.iv.mpf(1)) - mp.iv.mpf(2)
    # <D(0)>_beta = <4 sin^2 theta>_beta = (beta / (pi I_1)) int_0^pi 4 sin^4 theta e^{beta cos theta} dtheta
    # sin^4 theta = 3/8 - (1/2) cos 2theta + (1/8) cos 4theta
    # Wait: 4 sin^4 theta = 3/2 - 2 cos 2theta + (1/2) cos 4theta
    I4 = iv_bessel_i(4, b)
    d0 = (b / I1) * (mp.iv.mpf(3) / mp.iv.mpf(2) * I0 - mp.iv.mpf(2) * I2 + mp.iv.mpf(1) / mp.iv.mpf(2) * I4)
    return ew0, ainf, d0


def build_certifications():
    # TABLE 1: Exact SU(2) single-plaquette Wilson gradient flow benchmarks
    # (beta, t_str, t_frac) covering strong-to-weak coupling and flow times
    t1_specs = [
        (0, "0.00", Fraction(0, 1)),
        (0, "0.05", Fraction(1, 20)),
        (0, "0.10", Fraction(1, 10)),
        (0, "0.25", Fraction(1, 4)),
        (0, "0.50", Fraction(1, 2)),
        (1, "0.10", Fraction(1, 10)),
        (1, "0.25", Fraction(1, 4)),
        (2, "0.10", Fraction(1, 10)),
        (2, "0.25", Fraction(1, 4)),
        (4, "0.10", Fraction(1, 10)),
        (4, "0.25", Fraction(1, 4)),
        (8, "0.10", Fraction(1, 10)),
    ]

    table1 = []
    for beta_int, t_str, t_frac in t1_specs:
        t_iv = mp.iv.mpf(t_frac.numerator) / mp.iv.mpf(t_frac.denominator)
        ew0, ainf, d0 = exact_su2_ew0_and_ainf(beta_int)
        if beta_int == 0:
            ew_t = exact_su2_beta0_ew(t_iv)
        else:
            b_iv = mp.iv.mpf(beta_int)
            ew_t, _, _, _ = exact_su2_beta_gt0_ew(b_iv, t_iv, K=140)
        e_m8t = mp.iv.exp(-mp.iv.mpf(8) * t_iv)
        # Theorem 1 lower bound: e^{-8t} <E_W(0)>
        lb_t = e_m8t * ew0
        # Theorem 1 upper bound (dissipation envelope): <E_W(0)> - ((1 - e^{-8t})/8) * <D(0)>
        ub_diss = ew0 - ((mp.iv.mpf(1) - e_m8t) / mp.iv.mpf(8)) * d0
        # Theorem 2 asymptotic upper bound: e^{-8t} * A_inf(beta)
        ub_asym = e_m8t * ainf
        # Combined upper bound min(ub_diss, ub_asym)
        ub_comb = ub_diss if iv_hi(ub_diss) <= iv_lo(ub_asym) else (ub_asym if iv_hi(ub_asym) <= iv_lo(ub_diss) else ub_diss)
        # Scale function t^2 <E_W(t)>
        t2_ew = t_iv * t_iv * ew_t

        # Strict interval ordering checks (when t > 0)
        if t_frac > 0:
            assert iv_hi(lb_t) < iv_lo(ew_t), f"Lower bound violated at beta={beta_int}, t={t_str}"
            assert iv_hi(ew_t) < iv_lo(ub_diss), f"Dissipation upper bound violated at beta={beta_int}, t={t_str}"
            assert iv_hi(ew_t) < iv_lo(ub_asym), f"Asymptotic upper bound violated at beta={beta_int}, t={t_str}"
        else:
            assert iv_lo(ew_t) <= iv_hi(ew0) and iv_lo(ew0) <= iv_hi(ew_t)

        lb_lo, lb_hi = iv_to_int_bounds(lb_t)
        ew_lo, ew_hi = iv_to_int_bounds(ew_t)
        ud_lo, ud_hi = iv_to_int_bounds(ub_diss)
        ua_lo, ua_hi = iv_to_int_bounds(ub_asym)
        t2_lo, t2_hi = iv_to_int_bounds(t2_ew)

        table1.append({
            "beta": beta_int,
            "t_str": t_str,
            "t_num": t_frac.numerator,
            "t_den": t_frac.denominator,
            "lb_lo": lb_lo, "lb_hi": lb_hi,
            "ew_lo": ew_lo, "ew_hi": ew_hi,
            "ub_diss_lo": ud_lo, "ub_diss_hi": ud_hi,
            "ub_asym_lo": ua_lo, "ub_asym_hi": ua_hi,
            "t2_ew_lo": t2_lo, "t2_ew_hi": t2_hi,
            "lb_str": fmt6_lo(lb_lo),
            "ew_lo_str": fmt6_lo(ew_lo),
            "ew_hi_str": fmt6_hi(ew_hi),
            "ub_diss_str": fmt6_hi(ud_hi),
            "ub_asym_str": fmt6_hi(ua_hi),
            "t2_ew_lo_str": fmt6_lo(t2_lo),
            "t2_ew_hi_str": fmt6_hi(t2_hi),
        })

    # TABLE 2: Antipodal slowing factor R_anti(beta) = A_inf(beta) / <E_W(0)>_beta (flows 6 -> 1)
    t2_betas = [0, 1, 2, 4, 8, 16]
    table2 = []
    for beta_int in t2_betas:
        ew0, ainf, d0 = exact_su2_ew0_and_ainf(beta_int)
        ratio = ainf / ew0
        ew0_lo, ew0_hi = iv_to_int_bounds(ew0)
        d0_lo, d0_hi = iv_to_int_bounds(d0)
        ainf_lo, ainf_hi = iv_to_int_bounds(ainf)
        rat_lo, rat_hi = iv_to_int_bounds(ratio)
        # Verify 1 < R_anti(beta) <= 6
        assert iv_lo(ratio) > mp.mpf(1)
        assert iv_hi(ratio) <= mp.mpf(6) + mp.mpf("1e-100")
        table2.append({
            "beta": beta_int,
            "ew0_lo": ew0_lo, "ew0_hi": ew0_hi,
            "d0_lo": d0_lo, "d0_hi": d0_hi,
            "ainf_lo": ainf_lo, "ainf_hi": ainf_hi,
            "ratio_lo": rat_lo, "ratio_hi": rat_hi,
            "ew0_str": fmt6_lo(ew0_lo),
            "d0_str": fmt6_lo(d0_lo),
            "ainf_lo_str": fmt6_lo(ainf_lo),
            "ainf_hi_str": fmt6_hi(ainf_hi),
            "ratio_lo_str": fmt6_lo(rat_lo),
            "ratio_hi_str": fmt6_hi(rat_hi),
        })

    # Check strict monotonicity of R_anti(beta) across t2_betas
    for i in range(len(table2) - 1):
        assert table2[i]["ratio_lo"] > table2[i + 1]["ratio_hi"], "R_anti not strictly decreasing!"

    # TABLE 3: 4D Bakry-Emery concentration benchmarks for flowed Wilson energy density E_W(V(t))
    # Hilbert-Schmidt metric <X, Y>_HS = Tr(X^dagger Y):
    # Ric_HS = (N/2) I, |Hess_HS S_W| <= (24*beta/N) I,
    # |Hess_HS (-N_f log det D_st)| <= N_f * (m + 1) / (2 * m^2) I (staggered quarks, bare mass m > 0).
    # Thus kappa_QCD = N/2 - 24*beta/N - N_f * (m + 1) / (2 * m^2) > 0.
    # ||grad_HS E_W(V(t))||_HS^2 <= 4 * e^{48 t} / (N * V),
    # Var(E_W(V(t))) <= 4 * e^{48 t} / (kappa_QCD * N * V),
    # P(|E_W(V(t)) - <E_W(V(t))>| >= u) <= 2 * exp(-kappa_QCD * N * V * u^2 / (8 * e^{48 t})).
    t3_specs = [
        # (label, N, Ns, Ntau, beta_frac, Nf, mq_frac, t_frac, u_frac)
        ("YM-SU3-8x8-t000",   3,  8,  8, Fraction(1, 20), 0, None,           Fraction(0, 1),   Fraction(1, 20)),
        ("YM-SU3-8x8-t002",   3,  8,  8, Fraction(1, 20), 0, None,           Fraction(1, 50),  Fraction(1, 20)),
        ("YM-SU3-12x12-t005", 3, 12, 12, Fraction(1, 20), 0, None,           Fraction(1, 20),  Fraction(1, 20)),
        ("QCD-SU3-12x12-t005",3, 12, 12, Fraction(1, 20), 2, Fraction(4, 1), Fraction(1, 20),  Fraction(1, 20)),
        ("YM-SU3-16x16-t008", 3, 16, 16, Fraction(1, 20), 0, None,           Fraction(2, 25),  Fraction(1, 20)),
        ("YM-SU4-16x16-t008", 4, 16, 16, Fraction(1, 10), 0, None,           Fraction(2, 25),  Fraction(1, 20)),
    ]

    table3 = []
    for label, N, Ns, Ntau, beta_f, Nf, mq_f, t_f, u_f in t3_specs:
        V = (Ns ** 3) * Ntau
        if Nf == 0:
            kappa_f = Fraction(N, 2) - Fraction(24, N) * beta_f
        else:
            kappa_f = Fraction(N, 2) - Fraction(24, N) * beta_f - Fraction(Nf, 1) * (mq_f + 1) / (2 * mq_f * mq_f)
        assert kappa_f > 0
        kappa_iv = mp.iv.mpf(kappa_f.numerator) / mp.iv.mpf(kappa_f.denominator)
        t_iv = mp.iv.mpf(t_f.numerator) / mp.iv.mpf(t_f.denominator)
        u_iv = mp.iv.mpf(u_f.numerator) / mp.iv.mpf(u_f.denominator)
        e48t = mp.iv.exp(mp.iv.mpf(48) * t_iv)
        # Gradient ceiling: ||grad_HS E_W(V(t))||_HS^2 <= 4 * e^{48t} / (N * V)
        grad2_ceil = mp.iv.mpf(4) * e48t / mp.iv.mpf(N * V)
        # Variance ceiling: Var(E_W(V(t))) <= grad2_ceil / kappa_QCD
        var_ceil = grad2_ceil / kappa_iv
        # Herbst exponent: c_H = kappa_QCD * u^2 / (2 * grad2_ceil) = kappa_QCD * N * V * u^2 / (8 * e^{48t})
        herbst_exp = kappa_iv * u_iv * u_iv / (mp.iv.mpf(2) * grad2_ceil)
        tail_prob = mp.iv.mpf(2) * mp.iv.exp(-herbst_exp)
        # Physical energy variance ceiling: Var(t^2 E_W_phys(V(t))) = (12 N t^2)^2 Var(E_W(V(t)))
        t2_phys_var = (mp.iv.mpf(12 * N) * t_iv * t_iv) ** 2 * var_ceil

        k_lo = (kappa_f.numerator * SCALE) // kappa_f.denominator
        k_hi = (kappa_f.numerator * SCALE + kappa_f.denominator - 1) // kappa_f.denominator
        g_lo, g_hi = iv_to_int_bounds(grad2_ceil)
        v_lo, v_hi = iv_to_int_bounds(var_ceil)
        h_lo, h_hi = iv_to_int_bounds(herbst_exp)

        table3.append({
            "label": label,
            "N": N, "Ns": Ns, "Ntau": Ntau, "V": V,
            "beta_num": beta_f.numerator, "beta_den": beta_f.denominator,
            "Nf": Nf,
            "mq_num": mq_f.numerator if mq_f else 0,
            "mq_den": mq_f.denominator if mq_f else 1,
            "t_num": t_f.numerator, "t_den": t_f.denominator,
            "u_num": u_f.numerator, "u_den": u_f.denominator,
            "kappa_num": kappa_f.numerator, "kappa_den": kappa_f.denominator,
            "kappa_lo": k_lo, "kappa_hi": k_hi,
            "grad2_lo": g_lo, "grad2_hi": g_hi,
            "var_lo": v_lo, "var_hi": v_hi,
            "herbst_lo": h_lo, "herbst_hi": h_hi,
            "kappa_str": fmt6_lo(k_lo),
            "grad2_sci": fmt_sci_hi(grad2_ceil),
            "var_sci": fmt_sci_hi(var_ceil),
            "herbst_lo_str": fmt6_lo(h_lo),
            "tail_sci": fmt_sci_hi(tail_prob),
            "t2_phys_var_sci": fmt_sci_hi(t2_phys_var) if t_f > 0 else "0",
        })

    return {
        "paper_id": "ARR-2026-1WPNN388AB912SKV",
        "scale": SCALE,
        "dps": 140,
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    os.makedirs(out_dir, exist_ok=True)
    res = build_certifications()
    out_path = os.path.join(out_dir, "certs_wilson_flow.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    print(f"Wrote {out_path}")
    print("\n--- TABLE 1 (SU(2) Single-Plaquette Wilson Flow) ---")
    for r in res["table1"]:
        print(f"beta={r['beta']} t={r['t_str']} | LB={r['lb_str']} < E_W=[{r['ew_lo_str']},{r['ew_hi_str']}] < UB_diss={r['ub_diss_str']}, UB_asym={r['ub_asym_str']} | t^2 E_W={r['t2_ew_lo_str']}")
    print("\n--- TABLE 2 (Antipodal Slowing Factor 6 -> 1) ---")
    for r in res["table2"]:
        print(f"beta={r['beta']:2d} | E_W(0)={r['ew0_str']} | D(0)={r['d0_str']} | A_inf=[{r['ainf_lo_str']},{r['ainf_hi_str']}] | R_anti=[{r['ratio_lo_str']},{r['ratio_hi_str']}]")
    print("\n--- TABLE 3 (4D Bakry-Emery Flowed Energy Concentration) ---")
    for r in res["table3"]:
        print(f"{r['label']:18s} | kappa={r['kappa_str']} | grad2<={r['grad2_sci']} | Var<={r['var_sci']} | c_H>={r['herbst_lo_str']} | tail<={r['tail_sci']} | Var(t^2 E_phys)<={r['t2_phys_var_sci']}")
