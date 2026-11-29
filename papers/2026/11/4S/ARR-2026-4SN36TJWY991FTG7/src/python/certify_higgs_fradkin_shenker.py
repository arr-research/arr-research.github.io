"""
140-digit zero-quadrature mpmath.iv certification for YM-20:
Exact All-Coupling Fradkin-Shenker Yang-Mills-Higgs Free-Energy Enclosures,
Constructive Higgs-Phase Mass Gap, and beta-Independent Fundamental String
Breaking in d-Dimensional SU(N) Lattice Gauge Theory.

Zero black-box special functions, zero numerical quadrature, direct mp.floor/mp.ceil
outward integer rounding at scale 10^12 (no 64-bit float intermediate rounding).
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from mpmath import iv, mp

SCALE = 10**12
mp.dps = 140
iv.dps = 140


def iv_frac(f: Fraction) -> iv.mpf:
    return iv.mpf(f.numerator) / iv.mpf(f.denominator)


def floor_scaled(x: iv.mpf, scale: int = SCALE) -> int:
    return int(mp.floor(mp.mpf(x.a) * scale))


def ceil_scaled(x: iv.mpf, scale: int = SCALE) -> int:
    return int(mp.ceil(mp.mpf(x.b) * scale))


def fmt_floor_dec(x: iv.mpf, digits: int = 6) -> str:
    s = 10**digits
    val = int(mp.floor(mp.mpf(x.a) * s))
    sign = "-" if val < 0 else ""
    av = abs(val)
    return f"{sign}{av // s}.{av % s:0{digits}d}"


def fmt_ceil_dec(x: iv.mpf, digits: int = 6) -> str:
    s = 10**digits
    val = int(mp.ceil(mp.mpf(x.b) * s))
    sign = "-" if val < 0 else ""
    av = abs(val)
    return f"{sign}{av // s}.{av % s:0{digits}d}"


def bessel_i_iv(nu: int, x: iv.mpf) -> iv.mpf:
    """Zero-black-box Maclaurin series + geometric tail bound for I_nu(x), nu in Z, x >= 0."""
    n = abs(int(nu))
    if mp.mpf(x.b) == 0:
        return iv.mpf(1) if n == 0 else iv.mpf(0)
    half_x = x / iv.mpf(2)
    half_x2 = half_x * half_x
    # Compute term_0 = (x/2)^n / n!
    fact = mp.mpf(1)
    for k in range(1, n + 1):
        fact *= k
    term = (half_x ** n) / iv.mpf(fact)
    total = term
    k = 0
    x2_hi = mp.mpf(half_x2.b)
    while True:
        k += 1
        term = term * half_x2 / iv.mpf(k * (n + k))
        total += term
        ratio = x2_hi / (mp.mpf(k + 1) * mp.mpf(n + k + 1))
        if ratio < mp.mpf("0.5"):
            tail_hi = mp.mpf(term.b) * ratio / (mp.mpf(1) - ratio)
            if tail_hi < mp.mpf("1e-125"):
                return total + iv.mpf([mp.mpf(0), tail_hi])


def det_small_iv(mat: list[list[iv.mpf]]) -> iv.mpf:
    n = len(mat)
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        a, b, c = mat[0]
        d, e, f = mat[1]
        g, h, i = mat[2]
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    if n == 4:
        res = iv.mpf(0)
        for col in range(4):
            sub = [[mat[r][c] for c in range(4) if c != col] for r in range(1, 4)]
            t = mat[0][col] * det_small_iv(sub)
            res = res + t if col % 2 == 0 else res - t
        return res
    raise ValueError(f"Unsupported matrix dimension {n}")


def su_n_c0_and_u1_iv(N: int, alpha: iv.mpf) -> tuple[iv.mpf, iv.mpf]:
    """
    Exact 140-digit interval enclosures for
      c0(SU(N), alpha) = int_{SU(N)} exp((alpha/N) ReTr U) dU
      u1(SU(N), alpha) = d/dalpha ln c0(SU(N), alpha)
    via Bars-Green Weyl-Toeplitz Bessel determinant series with Hadamard sector tails.
    Note: for x = alpha / N, Z_1(SU(N), x) = sum_{q in Z} det(I_{l - j + q}(2 x)),
    wait: CHECK ARGUMENT OF I_k!
    For U(1): int exp(a cos theta) dtheta/(2pi) = I_0(a).
    For SU(N) with exp((alpha/N) ReTr U) = exp(sum_{j=1}^N (alpha/N) cos theta_j):
    each eigenvalue contributes exp(x cos theta_j) with x = alpha / N, so Fourier coefficient
    is I_k(x) where x = alpha / N!
    Check N=2: sum_q det [[I_q(x), I_{q+1}(x)], [I_{q-1}(x), I_q(x)]]
    Wait: for N=2, theta_2 = -theta_1 so ReTr U = 2 cos theta_1, and
    int_0^pi (2/pi) sin^2(theta) exp(2 x cos theta) dtheta = I_1(2x) / x = (2/alpha) I_1(alpha)!
    Check Bars-Green at x = alpha/2:
    det [[I_q(x), I_{q+1}(x)], [I_{q-1}(x), I_q(x)]] summed over q in Z:
    By Graf's addition theorem, sum_q I_q(x)^2 = I_0(2x) and sum_q I_{q+1}(x) I_{q-1}(x) = I_2(2x),
    so sum_q (I_q(x)^2 - I_{q+1}(x) I_{q-1}(x)) = I_0(2x) - I_2(2x) = (2 / (2x)) I_1(2x) = I_1(2x)/x!
    EXACT MATCH!!
    """
    if N == 2:
        if mp.mpf(alpha.b) == 0:
            return iv.mpf(1), iv.mpf(0)
        i1 = bessel_i_iv(1, alpha)
        i2 = bessel_i_iv(2, alpha)
        c0 = (iv.mpf(2) / alpha) * i1
        u1 = i2 / i1
        return c0, u1

    x = alpha / iv.mpf(N)
    if mp.mpf(x.b) == 0:
        return iv.mpf(1), iv.mpf(0)

    # Choose Q_max generously so Hadamard tail < 1e-120
    x_hi = mp.mpf(x.b)
    q_max = max(35, int(mp.ceil(3.0 * x_hi)) + 30)
    bcache: dict[int, iv.mpf] = {}

    def get_I(k: int) -> iv.mpf:
        ak = abs(k)
        if ak not in bcache:
            bcache[ak] = bessel_i_iv(ak, x)
        return bcache[ak]

    def get_Ip(k: int) -> iv.mpf:
        return (get_I(k - 1) + get_I(k + 1)) / iv.mpf(2)

    z_sum = iv.mpf(0)
    dz_dx_sum = iv.mpf(0)

    # q = 0 plus 2 * sum_{q=1..q_max} by q <-> -q symmetry (transpose of Toeplitz matrix)
    for q in range(0, q_max + 1):
        M = [[get_I(l - j + q) for l in range(N)] for j in range(N)]
        d_val = det_small_iv(M)
        # Derivative wrt x by Jacobi's formula (sum over row-differentiated matrices)
        dd_val = iv.mpf(0)
        for r in range(N):
            Mr = [
                [get_Ip(l - j + q) if j == r else M[j][l] for l in range(N)]
                for j in range(N)
            ]
            dd_val += det_small_iv(Mr)
        mult = iv.mpf(1) if q == 0 else iv.mpf(2)
        z_sum += mult * d_val
        dz_dx_sum += mult * dd_val

    # Rigorous Hadamard upper bound on |det M_q| for |q| > q_max:
    # Since (m + k)! >= m! (m + 1)^k, we have the exact elementary bound
    #   I_m(x) <= (x/2)^m / m! * exp(x^2 / (4 (m + 1)))
    # for every m >= 0 and x >= 0.
    m0 = q_max + 1 - (N - 1)
    assert m0 >= 10
    base_a = (x_hi / 2) ** m0 / mp.factorial(m0) * mp.exp(x_hi * x_hi / (4 * (m0 + 1)))
    ratio_a = (x_hi / 2) / mp.mpf(m0 + 1)
    assert ratio_a < mp.mpf("0.25"), f"Increase q_max: ratio_a={ratio_a}"
    had_z = mp.mpf(2) * (mp.mpf(N) ** (mp.mpf(N) / 2)) * (base_a ** N) / (mp.mpf(1) - ratio_a ** N)

    m1 = m0 - 1
    base_d = (x_hi / 2) ** m1 / mp.factorial(m1) * mp.exp(x_hi * x_hi / (4 * (m1 + 1)))
    ratio_d = (x_hi / 2) / mp.mpf(m1 + 1)
    had_dz = (
        mp.mpf(2)
        * mp.mpf(N)
        * (mp.mpf(N) ** (mp.mpf(N) / 2))
        * base_d
        * (base_a ** (N - 1))
        / (mp.mpf(1) - ratio_d * (ratio_a ** (N - 1)))
    )
    assert had_z < mp.mpf("1e-100") and had_dz < mp.mpf("1e-100"), f"Tail too large: {had_z}, {had_dz}"

    c0 = z_sum + iv.mpf([-had_z, had_z])
    dz_dx = dz_dx_sum + iv.mpf([-had_dz, had_dz])
    # Since c0(alpha) = Z_1(alpha / N), d/dalpha ln c0 = (1/N) * (dz_dx / c0)
    u1 = dz_dx / (iv.mpf(N) * c0)
    return c0, u1


def certify_table1() -> list[dict]:
    """
    Table 1: 8 universal beta-independent fundamental string-breaking upper bounds
      V_fund(SU(N), d, beta, kappa; R) <= 2 ln(1 / u_1(SU(N), kappa)) + 8(d - 1) kappa
    across d in {3, 4}, SU(2), SU(3), SU(4), kappa in {0.1, 0.25, 0.5, 1.0}.
    """
    specs = [
        (3, 2, Fraction(1, 10)),
        (3, 2, Fraction(1, 4)),
        (3, 3, Fraction(1, 2)),
        (3, 4, Fraction(1, 1)),
        (4, 2, Fraction(1, 10)),
        (4, 2, Fraction(1, 4)),
        (4, 3, Fraction(1, 2)),
        (4, 4, Fraction(1, 1)),
    ]
    rows = []
    for d, N, k_fr in specs:
        k_iv = iv_frac(k_fr)
        c0, u1 = su_n_c0_and_u1_iv(N, k_iv)
        assert mp.mpf(u1.a) > 0 and mp.mpf(u1.b) < 1
        v_ub = iv.mpf(2) * iv.log(iv.mpf(1) / u1) + iv.mpf(8 * (d - 1)) * k_iv
        rows.append({
            "d": d,
            "N": N,
            "kappa": str(k_fr),
            "kappa_num": k_fr.numerator,
            "kappa_den": k_fr.denominator,
            "u1_lo_scaled": floor_scaled(u1),
            "u1_hi_scaled": ceil_scaled(u1),
            "v_ub_scaled": ceil_scaled(v_ub),
            "u1_lo_dec": fmt_floor_dec(u1, 6),
            "v_ub_dec": fmt_ceil_dec(v_ub, 6),
        })
    return rows


def certify_table2() -> dict:
    """
    Table 2:
      Part A (4 rows): Constructive SU(2) Higgs-phase Dobrushin mass gap m_Higgs >= -ln(alpha_Dob) > 0
        for 3D and 4D across strong and weak gauge couplings beta in {0.5, 1.0, 2.0, 4.0}.
      Part B (4 rows): Confinement-corner Bakry-Emery curvature kappa_BE = N/2 - (8(d-1)beta + kappa)/N > 0
        and single-plaquette variance upper bound Var_ub = 4 / (N * kappa_BE) across 3D/4D SU(2), SU(4), SU(10).
    """
    # Exact c_{>= 1/2} = 1/3 - sqrt(3) / (4 pi)
    c_half = iv.mpf(1) / iv.mpf(3) - iv.sqrt(iv.mpf(3)) / (iv.mpf(4) * iv.pi)
    assert mp.mpf(c_half.a) > mp.mpf("0.195")

    higgs_specs = [
        (3, Fraction(1, 2), Fraction(500, 1)),
        (3, Fraction(2, 1), Fraction(6000, 1)),
        (4, Fraction(1, 1), Fraction(3500, 1)),
        (4, Fraction(4, 1), Fraction(50000, 1)),
    ]
    higgs_rows = []
    for d, b_fr, k_fr in higgs_specs:
        b = iv_frac(b_fr)
        k = iv_frac(k_fr)
        dm1_b = iv.mpf(d - 1) * b
        x_sin = (dm1_b + iv.sqrt(dm1_b * dm1_b + iv.mpf(3) * k)) / k
        tail_antip = (iv.mpf(2) / c_half) * iv.exp(iv.mpf(4 * (d - 1)) * b - k / iv.mpf(2))
        e_1mcos = x_sin * x_sin + tail_antip
        alpha_dob = iv.mpf(6) * iv.sqrt(iv.mpf(2)) * dm1_b * iv.sqrt(e_1mcos)
        assert mp.mpf(alpha_dob.b) < 1, f"alpha_dob >= 1 for d={d}, b={b_fr}, k={k_fr}: {alpha_dob}"
        m_lb = -iv.log(alpha_dob)
        assert mp.mpf(m_lb.a) > 0
        higgs_rows.append({
            "d": d,
            "N": 2,
            "beta": str(b_fr),
            "beta_num": b_fr.numerator,
            "beta_den": b_fr.denominator,
            "kappa": str(k_fr),
            "kappa_num": k_fr.numerator,
            "kappa_den": k_fr.denominator,
            "e1mcos_hi_scaled": ceil_scaled(e_1mcos),
            "alpha_dob_hi_scaled": ceil_scaled(alpha_dob),
            "m_higgs_lo_scaled": floor_scaled(m_lb),
            "alpha_dob_hi_dec": fmt_ceil_dec(alpha_dob, 6),
            "m_higgs_lo_dec": fmt_floor_dec(m_lb, 6),
        })

    # Part B: Confinement-corner Bakry-Emery curvature & single-plaquette variance bound
    # kappa_BE = N/2 - (8(d-1) beta + kappa) / N = (N^2 - 16(d-1) beta - 2 kappa) / (2 N)
    # Single-plaquette gradient bound: |nabla (1/N ReTr W_p)|^2 <= 4 / N
    # So Var(1/N ReTr W_p) <= (4 / N) / kappa_BE = 8 / (N^2 - 16(d-1) beta - 2 kappa)
    be_specs = [
        (3, 2, Fraction(1, 32), Fraction(1, 4)),
        (4, 2, Fraction(1, 48), Fraction(1, 4)),
        (4, 4, Fraction(1, 8), Fraction(1, 2)),
        (4, 10, Fraction(1, 1), Fraction(2, 1)),
    ]
    be_rows = []
    for d, N, b_fr, k_fr in be_specs:
        denom_exact = Fraction(N * N, 1) - Fraction(16 * (d - 1), 1) * b_fr - Fraction(2, 1) * k_fr
        assert denom_exact > 0
        k_be_fr = denom_exact / Fraction(2 * N, 1)
        var_ub_fr = Fraction(8, 1) / denom_exact
        k_be_iv = iv_frac(k_be_fr)
        var_ub_iv = iv_frac(var_ub_fr)
        be_rows.append({
            "d": d,
            "N": N,
            "beta": str(b_fr),
            "beta_num": b_fr.numerator,
            "beta_den": b_fr.denominator,
            "kappa": str(k_fr),
            "kappa_num": k_fr.numerator,
            "kappa_den": k_fr.denominator,
            "kappa_be_lo_scaled": floor_scaled(k_be_iv),
            "var_ub_hi_scaled": ceil_scaled(var_ub_iv),
            "kappa_be_lo_dec": fmt_floor_dec(k_be_iv, 6),
            "var_ub_hi_dec": fmt_ceil_dec(var_ub_iv, 6),
        })

    return {"higgs_dobrushin": higgs_rows, "bakry_emery": be_rows}


def f_ugb_iv(d: int, N: int, beta: iv.mpf, kappa: iv.mpf, h: iv.mpf) -> iv.mpf:
    # u_N(h) = u_1(SU(N), N h), Z_1(SU(N), h) = c_0(SU(N), N h)
    c0, u_n = su_n_c0_and_u1_iv(N, iv.mpf(N) * h)
    lam_n = iv.mpf(N) * h * u_n - iv.log(c0)
    return beta * (u_n ** 4) + (iv.mpf(2) / iv.mpf(d - 1)) * (kappa * u_n - lam_n)


def f_axp_iv(d: int, N: int, beta: iv.mpf, kappa: iv.mpf) -> iv.mpf:
    c0_b, _ = su_n_c0_and_u1_iv(N, beta)
    c0_k, _ = su_n_c0_and_u1_iv(N, kappa)
    return (iv.mpf(2) / iv.mpf(d)) * iv.log(c0_b) + (iv.mpf(2) / iv.mpf(d * (d - 1))) * iv.log(c0_k)


def f_holder_hi_iv(d: int, N: int, beta: iv.mpf, kappa: iv.mpf) -> iv.mpf:
    c0_b, _ = su_n_c0_and_u1_iv(N, (iv.mpf(d) / iv.mpf(2)) * beta)
    c0_k, _ = su_n_c0_and_u1_iv(N, iv.mpf(d) * kappa)
    return (iv.mpf(2) / iv.mpf(d)) * iv.log(c0_b) + (iv.mpf(2) / iv.mpf(d * (d - 1))) * iv.log(c0_k)


def best_h_rational(d: int, N: int, b_fr: Fraction, k_fr: Fraction) -> Fraction:
    """Quick witness heuristic (100% of certification is done afterwards at 140-digit iv)."""
    b = float(b_fr)
    k = float(k_fr)
    # Fast 15-digit search only to choose a rational witness h = num/100
    h_est = (2.0 * (d - 1) * b + k) / N
    lo = max(0.05, 0.25 * h_est)
    hi = max(1.0, 1.5 * h_est + 1.0)
    mp.dps = 25
    best_h = Fraction(max(1, int(round(h_est * 100))), 100)
    best_val = -1e100

    def quick_ugb(h_val: float) -> float:
        x = mp.mpf(h_val)
        if N == 2:
            i1 = mp.besseli(1, 2 * x)
            i2 = mp.besseli(2, 2 * x)
            c0 = i1 / x
            u = i2 / i1
        else:
            qm = max(20, int(2.5 * h_val) + 15)
            bc = {k0: mp.besseli(k0, x) for k0 in range(qm + N + 3)}
            def gI(idx: int) -> mp.mpf:
                return bc[abs(idx)]
            def gIp(idx: int) -> mp.mpf:
                return (gI(idx - 1) + gI(idx + 1)) / 2
            zs = mp.mpf(0)
            dzs = mp.mpf(0)
            for q in range(qm + 1):
                M = mp.matrix([[gI(l - j + q) for l in range(N)] for j in range(N)])
                dv = mp.det(M)
                ddv = mp.mpf(0)
                for r in range(N):
                    Mr = mp.matrix([[gIp(l - j + q) if j == r else M[j, l] for l in range(N)] for j in range(N)])
                    ddv += mp.det(Mr)
                mult = 1 if q == 0 else 2
                zs += mult * dv
                dzs += mult * ddv
            c0 = zs
            u = dzs / (N * zs)
        lam = N * x * u - mp.log(c0)
        return float(mp.mpf(b) * (u ** 4) + (mp.mpf(2) / (d - 1)) * (mp.mpf(k) * u - lam))

    for step in range(25):
        cand_f = lo + (hi - lo) * step / 24.0
        cand = Fraction(max(1, int(round(cand_f * 100))), 100)
        v = quick_ugb(float(cand))
        if v > best_val:
            best_val = v
            best_h = cand
    center = int(round(float(best_h) * 100))
    span = max(2, int(round((hi - lo) * 100 / 24.0)))
    for dh in range(-span, span + 1, max(1, span // 5)):
        cand = Fraction(max(1, center + dh), 100)
        v = quick_ugb(float(cand))
        if v > best_val:
            best_val = v
            best_h = cand
    mp.dps = 140
    iv.dps = 140
    return best_h


def certify_table3() -> list[dict]:
    """
    Table 3: 8 all-coupling Yang-Mills-Higgs free-energy enclosures
      f_d^{lo} <= f_d^{YMH}(SU(N), beta, kappa) <= f_d^{hi} < beta + (2/(d-1)) kappa
    across 3D and 4D SU(2), SU(3), SU(4) from strong to deep weak-coupling / Higgs regime.
    """
    specs = [
        (3, 2, Fraction(1, 2), Fraction(1, 2)),
        (3, 2, Fraction(2, 1), Fraction(2, 1)),
        (3, 2, Fraction(10, 1), Fraction(10, 1)),
        (4, 2, Fraction(1, 2), Fraction(1, 2)),
        (4, 2, Fraction(2, 1), Fraction(2, 1)),
        (4, 2, Fraction(10, 1), Fraction(10, 1)),
        (4, 3, Fraction(6, 1), Fraction(6, 1)),
        (4, 4, Fraction(8, 1), Fraction(8, 1)),
    ]
    rows = []
    for d, N, b_fr, k_fr in specs:
        h_fr = best_h_rational(d, N, b_fr, k_fr)
        b_iv = iv_frac(b_fr)
        k_iv = iv_frac(k_fr)
        h_iv = iv_frac(h_fr)

        f_ugb = f_ugb_iv(d, N, b_iv, k_iv, h_iv)
        f_axp = f_axp_iv(d, N, b_iv, k_iv)
        if mp.mpf(f_ugb.a) >= mp.mpf(f_axp.a):
            lb_method = "uGB"
            f_lo = f_ugb
            witness_str = f"{float(h_fr):.2f}"
        else:
            lb_method = "axP"
            f_lo = f_axp
            witness_str = "---"

        f_hi = f_holder_hi_iv(d, N, b_iv, k_iv)
        e_cl_fr = b_fr + Fraction(2, d - 1) * k_fr
        e_cl_iv = iv_frac(e_cl_fr)
        gap = f_hi - f_lo

        assert mp.mpf(f_lo.a) < mp.mpf(f_hi.b), f"Ordering failed: {f_lo} vs {f_hi}"
        assert mp.mpf(f_hi.b) < mp.mpf(e_cl_iv.a), f"Classical ceiling failed: {f_hi} vs {e_cl_iv}"

        rows.append({
            "d": d,
            "N": N,
            "beta": str(b_fr),
            "beta_num": b_fr.numerator,
            "beta_den": b_fr.denominator,
            "kappa": str(k_fr),
            "kappa_num": k_fr.numerator,
            "kappa_den": k_fr.denominator,
            "lb_method": lb_method,
            "h_witness": witness_str,
            "h_num": h_fr.numerator,
            "h_den": h_fr.denominator,
            "f_lo_scaled": floor_scaled(f_lo),
            "f_hi_scaled": ceil_scaled(f_hi),
            "e_cl_scaled": floor_scaled(e_cl_iv),
            "gap_hi_scaled": ceil_scaled(gap),
            "f_lo_dec": fmt_floor_dec(f_lo, 6),
            "f_hi_dec": fmt_ceil_dec(f_hi, 6),
            "e_cl_dec": fmt_floor_dec(e_cl_iv, 6),
            "gap_hi_dec": fmt_ceil_dec(gap, 6),
        })
    return rows


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    t1 = certify_table1()
    t2 = certify_table2()
    t3 = certify_table3()
    payload = {
        "scale": SCALE,
        "precision_dps": 140,
        "table1_string_breaking": t1,
        "table2_mass_gap_and_bakry_emery": t2,
        "table3_free_energy_enclosures": t3,
    }
    out_path = root / "certificates" / "higgs_fradkin_shenker_certs.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== TABLE 1: Universal beta-Independent String Breaking (8 rows) ===")
    for r in t1:
        print(f"d={r['d']} SU({r['N']}) kappa={r['kappa']:>4}  u1_lo={r['u1_lo_dec']}  V_ub={r['v_ub_dec']}")
    print("\n=== TABLE 2A: Constructive SU(2) Higgs-Phase Dobrushin Mass Gap (4 rows) ===")
    for r in t2["higgs_dobrushin"]:
        print(f"d={r['d']} beta={r['beta']:>3} kappa={r['kappa']:>5}  alpha_Dob={r['alpha_dob_hi_dec']}  m_Higgs_lo={r['m_higgs_lo_dec']}")
    print("\n=== TABLE 2B: Confinement-Corner Bakry-Emery Curvature & Variance (4 rows) ===")
    for r in t2["bakry_emery"]:
        print(f"d={r['d']} SU({r['N']:2d}) beta={r['beta']:>4} kappa={r['kappa']:>3}  kappa_BE={r['kappa_be_lo_dec']}  Var_ub={r['var_ub_hi_dec']}")
    print("\n=== TABLE 3: All-Coupling YMH Free-Energy Enclosures (8 rows) ===")
    for r in t3:
        print(
            f"d={r['d']} SU({r['N']}) beta={r['beta']:>4} kappa={r['kappa']:>4} [{r['lb_method']:3s} h={r['h_witness']:>5}] "
            f"f_lo={r['f_lo_dec']}  f_hi={r['f_hi_dec']}  E_cl={r['e_cl_dec']}  gap={r['gap_hi_dec']}"
        )
    print(f"\nALL_24_YM20_CERTS_PASSED -> {out_path}")


if __name__ == "__main__":
    main()
