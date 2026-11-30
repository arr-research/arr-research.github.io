"""
Exact 140-digit interval arithmetic certification for YM-79:
Exact Non-Perturbative Bounds for Lattice Yang-Mills Topological Charge Density
Correlators: All-Coupling Reflection-Positivity Negativity, Exact 2D U(1)
Theta-Vacuum Susceptibility, and 4D Bakry-Emery Concentration.

Paper ID: ARR-2026-6259HAQ56F8F08X3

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
    assert x12 >= 0
    lo6 = x12 // 10**6
    q, rem = divmod(lo6, 10**6)
    return f"{q}.{rem:06d}"


def fmt6_hi(x12):
    assert x12 >= 0
    hi6 = (x12 + 10**6 - 1) // 10**6
    q, rem = divmod(hi6, 10**6)
    return f"{q}.{rem:06d}"


def fmt_sci_hi(x_iv, sig=4):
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
    """Rigorous interval enclosure for I_n(beta) = sum_{m=0}^infty (beta/2)^{n+2m}/(m!(n+m)!)."""
    assert n >= 0
    if iv_hi(beta_iv) == 0 and iv_lo(beta_iv) == 0:
        return mp.iv.mpf(1) if n == 0 else mp.iv.mpf(0)
    half_b = beta_iv / mp.iv.mpf(2)
    hb2 = half_b * half_b
    fact_n = mp.iv.mpf(1)
    for k in range(2, n + 1):
        fact_n *= mp.iv.mpf(k)
    term = (half_b ** n) / fact_n
    total = term
    for m in range(1, M + 1):
        term = term * hb2 / mp.iv.mpf(m * (n + m))
        total += term
    next_term = term * hb2 / mp.iv.mpf((M + 1) * (n + M + 1))
    r_hi = iv_hi(hb2) / mp.mpf((M + 2) * (n + M + 2))
    assert r_hi < mp.mpf("0.5")
    tail_hi = iv_hi(next_term) / (mp.mpf(1) - r_hi)
    return total + mp.iv.mpf([mp.mpf(0), tail_hi])


def iv_pi():
    """Machin's formula pi = 16 arctan(1/5) - 4 arctan(1/239) in pure interval arithmetic."""
    def iv_atan_inv(q_int, terms=110):
        q = mp.iv.mpf(q_int)
        q2 = q * q
        inv_q = mp.iv.mpf(1) / q
        term = inv_q
        s = term
        for k in range(1, terms + 1):
            term = -term / q2
            s += term / mp.iv.mpf(2 * k + 1)
        rem_hi = iv_hi(abs(term) / q2) / mp.mpf(2 * terms + 3)
        return s + mp.iv.mpf([-rem_hi, rem_hi])
    return mp.iv.mpf(16) * iv_atan_inv(5, 115) - mp.iv.mpf(4) * iv_atan_inv(239, 40)


def exact_2d_u1_topo(beta_iv, V2, N_max=60):
    """
    Exact 2D periodic U(1) lattice gauge theory topological charge density correlators
    for q_p = (1/(2*pi)) sin(theta_p) on V2 plaquettes:
      Z = I_0^V2 + 2 sum_{n=1}^infty I_n^V2
      C_qq(0)   = (1 / (4 pi^2 beta Z)) * sum_{n in Z} (I_n'(beta) - (n^2 / beta) I_n(beta)) I_n(beta)^{V2-1}
      C_qq(neq) = -(1 / (4 pi^2 beta^2 Z)) * sum_{n in Z} n^2 I_n(beta)^V2  (< 0 strictly!)
      chi_t     = C_qq(0) + (V2 - 1) C_qq(neq)  (> 0 strictly!)
    where I_n'(beta) = (I_{|n-1|}(beta) + I_{n+1}(beta)) / 2.
    """
    pi_iv = iv_pi()
    four_pi2 = mp.iv.mpf(4) * pi_iv * pi_iv
    I = [iv_bessel_i(n, beta_iv, M=120) for n in range(N_max + 2)]

    # Truncation tail bound for n > N_max:
    # I_n(beta) <= I_0(beta) * (beta/2)^n / n!
    b_half_hi = iv_hi(beta_iv) / mp.mpf(2)
    I0_hi = iv_hi(I[0])
    # First omitted n = N_max + 1
    n1 = N_max + 1
    ratio = b_half_hi / mp.mpf(n1 + 1)
    assert ratio < mp.mpf("0.25"), f"Tail ratio too large: {ratio}"
    I_n1_hi = I0_hi * (b_half_hi ** n1) / mp.factorial(n1)
    # Sum_{n >= n1} 2 * I_n^V2 <= 2 * I_n1^V2 / (1 - ratio^V2)
    z_tail_hi = mp.mpf(2) * (I_n1_hi ** V2) / (mp.mpf(1) - (ratio ** V2))
    # Sum_{n >= n1} 2 * n^2 * I_n^V2 <= 2 * n1^2 * I_n1^V2 / (1 - 2 * ratio^V2)
    assert 2 * (ratio ** V2) < mp.mpf("0.5")
    n2_tail_hi = mp.mpf(2) * (mp.mpf(n1) ** 2) * (I_n1_hi ** V2) / (mp.mpf(1) - mp.mpf(2) * (ratio ** V2))
    # Sum_{n >= n1} 2 * I_n' * I_n^{V2-1} <= 2 * I_{n1-1} * I_n1^{V2-1} / (1 - ratio^V2)
    Ip_tail_hi = mp.mpf(2) * iv_hi(I[N_max]) * (I_n1_hi ** (V2 - 1)) / (mp.mpf(1) - (ratio ** V2))

    Z = I[0] ** V2
    sum_n2 = mp.iv.mpf(0)
    # n = 0 contribution to sum_c0: I_0'(beta) I_0^{V2-1} = I_1 * I_0^{V2-1}
    sum_Ip = I[1] * (I[0] ** (V2 - 1))

    for n in range(1, N_max + 1):
        In_V = I[n] ** V2
        In_Vm1 = I[n] ** (V2 - 1)
        Z += mp.iv.mpf(2) * In_V
        sum_n2 += mp.iv.mpf(2 * n * n) * In_V
        Ip_n = (I[n - 1] + I[n + 1]) / mp.iv.mpf(2)
        sum_Ip += mp.iv.mpf(2) * Ip_n * In_Vm1

    Z += mp.iv.mpf([mp.mpf(0), z_tail_hi])
    sum_n2 += mp.iv.mpf([mp.mpf(0), n2_tail_hi])
    sum_Ip += mp.iv.mpf([mp.mpf(0), Ip_tail_hi])

    # C_qq(neq) = -sum_n2 / (4 pi^2 beta^2 Z); store positive magnitude |C_qq(neq)|
    abs_c_neq = sum_n2 / (four_pi2 * beta_iv * beta_iv * Z)
    # C_qq(0) = (sum_Ip - sum_n2 / beta) / (4 pi^2 beta Z)
    c0 = (sum_Ip / (four_pi2 * beta_iv * Z)) - abs_c_neq
    # chi_t = C_qq(0) - (V2 - 1) * |C_qq(neq)|
    chi_t = c0 - mp.iv.mpf(V2 - 1) * abs_c_neq
    # Scaled continuum product beta * chi_t
    beta_chi = beta_iv * chi_t
    return c0, abs_c_neq, chi_t, beta_chi


def exact_continuum_2d_chi(A_iv, K_max=40):
    """
    Exact continuum 2D U(1) topological susceptibility at physical area A > 0:
      chi_t^cont(A) = (1 / (4 pi^2)) * (1 - A * <n^2>_A)
                    = (1 / A) * <k^2>_A   (Jacobi theta_3 Poisson duality!)
    where <n^2>_A = (sum_{n in Z} n^2 e^{-A n^2 / 2}) / (sum_{n in Z} e^{-A n^2 / 2}).
    """
    pi_iv = iv_pi()
    four_pi2 = mp.iv.mpf(4) * pi_iv * pi_iv
    th = mp.iv.mpf(1)
    num = mp.iv.mpf(0)
    half_A = A_iv / mp.iv.mpf(2)
    for n in range(1, K_max + 1):
        e = mp.iv.exp(-half_A * mp.iv.mpf(n * n))
        th += mp.iv.mpf(2) * e
        num += mp.iv.mpf(2 * n * n) * e
    # Tail bound for n >= K_max + 1 (e^{-A n^2 / 2} <= e^{-A n1^2 / 2} * r^{n - n1})
    n1 = K_max + 1
    e1_hi = iv_hi(mp.iv.exp(-half_A * mp.iv.mpf(n1 * n1)))
    r_hi = iv_hi(mp.iv.exp(-half_A * mp.mpf(2 * n1 + 1)))
    assert r_hi < mp.mpf("0.1")
    th_tail = mp.mpf(2) * e1_hi / (mp.mpf(1) - r_hi)
    num_tail = mp.mpf(2) * (mp.mpf(n1) ** 2) * e1_hi / (mp.mpf(1) - mp.mpf(2) * r_hi)
    th += mp.iv.mpf([mp.mpf(0), th_tail])
    num += mp.iv.mpf([mp.mpf(0), num_tail])
    return (mp.iv.mpf(1) - A_iv * (num / th)) / four_pi2


def build_certifications():
    # TABLE 1: Exact 2D periodic U(1) lattice topological charge density correlators
    # Verifies C_qq(0) > 0, C_qq(neq) < 0, 0 < chi_t < C_qq(0), and sum_{p != p0} |C_qq| < C_qq(0)
    t1_specs = [
        (1,  4), (1,  8), (1, 16),
        (2,  4), (2,  8), (2, 16),
        (4,  8), (4, 16), (4, 32),
        (8, 16), (8, 32), (8, 64),
    ]
    table1 = []
    for beta_int, V2 in t1_specs:
        b_iv = mp.iv.mpf(beta_int)
        c0, abs_cneq, chi_t, b_chi = exact_2d_u1_topo(b_iv, V2, N_max=55)
        tail_sum = mp.iv.mpf(V2 - 1) * abs_cneq
        # Strict ordering checks
        assert iv_lo(c0) > 0
        assert iv_lo(abs_cneq) > 0
        assert iv_lo(chi_t) > 0
        assert iv_hi(chi_t) < iv_lo(c0)
        assert iv_hi(tail_sum) < iv_lo(c0)

        c0_lo, c0_hi = iv_to_int_bounds(c0)
        cn_lo, cn_hi = iv_to_int_bounds(abs_cneq)
        chi_lo, chi_hi = iv_to_int_bounds(chi_t)
        bchi_lo, bchi_hi = iv_to_int_bounds(b_chi)

        table1.append({
            "beta": beta_int,
            "V2": V2,
            "c0_lo": c0_lo, "c0_hi": c0_hi,
            "abs_cneq_lo": cn_lo, "abs_cneq_hi": cn_hi,
            "chi_lo": chi_lo, "chi_hi": chi_hi,
            "bchi_lo": bchi_lo, "bchi_hi": bchi_hi,
            "c0_lo_str": fmt6_lo(c0_lo), "c0_hi_str": fmt6_hi(c0_hi),
            "abs_cneq_sci": fmt_sci_hi(abs_cneq),
            "chi_lo_str": fmt6_lo(chi_lo), "chi_hi_str": fmt6_hi(chi_hi),
            "bchi_lo_str": fmt6_lo(bchi_lo), "bchi_hi_str": fmt6_hi(bchi_hi),
        })

    # TABLE 2: Continuum scaling convergence beta * chi_t^{2D}(beta, V2 = A * beta) -> chi_t^{cont}(A)
    # Fixed physical area A = 4 (beta = 2, 4, 8, 16) and A = 8 (beta = 2, 4, 8, 16) + exact continuum A = 4, 8, inf
    t2_specs = [
        (4, 2), (4, 4), (4, 8), (4, 16),
        (8, 2), (8, 4), (8, 8), (8, 16),
    ]
    chi_cont_4 = exact_continuum_2d_chi(mp.iv.mpf(4))
    chi_cont_8 = exact_continuum_2d_chi(mp.iv.mpf(8))
    pi_iv = iv_pi()
    chi_cont_inf = mp.iv.mpf(1) / (mp.iv.mpf(4) * pi_iv * pi_iv)
    cc4_lo, cc4_hi = iv_to_int_bounds(chi_cont_4)
    cc8_lo, cc8_hi = iv_to_int_bounds(chi_cont_8)
    cci_lo, cci_hi = iv_to_int_bounds(chi_cont_inf)

    table2 = []
    for A_int, beta_int in t2_specs:
        V2 = A_int * beta_int
        _, _, _, b_chi = exact_2d_u1_topo(mp.iv.mpf(beta_int), V2, N_max=65)
        cont_val = chi_cont_4 if A_int == 4 else chi_cont_8
        diff = abs(b_chi - cont_val)
        b_lo, b_hi = iv_to_int_bounds(b_chi)
        c_lo, c_hi = iv_to_int_bounds(cont_val)
        d_lo, d_hi = iv_to_int_bounds(diff)
        table2.append({
            "A": A_int,
            "beta": beta_int,
            "V2": V2,
            "bchi_lo": b_lo, "bchi_hi": b_hi,
            "cont_lo": c_lo, "cont_hi": c_hi,
            "diff_lo": d_lo, "diff_hi": d_hi,
            "bchi_lo_str": fmt6_lo(b_lo), "bchi_hi_str": fmt6_hi(b_hi),
            "cont_lo_str": fmt6_lo(c_lo), "cont_hi_str": fmt6_hi(c_hi),
            "diff_hi_str": fmt6_hi(d_hi),
        })

    # TABLE 3: 4D Bakry-Emery ceilings for q_slab(t), C_qq(t), chi_t^slab, and mean charge q_bar
    # ||grad_HS q_slab(s)||_HS^2 <= 15 / (N Ns^3)  =>  Ns^3 |C_qq(t)| <= Ns^3 C_qq(0) <= 15 / (N kappa)
    # ||grad_HS Q_slab||_HS^2    <= 21 Ntau / (N Ns^3) => Ns^3 chi_t^slab <= 21 / (N kappa)
    # ||grad_HS q_bar||_HS^2     <= 21 / (N V) => c_q := N kappa / 42 (P(|q_bar| >= u) <= 2 exp(-c_q V u^2))
    t3_specs = [
        (2, 0, Fraction(1, 100), None),
        (3, 0, Fraction(1, 100), None),
        (3, 0, Fraction(1, 60),  None),
        (3, 2, Fraction(1, 100), Fraction(3, 1)),
        (3, 2, Fraction(1, 100), Fraction(4, 1)),
        (4, 0, Fraction(1, 100), None),
        (4, 2, Fraction(1, 100), Fraction(3, 1)),
        (6, 2, Fraction(1, 100), Fraction(3, 1)),
    ]
    table3 = []
    for N, Nf, gamma_f, m_f in t3_specs:
        if Nf == 0:
            kappa_f = Fraction(N, 1) * (Fraction(1, 2) - 24 * gamma_f)
        else:
            kappa_f = Fraction(N, 1) * (Fraction(1, 2) - 24 * gamma_f) - Fraction(Nf, 1) * (m_f + 1) / (2 * m_f * m_f)
        assert kappa_f > 0
        cqq_ceil_f = Fraction(15, N) / kappa_f
        chi_ceil_f = Fraction(21, N) / kappa_f
        cq_f = Fraction(N, 42) * kappa_f

        def frac_bounds(fr):
            lo = (fr.numerator * SCALE) // fr.denominator
            hi = (fr.numerator * SCALE + fr.denominator - 1) // fr.denominator
            return lo, hi

        k_lo, k_hi = frac_bounds(kappa_f)
        cqq_lo, cqq_hi = frac_bounds(cqq_ceil_f)
        chi_lo, chi_hi = frac_bounds(chi_ceil_f)
        cq_lo, cq_hi = frac_bounds(cq_f)

        table3.append({
            "N": N, "Nf": Nf,
            "gamma_num": gamma_f.numerator, "gamma_den": gamma_f.denominator,
            "m_num": m_f.numerator if m_f else 0,
            "m_den": m_f.denominator if m_f else 1,
            "kappa_num": kappa_f.numerator, "kappa_den": kappa_f.denominator,
            "kappa_lo": k_lo, "kappa_hi": k_hi,
            "cqq_lo": cqq_lo, "cqq_hi": cqq_hi,
            "chi_lo": chi_lo, "chi_hi": chi_hi,
            "cq_lo": cq_lo, "cq_hi": cq_hi,
            "kappa_str": fmt6_lo(k_lo),
            "cqq_hi_str": fmt6_hi(cqq_hi),
            "chi_hi_str": fmt6_hi(chi_hi),
            "cq_lo_str": fmt6_lo(cq_lo),
        })

    return {
        "paper_id": "ARR-2026-6259HAQ56F8F08X3",
        "scale": SCALE,
        "dps": 140,
        "continuum": {
            "A4_lo": cc4_lo, "A4_hi": cc4_hi, "A4_str": f"[{fmt6_lo(cc4_lo)}, {fmt6_hi(cc4_hi)}]",
            "A8_lo": cc8_lo, "A8_hi": cc8_hi, "A8_str": f"[{fmt6_lo(cc8_lo)}, {fmt6_hi(cc8_hi)}]",
            "Ainf_lo": cci_lo, "Ainf_hi": cci_hi, "Ainf_str": f"[{fmt6_lo(cci_lo)}, {fmt6_hi(cci_hi)}]",
        },
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    os.makedirs(out_dir, exist_ok=True)
    res = build_certifications()
    out_path = os.path.join(out_dir, "certs_topo_correlator.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    print(f"Wrote {out_path}")
    print("Continuum:", res["continuum"]["A4_str"], res["continuum"]["A8_str"], res["continuum"]["Ainf_str"])
    print("\n--- TABLE 1 (Exact 2D U(1) Topo Correlators) ---")
    for r in res["table1"]:
        print(f"beta={r['beta']} V2={r['V2']:2d} | C(0)=[{r['c0_lo_str']},{r['c0_hi_str']}] | |C(neq)|<={r['abs_cneq_sci']} | chi_t=[{r['chi_lo_str']},{r['chi_hi_str']}] | beta*chi=[{r['bchi_lo_str']},{r['bchi_hi_str']}]")
    print("\n--- TABLE 2 (Continuum Scaling Convergence) ---")
    for r in res["table2"]:
        print(f"A={r['A']} beta={r['beta']:2d} V2={r['V2']:3d} | beta*chi=[{r['bchi_lo_str']},{r['bchi_hi_str']}] | cont=[{r['cont_lo_str']},{r['cont_hi_str']}] | |diff|<={r['diff_hi_str']}")
    print("\n--- TABLE 3 (4D Bakry-Emery Ceilings) ---")
    for r in res["table3"]:
        print(f"N={r['N']} Nf={r['Nf']} g={r['gamma_num']}/{r['gamma_den']} m={r['m_num']} | kappa={r['kappa_num']}/{r['kappa_den']} (>={r['kappa_str']}) | Ns^3|Cqq|<={r['cqq_hi_str']} | Ns^3 chi<={r['chi_hi_str']} | c_q>={r['cq_lo_str']}")
