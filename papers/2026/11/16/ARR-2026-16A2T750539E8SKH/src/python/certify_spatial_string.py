"""120-digit zero-quadrature interval certification for Paper YM-11:
Exact Finite-Temperature Spatial String Tension Enclosures, All-beta_tau Z_N
Column-Center Reduction, Ginibre Domination, and Certified Area-Law Survival
in the Deconfined Regime of d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory.

Strict discipline:
- Zero black-box special functions (I_m(r) computed via positive power series + monotone tail).
- Zero numerical quadrature.
- Zero 64-bit IEEE-754 float intermediate rounding for certified outward integers (direct mp.floor / mp.ceil at 120 dps).
"""

import fractions
import json
from pathlib import Path
import mpmath as mp
from mpmath import iv

mp.mp.dps = 120
iv.dps = 120


def iv_lo(x: iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_from_frac(num: int, den: int) -> iv.mpf:
    return iv.mpf(num) / iv.mpf(den)


def tanh_iv(x: iv.mpf) -> iv.mpf:
    """Dependency-free exact interval enclosure of tanh(x) = 1 - 2/(exp(2x) + 1) for x >= 0."""
    e2x = iv.exp(iv.mpf(2) * x)
    return iv.mpf(1) - iv.mpf(2) / (e2x + iv.mpf(1))


def bessel_I_iv(m: int, x: iv.mpf) -> iv.mpf:
    """Strict 120-digit interval enclosure of I_m(x) for integer m >= 0 and x >= 0,
    using ONLY the positive power series + exact monotone geometric tail."""
    m = abs(int(m))
    if iv_hi(x) == 0:
        return iv.mpf(1) if m == 0 else iv.mpf(0)
    half_x = x / iv.mpf(2)
    half_x2 = half_x * half_x
    # Compute leading term (x/2)^m / m!
    term = (half_x ** m) / iv.mpf(mp.factorial(m))
    total = term
    k = 0
    while True:
        k += 1
        denom = iv.mpf(k) * iv.mpf(m + k)
        term = term * half_x2 / denom
        total = total + term
        # Check tail ratio r_k = (x/2)^2 / ((k+1)(m+k+1))
        ratio_hi = iv_hi(half_x2) / (mp.mpf(k + 1) * mp.mpf(m + k + 1))
        if ratio_hi < mp.mpf("0.5"):
            rem_hi = iv_hi(term) * ratio_hi / (mp.mpf(1) - ratio_hi)
            if rem_hi < mp.mpf("1e-110") * max(mp.mpf(1), iv_lo(total)):
                return iv.mpf([iv_lo(total), iv_hi(total) + rem_hi])


def bessel_tail_upper(M: int, x_hi: mp.mpf, I0_hi: mp.mpf) -> mp.mpf:
    """Rigorous upper bound on sum_{n >= M} I_n(x) using I_n(x) <= I_0(x) (x/2)^n / n!."""
    hx = x_hi / mp.mpf(2)
    # Require hx / (M + 1) < 1
    rho = hx / mp.mpf(M + 1)
    assert rho < mp.mpf("0.5"), f"Increase M={M} for x_hi={x_hi}"
    lead = I0_hi * (hx ** M) / mp.mpf(mp.factorial(M))
    return lead / (mp.mpf(1) - rho)


def eta_Nq_iv(N: int, q: int, r: iv.mpf) -> iv.mpf:
    """Certified upper enclosure on eta_{N, q}(r) = (sum_{n == q mod N} I_{|n|}(r)) / (I_0(r) - 2 sum_{m>=1} I_{mN}(r))."""
    assert 1 <= q <= N // 2
    I0 = bessel_I_iv(0, r)
    I0_hi = iv_hi(I0)
    r_hi = iv_hi(r)
    # Choose cutoff M >= max(40, int(4*r_hi) + 20)
    M_mult = max(12, int(mp.ceil(r_hi * 4 / N)) + 10)
    M_cut = M_mult * N

    # Denominator: I_0(r) - 2 * sum_{m=1}^{M_mult-1} I_{mN}(r) - 2 * tail(M_cut)
    den_sub = iv.mpf(0)
    for m in range(1, M_mult):
        den_sub = den_sub + iv.mpf(2) * bessel_I_iv(m * N, r)
    tail_den = mp.mpf(2) * bessel_tail_upper(M_cut, r_hi, I0_hi)
    den_lo = iv_lo(I0) - iv_hi(den_sub) - tail_den
    if den_lo <= 0:
        return iv.mpf([mp.mpf(10), mp.mpf(10)])
    den_hi = iv_hi(I0) - iv_lo(den_sub)
    den = iv.mpf([den_lo, den_hi])

    # Numerator: sum_{n == q mod N} I_{|n|}(r)
    # Positive n = q + m*N (m >= 0); negative n = -(N - q + m*N) (m >= 0)
    num = iv.mpf(0)
    for m in range(0, M_mult):
        n1 = q + m * N
        n2 = (N - q) + m * N
        num = num + bessel_I_iv(n1, r) + bessel_I_iv(n2, r)
    tail_num = mp.mpf(2) * bessel_tail_upper(M_cut, r_hi, I0_hi)
    num = iv.mpf([iv_lo(num), iv_hi(num) + tail_num])
    return num / den


def eta_univ_iv(N: int, r: iv.mpf) -> iv.mpf:
    """Universal all-coupling 2+1D upper bound 1 - exp(-r) / (I_0(r) + 2 sum_{m>=1} I_{mN}(r)) < 1."""
    I0 = bessel_I_iv(0, r)
    I0_hi = iv_hi(I0)
    r_hi = iv_hi(r)
    M_mult = max(12, int(mp.ceil(r_hi * 4 / N)) + 10)
    M_cut = M_mult * N
    w0_max = I0
    for m in range(1, M_mult):
        w0_max = w0_max + iv.mpf(2) * bessel_I_iv(m * N, r)
    tail_w0 = mp.mpf(2) * bessel_tail_upper(M_cut, r_hi, I0_hi)
    w0_max = iv.mpf([iv_lo(w0_max), iv_hi(w0_max) + tail_w0])
    # 1 - exp(-r) / w0_max
    return iv.mpf(1) - iv.exp(-r) / w0_max


def fuss_catalan_constants(d: int):
    """For spatial dimension d_s = d - 1 >= 3, return (D, B_num, B_den, A_num, A_den),
    where A_{d_s} = (2*d_s - 2) * D^(2*d_s - 3) / (D - 1)^(2*d_s - 2) is the fixed-edge root constant."""
    ds = d - 1
    assert ds >= 3
    D = 3 * (2 * ds - 3)
    B_num = D ** D
    B_den = (D - 1) ** (D - 1)
    # A_{ds} = (2*ds - 2) * D^(2*ds - 3) / (D - 1)^(2*ds - 2)
    A_num = (2 * ds - 2) * (D ** (2 * ds - 3))
    A_den = (D - 1) ** (2 * ds - 2)
    return D, B_num, B_den, A_num, A_den


def certify_case(case_id: str, d: int, N: int, k: int, N_tau: int, beta_s_num: int, beta_s_den: int):
    assert d >= 3 and N >= 2 and 1 <= k <= N // 2 and N_tau >= 1
    beta_s = iv_from_frac(beta_s_num, beta_s_den)
    r = iv.mpf(N_tau) * beta_s
    r_frac = fractions.Fraction(N_tau * beta_s_num, beta_s_den)
    bs_frac = fractions.Fraction(beta_s_num, beta_s_den)

    method = ""
    kp_lhs_hi = mp.mpf(0)
    kp_a0 = mp.mpf(0)
    eta_star_hi = mp.mpf(0)

    if d == 3:
        if N == 2:
            # Exact all-coupling SU(2) 2+1D bound: sigma_s >= -ln(tanh(r))
            method = "2+1D_SU2_exact_tanh"
            th = tanh_iv(r)
            assert iv_hi(th) < mp.mpf(1)
            sigma_iv = -iv.log(th)
            sigma_lo = iv_lo(sigma_iv)
            eta_star_hi = iv_hi(th)
        else:
            # Exact all-coupling SU(N) 2+1D bound: min(eta_univ, eta_{N, k})
            method = "2+1D_SUN_exact_factorized"
            eu = eta_univ_iv(N, r)
            eq = eta_Nq_iv(N, k, r)
            best_hi = min(iv_hi(eu), iv_hi(eq))
            assert best_hi < mp.mpf(1)
            sigma_lo = iv_lo(-iv.log(iv.mpf([best_hi, best_hi])))
            eta_star_hi = best_hi
    else:
        D, B_num, B_den, A_num, A_den = fuss_catalan_constants(d)
        B_iv = iv_from_frac(B_num, B_den)
        A_iv = iv_from_frac(A_num, A_den)
        if N == 2:
            # Zero-cluster-expansion Ginibre + Fuss-Catalan bound: -ln(B_{d-1} tanh(r))
            method = "d>=4_SU2_Ginibre_FussCatalan"
            u_iv = B_iv * tanh_iv(r)
            assert iv_hi(u_iv) < mp.mpf(1), f"Failed B*tanh(r) < 1 for {case_id}: {float(iv_hi(u_iv))}"
            sigma_iv = -iv.log(u_iv)
            sigma_lo = iv_lo(sigma_iv)
            eta_star_hi = iv_hi(u_iv)
        else:
            # All-beta_tau Z_N-graded Kotecky-Preiss on Z^{d-1} with edge-touching incompatibility
            method = "d>=4_SUN_ZN_KoteckyPreiss"
            # Compute eta_N^*(r) = max_{1 <= q <= N//2} eta_{N,q}(r)^(1/q)
            es_hi = mp.mpf(0)
            for q in range(1, N // 2 + 1):
                eq_iv = eta_Nq_iv(N, q, r)
                q_root = eq_iv ** (iv.mpf(1) / iv.mpf(q))
                if iv_hi(q_root) > es_hi:
                    es_hi = iv_hi(q_root)
            es_iv = iv.mpf([es_hi, es_hi])
            # Pick a_0 = 1/20 (0.05) -> e^{a_0} approx 1.05127, sharp edge-touching KP!
            a0_iv = iv_from_frac(1, 20)
            kp_a0 = iv_lo(a0_iv)
            u_iv = iv.mpf(N - 1) * B_iv * iv.exp(a0_iv) * es_iv
            assert iv_hi(u_iv) < mp.mpf(1), f"Failed u < 1 for {case_id}: {float(iv_hi(u_iv))}"
            # Verify strengthened edge-touching Kotecky-Preiss condition: 2 * A_{d-1} * u^6 / (1 - u) <= a_0
            kp_lhs = iv.mpf(2) * A_iv * (u_iv ** 6) / (iv.mpf(1) - u_iv)
            kp_lhs_hi = iv_hi(kp_lhs)
            assert kp_lhs_hi <= kp_a0, f"Edge-touching KP failed for {case_id}: {float(kp_lhs_hi)} > {float(kp_a0)}"
            sigma_iv = iv.mpf(k) * (-iv.log(u_iv))
            sigma_lo = iv_lo(sigma_iv)
            eta_star_hi = iv_hi(u_iv)

    assert sigma_lo > mp.mpf(0), f"Non-positive sigma_lo for {case_id}"
    # Direct 120-digit outward integers (ZERO 64-bit float rounding!)
    sigma_lo_e6 = int(mp.floor(sigma_lo * mp.mpf(10 ** 6)))
    sigma_lo_e4 = int(mp.floor(sigma_lo * mp.mpf(10 ** 4)))
    sigma_lo_e3 = int(mp.floor(sigma_lo * mp.mpf(10 ** 3)))
    assert sigma_lo_e4 > 0, f"sigma_lo_e4 == 0 for {case_id}"

    return {
        "case_id": case_id,
        "PASS": True,
        "d": d,
        "N": N,
        "k": k,
        "N_tau": N_tau,
        "beta_s_rational": f"{bs_frac.numerator}/{bs_frac.denominator}",
        "r_rational": f"{r_frac.numerator}/{r_frac.denominator}",
        "method": method,
        "eta_or_u_hi": float(eta_star_hi),
        "kp_lhs_hi": float(kp_lhs_hi),
        "kp_a0": float(kp_a0),
        "sigma_s_lo_float": float(sigma_lo),
        "e6": {"sigma_s_lo": sigma_lo_e6},
        "e4": {"sigma_s_lo": sigma_lo_e4},
        "e3": {"sigma_s_lo": sigma_lo_e3},
    }


def run_all_certifications():
    # 24 comprehensive benchmarks across d=3,4,5, N=2,3,4,6, N_tau=1,2,4, k=1,2,3
    specs = [
        # 2+1D SU(2) ALL-COUPLING (including strong, intermediate, and weak spatial coupling r = 0.5, 1, 2, 3!)
        ("d3_su2_nt1_r0p5", 3, 2, 1, 1, 1, 2),
        ("d3_su2_nt2_r1",   3, 2, 1, 2, 1, 2),
        ("d3_su2_nt2_r2",   3, 2, 1, 2, 1, 1),
        ("d3_su2_nt4_r3",   3, 2, 1, 4, 3, 4),
        # 2+1D SU(3), SU(4), SU(6) ALL-COUPLING (including k=1, 2, 3 N-ality scaling!)
        ("d3_su3_k1_nt2_r0p5", 3, 3, 1, 2, 1, 4),
        ("d3_su3_k1_nt2_r2",   3, 3, 1, 2, 1, 1),
        ("d3_su4_k1_nt2_r0p5", 3, 4, 1, 2, 1, 4),
        ("d3_su4_k2_nt2_r0p5", 3, 4, 2, 2, 1, 4),
        ("d3_su6_k1_nt4_r0p5", 3, 6, 1, 4, 1, 8),
        ("d3_su6_k2_nt4_r0p5", 3, 6, 2, 4, 1, 8),
        ("d3_su6_k3_nt4_r0p5", 3, 6, 3, 4, 1, 8),
        ("d3_su6_k1_nt4_r2",   3, 6, 1, 4, 1, 2),
        # 3+1D SU(2) Zero-Cluster-Expansion Ginibre + Fuss-Catalan (uniform for ALL beta_tau in [0, inf)!)
        ("d4_su2_nt1_r0p01", 4, 2, 1, 1, 1, 100),
        ("d4_su2_nt2_r0p02", 4, 2, 1, 2, 1, 100),
        ("d4_su2_nt4_r0p04", 4, 2, 1, 4, 1, 100),
        # 3+1D SU(3), SU(4), SU(6) Z_N-Graded Kotecky-Preiss (uniform for ALL beta_tau in [0, inf)!)
        ("d4_su3_k1_nt1_r0p01",  4, 3, 1, 1, 1, 100),
        ("d4_su3_k1_nt2_r0p02",  4, 3, 1, 2, 1, 100),
        ("d4_su4_k1_nt2_r0p01",  4, 4, 1, 2, 1, 200),
        ("d4_su4_k2_nt2_r0p01",  4, 4, 2, 2, 1, 200),
        ("d4_su6_k1_nt4_r0p005", 4, 6, 1, 4, 1, 800),
        ("d4_su6_k3_nt4_r0p005", 4, 6, 3, 4, 1, 800),
        # 4+1D SU(2) & SU(3) (uniform for ALL beta_tau in [0, inf)!)
        ("d5_su2_nt1_r0p01",    5, 2, 1, 1, 1, 100),
        ("d5_su2_nt2_r0p02",    5, 2, 1, 2, 1, 100),
        ("d5_su3_k1_nt2_r0p01", 5, 3, 1, 2, 1, 200),
    ]
    certs = [certify_case(*sp) for sp in specs]
    out = {
        "precision_dps": 120,
        "count": len(certs),
        "all_passed": all(c["PASS"] for c in certs),
        "certificates": certs,
    }
    root = Path(__file__).resolve().parents[2]
    out_path = root / "certificates" / "spatial_string_certs.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"YM11_CERTS_PASS={sum(c['PASS'] for c in certs)}/{len(certs)} ALL_PASSED={out['all_passed']}")
    for c in certs:
        print(
            f"  {c['case_id']:22s} d={c['d']} SU({c['N']}) k={c['k']} Nt={c['N_tau']} "
            f"r={c['r_rational']:6s} sigma_lo>={c['e4']['sigma_s_lo']/1e4:.4f} ({c['method']})"
        )
    return out


if __name__ == "__main__":
    run_all_certifications()
